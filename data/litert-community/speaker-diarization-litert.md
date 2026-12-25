# litert-community/Speaker-Diarization-LiteRT

## Resumen

Speaker Diarization LiteRT es un paquete de modelos convertidos para ejecutar diarizacion de hablantes ("quien habla y cuando") completamente en dispositivo, siguiendo la receta de pyannote/speaker-diarization-3.1. Lo publica la organizacion litert-community, orientada a llevar modelos de IA a entornos LiteRT (Android, web, edge), y combina dos piezas: un modelo de segmentacion pyannote (PyanNet con SincNet y BiLSTM) exportado a ONNX para ejecucion en CPU, y un extractor de embeddings de hablante WeSpeaker ResNet34 convertido a TFLite en fp16 para ejecucion en GPU/NPU.

El problema que resuelve es la necesidad de transcribir reuniones, entrevistas o llamadas identificando quien habla sin enviar audio a la nube. Los modelos originales de pyannote rondan decenas de millones de parametros y dependen de PyTorch; esta conversion reduce la segmentacion a 1,5 millones de parametros y el extractor a 6,6 millones, con medidas de latencia en dispositivo publicadas (entre 1,99 ms y 186 ms p50 segun plataforma). Es relevante ahora porque el stack funciona en telefonos Android, Raspberry Pi 5 y navegador con WebGPU, con alta fidelidad numerica frente a las referencias de PyTorch.

El repositorio tiene 412 descargas y 3 likes, fue creado en julio de 2026 y actualizado en diciembre de 2026. La libreria declarada es litert y la licencia MIT, aunque los pesos del extractor WeSpeaker estan bajo CC-BY-4.0 y la segmentacion bajo MIT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Pipeline de dos modelos: segmentacion PyanNet (SincNet + BiLSTM) y embedding de hablante ResNet34 con StatsPool |
| Parametros totales | 8,1 M en total: 6,6 M (extractor WeSpeaker ResNet34) + 1,5 M (segmentacion pyannote) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No es un modelo de contexto: ventanas de 10 s (160.000 muestras a 16 kHz) para segmentacion y clips de 5,015 s (500 tramas) para embedding |
| Tipos de cuantizacion | fp16 en el extractor TFLite (13,4 MB); ONNX de segmentacion en precision de exportacion |
| Idiomas soportados | No disponible (depende del modelo de reconocimiento de voz que acompane) |
| Licencia | MIT (repositorio y segmentacion); pesos del extractor CC-BY-4.0 |
| Formato de pesos | TFLite (extractor) y ONNX (segmentacion) |

Detalle de ficheros:

| Fichero | Modelo | Runtime | Licencia |
|---|---|---|---|
| wespeaker_emb_fp16.tflite | WeSpeaker ResNet34, embedding de hablante | LiteRT CompiledModel GPU | CC-BY-4.0 (pesos) |
| pyannote_seg30.onnx | pyannote segmentation-3.0 (PyanNet SincNet+BiLSTM) | onnxruntime CPU | MIT |

## Arquitectura y entrenamiento

La solucion reproduce el pipeline de referencia de pyannote/speaker-diarization-3.1: ventanas deslizantes de 10 s, argmax sobre el powerset de clases locales, generacion de unidades por ventana y hablante local con suficiente habla en solitario, extraccion de embedding de cada unidad, agrupamiento aglomerativo con enlace de centroide y distancia coseno (umbral 0,7046 de la configuracion 3.1) y costura de la linea temporal global.

El extractor de embeddings es una CNN pura sin maxpool en el stem (ResNet34 con StatsPool) convertible sin reescritura salvo el ajuste de la desviacion tipica del StatsPool a varianza insesgada reescalada para seguridad en fp16. Se convirtio a TFLite mediante litert-torch con cosine 1.0000 frente a PyTorch y 0,99997 en dispositivo con fp16. La segmentacion BiLSTM no tiene kernel de GPU movil, asi que se ejecuta en CPU (ONNX) y el CNN de embeddings en GPU; en un Pixel 8a (Tensor G3) los 108 de 108 nodos del embedding quedaron en LITERT_CL con una sola particion. Los datos de entrenamiento no se detallan en la informacion disponible; proceden de los modelos originales (pyannote y WeSpeaker en VoxCeleb).

## Capacidades

- Diarizacion de hablantes ("quien habla y cuando") en audio mono a 16 kHz, hasta 3 hablantes locales y 2 concurrentes por ventana de 10 s.
- Salida por tramas de aproximadamente 17 ms con probabilidades logaritmicas sobre las clases del powerset {vacio, s1, s2, s3, s1s2, s1s3, s2s3}.
- Generacion de embeddings de hablante de 256 dimensiones, L2-normalizables para comparacion por coseno.
- Ejecucion en dispositivo en Android (LiteRT GPU/NPU), navegador (LiteRT.js WebGPU) y CPU con XNNPACK (Raspberry Pi).
- Composicion con sistemas de reconocimiento automatico del habla para transcripcion etiquetada por hablante (el pipeline declarado es automatic-speech-recognition).
- No incluye: generacion de texto, razonamiento, codigo, tool calling, agentes ni capacidades de vision o audio generativo.

## Casos de uso

- Transcripcion de reuniones en local: diarizar pistas de audio en un portatil o movil y alinear la salida con un ASR para obtener actas con etiquetas de hablante sin enviar datos a la nube.
- Notas de reuniones en Android: integrar los dos modelos en una app Kotlin con LiteRT GPU y onnxruntime y procesar grabaciones en el propio dispositivo; la latencia publicada en Galaxy S26 es de 1,99 ms p50 en NPU y 6,05 ms p50 en GPU.
- Entrevistas y periodismo: segmentar conversaciones de dos o tres personas y separar intervenciones para revision editorial o busqueda por hablante.
- Atribucion en centros de llamadas: separar las voces de agente y cliente para auditar llamadas y generar metricas de tiempo de habla por hablante, con bajo consumo en dispositivos edge.
- Kioscos y asistencia en Raspberry Pi 5: diarizar audio entrante en CPU (186 ms p50 con 4 hilos en XNNPACK) en hardware de bajo coste para dispositivos de sala o recepcion.
- Aplicaciones web en cliente: usar LiteRT.js con WebGPU (3,85 ms p50 en Chromium 151 sobre M4 Max) para previsualizar la linea temporal de hablantes en el navegador antes de subir un audio.
- Analisis forense o de investigacion: comparar embeddings de 256 dimensiones entre fragmentos de audio con distancia coseno y umbral 0,7046 para agrupar voces en grabaciones locales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de precision sobre datasets (por ejemplo DER en AMI o DIHARD) en la informacion disponible. Si aparecen las siguientes mediciones de latencia y fidelidad en dispositivo:

| Plataforma | Runtime y acelerador | Latencia p50 | Fidelidad reportada | Fecha |
|---|---|---|---|---|
| Galaxy S26 | LiteRT 2.2.0, GPU (ML Drift) | 6,05 ms | No detallada | 2026-08-25 |
| Galaxy S26 | LiteRT 2.2.0, NPU (QNN/HTP) | 1,99 ms | No detallada | 2026-08-25 |
| Raspberry Pi 5 | LiteRT 2.2.0.dev20260804, CPU/XNNPACK 4 hilos | 186 ms | No detallada | 2026-08-31 |
| Navegador (Chromium 151, M4 Max) | LiteRT.js 2.5.3, WebGPU | 3,85 ms | Salida identica a CPU | 2026-08-11 |
| Pixel 8a (Tensor G3) | LiteRT CompiledModel GPU | No detallada | Cosine 0,99997 (fp16) vs PyTorch | No detallada |
| ONNX segmentacion | onnxruntime CPU | No detallada | Correlacion 1,0 y 100% de acuerdo de argmax por trama vs PyTorch | No detallada |

## Requisitos de hardware

- Memoria: el extractor TFLite fp16 ocupa 13,4 MB de pesos; la segmentacion ONNX es de 1,5 M de parametros. Los requisitos de VRAM/RAM son minimos y no se publica una cifra de pico.
- GPU en dispositivo: GPU movil compatible con LiteRT (validado en Tensor G3 del Pixel 8a con 108 de 108 nodos en LITERT_CL), NPU QNN/HTP en Galaxy S26 y WebGPU en navegador.
- CPU: onnxruntime para la segmentacion en cualquier CPU; validado en Raspberry Pi 5 con XNNPACK a 4 hilos.
- Portatiles y sobremesa: no se publican pruebas con A100, H100 ni RTX 4090; la orientacion es edge y navegador.
- Despliegue: LiteRT CompiledModel (Android), ai_edge_litert Interpreter (Python), LiteRT.js (web) y onnxruntime (CPU). No se menciona soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y rendimiento: entre 1,99 ms y 186 ms p50 segun plataforma segun la tabla anterior; throughput no publicado.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / ventana | Ejecucion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Speaker Diarization LiteRT (este) | 8,1 M en dos piezas | Ventanas de 10 s + clips de 5,015 s | LiteRT GPU/NPU, ONNX CPU, WebGPU | MIT + CC-BY-4.0 (pesos) | Hugging Face, litert-community |
| pyannote/speaker-diarization-3.1 | No disponible en la ficha | Basado en ventanas de 10 s (misma receta) | PyTorch, orientado a servidor | Modelo base con condiciones de pyannote (no detalladas aqui) | Hugging Face, pyannote |
| pyannote/segmentation-3.0 | 1,5 M (solo segmentacion) | Ventanas de 10 s | PyTorch | MIT | Hugging Face, pyannote |
| pyannote/wespeaker-voxceleb-resnet34-LM | 6,6 M (solo embedding) | Clips de 5,015 s | PyTorch | CC-BY-4.0 (pesos) | Hugging Face, pyannote |

El paquete LiteRT es funcionalmente equivalente a la receta 3.1 pero sustituye primitivas PyTorch por TFLite y ONNX para despliegue en dispositivo; no se han publicado comparativas de DER frente a la version original en esta informacion.

## Limitaciones y advertencias

- Es un componente de diarizacion, no un ASR completo: la etiqueta de pipeline automatic-speech-recognition no implica transcripcion de texto; hace falta un modelo de reconocimiento de voz adicional.
- Maximo de 3 hablantes locales y 2 concurrentes por ventana de 10 s; escenas con mas solapamiento o mas voces requieren otro enfoque.
- La segmentacion corre en CPU porque el BiLSTM no tiene kernel de GPU movil; en dispositivos muy limitados esto marca el cuello de botella (hasta 186 ms p50 en Raspberry Pi 5).
- El umbral de agrupamiento 0,7046 procede de la configuracion 3.1 y es sensible a dominios acusticos distintos de los de entrenamiento (VoxCeleb); puede requerir reajuste.
- El fbank de entrada debe seguir exactamente la especificacion (kaldi log-mel 80 bins, ventana hamming 25/10 ms, dither 0, multiplicacion por 32768 y CMN); cualquier desviacion degrada el embedding.
- Licencias cruzadas: el repositorio declara MIT, pero los pesos del extractor WeSpeaker estan bajo CC-BY-4.0, lo que exige atribucion; verificar el cumplimiento si se redistribuye.
- No se publican resultados de DER ni evaluaciones de sesgo por genero, edad o acento.
- No se detallan los idiomas soportados; la diarizacion depende de caracteristicas acusticas y puede sesgarse frente a idiomas o condiciones de ruido no representados.

## Enlaces

- [Ficha en Hugging Face](https://huggingface.co/litert-community/Speaker-Diarization-LiteRT)
- [Modelo base pyannote/speaker-diarization-3.1](https://huggingface.co/pyannote/speaker-diarization-3.1)
- [Extractor pyannote/wespeaker-voxceleb-resnet34-LM](https://huggingface.co/pyannote/wespeaker-voxceleb-resnet34-LM)
- [Registro de mediciones edge-compat](https://github.com/john-rocky/edge-compat/blob/main/cards/speaker-diarization/CARD.md)
