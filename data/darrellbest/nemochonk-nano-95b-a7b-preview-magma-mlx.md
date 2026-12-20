# darrellbest/NemoChonk-Nano-95B-A7B-Preview-Magma-MLX

## Resumen

NemoChonk Nano 95B-A7B Preview Magma MLX es una conversión al formato MLX del modelo Mistral 5 Nano Preview (identificador `mistralai/NemoChonk-Nano-95B-A7B-Preview`), desarrollado por Mistral AI en colaboración con NVIDIA. Se trata de un modelo de lenguaje de tipo Mixture of Experts (MoE) con 95.000 millones de parámetros totales y aproximadamente 7.000 millones activos por token, orientado a generación de texto y conversación. Esta variante concreta la publica el usuario `darrellbest` y redistribuye los pesos originales sin cuantización adicional, empaquetados para su uso en el motor MLX de Apple.

El modelo incorpora una cabeza MTP (Multi-Token Prediction) que permite decodificación especulativa, y su arquitectura `nemochonk` requiere el motor MLX de Magma (`magma_mlx`), ya que la librería estándar `mlx-lm` todavía no lo soporta. La versión aquí descrita es solo de texto: no incluye la torre de visión del modelo original.

Su relevancia actual radica en que permite ejecutar un modelo MoE de gran escala en hardware Apple Silicon con cuantización MXFP4 en los expertos enrutados, alcanzando velocidades de decodificación de hasta 62,9 tokens por segundo en un Apple M5 Max con 128 GB de memoria unificada, gracias al borrador MTP.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer MoE (tipo `nemochonk`) con cabeza MTP |
| Parámetros totales | 95B (según identificador del modelo; recuento no verificado) |
| Parámetros activos | ~7B (según identificador A7B) |
| Longitud de contexto | Hasta 1.048.576 tokens (configurado con `--max-context 1048576`) |
| Tipos de cuantización | MXFP4 en expertos enrutados (grupo 32), BF16 en pesos densos y experto compartido, F32 en normas, router y parámetros de estado |
| Idiomas soportados | No disponible |
| Licencia | Mistral 5 Ecosystem Open-Weight License (MIT modificada con condiciones) |
| Formato de pesos | Safetensors (11 shards, 55,8 GiB), MLX |

## Arquitectura y entrenamiento

El modelo es un transformer de tipo Mixture of Experts con 95B parámetros totales y aproximadamente 7B activos por token, según el identificador del repositorio. Incluye una cabeza MTP (`mtp.*`) destinada a decodificación especulativa, lo que permite acelerar la generación prediciendo varios tokens antes de verificarlos. La arquitectura se designa con `model_type: nemochonk` y requiere el motor `magma_mlx`, ya que `mlx-lm` estándar aún no la soporta (PR #2203 pendiente).

En cuanto a la precisión, los expertos enrutados están almacenados en MXFP4 (modo `mxfp4` de MLX, tamaño de grupo 32) repackados de forma bit-exacta respecto a la versión original; los pesos densos y el experto compartido están en BF16, y las normas, el router y los parámetros de estado en F32. El modelo fue preentrenado conjuntamente por Mistral AI y NVIDIA. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO.

## Capacidades

- Generación de texto y conversación multi-turno.
- Razonamiento con niveles configurables de esfuerzo (`reasoning_effort`: low, high y max).
- Decodificación especulativa mediante cabeza MTP (profundidad configurable hasta 3).
- Contexto muy largo, hasta 1.048.576 tokens.
- Capacidad de mezcla de expertos con top-k configurable (recomendado 20 expertos por token).
- Capacidades multilingües: no disponibles (no se especifican idiomas).
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Visión: no incluida (la torre de visión no está en este repositorio).

## Casos de uso

- Procesamiento de documentos extensos: con hasta 1.048.576 tokens de contexto, el modelo puede analizar libros completos, bases de código o transcripciones largas en una sola pasada sin fragmentación, lo que resulta adecuado para tareas de resumen y extracción sobre corpus de gran tamaño.
- Asistente conversacional local en Apple Silicon: al ejecutarse en MLX con cuantización MXFP4, permite desplegar un modelo de 95B en un equipo con memoria unificada de 128 GB, ofreciendo conversaciones privadas sin dependencia de la nube.
- Generación de código asistida con contexto de repositorio: el contexto de un millón de tokens permite incluir múltiples archivos y dependencias en el prompt para tareas de refactorización y explicación de código.
- Razonamiento con esfuerzo configurable: el parámetro `reasoning_effort` (low, high, max) permite ajustar la profundidad de razonamiento según la tarea, útil para problemas matemáticos o de lógica donde se requiere más cómputo.
- Servicio de inferencia con decodificación especulativa: mediante `MAGMA_MLX_SPEC=mtp` y `MAGMA_MLX_SPEC_DEPTH=3` se alcanzan 62,9 tok/s en M5 Max, adecuado para servicios interactivos que requieren baja latencia.
- Evaluación e investigación de arquitecturas MoE: al conservar la precisión original sin cuantización adicional y repackear los expertos de forma bit-exacta, sirve para reproducir resultados de investigación sobre modelos MoE y comparar con la versión GGUF.
- Integración en pipelines de generación de texto con Magma: el servidor `magma-mlx --serve` expone el modelo para su uso programático en aplicaciones de generación de contenido.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

Rendimiento medido en Apple M5 Max, 128 GB, 20 expertos por token:

| Configuración | Decodificación |
|---|---|
| Sin MTP | 38,1 tok/s |
| MTP profundidad 1 | 53,6 tok/s |
| MTP profundidad 2 | 61,0 tok/s |
| MTP profundidad 3 | 62,9 tok/s |

Lectura de prompt: aproximadamente 1.500–1.600 tok/s en 4K–32K tokens. La salida greedy coincide con la de llama.cpp sobre los mismos pesos, salvo en empates cercanos (diferencia media de logprob de aproximadamente 0,01).

## Requisitos de hardware

- VRAM/memoria unificada estimada: el repositorio ocupa 59,9 GB (55,8 GiB de pesos en 11 shards). Se recomienda al menos 64 GB de memoria unificada; las pruebas se realizaron con 128 GB.
- GPU recomendadas: Apple Silicon con memoria unificada amplia (M5 Max con 128 GB es la configuración medida). No se dispone de datos para GPUs NVIDIA (A100, H100, RTX 4090), ya que el formato MLX está orientado a Apple Silicon.
- Cabe en GPU de consumo: sí, en equipos Apple Silicon con 64–128 GB de memoria unificada; no hay datos para GPUs de consumo NVIDIA en formato MLX.
- Opciones de despliegue: `magma-mlx --serve --model <carpeta> --max-context 1048576 --moe-topk 20`; o `magma serve` con configuración MLX. La librería `mlx-lm` estándar no puede cargarlo todavía (PR #2203 pendiente).
- Latencia y throughput: decodificación de 38,1 a 62,9 tok/s según profundidad MTP; lectura de prompt de 1.500–1.600 tok/s en 4K–32K tokens (Apple M5 Max, 128 GB, 20 expertos por token).
- Muestreo recomendado: temperatura 1.0, top_p 1.0, min_p 0.005, `reasoning_effort` en max.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| NemoChonk Nano 95B-A7B Preview Magma MLX (este) | 95B totales / ~7B activos | 1.048.576 | Mistral 5 Ecosystem Open-Weight | MLX safetensors | Hugging Face (108 descargas) |
| mistralai/NemoChonk-Nano-95B-A7B-Preview | 95B totales / ~7B activos | No disponible | Mistral 5 Ecosystem Open-Weight | Safetensors original | Hugging Face (modelo base) |
| darrellbest/NemoChonk-Nano-95B-A7B-Preview-Magma-GGUF | 95B totales / ~7B activos | No disponible | Mistral 5 Ecosystem Open-Weight | GGUF | Hugging Face (origen de esta conversión) |

El modelo base y la versión GGUF comparten arquitectura y parámetros; difieren en el formato de pesos y el motor de ejecución (MLX para Apple Silicon frente a llama.cpp). No se dispone de datos de benchmarks comparativos entre ellos.

## Limitaciones y advertencias

- Solo texto: la torre de visión no está incluida, por lo que no admite entradas de imagen.
- Requiere el motor MLX de Magma (`magma_mlx`); `mlx-lm` estándar no puede cargarlo hasta que se integre el PR #2203.
- Licencia con condiciones: si el usuario o un afiliado opera un negocio de Model-as-a-Service o supera 1.000 millones de USD de ingresos combinados en 12 meses consecutivos, necesita una licencia comercial separada de Mistral AI. Las pruebas internas temporales están exentas.
- Riesgo de alucinación: no se han publicado evaluaciones de fiabilidad; como todo modelo generativo, puede producir contenido incorrecto.
- Idiomas soportados no disponibles: no se especifica cobertura multilingüe.
- Sesgos conocidos: no disponible en la información proporcionada.
- El recuento de parámetros no está verificado y no debe inferirse el tamaño de pesos ni la VRAM a partir del identificador.
- El modelo tiene 108 descargas y 0 likes, lo que indica una adopción muy limitada y poca validación comunitaria.
- La salida greedy puede diferir de llama.cpp en empates cercanos (diferencia media de logprob de aproximadamente 0,01).

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/darrellbest/NemoChonk-Nano-95B-A7B-Preview-Magma-MLX
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Repositorio GGUF de origen: https://huggingface.co/darrellbest/NemoChonk-Nano-95B-A7B-Preview-Magma-GGUF
- Licencia (LICENSE.md en el repositorio): https://huggingface.co/darrellbest/NemoChonk-Nano-95B-A7B-Preview-Magma-MLX/blob/main/LICENSE.md
