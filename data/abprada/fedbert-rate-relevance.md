# abprada/fedbert-rate-relevance

## Resumen

FedBERT rate-relevance es un clasificador binario de frases en ingles especializado en texto del FOMC (el comite de politica monetaria de la Reserva Federal estadounidense). Desarrollado por el autor independiente abprada, el modelo responde a una pregunta muy concreta: si una frase determinada trata sobre el tipo de interes de politica monetaria, su trayectoria, la orientacion de politica, la inflacion, el empleo, el crecimiento, el balance del banco central o las condiciones financieras relevantes para la politica. Su probabilidad calibrada se usa como peso para agregar caracteristicas de transparencia a nivel de frase en puntuaciones por reunion.

Tecnicamente es un fine-tuning de ProsusAI/finbert, un BERT base con 109,48 millones de parametros, al que se le ha sustituido la cabeza de clasificacion por una de dos clases (`not_relevant` y `relevant`). El modelo no genera texto ni razona: es un componente de un pipeline de investigacion economica mas amplio, el repositorio GitHub `abprada/fedbert`, donde se usa para ponderar frases en la construccion de indices de transparencia de reuniones del FOMC.

Su relevancia es acotada pero clara para quien investigue comunicacion de bancos centrales: ofrece un clasificador ligero, rapido y con calibracion documentada (Platt scaling) que puede ejecutarse en CPU o en una GPU de consumo, y que viene acompanado de artefactos reproducibles (pesos, calibracion, etiquetas y particiones de entrenamiento). No es un modelo de proposito general ni esta pensado para uso fuera del dominio FOMC en ingles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer BERT (BertForSequenceClassification, 2 clases), fine-tuning de ProsusAI/finbert |
| Parametros totales | 109.483.778 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 128 tokens (truncado en el ejemplo de inferencia de la model card) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en (ingles) |
| Licencia | no disponible |
| Formato de pesos | safetensors (model.safetensors, config.json, tokenizer*.json) |

## Arquitectura y entrenamiento

El modelo parte de ProsusAI/finbert en la revision `0bc2ac10dda6929bcb1f77ccc43c7ec5c424f031` y sustituye la cabeza de clasificacion por una de dos clases. El entrenamiento se realizo sobre 30.962 frases de desarrollo del FOMC, etiquetadas por un LLM sobre texto enmascarado (nombres, fechas y episodios nombrados ocultos) bajo una regla escrita unica (`aggregation/labelling_rule.md`, regla v1). El 10,9% de las frases son negativas (clase 0), con una distribucion muy distinta por tipo de documento: 4,3% en actas, 2,2% en declaraciones y 33,8% en ruedas de prensa.

La particion se hizo por reunion (semilla 20261129): 80% entrenamiento, 10% para early stopping y calibracion, 10% reservado. Las 297 frases etiquetadas manualmente por humanos quedaron excluidas de las tres particiones. La perdida fue entropia cruzada con pesos de clase 4,65 (clase 0) y 0,56 (clase 1), optimizador AdamW con learning rate 2e-5, weight decay 0,01, warm-up del 10% seguido de decaimiento lineal, batch de 32, recorte de gradiente 1,0, maximo 4 epocas y early stopping sobre macro-F1 del conjunto de calibracion (mejor epoca: 3). El entrenamiento se ejecuto en Apple MPS, que no es reproducible bit a bit, motivo por el que se publican los pesos. La calibracion es Platt scaling sobre las reuniones de calibracion: kᵢ = sigma(0,529·z + 0,500).

Una innovacion practica destacable es que la salida softmax cruda no debe usarse como probabilidad: la model card insiste en aplicar siempre el paso de Platt, porque la perdida tenia pesos de clase y el modelo sobreajusta. Los artefactos publicados incluyen `platt.json` (parametros a y b, pesos de clase, semilla e historial de early stopping), `p_rate_finbert.csv` con la kᵢ calibrada para las 30.962 frases y `training_split.csv` con la particion de cada frase.

## Capacidades

- Clasificacion binaria de frases de texto del FOMC en `not_relevant` o `relevant` respecto a la politica de tipos de interes y temas asociados.
- Produccion de una probabilidad calibrada (kᵢ) mediante Platt scaling, apta para ponderar frases en agregaciones a nivel de reunion.
- Clasificacion de frases individuales de hasta 128 tokens, sin enmascaramiento en la entrada.
- Funcionamiento como componente dentro de un pipeline de investigacion (entrenamiento, scoring y agregacion separados en scripts del repositorio GitHub).
- Capacidades multilingues: no, solo ingles.
- Tool calling, agentes, razonamiento multi-paso, vision o audio: no disponibles; el modelo no soporta ninguna de estas funciones.

## Casos de uso

- Construccion de indices de transparencia de bancos centrales: el modelo asigna un peso kᵢ a cada frase de una reunion del FOMC y permite agregar caracteristicas de transparencia por reunion (f_m = suma de kᵢ·fᵢ sobre frases con kᵢ >= 0,5, dividido por su numero). Es su proposito original y el unico documentado.
- Filtrado de texto relevante en corpus de actas y declaraciones: dado un corpus historico del FOMC, el clasificador descarta frases que no tratan de politica monetaria y reduce el ruido antes de analisis posteriores.
- Investigacion academica en economia monetaria: permite reproducir o extender estudios sobre comunicacion del FOMC con un clasificador ligero, calibrado y con particiones publicadas.
- Analisis de ruedas de prensa frente a declaraciones: el modelo distingue tipos de documento y su rendimiento esta documentado por separado (ROC-AUC de 0,927 en ruedas de prensa con etiquetas humanas), lo que permite comparar registros comunicativos.
- Prototipado rapido en CPU o GPU de consumo: con 109 millones de parametros y contexto de 128 tokens, se puede desplegar en un portatil para experimentos de clasificacion de texto financiero.
- Etiquetado asistido de nuevos corpus: combinado con revision humana, el modelo puede preetiquetar frases de documentos de politica monetaria, aunque su calibracion esta validada solo hasta febrero de 2018.

## Benchmarks y rendimiento

| Conjunto | ROC-AUC | Balanced accuracy | F1 (not relevant) |
|---|---|---|---|
| Reuniones reservadas vs etiquetas LLM (3.352) | 0,989 | 0,915 | 0,847 |
| Etiquetas humanas, todas (297) | 0,982 | 0,934 | 0,591 |
| Etiquetas humanas, ruedas de prensa (60) | 0,927 | 0,856 | 0,703 |
| Baseline por palabras clave, ruedas de prensa humanas | 0,848 | 0,848 | 0,667 |

La entropia cruzada ponderada es de 0,022 en frases de entrenamiento frente a 0,373 en reuniones reservadas, lo que evidencia el sobreajuste mencionado en la model card. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) porque el modelo no es de proposito general.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en fp32 (109 millones de parametros, aproximadamente 0,44 GB de pesos), y mucho menos con cuantizacion, aunque la model card no documenta cuantizaciones.
- GPU recomendadas: cualquier GPU con al menos 1-2 GB de memoria; el entrenamiento se realizo en Apple MPS, lo que sugiere que tambien es viable en hardware Apple Silicon.
- Cabe en GPU de consumo: si, practicamente en cualquier GPU consumer moderna (RTX 3060, RTX 4090, etc.) e incluso en CPU.
- Opciones de despliegue: transformers (AutoModelForSequenceClassification y AutoTokenizer, como muestra la model card). Otras opciones como vLLM, llama.cpp, Ollama o TGI no estan documentadas para este modelo.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| abprada/fedbert-rate-relevance | 109,48 M | 128 tokens | Clasificacion binaria de relevancia FOMC | no disponible | Hugging Face (0 descargas) |
| ProsusAI/finbert | no disponible | no disponible | Analisis de sentimiento financiero | no disponible | Hugging Face (modelo base) |
| Baseline por palabras clave (documentado en la model card) | no aplica | no aplica | Clasificacion por palabras clave | no aplica | Implementacion propia |

El unico comparable directo documentado es el baseline por palabras clave incluido en la propia model card, sobre el que el modelo mejora en ruedas de prensa humanas (ROC-AUC 0,927 frente a 0,848). No se dispone de comparaciones con otros clasificadores de texto de bancos centrales en la informacion proporcionada.

## Limitaciones y advertencias

- Puntuaciones in-sample: para las frases con `part = train` en `training_split.csv` (80% de las reuniones de desarrollo), la kᵢ proviene de un modelo entrenado sobre ellas y es mas aguda de lo que sera en texto nuevo. Para juzgar la calidad deben usarse las frases `heldout`, y para el periodo de desarrollo conviene emplear puntuaciones cross-fitted.
- Salida casi binaria: el 88% de las frases puntua >= 0,9 y el 9% <= 0,1; la kᵢ funciona como filtro, no como medida graduada de importancia. La calibracion es buena en los extremos y demasiado baja en el rango 0,1-0,5.
- Etiquetas mas estrictas que el etiquetador humano: sobre las 297 frases humanas, las etiquetas del LLM capturan los 14 negativos humanos pero anaden 16 mas (sobre todo fragmentos y frases de procedimiento comunicativo); el modelo hereda este sesgo.
- Sin validacion despues de febrero de 2018: aplicado a ruedas de prensa de la era Powell descarta alrededor del 49% de las frases (frente al 29-40% en Bernanke y Yellen), en gran parte fragmentos conversacionales cortos, y algunas frases descartadas contienen orientacion de politica.
- La salida softmax cruda no es una probabilidad calibrada; es obligatorio aplicar el paso de Platt.
- Idioma: solo ingles; no cubre otros idiomas.
- Licencia no disponible: no se puede confirmar si el uso comercial esta permitido; conviene contactar con el autor antes de usarlo en produccion.
- Modelo de nicho con 0 descargas y 0 likes en el momento de la consulta; sin validacion independiente conocida.
- Riesgo de alucinacion no aplicable en sentido estricto (es un clasificador), pero si de falsos positivos y negativos en frases ambiguas o fragmentarias.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/abprada/fedbert-rate-relevance
- Modelo base: https://huggingface.co/ProsusAI/finbert
- Repositorio GitHub del proyecto: https://github.com/abprada/fedbert
- Script de entrenamiento: `aggregation/train_relevance.py` (en el repositorio GitHub)
- Script de scoring: `aggregation/score_relevance.py` (en el repositorio GitHub)
- Script de agregacion: `src/fedbert/aggregate.py` (en el repositorio GitHub)
- Regla de etiquetado: `aggregation/labelling_rule.md` (en el repositorio GitHub)
- Etiquetas LLM: `aggregation/labels/llm_rate_relevance.csv` (en el repositorio GitHub)
