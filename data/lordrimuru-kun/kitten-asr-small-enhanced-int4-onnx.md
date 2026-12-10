# LordRimuru-kun/kitten-asr-small-enhanced-int4-onnx

## Resumen

kitten-asr-small-enhanced-int4-onnx es una exportación no oficial a formato ONNX del modelo de reconocimiento automático del habla KittenML/kitten-asr-small-enhanced, publicada por el usuario LordRimuru-kun. El artefacto principal es una versión cuantizada a INT4 de los componentes del modelo (encoder de audio y decoder), pensada para su ejecución con ONNX Runtime en entornos donde no se dispone de PyTorch o donde se busca reducir el consumo de memoria y acelerar la inferencia en CPU.

El modelo base es un sistema ASR de aproximadamente 782 millones de parámetros totales, según los pesos en safetensors del repositorio. La exportación separa el modelo en un encoder de audio (721,9 MB), un decoder (318,4 MB) y una matriz de embeddings (622,3 MB en formato .bin y .npy), lo que refleja una arquitectura típica encoder-decoder para transcripción de voz. El repositorio ocupa 7,4 GB en total, aunque los artefactos INT4 son notablemente más ligeros que los pesos originales.

La relevancia de esta ficha es limitada pero concreta: se trata de un artefacto no oficial, sin licencia declarada ni idiomas especificados, con cero descargas y cero likes en el momento de la consulta. Resulta útil para quienes necesiten ejecutar ASR con ONNX Runtime en hardware modesto, pero debe evaluarse con cautela por la ausencia de garantías del autor original y la falta de documentación sobre el proceso de cuantización.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder-decoder para ASR (derivada del modelo base; detalles no disponibles) |
| Parametros totales | 782.426.112 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | INT4 (encoder y decoder en ONNX); embeddings en .bin/.npy sin cuantizar |
| Idiomas soportados | No disponible |
| Licencia | No disponible |
| Formato de pesos | ONNX (encoder y decoder INT4), .bin y .npy (embeddings) |
| Tamano del repo | 7,4 GB |
| Modelo base | KittenML/kitten-asr-small-enhanced |
| Runtime previsto | ONNX Runtime |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna del modelo base más allá de su naturaleza encoder-decoder para reconocimiento automático del habla. La exportación separa explícitamente un encoder de audio (`audio_encoder_int4.onnx`) y un decoder (`decoder_int4.onnx`), lo que es coherente con un diseño seq2seq donde el encoder procesa las características acústicas y el decoder genera la secuencia de texto. No se dispone de datos sobre el número de tokens de entrenamiento, la composición del dataset, ni si se aplicaron técnicas de RLHF o DPO.

La innovación técnica de esta publicación es la cuantización INT4 de ambos componentes del modelo y su empaquetado en ONNX para ejecución con ONNX Runtime. No hay información sobre el método de cuantización empleado (por ejemplo, cuantización de pesos únicamente frente a cuantización dinámica de activaciones), ni sobre la pérdida de precisión resultante respecto al modelo original en safetensors.

## Capacidades

- Reconocimiento automático del habla (transcripción de audio a texto), según el pipeline declarado `automatic-speech-recognition`.
- Ejecución mediante ONNX Runtime, lo que permite desplegar el modelo sin dependencia de PyTorch.
- Cuantización INT4 de encoder y decoder, orientada a reducir el uso de memoria en inferencia.
- No se ha documentado soporte de tool calling, agentes, razonamiento multi-paso ni modos de pensamiento.
- Capacidades multilingües: no disponibles (no se especifican idiomas).
- No se documentan capacidades de visión, audio generativo ni otras modalidades más allá de la transcripción.

## Casos de uso

- Transcripción de reuniones en local: el modelo puede ejecutarse con ONNX Runtime en una máquina sin GPU dedicada, procesando el audio de una reunión y generando la transcripción sin enviar datos a servicios externos.
- Subtitulado de vídeo en pipelines de edición: al estar en ONNX e INT4, puede integrarse en herramientas de postproducción que ya usan ONNX Runtime para otras tareas, reduciendo la huella de memoria del componente ASR.
- Asistentes de voz en dispositivos de borde: la cuantización INT4 y el formato ONNX facilitan el despliegue en equipos con recursos limitados, como mini-PC o sistemas embebidos con CPU x86.
- Indexación y búsqueda de archivos de audio: transcripción por lotes de grabaciones para generar índices de texto buscables, aprovechando el menor consumo de memoria del modelo cuantizado.
- Prototipado rápido de aplicaciones ASR: al no requerir PyTorch, el artefacto sirve para validar una idea de producto con ONNX Runtime antes de invertir en infraestructura mayor.
- Evaluación comparativa de cuantización: útil para investigadores que quieran medir la degradación de calidad de un modelo ASR al pasar de safetensors a INT4 ONNX en un conjunto de prueba propio.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible con precisión. Los artefactos INT4 suman aproximadamente 1,04 GB (encoder 721,9 MB + decoder 318,4 MB), más los embeddings de 622,3 MB, lo que sugiere un consumo de memoria en torno a 1,7 GB en disco y una huella en RAM/VRAM del mismo orden, sin contar overhead del runtime.
- GPU recomendadas: no disponibles. Al estar en ONNX Runtime, puede ejecutarse tanto en CPU como en GPU compatibles con los execution providers de ONNX Runtime (CUDA, DirectML, etc.).
- Cabe en GPU de consumo: previsiblemente sí, dado el tamaño de los artefactos INT4, aunque no hay confirmación del autor ni mediciones publicadas.
- Opciones de despliegue: ONNX Runtime (principal), potencialmente integrable en servidores de inferencia compatibles con ONNX.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| kitten-asr-small-enhanced-int4-onnx | 782.426.112 | No disponible | ONNX INT4 | No disponible | Hugging Face (no oficial) |
| KittenML/kitten-asr-small-enhanced (base) | 782.426.112 | No disponible | Safetensors | No disponible | Hugging Face |
| Whisper small (OpenAI) | ~244 M | 30 s de audio | Safetensors, GGUF, ONNX | MIT | Hugging Face, múltiples runtimes |
| Whisper medium (OpenAI) | ~769 M | 30 s de audio | Safetensors, GGUF, ONNX | MIT | Hugging Face, múltiples runtimes |

La comparación con Whisper es orientativa por tamaño de parámetros; no se dispone de datos de rendimiento del modelo kitten que permitan una comparación cuantitativa.

## Limitaciones y advertencias

- Exportación no oficial: el autor del artefacto no es el desarrollador del modelo base, por lo que no hay garantía de equivalencia funcional con el original.
- Licencia no disponible: no se puede confirmar si el uso comercial está permitido; debe consultarse la licencia del modelo base antes de cualquier despliegue en producción.
- Idiomas no especificados: se desconoce qué lenguas cubre el modelo y con qué calidad.
- Sin benchmarks ni métricas de calidad: no hay evidencia publicada sobre la degradación introducida por la cuantización INT4.
- Riesgo de alucinación y errores de transcripción: inherente a los sistemas ASR, agravado por la falta de evaluación del artefacto cuantizado.
- Cero descargas y cero likes: no hay señal de validación por parte de la comunidad.
- Documentación mínima: la model card solo enumera los artefactos exportados, sin instrucciones de uso, ejemplos de código ni detalles del proceso de cuantización.
- Fecha de creación futura en los metadatos (2026-12-10): conviene verificar la integridad y procedencia del repositorio.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/LordRimuru-kun/kitten-asr-small-enhanced-int4-onnx
- Modelo base: https://huggingface.co/KittenML/kitten-asr-small-enhanced
