# donedynamics/Qwen4-35B-A3B-VL-MLX-6bit

## Resumen

Qwen4-35B-A3B-VL-MLX-6bit es una conversión a 6 bits para Apple Silicon (formato MLX) del modelo Qwen4-35B-A3B, desarrollado por el equipo Qwen de Alibaba. Realizada por el usuario donedynamics, esta versión conserva la torre de visión del modelo original y está pensada para ejecutarse de forma local en Macs con Apple Silicon mediante la librería mlx-lm.

El modelo base es un mixture-of-experts de 35.000 millones de parámetros (unos 56.000 millones de pesos en safetensors según el repositorio), con solo 3.000 millones activos por token, ventana de contexto de 1.048.576 tokens y atención híbrida lineal/escasa. Resuelve el problema habitual de las cuantizaciones uniformes, que en esta arquitectura degradan gravemente la perplejidad al cuantizar los mezcladores de hiperconexiones; esta variante a 6 bits es uniforme y, según el autor, ya iguala el rendimiento del modelo en bf16.

Es relevante porque permite ejecutar un modelo multimodal (texto e imagen) con contexto de un millón de tokens a más de 50 tokens por segundo en un Mac Studio M3 Ultra, con memoria pico de 48,7 GB, algo inviable en la mayoría de configuraciones locales convencionales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer mixture-of-experts (qwen4_moe) con atención híbrida lineal/escasa y torre de visión |
| Parametros totales | 55.964.571.376 (dato real de safetensors); 35 B según denominación |
| Parametros activos | 3 B por token (MoE) |
| Longitud de contexto | 1.048.576 tokens |
| Tipos de cuantizacion | 6 bits, tamaño de grupo 64 (existen variantes 4bit, 8bit y bf16 del mismo autor) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (MLX) |

## Arquitectura y entrenamiento

La arquitectura es un transformer mixture-of-experts etiquetado como `qwen4_moe`, con 35 B de parámetros totales y 3 B activos por token, lo que permite latencias bajas manteniendo la capacidad de un modelo grande. Incorpora atención híbrida lineal/escasa, lo que hace viable el contexto de un millón de tokens, y cuatro flujos residuales combinados mediante mezcladores de hiperconexiones (hyper-connection mixers). El modelo base conserva la torre de visión para procesamiento de imágenes. El modelo original incluye una cabecera de multi-token prediction (MTP) para decodificación especulativa, pero los 31 tensores correspondientes no se han convertido en esta versión, por lo que no está disponible la decodificación especulativa desde la propia cabecera del modelo.

No se dispone de información sobre los datos de entrenamiento del modelo base en la documentación proporcionada. Esta variante es una conversión cuantizada, sin entrenamiento adicional. El proceso de conversión usa `mlx_lm.convert` con 6 bits y grupo 64; a diferencia de la variante 4-bit (que mantiene en bf16 los mezcladores de hiperconexiones y embeddings en 8 bits), la versión a 6 bits es uniforme y, según mediciones del autor, coincide con la perplejidad del bf16 (8,923 frente a 8,913). El tokenizador es código remoto (tiktoken) y requiere `trust_remote_code`.

## Capacidades

- Generación de texto conversacional con modo de razonamiento (thinking mode) activado por defecto en la plantilla de chat, desactivable con `enable_thinking=False`.
- Comprensión de imágenes: pipeline image-text-to-text; en una prueba con una imagen sintética (círculo rojo, cuadrado azul, triángulo verde y texto "MLX 2026") detectó los cuatro elementos correctamente.
- Contexto extremadamente largo (1.048.576 tokens) gracias a la atención híbrida lineal/escasa.
- Soporte multiimagen: cada marcador `<|image_pad|>` admite una imagen pasada con `--image`, en orden.
- Razonamiento multi-turno mediante chat template estándar (`apply_chat_template`).
- No hay datos publicados sobre tool calling, agentes ni matemáticas avanzadas en la información disponible.

## Casos de uso

- Análisis de documentos largos con imágenes: la ventana de un millón de tokens permite procesar informes, contratos o corpus extensos completos sin fragmentar, en un Mac con memoria unificada suficiente.
- Asistentes locales multimodales: el pipeline image-text-to-text permite construir aplicaciones que describen, clasifican o responden preguntas sobre imágenes sin enviar datos a la nube.
- Atención al cliente automatizada: la arquitectura MoE con 3 B activos ofrece respuestas rápidas (53 tok/s en M3 Ultra) en conversaciones multi-turno con historial extenso.
- Procesamiento por lotes de imágenes: el soporte de múltiples marcadores de imagen por prompt facilita pipelines de indexación o moderación de contenido visual.
- Razonamiento con control de coste: el thinking mode puede desactivarse para respuestas directas y rápidas, o dejarse activo para tareas que requieren deliberación.
- Desarrollo y prueba en hardware Apple: al ser una conversión MLX nativa, es adecuada para prototipado local en macOS sin GPUs NVIDIA, con despliegue vía mlx-lm.
- Generación de código y datos estructurados: las comprobaciones de sanidad del autor incluyen generación de código y JSON, verificadas correctamente.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandarizados (MMLU, HumanEval, GSM8K, etc.) para este modelo en la información disponible. El autor sí publica mediciones propias (una sola máquina, guía no benchmark):

| Build | Tamaño | Decode | Decode @16K | Prefill @16K | Memoria pico | Perplejidad |
|---|---|---|---|---|---|---|
| 4bit | 36,6 GB | 61,4 tok/s | 55,1 tok/s | 2.604,9 tok/s | 39,2 GB | 8,926 |
| 6bit (esta ficha) | 46,1 GB | 53,3 tok/s | 48,2 tok/s | 2.537,0 tok/s | 48,7 GB | 8,923 |
| 8bit | 59,9 GB | 52,2 tok/s | 47,4 tok/s | 2.597,0 tok/s | 62,5 GB | 8,92 |
| bf16 | 112,0 GB | 46,6 tok/s | 42,7 tok/s | 2.606,6 tok/s | 114,4 GB | 8,913 |

Perplejidad medida sobre 64 muestras de 512 tokens en contexto; el bf16 del modelo base es 8,913 ± 0,151. La versión a 6 bits es esencialmente indistinguible del bf16.

## Requisitos de hardware

- Memoria estimada: 48,7 GB de pico a 16K de contexto para la variante 6-bit (46,1 GB en disco); el contexto completo de 1 M de tokens exigirá sustancialmente más memoria por la caché KV.
- Hardware verificado: Mac Studio con Apple M3 Ultra y 512 GB de memoria unificada, macOS 26.5.2, mlx 0.32.5.
- Cabe en Macs Apple Silicon con al menos 64 GB de memoria unificada (con margen ajustado); idealmente 96 GB o más para contextos largos. No es ejecutable en GPUs NVIDIA mediante MLX ni en GPUs de consumidor con menos de 48 GB de VRAM.
- Software: requiere la rama no fusionada `qwen4-moe-vision` de mlx-lm (commit 9e1accb), más `tiktoken` y `xgrammar`; la versión estable mlx-lm 0.32.2 no soporta la arquitectura `qwen4_moe`.
- Rendimiento medido: 53,3 tok/s de decodificación (48,2 tok/s a 16K) y ~2.537 tok/s de prefill a 16K en M3 Ultra.
- No aplicable vLLM, TGI, llama.cpp u Ollama: es una conversión específica de MLX; el despliegue es vía `mlx_lm.generate` o la API Python de mlx-lm.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Cuantizacion | Licencia | Formato |
|---|---|---|---|---|---|---|
| Qwen4-35B-A3B-VL-MLX-6bit | 56 B (35 B nominales) | 3 B | 1 M tokens | 6 bits | Apache 2.0 | Safetensors MLX |
| Qwen4-35B-A3B-VL-MLX-4bit (mismo autor) | 56 B | 3 B | 1 M tokens | 4 bits (receta mixta) | Apache 2.0 | Safetensors MLX |
| Qwen4-35B-A3B-VL-MLX-bf16 (mismo autor) | 56 B | 3 B | 1 M tokens | bf16 | Apache 2.0 | Safetensors MLX |

Comparado con las variantes del mismo autor, la 6-bit ofrece la perplejidad del bf16 con menos de la mitad de memoria (48,7 GB frente a 114,4 GB) y velocidad ligeramente superior (53,3 frente a 46,6 tok/s). Frente a la 4-bit, ocupa 9,5 GB más y es algo más lenta, pero con cuantización uniforme y sin riesgo de los errores de visión detectados en la primera build 4-bit. No hay datos comparativos con otros modelos multimodales MoE de terceros en la información disponible.

## Limitaciones y advertencias

- Dependencia de una rama no fusionada de mlx-lm: el comportamiento puede cambiar cuando el pull request se integre; no es una instalación estable para producción sin fijar el commit.
- Sin cabecera MTP: los tensores de multi-token prediction no están en la conversión, por lo que no hay decodificación especulativa propia del modelo.
- El thinking mode está activo por defecto: con un `max_tokens` pequeño el modelo puede devolver solo razonamiento sin respuesta final; conviene usar `enable_thinking=False` cuando no se necesite.
- El tokenizador requiere `trust_remote_code=True`, lo que implica ejecutar código remoto del repositorio.
- Las mediciones de rendimiento son ejecuciones únicas en una sola máquina; el propio autor las califica de guía, no de benchmark.
- No se dispone de datos sobre sesgos, riesgo de alucinación, idiomas soportados ni resultados de benchmarks estandarizados del modelo base en la información proporcionada.
- La licencia Apache 2.0 permite uso comercial sin restricciones relevantes, aunque el modelo base (Qwen) puede tener condiciones propias que conviene verificar.
- La conversión copió a mano archivos del repositorio original (tiktoken.model, chat template, configs del preprocesador); cualquier actualización del modelo base requerirá repetir ese proceso.
- Contexto completo de 1 M de tokens requerirá memoria muy superior a los 48,7 GB medidos a 16K.

## Enlaces

- Ficha del modelo: https://huggingface.co/donedynamics/Qwen4-35B-A3B-VL-MLX-6bit
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Variantes 4bit, 8bit y bf16 del mismo autor: https://huggingface.co/donedynamics/Qwen4-35B-A3B-VL-MLX-4bit , https://huggingface.co/donedynamics/Qwen4-35B-A3B-VL-MLX-8bit , https://huggingface.co/donedynamics/Qwen4-35B-A3B-VL-MLX-bf16
- Pull request de soporte qwen4_moe en mlx-lm: https://github.com/ml-explore/mlx-lm/pull/2141
- Rama de mlx-lm usada: https://github.com/jundot/mlx-lm/tree/qwen4-moe-vision
- Script de conversión: https://github.com/devrim-1283/qwen-mlx-builds/blob/main/scripts/convert_qwen4.py
- Harness de medición y resultados: https://github.com/devrim-1283/qwen-mlx-builds/tree/main/scripts
