# Ebrahimalamre/Arabic-Sentiment-Analysis-model

## Resumen

Arabic-Sentiment-Analysis-model es un clasificador de sentimiento para resenas en arabe que predice tres clases: positivo, negativo y neutro. Lo publica el usuario Ebrahimalamre en Hugging Face, sobre un diseno y unos artefactos atribuidos en la model card al autor zku23. El modelo resuelve una tarea acotada de analisis de opinion en arabe, un idioma con menos recursos y mayor variabilidad dialectal que el ingles, y lo hace con una arquitectura muy ligera: una red SimpleRNN apilada sobre una capa de embeddings FastText congelada.

Tecnicamente es un modelo pequeno y de bajo coste: 6,03 millones de parametros totales, de los cuales solo 26.563 son entrenables, porque los 6 millones de la matriz de embeddings (20.000 x 300) permanecen congelados. La entrada se normaliza y se trunca a una secuencia fija de 30 tokens. La salida es una distribucion softmax sobre tres etiquetas. El repositorio ocupa unos 0,1 GB y el fichero Keras pesa aproximadamente 77 MB, lo que permite ejecutarlo en CPU sin GPU.

Su relevancia es practica mas que de investigacion: sirve como linea base reproducible y desplegable para clasificacion de resenas de aplicaciones y empresas en arabe, con una accuracy reportada del 77,58 % sobre 7.419 resenas de test. No es un modelo generativo ni un LLM: no tiene ventana de contexto conversacional, no soporta tool calling ni razonamiento multi-paso, y su licencia figura como desconocida.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal recurrente SimpleRNN apilada (dos capas) con capa Embedding FastText congelada y capa densa softmax de salida |
| Parametros totales | 6.026.563 |
| Parametros activos | No aplica (no es MoE); parametros entrenables: 26.563 |
| Longitud de contexto | No disponible como ventana conversacional; secuencia de entrada fija de 30 tokens |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Arabe (codigo `ar`) |
| Licencia | Desconocida (unknown) |
| Formato de pesos | Keras 3 (`sentiment_model.keras`), acompanado de `tokenizer.pkl` y `label_encoder.pkl` |

Desglose de capas segun la model card:

| Capa | Forma de salida | Parametros |
|---|---|---:|
| `fasttext_embedding` (Embedding 20.000 x 300) | (None, 30, 300) | 6.000.000 (congelada) |
| `simple_rnn` (64 unidades, `return_sequences=True`) | (None, 30, 64) | 23.360 |
| `dropout` (0,2) | (None, 30, 64) | 0 |
| `simple_rnn_1` (32 unidades) | (None, 32) | 3.104 |
| `dense` (3 salidas, softmax) | (None, 3) | 99 |
| Total | | 6.026.563 (entrenables: 26.563) |

Mapa de etiquetas:

| Valor en el dataset | Etiqueta textual | Codigo numerico |
|:---:|:---:|:---:|
| 1 | Positivo | 0 |
| -1 | Negativo | 1 |
| 0 | Neutro | 2 |

## Arquitectura y entrenamiento

El modelo es una red recurrente clasica, no un transformer. La primera capa es un embedding de dimension 300 inicializado con vectores FastText arabes preentrenados (cc.ar.300) y congelado durante el entrenamiento: aporta 6 millones de parametros que no se actualizan. Sobre esa representacion se apilan dos capas SimpleRNN, la primera con 64 unidades y `return_sequences=True` y la segunda con 32 unidades, separadas por un Dropout de 0,2. Una capa densa de 3 neuronas con activacion softmax produce la distribucion de probabilidad sobre las tres clases. La entrada se tokeniza con un vocabulario de 20.000 palabras (de 39.043 unicas) mas un token OOV, y se fija a longitud 30, truncando las resenas mas largas.

Los datos de entrenamiento proceden del dataset `zku23/Arabic-Sentiment-Analysis`, una version procesada de `fahdseddik/arabic-company-reviews` de Kaggle. Tras eliminar registros nulos, duplicados y textos que quedaban vacios tras la limpieza, quedan 37.095 resenas de 40.046 originales, escritas por usuarios de aplicaciones y empresas con dialectos arabes diversos. La distribucion de clases es desequilibrada: positivo 21.626 (58,3 %), negativo 13.618 (36,7 %) y neutro 1.851 (5,0 %). El reparto es estratificado: 29.676 resenas para entrenamiento y 7.419 para test. Se entrenaron 7 epocas con parada temprana y se conservaron los mejores pesos de la cuarta epoca. La cobertura de los vectores FastText sobre el vocabulario es del 25,2 %. No se documenta uso de RLHF, DPO ni tecnicas de decodificacion especulativa; no aplica al ser un clasificador.

## Capacidades

- Clasificacion de texto en arabe en tres clases de sentimiento (positivo, negativo, neutro) con probabilidades por clase.
- Inferencia por lotes mediante `predict_batch` y uso por linea de comandos con `predict_cli.py`.
- Normalizacion interna de texto arabe: unificacion de hamzas, eliminacion de simbolos y reduccion de repeticiones.
- Rechazo explicito de entradas no arabes o solo de simbolos (`label=None` con nota aclaratoria).
- No dispone de generacion de texto, razonamiento, codigo, matematicas, vision ni audio.
- No soporta tool calling ni function calling.
- No soporta agentes, planificacion ni razonamiento multi-paso.
- Capacidad multilingue limitada al arabe; no se documenta soporte para otras lenguas.
- Paquete de inferencia listo para usar con la clase `ArabicSentimentPredictor`.

## Casos de uso

- Monitorizacion de resenas de aplicaciones moviles: procesar en lote las resenas de Google Play o App Store en arabe y agregar la proporcion de positivas, negativas y neutras por version de la app y por pais, usando el modo batch del paquete.
- Analisis de opinion de clientes de empresas de servicios: clasificar resenas de companias recogidas en el dataset de origen para construir cuadros de mando de satisfaccion por sector, con la ventaja de que el modelo se ejecuta en CPU sin infraestructura GPU.
- Enrutado de tickets de soporte: etiquetar automaticamente las quejas entrantes en arabe como negativas para priorizarlas en la cola de atencion, empleando el campo `confidence` para derivar a revision humana los casos por debajo de un umbral.
- Filtrado previo en pipelines de mineria de datos: usar el clasificador como primera etapa para separar resenas negativas de un corpus arabes mayor antes de aplicar tecnicas mas costosas o revision manual.
- Investigacion academica y comparativas de linea base: disponer de un modelo reproducible y de pesos abiertos que sirva como referencia frente a enfoques basados en transformers arabe en tareas de sentiment analysis.
- Integracion ligera en entornos sin GPU: desplegar la inferencia dentro de un script de Python en un servidor modesto, dado que el modelo ocupa unos 77 MB y solo requiere `tensorflow` o `tensorflow-cpu` y `numpy`.

## Benchmarks y rendimiento

Resultados reportados en la model card sobre el conjunto de test de 7.419 resenas no vistas en entrenamiento:

| Metrica | Valor |
|---|---:|
| Accuracy | 77,58 % |
| Loss | 0,5613 |
| Tamano de entrenamiento | 29.676 resenas |
| Tamano de test | 7.419 resenas |
| Epocas | 7 (parada temprana; mejores pesos en la epoca 4) |

Ejemplos de prediccion incluidos en la model card:

| Texto | Prediccion | Confianza |
|---|---|---:|
| `التطبيق ممتاز وسريع جدا وخدمه العملاء رائعه` | Positivo | 97,7 % |
| `برنامج سيء جدا ويفصل كثير وفيه مشاكل` | Negativo | 93,6 % |
| `التطبيق عادي لا ايجابي ولا سلبي` | Negativo | 83,9 % (incorrecto) |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K y similares) ni comparaciones con modelos de referencia en la informacion disponible. Tampoco se publica macro-F1, que la propia model card senala como la metrica adecuada dado el desequilibrio de clases.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica estrictamente; el modelo es un fichero Keras de aproximadamente 77 MB y puede ejecutarse en CPU. El repositorio completo ocupa 0,1 GB.
- GPU recomendadas: no se especifican; al ser TensorFlow/Keras de tamano reducido, cualquier GPU con soporte CUDA sirve, pero el uso en CPU es el escenario natural.
- Cabe en GPU de consumo: si, en cualquier GPU de consumo con TensorFlow instalado, aunque el despliegue previsto es en CPU.
- Opciones de despliegue: `tensorflow` o `tensorflow-cpu` con el paquete `arabic_sentiment.py`; no se menciona soporte para vLLM, llama.cpp, Ollama ni TGI, que no aplican a este formato de modelo.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Arabic-Sentiment-Analysis-model (este) | 6,03 M (26,6 k entrenables) | Secuencia fija de 30 tokens | Accuracy 77,58 % en 7.419 resenas | Desconocida | Repositorio de 0,1 GB, 0 descargas, 0 likes |
| Alternativas de la misma categoria | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos de modelos comparables en la informacion proporcionada; las alternativas mas cercanas serian clasificadores de sentimiento arabe basados en transformers, pero no hay resultados de benchmarks ni especificaciones que permitan una comparacion rigurosa.

## Limitaciones y advertencias

- La clase neutra es muy debil: representa solo el 5,0 % de los datos (1.851 de 37.095 resenas) y los textos realmente neutros tienden a clasificarse como negativos, como muestra el tercer ejemplo de la model card.
- La accuracy del 77,58 % es una metrica simple afectada por el desequilibrio de clases; para una evaluacion justa debe usarse macro-F1, que no se publica.
- Longitud fija de 30 palabras: las resenas mas largas (5,1 % del dataset) se truncan y pueden perder senales relevantes.
- Cobertura de FastText del 25,2 % sobre el vocabulario: las palabras coloquiales y poco frecuentes reciben un vector nulo congelado y no contribuyen a la discriminacion.
- Diversidad dialectal: el modelo se entreno con dialectos arabes no documentados ni separados, por lo que la generalizacion entre dialectos no esta garantizada.
- Solo clasifica arabe: los textos en ingles o compuestos solo por simbolos se rechazan con `label=None`.
- Licencia desconocida: la model card indica que el uso sigue la licencia del dataset original de Kaggle, que debe revisarse antes de cualquier uso comercial.
- Riesgo de alucinacion no aplica en sentido generativo, pero si existe riesgo de clasificacion erronea con alta confianza, como muestra el ejemplo de un texto neutro etiquetado como negativo con 83,9 % de confianza.
- Repositorio con 0 descargas y 0 likes y creado en 2026-12-29, sin validacion externa de la comunidad; el codigo de ejemplo de la model card apunta a `zku23/Arabic-Sentiment-Analysis-model`, distinto del ID del repositorio actual, lo que puede requerir ajustes en la carga.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Ebrahimalamre/Arabic-Sentiment-Analysis-model
- Repositorio referenciado en la model card: https://huggingface.co/zku23/Arabic-Sentiment-Analysis-model
- Dataset de entrenamiento: https://huggingface.co/datasets/zku23/Arabic-Sentiment-Analysis
- Dataset original en Kaggle: https://www.kaggle.com/datasets/fahdseddik/arabic-company-reviews
- Vectores FastText arabe cc.ar.300: https://dl.fbaipublicfiles.com/fasttext/vectors-crawl/cc.ar.300.vec.gz
- Demo en Hugging Face Spaces: https://huggingface.co/spaces/zku23/zku-ai
