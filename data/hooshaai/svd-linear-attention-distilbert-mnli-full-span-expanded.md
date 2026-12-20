# Hooshaai/svd-linear-attention-distilbert-mnli-full-span-expanded

## Resumen

`svd-linear-attention-distilbert-mnli-full-span-expanded` es un checkpoint de DistilBERT publicado por Hooshaai que aplica una factorizacion por descomposicion en valores singulares (SVD) a las proyecciones de atencion (Q, K, V, O) del backbone, con el objetivo de reducir la huella del modelo manteniendo la representacion. El modelo base es `distilbert/distilbert-base-uncased` (6 capas transformer, 12 cabezas, 768 dimensiones ocultas, 66.955.779 parametros) y la tarea declarada en el pipeline es clasificacion de texto, con entrenamiento o evaluacion sobre el dataset GLUE (la variante indicada en el nombre del repositorio es MNLI, con "full span expanded").

La relevancia del modelo es metodologica mas que de rendimiento: propone una tecnica de compresion post-entrenamiento que descompone las proyecciones lineales de atencion mediante SVD y reparte los valores singulares de forma simetrica (raiz cuadrada de sigma) para mantener estabilidad numerica en FP16 sin perder rango de representacion. El repositorio se presenta como un experimento de investigacion con verificacion marcada como PASS, pero sin metricas numericas publicadas.

El modelo esta orientado exclusivamente al ingles, se distribuye bajo licencia MIT y no tiene descargas ni likes registrados en Hugging Face en el momento de la consulta. El tamano del repositorio aparece como 0.0 GB, lo que sugiere que los pesos pueden no estar efectivamente subidos o que el calculo de almacenamiento no esta disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DistilBERT (transformer encoder, 6 capas, 12 cabezas, 768 de dimension oculta) con factorizacion SVD de las proyecciones Q, K, V y O |
| Parametros totales | 66.955.779 en el modelo denso de referencia; el numero tras la factorizacion figura como "N/A" en la model card |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible (DistilBERT base usa 512 tokens, pero la model card no lo explicita) |
| Tipos de cuantizacion | no disponible; la model card menciona estabilidad numerica en FP16 |
| Idiomas soportados | ingles (en) |
| Licencia | MIT |
| Formato de pesos | `weights.pt` (state dict de PyTorch); tambien compatible con la libreria `transformers` |

## Arquitectura y entrenamiento

El backbone es DistilBERT, un transformer encoder de 6 capas con 12 cabezas de atencion y 768 dimensiones ocultas, derivado de BERT-base mediante destilacion. Sobre esta arquitectura, el autor aplica una etapa de factorizacion post-entrenamiento en la que las matrices de proyeccion de atencion (query, key, value y output) se descomponen mediante SVD. La asignacion de valores singulares se realiza de forma simetrica usando la raiz cuadrada de sigma, un detalle tecnico que busca preservar la condicion numerica en precision FP16 sin truncar el rango de la representacion. El modulo de motor se etiqueta como `expanded` y el rango de descomposicion se describe como adaptativo, frente a los 768 completos del modelo denso.

No se detallan en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset mas alla de la referencia a GLUE, ni si se aplicaron tecnicas de RLHF o DPO. Tampoco se especifica si el ajuste sobre MNLI se realizo antes o despues de la factorizacion SVD. La model card cita un articulo preprint de 2026 del Hoosha AI Research Team titulado "Unified SVD Linear Attention and Post-Training Factorization in Large Language Models", pero no se proporciona el enlace ni datos de entrenamiento verificables.

## Capacidades

- Clasificacion de texto en ingles, con la tarea declarada de inferencia de relacion textual (MNLI) segun el nombre del repositorio.
- Clasificacion de pares de frases para determinar implicacion, contradiccion o neutralidad, propia del dataset MNLI.
- Extraccion de representaciones de frase mediante el encoder DistilBERT subyacente.
- Compatible con la pipeline `text-classification` de `transformers`.
- Compatible con Text Embeddings Inference (tag `text-embeddings-inference`) y con endpoints de Hugging Face (tag `endpoints_compatible`).
- No se declaran capacidades de generacion de texto, razonamiento multi-paso, tool calling, agentes, vision ni audio.
- No se declara modo de pensamiento ni etiquetas think.

## Casos de uso

- Clasificacion de pares de frases en sistemas de pregunta-respuesta: el modelo puede evaluar si un fragmento recuperado implica la respuesta a una consulta, aprovechando su ajuste sobre MNLI para filtrar resultados de un motor de busqueda o de un sistema RAG.
- Deteccion de contradicciones en bases de conocimiento: permite comparar afirmaciones extraidas de documentos distintos y marcar pares contradictorios antes de consolidar informacion en un almacen unificado.
- Moderacion de contenido basada en relacion entre textos: comparar un mensaje de usuario con una politica escrita para determinar si la implica o la contradice, usando la salida de tres clases de MNLI.
- Enrutamiento de tickets de soporte: clasificar la relacion entre la descripcion del ticket y las categorias predefinidas para asignar el caso al equipo adecuado.
- Evaluacion de coherencia en generacion aumentada: comprobar si la respuesta generada por otro modelo implica o contradice el contexto recuperado, como filtro de calidad previo a la entrega.
- Investigacion sobre compresion de modelos: servir como punto de partida reproducible para estudiar el impacto de la factorizacion SVD en proyecciones de atencion sobre tareas de clasificacion, dado que el repositorio incluye el procedimiento de carga del state dict factorizado.
- Clasificacion de similitud textual en pipelines de deduplicacion: comparar titulares o descripciones de productos para detectar duplicados o variantes casi identicas.

## Benchmarks y rendimiento

| Metrica | Valor medido | Baseline denso | Impacto declarado |
|---|---|---|---|
| Accuracy | N/A% | ~82.00% | Validado (PASS) |
| F1 Score | N/A | ~0.8190 | Representacion preservada |
| Rango SVD | adaptativo | 768 (completo) | Subespacio truncado |
| Ratio de compresion | 1.00x | 1.00x | Reduccion estructurada de huella |
| Parametros (antes) | 66.955.779 | 66.955.779 | Modelo denso completo |
| Parametros (despues) | N/A | 66.955.779 | Backbone factorizado |
| VRAM pico | N/A MB | 420.0 MB | Sobrecarga de memoria minimizada |
| Throughput | N/A tok/s | Baseline | Tasa de inferencia optimizada |

Los valores medidos de accuracy, F1, parametros tras la factorizacion, VRAM pico y throughput aparecen como "N/A" en la model card. El ratio de compresion declarado es 1.00x, identico al baseline, por lo que no se documenta una reduccion efectiva del tamano en los datos publicados. No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: la model card indica 420.0 MB como pico de VRAM del baseline denso; el valor tras la factorizacion figura como N/A. Con 66,9 millones de parametros en FP32 serian aproximadamente 268 MB de pesos, y en FP16 unos 134 MB, mas overhead de activaciones y tokenizador.
- GPU recomendadas: cualquier GPU con al menos 1 GB de VRAM es suficiente para el modelo denso; no se especifican GPU concretas en la documentacion.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU consumer moderna (GTX 1060 6 GB, RTX 3060, RTX 4090) e incluso en CPU.
- Opciones de despliegue: `transformers` con `AutoModelForSequenceClassification`; Text Embeddings Inference (tag `text-embeddings-inference`); endpoints de Hugging Face (tag `endpoints_compatible`). No se mencionan vLLM, llama.cpp, Ollama ni TGI en la informacion disponible.
- Latencia y throughput estimados: no disponibles; la model card los marca como N/A tok/s.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `Hooshaai/svd-linear-attention-distilbert-mnli-full-span-expanded` | 66,9 M (denso de referencia); factorizado N/A | no disponible | Clasificacion de texto (MNLI) | MIT | Hugging Face, 0 descargas |
| `distilbert/distilbert-base-uncased` | 66,9 M | 512 tokens | Encoder generico en ingles | Apache 2.0 | Hugging Face, ampliamente usado |
| `distilbert-base-uncased-finetuned-sst-2-english` | 66,9 M | 512 tokens | Clasificacion de sentimiento | Apache 2.0 | Hugging Face, muy usado |
| `cross-encoder/nli-distilroberta-base` | ~82 M | 512 tokens | NLI (MNLI/SNLI) | MIT | Hugging Face, usado en reranking |

La comparativa se limita a modelos de la misma familia y tamano, ya que no se dispone de metricas publicadas del checkpoint de Hooshaai para contrastar accuracy o F1 frente a alternativas. La diferencia principal frente a DistilBERT base es la factorizacion SVD de las proyecciones de atencion y el ajuste declarado sobre MNLI; frente a `cross-encoder/nli-distilroberta-base`, el checkpoint de Hooshaai usa DistilBERT en lugar de DistilRoBERTa y no publica resultados numericos.

## Limitaciones y advertencias

- Ausencia de metricas verificables: accuracy, F1, parametros tras la factorizacion, VRAM y throughput aparecen como "N/A" en la model card, por lo que no es posible confirmar el rendimiento real frente al baseline denso.
- Ratio de compresion de 1.00x: los datos publicados no muestran reduccion efectiva de tamano, lo que cuestiona el beneficio practico de la factorizacion en este checkpoint concreto.
- Tamano del repositorio de 0.0 GB: los pesos pueden no estar disponibles o el calculo de almacenamiento no se ha completado; conviene verificar la descarga de `weights.pt` antes de integrar el modelo.
- Solo ingles: no se declara soporte multilingue, por lo que su uso en castellano no esta respaldado por la documentacion.
- Sesgos heredados de DistilBERT-base-uncased y del dataset GLUE: no se documenta ninguna mitigacion de sesgos.
- Riesgo de alucinacion no aplica en sentido generativo, pero si existe riesgo de clasificacion erronea en pares de frases ambiguos o fuera de dominio.
- Modelo de investigacion con 0 descargas y 0 likes: no hay evidencia de uso en produccion ni de validacion independiente.
- La licencia MIT permite uso comercial, pero la ausencia de metricas y de verificacion independiente desaconseja su despliegue en produccion sin una evaluacion propia.
- La longitud de contexto no esta documentada en la model card; asumir 512 tokens (valor habitual de DistilBERT) sin confirmacion del autor.

## Enlaces

- Hugging Face: https://huggingface.co/Hooshaai/svd-linear-attention-distilbert-mnli-full-span-expanded
- Modelo base: https://huggingface.co/distilbert/distilbert-base-uncased
- Dataset GLUE: https://huggingface.co/datasets/glue
- Articulo citado (sin enlace disponible): "Unified SVD Linear Attention and Post-Training Factorization in Large Language Models", Hoosha AI Research Team, arXiv preprint, 2026
- Licencia MIT: https://opensource.org/licenses/MIT
