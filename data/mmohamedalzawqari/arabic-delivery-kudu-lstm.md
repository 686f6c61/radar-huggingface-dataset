# MMohamedAlZawqari/arabic-delivery-kudu-lstm

## Resumen
Modelo de clasificación de sentimiento en arabe para resenas de clientes de servicios de entrega y pedidos, entrenado especificamente sobre resenas de Google Maps del restaurante de comida rapida Kudu en Arabia Saudi. Lo desarrolla el usuario de Hugging Face MMohamedAlZawqari y se publica bajo el pipeline `text-classification` con etiquetas `keras`, `tensorflow`, `lstm` y `sentiment-analysis`.

La arquitectura es una red neuronal recurrente muy ligera basada en una capa LSTM de 32 unidades con embeddings de 50 dimensiones y un vocabulario de 20.000 palabras arabes. Clasifica cada resena en tres clases (negativa, neutra, positiva) usando una ventana maxima de 30 tokens.

Su relevancia es limitada y de nicho: se trata de un experimento academico o de portfolio, con 0 descargas y 0 likes en el momento de la consulta, y una precision de test del 65,35 %, que es baja para produccion. Sirve como ejemplo reproducible de pipeline de limpieza de texto arabe, filtrado por palabras clave y clasificacion de sentimiento en un dominio muy concreto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | RNN con capa LSTM (32 unidades) sobre embeddings entrenables de 50 dimensiones |
| Parametros totales | no disponible (el repositorio ocupa 0.0 GB; el vocabulario es de 20.000 tokens) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 30 tokens (`maxlen=30`) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | arabe (`ar`) |
| Licencia | no disponible |
| Formato de pesos | Keras (`.keras`), mas `tokenizer.pkl` y `config.json` |

## Arquitectura y entrenamiento
La red es secuencial: capa de entrada que acepta secuencias de hasta 30 palabras, capa de embedding entrenable de 50 dimensiones con `mask_zero=True` sobre un vocabulario de 20.000 palabras arabes unicas, capa LSTM de 32 unidades, capa Dropout con tasa 0,2 y capa Dense de 3 clases con activacion Softmax. No emplea atencion ni mecanismos de transformers; el modelo es del orden de decenas de miles de parametros, muy por debajo de cualquier LLM.

El entrenamiento se realizo sobre el dataset `Musaed1/kudu-google-maps-reviews`. El pipeline documentado incluye limpieza de texto arabe (eliminacion de URLs, mentions, hashtags, diacriticos, tatweel, unificacion de alif, ya y ta marbuta y reduccion de repeticiones), un filtro por palabras clave relacionadas con entrega, repartidor, aplicacion, retraso, pedido incompleto o comida fria, y un balanceo de clases para compensar el predominio de resenas negativas. El split fue estratificado: 80 % entrenamiento y validacion, 20 % test independiente. No se documenta uso de RLHF, DPO ni ajuste por refuerzo. La mejor epoca fue la 2, con una precision de test del 65,35 % y una perdida de 0,7907, lo que sugiere un modelo pequeño con capacidad limitada y probable sobreajuste temprano.

## Capacidades
- Clasificacion de sentimiento en tres clases: `negative` (0), `neutral` (1) y `positive` (2).
- Analisis de texto arabe exclusivamente, con preprocesado especifico para normalizacion de caracteres arabes.
- Dominio restringido a resenas de servicios de entrega y pedidos de comida (Kudu, Arabia Saudi).
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso.
- No tiene modo de pensamiento, vision, audio ni generacion de texto libre.
- Salida limitada a probabilidades por clase y etiqueta predicha.

## Casos de uso
- Monitorizacion de opiniones en Google Maps para una cadena de comida rapida: el modelo puede procesar resenas en arabe y asignar polaridad para agregar metricas diarias de satisfaccion por sucursal, siempre que el texto mencione aspectos de entrega.
- Deteccion temprana de quejas sobre retrasos o pedidos incompletos: el filtro de palabras clave y la clasificacion permiten marcar resenas negativas relacionadas con logistica para revision humana.
- Prototipo educativo de pipeline NLP en arabe: sirve como referencia reproducible de limpieza, tokenizacion y entrenamiento de una LSTM en Keras.
- Analisis exploratorio de un dataset concreto de resenas: util para investigacion preliminar sobre sesgo de polaridad en resenas de reparto en Arabia Saudi.
- Clasificacion por lotes de resenas historicas: con un modelo tan ligero (decenas de miles de parametros) se puede ejecutar en CPU sobre ficheros de resenas exportados.
- Base para transferencia o comparacion en experimentos academicos: permite medir el salto de rendimiento al pasar de una LSTM de 32 unidades a un transformer preentrenado en arabe.
- Filtrado previo en un sistema de atencion al cliente: las resenas marcadas como negativas podrian enrutarse a un equipo de soporte, aunque la precision del 65,35 % exige validacion humana.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.). La unica metrica disponible es la evaluacion interna del autor:

| Metrica | Valor |
|---|---|
| Test accuracy | 65,35 % |
| Test loss | 0,7907 |
| Mejor epoca | 2 |
| Clases | 3 (negative, neutral, positive) |

No hay datos comparativos con otros modelos en la informacion proporcionada.

## Requisitos de hardware
- Inferencia en CPU: viable con Keras/TensorFlow; el modelo es muy pequeño (repositorio de 0.0 GB y embeddings de 50 dimensiones sobre 20.000 tokens), por lo que la memoria necesaria es del orden de decenas de MB.
- Inferencia en GPU: no requiere GPU; cualquier GPU consumer (RTX 3060, RTX 4090) o incluso un portatil sin GPU es suficiente.
- VRAM estimada: no disponible de forma exacta; por el tamano del modelo cabe holgadamente en cualquier GPU consumer y en CPU.
- Opciones de despliegue: TensorFlow/Keras nativo (carga con `load_model`), exportacion a formato TensorFlow SavedModel o TFLite si se necesita.
- No es compatible de forma directa con vLLM, llama.cpp, Ollama ni TGI, ya que no es un modelo de lenguaje generativo en formato GGUF/safetensors.
- Latencia y throughput: no disponible. Dado el tamano, la latencia esperada es de milisegundos por muestra en CPU, pero no se han publicado mediciones.

## Comparativa con modelos similares
No disponible. No se han identificado en la informacion proporcionada modelos comparables de clasificacion de sentimiento en arabe para el dominio de entrega de comida con los que contrastar parametros, contexto, rendimiento y licencia. Alternativas genericas como clasificadores basados en transformers multilingues (por ejemplo, modelos BERT arabes) existiran en el ecosistema, pero no se aportan datos concretos en la ficha.

## Limitaciones y advertencias
- Precision de test baja (65,35 %) para tres clases, lo que implica una tasa de error elevada y escasa fiabilidad en produccion sin revision humana.
- Licencia no disponible: no se puede asumir uso comercial ni redistribucion sin consultar al autor.
- Dominio extremadamente restringido: entrenado con resenas de Kudu en Arabia Saudi y filtrado por palabras clave de entrega; su comportamiento fuera de ese dominio no esta evaluado.
- Ventana de contexto de solo 30 tokens: resenas mas largas se truncan, lo que puede perder informacion relevante.
- Riesgo de sobreajuste: la mejor epoca fue la 2 y la perdida de test es alta (0,7907).
- Sesgos potenciales derivados del dataset de origen (Google Maps, una sola marca, una sola region) no cuantificados.
- El preprocesado es critico: la inferencia debe aplicar exactamente la misma funcion `clean_arabic_text` del autor o las predicciones se degradaran.
- Riesgo de alucinacion no aplica en sentido generativo, pero si de falsos positivos y negativos en la clasificacion.
- 0 descargas y 0 likes en el momento de la consulta: no hay evidencia de validacion por parte de la comunidad.
- Solo soporta arabe; cualquier texto en otro idioma producira salidas sin significado.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/MMohamedAlZawqari/arabic-delivery-kudu-lstm
- Demo (Space): https://huggingface.co/spaces/MMohamedAlZawqari/arabic-delivery-kudu-demo
- Dataset fuente: https://huggingface.co/datasets/Musaed1/kudu-google-maps-reviews
- Perfil del autor: https://huggingface.co/MMohamedAlZawqari
