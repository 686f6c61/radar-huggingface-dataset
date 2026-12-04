# Eyadzz/Viveka

## Resumen

Viveka es un repositorio de modelos para la deteccion de noticias falsas en arabe, desarrollado por el usuario Eyadzz. No se trata de un unico modelo generativo, sino de un conjunto de artefactos entrenados que comparan siete pipelines clasicos de procesamiento de lenguaje natural (SVM combinado con Bag of Words, TF-IDF, Word2Vec, Doc2Vec y FastText) frente a un transformer AraBERTv02 afinado para clasificacion de texto. El modelo base del componente transformer es `aubmindlab/bert-base-arabertv02-twitter`, un BERT preentrenado especificamente con corpus de Twitter en arabe.

El problema que aborda es la verificacion automatica de afirmaciones periodisticas en arabe, clasificando cada texto como verdadero (etiqueta 0) o falso (etiqueta 1). El entrenamiento se realizo sobre el dataset `HeshamHaroon/Arabic_fake_news_dataset`, con 4.902 muestras de entrenamiento y 1.226 de test, procedentes de afirmaciones verificadas por la plataforma egipcia Matsda2sh, por lo que el dominio esta acotado a arabe estandar moderno y dialecto egipcio.

Su relevancia es principalmente comparativa y educativa: ofrece un banco de pruebas reproducible que mide cuanto gana un transformer afinado (98,94% de accuracy) frente a clasicos con embeddings estaticos (entre 88,25% y 95,27%). No es un modelo de proposito general ni un LLM; es un clasificador binario de texto con licencia MIT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BERT (AraBERTv02-Twitter) para el transformer; SVM con kernels sobre representaciones clasicas para los otros 7 pipelines |
| Parametros totales | No disponible (AraBERTv02 base es un BERT-base, aproximadamente 110M, dato no confirmado en la model card) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 128 tokens (`max_length=128` en el pipeline AraBERT) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Arabe (ar), con sesgo hacia arabe estandar moderno y dialecto egipcio |
| Licencia | MIT |
| Formato de pesos | safetensors y configuracion de transformers para `arabert_model/`; artefactos pickle (`.pkl`) y modelos Gensim (`.model`) para los pipelines clasicos |

## Arquitectura y entrenamiento

El componente principal es un transformer encoder tipo BERT (`bert-base-arabertv02-twitter`) afinado para clasificacion de secuencias binaria con `max_length=128`. Los otros siete pipelines combinan un preprocesado comun (`ArabicTextProcessor`: limpieza por regex, eliminacion de stopwords arabes con anadidos de dialecto egipcio y stemming con `ISRIStemmer` de NLTK) con distintas representaciones vectoriales: `CountVectorizer` y `TfidfVectorizer` con `ngram_range=(1,2)` y `max_features=5000`; Word2Vec Skip-gram y CBOW (`vector_size=200`, 20 epochs); Doc2Vec DM y DBOW (`vector_size=200`, 20 epochs); y FastText Skip-gram (`vector_size=200`, 20 epochs). Sobre cada representacion se entrena un `SVC(probability=True)`.

El dataset de entrenamiento tiene 4.902 muestras y el de test 1.226, con particion estratificada 80/20 y `random_state=42`. Antes del entrenamiento se eliminaron prefijos que filtraban la etiqueta (`الإدعاء`, `الكلام`, `غير صحيح`), una decision metodologicamente correcta para evitar fuga de informacion. No se documenta en la model card el uso de RLHF, DPO ni tecnicas de decodificacion especulativa; tampoco se detalla el numero de tokens de preentrenamiento del modelo base.

## Capacidades

- Clasificacion binaria de texto arabe en las categorias verdadero (0) y falso (1).
- Deteccion de desinformacion en afirmaciones periodisticas cortas, principalmente en arabe estandar moderno y dialecto egipcio.
- Inferencia via `transformers` con la tarea `text-classification` sobre el subdirectorio `arabert_model/`.
- Ejecucion de siete pipelines clasicos alternativos con probabilidades calibradas (`SVC(probability=True)`), utiles para comparacion y ensembles.
- Preprocesado de texto arabe reutilizable mediante `processor.pkl` (limpieza, stopwords y stemming ISRI).
- No soporta tool calling, function calling, agentes, vision, audio ni modo de razonamiento extendido.
- No es un modelo generativo: no produce texto libre, solo etiquetas y puntuaciones de probabilidad.

## Casos de uso

- Moderacion de contenidos en plataformas arabes: el clasificador AraBERT puede puntuar afirmaciones entrantes y marcar como sospechosas aquellas con alta probabilidad de falsedad antes de la revision humana, aprovechando su accuracy del 98,94% en el dominio de entrenamiento.
- Verificacion asistida en redacciones periodisticas: integrado como primer filtro sobre titulares y sumarios de agencias, reduciendo el volumen de afirmaciones que llegan a los fact-checkers humanos.
- Investigacion academica en PLN arabe: el repositorio sirve como banco reproducible para comparar transformers frente a embeddings estaticos bajo un mismo preprocesado y particion de datos.
- Deteccion de bulos sanitarios: el modelo base se entreno con afirmaciones verificadas, incluyendo tematicas de salud, por lo que puede desplegarse como filtro en foros o grupos de mensajeria para marcar mensajes con patrones de desinformacion.
- Ensembles hibridos en produccion: combinar la salida de AraBERT con la de Doc2Vec DBOW + SVM (95,27%) mediante votacion o stacking para aumentar robustez ante dialectos no vistos.
- Educacion y demostraciones de IA: la Gradio Space asociada permite mostrar de forma interactiva como distintos enfoques de representacion textual afectan al rendimiento en una tarea real.
- Analisis de campanas de desinformacion a escala: procesar lotes de afirmaciones historicas y agregar las predicciones para identificar tematicas o periodos con mayor incidencia de contenido falso.

## Benchmarks y rendimiento

Resultados reportados en la model card sobre 1.226 muestras de test estratificadas:

| Modelo | Preprocesado | Accuracy | F1 macro |
|---|---|---:|---:|
| AraBERTv02-Twitter | Texto limpio, `max_length=128` | 98,94% | 98,94% |
| Doc2Vec DBOW + SVM | Stemming ISRI | 95,27% | 95,27% |
| TF-IDF + SVM | Stemming ISRI | 94,86% | 94,85% |
| Word2Vec CBOW + SVM | Stemming ISRI | 93,39% | 93,39% |
| Word2Vec Skip-gram + SVM | Stemming ISRI | 91,19% | 91,14% |
| FastText + SVM | Stemming ISRI | 90,46% | 90,39% |
| Bag of Words + SVM | Stemming ISRI | 89,15% | 89,15% |
| Doc2Vec DM + SVM | Stemming ISRI | 88,25% | 88,22% |

No se han publicado resultados en benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la informacion disponible, ya que la tarea es de clasificacion binaria especifica de dominio.

## Requisitos de hardware

- VRAM estimada para AraBERT en fp32: en torno a 1-2 GB para inferencia por lotes pequenos, dado que es un BERT-base con contexto de 128 tokens.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM sirve para el transformer; A100 o H100 solo serian necesarias para procesar grandes volumenes en paralelo.
- Cabe en GPU de consumo: si, en tarjetas como RTX 3060, RTX 4060, RTX 4090 o incluso en CPU para lotes pequenos.
- Los siete pipelines clasicos (SVM, Gensim) se ejecutan en CPU sin GPU y con huella de memoria reducida, aunque el repositorio completo ocupa 4,8 GB por los embeddings y modelos Gensim.
- Opciones de despliegue: `transformers` pipeline, TorchServe, FastAPI con `transformers`, o carga directa de los `.pkl` y `.model` con scikit-learn y Gensim. No se documenta soporte nativo para vLLM, TGI ni llama.cpp, que estan orientados a modelos generativos.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Tipo | Contexto | Accuracy en esta tarea | Licencia | Disponibilidad |
|---|---|---|---:|---|---|
| Viveka (AraBERTv02 afinado) | BERT clasificador | 128 tokens | 98,94% | MIT | Hugging Face |
| Viveka (Doc2Vec DBOW + SVM) | Clasico + SVM | Documento completo | 95,27% | MIT | Hugging Face |
| AraBERTv02-Twitter sin afinar | BERT base | 128 tokens | No disponible (requiere afinado para esta tarea) | Apache 2.0 (segun modelo base) | Hugging Face |
| MARBERT / CAMeL-BERT | BERT arabe alternativo | 128-512 tokens | No disponible en la informacion | Variable segun modelo | Hugging Face |

La comparacion directa con otros detectores de noticias falsas en arabe no esta disponible en la informacion proporcionada; los datos anteriores solo permiten comparar los propios pipelines del repositorio.

## Limitaciones y advertencias

- Dominio acotado: entrenado con afirmaciones de Matsda2sh en arabe estandar moderno y dialecto egipcio; el rendimiento puede degradarse en otros dialectos (magrebi, golfo, levantino) o en textos largos de mas de 300 palabras.
- Riesgo de sobreajuste al dataset: 4.902 muestras de entrenamiento es un volumen reducido, y el 98,94% de accuracy puede no generalizar a fuentes externas.
- Contexto limitado a 128 tokens en el componente AraBERT, insuficiente para articulos completos; los pipelines clasicos no tienen esa restriccion pero rinden peor.
- Riesgo de falsos negativos y falsos positivos: la tarea es sensible y un error puede tener consecuencias reputacionales o editoriales; se recomienda supervision humana.
- Sesgos potenciales derivados de la fuente de verificacion (una unica plataforma egipcia) y de la distribucion tematica del dataset, no documentados en detalle.
- No es un modelo generativo: no puede explicar sus decisiones ni generar justificaciones; solo emite etiqueta y probabilidad.
- Licencia MIT permite uso comercial, pero el modelo base AraBERTv02 tiene su propia licencia (Apache 2.0 segun el repositorio de origen) que conviene verificar antes de desplegar en produccion.
- Uso previsto segun el autor: investigacion, benchmarking y demos educativas de deteccion de desinformacion; no se declara validado para produccion critica.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Eyadzz/Viveka
- Demo Gradio: https://huggingface.co/spaces/Eyadzz/Viveka
- Dataset de entrenamiento: https://huggingface.co/datasets/HeshamHaroon/Arabic_fake_news_dataset
- Modelo base AraBERTv02-Twitter: https://huggingface.co/aubmindlab/bert-base-arabertv02-twitter
