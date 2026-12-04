# Eng-Ali/arabic-sentiment-analysis

## Resumen

Arabic Sentiment Analysis es un modelo de clasificación de sentimiento para textos en árabe desarrollado por el usuario Eng-Ali y publicado en Hugging Face bajo licencia MIT. Su función es clasificar reseñas de clientes en tres categorías: positivo, negativo o mixto. El modelo se distribuye como un artefacto de Keras (`arabic_sentiment_model.keras`) y se apoya en un pipeline de preprocesado específico para árabe que combina limpieza de texto, lematización con CAMeL Tools y embeddings FastText de 300 dimensiones congelados.

La arquitectura es deliberadamente sencilla: dos capas SimpleRNN apiladas de 64 y 32 unidades, seguidas de dropout y una capa softmax de tres clases. No se trata de un transformer ni de un modelo generativo, sino de un clasificador secuencial clásico entrenado sobre un corpus de 100 000 reseñas árabes con una división 80/20 y una longitud máxima de 30 tokens. La precisión reportada en test es del 62,4 %, un valor modesto que conviene tener en cuenta antes de plantear cualquier uso en producción.

Su relevancia actual es limitada frente a los modelos basados en transformers multilingües o específicos para árabe, pero puede resultar útil como referencia educativa, como baseline ligero en experimentos de PLN árabe o como componente de bajo coste computacional en entornos con recursos muy restringidos. El repositorio tiene un tamaño de 0,0 GB y no registra descargas en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red recurrente apilada: 2 capas SimpleRNN (64 y 32 unidades) + Dropout + Softmax |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 30 tokens (longitud maxima de entrada) |
| Tipos de cuantizacion | no disponible (formato Keras nativo, sin variantes GGUF ni cuantizadas publicadas) |
| Idiomas soportados | arabe (ar) |
| Licencia | MIT |
| Formato de pesos | `.keras` (formato nativo de Keras); tokenizer en `tokenizer.json`, etiquetas en `classes.json` |
| Vocabulario | 10 000 palabras |
| Embeddings | FastText arabe 300d congelados |
| Clases de salida | Positivo, Negativo, Mixto |
| Libreria | Keras |

## Arquitectura y entrenamiento

El modelo sigue un diseno secuencial clasico de PLN: las palabras se representan mediante vectores FastText de 300 dimensiones que permanecen congelados durante el entrenamiento, y la secuencia resultante (truncada a 30 tokens) se procesa con dos capas SimpleRNN apiladas de 64 y 32 unidades. Sobre la ultima capa recurrente se aplica dropout y una capa densa con activacion softmax para las tres clases de sentimiento. No hay mecanismos de atencion, ni arquitectura transformer, ni componentes MoE o SSM.

El preprocesado es una parte sustancial del pipeline: se eliminan enlaces, diacriticos, tatweel y numeros; se mapean emojis a tokens de sentimiento; se reducen letras repetidas; y se aplica lematizacion mediante el desambiguador MLE de CAMeL Tools, conservando palabras de negacion e intensificadores. El entrenamiento se realizo sobre el dataset "Arabic 100K Reviews" con una division 80 % entrenamiento / 20 % test, vocabulario de 10 000 palabras y longitud maxima de 30 tokens. No se documenta en la informacion disponible el numero total de tokens de entrenamiento, la composicion detallada del dataset ni si se aplicaron tecnicas de RLHF o DPO (poco probables en un clasificador de este tipo).

## Capacidades

- Clasificacion de sentimiento en arabe en tres categorias: positivo, negativo y mixto.
- Procesamiento de texto corto (hasta 30 tokens) con preprocesado especifico para arabe: limpieza, normalizacion y lematizacion con CAMeL Tools.
- Manejo de emojis mediante mapeo a tokens de sentimiento.
- Conservacion de negaciones e intensificadores durante la lematizacion, lo que ayuda a preservar la polaridad.
- No soporta tool calling ni function calling.
- No soporta razonamiento multi-paso ni comportamiento agentico.
- No dispone de modo de razonamiento (thinking), vision ni audio.
- Capacidad multilingue limitada exclusivamente al arabe.

## Casos de uso

- Clasificacion por lotes de resenas de clientes en arabe: el modelo puede procesar grandes volumenes de comentarios cortos (hasta 30 tokens) y asignarles una polaridad, util para tableros de analisis de opinion en comercio electronico.
- Baseline en experimentos de PLN arabe: sirve como referencia de comparacion de bajo coste frente a modelos transformer en tareas de analisis de sentimiento.
- Filtrado previo en pipelines de moderacion: puede actuar como primera etapa para separar comentarios negativos y priorizar su revision humana.
- Analisis de encuestas abiertas en arabe: clasificacion rapida de respuestas breves en formularios o cuestionarios con opciones de texto libre.
- Prototipado educativo: el repositorio incluye notebook de entrenamiento, tokenizer, clases y una interfaz Gradio (`app.py`), lo que facilita su uso como ejemplo didactico de pipeline completo de PLN arabe.
- Monitorizacion de reputacion en redes sociales: clasificacion de menciones cortas en arabe para detectar tendencias negativas o mixtas en tiempo casi real con recursos minimos.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| Precision en test | 62,4 % |
| Dataset de evaluacion | Arabic 100K Reviews (split 20 % test) |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. El unico dato de rendimiento reportado es la precision en test del 62,4 % sobre el propio conjunto de evaluacion del autor.

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja; el modelo es una red recurrente pequena con embeddings FastText de 300d y vocabulario de 10 000 palabras, por lo que cabe holgadamente en cualquier GPU consumer e incluso puede ejecutarse en CPU.
- GPU recomendadas: no requiere GPU dedicada; cualquier GPU consumer (por ejemplo, GTX 1650, RTX 3060 o superiores) es mas que suficiente. Tambien funciona en CPU.
- Cabe en GPU consumer: si, en practicamente cualquier modelo actual.
- Opciones de despliegue: Keras/TensorFlow nativo, interfaz Gradio incluida (`app.py`). No hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI, ya que no es un modelo generativo ni se distribuye en GGUF.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada; por el tamano del modelo se espera una latencia muy baja en CPU y GPU, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Arabic Sentiment Analysis (Eng-Ali) | no disponible (RNN pequena) | 30 tokens | Clasificador RNN + FastText | MIT | Hugging Face (Keras) |
| Modelos transformer arabes de sentimiento (familia BERT arabe, por ejemplo MARBERT o CAMeLBERT) | cientos de millones | 512 tokens tipicamente | Transformer encoder fine-tuneado | variable segun modelo | Hugging Face |
| Modelos multilingues tipo XLM-R fine-tuneados para sentimiento | ~278 M | 512 tokens | Transformer encoder | MIT o similar | Hugging Face |

No se dispone de datos de rendimiento comparativos publicados en la informacion proporcionada para establecer una comparacion cuantitativa con alternativas. Cualitativamente, los modelos transformer arabes o multilingues fine-tuneados para sentimiento suelen superar ampliamente a una RNN pequena en precision, pero requieren mas recursos y no ofrecen el mismo nivel de simplicidad de despliegue.

## Limitaciones y advertencias

- Precision en test del 62,4 %: es un valor bajo para tareas de clasificacion de sentimiento, con riesgo elevado de errores en produccion.
- Ventana de contexto muy corta (30 tokens): textos mas largos se truncan, lo que puede perder informacion relevante para la polaridad.
- Arquitectura RNN simple: sin atencion ni mecanismos modernos, la captura de dependencias a largo plazo es limitada.
- Solo arabe: no soporta otros idiomas ni variantes dialectales de forma explicita.
- Dependencia fuerte del pipeline de preprocesado (CAMeL Tools, FastText): es necesario replicar exactamente la limpieza y lematizacion para obtener resultados comparables a los reportados.
- Riesgo de sesgo: no se documenta la composicion del dataset ni la distribucion de clases, por lo que no se puede evaluar el sesgo por dominio, dialecto o genero.
- Riesgo de alucinacion: no aplica en sentido generativo, pero si existe riesgo de clasificaciones erroneas con alta confianza.
- Licencia MIT: permite uso comercial, pero el autor no ofrece garantias ni soporte.
- Repositorio sin descargas registradas y creado recientemente: no hay evidencia de uso en comunidad ni validacion externa.

## Enlaces

- Hugging Face: https://huggingface.co/Eng-Ali/arabic-sentiment-analysis
- No se han encontrado en la busqueda web otros enlaces (papers, blogs, repositorios o demos) asociados a este modelo.
