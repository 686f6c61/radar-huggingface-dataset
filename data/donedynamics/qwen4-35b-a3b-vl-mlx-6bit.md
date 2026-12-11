# donedynamics/Qwen4-35B-A3B-VL-MLX-6bit

## Resumen

Qwen4-35B-A3B-VL-MLX-6bit es una conversión cuantizada a 6 bits en formato MLX del modelo Qwen4-35B-A3B, desarrollado por el equipo Qwen de Alibaba y distribuida por el usuario donedynamics. Se trata de un modelo de mezcla de expertos (MoE) de 35B parámetros con 3B parámetros activos por token, ventana de contexto de 1.048.576 tokens, atención híbrida lineal/dispersa y torre de visión, empaquetado específicamente para Apple Silicon. El problema que resuelve es permitir ejecutar un modelo multimodal de gran contexto en hardware de Apple con una pérdida de perplejidad mínima respecto a bf16.

La relevancia de esta build concreta está en su receta de cuantización: frente a una conversión uniforme a 4 bits que degrada la perplejidad en un tercio, esta versión de 6 bits mantiene los mezcladores de hiperconexión en bf16 y alcanza una perplejidad de 8,923 frente a los 8,913 del modelo en bf16, con un tamaño en disco de 46,1 GB. Además incluye la cabeza de predicción multi-token (MTP) de Qwen para decodificación especulativa, que eleva el throughput de decodificación hasta 199,6 tok/s en un M3 Ultra.

La build está pensada para desarrolladores que trabajan en macOS sobre chips M-series y necesitan un modelo de visión-lenguaje con contexto ultralargo sin depender de GPUs NVIDIA. Requiere una rama específica de `mlx-lm` (PR abierta ml-explore/mlx-lm#2141) porque la arquitectura `qwen4_moe` aún no está en la versión publicada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con atención híbrida lineal/dispersa, cuatro flujos residuales con mezcladores de hiperconexión, torre de visión y cabeza MTP |
| Parametros totales | 56.823.261.843 (según safetensors); denominado 35B-A3B en el nombre del modelo |
| Parametros activos | 3B por token |
| Longitud de contexto | 1.048.576 tokens |
| Tipos de cuantizacion | 6 bits uniforme (6,5 bits por peso de media); existen builds 4-bit, 8-bit y bf16 del mismo autor |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors en layout MLX (runtime oMLX), librería `mlx` |
| Tamano en disco | 46,1 GB (repo 92,8 GB) |
| Memoria pico | 48,7 GB a 16K de contexto |
| Vision | sí, torre de visión conservada en bf16 |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer de mezcla de expertos con 35B parámetros totales y 3B activos por token, desarrollado por el equipo Qwen de Alibaba. Emplea atención híbrida que combina mecanismos lineales y dispersos para sostener una ventana de contexto de 1.048.576 tokens, y una arquitectura de cuatro flujos residuales unidos por mezcladores de hiperconexión, un detalle poco habitual que resulta crítico para la cuantización. Incorpora además una torre de visión para entrada image-text-to-text y una cabeza de predicción multi-token (MTP) de una capa MoE y 31 tensores, publicada por Qwen el 2026-12-07.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo fases de RLHF o DPO en la información proporcionada. La innovación técnica destacable de esta build es la receta de cuantización: los mezcladores de hiperconexión se mantienen en bf16 porque concentran la mayor parte del daño de la cuantización uniforme, mientras que embeddings y `lm_head` van a 8 bits y el resto a 6 bits con grupo 32. La cabeza MTP permite decodificación especulativa: redacta varios tokens por delante y el modelo completo los verifica en un único forward pass, de modo que cada token sigue siendo elección del modelo completo.

## Capacidades

- Generación de texto conversacional multi-turno con contexto de hasta 1.048.576 tokens.
- Razonamiento con modo thinking activable por plantilla de chat (`enable_thinking`); por defecto razona antes de responder.
- Comprensión de imágenes: pipeline image-text-to-text con torre de visión en bf16; verificado sobre una imagen sintética con formas geométricas y texto.
- Generación de código y JSON, validada en las pruebas de sanidad del autor.
- Capacidades multilingües parciales: las pruebas de sanidad incluyen prompts en turco y ruso, resueltos correctamente.
- Decodificación especulativa mediante cabeza MTP, con aceleración de decodificación (126,7 a 199,6 tok/s en M3 Ultra).
- Aritmética básica verificada en pruebas de sanidad.
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible explícitamente, aunque el contexto largo y el modo thinking lo hacen viable.

## Casos de uso

- Análisis de documentos extensos en local: con 1M de tokens de contexto, el modelo puede ingerir libros completos, expedientes o bases de código y responder preguntas sobre ellos en un Mac Studio, sin enviar datos a la nube.
- Asistencia de código en Apple Silicon: generación y revisión de código con contexto de repositorio amplio, ejecutable mediante `mlx_lm.generate` o integrado en scripts Python con `mlx_lm.load`; la build 6-bit mantiene la calidad cercana a bf16 con la mitad de memoria.
- Procesamiento de imágenes y documentos escaneados: al conservar la torre de visión, puede describir imágenes, extraer información de capturas o interpretar diagramas, útil para pipelines de digitalización en escritorio.
- Investigación y prototipado de modelos MoE: sirve para estudiar el comportamiento de atención híbrida y mezcladores de hiperconexión en hardware de consumo profesional, con receta de cuantización reproducible mediante el script `convert_qwen4.py`.
- Despliegue de asistentes privados en estación de trabajo: con 48,7 GB de memoria pico a 16K de contexto, cabe en un Mac Studio de 64 GB o superior y permite conversaciones multi-turno con datos sensibles sin salida a Internet.
- Evaluación de decodificación especulativa: la cabeza MTP incluida permite medir la ganancia de throughput en distintas cargas y comparar con la generación greedy estándar, útil para investigación en optimización de inferencia.
- Traducción y tareas multilingües ligeras: las pruebas de sanidad en turco y ruso indican competencia básica, adecuada para prototipos de traducción o atención al cliente en varios idiomas.

## Benchmarks y rendimiento

El autor publica mediciones de rendimiento y perplejidad, no benchmarks estándar (MMLU, HumanEval, GSM8K). Se reproducen los datos medidos en Mac Studio con Apple M3 Ultra, 512 GB, macOS 26.5.2 y `mlx` 0.32.5:

| Build | Tamano | Decode | Decode @16K | Prefill @16K | Memoria pico | Perplejidad | Sanity |
|---|---|---|---|---|---|---|---|
| 4bit | 36,6 GB | 61,4 tok/s | 55,1 tok/s | 2604,9 tok/s | 39,2 GB | 8,926 (+0,013) | 6/6 |
| 6bit | 46,1 GB | 53,3 tok/s | 48,2 tok/s | 2537,0 tok/s | 48,7 GB | 8,923 (+0,010) | 6/6 |
| 8bit | 59,9 GB | 52,2 tok/s | 47,4 tok/s | 2597,0 tok/s | 62,5 GB | 8,92 (+0,007) | 6/6 |
| bf16 | 112,0 GB | 46,6 tok/s | 42,7 tok/s | 2606,6 tok/s | 114,4 GB | 8,913 (+0,000) | 6/6 |

La perplejidad se mide sobre 64 muestras fijas de 512 tokens; el bf16 de la familia es 8,913 ± 0,151, por lo que diferencias inferiores a un error estándar son ruido. Con MTP activado en oMLX, la decodificación sube a 199,6 tok/s (prompt de 4K, thinking desactivado). La verificación de visión sobre imagen sintética 640×480 con círculo rojo, cuadrado azul, triángulo verde y el texto "MLX 2026" obtiene 4/4. No se han publicado resultados de benchmarks estándar en la información disponible.

## Requisitos de hardware

- VRAM/memoria unificada estimada: 48,7 GB de pico a 16K de contexto; el modelo ocupa 46,1 GB en disco.
- GPU recomendadas: Apple Silicon de gama alta; el autor mide sobre M3 Ultra con 512 GB. Para 16K de contexto se necesita al menos 64 GB de memoria unificada; para contexto muy largo, 128 GB o más.
- Cabe en GPU de consumo: no en GPUs NVIDIA de consumo por el formato MLX; en Apple Silicon, requiere configuraciones de 64 GB o superiores (Mac Studio, MacBook Pro M-series con memoria suficiente).
- Opciones de despliegue: `mlx-lm` desde la rama `qwen4-moe-vision` (commit 9e1accb) con `tiktoken` y `xgrammar`; oMLX para aprovechar la cabeza MTP; `trust_remote_code` obligatorio por el tokenizador.
- Latencia y throughput: 53,3 tok/s de decodificación y 2537 tok/s de prefill a 16K en M3 Ultra; 199,6 tok/s con MTP en oMLX.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Vision | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-VL-MLX-6bit (esta build) | 35B MoE, 3B activos | 1.048.576 | Sí | Apache 2.0 | MLX en HF |
| Qwen4-35B-A3B-VL-MLX-4bit (mismo autor) | 35B MoE, 3B activos | 1.048.576 | Sí | Apache 2.0 | MLX en HF, 36,6 GB, perplejidad 8,926 |
| Qwen4-35B-A3B-VL-MLX-8bit (mismo autor) | 35B MoE, 3B activos | 1.048.576 | Sí | Apache 2.0 | MLX en HF, 59,9 GB, perplejidad 8,92 |
| Qwen4-35B-A3B-VL-MLX-bf16 (mismo autor) | 35B MoE, 3B activos | 1.048.576 | Sí | Apache 2.0 | MLX en HF, 112,0 GB, perplejidad 8,913 |
| Qwen/Qwen4-35B-A3B (modelo base) | 35B MoE, 3B activos | 1.048.576 | Sí | Apache 2.0 | Pesos originales en HF |

No se dispone de datos de benchmarks estándar para comparar con modelos de otras familias (por ejemplo, alternativas MoE multimodales de otros fabricantes); esa comparación no está disponible en la información proporcionada.

## Limitaciones y advertencias

- Requiere una rama no publicada de `mlx-lm` (PR #2141); la versión estable 0.32.2 no reconoce la arquitectura `qwen4_moe`.
- Exclusivo para Apple Silicon: el formato MLX no se ejecuta en GPUs NVIDIA ni en CPU x86 convencionales.
- El modo thinking está activo por defecto; con `max_tokens` bajo puede devolver solo razonamiento y ninguna respuesta, por lo que conviene pasar `enable_thinking=False` para respuestas directas.
- El tokenizador es código remoto; es obligatorio `trust_remote_code`, lo que implica ejecutar código del repositorio y revisar su procedencia.
- La cuantización uniforme a 4 bits degrada la perplejidad en un tercio en esta arquitectura; no se recomienda usar `mlx_lm.convert -q` directamente.
- Las mediciones proceden de una única máquina y ejecuciones individuales; el propio autor las describe como orientativas, no como suite de benchmarks.
- Riesgo de alucinación: no cuantificado en la información disponible; aplicable el riesgo habitual de los modelos generativos.
- Sesgos conocidos: no disponible.
- Idiomas soportados: no disponible; solo se verifican turco y ruso en pruebas de sanidad.
- Licencia Apache 2.0 permite uso comercial, pero debe conservarse el aviso de licencia y atribución.
- El repo ocupa 92,8 GB aunque la build pesa 46,1 GB, por lo que la descarga requiere espacio adicional.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/donedynamics/Qwen4-35B-A3B-VL-MLX-6bit
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Build 4-bit: https://huggingface.co/donedynamics/Qwen4-35B-A3B-VL-MLX-4bit
- Build 8-bit: https://huggingface.co/donedynamics/Qwen4-35B-A3B-VL-MLX-8bit
- Build bf16: https://huggingface.co/donedynamics/Qwen4-35B-A3B-VL-MLX-bf16
- PR de soporte en mlx-lm: https://github.com/ml-explore/mlx-lm/pull/2141
- Rama de mlx-lm usada: https://github.com/jundot/mlx-lm/tree/qwen4-moe-vision
- Script de conversión: https://github.com/devrim-1283/donelabs-mlx-builds/blob/master/scripts/convert_qwen4.py
- Resultados y harness: https://github.com/devrim-1283/donelabs-mlx-builds/tree/master/results
- oMLX: https://github.com/jundot/omlx
