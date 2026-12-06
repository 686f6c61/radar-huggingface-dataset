# GY6010/imdb-sentiment-nn

## Resumen

imdb-sentiment-nn es un clasificador binario de sentimiento para resenas de cine en ingles, publicado por el usuario GY6010 en Hugging Face. No es un modelo de lenguaje generativo ni una red neuronal profunda de gran escala: se trata de un pipeline clasico de procesamiento de lenguaje natural compuesto por un vectorizador TF-IDF de scikit-learn (n-gramas de 1 a 2, 20 000 caracteristicas) seguido de un perceptron multicapa (MLP) muy pequeno con capas de 32 y 16 neuronas y una salida escalar. El modelo se entrena sobre un subconjunto equilibrado de 9 984 resenas del corpus IMDB y se publica de forma automatica mediante GitHub Actions en cada push a la rama principal del repositorio de origen.

La relevancia de esta ficha es acotada: se trata de un artefacto educativo y reproducible, no de un modelo listo para produccion a gran escala. Su valor esta en la trazabilidad (cada commit regenera pesos y metricas), en la simplicidad del pipeline y en unos resultados de test razonables para su tamano (exactitud 0,9044, F1 0,9061, ROC-AUC 0,9663 sobre 1 997 ejemplos de test). No dispone de model card con informacion sobre licencia, idiomas soportados ni detalles de sesgos, y el repositorio ocupa 0,0 GB segun los metadatos de Hugging Face.

Conviene subrayar que no es un transformer: no hay atencion, no hay tokenizador subword y no hay pesos en formato safetensors ni GGUF. Los artefactos son un `state_dict` de PyTorch (`model.pt`), un vectorizador serializado con joblib (`vectorizer.pkl`), un `config.json` con hiperparametros y un `metrics.json` con el historial de entrenamiento. Esta naturaleza limita drasticamente su comparabilidad con modelos generativos y condiciona por completo los requisitos de hardware y los casos de uso realistas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | TF-IDF (1-2 gramas, 20 000 caracteristicas) + MLP 32 → 16 → 1 |
| Parametros totales | no disponible (MLP de 20 000 × 32 + 32 × 16 + 16 × 1, aproximadamente 640 000 pesos, segun la arquitectura descrita) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (el modelo clasifica documentos completos ya vectorizados; el TF-IDF no impone una ventana fija, pero el truncado depende de la configuracion del vectorizador, no especificada) |
| Tipos de cuantizacion | no disponible (no se publican versiones cuantizadas; al ser un MLP pequeno, la cuantizacion es innecesaria en la practica) |
| Idiomas soportados | no disponible (el corpus de entrenamiento es IMDB, en ingles; no se declara soporte multilingue) |
| Licencia | no disponible |
| Formato de pesos | PyTorch `state_dict` (`model.pt`) + vectorizador scikit-learn serializado (`vectorizer.pkl`) + `config.json` + `metrics.json` |

## Arquitectura y entrenamiento

El pipeline es un clasificador de texto en dos etapas. Primero, un `TfidfVectorizer` de scikit-learn convierte cada resena en un vector disperso de 20 000 dimensiones usando n-gramas de palabras de orden 1 y 2. Despues, un perceptron multicapa de tres capas (entrada de 20 000, capa oculta de 32, capa oculta de 16, salida de 1) procesa ese vector y produce un logit que se interpreta como probabilidad de sentimiento positivo tras aplicar una sigmoide. El checkpoint `model.pt` incluye, segun la model card, la descripcion de la arquitectura junto al `state_dict`, lo que permite reconstruir la red sin consultar el codigo fuente, aunque la model card sugiere hacerlo manualmente.

El entrenamiento se realizo sobre `imdb_balanced_10k.csv`, un subconjunto equilibrado de 9 984 resenas, dividido en 6 988 ejemplos de entrenamiento, 999 de validacion y 1 997 de test. Se fijo la semilla 42 y se ejecutaron 21 epocas, seleccionando como mejor la epoca 9. El framework declarado es PyTorch 2.15.0+cu132. No se documenta el uso de RLHF, DPO ni tecnicas de aumento de datos; tampoco se detalla la composicion exacta del subconjunto IMDB ni el criterio de equilibrado. La innovacion tecnica destacable es operativa, no algorítmica: el repositorio se regenera automaticamente mediante GitHub Actions en cada push a `main`, de modo que los artefactos publicados son siempre reproducibles a partir del codigo y del dataset versionado.

## Capacidades

- Clasificacion binaria de sentimiento (positivo/negativo) sobre resenas de cine en ingles.
- Salida de una probabilidad calibrada de sentimiento positivo (ROC-AUC 0,9663 en test), util para umbralizar decisiones.
- Procesamiento de documentos de longitud variable, ya que el TF-IDF agrega n-gramas sin depender de una ventana de contexto fija.
- Reproducibilidad completa: cada push al repositorio de GitHub regenera pesos, vectorizador y metricas.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- No soporta capacidades multilingues declaradas.
- No dispone de modo de razonamiento, vision, audio ni generacion de texto.
- No es un modelo conversacional: no mantiene contexto de dialogo entre llamadas.

## Casos de uso

- Moderacion de resenas de cine o series en plataformas de catalogo: el modelo clasifica cada resena como positiva o negativa con un ROC-AUC de 0,9663, suficiente para priorizar la revision humana de las resenas negativas con mayor probabilidad.
- Analisis de sentimiento en cuadros de mando editoriales: al ser un pipeline TF-IDF + MLP, se puede ejecutar en CPU sobre lotes de miles de resenas en segundos, integrandose en un job programado que agregue la distribucion de sentimiento por titulo.
- Filtrado previo en pipelines de anotacion: usar la probabilidad de salida para descartar resenas claramente positivas o negativas y reservar el etiquetado humano para los casos cercanos al umbral 0,5, reduciendo coste de anotacion.
- Prototipado docente y experimentacion reproducible: el repositorio de GitHub permite regenerar el modelo con `python train.py` y comparar variantes de vectorizacion o de tamano de capas sin infraestructura GPU.
- Deteccion de resenas atipicas en control de calidad de datasets: comparar la prediccion del modelo con la etiqueta original de IMDB para localizar ejemplos potencialmente mal etiquetados o ambiguos.
- Clasificacion de resenas en ingles dentro de un pipeline mas amplio de PLN: como componente ligero previo a un modelo generativo que redacte resumenes o respuestas, aportando una senal de sentimiento barata y determinista.

## Benchmarks y rendimiento

Resultados de test publicados en la model card (1 997 ejemplos):

| Metrica | Valor |
|---|---:|
| Accuracy | 0,9044 |
| Precision | 0,8899 |
| Recall | 0,9228 |
| F1 score | 0,9061 |
| ROC-AUC | 0,9663 |

Matriz de confusion (test):

| | Predicho negativo | Predicho positivo |
|---|---:|---:|
| Real negativo | 885 | 114 |
| Real positivo | 77 | 921 |

No se han publicado comparaciones con otros modelos en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: practicamente nula; el MLP tiene del orden de 640 000 pesos y el vectorizador TF-IDF es una matriz dispersa. Cabe holgadamente en CPU.
- GPU recomendadas: no requiere GPU. Cualquier GPU consumer (por ejemplo, RTX 3060 o superior) es sobredimensionada para este modelo.
- Cabe en cualquier GPU consumer y en CPU de un portatil convencional.
- Opciones de despliegue: al no ser un transformer, no es compatible con vLLM, TGI ni llama.cpp. El despliegue natural es un script de Python con PyTorch y scikit-learn, o un servicio ligero (FastAPI, Flask) que cargue `model.pt` y `vectorizer.pkl`.
- Latencia y throughput estimados: no disponibles de forma oficial; por la naturaleza del pipeline (una multiplicacion dispersa y dos capas densas pequenas), la inferencia por ejemplo es del orden de microsegundos a milisegundos en CPU, y el cuello de botella real es la vectorizacion TF-IDF del texto.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| GY6010/imdb-sentiment-nn | ~640 000 (MLP) + TF-IDF | no disponible | TF-IDF + MLP | no disponible | Hugging Face + GitHub |
| Alternativas de analisis de sentimiento basadas en transformers (por ejemplo, DistilBERT fine-tuneado en SST-2 o IMDB) | decenas de millones | 512 tokens tipicamente | Transformer encoder | variable segun modelo | Hugging Face |
| Clasificadores lineales clasicos (regresion logistica sobre TF-IDF) | decenas de miles | no aplica | Modelo lineal | variable | scikit-learn |

No se dispone de datos de benchmarks comparativos publicados en la informacion proporcionada para establecer una comparacion cuantitativa con esos modelos.

## Limitaciones y advertencias

- No se declara licencia, por lo que el uso comercial queda sin autorizacion explicita y debe consultarse con el autor antes de cualquier despliegue productivo.
- El modelo solo se ha entrenado con resenas de cine en ingles; no hay evidencia de generalizacion a otros dominios (productos, servicios) ni a otros idiomas.
- Riesgo de alucinacion no aplica en sentido estricto (no genera texto), pero si existe riesgo de clasificaciones erroneas en resenas ironicas, sarcasticas o con sentimiento mixto, no cuantificado en la model card.
- El corpus de entrenamiento es un subconjunto equilibrado de IMDB; el equilibrio artificial puede no reflejar la distribucion real de resenas en produccion, lo que afectaria a la calibracion.
- No se documentan sesgos demograficos, culturales ni de dominio; al ser un modelo pequeno entrenado sobre un unico dataset, la ausencia de documentacion no implica ausencia de sesgo.
- El truncado del vectorizador TF-IDF no esta especificado en la model card; resenas muy largas podrian perder informacion si el vectorizador se configura con un limite de caracteristicas o de longitud.
- La model card advierte de que el repositorio se regenera automaticamente en cada push, por lo que los pesos pueden cambiar sin aviso y sin versionado semantico; para produccion conviene fijar un commit concreto.
- El uso requiere reconstruir manualmente la red a partir de `ckpt["architecture"]`, lo que anade friccion de integracion y riesgo de error si la descripcion de arquitectura cambia entre versiones.

## Enlaces

- Hugging Face: https://huggingface.co/GY6010/imdb-sentiment-nn
- Repositorio GitHub: https://github.com/GY6010/imdb-sentiment-nn
