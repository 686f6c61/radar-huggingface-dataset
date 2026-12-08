# EIDORA/Wav2Vec2_Base_Speech

## Resumen

EIDORA/Wav2Vec2_Base_Speech es un paquete ONNX publicado por EIDORA que adapta el checkpoint `facebook/wav2vec2-base` para extraccion de embeddings de audio. El modelo original, desarrollado por Meta AI (FAIR), es un codificador Wav2Vec2 entrenado de forma auto-supervisada sobre 960 horas de audio en ingles (LibriSpeech) sin transcripciones. Esta version concreta no realiza reconocimiento de voz: toma una senal de audio, extrae caracteristicas acusticas y las agrega en un unico vector de 768 dimensiones normalizado con L2.

La relevancia practica del paquete es que empaqueta el encoder en un grafo ONNX (opset 17) ejecutable con onnxruntime en CUDA, CoreML o CPU, con un contrato de entrada y salida fijo y sencillo de integrar en pipelines. Resulta util para tareas de comparacion y agrupamiento de fragmentos cortos de habla, no para transcripcion, diarizacion ni deteccion de emociones.

El modelo tiene aproximadamente 95 millones de parametros (arquitectura base de Wav2Vec2), procesa hasta 2 segundos de audio por elemento (32.000 muestras a 16 kHz) y se distribuye bajo licencia Apache-2.0. Su limitacion principal es que solo representa el tramo inicial por defecto y que el audio musical o ambiental no produce similitudes de habla significativas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Wav2Vec2 Base (encoder convolucional + transformer, auto-supervisado) |
| Parametros totales | aproximadamente 95 millones (checkpoint base de Wav2Vec2) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | hasta 32.000 muestras de audio (2 segundos a 16 kHz) |
| Tipos de cuantizacion | no disponible (el paquete se publica como ONNX float32; no se documentan variantes cuantizadas) |
| Idiomas soportados | no disponible (entrenado sobre ingles de LibriSpeech; la model card no declara lista de idiomas) |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (opset 17), ejecutable con onnxruntime |

## Arquitectura y entrenamiento

El modelo subyacente es Wav2Vec2 Base: un extractor de caracteristicas convolucional que opera directamente sobre la forma de onda cruda, seguido de un transformer que produce representaciones contextuales. El preentrenamiento fue auto-supervisado sobre 960 horas de LibriSpeech (audio de audiolibros de LibriVox en ingles), sin supervision de transcripciones, segun el paper wav2vec 2.0 de Baevski et al. (NeurIPS 2020). El checkpoint fijado es la revision `0b5b8e868dd84f03fd87d01f9c4ff0f080fecfe8` de `facebook/wav2vec2-base`, identificado como el modelo Base sin fine-tuning de reconocimiento de voz.

La adaptacion de EIDORA anade pooling y normalizacion sobre el checkpoint original: el grafo ONNX recibe el tensor `waveform` (float32, `[1, 32000]`) y `valid_samples` (int64, `[1]`), calcula la media temporal de los estados ocultos finales usando la longitud valida y aplica normalizacion L2 para producir `embedding` (float32, `[1, 768]`). El preprocesado (mezcla a mono, remuestreo a 16 kHz, relleno con ceros de entradas cortas) lo realiza la propia plataforma EIDORA. No se describe ningun fine-tuning supervisado adicional ni entrenamiento con RLHF/DPO.

## Capacidades

- Extraccion de embeddings de audio: genera un vector de 768 dimensiones por fragmento de habla.
- Comparacion de similitud mediante coseno sobre embeddings normalizados L2.
- Agrupamiento y proyeccion de grabaciones cortas de voz para exploracion de datasets.
- Procesamiento de multiples formatos de audio de entrada (WAV, FLAC, MP3, M4A, AAC, Ogg, Opus, WMA, AIFF) a traves del preprocesado de EIDORA.
- Soporte de seleccion de canal de audio (mezcla mono o canal concreto) y de posicion del extracto (inicio, centro, final o tiempo de inicio personalizado).
- Ejecucion en onnxruntime con proveedores CUDA, CoreML y CPU.
- No realiza transcripcion, identificacion de hablante ni deteccion de emociones.
- No soporta tool calling, agentes ni razonamiento multi-paso (no es un modelo generativo).

## Casos de uso

- Agrupamiento de entrevistas de historia oral: extraer embeddings de fragmentos de 2 segundos y agrupar grabaciones por similitud acustica para organizar archivos orales antes de una revision manual.
- Deduplicacion de clips de narracion: comparar embeddings de fragmentos de audiolibros o locuciones para detectar tomas repetidas o casi identicas en un catalogo.
- Exploracion de datasets de voz: proyectar embeddings en 2D para inspeccionar la diversidad de un corpus de habla y detectar segmentos anomalos (silencio, ruido, clipping).
- Recuperacion por similitud de audio: indexar embeddings de fragmentos cortos y recuperar los mas parecidos a una consulta de referencia dentro de una biblioteca de grabaciones.
- Control de calidad de grabaciones: comparar la representacion de un fragmento con la de una referencia limpia para detectar degradaciones por ruido de fondo o condiciones de grabacion distintas.
- Preprocesado para pipelines de clasificacion downstream: usar el vector de 768 dimensiones como caracteristica de entrada para un clasificador ligero entrenado por el equipo (por ejemplo, genero, tipo de contenido o canal).
- Segmentacion previa a transcripcion: dividir grabaciones largas en extractos de 2 segundos, generar embeddings y detectar cambios de condiciones acusticas antes de enviar el audio a un ASR separado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja; el modelo base ronda los 95 millones de parametros y el paquete ocupa 0,4 GB, por lo que la inferencia en float32 cabe holgadamente en GPUs de consumo.
- GPU recomendadas: cualquier GPU con soporte CUDA (por ejemplo, RTX 3060 en adelante) es suficiente; tambien puede ejecutarse en CPU para cargas por lotes pequenas.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU moderna con al menos 2-4 GB de VRAM disponible.
- Opciones de despliegue: onnxruntime con proveedores CUDA, CoreML o CPU; la plataforma EIDORA como entorno de ejecucion del paquete.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto de audio | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| EIDORA/Wav2Vec2_Base_Speech | aproximadamente 95 M | 2 s (32.000 muestras) | Embeddings de habla | Apache-2.0 | ONNX en Hugging Face |
| facebook/wav2vec2-base | aproximadamente 95 M | variable (forma de onda completa) | Representaciones de habla | Apache-2.0 | PyTorch en Hugging Face |
| facebook/wav2vec2-base-960h | aproximadamente 95 M | variable | Reconocimiento de voz (ASR) | Apache-2.0 | PyTorch en Hugging Face |
| openai/whisper-base | aproximadamente 74 M | 30 s | Transcripcion multilingue | MIT | PyTorch en Hugging Face |

La comparativa se limita a modelos de la misma familia o categoria; no se dispone de datos de rendimiento comparativo para este paquete concreto.

## Limitaciones y advertencias

- Solo procesa hasta 2 segundos por elemento, tomados del inicio por defecto; el resto de la grabacion se descarta salvo que se divida en extractos.
- Longitud minima de 400 muestras validas tras remuestrear a 16 kHz; extractos mas cortos pueden fallar en inferencia.
- El audio musical o ambiental puede no producir similitudes de habla significativas.
- No transcribe, no identifica hablantes y no detecta emociones.
- Entrenado sobre ingles de LibriSpeech; el comportamiento sobre otros idiomas no esta documentado y puede degradarse.
- Las similitudes pueden verse afectadas por silencio, ruido de fondo, clipping y cambios en las condiciones de grabacion.
- Los grupos obtenidos en una proyeccion no implican un evento, hablante o significado compartido.
- La licencia Apache-2.0 permite uso comercial, pero exige preservar la atribucion y el aviso de licencia al redistribuir los pesos ONNX adaptados.
- Los proveedores de ejecucion declarados (CUDA, CoreML, CPU) dependen del runtime, sistema operativo y hardware instalados; no se garantiza que todos hayan sido probados.
- Riesgo de alucinacion no aplica por no ser un modelo generativo; el riesgo equivalente es interpretar similitudes acusticas como equivalencia semantica.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/EIDORA/Wav2Vec2_Base_Speech
- Checkpoint original: https://huggingface.co/facebook/wav2vec2-base
- Revision fijada: https://huggingface.co/facebook/wav2vec2-base/blob/0b5b8e868dd84f03fd87d01f9c4ff0f080fecfe8/README.md
- Paper wav2vec 2.0: https://arxiv.org/abs/2006.11477
- Repositorio fairseq (ejemplos wav2vec): https://github.com/facebookresearch/fairseq/tree/main/examples/wav2vec#wav2vec-20
- Corpus LibriSpeech en OpenSLR: https://www.openslr.org/12/
