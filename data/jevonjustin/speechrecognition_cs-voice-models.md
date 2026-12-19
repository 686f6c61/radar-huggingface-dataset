# jevonjustin/SpeechRecognition_cs-voice-models

## Resumen

`jevonjustin/SpeechRecognition_cs-voice-models` es un repositorio de modelos auxiliares para la demo local de atencion al cliente por voz `cs-voice`, desarrollada por jevonjustin como proyecto de la asignatura COMP6822001 Speech Recognition (BINUS University). No es un modelo unico, sino un paquete que combina dos componentes: un modelo de reconocimiento automatico del habla (ASR) derivado de `openai/whisper-base.en` y afinado sobre FLEURS en_us y AMI Meeting Corpus IHM, y un clasificador de intenciones basado en `FacebookAI/roberta-base` afinado sobre el dataset de atencion al cliente de Bitext con 27 intenciones.

El objetivo es ejecutar en tiempo real la transcripcion de voz y el mapeo del transcrito a una de 27 intenciones de soporte en la CPU de un portatil. Para ello, el ASR se exporta a CTranslate2 en cuantizacion int8 y se consume mediante `faster-whisper`; el clasificador se distribuye en formato Transformers con pesos safetensors. El repositorio ocupa 0,9 GB e incluye tambien una version Transformers fp32 del Whisper afinado y una copia sin modificar de `whisper-base.en` exportada igual, pensada para comparacion.

Su relevancia es acotada: se trata de una demo de investigacion y docencia, no de un sistema de produccion. Aun asi, resulta util como ejemplo reproducible de un pipeline ASR + NLU sobre CPU, con evaluacion publicada de WER y de exactitud de intenciones, y con advertencias explicitas del autor sobre los limites de la exportacion int8 y de la evaluacion del clasificador.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Whisper (transformer encoder-decoder) para ASR; RoBERTa (transformer encoder) para clasificacion de intenciones |
| Parametros totales | no disponible (el modelo base ASR es `whisper-base.en`, ~74 M; el clasificador parte de `roberta-base`, ~125 M; no se detallan cifras exactas en la informacion proporcionada) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | ASR: ventana de audio de 30 s propia de Whisper; clasificador: truncado a 24 tokens (`MAX_LENGTH = 24`) |
| Tipos de cuantizacion | ASR: int8 en CTranslate2 (`ct2_finetuned/`, `ct2_baseline/`); ASR Transformers: fp32 safetensors (`hf_finetuned/`); clasificador: safetensors (precision no indicada) |
| Idiomas soportados | ingles (`en`) unicamente |
| Licencia | MIT |
| Formato de pesos | CTranslate2 (faster-whisper) y safetensors (Transformers); `label_mapping.json` y `normalizer.json` en JSON |

## Arquitectura y entrenamiento

El componente ASR parte de `openai/whisper-base.en` (revision `911407f4214e0e1d82085af863093ec0b66f9cd6`) y se afina con precision mixta fp16 sobre una Tesla T4 en Kaggle, semilla 42, seleccionando el mejor checkpoint por WER de validacion. Los datos son FLEURS en_us (2.596 enunciados de entrenamiento, 7,44 h) y AMI Meeting Corpus IHM (27.437 enunciados, 20,0 h, muestreados round-robin por reunion y hablante), con los splits oficiales y eliminacion de enunciados cuyo audio estaba duplicado entre splits. El resultado se exporta a CTranslate2 int8 para inferencia en CPU con `faster-whisper`; se publica tambien la version Transformers fp32 previa a la exportacion y una exportacion equivalente del modelo original como linea base. No se menciona RLHF ni DPO.

El componente de intenciones afina `roberta-base` sobre una muestra de 27.000 respuestas del Bitext Customer Support Training Dataset con 27 intenciones, eliminando duplicados exactos y aplicando un split estratificado 80/10/10 con semilla 42 (los casi duplicados se conservan). Se entrena durante 4 epocas con tasa de aprendizaje 2e-5 y tamano de lote efectivo 64 en 2x Tesla T4. El texto se normaliza a minusculas, sin puntuacion y con espacios colapsados, y se trunca a 24 tokens; esa misma normalizacion (`text_norm` en `eval_cs/common.py`) debe aplicarse en inferencia para obtener resultados comparables.

## Capacidades

- Transcripcion de voz en tiempo real en CPU mediante `faster-whisper` con el modelo CTranslate2 int8.
- Reconocimiento de habla en ingles con entrada de audio a 16 kHz.
- Clasificacion de texto en 27 intenciones de atencion al cliente con `roberta_intent`.
- Inferencia alternativa en GPU o nuevo afinado del ASR usando la version Transformers fp32 (`hf_finetuned/`).
- Comparacion controlada frente al Whisper original mediante `ct2_baseline/`.
- Normalizacion de texto en ingles para evaluacion de WER (`whisper_normalizer/normalizer.json`).
- No se documenta soporte de tool calling, function calling, agentes, razonamiento multi-paso, vision ni audio mas alla del ASR.

## Casos de uso

- Demo de atencion al cliente por voz en portatil: el pipeline transcribe audio con `ct2_finetuned` y clasifica el transcrito con `roberta_intent` para enrutar la consulta a una de las 27 intenciones, con umbral de confianza de 0,8 y respuesta generica de respaldo.
- Prototipado de asistentes de voz sin GPU: la exportacion int8 de CTranslate2 permite ejecutar ASR en CPU con latencia apta para demostraciones interactivas.
- Evaluacion comparativa de fine-tuning de ASR: `ct2_baseline/` y `hf_finetuned/` permiten medir el efecto del afinado sobre FLEURS y AMI con los scripts de evaluacion del repositorio.
- Clasificacion de tickets o transcripciones de soporte en 27 categorias: `roberta_intent` puede aplicarse a texto escrito normalizado (minusculas, sin puntuacion, hasta 24 tokens) como componente de enrutamiento.
- Docencia e investigacion en reconocimiento de habla: el repositorio sirve como caso reproducible de preparacion de datos, afinado, exportacion a CTranslate2 y evaluacion de WER.
- Base para nuevo afinado en dominio: `hf_finetuned/` en safetensors fp32 permite continuar el entrenamiento o migrar a inferencia en GPU sin partir del modelo original.
- Integracion en pipelines de verificacion de artefactos: `SHA256SUMS` y `scripts/download_models.py` permiten descargar y validar los pesos en entornos automatizados.

## Benchmarks y rendimiento

WER (%) con el normalizador de texto en ingles de Whisper. FLEURS test: 647 enunciados; AMI IHM test: 12.643 enunciados.

| Modelo | FLEURS | AMI | Combinado |
|---|---:|---:|---:|
| whisper-base.en original (HF) | 8,66 | 30,32 | 27,34 |
| fine-tuned (HF, GPU) | 11,35 | 11,77 | 11,71 |
| `ct2_finetuned` (int8, CPU) | 11,78 | 12,60 | 12,48 |

`ct2_baseline` no se evaluo en el split de test en formato CTranslate2; la primera fila corresponde al modelo original en Transformers.

Clasificacion de intenciones, split de test de Bitext (2.399 filas), `roberta_intent` con semilla 42: exactitud 0,9987 y macro-F1 0,9988. En tres semillas (42, 43, 44): exactitud 0,9983 ± 0,0004 y macro-F1 0,9982 ± 0,0005.

## Requisitos de hardware

- ASR en CPU: el modelo CTranslate2 int8 esta pensado para ejecutarse en la CPU de un portatil; no se publican cifras de VRAM ni de RAM.
- ASR en GPU: la version Transformers fp32 (`hf_finetuned/`) esta destinada a inferencia en GPU o nuevo afinado; el entrenamiento se realizo en una Tesla T4 con fp16.
- Clasificador: `roberta-base` (~125 M de parametros) cabe en GPU de consumo y en CPU; no se detallan requisitos concretos.
- Despliegue: `faster-whisper` con CTranslate2 para el ASR y `transformers` (AutoTokenizer, AutoModelForSequenceClassification o pipeline `automatic-speech-recognition`) para el clasificador y la version HF del ASR.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `ct2_finetuned` (este repo) | base `whisper-base.en` (~74 M) | audio 30 s | WER combinado 12,48 % (int8, CPU) | MIT | Hugging Face, CTranslate2 |
| `whisper-base.en` original | ~74 M | audio 30 s | WER combinado 27,34 % (HF) | MIT | Hugging Face, Transformers |
| `hf_finetuned` (este repo) | base `whisper-base.en` (~74 M) | audio 30 s | WER combinado 11,71 % (fp32, GPU) | MIT | Hugging Face, Transformers |
| `roberta_intent` (este repo) | base `roberta-base` (~125 M) | 24 tokens | exactitud 0,9987 en Bitext test | MIT | Hugging Face, Transformers |

La comparativa se limita a los componentes del propio repositorio y al modelo base; no se dispone de datos de otros clasificadores de intenciones o modelos ASR alternativos en la informacion proporcionada.

## Limitaciones y advertencias

- El afinado sacrifica precision en habla leida: el WER en FLEURS sube de 8,66 % a 11,35 %.
- La exportacion int8 no supero su propia puerta pre-registrada: en 200 filas de validacion el WER en AMI se desvio 2,29 pp respecto al modelo HF (limite 1,0 pp) y 60 filas fueron marcadas por un diagnostico de timestamps y repeticiones.
- La salida de CTranslate2 int8 no es identica bit a bit entre distintas CPU.
- Solo ingles y entrada de audio a 16 kHz; no se probo con acentos ni condiciones de ruido fuera de la evaluacion del proyecto.
- Aproximadamente el 17 % de las filas de test de intenciones tienen un casi duplicado (coseno TF-IDF >= 0,9) en el split de entrenamiento, y el texto de entrenamiento es escrito, no transcrito, por lo que las cifras de intenciones son optimistas para voz tras ASR.
- El clasificador solo conoce 27 intenciones de Bitext; cualquier otra se fuerza a una de ellas (la app aplica un umbral de confianza de 0,8 y recurre a una respuesta generica).
- Es una demo de investigacion y docencia, no un sistema de atencion al cliente en produccion.
- Las dependencias de datos tienen licencias propias: FLEURS (CC BY 4.0), AMI (CC BY 4.0) y Bitext (CDLA-Sharing-1.0); el repositorio no incluye datos de entrenamiento.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/jevonjustin/SpeechRecognition_cs-voice-models
- Codigo de la demo: https://github.com/jevonjustin/SpeechRecognition_cs-voice
- Modelo base ASR: https://huggingface.co/openai/whisper-base.en
- Modelo base clasificador: https://huggingface.co/FacebookAI/roberta-base
- Dataset FLEURS: https://huggingface.co/datasets/google/fleurs
- Dataset AMI: https://huggingface.co/datasets/edinburghcstr/ami
