# cagataydev/parakeet-tdt-0.6b-v3-mlx-8bit

## Resumen

Parakeet TDT 0.6B v3 en formato MLX cuantizado a 8 bits es una conversión del modelo de reconocimiento automático del habla (ASR) de NVIDIA, adaptada por el usuario cagataydev para ejecutarse sobre el framework MLX de Apple. El modelo original emplea una arquitectura TDT (Token-and-Duration Transducer), una variante de los transductores RNN que predice simultáneamente tokens y su duración, lo que permite transcripciones rápidas y alineadas temporalmente. Con 0,6 mil millones de parámetros, está pensado para despliegue en dispositivos Apple, incluidos iPhone e iPad.

Esta versión concreta pesa 744 MB y está cuantizada a 8 bits, lo que la hace adecuada para inferencia local en hardware con memoria unificada limitada. Cubre 25 idiomas europeos, entre ellos el español, y mantiene una tasa de error de palabra del 4,5 % en inglés según las mediciones del autor, prácticamente idéntica a la del modelo sin cuantizar (4,6 %). Su relevancia radica en que permite ejecutar un modelo ASR de calidad producción en dispositivos de consumo sin conexión a la nube.

La licencia CC BY 4.0 del modelo original se mantiene, lo que facilita su uso comercial con atribución. Al ser una conversión comunitaria, no cuenta con el respaldo oficial de NVIDIA ni de Apple, y su adopción es aún incipiente (0 descargas en el momento de la consulta).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | TDT (Token-and-Duration Transducer), transductor RNN con predicción conjunta de token y duración |
| Parametros totales | 0,6 mil millones (según el nombre del modelo base) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 8 bits (esta versión); existe variante de 4 bits (472 MB) |
| Idiomas soportados | 25: en, es, fr, de, bg, hr, cs, da, nl, et, fi, el, hu, it, lv, lt, mt, pl, pt, ro, sk, sl, sv, ru, uk |
| Licencia | CC BY 4.0 |
| Formato de pesos | safetensors (formato MLX) |

## Arquitectura y entrenamiento

El modelo base es un transductor TDT de NVIDIA, una evolución de los transductores RNN-T en la que el decodificador predice tanto el siguiente token como su duración en frames. Esta formulación reduce el número de pasos de decodificación y mejora la eficiencia frente a los transductores clásicos. La arquitectura combina un encoder de audio, un predictor y una red conjunta, y está diseñada específicamente para transcripción de voz a texto.

No se dispone de información detallada sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o ajuste fino supervisado en la información proporcionada. La conversión a MLX y la cuantización a 8 bits son las únicas modificaciones documentadas por el autor de esta versión. El modelo soporta detección automática de idioma, según se indica en las mediciones de precisión.

## Capacidades

- Transcripción de voz a texto (ASR) en 25 idiomas europeos, incluido el español.
- Detección automática del idioma de la señal de audio.
- Predicción de duración de tokens, lo que facilita alineación temporal de la transcripción.
- Ejecución local en dispositivos Apple mediante MLX, sin necesidad de conexión a la nube.
- Integración con la librería `mlx-audio` para carga y generación de transcripciones.
- No se documenta soporte de tool calling, agentes, visión, audio de entrada distinto de voz ni modo de razonamiento extendido.

## Casos de uso

- Transcripción de reuniones en local: el modelo puede procesar audio de reuniones en un Mac o iPad sin enviar datos a servidores externos, lo que resulta adecuado para entornos con requisitos de privacidad.
- Subtitulado de vídeo en dispositivos Apple: la predicción de duración de tokens permite generar marcas temporales alineadas con el audio, útil para flujos de postproducción.
- Dictado por voz en aplicaciones iOS: con 744 MB, el modelo cabe en la memoria de un iPhone moderno y permite dictado offline en 25 idiomas.
- Atención al cliente con transcripción en tiempo real: al ejecutarse localmente, reduce la latencia y evita costes de API en sistemas de análisis de llamadas.
- Investigación en ASR multilingüe: sirve como referencia cuantizada para comparar el impacto de la cuantización en precisión sobre el modelo original de NVIDIA.
- Accesibilidad: transcripción de audio a texto para personas con discapacidad auditiva en aplicaciones nativas de macOS e iOS.
- Procesamiento por lotes de archivos de audio: la integración con `mlx-audio` permite automatizar la transcripción de carpetas de grabaciones en un Mac con chip Apple Silicon.

## Benchmarks y rendimiento

El autor publica una medición de tasa de error de palabra (WER) en inglés sobre los primeros 100 clips de FLEURS, con detección automática de idioma, ignorando mayúsculas y puntuación:

| Version | WER ingles |
|---|---|
| Original sin cuantizar | 4,6 % |
| 8 bits (esta version) | 4,5 % |
| 4 bits | 4,2 % |

El propio autor advierte que, con 100 clips, diferencias de alrededor de un punto porcentual pueden deberse al azar. No se han publicado resultados de benchmarks en la información disponible para otros idiomas ni para tareas como MMLU, HumanEval o GSM8K, que no aplican a un modelo ASR.

## Requisitos de hardware

- VRAM estimada: al ser MLX sobre memoria unificada, no aplica VRAM discreta; el modelo ocupa 744 MB en memoria.
- GPU recomendadas: chips Apple Silicon (M1, M2, M3, M4 y superiores) con al menos 8 GB de memoria unificada.
- Cabe en GPU de consumo: sí, en cualquier Mac con Apple Silicon y en dispositivos iOS compatibles con MLX.
- Opciones de despliegue: `mlx-audio` (librería oficial de carga), MLX directamente; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, ya que son frameworks orientados a modelos de lenguaje y no a este formato.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| parakeet-tdt-0.6b-v3-mlx-8bit (esta version) | 0,6 B | no disponible | 25 | CC BY 4.0 | MLX safetensors 8 bits |
| nvidia/parakeet-tdt-0.6b-v3 (original) | 0,6 B | no disponible | 25 | CC BY 4.0 | PyTorch safetensors |
| cagataydev/parakeet-tdt-0.6b-v3-mlx-4bit | 0,6 B | no disponible | 25 | CC BY 4.0 | MLX safetensors 4 bits |

No se dispone de datos de benchmarks comparativos con otros modelos ASR en la información proporcionada.

## Limitaciones y advertencias

- Modelo comunitario: no está validado ni respaldado por NVIDIA ni por Apple; su fiabilidad en producción depende de pruebas propias.
- Las mediciones de precisión se limitan al inglés y a 100 clips de FLEURS; no hay datos publicados para español ni para el resto de idiomas.
- Riesgo de alucinación en audio con ruido, acentos marcados o solapamiento de hablantes, inherente a los modelos ASR.
- La cuantización a 8 bits puede degradar ligeramente la precisión en condiciones distintas a las medidas; el autor no documenta pruebas fuera de FLEURS.
- Licencia CC BY 4.0: permite uso comercial con atribución, pero exige mantener los términos del modelo original.
- Dependencia del ecosistema MLX: no es portable a GPUs NVIDIA ni a otros frameworks sin reconversión.
- Sin soporte documentado de diarización de hablantes ni de marcas temporales a nivel de palabra más allá de la predicción de duración.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/cagataydev/parakeet-tdt-0.6b-v3-mlx-8bit
- Modelo base original: https://huggingface.co/nvidia/parakeet-tdt-0.6b-v3
- Variante de 4 bits: https://huggingface.co/cagataydev/parakeet-tdt-0.6b-v3-mlx-4bit
