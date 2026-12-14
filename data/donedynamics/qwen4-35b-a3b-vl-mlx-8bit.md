# donedynamics/Qwen4-35B-A3B-VL-MLX-8bit

## Resumen

Qwen4-35B-A3B-VL-MLX-8bit es una conversión cuantizada a 8 bits en formato MLX del modelo Qwen4-35B-A3B, un modelo de mezcla de expertos (MoE) de 35.000 millones de parámetros totales con 3.000 millones activos por token, desarrollado por el equipo Qwen de Alibaba. La conversión, realizada por el usuario donedynamics, está optimizada para Apple Silicon y conserva la torre de visión del modelo original, lo que permite tareas de imagen-texto a texto.

El modelo destaca por su ventana de contexto de 1.048.576 tokens, su arquitectura híbrida de atención lineal y dispersa, y la inclusión de una cabeza de predicción multi-token (MTP) para decodificación especulativa. La versión 8-bit ocupa 59,9 GB en disco con 8,5 bits por peso y alcanza 52,2 tok/s en decodificación (47,4 tok/s con prompt de 16K) en un Mac Studio con M3 Ultra, con una perplejidad de 8,92 frente a 8,913 del modelo en bf16.

Es relevante porque demuestra que la cuantización uniforme a 4 bits degrada gravemente esta arquitectura (la perplejidad sube de 8,913 a 11,945), mientras que la receta de 8 bits mantiene prácticamente el rendimiento del bf16 con la mitad del tamaño en disco, facilitando su despliegue en equipos Apple Silicon de gama alta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con atención híbrida lineal/dispersa y cabeza MTP |
| Parametros totales | 35.000 millones (35B) |
| Parametros activos | 3.000 millones (3B) por token |
| Longitud de contexto | 1.048.576 tokens |
| Tipos de cuantizacion | 8-bit (8,5 bits por peso); también disponibles 4-bit, 6-bit y bf16 en el mismo repositorio de builds |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | MLX safetensors (formato nativo de Apple MLX) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B emplea una arquitectura de mezcla de expertos (MoE) con 35.000 millones de parámetros totales y 3.000 millones activos por token, combinando atención lineal y dispersa en un esquema híbrido. Incluye una cabeza de predicción multi-token (MTP) que permite decodificación especulativa: la cabeza propone varios tokens y el modelo completo los verifica en una sola pasada, de modo que los tokens aceptados cuestan un paso en lugar de varios. La conversión a MLX conserva la torre de visión del modelo original para tareas de imagen-texto a texto.

La receta de cuantización a 8 bits es uniforme y, según el autor, ya iguala el rendimiento del bf16 (perplejidad 8,92 frente a 8,913). El autor advierte que la cuantización uniforme a 4 bits con `mlx_lm.convert -q` degrada la perplejidad en un tercio (de 8,913 a 11,945) porque daña módulos pequeños como los mezcladores de hiperconexión que combinan los cuatro flujos residuales; por eso la build de 4 bits mantiene esos módulos en bf16, embeddings y `lm_head` en 8 bits, y grupo de 32 para el resto. No se dispone de datos sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO.

## Capacidades

- Generación de texto conversacional y razonamiento, con modo de pensamiento (etiquetas think) activado por defecto en la plantilla de chat.
- Comprensión de imágenes: pipeline image-text-to-text con torre de visión operativa (verificada con una imagen sintética 640×480: círculo rojo, cuadrado azul, triángulo verde y texto "MLX 2026", 4/4 aciertos).
- Decodificación especulativa mediante cabeza MTP: 198,7 tok/s con MTP frente a 113,2 tok/s sin MTP en M3 Ultra con prompt de 4K y pensamiento desactivado.
- Capacidades multilingües: la prueba de sanidad incluye prompts en turco y ruso, aunque la lista oficial de idiomas no está disponible.
- Generación de código, aritmética, JSON e instrucciones (verificado en la prueba de sanidad 6/6).
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible explícitamente, aunque el contexto de 1M tokens y el modo de pensamiento lo permiten.

## Casos de uso

- Análisis de documentos largos con imágenes: el modelo puede procesar hasta 1.048.576 tokens de contexto, lo que permite ingerir manuales técnicos, informes o expedientes completos con figuras intercaladas y responder preguntas sobre ellos en una sola pasada.
- Asistente de código en local para desarrolladores en Apple Silicon: con 3B parámetros activos por token y 52,2 tok/s en decodificación, es viable como asistente interactivo en un Mac Studio, generando código, JSON y respuestas técnicas sin depender de la nube.
- Automatización de extracción de información de capturas y diagramas: la torre de visión permite describir interfaces, leer texto en imágenes y extraer datos estructurados de capturas de pantalla o diagramas de arquitectura.
- Atención al cliente multi-turno con contexto extenso: la ventana de 1M tokens permite mantener historiales de conversación muy largos y adjuntar imágenes de productos o incidencias sin truncar el contexto.
- Procesamiento por lotes de imágenes con descripción y clasificación: el pipeline image-text-to-text admite múltiples imágenes por prompt mediante marcadores `<|image_pad|>`, adecuado para etiquetado y descripción automatizada de catálogos.
- Investigación y prototipado de modelos MoE en local: al ser una conversión MLX con receta documentada y scripts de conversión públicos, sirve para estudiar el efecto de la cuantización en arquitecturas MoE híbridas sin necesidad de GPUs NVIDIA.
- Razonamiento con modo de pensamiento para tareas matemáticas y lógicas: la plantilla de chat razona por defecto antes de responder, útil para problemas que requieren cadena de pensamiento, siempre que se ajuste `max_tokens` para no truncar la respuesta.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. El autor proporciona mediciones propias de perplejidad, velocidad y memoria en un Mac Studio con Apple M3 Ultra (512 GB, macOS 26.5.2, mlx 0.32.5), con decodificación greedy de 128 tokens y perplejidad sobre 64 muestras fijas de 512 tokens:

| Build | Tamano | Decode | Decode @16K | Prefill @16K | Memoria pico | Perplejidad | Sanity |
|---|---|---|---|---|---|---|---|
| 4bit | 36,6 GB | 61,4 tok/s | 55,1 tok/s | 2604,9 tok/s | 39,2 GB | 8,926 (+0,013) | 6/6 |
| 6bit | 46,1 GB | 53,3 tok/s | 48,2 tok/s | 2537,0 tok/s | 48,7 GB | 8,923 (+0,010) | 6/6 |
| 8bit | 59,9 GB | 52,2 tok/s | 47,4 tok/s | 2597,0 tok/s | 62,5 GB | 8,92 (+0,007) | 6/6 |
| bf16 | 112,0 GB | 46,6 tok/s | 42,7 tok/s | 2606,6 tok/s | 114,4 GB | 8,913 (+0,000) | 6/6 |

El bf16 de referencia tiene una perplejidad de 8,913 ± 0,151, por lo que diferencias inferiores a un error estándar son ruido. Con MTP activado en oMLX, la decodificación alcanza 198,7 tok/s (frente a 113,2 tok/s sin MTP) en M3 Ultra con prompt de 4K y pensamiento desactivado.

## Requisitos de hardware

- VRAM/memoria unificada estimada: 62,5 GB de pico a 16K de contexto para la build 8-bit (59,9 GB en disco); la build 4-bit requiere 39,2 GB de pico y la bf16 114,4 GB.
- GPU recomendadas: Apple Silicon de gama alta con memoria unificada abundante; las mediciones se hicieron en Mac Studio con M3 Ultra y 512 GB. No está pensado para GPUs NVIDIA (formato MLX).
- Cabe en consumer GPU: no en GPUs NVIDIA consumer; en Apple Silicon, requiere equipos con al menos ~64 GB de memoria unificada para la build 8-bit a 16K de contexto (la 4-bit cabe desde ~40 GB).
- Opciones de despliegue: `mlx-lm` (rama `qwen4-moe-vision` del PR ml-explore/mlx-lm#2141, con `trust_remote_code` para el tokenizer) y oMLX (con soporte de la cabeza MTP). La versión publicada de mlx-lm 0.32.2 no reconoce la arquitectura `qwen4_moe`.
- Latencia y throughput: 52,2 tok/s de decodificación y 2597 tok/s de prefill a 16K en M3 Ultra; 198,7 tok/s con MTP en prompt de 4K.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Rendimiento |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-VL-MLX-8bit | 35B totales / 3B activos | 1.048.576 | Apache 2.0 | Hugging Face (MLX) | Perplejidad 8,92; 52,2 tok/s en M3 Ultra |
| Qwen4-35B-A3B-VL-MLX-4bit | 35B totales / 3B activos | 1.048.576 | Apache 2.0 | Hugging Face (MLX) | Perplejidad 8,926; 61,4 tok/s; 36,6 GB |
| Qwen4-35B-A3B-VL-MLX-bf16 | 35B totales / 3B activos | 1.048.576 | Apache 2.0 | Hugging Face (MLX) | Perplejidad 8,913; 46,6 tok/s; 112 GB |
| Qwen/Qwen4-35B-A3B (base) | 35B totales / 3B activos | 1.048.576 | Apache 2.0 | Hugging Face | Modelo original sin cuantizar en MLX |

No se dispone de datos de modelos comparables de otros fabricantes en la información proporcionada.

## Limitaciones y advertencias

- La versión publicada de `mlx-lm` (0.32.2) no soporta la arquitectura `qwen4_moe`; es necesario instalar la rama del PR ml-explore/mlx-lm#2141 fijada a un commit concreto, lo que supone una dependencia frágil para producción.
- El tokenizer es código remoto: hay que pasar `trust_remote_code`, con el riesgo de seguridad que implica ejecutar código del repositorio.
- El modo de pensamiento está activado por defecto en la plantilla de chat; con `max_tokens` pequeño se puede devolver solo razonamiento sin respuesta. Hay que pasar `enable_thinking=False` para respuestas directas.
- La cuantización uniforme a 4 bits degrada la perplejidad en un tercio; si se usa la build 4-bit debe emplearse la receta específica del autor, no `mlx_lm.convert -q`.
- La build 8-bit requiere ~62,5 GB de memoria a 16K de contexto, lo que excluye equipos Apple Silicon de gama media.
- Riesgo de alucinación: no se han publicado evaluaciones de fiabilidad ni de sesgos; los benchmarks de sanity son pruebas de subcadena muy limitadas (6 prompts).
- La lista de idiomas soportados no está disponible; solo se verificaron prompts en turco y ruso en la prueba de sanidad.
- Licencia Apache 2.0: permite uso comercial, pero el modelo base y la conversión deben cumplir las condiciones de atribución.
- Las mediciones son ejecuciones únicas en una sola máquina y el propio autor las describe como una guía, no como una suite de benchmarks.

## Enlaces

- Hugging Face: https://huggingface.co/donedynamics/Qwen4-35B-A3B-VL-MLX-8bit
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Build 4-bit: https://huggingface.co/donedynamics/Qwen4-35B-A3B-VL-MLX-4bit
- Build 6-bit: https://huggingface.co/donedynamics/Qwen4-35B-A3B-VL-MLX-6bit
- Build bf16: https://huggingface.co/donedynamics/Qwen4-35B-A3B-VL-MLX-bf16
- PR de mlx-lm para soporte qwen4_moe: https://github.com/ml-explore/mlx-lm/pull/2141
- Script de conversión: https://github.com/devrim-1283/donelabs-mlx-builds/blob/master/scripts/convert_qwen4.py
- Harness y resultados: https://github.com/devrim-1283/donelabs-mlx-builds/tree/master/scripts y https://github.com/devrim-1283/donelabs-mlx-builds/tree/master/results
