# istupakov/gigaam-multilingual-v2-onnx

## Resumen

GigaAM Multilingual v2 ONNX es una exportación a formato ONNX del modelo de reconocimiento automático del habla (ASR) GigaAM-Multilingual-v2, desarrollado originalmente por el equipo de ai-sage (Sber). Esta versión, publicada por el usuario istupakov, está empaquetada para la librería `onnx-asr` y permite transcribir audio en 21 idiomas, con especial foco en ruso e inglés y cobertura de varias lenguas de la Comunidad de Estados Independientes (kazajo, kirguís, uzbeko, bielorruso, tártaro, entre otras) además de idiomas europeos como español, francés, alemán, italiano, neerlandés y portugués.

El modelo es un sistema ASR de tipo RNN-T (Recurrent Neural Network Transducer) que comparte un mismo codificador entre dos cabeceras: una "raw" que produce transcripción literal y una "E2E" que añade capitalización, puntuación y normalización de texto. Esta separación permite elegir entre salida cruda para post-procesado propio o salida lista para consumo directo. La exportación ONNX facilita el despliegue en CPU, CUDA, TensorRT, WebGPU y MLX, lo que amplía enormemente los entornos donde puede ejecutarse frente al modelo original en PyTorch.

La relevancia actual radica en su licencia MIT, su soporte multilingüe amplio (21 idiomas) y su capacidad de segmentar grabaciones largas mediante VAD, lo que lo convierte en una opción práctica para transcripción de reuniones, subtitulado y pipelines de audio en producción sin depender de APIs propietarias.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | RNN-T (transducer) con codificador compartido y dos cabeceras (raw y E2E) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | hasta 6.400.319 muestras a 16 kHz por segmento (aprox. 400 segundos) |
| Tipos de cuantizacion | FP32 (por defecto) e INT8 pre-cuantizado |
| Idiomas soportados | ru, en, kk, ky, uz, be, fr, es, ba, ka, hy, ro, tk, az, tg, de, it, nl, pl, pt, tt (21 idiomas) |
| Licencia | MIT |
| Formato de pesos | ONNX (con archivo `.onnx.data` asociado al codificador) |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura RNN-T, un transductor recurrente habitual en ASR que combina un codificador acústico, un predictor y una red conjunta para alinear audio y texto sin necesidad de segmentación previa. La particularidad de esta variante es que el codificador es compartido por dos cabeceras de decodificación: la cabecera "raw" genera la transcripción literal sin formato, mientras que la cabecera "E2E" incorpora capitalización, puntuación y normalización de texto de forma integrada. Esto permite al usuario escoger el nivel de post-procesado según su caso de uso.

No se dispone en la información proporcionada de detalles sobre el número de parámetros, el volumen de datos de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o ajuste fino supervisado adicional. El modelo base es `ai-sage/GigaAM-Multilingual-v2`, y esta exportación se limita a convertir los pesos a ONNX manteniendo ambas cabeceras en FP32, con una variante INT8 pre-cuantizada. La innovación técnica destacable es la exportación ONNX optimizada para `onnx-asr`, que habilita aceleración por hardware (CUDA, TensorRT, WebGPU, MLX) y despliegue ligero en CPU.

## Capacidades

- Reconocimiento automático del habla en 21 idiomas, con selección automática de idioma por defecto.
- Selección manual de idioma mediante códigos individuales (`language="ru"`) o combinaciones con guion (`language="ru-en"`), aplicable a todo el lote.
- Alias `"kz"` para kazajo (`"kk"`).
- Dos modos de salida: transcripción raw (literal) y E2E (con capitalización, puntuación y normalización).
- Segmentación de grabaciones largas mediante integración con VAD (Voice Activity Detection), concretamente Silero VAD, devolviendo marcas de inicio y fin en segundos.
- Procesamiento por lotes con un único ajuste de idioma para todo el batch.
- Despliegue en CPU, CUDA, TensorRT, WebGPU y MLX según la variante de exportación.
- Cuantización INT8 para reducir requisitos de memoria y latencia.

## Casos de uso

- Transcripción de reuniones y videoconferencias: el modelo acepta segmentos de hasta 400 segundos y, combinado con VAD, permite dividir grabaciones largas en fragmentos con marcas temporales, facilitando la generación de actas con hablantes y tiempos.
- Subtitulado automático multilingüe: la cabecera E2E produce texto con puntuación y capitalización listo para insertar en pistas de subtítulos, y la selección automática de idioma simplifica el procesado de contenido en varios idiomas.
- Atención al cliente y análisis de llamadas: la transcripción raw permite aplicar post-procesado propio (redacción de datos sensibles, normalización de dominios) antes de alimentar sistemas de análisis de sentimiento o búsqueda.
- Pipelines de audio en producción sin GPU: la exportación ONNX con cuantización INT8 y soporte CPU permite desplegar transcripción en servidores sin acelerador dedicado, reduciendo costes de infraestructura.
- Investigación lingüística en lenguas de la CEI: la cobertura de kazajo, kirguís, uzbeko, bielorruso, tártaro, bashkir, georgiano, armenio, turcomano, azerí y tayiko facilita corpus y estudios comparativos en estas lenguas.
- Indexación y búsqueda de archivos de audio: la transcripción con marcas temporales vía VAD permite construir índices buscables sobre archivos de audio y vídeo de archivo.
- Aplicaciones web del lado del cliente: el soporte WebGPU de la exportación ONNX posibilita transcripción en el navegador sin enviar audio a servidores externos, útil para requisitos de privacidad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el repositorio ocupa 3,9 GB, lo que da una orientación del tamaño de los pesos en FP32. La variante INT8 reduce aproximadamente a la mitad el espacio de pesos.
- GPU recomendadas: no se especifican modelos concretos en la información; el soporte incluye CUDA, TensorRT, WebGPU y MLX, por lo que cabría esperar compatibilidad con GPUs NVIDIA (A100, H100, RTX 4090, etc.) mediante CUDA/TensorRT, aunque no se confirman requisitos mínimos.
- Cabe en GPU de consumo: sí, previsiblemente en GPUs con suficiente memoria para los pesos (el modelo completo en FP32 ocupa del orden de 3,9 GB), aunque no se detalla el mínimo exacto.
- Opciones de despliegue: `onnx-asr` (con extras `cpu` y `hub`), con aceleración opcional vía CUDA, TensorRT, WebGPU y MLX. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a un modelo ASR.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / duracion | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| GigaAM Multilingual v2 ONNX | no disponible | hasta ~400 s por segmento | 21 | MIT | ONNX |
| Whisper (OpenAI) | no disponible en esta ficha | 30 s por ventana | ~99 | MIT | PyTorch, ONNX, GGUF |
| Vosk | no disponible | variable | múltiples | Apache 2.0 | Kaldi/ONNX |

No se dispone de datos de benchmarks que permitan una comparación cuantitativa de precisión (WER) frente a Whisper u otros sistemas ASR. La comparación se limita a aspectos estructurales: GigaAM Multilingual v2 destaca por su cobertura específica de lenguas de la CEI y su licencia MIT, mientras que Whisper ofrece mayor cobertura idiomática pero con ventanas de 30 segundos. Vosk se orienta a despliegue ligero en dispositivos. Los datos de parámetros y rendimiento de los modelos alternativos no están disponibles en la información proporcionada.

## Limitaciones y advertencias

- No se dispone de información sobre sesgos conocidos del modelo; al ser un sistema ASR, puede presentar disparidades de precisión entre idiomas y variantes dialectales.
- Riesgo de alucinación: los sistemas RNN-T pueden generar texto plausible en segmentos con ruido o silencio; se recomienda validación en producción.
- La longitud de contexto está limitada a unos 400 segundos por segmento; grabaciones más largas requieren VAD o segmentación manual.
- La selección de idioma se aplica a todo el lote, lo que impide mezclar idiomas distintos dentro de una misma llamada por lote.
- Licencia MIT: permite uso comercial y modificación, pero conviene revisar las condiciones del modelo base `ai-sage/GigaAM-Multilingual-v2` y de las dependencias (onnx-asr, Silero VAD) por si imponen requisitos adicionales.
- El repositorio tiene 414 descargas y 0 likes en el momento de la consulta, lo que sugiere una adopción aún limitada y menos validación comunitaria que alternativas consolidadas.
- La exportación ONNX requiere mantener el archivo `.onnx.data` junto al `.onnx` del codificador; su omisión provoca fallos de carga.
- No se han publicado métricas de latencia ni throughput, por lo que el dimensionamiento en producción debe validarse empíricamente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/istupakov/gigaam-multilingual-v2-onnx
- Modelo base: https://huggingface.co/ai-sage/GigaAM-Multilingual-v2
- Repositorio onnx-asr: https://github.com/istupakov/onnx-asr
- Documentación de onnx-asr: https://istupakov.github.io/onnx-asr/
- Guía de instalación y aceleración por hardware: https://istupakov.github.io/onnx-asr/installation/#hardware-acceleration
- Guía de uso y VAD: https://istupakov.github.io/onnx-asr/usage/
- Opciones de VAD: https://istupakov.github.io/onnx-asr/usage/#vad-voice-activity-detection
- Guía de conversión a ONNX (GigaAM): https://istupakov.github.io/onnx-asr/conversion/#gigachat-gigaam-v2v3v4-and-multilingual-v1v2
