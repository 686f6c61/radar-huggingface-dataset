# BuilderHelm/Nemotron-3-Diarization-CoreML

## Resumen

Nemotron 3 Diarization Core ML es una conversión a Core ML del modelo NVIDIA Nemotron 3 Diarization, un sistema de diarización de hablantes en streaming (Sortformer) con capacidad para hasta 8 hablantes, desarrollado originalmente por NVIDIA y portado a Apple Silicon por BuilderHelm AI. El modelo base es un transformer de 31 capas con RoPE de aproximadamente 100 millones de parámetros, con una resolución de salida de 10 ms por frame, pensado para identificar quién habla y cuándo en una señal de audio.

La aportación de esta conversión es la ejecución completamente en dispositivo (on-device) sobre el Neural Engine de Apple, con cuantización W8A8 en las variantes de grafo dividido que reducen el peso a 95,5 MB y ejecutan el 100% del transformer en la ANE, alcanzando 506 veces tiempo real en una Mac M5 física. Para cargas por lotes en GPU, la variante `offline` en FP16 llega a 1.150 veces tiempo real.

El modelo es relevante porque permite diarización de reuniones y audio en vivo sin enviar datos a la nube, con latencias de entre 1,04 s y 30,40 s según el preset, y con una huella de memoria física de solo 43,8 MB en el caso ANE. La licencia OpenMDW 1.1 y el soporte para macOS 14+ e iOS 17+ lo hacen apto para aplicaciones de escritorio y móviles de Apple.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de 31 capas con RoPE (Sortformer, diarizacion en streaming) |
| Parametros totales | ~100 M (modelo base) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (ventana de audio por chunk: 0,72 s a 27,20 s segun preset) |
| Tipos de cuantizacion | FP16 y W8A8 (pesos y activaciones de 8 bits) |
| Idiomas soportados | no disponible (la diarizacion es independiente del idioma) |
| Licencia | OpenMDW 1.1 |
| Formato de pesos | `.mlmodelc` compilado para Core ML, mas `pre_encode_proj_t.bin` y `learnable_sil_emb.bin` |
| Resolucion de salida | 10 ms por frame |
| Hablantes maximos | 8 |
| Plataformas | macOS 14+ e iOS 17+ sobre Apple Silicon |
| Tamano del repo | 1,2 GB |

## Arquitectura y entrenamiento

El modelo base es un transformer de 31 capas con codificacion posicional rotatoria (RoPE) que implementa el esquema Sortformer para diarizacion de hablantes en streaming, con una resolucion temporal de salida de 10 ms por frame y soporte de hasta 8 hablantes simultaneos. La conversion a Core ML mantiene los pesos originales de `nvidia/Nemotron-3-Diarization@52a43267`; los siete presets comparten exactamente los mismos pesos y difieren unicamente en la geometria de chunk de streaming y en la particion del grafo computacional.

La innovacion tecnica principal de esta version es la particion en grafo dividido (`split-graph`) con cuantizacion W8A8, que permite ejecutar el 100% de las 31 capas del transformer en el Neural Engine de Apple. Los presets monolíticos en FP16 ejecutan parte del calculo en GPU. La latencia se calcula como `(chunk + right_context) × 80 ms`. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni el uso de RLHF o DPO en la informacion proporcionada.

## Capacidades

- Diarizacion de hablantes en streaming y por lotes, con hasta 8 hablantes identificados por turno.
- Deteccion de actividad de voz (voice activity detection) integrada en el pipeline.
- Procesamiento en tiempo real con latencias desde 1,04 s (preset `fast`/`low`) hasta 30,40 s (preset `offline`).
- Ejecucion completamente en dispositivo sobre Apple Silicon, sin dependencia de servicios en la nube.
- Memoria acotada O(1) para diarizacion de ficheros completos mediante la libreria BuilderHelmAudio.
- Sesiones de streaming aisladas por flujo para diarizacion en vivo.
- Ejecucion en Neural Engine (ANE) con los presets W8A8 y FP16 ANE; ejecucion en GPU con el preset `offline`.
- Soporte de audio de hasta 17,5 minutos procesado en 2,07 s con el preset `c128_split_w8a8`.
- No se documentan capacidades de vision, audio generativo, tool calling ni agentes; el modelo es exclusivamente de diarizacion.

## Casos de uso

- Transcripcion de reuniones con etiquetado de hablantes: el preset `c128_split_w8a8` procesa 17,5 minutos de audio en 2,07 s con una huella de 43,8 MB, lo que permite etiquetar actas de reunion en una app de macOS sin subir el audio a la nube.
- Diarizacion en vivo en videollamadas: el preset `fast32_split_w8a8` ofrece 2,88 s de latencia con ejecucion 100% en ANE, adecuado para resaltar visualmente al hablante activo en tiempo real.
- Aplicaciones iOS de notas de voz: con macOS 14+ e iOS 17+ como plataformas objetivo y bundles de 95,5 MB, el modelo cabe en una app movil y procesa el audio localmente, preservando la privacidad.
- Analisis forense o de compliance de grabaciones: el preset `offline` en FP16 alcanza 1.150 veces tiempo real (3,13 s por hora de audio) en GPU, lo que permite procesar grandes volumenes de grabaciones por lotes.
- Subtitulado y transcripcion con separacion de interlocutores: la resolucion de 10 ms por frame y el soporte de hasta 8 hablantes permiten alinear turnos de habla con transcripciones en pipelines de accesibilidad.
- Investigacion en procesamiento de audio: la licencia OpenMDW 1.1 y la disponibilidad de los siete presets con los mismos pesos facilitan experimentos comparativos de precision y latencia entre configuraciones FP16 y W8A8.
- Integracion en herramientas de productividad para Mac: la libreria BuilderHelmAudio expone `MeetingDiarizer.load(preset:)` y sesiones de streaming, lo que simplifica incorporar diarizacion a apps de escritorio existentes.

## Benchmarks y rendimiento

| Metrica | c128_split_w8a8 | s32_split_w8a8 | offline (FP16) |
|---|---|---|---|
| Precision | W8A8 | W8A8 | FP16 |
| Tamano de descarga | 95,5 MB (+2 MB auxiliares) | 95,5 MB (+2 MB auxiliares) | 190 MB |
| Audio por llamada | 10,24 s | 2,56 s | 27,20 s |
| Latencia | 10,56 s | 2,88 s | 30,40 s |
| Velocidad | 506x tiempo real (2,07 s para 17,5 min) | no disponible | 1.150x tiempo real (3,13 s por hora) |
| Huella fisica pico | 43,8 MB | no disponible | 111,7 MB |
| DER en AMI ES2004a | 30,90% | 30,74% | no disponible |
| Hablantes detectados en AMI ES2004a | 4 / 4 | 4 / 4 | no disponible |
| Compute | ANE | ANE | GPU |

Los resultados de DER en AMI ES2004a de las variantes W8A8 igualan la precision FP16 segun la model card. No se han publicado en la informacion disponible resultados de benchmarks estandar como MMLU, HumanEval o GSM8K, que no aplican a un modelo de diarizacion.

## Requisitos de hardware

- Plataformas objetivo: Apple Silicon Mac con macOS 14 o superior, y dispositivos iOS 17 o superior.
- Validacion realizada en una Mac M5 fisica con configuraciones `CPU_AND_NE` y `ALL`.
- VRAM/huella: 43,8 MB de memoria fisica pico con `c128_split_w8a8`; 111,7 MB con `offline`.
- Presets W8A8 (`c128_split_w8a8`, `s32_split_w8a8`): ejecucion 100% en Neural Engine, 95,5 MB de descarga.
- Presets FP16 (`offline`, `fast128`, `fast32`, `fast`, `low`): 190 MB de descarga; `offline` requiere GPU.
- Despliegue mediante Core ML y la libreria Swift BuilderHelmAudio; no se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este formato.
- Throughput: 506x tiempo real en ANE con W8A8 y 1.150x tiempo real en GPU con `offline`.
- No se dispone de informacion sobre requisitos para GPUs NVIDIA o AMD; el modelo esta limitado a hardware Apple.

## Comparativa con modelos similares

| Modelo | Parametros | Hablantes | Contexto/ventana | Licencia | Plataforma |
|---|---|---|---|---|---|
| Nemotron 3 Diarization Core ML (este) | ~100 M | 8 | chunks de 0,72 s a 27,20 s | OpenMDW 1.1 | Apple Silicon (ANE/GPU) |
| nvidia/Nemotron-3-Diarization (base) | ~100 M | 8 | no disponible | no disponible | GPU NVIDIA (formato original) |
| Alternativas de diarizacion (pyannote, NeMo) | no disponible | no disponible | no disponible | no disponible | no disponible |

La informacion proporcionada solo permite comparar con el modelo base de NVIDIA, del que este es una conversion directa con los mismos pesos. No se dispone de datos de benchmarks ni especificaciones de otras alternativas de diarizacion en la informacion disponible.

## Limitaciones y advertencias

- El modelo esta limitado a hardware Apple Silicon con macOS 14+ o iOS 17+; no es ejecutable en GPUs NVIDIA, AMD o en CPU x86.
- La validacion se realizo unicamente en una Mac M5 fisica; el rendimiento en otros chips de la familia M no esta documentado.
- El maximo es de 8 hablantes simultaneos; escenarios con mas interlocutores no estan soportados.
- El DER reportado en AMI ES2004a es de aproximadamente el 30%, lo que implica una tasa de error no despreciable en condiciones reales de solapamiento o ruido.
- No se dispone de informacion sobre sesgos por acento, idioma, edad o genero en la informacion proporcionada.
- La licencia OpenMDW 1.1 debe revisarse en `NOTICE.md` antes de uso comercial; no se detallan en la informacion disponible las restricciones concretas.
- No se documentan capacidades de generacion de texto, codigo, vision ni tool calling; el uso esta restringido a diarizacion y deteccion de actividad de voz.
- El repo tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no existe validacion comunitaria independiente.

## Enlaces

- Hugging Face: https://huggingface.co/BuilderHelm/Nemotron-3-Diarization-CoreML
- Modelo base: https://huggingface.co/nvidia/Nemotron-3-Diarization
- Repositorio BuilderHelmAudio: https://github.com/BuilderHelm/BuilderHelmAudio
- Perfil del autor: https://huggingface.co/BuilderHelm
- Web de ZenVoice: https://getzenvoice.com
- Descarga de ZenVoice para Mac: https://getzenvoice.com/download
- Paper referenciado (arXiv:2507.18446): https://arxiv.org/abs/2507.18446
- Aviso de licencia: https://huggingface.co/BuilderHelm/Nemotron-3-Diarization-CoreML/blob/main/NOTICE.md
