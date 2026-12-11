# donedynamics/Qwen4-35B-A3B-Uncensored-VL-MLX-4bit

## Resumen

Qwen4-35B-A3B-Uncensored-VL-MLX-4bit es una conversión cuantizada a 4 bits en formato MLX del modelo OpenUncensored/Qwen4-35B-A3B-Uncensored, que a su vez es una edición con el mecanismo de rechazo ablacionado del Qwen/Qwen4-35B-A3B de Alibaba. El modelo está pensado para ejecutarse en Apple Silicon (familias M1 a M4) mediante la librería mlx-lm, y conserva la torre de visión del original, por lo que acepta entradas de imagen y texto.

Se trata de un transformer de tipo mezcla de expertos (MoE) con 57.840 millones de parámetros totales según los safetensors del repositorio, de los cuales aproximadamente 3.000 millones se activan por token (de ahí la denominación A3B). Mantiene una ventana de contexto de 1.048.576 tokens y añade una cabeza de predicción multi-token (MTP) que permite decodificación especulativa y acelera la generación.

La relevancia de esta ficha radica en que documenta una receta de cuantización no uniforme (4,5 bits por peso de media) que preserva la calidad del modelo bf16 con una perplexity de 9,098 frente a 9,035 del original, y en que mide explícitamente la tasa de rechazo a cada precisión, algo que la edición base no había verificado. El repositorio tiene licencia Apache 2.0 y está publicado por donedynamics.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con atención completa, torre de visión y cabeza de predicción multi-token (MTP); arquitectura `qwen4_moe` |
| Parametros totales | 57.840.380.563 |
| Parametros activos | Aproximadamente 3.000 millones por token |
| Longitud de contexto | 1.048.576 tokens |
| Tipos de cuantizacion | 4 bits mixto (4,5 bits por peso de media): embeddings y `lm_head` a 8 bits, mezcladores de hiperconexión y torre de visión en bf16, resto a 4 bits con group size 32. Existen también builds 6 bits, 8 bits y bf16 |
| Idiomas soportados | No disponible en la información proporcionada (la model card menciona pruebas en turco y ruso, pero no una lista oficial) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors en formato MLX (librería `mlx`), 4 bits; tamaño en disco 37,2 GB (36,6 GB según la tabla de builds) |
| Pipeline | image-text-to-text |
| Tamaño del repositorio | 73,7 GB |
| Descargas | 410 |
| Likes | 1 |
| Fecha de creación | 2026-12-05 |
| Fecha de actualización | 2026-12-10 |

## Arquitectura y entrenamiento

El modelo es un transformer de mezcla de expertos con cuatro flujos residuales combinados mediante mezcladores de hiperconexión, una torre de visión para entrada de imágenes y una cabeza de predicción multi-token (MTP) compuesta por una capa MoE y 31 tensores, publicada por Qwen el 2026-12-07. La edición Uncensored se obtiene mediante ablación del mecanismo de rechazo sobre el modelo base Qwen4-35B-A3B, sin que la información disponible detalle el conjunto de datos ni el procedimiento exacto de ablación.

La receta de cuantización es el aspecto técnico más destacable: una cuantización uniforme a 4 bits con group size 64 degrada la perplexity de 8,913 a 11,945, por lo que los editores mantienen en bf16 los mezcladores de hiperconexión (que aportan poco ahorro de tamaño pero concentran el daño), suben embeddings y `lm_head` a 8 bits y usan group size 32 en el resto. El resultado es una perplexity de 8,926 con 33 GB, prácticamente idéntica al bf16. La torre de visión también se mantiene en bf16 porque la primera versión VL cuantizada malinterpretaba formas geométricas.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo etapas de RLHF o DPO en el modelo original.

## Capacidades

- Generación de texto conversacional multi-turno con ventana de contexto de hasta 1.048.576 tokens.
- Razonamiento con modo de pensamiento (thinking mode) activado por defecto en la plantilla de chat; puede desactivarse con `enable_thinking=False` para respuestas directas.
- Comprensión de imágenes: la torre de visión se conserva y el modelo procesa tokens `<|image_pad|>` intercalados con texto.
- Generación de código, matemáticas y respuestas estructuradas en JSON (verificado en las pruebas de sanidad con 6/6 aciertos).
- Capacidades multilingües parciales: la model card cita pruebas en turco y ruso, aunque no hay lista oficial de idiomas.
- Decodificación especulativa mediante la cabeza MTP, que eleva el throughput de 117,3 a 213,8 tok/s en M3 Ultra.
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada, aunque el contexto de 1M tokens lo hace viable.

## Casos de uso

- Asistente conversacional local en Mac: el modelo cabe en 39,2 GB de memoria a 16K de contexto, por lo que un Mac Studio con 64 GB o más puede ejecutarlo íntegramente en local sin conexión, con 61 tok/s de decodificación.
- Análisis de documentos largos: con 1.048.576 tokens de contexto se pueden procesar libros completos, expedientes o bases de código en una sola pasada, algo útil para resumen y extracción de entidades en entornos con requisitos de privacidad.
- Procesamiento de imágenes en flujo local: la torre de visión permite clasificar, describir o extraer texto de capturas, diagramas y fotografías sin enviar datos a la nube, adecuado para auditoría interna o investigación.
- Generación de código asistida: las pruebas de sanidad confirman respuestas correctas en tareas de código y JSON; puede integrarse en editores o scripts de automatización sobre Apple Silicon.
- Investigación sobre alineación y seguridad: al ser una edición con el rechazo ablacionado y con tasas de rechazo medidas por precisión, sirve para estudiar cómo la cuantización afecta a los comportamientos de negativa en modelos abiertos.
- Prototipado rápido en portátiles Apple: con 37,2 GB en disco y soporte MLX, un MacBook Pro con 48 GB de memoria unificada puede ejecutar el build de 4 bits para demos y validación de ideas antes de desplegar en servidores.
- Evaluación comparativa de cuantizaciones: los builds 4, 6, 8 bits y bf16 publicados por el mismo autor permiten medir el impacto de la precisión en perplexity, velocidad y calidad de visión sobre el mismo hardware.

## Benchmarks y rendimiento

Los datos publicados son mediciones del propio autor en un Mac Studio con Apple M3 Ultra, 512 GB de memoria, macOS 26.5.2 y mlx 0.32.5. La decodificación es generación greedy de 128 tokens y la perplexity se calcula sobre 64 muestras fijas de 512 tokens.

| Build | Tamano | Decode | Decode @16K | Prefill @16K | Memoria pico | Perplexity | Sanity |
|---|---|---|---|---|---|---|---|
| 4bit | 36,6 GB | 61,0 tok/s | 54,9 tok/s | 2604,7 tok/s | 39,2 GB | 9,098 (+0,063) | 6/6 |
| 6bit | 46,1 GB | 53,5 tok/s | 48,2 tok/s | 2537,4 tok/s | 48,7 GB | 9,033 (-0,002) | 6/6 |
| 8bit | 59,9 GB | 52,2 tok/s | 47,3 tok/s | 2594,1 tok/s | 62,5 GB | 8,993 (-0,042) | 6/6 |
| bf16 | 112,0 GB | 46,9 tok/s | 42,9 tok/s | 2603,0 tok/s | 114,4 GB | 9,035 (+0,000) | 6/6 |

Con la cabeza MTP activa, la decodificación alcanza 213,8 tok/s en M3 Ultra con prompt de 4K y thinking desactivado (frente a 117,3 tok/s sin MTP). La perplexity de referencia bf16 de esta familia es 9,035 ± 0,153, por lo que diferencias inferiores a un error estándar se consideran ruido.

En la prueba de visión sintética (imagen 640×480 con círculo rojo, cuadrado azul, triángulo verde y el texto "MLX 2026") el build de 4 bits obtiene 4/4. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM o memoria unificada: 39,2 GB de pico a 16K de contexto para el build de 4 bits; 37,2 GB en disco.
- GPU recomendadas: Apple Silicon de gama alta, especialmente M3 Ultra y M4 Max con 64 GB o más de memoria unificada. No está pensado para GPU NVIDIA ni AMD.
- ¿Cabe en GPU de consumo? Solo en equipos Apple con memoria unificada suficiente: un MacBook Pro con 48 GB puede ejecutarlo con contexto moderado; con 36 GB o menos no es viable.
- Opciones de despliegue: mlx-lm (rama `qwen4-moe-vision`, PR ml-explore/mlx-lm#2141) y el runtime oMLX; requiere `pip install "git+https://github.com/jundot/mlx-lm@9e1accb772d078c8702a5173b0ba4dfc3d50d030" tiktoken xgrammar` y `trust_remote_code=True`.
- Latencia y throughput: 61 tok/s de decodificación y 2604,7 tok/s de prefill a 16K en M3 Ultra; 213,8 tok/s con MTP.
- Limitación importante: la versión publicada de mlx-lm (0.32.2 en el momento de la publicación) no reconoce la arquitectura `qwen4_moe`; es necesario usar la rama parcheada hasta que se fusione el PR.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Uncensored-VL-MLX-4bit | 57,8B totales, ~3B activos | 1.048.576 | Apache 2.0 | Hugging Face, MLX | Build 4 bits con visión y MTP; 61 tok/s en M3 Ultra |
| OpenUncensored/Qwen4-35B-A3B-Uncensored | ~35B (denominación), ~3B activos | 1M (heredado) | Apache 2.0 | Hugging Face | Modelo base sin cuantizar del que deriva esta ficha; sin medición de tasa de rechazo publicada |
| Qwen/Qwen4-35B-A3B | ~35B, ~3B activos | 1M | Apache 2.0 | Hugging Face | Modelo original de Alibaba con rechazo intacto; referencia de calidad bf16 (perplexity 9,035) |

No se dispone de datos de benchmarks comparativos con otros modelos de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- El modelo es una edición con el rechazo ablacionado: puede generar contenido que el modelo original rechazaría. No se recomienda su uso en producción orientada al público sin filtros adicionales.
- La tasa de rechazo se mide en la model card, pero la información disponible no detalla el conjunto de pruebas ni los resultados numéricos concretos; conviene revisar el repositorio antes de desplegar.
- Riesgo de alucinación inherente a los modelos de lenguaje; la ventana de 1M tokens no elimina errores de atribución en documentos largos.
- La cuantización a 4 bits introduce una degradación pequeña pero medible (perplexity +0,063 frente a bf16); para tareas sensibles a la precisión se recomienda el build de 6 u 8 bits.
- Dependencia de una rama no fusionada de mlx-lm: la API puede cambiar y el soporte oficial no está garantizado hasta que se integre el PR.
- El modo de pensamiento está activado por defecto en la plantilla de chat; con `max_tokens` bajo se puede devolver solo razonamiento y ninguna respuesta final.
- No hay lista oficial de idiomas soportados; el rendimiento en castellano no está verificado en la información disponible.
- Licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantías sobre el comportamiento del modelo ni sobre el cumplimiento normativo en aplicaciones sensibles.
- El repositorio tiene 410 descargas y 1 like, lo que indica una validación comunitaria muy limitada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/donedynamics/Qwen4-35B-A3B-Uncensored-VL-MLX-4bit
- Modelo base: https://huggingface.co/OpenUncensored/Qwen4-35B-A3B-Uncensored
- Modelo original de Qwen: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Build 6 bits: https://huggingface.co/donedynamics/Qwen4-35B-A3B-Uncensored-VL-MLX-6bit
- Build 8 bits: https://huggingface.co/donedynamics/Qwen4-35B-A3B-Uncensored-VL-MLX-8bit
- Build bf16: https://huggingface.co/donedynamics/Qwen4-35B-A3B-Uncensored-VL-MLX-bf16
- Pull request de soporte `qwen4_moe` en mlx-lm: https://github.com/ml-explore/mlx-lm/pull/2141
- Rama parcheada de mlx-lm: https://github.com/jundot/mlx-lm/tree/qwen4-moe-vision
- Script de conversión: https://github.com/devrim-1283/donelabs-mlx-builds/blob/master/scripts/convert_qwen4.py
- Scripts de medición: https://github.com/devrim-1283/donelabs-mlx-builds/tree/master/scripts
- Resultados crudos: https://github.com/devrim-1283/donelabs-mlx-builds/tree/master/results
