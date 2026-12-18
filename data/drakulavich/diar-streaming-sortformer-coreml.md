# drakulavich/diar-streaming-sortformer-coreml

## Resumen

`diar-streaming-sortformer-coreml` es un repositorio espejo que contiene los modelos de diarizacion de hablantes en streaming de NVIDIA Sortformer convertidos a CoreML para Apple Silicon. El autor original de la conversion es FluidInference, y este repositorio (mantenido por drakulavich) replica byte a byte los ficheros de una revision concreta del repositorio original para garantizar que las descargas fijadas por el proyecto kesha-voice-kit sobrevivan a cambios en el upstream.

El modelo resuelve el problema de la diarizacion de hablantes (identificar quien habla en cada momento de una grabacion o flujo de audio) en tiempo real sobre hardware Apple, con hasta cuatro hablantes simultaneos. Se distribuye en seis variantes que equilibran latencia y calidad: las variantes "Fastest" y "NVIDIA Low" ofrecen una latencia de aproximadamente 1,04 s, mientras que las variantes "NVIDIA High" alcanzan una latencia de unos 30,4 s pero mayor calidad, pensadas para procesamiento offline.

Es relevante porque permite ejecutar diarizacion en local en Macs con Apple Silicon sin depender de GPU NVIDIA ni de servicios en la nube, integrandose mediante el framework FluidAudio en Swift. El repositorio ocupa 0,2 GB y se publica bajo licencia CC-BY-4.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Sortformer (transformer con atencion nest, convertido a CoreML) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (ventana de streaming configurable via chunk_len, chunk_left_context y chunk_right_context) |
| Tipos de cuantizacion | no disponible (artefactos CoreML `.mlmodelc`; no se detallan precisiones) |
| Idiomas soportados | no disponible (modelo de audio, independiente del idioma) |
| Licencia | cc-by-4.0 |
| Formato de pesos | CoreML (`.mlmodelc`) |

Variantes incluidas en el repositorio:

| Variante | Fichero | Latencia | Caso de uso |
|---|---|---|---|
| Fastest v2 | `Sortformer_v2.mlmodelc` | ~1,04 s | Streaming de baja latencia |
| Fastest v2.1 | `Sortformer_v2.1.mlmodelc` | ~1,04 s | Streaming de baja latencia |
| NVIDIA Low v2 | `SortformerNvidiaLow_v2.mlmodelc` | ~1,04 s | Streaming de baja latencia |
| NVIDIA Low v2.1 | `SortformerNvidiaLow_v2.1.mlmodelc` | ~1,04 s | Streaming de baja latencia |
| NVIDIA High v2 | `SortformerNvidiaHigh_v2.mlmodelc` | ~30,4 s | Mejor calidad, offline |
| NVIDIA High v2.1 | `SortformerNvidiaHigh_v2.1.mlmodelc` | ~30,4 s | Mejor calidad, offline |

Parametros de configuracion por variante:

| Parametro | Default | NVIDIA Low | NVIDIA High |
|---|---|---|---|
| chunk_len | 6 | 6 | 340 |
| chunk_right_context | 7 | 7 | 40 |
| chunk_left_context | 1 | 1 | 1 |
| fifo_len | 40 | 188 | 40 |
| spkcache_len | 188 | 188 | 188 |

## Arquitectura y entrenamiento

El modelo es una conversion a CoreML de Sortformer de NVIDIA, un sistema de diarizacion de hablantes basado en transformer con un mecanismo de atencion denominado "nest" (nest_encoder_embs, de dimension 192) que se usa para discriminar entre hablantes. La arquitectura procesa caracteristicas de espectrograma Mel (chunk de forma `[1, 8*(C+L+R), 128]`) y mantiene un estado de streaming compuesto por una cache de hablantes (`spkcache`, hasta 188 embeddings de dimension 512) y una cola FIFO (`fifo`, hasta 40 o 188 embeddings de 512 dimensiones segun la variante).

La salida principal es `speaker_preds`, con probabilidades por hablante (hasta 4 hablantes) para cada frame, junto con embeddings pre-encoder y embeddings nest para la actualizacion del estado. La version de pesos `v2.1` es, segun NVIDIA, mas robusta en escenarios de reunion. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO.

## Capacidades

- Diarizacion de hablantes en streaming: identifica hasta 4 hablantes con probabilidades por frame.
- Procesamiento por chunks con contexto izquierdo y derecho configurables, lo que permite operar en modo streaming de baja latencia o en modo batch offline.
- Gestion de estado entre chunks mediante cache de hablantes (`spkcache`) y cola FIFO (`fifo`), lo que mantiene la consistencia de identidades a lo largo de una sesion.
- Procesamiento batch completo (`processComplete`) que devuelve una linea temporal de segmentos por hablante.
- Ejecucion en Apple Silicon via CoreML, integrable en aplicaciones Swift mediante FluidAudio.
- No dispone de generacion de texto, razonamiento, codigo, vision ni tool calling: es un modelo puramente de audio.

## Casos de uso

- Transcripcion de reuniones con etiquetado de hablante: usar la variante NVIDIA High v2.1 en modo offline para obtener la mejor calidad de diarizacion y combinar la linea temporal de segmentos con un motor ASR que asigne cada transcripcion al hablante correspondiente.
- Subtitulado en directo en macOS/iOS: la variante Fastest v2.1 con latencia de ~1,04 s permite etiquetar hablantes en tiempo real mientras se transcribe, adecuada para apps de accesibilidad.
- Analisis de llamadas de atencion al cliente: procesar grabaciones batch con la variante NVIDIA High para separar intervenciones de agente y cliente y calcular tiempos de habla, silencios y solapamientos.
- Sistemas de actas automaticas en local: integrar el diarizador en una app Swift para Mac que procese reuniones sin enviar audio a la nube, manteniendo la privacidad.
- Investigacion en procesamiento de audio: usar las salidas `chunk_pre_encoder_embs` y `nest_encoder_embs` como representaciones para tareas posteriores de reconocimiento o clustering de hablantes.
- Deteccion de solapamientos (overlap) en audio: las probabilidades por frame de hasta 4 hablantes permiten identificar tramos donde varios hablantes coinciden, util en analisis de debates o entrevistas.
- Integracion en pipelines de voz en tiempo real (asistentes, grabadoras): la API de streaming con `processSamples` permite alimentar chunks de audio segun llegan y actualizar el estado incrementalmente.

## Benchmarks y rendimiento

Datos de rendimiento publicados en la model card:

| Metrica | Default | NVIDIA High |
|---|---|---|
| Latencia | ~1,12 s | ~30,4 s |
| RTFx (M4 Max) | ~5,7x | ~125,3x |

No se han publicado resultados de benchmarks de calidad (DER, WER, etc.) en la informacion disponible.

## Requisitos de hardware

- Ejecucion en Apple Silicon mediante CoreML; no se especifican requisitos de VRAM porque el modelo corre en el hardware unificado de los Macs.
- Tamano del repositorio: 0,2 GB, por lo que el modelo cabe con holgura en cualquier Mac con Apple Silicon.
- Rendimiento medido en M4 Max: RTFx de ~5,7x en configuracion Default y ~125,3x en NVIDIA High.
- No hay soporte documentado para GPU NVIDIA, CUDA ni despliegue con vLLM, llama.cpp, Ollama o TGI; el despliegue previsto es via CoreML y FluidAudio (Swift).
- No se dispone de datos de VRAM ni de latencia para otros chips Apple distintos del M4 Max.

## Comparativa con modelos similares

| Modelo | Tipo | Hablantes | Latencia | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| diar-streaming-sortformer-coreml | Sortformer CoreML (streaming) | Hasta 4 | ~1,04 s (Low/Fastest) / ~30,4 s (High) | CC-BY-4.0 | Hugging Face (espejo) |
| FluidInference/diar-streaming-sortformer-coreml | Sortformer CoreML (streaming) | Hasta 4 | Igual (es el upstream) | CC-BY-4.0 | Hugging Face |
| Sortformer original de NVIDIA | Sortformer (PyTorch) | Hasta 4 | no disponible | no disponible en la informacion | no disponible |

No se dispone de datos de benchmarks comparativos con otros diarizadores (por ejemplo, pyannote) en la informacion proporcionada.

## Limitaciones y advertencias

- Es un repositorio espejo: los ficheros son una copia byte a byte de una revision concreta del upstream FluidInference; no incluye mejoras ni mantenimiento propio.
- El modelo esta limitado a un maximo de 4 hablantes simultaneos.
- La variante NVIDIA High tiene una latencia de ~30,4 s, por lo que no es adecuada para streaming en tiempo real.
- No se dispone de informacion sobre sesgos, idiomas ni calidad en condiciones de ruido.
- Licencia CC-BY-4.0: permite uso comercial con atribucion; es necesario citar a los autores originales (NVIDIA y FluidInference).
- El despliegue esta orientado a Apple Silicon via CoreML y FluidAudio; no hay soporte documentado para otras plataformas.
- No se han publicado metricas de calidad (DER) en la informacion disponible, por lo que no se puede evaluar su precision frente a alternativas.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/drakulavich/diar-streaming-sortformer-coreml
- Repositorio upstream: https://huggingface.co/FluidInference/diar-streaming-sortformer-coreml/tree/ae9a27ab45dc0aa3abede7d2d6bad2b7a69aa6d1
- Proyecto kesha-voice-kit: https://github.com/drakulavich/kesha-voice-kit
- Issue de referencia: https://github.com/drakulavich/kesha-voice-kit/issues/1740
