# keras/modern_bert_base_en

## Resumen

ModernBERT es una familia de modelos transformer de tipo encoder-only publicada originalmente por Answer.AI y LightOn como reemplazo modernizado de BERT. Esta ficha concreta, `keras/modern_bert_base_en`, es la implementacion del preset base dentro de KerasHub, la biblioteca de modelos de Keras, con pesos adaptados al formato nativo de Keras y compatibles con los backends JAX, PyTorch y TensorFlow. El modelo esta preentrenado en ingles y codigo sobre 2 billones de tokens y dispone de una ventana de contexto nativa de 8.192 tokens, muy superior a los 512 de BERT clasico.

La arquitectura introduce varias modernizaciones sobre BERT: embeddings posicionales rotatorios (RoPE), atencion alternante local y global, y capas feed-forward con activacion GeGLU. El preset base tiene 149,01 millones de parametros distribuidos en 22 capas. No es un modelo generativo: esta disenado para clasificacion, recuperacion (retrieval) y generacion de embeddings de texto, lo que lo situa en la categoria de encoders para tareas de comprension y representacion semantica.

Su relevancia actual radica en que ofrece una alternativa moderna a BERT con contexto largo, buen rendimiento en tareas de codigo y una integracion limpia en el ecosistema Keras 3 multi-backend. Al estar empaquetado como preset de KerasHub, permite cargar el backbone, anadir una cabeza de clasificacion o de masked language modeling y entrenar con muy pocas lineas de codigo, lo que simplifica la experimentacion y el despliegue en entornos que ya usan Keras.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-only (ModernBERT) con RoPE, atencion alternante local/global y GeGLU |
| Parametros totales | 149,01 M |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 8.192 tokens |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | ingles (preentrenamiento en ingles y codigo) |
| Licencia | Apache 2.0 (pesos y codigo Keras) |
| Formato de pesos | pesos nativos KerasHub (no disponible el detalle exacto del formato de fichero) |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura ModernBERT: un transformer encoder-only de 22 capas que sustituye los embeddings posicionales absolutos de BERT por Rotary Position Embeddings (RoPE), lo que permite extrapolar a secuencias mas largas. La atencion alterna capas con atencion local (ventana reducida) y capas con atencion global, reduciendo el coste computacional en contextos largos sin perder capacidad de modelar dependencias globales. Las capas feed-forward usan activacion GeGLU en lugar de GELU, y se han aplicado mejoras de eficiencia habituales en implementaciones modernas (por ejemplo, atencion con FlashAttention en la version original, aunque no se detalla en la informacion disponible para este preset).

El preentrenamiento se realizo sobre 2 billones de tokens de ingles y codigo, con el objetivo de masked language modeling. No se especifica en la informacion disponible si hubo fases de RLHF, DPO u otro ajuste posterior; el preset es un checkpoint base preentrenado, no un modelo instruido. La model card original de Answer.AI y LightOn documenta los detalles completos de datos y entrenamiento, pero esta ficha se limita a lo indicado en la informacion proporcionada.

## Capacidades

- Masked language modeling: predice tokens enmascarados, util para preentrenamiento y para tareas de relleno de huecos.
- Clasificacion de texto: permite anadir una cabeza de clasificacion (`ModernBertTextClassifier`) y ajustar con pocas muestras.
- Generacion de embeddings: adecuado para similitud semantica, recuperacion y clustering de textos.
- Retrieval y busqueda semantica: el contexto de 8.192 tokens permite indexar documentos largos sin truncar agresivamente.
- Procesamiento de codigo: el preentrenamiento incluye codigo, por lo que puede usarse en tareas de clasificacion o representacion de fragmentos de codigo.
- Soporte multi-backend: funciona con JAX, PyTorch y TensorFlow a traves de Keras 3.
- No soporta generacion de texto autoregresiva, tool calling ni razonamiento multi-paso; no es un modelo de chat.

## Casos de uso

- Clasificacion de tickets de soporte: se puede cargar el preset con `ModernBertTextClassifier`, anadir `num_classes` segun la taxonomia de tickets y ajustar con datos etiquetados; el contexto de 8.192 tokens permite incluir el hilo completo de la conversacion sin truncar.
- Busqueda semantica en documentacion tecnica: usar el backbone para generar embeddings de fragmentos de documentacion y construir un indice vectorial; la ventana larga reduce la necesidad de dividir documentos en trozos pequenos.
- Moderacion de contenido: clasificar comentarios o publicaciones en categorias (spam, toxicidad, etc.) con una cabeza de clasificacion entrenada sobre el backbone congelado o con ajuste fino.
- Analisis de resenas de producto: extraer embeddings de resenas largas y agruparlas por tematica o entrenar un clasificador de sentimiento; el modelo esta preentrenado en ingles, por lo que es adecuado para resenas en ese idioma.
- Deteccion de similitud entre fragmentos de codigo: generar embeddings de funciones o bloques de codigo para detectar duplicados o sugerir fragmentos relacionados, aprovechando el preentrenamiento sobre codigo.
- Relleno de campos en formularios o textos: usar `ModernBertMaskedLM` para predecir tokens enmascarados en tareas de completado controlado o para aumentar datos de entrenamiento.
- Extraccion de caracteristicas para pipelines de ML: congelar el backbone y usarlo como extractor de features para modelos posteriores (regresion, clustering, etc.) en entornos Keras.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: al tratarse de un modelo de 149 M de parametros, en precision FP32 ocupa aproximadamente 0,6 GB de pesos; en FP16 alrededor de 0,3 GB. El consumo real depende del tamano de lote y de la longitud de secuencia.
- GPU recomendadas: cualquier GPU consumer moderna es suficiente. Una RTX 3060, RTX 4060 o superior puede ejecutar inferencia y ajuste fino con lotes moderados. Para lotes grandes o secuencias de 8.192 tokens se recomienda una RTX 4090, A100 o H100.
- Cabe en GPU consumer: si, en practicamente cualquier GPU con al menos 4-6 GB de VRAM para inferencia y ajuste fino con lotes pequenos.
- Opciones de despliegue: KerasHub con backend JAX, PyTorch o TensorFlow; exportacion a SavedModel o a formato ONNX no documentada en la informacion disponible; no se mencionan integraciones con vLLM, llama.cpp, Ollama o TGI (estas herramientas estan orientadas a modelos generativos, no a encoders de este tipo).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| keras/modern_bert_base_en | 149,01 M | 8.192 | Apache 2.0 | Hugging Face (KerasHub) |
| answerdotai/ModernBERT-base | 149 M (aprox.) | 8.192 | Apache 2.0 | Hugging Face |
| BERT-base (original) | 110 M | 512 | Apache 2.0 | Hugging Face, TensorFlow Hub |
| RoBERTa-base | 125 M | 512 | MIT | Hugging Face |

La comparativa se limita a parametros, contexto y licencia; no se dispone de datos de rendimiento comparativo en la informacion proporcionada. Frente a BERT-base y RoBERTa-base, la ventaja principal de ModernBERT es el contexto de 8.192 tokens y las mejoras arquitectonicas (RoPE, atencion alternante, GeGLU). El preset de KerasHub es funcionalmente equivalente al checkpoint original de Answer.AI, pero empaquetado para el ecosistema Keras.

## Limitaciones y advertencias

- Solo ingles: el preentrenamiento se realizo en ingles y codigo; el rendimiento en otros idiomas no esta garantizado.
- No es un modelo generativo: no puede usarse para chat, generacion de texto libre ni razonamiento multi-paso.
- Riesgo de alucinacion en tareas de masked language modeling: las predicciones de tokens enmascarados pueden ser incorrectas, especialmente en dominios especializados.
- Sesgos: al entrenarse sobre datos web en ingles, puede heredar sesgos sociales y culturales presentes en esos datos; no se detalla en la informacion disponible un analisis especifico de sesgos.
- Licencia Apache 2.0: permite uso comercial, pero se recomienda revisar los terminos de los datos de preentrenamiento originales para usos sensibles.
- Contexto de 8.192 tokens: aunque es amplio, secuencias mas largas requieren truncado o estrategias de troceado.
- Formato de pesos especifico de KerasHub: no es directamente compatible con pipelines de Hugging Face Transformers sin conversion; para usar el checkpoint original con `transformers` conviene recurrir a `answerdotai/ModernBERT-base`.
- No se documentan en la informacion disponible tecnicas de cuantizacion ni soporte para despliegue en herramientas de inferencia de alto rendimiento orientadas a generacion.

## Enlaces

- [keras/modern_bert_base_en en Hugging Face](https://huggingface.co/keras/modern_bert_base_en)
- [ModernBERT Model Card (Answer.AI)](https://huggingface.co/answerdotai/ModernBERT-base)
- [Documentacion de la API ModernBERT en KerasHub](https://keras.io/keras_hub/api/models/modern_bert/)
- [ModernBERT Quickstart Notebook](https://www.kaggle.com/code/ruchithaxwf/modernbert-quickstart)
- [KerasHub Beginner Guide](https://keras.io/guides/keras_hub/getting_started/)
- [KerasHub Model Publishing Guide](https://keras.io/guides/keras_hub/upload/)
- [Repositorio de ModernBERT en GitHub](https://github.com/AnswerDotAI/ModernBERT)
- [Keras 3: Multi-backend deep learning](https://keras.io/keras_3/)
- [Sitio oficial de Keras](https://keras.io/)
