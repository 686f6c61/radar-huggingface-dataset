# mariaagarciad/hw1-hc3-detector

## Resumen

El modelo `mariaagarciad/hw1-hc3-detector` es un clasificador de texto basado en la arquitectura BERT, publicado en Hugging Face por la usuaria mariaagarciad. Con 22.713.986 parámetros reales en sus pesos safetensors, su tamaño encaja con el de un MiniLM (variante compacta de BERT), y la model card lo confirma al comparar su rendimiento con el de un "Fine-tuned MiniLM". El nombre del repositorio sugiere un ejercicio academico (prefijo "hw1") orientado a la deteccion de una categoria concreta, presumiblemente la clase HC3, aunque la model card no lo especifica.

El modelo resuelve una tarea de clasificacion de texto supervisada: recibe una secuencia y devuelve una etiqueta. La unica metrica publicada es una accuracy del 99,12 % frente a un baseline de regresion logistica sobre embeddings congelados que alcanza el 84,49 %. Es relevante ahora como ejemplo de fine-tuning ligero de un transformer pequeno para clasificacion binaria o multiclase, desplegable en CPU o en GPUs de consumo con un coste minimo.

La informacion disponible es muy escasa: la model card es la plantilla autogenerada por Hugging Face y no documenta datos de entrenamiento, idiomas, licencia ni hiperparametros. Cualquier evaluacion en produccion deberia ir precedida de una validacion propia sobre el dominio objetivo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BERT (variante MiniLM, segun la comparativa de la model card) |
| Parametros totales | 22.713.986 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (los modelos BERT/MiniLM suelen limitarse a 512 tokens, pero no se confirma en la model card) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; admite cuantizacion dinamica a int8 mediante PyTorch, no documentada por el autor) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors |
| Pipeline | text-classification |
| Tamano del repositorio | 0,1 GB |
| Descargas | 77 |
| Fecha de creacion | 2026-09-25 |
| Ultima actualizacion | 2026-09-27 |

## Arquitectura y entrenamiento

La arquitectura es un transformer encoder de tipo BERT en su variante compacta MiniLM, con 22,7 millones de parametros, lo que corresponde a un modelo de 6 capas y dimension oculta reducida (la configuracion tipica de MiniLM-L6). Se trata de un modelo exclusivamente encoder, sin cabeza generativa, con una capa de clasificacion superpuesta para la tarea de text-classification. El tag `arxiv:1910.09700` de Hugging Face corresponde al paper de Lacoste et al. sobre el impacto ambiental del aprendizaje automatico, citado en la plantilla de la model card, y no a un paper del modelo.

No hay informacion sobre el dataset de entrenamiento, el numero de tokens, la composicion de los datos, el regimen de precision (fp32, fp16, bf16) ni si se aplicaron tecnicas de ajuste como RLHF o DPO (poco habituales en clasificadores). La unica referencia al proceso es la tabla de evaluacion, que compara el modelo fine-tuneado con un baseline de regresion logistica sobre embeddings congelados. No se documentan innovaciones tecnicas adicionales.

## Capacidades

- Clasificacion de texto: devuelve una etiqueta (o distribucion de probabilidad sobre etiquetas) para una secuencia de entrada.
- Fine-tuning supervisado: el checkpoint esta ajustado para una tarea concreta, no es un modelo base generalista.
- Integracion con el ecosistema transformers: pipeline `text-classification` y compatibilidad con Text Embeddings Inference y endpoints de Hugging Face.
- Inferencia en CPU: por su tamano (22,7 M de parametros, 0,1 GB), puede ejecutarse sin GPU.
- No soporta generacion de texto, tool calling, agentes, vision ni audio: es un encoder discriminativo.
- Capacidades multilingues: no disponibles; no se documenta el idioma de entrenamiento.

## Casos de uso

- Moderacion de contenido en foros o comentarios: el modelo puede clasificar cada mensaje entrante en una categoria (por ejemplo, toxico/no toxico) con una latencia de milisegundos en CPU, lo que permite filtrar en tiempo real sin infraestructura GPU.
- Deteccion de spam en formularios web: integrado como microservicio detras de un endpoint HTTP, clasifica envios antes de persistirlos en base de datos; su tamano de 0,1 GB permite desplegarlo en contenedores ligeros.
- Enrutamiento de tickets de soporte: como clasificador de intencion, asigna cada ticket a una cola (facturacion, tecnico, reclamacion) antes de que lo revise un agente humano.
- Analisis de sentimiento en resenas de producto: fine-tuneado sobre un corpus etiquetado, procesa lotes de resenas por lotes en CPU y genera agregados por producto.
- Clasificacion de documentos en pipelines ETL: etiqueta fragmentos de texto extraidos de PDFs o correos para poblar indices de busqueda o almacenes documentales.
- Filtro previo en sistemas RAG: descarta fragmentos irrelevantes antes de pasarlos a un modelo generativo, reduciendo el coste de tokens del modelo grande.
- Deteccion de duplicados o near-duplicates: usando los embeddings del encoder para comparar similitud coseno entre pares de textos.

## Benchmarks y rendimiento

| Modelo | Test accuracy |
|---|---|
| Baseline: regresion logistica sobre embeddings congelados | 84,49 % |
| Fine-tuned MiniLM (este modelo) | 99,12 % |

No se han publicado resultados de benchmarks estandar (MMLU, GLUE, etc.) en la informacion disponible. La unica metrica es la accuracy sobre un conjunto de test no identificado, por lo que no es comparable con resultados publicos de otros modelos.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 0,5 GB en fp32 (22,7 M de parametros × 4 bytes ≈ 91 MB de pesos, mas activaciones y overhead del runtime); en int8 se reduce a unos 23 MB de pesos.
- GPU recomendadas: cualquier GPU con al menos 1 GB de memoria; una T4, L4 o incluso una GTX 1650 son suficientes. En la practica, la CPU es viable.
- Cabe en cualquier GPU de consumo, incluida una Raspberry Pi con suficiente RAM para el proceso.
- Opciones de despliegue: pipeline de transformers, Text Embeddings Inference (tag `text-embeddings-inference`), endpoints de Hugging Face, ONNX Runtime y TorchScript para exportacion a produccion.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada; por el tamano del modelo, se espera latencia de pocos milisegundos por secuencia en CPU moderna, pero no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| `mariaagarciad/hw1-hc3-detector` | 22,7 M | no disponible | no disponible | Hugging Face |
| `sentence-transformers/all-MiniLM-L6-v2` | 22,7 M | 512 tokens (256 en uso practico) | Apache 2.0 | Hugging Face |
| `distilbert-base-uncased` | 66 M | 512 tokens | Apache 2.0 | Hugging Face |
| `bert-base-uncased` | 110 M | 512 tokens | Apache 2.0 | Hugging Face |

La comparativa se limita a parametros y licencia: no hay datos publicados de rendimiento del modelo evaluado fuera de la accuracy del 99,12 % sobre un test no identificado, por lo que no es posible una comparacion cuantitativa fiable con las alternativas.

## Limitaciones y advertencias

- La model card es la plantilla autogenerada: no documenta datos de entrenamiento, dominio, etiquetas ni procedencia, lo que impide evaluar sesgos o fuga de datos.
- Riesgo de sobreajuste: la accuracy del 99,12 % frente al 84,49 % del baseline sugiere un conjunto de test pequeno o poco diverso; no hay validacion cruzada publicada.
- Licencia no disponible: no se puede asumir uso comercial sin contactar con la autora.
- Idiomas no documentados: no se puede garantizar el comportamiento en castellano ni en otros idiomas distintos del de entrenamiento.
- Sin garantias de mantenimiento: el repositorio tiene 77 descargas y 0 likes, y fue creado en 2026; es un artefacto academico sin soporte.
- No es un modelo generativo: no debe usarse para tareas de generacion, resumen o dialogo.
- La etiqueta `arxiv:1910.09700` corresponde a un paper de impacto ambiental, no al modelo; no debe interpretarse como referencia tecnica.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mariaagarciad/hw1-hc3-detector
- Paper citado en la model card (Lacoste et al., 2019): https://arxiv.org/abs/1910.09700
- Calculadora de impacto ambiental ML: https://mlco2.github.io/impact#compute
- Documentacion de pipelines de transformers: https://huggingface.co/docs/transformers/main_classes/pipelines
- Text Embeddings Inference: https://github.com/huggingface/text-embeddings-inference
