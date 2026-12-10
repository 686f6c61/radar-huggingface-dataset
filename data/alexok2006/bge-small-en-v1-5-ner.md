# alexok2006/bge-small-en-v1.5-ner

## Resumen

bge-small-en-v1.5-ner es un modelo de reconocimiento de entidades nombradas (NER) obtenido mediante fine-tuning supervisado de BAAI/bge-small-en-v1.5, un encoder BERT pequeno orientado originalmente a embeddings de recuperacion. Lo publica el usuario alexok2006 en Hugging Face bajo licencia MIT, y su proposito es la clasificacion de tokens: etiquetar fragmentos de texto con categorias de entidad (personas, organizaciones, lugares, etc.) en lugar de generar texto libre.

El modelo conserva la arquitectura encoder-only de BERT con 33.215.625 parametros, lo que lo situa en la gama de modelos ligeros aptos para inferencia en CPU y GPU de consumo. No es un modelo generativo ni dispone de ventana de contexto conversacional en el sentido habitual: procesa secuencias de tokens y devuelve una etiqueta por token, con el limite de longitud de entrada heredado del tokenizador del modelo base.

Su relevancia practica reside en el coste: al partir de un encoder de 33 millones de parametros, ofrece un F1 de 0,9104 en su conjunto de evaluacion con un coste computacional muy bajo, lo que permite desplegarlo en tareas de extraccion de entidades a gran escala sin infraestructura dedicada. La contrapartida es la escasa documentacion: la model card es autogenerada y no especifica el dataset de entrenamiento, los idiomas ni el esquema de etiquetas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-only tipo BERT (base: BAAI/bge-small-en-v1.5) |
| Parametros totales | 33.215.625 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (heredada del modelo base; el autor no la declara) |
| Tipos de cuantizacion | no disponible (pesos safetensors en el repo; no se documentan variantes GGUF/ONNX) |
| Idiomas soportados | no disponible (el nombre del modelo sugiere ingles, pero no se declara oficialmente) |
| Licencia | MIT |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo es un fine-tuning de BAAI/bge-small-en-v1.5, un encoder BERT pequeno (12 capas, dimension oculta 384 en la familia bge-small) entrenado originalmente por BAAI para generar embeddings de frases y pasajes en recuperacion de informacion. Sobre esa base, alexok2006 ha aplicado un ajuste supervisado para token-classification, anadiendo una cabeza de clasificacion por token. El resultado son 33.215.625 parametros en formato safetensors.

Los hiperparametros documentados en la model card son: learning rate 2e-05, batch de entrenamiento y evaluacion de 16, semilla 42, optimizador AdamW con betas (0,9; 0,999) y epsilon 1e-08, scheduler lineal y 10 epocas. El entrenamiento se ejecuto con Transformers 4.50.0, PyTorch 2.11.0+cu128, Datasets 4.8.5 y Tokenizers 0.21.4. La model card no indica el numero de tokens de entrenamiento, la composicion del dataset ni el esquema de etiquetas (BIO, BIOES u otro), y tampoco menciona RLHF, DPO ni ninguna innovacion arquitectonica adicional: se trata de un fine-tuning estandar con `Trainer`.

## Capacidades

- Clasificacion de tokens (token-classification): asigna una etiqueta a cada token de la secuencia de entrada, base para tareas de extraccion de entidades nombradas.
- Reconocimiento de entidades nombradas: el pipeline declarado en Hugging Face es `token-classification`, orientado a detectar menciones de entidades en texto.
- Procesamiento por lotes: al ser un encoder pequeno, admite batching eficiente en GPU y CPU.
- No es un modelo generativo: no produce texto, no razona de forma multi-paso y no soporta tool calling ni function calling.
- No se documenta soporte de agentes, modo thinking, vision ni audio.
- Capacidades multilingues: no declaradas; el identificador del modelo apunta a ingles (`en`), pero la model card no confirma el alcance linguistico.

## Casos de uso

- Extraccion de entidades en pipelines de ingesta documental: el modelo etiqueta tokens de contratos, facturas o informes para poblar bases de datos estructuradas; su tamano de 33 millones de parametros permite procesar volumenes altos en CPU.
- Enriquecimiento de registros CRM: deteccion de nombres de personas y organizaciones en correos y notas de soporte para autocompletar campos, con inferencia por lotes a bajo coste.
- Preprocesado para sistemas RAG: identificar entidades en los fragmentos recuperados antes de pasarlos a un modelo generativo, reduciendo el contexto irrelevante.
- Anonimizacion y seudonimizacion de datos personales: localizar menciones de personas y organizaciones en textos antes de almacenarlos, como paso previo a la redaccion o el enmascarado.
- Analisis de noticias y monitorizacion de medios: extraccion de entidades citadas en articulos para construir grafos de coocurrencia o alertas tematicas.
- Etiquetado asistido en anotacion humana: el modelo propone entidades candidatas que un revisor valida, acelerando la construccion de corpus anotados.
- Clasificacion de tickets de soporte: deteccion de productos, empresas o ubicaciones mencionadas para enrutar incidencias al equipo adecuado.

## Benchmarks y rendimiento

La model card declara los siguientes resultados en el conjunto de evaluacion (datos del autor; el model-index no incluye entradas adicionales):

| Metrica | Valor |
|---|---|
| Loss | 0,0810 |
| Precision | 0,8974 |
| Recall | 0,9239 |
| F1 | 0,9104 |
| Accuracy | 0,9819 |

Evolucion por epoca (seleccion de las mas relevantes):

| Epoca | Validation loss | Precision | Recall | F1 | Accuracy |
|---|---|---|---|---|---|
| 1 | 0,1845 | 0,7461 | 0,7967 | 0,7706 | 0,9587 |
| 5 | 0,0833 | 0,8915 | 0,9196 | 0,9053 | 0,9808 |
| 10 | 0,0810 | 0,8974 | 0,9239 | 0,9104 | 0,9819 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, CoNLL-2003) en la informacion disponible, ni comparaciones con otros modelos NER.

## Requisitos de hardware

- VRAM estimada para inferencia: en precision FP32, unos 133 MB de pesos (33,2 M de parametros x 4 bytes); en FP16, unos 66 MB. El pico real depende del tamano de lote y de la longitud de secuencia.
- GPU recomendadas: cualquier GPU moderna sirve; el modelo cabe holgadamente en una RTX 3060, RTX 4090, A100 o H100. Para lotes grandes, una GPU con 8-16 GB es mas que suficiente.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU con al menos 1 GB de VRAM libre, e incluso en CPU con latencias aceptables para lotes moderados.
- Opciones de despliegue: pipeline `token-classification` de Transformers, servidores de inferencia compatibles con Transformers (por ejemplo, TGI o endpoints de Hugging Face), y exportacion a ONNX si se necesita optimizar. No se documentan pesos GGUF para llama.cpp ni Ollama.
- Latencia y throughput: no disponibles en la informacion proporcionada; por el tamano del modelo, se espera un throughput alto en GPU y aceptable en CPU, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| bge-small-en-v1.5-ner (este) | 33,2 M | no disponible | F1 0,9104 en su conjunto de evaluacion | MIT | Hugging Face (23 descargas) |
| BAAI/bge-small-en-v1.5 (base) | ~33 M | no disponible | Embeddings de recuperacion; no es NER | MIT | Hugging Face |
| Modelos NER tipo BERT-base (p. ej. dslim/bert-base-NER) | ~110 M | 512 tokens (BERT) | F1 alto en CoNLL-2003 (no comparable directamente) | MIT/Apache-2.0 segun variante | Hugging Face |

La comparacion cuantitativa con alternativas no es posible con la informacion disponible: el modelo no publica evaluacion en un benchmark estandar como CoNLL-2003, por lo que su F1 de 0,9104 solo es comparable consigo mismo. La ventaja objetiva frente a alternativas BERT-base es el menor numero de parametros (33 M frente a ~110 M), a costa de una capacidad de representacion menor.

## Limitaciones y advertencias

- Documentacion insuficiente: la model card es autogenerada y no especifica el dataset de entrenamiento, el esquema de etiquetas ni los idiomas cubiertos; no se puede verificar que entidades reconoce.
- Evaluacion no estandar: las metricas provienen de un conjunto de evaluacion no identificado, por lo que no son comparables con resultados publicados en CoNLL-2003 u otros benchmarks.
- Riesgo de sesgo: al desconocerse la composicion del corpus de entrenamiento, no se puede evaluar el sesgo demografico, geografico o de dominio; es probable que herede sesgos del modelo base y del dataset no documentado.
- Alucinacion: en un modelo de clasificacion de tokens el riesgo se manifiesta como falsos positivos (entidades inventadas o mal etiquetadas), especialmente en dominios alejados del entrenamiento.
- Limitaciones de contexto e idioma: la longitud maxima de entrada no se declara; el identificador sugiere ingles, pero no hay confirmacion, por lo que el uso en castellano no esta garantizado.
- Uso comercial: la licencia MIT permite uso comercial, pero la ausencia de documentacion sobre el dataset de entrenamiento impide verificar la procedencia de los datos y posibles restricciones derivadas.
- Madurez: solo 23 descargas y 0 likes en el momento de la consulta; no hay evidencia de uso en produccion ni de mantenimiento continuado.
- No apto para generacion de texto, agentes ni tool calling: es exclusivamente un clasificador de tokens.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/alexok2006/bge-small-en-v1.5-ner
- Modelo base: https://huggingface.co/BAAI/bge-small-en-v1.5
- No se han encontrado papers, blogs, repositorios ni demos adicionales en la informacion disponible.
