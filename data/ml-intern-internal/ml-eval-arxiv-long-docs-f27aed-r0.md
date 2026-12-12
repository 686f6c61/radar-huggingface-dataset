# ml-intern-internal/ml-eval-arxiv-long-docs-f27aed-r0

## Resumen

ml-eval-arxiv-long-docs-f27aed-r0 es un repositorio de Hugging Face destinado a alojar un clasificador de texto de documentos largos, concretamente un modelo derivado de allenai/longformer-base-4096 afinado para predecir la categoria tematica de un articulo de arXiv a partir de su texto completo. El modelo resuelve un problema de clasificacion multietiqueta de un solo campo (single-label entre 11 clases) sobre documentos que superan los 4000 tokens, un escenario donde los transformers clasicos con ventana de 512 tokens no son viables sin truncar agresivamente.

El estado del repositorio es, segun su propia model card, "pipeline ready, run pending": contiene el script de entrenamiento (`train.py`), pero los pesos afinados no se han publicado en el momento de redactar esta ficha. Por tanto, no existe un checkpoint entrenado verificable en el repositorio, y los resultados de evaluacion prometidos (accuracy sobre validacion y test) aun no estan disponibles.

La relevancia de esta ficha es doble: por un lado documenta una receta reproducible de clasificacion de documentos largos con Longformer sobre el dataset ccdv/arxiv-classification; por otro, sirve como ejemplo de repositorio en estado intermedio dentro de un pipeline automatizado de evaluacion de modelos (tags `ml-intern`), lo que conviene tener en cuenta antes de intentar cargarlo en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (Longformer) con atencion local por ventanas deslizantes y atencion global; cabeza de clasificacion de secuencias con 11 etiquetas |
| Parametros totales | no disponible (el modelo base allenai/longformer-base-4096 tiene aproximadamente 149 millones de parametros; el dato del checkpoint afinado no se publica) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 4096 tokens (los documentos mas largos se truncan en ese limite) |
| Tipos de cuantizacion | no disponible (no se documentan pesos cuantizados) |
| Idiomas soportados | no disponible (el dataset de entrenamiento es texto de articulos arXiv, predominantemente en ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | no disponible en el repositorio actual; el script de entrenamiento produce pesos en formato transformers (safetensors o pytorch bin, segun la version de la libreria) |

## Arquitectura y entrenamiento

El modelo parte de allenai/longformer-base-4096, un transformer encoder que sustituye la atencion completa cuadratica por atencion local con ventana deslizante, complementada con atencion global en posiciones seleccionadas, lo que permite procesar secuencias de hasta 4096 tokens con coste lineal respecto a la longitud. Sobre esa base se anade una cabeza `AutoModelForSequenceClassification` con 11 etiquetas cuyos nombres se toman del `ClassLabel` del dataset: math.AC, cs.CV, cs.AI, cs.SY, math.GR, cs.CE, cs.PL, cs.IT, cs.DS, cs.NE y math.ST.

Los datos proceden de ccdv/arxiv-classification en su configuracion `default`, que incluye el texto completo del articulo con referencias y donde cada documento supera los 4000 tokens. Se emplean subconjuntos estratificados deterministas con semilla 42: 10.000 ejemplos de entrenamiento, 600 de validacion y 1.000 de test. El entrenamiento previsto es de una sola epoca con batch efectivo 16 (4 por dispositivo con 4 pasos de acumulacion), learning rate 5e-5, warmup del 6 %, weight decay 0,01, bf16 y activation checkpointing, evaluando accuracy cada 150 pasos y restaurando el mejor checkpoint. El script requiere aproximadamente 625 pasos de optimizador para la epoca de 10.000 documentos y esta pensado para ejecutarse en una unica GPU de 24 GB (por ejemplo, una a10g-small). No se documenta uso de RLHF, DPO ni tecnicas de decodificacion especulativa, algo coherente con una tarea de clasificacion.

## Capacidades

- Clasificacion de texto de documentos largos: asigna una de 11 categorias tematicas de arXiv a partir del texto completo del articulo.
- Procesamiento de entradas de hasta 4096 tokens, adecuado para articulos cientificos completos con referencias.
- Clasificacion single-label (una etiqueta por documento) sobre un conjunto fijo de clases definido en el dataset.
- No soporta generacion de texto, razonamiento generativo, codigo, matematicas como tarea generativa ni vision.
- No documenta soporte de tool calling ni function calling.
- No documenta capacidades de agente ni razonamiento multi-paso.
- Capacidades multilingues no documentadas; el entrenamiento se realiza sobre texto de arXiv, mayoritariamente en ingles.
- No dispone de modo de razonamiento (thinking mode) ni de etiquetas think.

## Casos de uso

- Triaje automatico de articulos entrantes en un repositorio institucional: dado el texto completo de un preprint, el modelo predice su area tematica para enrutarlo al editor o revisor adecuado, aprovechando la ventana de 4096 tokens que cubre la mayor parte del documento.
- Organizacion de bibliotecas cientificas personales: clasificar lotes de PDFs de arXiv por categoria para generar indices navegables, con la ventaja de que no requiere truncar el texto a 512 tokens.
- Enriquecimiento de metadatos en pipelines de mineria de literatura: asignar una etiqueta tematica preliminar a documentos que llegan sin categoria declarada, como paso previo a una revision humana.
- Filtrado tematico en sistemas de alertas: descartar o priorizar articulos segun su area (por ejemplo, mantener solo cs.AI y cs.CV) antes de pasarlos a un sistema de resumen o de recuperacion aumentada.
- Construccion de conjuntos de datos etiquetados: usar el clasificador como etiquetador debil para preanotar grandes volumenes de texto cientifico y reducir el coste de anotacion manual.
- Evaluacion comparativa de modelos de contexto largo: servir como referencia reproducible de Longformer en tareas de clasificacion de documentos largos frente a alternativas con atencion completa o modelos generativos.
- Deteccion de desviaciones en la clasificacion editorial: comparar la etiqueta predicha con la declarada por el autor para identificar envios mal categorizados antes de la revision por pares.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica que las metricas de accuracy sobre validacion y test se registraran en un panel de trackio y se incorporaran a la tarjeta cuando finalice la ejecucion, pero en el momento actual no hay cifras publicadas.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial; para un encoder Longformer base de aproximadamente 149 millones de parametros, la inferencia en fp16 requiere del orden de 1 a 2 GB de VRAM para secuencias cortas, y varios GB adicionales al procesar los 4096 tokens completos por la memoria de las activaciones de atencion.
- GPU recomendadas: el entrenamiento documentado cabe en una unica GPU de 24 GB (a10g-small); para inferencia basta con GPUs consumer de gama media-alta, si bien el dato concreto no se publica.
- Cabe en GPU consumer: previsiblemente si, dado el tamano del modelo base, aunque no hay confirmacion oficial en la informacion disponible.
- Opciones de despliegue: el repositorio esta pensado para la libreria transformers (version >= 5.27.0 segun el script) junto con datasets, accelerate y huggingface-hub; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, que ademas no son el objetivo natural de un clasificador encoder.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ml-eval-arxiv-long-docs-f27aed-r0 | no disponible (base ~149 M) | 4096 tokens | Clasificacion de articulos arXiv en 11 clases | apache-2.0 | Solo pipeline, pesos pendientes |
| allenai/longformer-base-4096 | ~149 M | 4096 tokens | Modelo base sin cabeza de clasificacion | apache-2.0 | Pesos publicados en Hugging Face |
| Clasificadores BERT/RoBERTa con truncacion a 512 tokens | ~110-125 M | 512 tokens | Clasificacion de texto generico | variable | Ampliamente disponibles |
| Modelos generativos de contexto largo (por ejemplo, familias de 7-8 B con ventanas de 32k o mas) | 7-8 B | 32k o mas | Clasificacion mediante prompting | variable | Disponibles, con mayor coste de inferencia |

La comparativa con modelos generativos de contexto largo es cualitativa: no se dispone de resultados de benchmarks de este repositorio para establecer una comparacion numerica de rendimiento.

## Limitaciones y advertencias

- El repositorio no contiene pesos afinados en el momento de la consulta: la model card indica explicitamente "pipeline ready, run pending", por lo que no es posible cargar un clasificador entrenado desde este ID.
- El identificador de destino configurado por defecto en el script (`GuillaumeSalouHF/ml-eval-arxiv-long-docs-f27aed-r0`) difiere del ID del repositorio actual, lo que puede provocar confusion sobre donde se publicaran los pesos finales.
- Los documentos que superan los 4096 tokens se truncan, de modo que la parte final del articulo (potencialmente informativa) no influye en la prediccion.
- El conjunto de clases esta limitado a 11 categorias concretas de arXiv; el modelo no generaliza a otras areas ni a taxonomias distintas sin reentrenamiento.
- No hay datos publicados sobre sesgos, tasas de alucinacion (aunque en clasificacion el riesgo se traduce en etiquetas erroneas) ni comportamiento fuera del dominio de articulos cientificos en ingles.
- La licencia apache-2.0 permite uso comercial del artefacto, pero conviene verificar la licencia del dataset ccdv/arxiv-classification y del modelo base antes de un despliegue en produccion.
- El entrenamiento de una sola epoca sobre 10.000 documentos sugiere un ajuste limitado; sin metricas publicadas no es posible evaluar su calidad real.
- Al ser un repositorio generado en un pipeline automatizado de evaluacion, su mantenimiento y soporte no estan garantizados.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/ml-intern-internal/ml-eval-arxiv-long-docs-f27aed-r0
- Modelo base: https://huggingface.co/allenai/longformer-base-4096
- Dataset de entrenamiento: https://huggingface.co/datasets/ccdv/arxiv-classification
- Panel de metricas de entrenamiento: https://huggingface.co/spaces/GuillaumeSalouHF/arxiv-long-docs-classifier-trackio
- Articulo de origen del dataset (He, Wang, Liu, Feng, Wu, IEEE Access 2019): https://arxiv.org/abs/2004.05150
