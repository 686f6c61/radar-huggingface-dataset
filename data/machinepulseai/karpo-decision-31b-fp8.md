# MachinePulseAI/karpo-decision-31B-FP8

## Resumen

Karpo Decision 31B FP8 es una versión cuantizada en FP8 del modelo karpo-decision-31B, desarrollado por MachinePulseAI. No es un modelo generativo de propósito general: es un modelo de decisión tipada ("typed decision") que responde a peticiones con una de tres formas: una elección entre opciones, un "noul" o una puntuación. Se construye sobre google/gemma-4-31B-it como base y se distribuye bajo licencia Apache 2.0.

La relevancia de esta variante concreta es práctica: reduce el tamaño de descarga de 62,6 GB a 33,3 GB y el pico de memoria en servicio de 83,9 GB a 52,1 GB, manteniendo respuestas prácticamente idénticas al modelo BF16 original. Está pensada para GPUs con tensor cores FP8 (compute capability 8.9 o superior: Ada, Hopper, Blackwell), y el código de inferencia rechaza su ejecución en hardware que no cumpla ese requisito.

El modelo declara 31.273.088.876 parámetros reales según los safetensors. La model card no detalla la longitud de contexto oficial más allá de mencionar peticiones de hasta 32.768 tokens, y no publica información sobre idiomas soportados. Su ecosistema de uso es específico: requiere el paquete `karpo-decision` y el kit Decision Index, y cargarlo como un modelo de chat convencional no reproduce sus respuestas.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (base Gemma 4), con decodificador de texto de 60 capas y torre de visión; cuantización FP8 sobre proyecciones lineales |
| Parámetros totales | 31.273.088.876 |
| Parámetros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible como cifra oficial; la model card menciona peticiones de hasta 32.768 tokens |
| Tipos de cuantización | FP8 (e4m3 en pesos, escalas float32 por fila de salida); resto en BF16/FP32 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 (con la licencia Gemma 4 subyacente en `licenses/Gemma-4-LICENSE`) |
| Formato de pesos | safetensors con compressed-tensors (`float-quantized`), `quantization_config` en `config.json` |

## Arquitectura y entrenamiento

El modelo parte de una arquitectura transformer decoder-only heredada de Gemma 4, con 60 capas de decodificador de texto y una torre de visión, lo que explica la etiqueta `image-text-to-text`. La cuantización FP8 se aplica a todas las proyecciones lineales de esas 60 capas (q, k, v, o, gate, up, down): pesos en e4m3 con una escala float32 por fila de salida y activaciones escaladas por fila a medida que llegan. Quedan en BF16 los embeddings de tokens, las normas, los escalares de capa y la torre de visión; la readout permanece en FP32, y el tokenizador y la configuración de decisión no se modifican.

La cuantización se generó con `python -m karpo_decision.quantize <karpo-decision-31B> <out> --scheme fp8` sin calibración. Según la model card, los pesos y escalas son exactamente los que la ruta `--fp8` del código de inferencia calcula desde el checkpoint BF16 en carga, por lo que este checkpoint responde de forma idéntica a esa ruta. No se documentan en la información disponible datos sobre tokens de entrenamiento, composición del dataset ni etapas de RLHF o DPO del modelo base.

## Capacidades

- Decisión tipada: responde con una elección entre opciones, un "noul" o una puntuación, según el esquema de decisión configurado.
- Procesamiento de imagen y texto: la etiqueta `image-text-to-text` y la torre de visión en BF16 indican entrada multimodal.
- Clasificación de texto: el pipeline declarado es `text-classification`.
- Razonamiento y conocimiento evaluados mediante el Decision Index 0.3, que agrega 37 benchmarks en cinco áreas (conocimiento y razonamiento, comprensión del lenguaje, recuperación y clasificación, herramientas y automatización, artes y gusto humano).
- No se documenta soporte de tool calling ni de function calling en la información disponible.
- No se documenta modo thinking ni capacidades de audio.
- Capacidades multilingües: no disponibles en la información proporcionada.

## Casos de uso

- Enrutamiento de peticiones en pipelines de decisión: el modelo puede elegir entre opciones predefinidas (por ejemplo, qué herramienta o rama de un flujo activar) devolviendo una elección tipada, lo que encaja con su naturaleza de clasificador de decisión y con la suite de evaluación orientada a herramientas y automatización (88,33 en esa área).
- Clasificación de tickets y solicitudes: dado un texto de entrada, el modelo puede asignar una categoría o puntuación de prioridad; su pipeline `text-classification` y el rendimiento en recuperación y clasificación (76,44) lo hacen adecuado para este tipo de tareas.
- Moderación o filtrado con puntuación: la salida de tipo score permite umbralizar decisiones (aceptar, rechazar, escalar) en lugar de generar texto libre.
- Procesamiento de documentos con imagen: gracias a la torre de visión, puede recibir pares imagen-texto para decidir sobre contenido escaneado o capturas, siempre que la petición quepa en el límite práctico de 32.768 tokens.
- Evaluación comparativa interna: el kit Decision Index permite ejecutar el modelo contra la suite pública de 140.178 peticiones para medir su comportamiento antes de desplegarlo, algo útil como paso de validación en CI.
- Servicio de decisión de baja latencia: con 92 ms de mediana por petición en una RTX PRO 6000 Blackwell y 6.994 tokens/s con 8 clientes concurrentes, es viable como servicio síncrono en un endpoint HTTP dedicado.
- Despliegue en GPUs de 48-80 GB: al reducir el pico de memoria a 52,1 GB, permite servir el modelo en hardware que no admitiría la versión BF16 (83,9 GB).

## Benchmarks y rendimiento

Resultados declarados por el autor en la model card (no verificados de forma independiente), sobre la suite pública Decision Index 0.3 con 140.178 peticiones puntuadas:

| Modelo | Índice público | Conocimiento y razonamiento | Comprensión del lenguaje | Recuperación y clasificación | Herramientas y automatización | Artes y gusto humano |
|---|---|---|---|---|---|---|
| karpo-decision-31B (BF16) | 75,05 | 65,46 | 76,78 | 76,42 | 88,39 | 68,21 |
| karpo-decision-31B-FP8 | 75,12 | 65,74 | 76,78 | 76,44 | 88,33 | 68,35 |
| Diferencia FP8 − BF16 | +0,07 (−0,05 a +0,21) | +0,28 (−0,05 a +0,68) | 0,00 (−0,24 a +0,23) | +0,02 (−0,17 a +0,20) | −0,06 (−0,24 a +0,12) | +0,14 (−0,29 a +0,43) |

Según el autor, ninguna área difiere de BF16 más allá de su intervalo de confianza; el 97,87% de las peticiones respondidas conservan la respuesta principal de cada pregunta y el 0,99% cambian su respuesta principal.

Rendimiento medido en una NVIDIA RTX PRO 6000 Blackwell (96 GB):

| Métrica | BF16 | FP8 |
|---|---|---|
| Tamaño de descarga | 62,6 GB | 33,3 GB |
| Pico de memoria GPU en servicio (hasta 32.768 tokens por pasada) | 83,9 GB | 52,1 GB |
| Latencia, una petición a la vez (mediana / media) | 121 / 609 ms | 92 / 417 ms |
| Throughput, 8 clientes concurrentes | 4.807 tokens/s | 6.994 tokens/s |

## Requisitos de hardware

- GPU con tensor cores FP8 obligatoria: compute capability 8.9 o superior (Ada, Hopper, Blackwell). El código rechaza su ejecución en hardware inferior.
- Pico de memoria en servicio: 52,1 GB con FP8 (frente a 83,9 GB en BF16), para pasadas de hasta 32.768 tokens.
- GPU recomendadas: NVIDIA RTX PRO 6000 Blackwell (96 GB, la usada en las mediciones), así como GPUs Ada/Hopper/Blackwell con al menos ~52 GB disponibles; no cabe en GPUs de consumo de 24 GB.
- Despliegue: paquete `karpo-decision` (Python 3.12 o superior) con API Python (`Decider.from_pretrained`) y servidor HTTP (`torchrun ... -m karpo_decision.serve.server`). El endpoint `GET /healthz` informa `weights: fp8`.
- No compatible con el flag `--fp8` (el checkpoint ya está en FP8) ni con el backend MLX.
- Latencia y throughput estimados: 92 ms de mediana y 417 ms de media por petición individual; 6.994 tokens/s con 8 clientes concurrentes en la GPU de referencia.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Índice Decision 0.3 | Licencia | Formato |
|---|---|---|---|---|---|
| karpo-decision-31B-FP8 | 31,27 B | hasta 32.768 tokens por petición (no oficial) | 75,12 | Apache 2.0 | safetensors FP8 (compressed-tensors) |
| karpo-decision-31B (BF16) | 31,27 B | hasta 32.768 tokens por petición (no oficial) | 75,05 | Apache 2.0 | safetensors BF16 |
| google/gemma-4-31B-it | no disponible en la información | no disponible | no disponible | Gemma 4 (Apache 2.0 según la model card) | no disponible |

No se dispone en la información proporcionada de otros modelos de decisión comparables con métricas del Decision Index 0.3.

## Limitaciones y advertencias

- Requiere hardware con tensor cores FP8; no funciona en GPUs anteriores a Ada ni en el backend MLX.
- Cargarlo como un modelo de chat convencional no reproduce sus respuestas: necesita el código de inferencia `karpo-decision` y su configuración de decisión.
- Los resultados del Decision Index son una ejecución propia del autor y están marcados como no verificados (`verified: false`).
- El modelo base es una versión modificada de google/gemma-4-31B-it y queda sujeto también a la licencia Gemma 4, cuyo texto se incluye en `licenses/Gemma-4-LICENSE`; conviene revisarla antes de uso comercial.
- La model card no documenta idiomas soportados ni sesgos conocidos; no hay información disponible sobre riesgos de alucinación específicos, aunque al ser un modelo de decisión tipada el riesgo se traslada a elecciones o puntuaciones incorrectas.
- Límite práctico de contexto: la model card menciona peticiones de hasta 32.768 tokens; en la ejecución de referencia 11 peticiones quedaron sin soporte por superar ese tamaño.
- El repositorio no registra descargas ni likes en el momento de la consulta, por lo que no hay validación de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/MachinePulseAI/karpo-decision-31B-FP8
- Modelo base: https://huggingface.co/MachinePulseAI/karpo-decision-31B
- Revisión del modelo base: https://huggingface.co/MachinePulseAI/karpo-decision-31B/tree/1058445af377a288a9f0100adae06bd577ef9ce2
- Modelo original de Google: https://huggingface.co/google/gemma-4-31B-it
- Licencia Gemma 4: https://ai.google.dev/gemma/docs/gemma_4_license
- Código de inferencia: https://github.com/machinepulse-ai/karpo-decision
- Kit Decision Index: https://github.com/apolinario/decision-index
- Librería compressed-tensors: https://github.com/neuralmagic/compressed-tensors
