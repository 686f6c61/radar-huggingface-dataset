# aman4014/whisper-large-v3-turbo-german-allrounder-v1-ct2

## Resumen

El modelo `whisper-large-v3-turbo-german-allrounder-v1-ct2` es un ajuste fino de OpenAI Whisper Large V3 Turbo orientado a transcripcion y traduccion de voz bidireccional aleman-ingles. Lo desarrolla el autor aman4014 en el Hasso Plattner Institute (HPI), con recursos de su cluster HPC, y se distribuye en formato CTranslate2 cuantizado (INT8 en pesos, FP16 en activaciones) para despliegue eficiente con `faster-whisper`.

Su aportacion principal es un token de tarea personalizado, `<|en_to_de|>` (ID 51866), que habilita la traduccion directa de ingles a aleman dentro del decodificador autorregresivo de Whisper, algo que los modelos Whisper originales no ofrecen. Combinado con la traduccion aleman-ingles estandar (`task="translate"`), el modelo cubre ambas direcciones sobre un unico checkpoint bilingue.

Arquitectura transformer encoder-decoder de ~809M parametros, con 32 capas de encoder y solo 4 capas de decoder (diseno Turbo), hidden size de 1280 y 20 cabezas de atencion. El repositorio ocupa 0.8 GB y la licencia es MIT, lo que facilita su integracion en productos comerciales. Por su relacion calidad-eficiencia (COMET/RTF de 20,3 segun el autor) resulta relevante para pipelines de transcripcion en tiempo real y subtitulado bilingue.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (Whisper Large V3 Turbo) |
| Parametros totales | ~809M |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (ventana de audio de 30 s inherente a Whisper) |
| Tipos de cuantizacion | INT8 (pesos) + FP16 (activaciones), formato CTranslate2 |
| Idiomas soportados | aleman (de), ingles (en) |
| Licencia | MIT |
| Formato de pesos | CTranslate2 (modelo cuantizado); existe variante Transformers FP16/PyTorch |
| Capas de encoder | 32 |
| Capas de decoder | 4 (arquitectura Turbo) |
| Hidden size | 1.280 |
| Cabezas de atencion | 20 (encoder) / 20 (decoder) |
| Tamano del repo | ~0,8 GB (frente a ~3,24 GB en FP32) |
| Huella en memoria en inferencia | ~1,5 GB |
| Modelo base | openai/whisper-large-v3-turbo |

## Arquitectura y entrenamiento

El modelo parte de `openai/whisper-large-v3-turbo`, un transformer encoder-decoder con 32 capas de encoder y un decoder reducido a 4 capas, lo que rebaja la latencia aproximadamente 3,37 veces respecto a Whisper Large V3 estandar. Sobre esa base se realizo un ajuste fino multitarea en dos fases con un total de 80.000 pasos sobre el dataset `aman4014/translated-german-english-asr`, un corpus paralelo aleman-ingles de aproximadamente 4,65 millones de muestras repartidas en 12 splits de entrenamiento.

La innovacion tecnica destacable es la extension del vocabulario de tareas de Whisper con el token `<|en_to_de|>` (ID 51866), cuyos embeddings se inicializan como una mezcla de los embeddings de `<|translate|>` y `<|de|>`. Esto permite invocar la traduccion ingles-aleman directamente en el decoder autorregresivo. La cuantizacion INT8-FP16 via CTranslate2 reduce el peso del modelo a unos 814 MB manteniendo calidad de traduccion. No se detalla en la informacion disponible si hubo RLHF, DPO u otras etapas de alineacion adicionales.

## Capacidades

- Transcripcion de voz en aleman e ingles con un unico checkpoint bilingue.
- Traduccion de voz aleman-ingles mediante `task="translate"`.
- Traduccion de voz ingles-aleman mediante el token personalizado `task="en_to_de"`.
- Procesamiento por lotes de audio con cero fallos declarados en 24.375 muestras de benchmark.
- Inferencia en tiempo real en CUDA (RTF medio de 0,030, unas 47,9 veces mas rapido que tiempo real).
- Despliegue optimizado con `faster-whisper` y CTranslate2.
- No se documentan capacidades de tool calling, agentes, vision ni audio mas alla del ASR/traduccion.

## Casos de uso

- Subtitulado bilingue en directo: el modelo transcribe y traduce en ambas direcciones con baja latencia (RTF 0,030 en CUDA), adecuado para retransmisiones o reuniones con participantes alemanes e ingleses.
- Atencion al cliente multilingue: transcripcion de llamadas en aleman o ingles y traduccion automatica al idioma del operador, aprovechando la huella de ~1,5 GB para despliegue en servidores modestos.
- Generacion de actas de reuniones: conversion de audio a texto con WER del 10,32 % en aleman y traduccion posterior si el equipo es mixto.
- Localizacion de contenido audiovisual: traduccion de pistas de audio alemanas a subtitulos ingleses (y viceversa) dentro de un pipeline de postproduccion.
- Asistentes de voz embebidos: el tamano cuantizado de ~814 MB y el soporte de CTranslate2 permiten ejecucion en dispositivos con recursos limitados o GPUs de gama media.
- Analisis de grabaciones de call center: transcripcion por lotes con throughput alto (47,9x tiempo real) para indexar y buscar conversaciones en ambos idiomas.
- Investigacion en traduccion de voz: base reproducible (licencia MIT, dataset publico) para experimentos de speech translation aleman-ingles.

## Benchmarks y rendimiento

Datos declarados por el autor (no verificados de forma independiente):

| Tarea / dataset | Metrica | Valor |
|---|---|---|
| Traduccion de voz LibriS2S (de-en, test) | BLEU | 8,91 |
| Traduccion de voz LibriS2S (de-en, test) | ChrF | 30,75 |
| Traduccion de voz LibriS2S (de-en, test) | TER | 83,15 |
| Traduccion de voz LibriS2S (de-en, test) | COMET | 0,6089 |
| Test multitarea in-domain (transcripcion) | WER | 10,32 |
| Test multitarea in-domain (transcripcion) | CER | 5,23 |
| Test multitarea in-domain (de->en) | BLEU | 70,13 |
| Test multitarea in-domain (de->en) | ChrF | 82,47 |
| Test multitarea in-domain (en->de) | BLEU | 51,82 |
| Test multitarea in-domain (en->de) | ChrF | 74,22 |

El autor indica ademas una relacion COMET/RTF de 20,3, la mejor entre 12 sistemas evaluados en LibriS2S, y un RTF medio de 0,030 en CUDA sobre 50 horas de audio. No se aportan comparaciones con otros modelos en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: ~1,5 GB en inferencia con la version CTranslate2 INT8-FP16.
- GPU recomendadas: cualquier GPU CUDA con al menos 2 GB de VRAM; A100/H100 para maximo throughput en lotes grandes.
- Cabe en GPU de consumo: si, incluidas GTX 1650, RTX 3060, RTX 4060, RTX 4090 y similares.
- Opciones de despliegue: `faster-whisper` sobre CTranslate2 (recomendado); la variante Transformers FP16/PyTorch permite uso con la libreria `transformers`.
- Latencia y throughput: RTF medio de 0,030 en CUDA (47,9x tiempo real) segun el autor; latencia ~3,37x menor que Whisper Large V3.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto audio | Idiomas | Licencia | Notas |
|---|---|---|---|---|---|
| Este modelo (Whisper LV3 Turbo de-en CT2) | ~809M | 30 s por ventana | de, en | MIT | Traduccion bidireccional de-en, cuantizado INT8 |
| openai/whisper-large-v3-turbo | ~809M | 30 s por ventana | multilingue | MIT | Traduccion solo hacia ingles; sin token en_to_de |
| openai/whisper-large-v3 | ~1.550M | 30 s por ventana | multilingue | MIT | Mayor latencia (~3,37x), sin ajuste especifico de-en |
| Modelos SeamlessM4T (Meta) | no disponible | no disponible | multilingue | no disponible | Enfoque speech-to-text translation multilingue |

La comparativa con SeamlessM4T se incluye como referencia de categoria; no se dispone de datos de rendimiento comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Solo cubre aleman e ingles; otros idiomas de Whisper pueden degradarse tras el ajuste fino.
- Ventana de audio de 30 segundos por segmento, inherente a Whisper; audios largos requieren segmentacion.
- Los benchmarks son declarados por el autor y no estan verificados de forma independiente.
- El BLEU en LibriS2S (8,91) es bajo en terminos absolutos; el rendimiento en dominios fuera del corpus de entrenamiento puede ser inferior.
- Riesgo de alucinacion tipico de Whisper en audio con ruido, silencios largos o habla solapada.
- El token `<|en_to_de|>` es una extension no estandar; requiere usar la version CTranslate2 o Transformers compatible, no funciona en implementaciones genericas de Whisper.
- Posibles sesgos derivados de la composicion del corpus de entrenamiento (no documentada en detalle).
- Licencia MIT permite uso comercial, pero conviene revisar las condiciones del modelo base de OpenAI.

## Enlaces

- Hugging Face (CTranslate2): https://huggingface.co/aman4014/whisper-large-v3-turbo-german-allrounder-v1-ct2
- Modelo CTranslate2 referenciado: https://huggingface.co/aman4014/whisper-twophase-multitask-80K-10WER-ct2
- Modelo Transformers FP16/PyTorch: https://huggingface.co/aman4014/whisper-twophase-multitask-80K-10WER
- Dataset de entrenamiento: https://huggingface.co/datasets/aman4014/translated-german-english-asr
- Modelo base: https://huggingface.co/openai/whisper-large-v3-turbo
- CTranslate2: https://github.com/OpenNMT/CTranslate2
- Hasso Plattner Institute: https://hpi.de/
- Licencia MIT: https://opensource.org/licenses/MIT
