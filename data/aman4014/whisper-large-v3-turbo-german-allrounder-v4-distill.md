# aman4014/whisper-large-v3-turbo-german-allrounder-v4-distill

## Resumen

Whisper Large v3 Turbo (German) All-Rounder v4-distill es un ajuste fino multitarea del modelo primeline/whisper-large-v3-turbo-german, desarrollado por el usuario aman4014. Resuelve un problema concreto: un único checkpoint capaz de transcribir y traducir en ambas direcciones entre aleman e ingles, cubriendo cuatro tareas (ASR DE, ASR EN, DE→EN y EN→DE) sin necesidad de cargar modelos separados. Se distribuye en formato Transformers con pesos safetensors en float32 y una variante CTranslate2 (int8_float16) para faster-whisper.

La arquitectura es la de Whisper large-v3-turbo: un transformer encoder-decoder con aproximadamente 809 millones de parametros totales, derivado de la familia Whisper de OpenAI. El entrenamiento combina ajuste fino supervisado con destilacion a nivel de secuencia, usando etiquetas generadas por Voxtral-Small-24B-2507 como profesor. La ventana de audio por llamada es de 30 segundos, la habitual en Whisper, y el modelo solo funciona sin timestamps.

Es relevante ahora porque demuestra como la destilacion de un modelo de mayor tamano (Voxtral-Small-24B) puede trasladarse a un checkpoint de 809M parametros con licencia MIT, manteniendo o mejorando ligeramente las metricas del modelo base en FLEURS. La licencia MIT y la disponibilidad de una version CTranslate2 lo hacen apto para despliegue en produccion con recursos moderados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (Whisper large-v3-turbo) |
| Parametros totales | 808.879.360 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 30 segundos de audio por llamada (ventana nativa de Whisper); max_length de decodificacion 448 |
| Tipos de cuantizacion | float32 (safetensors original), bf16, int8_float16 (version CTranslate2) |
| Idiomas soportados | aleman (de), ingles (en) |
| Licencia | MIT |
| Formato de pesos | safetensors (Transformers); CTranslate2 en repositorio separado |

## Arquitectura y entrenamiento

El modelo parte de primeline/whisper-large-v3-turbo-german y conserva la arquitectura transformer encoder-decoder de Whisper large-v3-turbo, con 808.879.360 parametros. Se entrena en dos fases: la fase 1 congela el encoder y ajusta solo el decoder durante 15.000 pasos con learning rate 5e-5; la fase 2 entrena el modelo completo durante 80.000 pasos con learning rate 1e-5, seleccionando el checkpoint-65000 como mejor resultado. El batch efectivo es de 32 (4 GPU A30, 4 por GPU con acumulacion de 2), en bf16, con schedule coseno, AdamW, label smoothing 0.1, SpecAugment y semilla 42.

Los objetivos de entrenamiento proceden del dataset aman4014/translated-german-english-asr-distill, con un 93,5 por ciento de etiquetas del profesor Voxtral-Small-24B-2507 a lo largo de 1.099 shards de entrenamiento; las filas de validacion y test de Mozilla y los shards train_mls_0 y train_tuda_0 conservan referencias v2. El muestreo de tareas es 40 por ciento DE→EN, 40 por ciento EN→DE, 10 por ciento ASR DE y 10 por ciento ASR EN. La innovacion principal es la destilacion a nivel de secuencia desde un modelo de 24B hacia un checkpoint de 809M, ademas de un token de tarea personalizado (en_to_de, id 51866) que habilita la traduccion EN→DE dentro del mismo vocabulario de Whisper.

## Capacidades

- Transcripcion de voz a texto en aleman (DE ASR) y en ingles (EN ASR), sin timestamps.
- Traduccion de voz alemana a texto ingles (DE→EN) mediante el token de tarea translate nativo.
- Traduccion de voz inglesa a texto aleman (EN→DE) mediante el token personalizado en_to_de (id 51866).
- Cuatro tareas en un unico checkpoint, seleccionables mediante el prompt de decoder.
- Decodificacion con beam search (beam 5 en los resultados publicados) y control de longitud maxima.
- No soporta timestamps: el modelo fue entrenado solo sin timestamps y sin startofprev.
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso; es un modelo puramente de reconocimiento y traduccion de voz.

## Casos de uso

- Subtitulado y transcripcion de reuniones bilingues aleman-ingles: un mismo checkpoint transcribe en ambos idiomas y traduce entre ellos, simplificando pipelines que antes requerían dos modelos.
- Traduccion de contenido audiovisual aleman a ingles para distribucion internacional: la tarea DE→EN con beam 5 ofrece BLEU 30,89 y chrF 59,8 en FLEURS, adecuado para subtitulos y borradores de doblaje.
- Localizacion de material en ingles hacia el mercado aleman: la tarea EN→DE (BLEU 27,24, chrF 58,3 en FLEURS) permite generar transcripciones traducidas de podcasts o cursos.
- Atencion al cliente con voz en centros bilingues: el modelo transcribe llamadas en DE o EN y puede traducirlas para agentes que no dominan el otro idioma, con latencia baja gracias a sus 809M parametros.
- Despliegue en produccion con faster-whisper: la version CTranslate2 int8_float16 permite servir el modelo en CPU o GPU modestas con WER de 8,13 en DE ASR y 9,25 en EN ASR (FLEURS).
- Generacion de datos de entrenamiento ASR: al ser un modelo destilado con licencia MIT, puede usarse para etiquetar audio y construir datasets en aleman e ingles sin restricciones comerciales.
- Investigacion en destilacion de modelos de voz: sirve como referencia reproducible de como trasladar un profesor de 24B a un estudiante de 809M con resultados competitivos.

## Benchmarks y rendimiento

Resultados en FLEURS test (347 IDs compartidos, beam 5, max_length 448):

| Tarea | v3 (bf16) | v4-distill (bf16, este modelo) | v4-distill-ct2 (int8_float16) |
|---|---:|---:|---:|
| DE ASR WER (menor es mejor) | 7,12 | 7,02 | 8,13 |
| EN ASR WER (menor es mejor) | 9,33 | 9,23 | 9,25 |
| DE→EN BLEU / chrF (mayor es mejor) | 31,39 / 60,5 | 30,89 / 59,8 | 30,99 / 59,9 |
| EN→DE BLEU / chrF (mayor es mejor) | 26,50 / 57,7 | 27,24 / 58,3 | 27,01 / 58,2 |

Test in-domain retenido (TUDA + Mozilla, greedy, max_length 225): WER 9,3 (DE 10,24, EN 7,64); BLEU 44,32 / chrF 67,58 (DE→EN 43,53 / 66,57; EN→DE 45,74 / 69,69).

## Requisitos de hardware

- VRAM estimada para inferencia en float32: aproximadamente 3,2 GB solo de pesos, mas activaciones; en la practica unos 4-6 GB.
- En float16/bf16: alrededor de 1,6-2 GB de pesos, con un total estimado de 3-4 GB de VRAM.
- En CTranslate2 int8_float16: aproximadamente 1 GB o menos, apto para CPU y GPU de gama baja.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060 12 GB, RTX 4090, etc.) es mas que suficiente; tambien A100 y H100 para alto throughput.
- Cabe en GPU consumer: si, practicamente en cualquier GPU con 4 GB o mas de VRAM; en CPU funciona con la version CTranslate2.
- Opciones de despliegue: Transformers (WhisperForConditionalGeneration), faster-whisper con el repositorio CTranslate2, y potencialmente servidores compatibles con Whisper; vLLM y TGI no estan confirmados para esta arquitectura en la informacion disponible.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Idiomas | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Este modelo (v4-distill) | 808,9M | de, en | MIT | safetensors, CTranslate2 | Cuatro tareas, destilado de Voxtral-Small-24B |
| primeline/whisper-large-v3-turbo-german (base) | ~809M | de (principalmente) | no disponible | safetensors | Modelo base; solo ASR aleman, sin traduccion bidireccional |
| Whisper large-v3-turbo (OpenAI) | ~809M | multilingue | MIT | safetensors, CTranslate2 | Multilingue generico; sin token EN→DE especifico |
| Voxtral-Small-24B-2507 (profesor) | 24B | multilingue | no disponible | no disponible | Profesor de destilacion; mucho mayor y mas costoso de servir |

## Limitaciones y advertencias

- Ventana de audio limitada a 30 segundos por llamada, la nativa de Whisper; audios mas largos requieren segmentacion externa.
- No soporta timestamps ni startofprev: no puede alinear palabras ni usar contexto previo en la decodificacion.
- Solo cubre aleman e ingles; no es un modelo multilingue general.
- Riesgo de alucinacion en audio con ruido, silencios largos o habla no nativa, comun en la familia Whisper.
- Sesgos no documentados en la model card; no se han publicado evaluaciones de sesgo o robustez.
- La version CTranslate2 int8_float16 degrada el WER en aleman (8,13 frente a 7,02 en bf16), por lo que conviene validar la precision en produccion.
- El modelo tiene 0 descargas y 0 likes en Hugging Face en el momento de la consulta; no hay validacion independiente de la comunidad.
- Licencia MIT: permite uso comercial, pero conviene revisar las condiciones del modelo base y del dataset de destilacion.
- No dispone de soporte de tool calling ni de agentes; su uso en produccion debe limitarse a ASR y traduccion de voz.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/aman4014/whisper-large-v3-turbo-german-allrounder-v4-distill
- Version CTranslate2: https://huggingface.co/aman4014/whisper-large-v3-turbo-german-allrounder-v4-distill-ct2
- Modelo base: https://huggingface.co/primeline/whisper-large-v3-turbo-german
- Dataset de destilacion: https://huggingface.co/datasets/aman4014/translated-german-english-asr-distill
