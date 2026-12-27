# ExclusiveMoviesOfficial/bert-base-arabic-camelbert-msa

## Resumen

CAMeLBERT-MSA (`bert-base-arabic-camelbert-msa`) es un modelo BERT base preentrenado en arabe estandar moderno (MSA) por CAMeL-Lab, un laboratorio de investigacion en procesamiento del lenguaje natural arabe. Resuelve el problema de disponer de representaciones linguisticas solidas para arabe estandar, un idioma con menor cobertura que el ingles en modelos preentrenados. El modelo fue entrenado con 107 GB de texto MSA (12.600 millones de palabras) y ha sido adoptado como referencia en tareas de PNL arabe como NER, etiquetado morfosintactico y analisis de sentimiento.

La ficha corresponde al repositorio `ExclusiveMoviesOfficial/bert-base-arabic-camelbert-msa`, que es una copia byte a byte de los pesos originales de `CAMeL-Lab/bert-base-arabic-camelbert-msa` en la revision `277069fd3645fedb22b746caf38d111aadee0241`. El repositorio no ha entrenado, ajustado ni evaluado el modelo. El modelo tiene 132,8 millones de parametros, arquitectura BERT base, y esta disenado para fine-tuning en tareas especificas o para rellenado de mascaras (fill-mask), no para generacion libre de texto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BERT base (transformer encoder bidirectional) |
| Parametros totales | 132.775.522 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (BERT base estandar: 512 tokens) |
| Tipos de cuantizacion | no disponible en la informacion proporcionada; los pesos se distribuyen en safetensors |
| Idiomas soportados | arabe (ar), variante MSA |
| Licencia | el modelo card original declara `apache-2.0`; el campo de licencia del Hub de este repositorio aparece como `proprietary-exclusive-movies-ltd` (contradiccion; ver limitaciones) |
| Formato de pesos | safetensors, PyTorch, TensorFlow, JAX |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura BERT base original de Google, con 12 capas de encoder, atencion bidireccional y tokenizacion subword. Fue preentrenado con la implementacion original de BERT usando los hiperparametros del BERT base en ingles, salvo indicaciones especificas. El preprocesado incluye eliminacion de caracteres invalidos, normalizacion de espacios, eliminacion de lineas sin caracteres arabes y eliminacion de diacriticos y kashida mediante CAMeL Tools.

Los datos de entrenamiento son 107 GB de texto MSA (12.600 millones de palabras) compuestos por el Arabic Gigaword Fifth Edition, el corpus de Abu El-Khair, el corpus OSIAN, Wikipedia en arabe (archivo de febrero de 2019) y el corpus OSCAR en arabe en version no barajada. No se menciona en la informacion disponible el uso de RLHF, DPO ni tecnicas de alineacion; la tarea de preentrenamiento es masked language modeling con next sentence prediction.

## Capacidades

- Rellenado de mascaras (fill-mask) en arabe estandar moderno.
- Extraccion de caracteristicas contextuales para textos en arabe (representaciones por token).
- Base para fine-tuning en tareas de PNL arabe: NER, POS tagging, analisis de sentimiento, identificacion de dialecto y clasificacion de poesia.
- Soporte para PyTorch, TensorFlow y JAX via `transformers` (requiere `transformers>=3.5.0`).
- No soporta generacion de texto libre, tool calling, function calling, agentes ni razonamiento multi-paso: es un encoder, no un modelo generativo.
- Capacidades multilingues: solo arabe MSA, segun la model card.

## Casos de uso

- Reconocimiento de entidades nombradas (NER) en textos arabes: el modelo se fine-tunea con un dataset etiquetado y se despliega como servicio de extraccion de entidades en documentos notariales o prensa.
- Etiquetado morfosintactico (POS tagging) para pipelines de analisis linguistico en arabe, aprovechando que el modelo fue entrenado especificamente sobre MSA.
- Analisis de sentimiento en resenas o noticias en arabe: se anade una cabeza de clasificacion y se fine-tunea sobre un dataset de polaridad.
- Identificacion de dialecto en textos arabes mixtos: el modelo de la variante MSA puede servir de base para clasificadores de variante dialectal tras fine-tuning.
- Clasificacion de poesia arabe: la model card cita explicitamente la poesia como tarea for que el modelo se disena.
- Rellenado de mascaras en herramientas de autocompletado o de ayuda a la escritura en arabe estandar (por ejemplo, sugerencias de palabra en editores de texto).
- Extraccion de representaciones (embeddings) para sistemas de recuperacion de informacion o clustering de documentos en arabe.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 530 MB en fp32 (132,8 M parametros x 4 bytes), unos 265 MB en fp16. Con cuantizacion a int8 se situa en torno a 133 MB, y en int4 en torno a 67 MB (estimacion a partir del numero de parametros; no hay datos oficiales).
- GPU recomendadas: cualquier GPU con al menos 1-2 GB de VRAM es suficiente para inferencia; para fine-tuning se recomienda al menos 8-16 GB (GTX 1080 Ti, RTX 2080, RTX 4090, A100, H100).
- Cabe en GPU de consumo: si, practicamente en cualquier GPU moderna, incluidas las integradas con suficiente memoria y GPUs de gama media como RTX 3060.
- Opciones de despliegue: `transformers` (PyTorch, TF, JAX), vLLM no aplica de forma directa por ser encoder; se puede servir con Hugging Face Inference Endpoints, FastAPI + transformers, o exportar a ONNX. No hay conversiones GGUF ni soporte de llama.cpp en la informacion disponible.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Variante / datos | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| CAMeLBERT-MSA (este) | 132,8 M | no disponible (BERT base: 512) | MSA, 107 GB / 12,6 B palabras | Apache-2.0 en el origen; Hub lo declara propietario | Hugging Face |
| CAMeLBERT-DA | no disponible | no disponible | Dialectal arabe, 54 GB / 5,8 B palabras | Apache-2.0 (origen) | Hugging Face (CAMeL-Lab) |
| CAMeLBERT-CA | no disponible | no disponible | Arabe clasico, 6 GB / 847 M palabras | Apache-2.0 (origen) | Hugging Face (CAMeL-Lab) |
| CAMeLBERT-Mix | no disponible | no disponible | Mezcla CA/DA/MSA, 167 GB / 17,3 B palabras | Apache-2.0 (origen) | Hugging Face (CAMeL-Lab) |

## Limitaciones y advertencias

- Es un encoder de tipo masked language model: no genera texto de forma libre ni sigue instrucciones; cualquier uso generativo requiere fine-tuning con cabeza especifica.
- Riesgo de alucinacion en tareas de rellenado de mascaras: el modelo produce probabilidades sobre vocabulario y puede completar con terminos plausibles pero incorrectos.
- Solo soporta arabe MSA: el rendimiento en dialectos arabes o en arabe clasico no esta garantizado y puede degradarse.
- Contradiccion de licencia: la model card original declara `apache-2.0`, pero el repositorio en el Hub aparece con `license: proprietary-exclusive-movies-ltd`. Antes de un uso comercial debe verificarse la licencia aplicable con el propietario del repositorio y con CAMeL-Lab.
- Este repositorio es una copia de los pesos originales; no ha sido validado ni evaluado por el publicador. La procedencia archivo por archivo se documenta en `MODEL_CARD_EXCLUSIVE_MOVIES.md` del propio repositorio.
- El aviso de la model card indica que la atribucion y las afirmaciones de entrenamiento y evaluacion son responsabilidad de los autores originales, no del repositorio que replica los pesos.
- En la informacion disponible no consta ninguna evaluacion de sesgos; el modelo puede heredar sesgos de los corpus de entrenamiento (Gigaword, Wikipedia, OSCAR, etc.).

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/ExclusiveMoviesOfficial/bert-base-arabic-camelbert-msa
- Repositorio original: https://huggingface.co/CAMeL-Lab/bert-base-arabic-camelbert-msa
- Documento de procedencia: https://huggingface.co/ExclusiveMoviesOfficial/bert-base-arabic-camelbert-msa/blob/main/MODEL_CARD_EXCLUSIVE_MOVIES.md
- Paper: https://arxiv.org/abs/2103.06678
- Codigo de fine-tuning: https://github.com/CAMeL-Lab/CAMeLBERT
- Implementacion original de BERT: https://github.com/google-research/bert
- CAMeL Tools: https://github.com/CAMeL-Lab/camel_tools
- Arabic Gigaword Fifth Edition: https://catalog.ldc.upenn.edu/LDC2011T11
- Corpus de Abu El-Khair: http://www.abuelkhair.net/index.php/en/arabic/abu-el-khair-corpus
- Corpus OSCAR: https://oscar-corpus.com/
