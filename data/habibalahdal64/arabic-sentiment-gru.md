# habibalahdal64/arabic-sentiment-gru

## Resumen

`arabic-sentiment-gru` es un clasificador de sentimiento para textos en arabe desarrollado por el usuario de Hugging Face `habibalahdal64`. Se trata de una red neuronal recurrente de tipo GRU (Gated Recurrent Unit) implementada con Keras y TensorFlow, entrenada para clasificar resenas en tres categorias: negativa, mixta y positiva. El modelo se distribuye como un fichero `model_gru.keras` acompanado de un tokenizer serializado en `tokenizer.pkl` y un script de preprocesado (`preprocessing.py`).

El modelo se entreno sobre el dataset Arabic 100K Reviews, con aproximadamente 100.000 resenas en arabe. Las entradas se limpian mediante un pipeline especifico (eliminacion de HTML, URLs, emojis, diacriticos arabes, normalizacion de alef y alef maksura, reduccion de caracteres repetidos) y se truncan o rellenan a una longitud maxima de 100 tokens. Su relevancia es limitada: es un proyecto academico o experimental con cero descargas y cero likes en el momento de la consulta, sin licencia declarada y con un rendimiento moderado (67,86% de accuracy).

No es un modelo de lenguaje generativo ni un transformer: es un clasificador discriminativo ligero, adecuado para experimentacion con PLN en arabe o como linea base en tareas de analisis de sentimiento, no para despliegues en produccion sin validacion adicional.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal recurrente GRU (Keras/TensorFlow) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 100 tokens (longitud maxima de secuencia) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | arabe (ar) |
| Licencia | no disponible |
| Formato de pesos | Keras (`model_gru.keras`), tokenizer en `tokenizer.pkl` |

## Arquitectura y entrenamiento

El modelo emplea una red GRU para clasificacion multiclase en tres etiquetas (Negative, Mixed, Positive). El texto de entrada se tokeniza con un `Tokenizer` de Keras ajustado durante el entrenamiento y se serializa en `tokenizer.pkl`. Las secuencias se rellenan o truncan a 100 tokens con `padding='post'` y `truncating='post'`. No se especifica el numero de capas, unidades ocultas, dimension de embedding ni si existe capa de atencion o pooling.

El entrenamiento se realizo sobre el dataset Arabic 100K Reviews (aproximadamente 100.000 resenas arabes). El pipeline de preprocesado, disponible en `preprocessing.py`, aplica eliminacion de etiquetas HTML y entidades, URLs, correos y nombres de usuario, emojis y diacriticos arabes, normalizacion de alef y alef maksura, eliminacion de tatweel, normalizacion de digitos, eliminacion de caracteres en ingles, reduccion de caracteres repetidos y palabras duplicadas consecutivas, y normalizacion de espacios en blanco. No se menciona el uso de RLHF, DPO ni tecnicas de ajuste fino adicionales, algo coherente con un clasificador supervisado clasico. Tampoco se detallan hiperparametros de entrenamiento (epocas, learning rate, batch size, funcion de perdida) ni el split train/validation/test.

## Capacidades

- Clasificacion de sentimiento en textos en arabe en tres clases: Negative, Mixed y Positive.
- Devuelve la etiqueta predicha junto con la probabilidad de confianza (softmax sobre tres clases).
- Preprocesado de texto arabe integrado mediante `clean_text` en `preprocessing.py`.
- No soporta generacion de texto, razonamiento, codigo, matematicas ni vision.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- Capacidad multilingue limitada al arabe; el pipeline elimina caracteres en ingles.
- No dispone de modo de razonamiento ni etiquetas think.

## Casos de uso

- Analisis de resenas de productos o servicios en arabe: el modelo puede clasificar resenas de comercio electronico o plataformas de opiniones en tres categorias de sentimiento, siempre que el texto se preprocese con `clean_text` y se limite a 100 tokens.
- Monitorizacion de redes sociales en arabe: permite agregar el sentimiento de menciones o publicaciones para paneles de marca, aunque la precision moderada (67,86%) exige umbrales de confianza y revision humana.
- Linea base en investigacion de PLN en arabe: util como referencia para comparar con modelos transformer o con enfoques basados en embeddings preentrenados en tareas de analisis de sentimiento.
- Filtrado previo de resenas negativas en sistemas de soporte: puede usarse como primera capa para enrutar resenas con alta confianza negativa hacia equipos de atencion al cliente.
- Clasificacion de encuestas de satisfaccion en arabe: el modelo puede procesar respuestas abiertas cortas y etiquetarlas como positivas, mixtas o negativas para generar metricas agregadas.
- Prototipado academico y docencia: el repositorio incluye el notebook `Arabic_Sentiment_Analysis.ipynb` y `model_comparison.csv`, lo que facilita su uso como ejemplo didactico de pipeline Keras de clasificacion de texto.
- Analisis de opiniones en aplicaciones moviles o marketplaces arabes: integrable en un microservicio Python con TensorFlow para clasificar resenas nuevas a medida que llegan.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| Accuracy | 67,86% |
| Macro Precision | 68,11% |
| Macro Recall | 67,86% |
| Macro F1-score | 67,96% |

No se han publicado resultados comparativos frente a otros modelos en la informacion disponible, aunque el repositorio incluye un fichero `model_comparison.csv` cuyo contenido no se detalla.

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja; al ser un modelo GRU pequeno con secuencias de 100 tokens, cabe en CPU y en cualquier GPU consumer. No se dispone de cifras exactas de parametros.
- GPU recomendadas: no requiere GPU dedicada; funciona en CPU. Cualquier GPU consumer (GTX 1060 o superior, RTX 3060, RTX 4090) aceleraria la inferencia, pero no es necesaria.
- Cabe en GPU consumer: si, en practicamente cualquier GPU con soporte TensorFlow, e incluso en CPU.
- Opciones de despliegue: TensorFlow/Keras nativo, exportacion a TensorFlow Serving o TFLite; no es compatible con vLLM, llama.cpp, Ollama ni TGI, ya que no es un transformer ni usa formato GGUF.
- Latencia y throughput estimados: no disponibles; por el tamano reducido del modelo se espera latencia de milisegundos en CPU para inferencia por lote pequeno.

## Comparativa con modelos similares

| Modelo | Arquitectura | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| arabic-sentiment-gru | GRU (Keras) | 100 tokens | Accuracy 67,86% | no disponible | Hugging Face (0 descargas) |
| MARBERT (clasificacion de sentimiento) | Transformer BERT | 512 tokens | no disponible en esta ficha | no disponible | Hugging Face |
| AraBERT (clasificacion de sentimiento) | Transformer BERT | 512 tokens | no disponible en esta ficha | no disponible | Hugging Face |
| CAMeLBERT (sentimiento) | Transformer BERT | 512 tokens | no disponible en esta ficha | no disponible | Hugging Face |

No se dispone de datos comparativos publicados en la informacion proporcionada. Los modelos transformer preentrenados en arabe (MARBERT, AraBERT, CAMeLBERT) suelen superar a arquitecturas GRU entrenadas desde cero en tareas de sentimiento, pero no se aportan cifras en esta ficha.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos especificos, pero el entrenamiento sobre resenas puede introducir sesgos de dominio (comercio electronico, opiniones de usuarios) y de estilo.
- Riesgo de alucinacion: no aplica en sentido generativo, pero las probabilidades de salida no garantizan correccion, como advierte el propio autor.
- Limitaciones de contexto: la longitud maxima es de 100 tokens; textos mas largos se truncan y pueden perder informacion relevante.
- Limitaciones de idioma: solo arabe; el pipeline elimina caracteres en ingles, por lo que el codigo mixto arabe-ingles se degrada.
- Variacion dialectal: el rendimiento puede variar entre dialectos arabes y estilos de escritura, segun el autor.
- Restricciones de licencia: la licencia no esta declarada, por lo que no se puede asumir uso comercial sin consultar al autor.
- Caveat de produccion: con 67,86% de accuracy y cero descargas, el modelo no esta validado para uso en produccion; se recomienda validacion en el dominio objetivo y umbrales de confianza.
- Dependencias: requiere TensorFlow/Keras y el `tokenizer.pkl` especifico; no es portable a ecosistemas de inferencia estandar de transformers.

## Enlaces

- Hugging Face: https://huggingface.co/habibalahdal64/arabic-sentiment-gru
- No se han encontrado otros enlaces (paper, blog, repositorio o demo) en la informacion proporcionada.
