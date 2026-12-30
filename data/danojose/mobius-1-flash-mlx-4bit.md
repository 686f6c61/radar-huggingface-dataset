# danojose/mobius-1-flash-MLX-4bit

## Resumen

MOBIUS-1 Flash MLX 4-bit es una conversión no oficial a MLX del modelo vllm-sr/mobius-1-flash-INT4, realizada por danojose para su ejecución en Macs con Apple Silicon. El modelo base es un "decision model" con arquitectura loop-transformer y 6,4 GiB de pesos cuantizados a 4 bits, orientado a responder preguntas de clasificación zero-shot con probabilidades calibradas en lugar de generación libre de texto.

La relevancia práctica de esta conversión radica en que traslada un modelo de decisión de 6.912.212.992 pesos cuantizados (layout GPTQ INT4) al formato y los kernels de MLX sin recuantizar: las cifras de los pesos se conservan idénticas y solo se reorganiza su disposición. con una diferencia mediana de 0,0004 en probabilidades frente al código PyTorch original en 52 consultas de prueba.

Es un modelo de nicho con instrucciones muy específicas: no funciona con `mlx-lm`, `mlx-vlm` ni LM Studio, porque requiere el código de carga incluido en el propio repositorio (`mobius_mlx/`), y su `model_type` se ha renombrado a `mobius_qwen3_5` para forzar el error en herramientas que lo interpretarían erróneamente como Qwen3.5.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Loop-transformer (tres bucles de cuatro capas que se ejecutan dos veces con los mismos pesos) |
| Parámetros totales | 6.912.212.992 pesos cuantizados en 4 bits (tamaño del repo: 7,3 GB); recuento de parámetros sin verificar |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantización | 4-bit GPTQ (pesos heredados del INT4 original, reorganizados para MLX sin recuantizar); resto de pesos y encoder de visión en 16 bits |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | MLX safetensors (`library_name: mlx`) |

## Arquitectura y entrenamiento

El modelo base emplea una arquitectura loop-transformer: tres bucles de cuatro capas que se ejecutan dos veces compartiendo Los mismos pesos, seguida de una única lectura del estado y de un ramal (branch) por cada pregunta formulada. El modelo procesa texto, imagen o ambos, y devuelve por cada pregunta y opción una probabilidad (tipo *choice*, *noul* —sí/no— y *score*). El modelo base pertenece a la familia Qwen3.5, según el propio `model_type` renombrado a `mobius_qwen3_5` por el conversor.

No se dispone de información detallada sobre el entrenamiento del modelo original (número de tokens, composición del dataset, uso de RLHF o DPO) en la documentación consultada. La conversión convierte los pesos 4-bit a layout MLX, copia sin modificar el readout, los demás pesos 16-bit y el encoder de visión, y sustituye el código PyTorch de carga por código nuevo escrito para MLX. El código original correspondiente a la revisión `b80dd0a0c4114d877f6028a2162efae7212431e5` de `vllm-sr/mobius-1-flash-INT4`.

## Capacidades

- Clasificación zero-shot multimodal: recibe texto, imagen o ambos y responde preguntas con un número por cada opción.
- Tres tipos de pregunta: *choice* (elección entre opciones con probabilidad), *noul* (sí/no, con la probabilidad de "sí") y *score* (puntuación).
- Procesamiento de imágenes junto al texto (encoder de visión incluido, cargado bajo demanda con `keep_vision=True`).
- Consultas agrupadas: hasta 64 preguntas formuladas a la vez se presentan delante del texto; el autor verifica que la variación por este motivo es de como máximo 0,03 en probabilidad y sin cambiar la respuesta.
- Escritura/doc sin servidor ni API OpenAI: no se incluyen servidor ni endpoint estilo OpenAI.
- Extensiones no incluidas: Extract, Span, Verify, Relation, Box y Track (las seis extensiones del original).
- Formatos no soportados en la conversión: PDF, vídeo y más de una imagen por petición.

## Casos de uso

- Enrutado de solicitudes de soporte al equipo adecuado: con la pregunta de tipo *choice* se obtiene la probabilidad por equipo ("devoluciones", "facturación", etc.) y se puede fijar un umbral de confianza para escalar a revisión humana.
- Triage de clientes enfadados: la pregunta *noul* devuelve la probabilidad de que el cliente esté molesto, lo que permite priorizar colas de atención o activar protocolos de recuperación.
- Clasificación zero-shot de imágenes con texto: la carga conjunta de imagen y pregunta permite evaluar contenidos (por ejemplo, fotografías de producto) sin adiestrar un clasificador nuevo.
- Evaluación de relevancia o toxicidad con puntuación: el tipo *score* permite ordenar contenidos por un criterio numérico calibrado en lugar de generar texto explicativo.
- Experimentos locales en Apple Silicon: investigadores pueden ejecutar el modelo en un Mac de 16 GB de memoria o más, con unos 6 GB de memoria de GPU en pruebas de 50 a 200 preguntas sobre imágenes pequeñas, sin depender de GPUs NVIDIA.
- Prototipado de pipelines de decisión con incertidumbre: al devolver probabilidades por opción, el modelo encaja en cadenas donde la decisión final la toma una regla o un humano en función del umbral confianza.
- Validación comparativa de conversiones: el script y los datos de verificación (52 consultas, 0 respuestas cambiadas) sirven para auditar conversiones MLX frente al original PyTorch.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks propios en la información disponible. El único dato de precisión procede del modelo original: el equipo MOBIUS declara un **92,3 % en Decision Bench** (988 de 1.071) para la build INT4 con su propio motor, y una coincidencia del 99 % con la salida BF16 en 49.971 preguntas. El conversor advierte explícitamente de que esa cifra no se ha medido en esta conversión MLX.

| Prueba del conversor | Resultado |
|---|---|
| Consultas (texto y imagen) | 52 (14 con imagen) |
| Choice / sí-no / score | 18 / 21 / 13 |
| Diferencia mediana en probabilidad | 0,0004 |
| Diferencia máxima en probabilidad | 0,0154 |
| Respuestas modificadas | 0 |

Esta comparación con el código PyTorch original (en CPU) frente a MLX (en GPU Apple) es una prueba pequeña y de consistencia, no una medida de calidad del modelo.

## Requisitos de hardware

- Mac con Apple Silicon y **16 GB de memoria o más** (requisito del autor).
- En pruebas de 50 a 200 preguntas sí/no sobre una imagen pequeña, la memoria de GPU llegó a unos **6 GB**; las imágenes grandes exigen más.
- El tamaño del repo es de 7,3 GB, coherente con los 6,4 GiB de pesos del original y un pequeño sobre coste por archivos auxiliares.
- La tabla de palabras permanece en disco; la parte de visión solo se carga cuando hay imagen (o siempre con `Mobius(folder, keep_vision=True)`).
- Requiere Python 3.10 o superior (comprobado con 3.13 y 3.15) y las dependencias de `requirements.txt` del repositorio.
- Opciones de despliegue: no funciona con ``mlx-lm``, `mlx-vlm` ni LM Studio; solo con el código de carga incluido en `mobius_mlx/`. No se incluye servidor ni API compatible con OpenAI. Nohay datos de throughput para la conversión MLX; el original reporta 309 ms para 64 respuestas sobre un texto en una AMD Instinct MI325X.

## Comparativa con modelos similares

No disponible. La documentación proporcionada solo enlaza con otras cuantizaciones del mismo modelo (BF16, FP8 e INT4 de `vllm-sr`) y no ofrece datos de modelos alternativos de decisión zero-shot para comparar parámetros, contexto o licencia.

## Limitaciones y advertencias

- **No es un modelo generativo convencional**: responde a preguntas de decision con probabilidades; no produce texto libre y no soporta las seis extensiones del original (Extract, Span, Verify, Relation, Box, Track).
- **Carga personalizada obligatoria**: `mlx-lm`, `mlx-vlm` y LM Studio no pueden ejecutarlo. El `model_type` se renombró a `mobius_qwen3_5` para que esas herramientas fallen en lugar de responder mal como si fuera Qwen3.5; no debe intentarse sortearlo.
- **Conversión no oficial**: no está hecha ni revisada por el equipo MOBIUS, y su puntuación de Decision Bench **(no medida)** no debe extrapolarse desde la del INT4 original.
- **Sensibilidad al agrupamiento de preguntas**: hasta 64 preguntas a la vez se colocan delante del texto y pueden variar la probabilidad hasta 0,03 (sin cambiar de respuesta en la comprobación del autor).
- **Sin PDF, vídeo ni múltiples imágenes por petición** en esta conversión.
- **Sesgos e idiomas**: la información consultada no detalla sesgos conocidos ni los idiomas soportados (campo "no disponible"); el enrutado debe validarse con datos propios por idioma.
- **Riesgo de alucinación**: no se aportan datos sobre el comportamiento fuera de distribución ni de calibración en dominios ajenos a Decision Bench.
- **Licencia**: Apache-2.0, igual que la fuente; se mantienen `LICENSE` y `NOTICE` originales. La fotografía de `examples/` es de la NASA (dominio público).
- **Entorno**: requiere Python 3.10+ y entorno virtual con las dependencias del repo; no sobran recursos en Macs de 16 GB si se procesan imágenes grandes.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/danojose/mobius-1-flash-MLX-4bit
- Modelo base: https://huggingface.co/vllm-sr/mobius-1-flash-INT4
- Modelo completo (BF16): https://huggingface.co/vllm-sr/mobius-1-flash
- Cuantización FP8: https://huggingface.co/vllm-sr/mobius-1-flash-FP8
- Demo en Hugging Face Spaces: https://huggingface.co/spaces/vllm-sr/mobius-1-flash
- Colección MOBIUS: https://huggingface.co/collections/vllm-sr/mobius-10-6b29e646abb22c91a84a0556
