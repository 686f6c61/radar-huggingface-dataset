# much1na/mxbai-large-h1024-6L-pruned

## Resumen

mxbai-large-h1024-6L-pruned es una variante podada (pruned) del modelo de embeddings de texto mixedbread-ai/mxbai-embed-large-v1, publicada por el usuario much1na en Hugging Face. Se trata de un modelo BERT de extraccion de caracteristicas (feature-extraction) que conserva unicamente 6 de las 24 capas del original, reduciendo el numero de parametros a aproximadamente 107 millones. La poda no ha ido seguida de reentrenamiento: se han eliminado capas sin ajuste posterior, por lo que el modelo hereda la representacion del original con menos profundidad.

El modelo resulta relevante como experimento de compresion de modelos de embeddings: mantiene la interfaz de transformers y el formato safetensors, con un repositorio de apenas 0,2 GB, lo que lo hace atractivo para entornos con recursos limitados. Sin embargo, la ausencia de reentrenamiento tras la poda y la falta de benchmarks publicados implican que su calidad de recuperacion debe validarse empiricamente antes de usarlo en produccion. El modelo proviene del vector de 1024 dimensiones de mxbai-embed-large-v1 y conserva la tecnica de pooling CLS del original.

La ficha se publica el 24 de diciembre de 2026 con cero descargas y cero likes, por lo que es un modelo nuevo y sin validacion comunitaria.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BERT (transformer encoder) podado, 6 capas |
| Parametros totales | 107.360.256 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors, sin GGUF publicado) |
| Idiomas soportados | en |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

La arquitectura es un transformer tipo BERT derivado de mixedbread-ai/mxbai-embed-large-v1. El proceso de poda reduce la red de 24 a 6 capas manteniendo los indices [3, 7, 11, 15, 19, 23] del modelo original. El modelo original utiliza pooling CLS para generar el embedding y produce vectores de 1024 dimensiones (segun el sufijo h1024 del nombre).

No consta reentrenamiento ni ajuste fino tras la poda: la model card indica explicitamente "Not retrained after pruning". Esto significa que los pesos de las 6 capas conservadas son los del modelo base, sin recalibracion para compensar la perdida de capas intermedias. No hay informacion sobre datos de entrenamiento, numero de tokens, composicion del dataset ni tecnicas de RLHF/DPO, ya que el modelo no se ha entrenado desde cero y la model card no documenta estos extremos.

## Capacidades

- Generacion de embeddings de texto de 1024 dimensiones en ingles mediante pooling CLS, para tareas de extraccion de caracteristicas.
- Recuperacion semantica y busqueda vectorial (text-embeddings-inference, endpoints compatibles).
- Clasificacion de texto y clustering por similitud de embeddings (capacidades heredadas del modelo base, no validadas tras la poda).
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: limitadas a ingles segun la model card.
- Capacidades especiales: etiquetas de configuracion para text-embeddings-inference y endpoints compatibles.

## Casos de uso

- Busqueda semantica en corpus en ingles: el modelo puede indexar documentos y consultas como vectores de 1024 dimensiones y recuperar los mas similares con una huella de memoria reducida respecto al original de 24 capas.
- Deduplicacion de contenido: generar embeddings de articulos o registros y agrupar duplicados por distancia coseno, aprovechando el bajo tamano del modelo (0,2 GB) para procesar lotes grandes.
- Clasificacion de tickets o correos: usar los embeddings como entrada de un clasificador ligero para enrutar incidencias por tema, con un coste de inferencia menor al del modelo base.
- Recomendacion de articulos similares: construir un indice vectorial con los embeddings y ofrecer recomendaciones por vecindad en un entorno de bajo presupuesto de VRAM.
- Experimentos de compresion de modelos: servir como linea base para estudiar el impacto de la poda de capas en tareas de recuperacion frente al modelo original.
- Prototipado en entornos con GPU de consumo: al reducir capas y parametros, permite iterar en desarrollo local con cargas en memoria menores antes de escalar al modelo completo.
- Extraccion de caracteristicas para pipelines de NLP: integrar el modelo en flujos de transformers como codificador congelado para tareas posteriores.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,2 GB en FP32 por el tamano del repositorio; con cuantizacion a 8 bits o 16 bits se reduce aun mas, aunque no se ofrecen archivos cuantizados publicados.
- GPU recomendadas: cualquier GPU con al menos 1 GB de VRAM; modelos como RTX 3060, RTX 4090, A100 o H100 son mas que suficientes.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU consumer actual e incluso en CPU.
- Opciones de despliegue: transformers, text-embeddings-inference y endpoints compatibles (segun etiquetas del Hub); no se publican archivos GGUF para llama.cpp ni soporte explicito de Ollama.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Capas | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| mxbai-large-h1024-6L-pruned | 107,36 M | 6 | no disponible | Apache-2.0 | Hugging Face |
| mixedbread-ai/mxbai-embed-large-v1 | no disponible | 24 | no disponible | Apache-2.0 | Hugging Face |
| Otros modelos BERT podados | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparativa se limita al modelo base del que deriva, ya que no se dispone de datos de rendimiento ni de otros modelos equivalentes en la informacion proporcionada.

## Limitaciones y advertencias

- La poda no ha ido seguida de reentrenamiento, por lo que la calidad de los embeddings puede degradarse de forma significativa respecto al modelo base.
- No hay benchmarks publicados que respalden el rendimiento en recuperacion, clasificacion o similitud semantica.
- Solo soporta ingles; no hay evidencia de capacidades multilingues.
- Riesgo de alucinacion no aplicable directamente al ser un modelo de embeddings, pero si riesgo de recuperacion imprecisa por la perdida de capas.
- Licencia Apache-2.0: permite uso comercial con atribucion, pero conviene verificar obligaciones del modelo base (tambien Apache-2.0).
- El modelo tiene cero descargas y cero likes en el momento de la ficha; no existe validacion comunitaria.
- No se ofrecen archivos cuantizados ni formatos alternativos (GGUF), lo que limita el despliegue en ecosistemas fuera de transformers y text-embeddings-inference.
- La longitud de contexto no esta documentada; conviene comprobar la configuracion del tokenizador del modelo base antes de usarlo con entradas largas.

## Enlaces

- Hugging Face: https://huggingface.co/much1na/mxbai-large-h1024-6L-pruned
- Modelo base: https://huggingface.co/mixedbread-ai/mxbai-embed-large-v1
