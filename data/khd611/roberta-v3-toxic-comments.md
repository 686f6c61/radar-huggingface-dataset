# KHD611/RoBERTa-v3-Toxic-Comments

## Resumen

RoBERTa-v3-Toxic-Comments es un modelo de clasificación de texto multietiqueta publicado por el usuario KHD611 en Hugging Face. Su propósito es detectar toxicidad en comentarios escritos en inglés, asignando simultáneamente varias etiquetas de toxicidad a un mismo texto (multi-label classification). El modelo se distribuye bajo licencia MIT y está orientado a tareas de moderación de contenido.

El modelo se presenta como un fine-tune de microsoft/deberta-v3-base, si bien la nomenclatura del repositorio hace referencia a RoBERTa-v3. Esta discrepancia entre el nombre del modelo y el modelo base declarado en la model card debe tenerse en cuenta al evaluar su arquitectura real. El entrenamiento se realizó sobre el dataset m375zhan/modified_jigsaw_toxic_comment_classification_challenge, una variante del conocido reto Jigsaw de clasificación de comentarios tóxicos.

Se trata de un modelo de tamaño base (arquitectura DeBERTa-v3-base, en torno a 86 millones de parámetros según la arquitectura de referencia de Microsoft) con un repositorio de 2,2 GB, lo que sugiere pesos en formato Keras. Es relevante para equipos que necesitan un clasificador de toxicidad ligero, desplegable en infraestructura modesta y con licencia permisiva para uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (base declarada: microsoft/deberta-v3-base) |
| Parametros totales | no disponible (arquitectura DeBERTa-v3-base, aproximadamente 86 M según el modelo base de referencia) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | inglés (en) |
| Licencia | MIT |
| Formato de pesos | Keras (librería keras); tamaño del repositorio 2,2 GB |

## Arquitectura y entrenamiento

El modelo se basa en la arquitectura DeBERTa-v3-base, un transformer encoder con atención desenredada (disentangled attention) y embeddings de posición relativos, según la arquitectura de referencia de Microsoft. La tarea de cabecera es clasificación multietiqueta, lo que implica una capa de salida con activación sigmoide por etiqueta en lugar de softmax, permitiendo que un mismo comentario reciba varias etiquetas de toxicidad de forma simultánea.

El entrenamiento se realizó mediante fine-tuning sobre el dataset m375zhan/modified_jigsaw_toxic_comment_classification_challenge, una modificación del corpus Jigsaw de comentarios tóxicos. La model card declara métricas de F1 y ROC-AUC como criterios de evaluación. No se dispone de información sobre el número de tokens de entrenamiento, la composición detallada del dataset, ni si se aplicaron técnicas de RLHF o DPO (habitualmente no aplicables a modelos encoder de clasificación). Tampoco se documentan innovaciones técnicas adicionales más allá del fine-tuning estándar.

## Capacidades

- Clasificación de texto multietiqueta para detección de toxicidad en comentarios en inglés.
- Asignación simultánea de varias categorías de toxicidad a un mismo texto.
- Clasificación de comentarios individuales (no generación de texto).
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: limitadas al inglés.
- Capacidades especiales (modo thinking, visión, audio): no disponibles.

## Casos de uso

- Moderación de comentarios en foros y comunidades: el modelo clasifica cada comentario entrante con etiquetas de toxicidad, permitiendo filtrar o revisar automáticamente el contenido antes de su publicación.
- Pre-filtrado en pipelines de moderación humana: al ser un modelo ligero, puede actuar como primera capa que marca comentarios sospechosos para revisión manual, reduciendo la carga del equipo de moderación.
- Monitorización de redes sociales: integrado en un servicio de ingesta, permite etiquetar en tiempo real grandes volúmenes de texto en inglés y generar alertas sobre picos de toxicidad.
- Análisis de reputación de marca: procesamiento por lotes de menciones y reseñas para cuantificar la proporción de contenido tóxico asociado a un producto o empresa.
- Investigación en ciencias sociales: etiquetado de corpus de comentarios para estudios sobre discurso tóxico, aprovechando la salida multietiqueta para analizar tipos concretos de toxicidad.
- Filtrado en plataformas educativas o de menores: detección automática de comentarios inapropiados en espacios gestionados, con la licencia MIT facilitando su integración en productos comerciales.
- Enriquecimiento de datasets: uso del modelo para anotar automáticamente grandes colecciones de texto en inglés antes de un entrenamiento posterior o de un análisis estadístico.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: un modelo encoder de tamaño base (aproximadamente 86 M de parámetros) requiere del orden de 1 a 2 GB en precisión completa (fp32) y menos de 1 GB en fp16, aunque estas cifras son estimaciones basadas en la arquitectura de referencia y no en mediciones publicadas para este modelo concreto.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM es suficiente en la práctica; tarjetas como RTX 3060, RTX 4090, A100 o H100 funcionan sobradamente, aunque para este tamaño las GPU de gama media son más que suficientes.
- Cabe en GPU de consumo: sí, en cualquier GPU consumer moderna con 4 GB o más de VRAM.
- Opciones de despliegue: al estar en formato Keras, el despliegue natural es mediante TensorFlow/Keras o un servidor de inferencia compatible; no se documenta soporte directo para vLLM, llama.cpp, Ollama o TGI, que están orientados a modelos generativos.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| KHD611/RoBERTa-v3-Toxic-Comments | ~86 M (DeBERTa-v3-base) | no disponible | Clasificación multietiqueta de toxicidad | MIT | Hugging Face (Keras) |
| unitary/toxic-bert | ~110 M (BERT-base) | 512 tokens | Clasificación multietiqueta de toxicidad | Apache 2.0 | Hugging Face |
| facebook/roberta-hate-speech-dynabench-r4-target | ~125 M (RoBERTa-base) | 512 tokens | Clasificación de discurso de odio | MIT | Hugging Face |
| cardiffnlp/twitter-roberta-base-offensive | ~125 M (RoBERTa-base) | 512 tokens | Clasificación de lenguaje ofensivo | MIT | Hugging Face |

Los datos de los modelos comparativos corresponden a sus arquitecturas de referencia; no se dispone de comparación de rendimiento medida entre ellos y este modelo.

## Limitaciones y advertencias

- Solo soporta inglés; su uso sobre texto en otros idiomas no está validado y probablemente produzca resultados poco fiables.
- Riesgo de falsos positivos y falsos negativos inherente a la clasificación de toxicidad: el modelo puede marcar como tóxicos comentarios legítimos (por ejemplo, citas o discurso reportado) y pasar por alto toxicidad sutil o implícita.
- Sesgos potenciales heredados del dataset Jigsaw, que ha sido criticado por sesgos de identidad y por desequilibrios en la anotación de determinados grupos demográficos.
- Discrepancia entre el nombre del repositorio (RoBERTa-v3) y el modelo base declarado (DeBERTa-v3-base), lo que puede generar confusión sobre la arquitectura real.
- No se documentan resultados de benchmarks ni métricas de evaluación en la información disponible, por lo que no es posible verificar su calidad frente a alternativas.
- El modelo tiene 19 descargas y 0 likes, lo que indica una validación comunitaria muy limitada.
- Licencia MIT: permite uso comercial, pero el usuario debe asumir la responsabilidad del uso que haga del clasificador y de las decisiones automatizadas derivadas.
- Al ser un modelo de clasificación y no generativo, no soporta tool calling, agentes ni razonamiento multi-paso.
- El formato Keras puede complicar la integración en stacks de despliegue habituales basados en PyTorch (vLLM, TGI), requiriendo conversión o un servidor compatible con TensorFlow.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/KHD611/RoBERTa-v3-Toxic-Comments
- Modelo base: https://huggingface.co/microsoft/deberta-v3-base
- Dataset de entrenamiento: https://huggingface.co/datasets/m375zhan/modified_jigsaw_toxic_comment_classification_challenge
