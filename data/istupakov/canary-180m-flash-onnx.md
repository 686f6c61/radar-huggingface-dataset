# istupakov/canary-180m-flash-onnx

## Resumen

Canary 180M Flash ONNX es la exportación a formato ONNX del modelo NVIDIA Canary 180M Flash, realizada por el autor istupakov para su uso con la librería onnx-asr. Se trata de un modelo de reconocimiento automático del habla (ASR) y traducción automática del habla, basado en la arquitectura NeMo Conformer-AED, que transcribe audio en inglés, francés, alemán y español, y traduce entre el inglés y cada uno de esos tres idiomas.

Con aproximadamente 180 millones de parámetros, el modelo está orientado a inferencia eficiente en CPU y GPU, con variantes de cuantización FP32, INT8 y FP16 mixta. La exportación a ONNX permite desplegarlo sin depender del stack de NeMo, integrándolo en pipelines ligeros mediante onnx-asr, con soporte para detección de actividad de voz (VAD) y marcas de tiempo a nivel de token en pasos de 80 ms.

Su relevancia actual radica en que ofrece capacidades de transcripción y traducción multilingüe con un modelo compacto (180M de parámetros, repo de 2,4 GB) y licencia CC-BY-4.0, lo que facilita su uso en entornos de producción con recursos limitados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | NeMo Conformer-AED (attention encoder-decoder) |
| Parametros totales | ~180M |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | segmentos de hasta 399 segundos de audio |
| Tipos de cuantizacion | FP32 (por defecto), INT8, FP16 mixta |
| Idiomas soportados | inglés, alemán, español, francés |
| Licencia | CC-BY-4.0 |
| Formato de pesos | ONNX |

## Arquitectura y entrenamiento

El modelo es un export ONNX del NVIDIA Canary 180M Flash, un modelo NeMo Conformer-AED (Attention Encoder-Decoder). La arquitectura combina un encoder Conformer con un decoder autorregresivo de tipo attention, lo que permite tareas conjuntas de transcripción y traducción del habla. La exportación realizada por istupakov mantiene el modelo base de NVIDIA sin reentrenamiento adicional; los detalles de entrenamiento (número de tokens, composición del dataset, uso de RLHF/DPO) corresponden al modelo original `nvidia/canary-180m-flash` y no están disponibles en la información proporcionada.

La versión actual (actualizada el 16 de diciembre de 2026) incorpora una cuantización INT8 mejorada, soporte de FP16 mixta (FP16 para los embeddings del encoder y la caché KV del decoder) y caché KV en el decoder. El modelo base "Flash" predice fronteras de palabra en pasos de 80 ms, lo que permite obtener marcas de tiempo a nivel de token. La exportación admite decodificación con VAD (por ejemplo, silero-vad) para grabaciones largas.

## Capacidades

- Transcripción automática del habla (ASR) en inglés, alemán, español y francés.
- Traducción automática del habla entre inglés y cada uno de los otros tres idiomas (en→de/es/fr y de/es/fr→en).
- Marcas de tiempo a nivel de token en pasos de 80 ms (requiere onnx-asr >= 0.14.0); los tokens de una misma palabra comparten intervalo.
- Control de puntuación y mayúsculas mediante el parámetro `pnc=False`.
- Segmentación de audio largo mediante integración con VAD (silero-vad), con inicio y fin de segmento en segundos.
- Procesamiento de segmentos de audio de hasta 399 segundos.
- Inferencia en CPU por defecto, con aceleración opcional en CUDA, TensorRT, WebGPU y MLX según la variante de exportación.
- No dispone de tool calling, modo de razonamiento ni capacidades de visión o audio generativo; es un modelo especializado en ASR y traducción del habla.

## Casos de uso

- Transcripción de reuniones y videollamadas: el modelo procesa segmentos de hasta 399 segundos y, combinado con VAD, divide grabaciones largas en intervenciones con marcas de inicio y fin en segundos, lo que facilita la generación de actas con hablantes separados por turnos.
- Subtitulado multilingüe: gracias a las marcas de tiempo en pasos de 80 ms y a la traducción integrada, se pueden generar subtítulos en inglés a partir de audio en español, francés o alemán (o viceversa) sin un pipeline separado de traducción.
- Atención al cliente con grabaciones telefónicas: la variante INT8 reduce el tamaño y está recomendada para CPU, lo que permite desplegar la transcripción en servidores sin GPU para analizar llamadas en inglés, español, francés o alemán.
- Traducción de contenido audiovisual: el modelo traduce directamente el habla entre inglés y los otros tres idiomas, útil para doblaje o localización de pódcasts y vídeos sin pasar por transcripción y traducción de texto por separado.
- Integración en aplicaciones web y edge: la exportación ONNX con soporte de WebGPU y MLX permite ejecutar ASR en navegador o en dispositivos Apple, útil para dictado y notas de voz en aplicaciones cliente.
- Análisis de archivos de audio en pipelines de datos: la API de onnx-asr (`load_model`, `recognize`, `with_vad`) se integra en scripts de Python para procesar lotes de audio y extraer texto y timestamps de forma reproducible.
- Accesibilidad: generación de transcripciones en tiempo casi real en CPU para vídeos y presentaciones, con control de puntuación mediante `pnc=False` cuando se necesita texto plano para indexación.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el modelo tiene ~180M de parámetros y el repo ocupa 2,4 GB, por lo que la variante FP32 requiere del orden de 1 GB o menos de memoria en inferencia y la INT8 aproximadamente la mitad.
- GPU recomendadas: no se especifican modelos concretos; la model card menciona aceleración mediante CUDA, TensorRT, WebGPU y MLX según la variante de exportación.
- Cabe en GPU de consumo: sí, por el tamaño del modelo (180M de parámetros), aunque no se detallan modelos concretos como RTX 4090.
- Opciones de despliegue: onnx-asr (CPU por defecto; CUDA, TensorRT, WebGPU y MLX como proveedores de ejecución opcionales). No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto audio | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| Canary 180M Flash ONNX (este) | ~180M | hasta 399 s por segmento | en, de, es, fr (ASR y traducción) | CC-BY-4.0 | ONNX |
| NVIDIA Canary 180M Flash | ~180M | hasta 399 s por segmento | en, de, es, fr (ASR y traducción) | CC-BY-4.0 | NeMo |
| Whisper small | ~244M | 30 s por ventana | multilingüe | MIT | múltiples (incl. ONNX) |

La comparación con Whisper small se ofrece a título orientativo por tamaño similar; no se dispone de datos de benchmarks en la información proporcionada para comparar rendimiento. El modelo base de NVIDIA y esta exportación comparten arquitectura y capacidades; la diferencia principal es el formato y el ecosistema de ejecución (NeMo frente a onnx-asr).

## Limitaciones y advertencias

- Solo cubre cuatro idiomas (inglés, alemán, español, francés); no hay soporte para otros idiomas.
- La traducción solo funciona entre inglés y los otros tres idiomas; no se ofrece traducción directa entre, por ejemplo, español y francés.
- La traducción no devuelve marcas de tiempo de token.
- Solicitar marcas de tiempo modifica el prompt del decoder y puede afectar al texto y la puntuación generados.
- Cada segmento puede tener como máximo 399 segundos; la memoria disponible puede obligar a segmentos más cortos, y el decoder puede alcanzar su límite de tokens antes de terminar el segmento.
- Riesgo de alucinación y errores de transcripción inherente a los modelos ASR; no se documentan sesgos específicos en la información disponible.
- La licencia CC-BY-4.0 permite uso comercial con atribución; es necesario cumplir con los términos de atribución.
- La variante FP16 requiere onnx-asr >= 0.14.0 y un proveedor de ejecución compatible; la disponibilidad de aceleración depende del modelo y de la variante de exportación.
- No se han publicado benchmarks en la información disponible, por lo que no se puede evaluar su precisión frente a alternativas.

## Enlaces

- Hugging Face: https://huggingface.co/istupakov/canary-180m-flash-onnx
- Modelo base: https://huggingface.co/nvidia/canary-180m-flash
- Repositorio onnx-asr: https://github.com/istupakov/onnx-asr
- Documentación de onnx-asr: https://istupakov.github.io/onnx-asr/
- Guía de uso: https://istupakov.github.io/onnx-asr/usage/
- Opciones de VAD: https://istupakov.github.io/onnx-asr/usage/#vad-voice-activity-detection
- Aceleración por hardware: https://istupakov.github.io/onnx-asr/installation/#hardware-acceleration
- Guía de conversión de Canary: https://istupakov.github.io/onnx-asr/conversion/#nvidia-nemo-canary
- Versión anterior: https://huggingface.co/istupakov/canary-180m-flash-onnx/tree/onnx-asr-v0.13
