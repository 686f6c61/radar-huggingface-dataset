# AMAImediacom/TinyASR-MLX-fp16

## Resumen

TinyASR-MLX-fp16 es un paquete de pesos en formato MLX y precisión FP16 del modelo de reconocimiento automático de voz TinyASR, publicado por AMAImediacom como parte de su plataforma NOESIS de doblaje multilingüe. El modelo original procede del repositorio TelegramMessenger/TinyASR, con fecha de publicación en Hugging Face el 17 de diciembre de 2026, y esta conversión se publicó el 22 de diciembre de 2026. El paquete está diseñado específicamente para ejecutarse en macOS sobre Apple Silicon (M1 y posteriores) mediante MLX y Metal.

El repositorio ocupa aproximadamente 122 MB (128.006.534 bytes) e incluye dos ficheros safetensors con un total de 835 tensores en FP16: 805 tensores de pesos del modelo de reconocimiento de voz y 30 tensores de pesos del detector de actividad de voz (VAD). A diferencia de otras distribuciones cuantizadas, esta versión es FP16 plano sin cuantización de 4 bits, lo que implica mayor fidelidad numérica a costa de un mayor tamaño en disco y memoria.

Su relevancia radica en que permite ejecutar un sistema ASR con detección de actividad de voz integrada de forma nativa en Apple Silicon sin necesidad de conversiones adicionales a GGUF ni de herramientas externas de cuantización, lo que simplifica el despliegue en entornos macOS para tareas de transcripción y doblaje.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo ASR con módulo VAD integrado; se incluye diagrama `asr_architecture.svg` en el repo) |
| Parametros totales | no disponible (835 tensores en total: 805 de ASR y 30 de VAD) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | FP16 plano, sin cuantizacion (no hay grupos affine de 4 bits ni escalas) |
| Idiomas soportados | no disponible |
| Licencia | GPL-3.0 (heredada del repositorio original TelegramMessenger/TinyASR) |
| Formato de pesos | safetensors en FP16 (`weights.safetensors` y `vad_weights.safetensors`), formato MLX `tinyasr-mlx-fp16-v1` |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna del modelo más allá de que se trata de un sistema de reconocimiento automático de voz (ASR) con un módulo de detección de actividad de voz (VAD) separado, cuyos pesos se distribuyen en dos ficheros safetensors independientes. El repositorio incluye dos diagramas de arquitectura (`asr_architecture.svg` y `asr_architecture_20261209.svg`) que presumiblemente documentan la estructura, pero su contenido no está incluido en la información proporcionada.

El proceso de conversión partió de una fuente original en formato TZF3 con tipos de datos mixtos (`f32`, `int4` e `int8`). Los pesos exportados se dequantizaron a FP16 plano, eliminando cualquier cuantización de 4 bits con dequantización en tiempo de ejecución. No se dispone de datos sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO.

## Capacidades

- Reconocimiento automático de voz (ASR): transcripción de audio a texto.
- Detección de actividad de voz (VAD) integrada mediante un módulo de pesos dedicado (30 tensores).
- Ejecución nativa en Apple Silicon mediante MLX y Metal, sin necesidad de cuantización adicional.
- Carga directa mediante el cargador MLX específico de TinyASR (`mlx_model.py`), no mediante `mlx_lm.generate`.
- No se dispone de información sobre soporte de tool calling, agentes, razonamiento multi-paso, capacidades multilingües específicas ni modos especiales como thinking o visión.

## Casos de uso

- Transcripción de audio en macOS: el modelo puede cargarse directamente con el runtime MLX de TinyASR en un Mac con Apple Silicon para convertir ficheros de audio en texto sin dependencias externas de cuantización.
- Doblaje automatizado multilingüe: como componente del pipeline NOESIS, el módulo ASR transcribe el audio original y el VAD segmenta las intervenciones para alimentar las etapas posteriores de traducción y síntesis.
- Segmentación de audio previa a transcripción: el módulo VAD integrado permite detectar y filtrar silencios o segmentos sin voz antes de procesar el audio con el ASR, reduciendo cómputo innecesario.
- Subtitulado de vídeo en flujos de postproducción: el modelo puede integrarse en herramientas de edición en macOS para generar subtítulos a partir de la pista de audio, aprovechando la aceleración Metal.
- Prototipado de aplicaciones de voz en local: desarrolladores que necesiten un ASR ligero (122 MB en disco) pueden desplegarlo en un portátil Mac sin conexión a servicios en la nube.
- Investigación en procesamiento de habla: el paquete FP16 sirve como referencia de precisión para comparar frente a versiones cuantizadas del mismo modelo en experimentos de evaluación de degradación por cuantización.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM/memoria unificada estimada: el paquete en disco ocupa 122 MB en FP16; la memoria en tiempo de ejecución será del orden de cientos de MB, aunque no se proporciona una cifra exacta.
- GPU recomendadas: Apple Silicon M1 o posterior (M1 Max mencionado explícitamente como objetivo). No se indica soporte para GPU NVIDIA ni CUDA.
- Compatibilidad con GPU de consumo: sí, en chips Apple M-series; no se dispone de información para GPUs de consumo x86.
- Opciones de despliegue: runtime MLX de TinyASR (`mlx_model.py`) sobre macOS con Metal. No se menciona soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato / runtime | Disponibilidad |
|---|---|---|---|---|---|
| TinyASR-MLX-fp16 | no disponible (835 tensores) | no disponible | GPL-3.0 | safetensors FP16 / MLX (Apple Silicon) | Hugging Face |
| TelegramMessenger/TinyASR (original) | no disponible | no disponible | GPL-3.0 | TZF3 con dtypes mixtos f32/int4/int8 | Hugging Face |
| Otras alternativas ASR | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de información suficiente para comparar con modelos ASR de referencia como Whisper u otros, ya que la ficha no incluye datos de parámetros, benchmarks ni contexto de esos modelos.

## Limitaciones y advertencias

- Licencia GPL-3.0: cualquier uso comercial o distribución derivada debe cumplir las obligaciones de copyleft de la GPL, lo que puede ser restrictivo para productos propietarios.
- Exclusividad de plataforma: el paquete está preparado únicamente para macOS en Apple Silicon con MLX; no es directamente utilizable en Linux, Windows o GPUs NVIDIA.
- Runtime específico: requiere el cargador MLX propio de TinyASR (`mlx_model.py`) y no funciona con `mlx_lm.generate`, lo que limita la integración con herramientas estándar de MLX.
- Idiomas soportados no documentados: no se especifica qué idiomas reconoce el modelo, por lo que no puede asumirse cobertura multilingüe.
- Sin benchmarks publicados: no hay métricas de precisión (WER, etc.) que permitan evaluar su calidad frente a alternativas.
- Riesgo de alucinación en transcripción: como todo sistema ASR, puede generar texto incorrecto en audio con ruido, acentos no representados en el entrenamiento o vocabulario técnico.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: no hay evidencia de uso comunitario ni validación externa.
- La model card incluye contenido promocional y solicitudes de donación ajenas a la información técnica del modelo.

## Enlaces

- Hugging Face: https://huggingface.co/AMAImediacom/TinyASR-MLX-fp16
- Repositorio original: https://huggingface.co/TelegramMessenger/TinyASR
- Organización: https://www.amaimedia.com
- X (Twitter): https://x.com/AMAImediacom
- LinkedIn: https://www.linkedin.com/in/ilia-bolotnikov
- Telegram: https://t.me/AMAImediacom
