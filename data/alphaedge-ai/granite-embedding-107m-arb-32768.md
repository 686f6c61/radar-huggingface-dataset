# alphaedge-ai/granite-embedding-107m-arb-32768

## Resumen

`alphaedge-ai/granite-embedding-107m-arb-32768` es un modelo de embeddings de frases (sentence embedding) derivado de `ibm-granite/granite-embedding-107m-multilingual` mediante la técnica de *trimming* de vocabulario, especializado para el árabe (código ISO `arb`). El autor del artefacto es el usuario de Hugging Face `alphaedge-ai`, mientras que el modelo base original fue desarrollado por IBM Research dentro de la familia Granite Embedding. El modelo resuelve el problema de desplegar un encoder multilingüe de 107 M de parámetros en entornos con recursos limitados cuando solo se necesita recuperación de información en árabe.

La intervención consiste en reducir el vocabulario del tokenizador de 250.002 a 32.768 tokens (una reducción del 86,89 %), lo que recorta el número de parámetros de 106.994.304 a 23.576.448 (un 77,96 % menos) y el tamaño del repositorio a 0,1 GB. El resultado es un encoder de arquitectura XLM-RoBERTa con una huella de memoria mucho menor, pensado para búsqueda semántica y *retrieval* en árabe, a costa de perder cobertura en el resto de idiomas que sí soportaba el modelo original.

Es relevante porque demuestra una estrategia práctica de especialización por idioma: en lugar de reentrenar, se poda el vocabulario usando textos minados del propio idioma objetivo, manteniendo el rendimiento esperado en esa lengua. Está publicado bajo licencia Apache 2.0 y es compatible con Text Embeddings Inference (TEI) y con la librería `sentence-transformers`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | XLM-RoBERTa (encoder transformer, tag `xlm-roberta` en el Hub) |
| Parametros totales | 23.576.448 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 32.768 tokens (según el identificador del modelo; no confirmado explícitamente en la model card) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; cuantizaciones GGUF/ONNX no publicadas en el repo) |
| Idiomas soportados | árabe (`arb`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (librería `sentence-transformers`) |
| Vocabulario | 32.768 tokens (frente a 250.002 del original) |
| Dimensión de embedding | no disponible en la información proporcionada |
| Tamaño del repositorio | 0,1 GB |
| Modelo base | ibm-granite/granite-embedding-107m-multilingual (relación: quantized) |
| Compatibilidad de despliegue | text-embeddings-inference, endpoints_compatible |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura del encoder XLM-RoBERTa del modelo base de IBM, un transformer bidireccional diseñado para producir representaciones densas de frases. No se ha reentrenado desde cero: la operación aplicada es *trimming* de vocabulario, un procedimiento que elimina del tokenizador los tokens poco frecuentes en el idioma objetivo y recorta las filas correspondientes de la matriz de embeddings de entrada, reduciendo así el recuento total de parámetros.

El vocabulario reducido se construyó minando 200.000 textos del dataset `lbourdois/fineweb-2-trimming`, orientado a la poda de vocabularios por idioma. La model card no detalla el número de tokens de entrenamiento del modelo base ni si hubo fases de RLHF o DPO (los modelos de embedding no suelen usarlas). Tampoco se especifica la función de pérdida ni el procedimiento exacto de ajuste tras el recorte; se asume que se conservan los pesos del encoder original en las dimensiones que sobreviven al recorte.

## Capacidades

- Generación de embeddings de frases y documentos para búsqueda semántica y *retrieval* en árabe.
- Cálculo de similitud entre consultas y fragmentos mediante `encode_query` y `encode_document`, con función `similarity` integrada en `sentence-transformers`.
- Soporte de *retrieval* asimétrico (consulta corta frente a documento largo) gracias a la separación explícita entre codificación de consultas y de documentos.
- Capacidad multilingüe limitada: el vocabulario recortado elimina tokens no usados en árabe, por lo que el rendimiento en otros idiomas se degrada.
- No soporta *tool calling*, agentes, razonamiento multi-paso ni generación de texto: es un encoder, no un modelo generativo.
- No dispone de modo *thinking*, visión ni audio.

## Casos de uso

- Búsqueda semántica en corpus árabes: indexar documentos con `encode_document` y consultar con `encode_query` para recuperar los fragmentos más relevantes por similitud coseno, aprovechando el vocabulario especializado en árabe.
- Motor de recuperación en un RAG árabe: usar el modelo como *retriever* en un pipeline de generación aumentada, alimentando a un LLM generativo con los pasajes recuperados; su reducido tamaño permite desplegarlo junto al generador en la misma GPU.
- Deduplicación y clustering de textos árabes: generar embeddings de un corpus de noticias o reseñas y agrupar por similitud para eliminar duplicados o descubrir temas.
- Búsqueda en bases de conocimiento internas en árabe: desplegar el modelo con Text Embeddings Inference (TEI) detrás de una API de búsqueda corporativa, con latencia baja gracias a sus 23,5 M de parámetros.
- Clasificación de textos por similitud a prototipos: comparar embeddings de documentos contra embeddings de etiquetas o ejemplos representativos para tareas de *zero-shot* en árabe.
- Filtrado y moderación de contenido: puntuar la similitud de mensajes de usuario frente a listas de referencia (spam, discurso tóxico) en plataformas de habla árabe.
- Sistemas de recomendación basados en contenido: representar ítems textuales en árabe y recomendar por cercanía semántica en el espacio de embeddings.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card no incluye métricas de MTEB, retrieval ni comparaciones numéricas con el modelo original; solo afirma que el modelo recortado "debería rendir de forma similar" al original en el idioma objetivo.

## Requisitos de hardware

- VRAM estimada para inferencia: menos de 0,5 GB en FP32 (23,5 M de parámetros), y por debajo de 0,1 GB en FP16 o int8.
- GPU recomendadas: cualquier GPU con al menos 1 GB de VRAM; A100, H100 o L4 son sobredimensionadas para este modelo y se usarían solo por agregación de carga.
- Cabe holgadamente en GPU de consumo: RTX 3060, RTX 4060, RTX 4090, e incluso en CPU para lotes pequeños.
- Opciones de despliegue: `sentence-transformers` (Python), Text Embeddings Inference (TEI, soportado según los tags `text-embeddings-inference` y `endpoints_compatible`) y Hugging Face Inference Endpoints.
- Latencia y throughput: no disponibles en la información proporcionada; por el tamaño del modelo se espera throughput alto en GPU y viable en CPU, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parámetros | Vocabulario | Idiomas | Contexto | Licencia |
|---|---|---|---|---|---|
| alphaedge-ai/granite-embedding-107m-arb-32768 | 23,5 M | 32.768 | árabe | 32.768 (según nombre) | Apache 2.0 |
| ibm-granite/granite-embedding-107m-multilingual | 107,0 M | 250.002 | multilingüe | no disponible | Apache 2.0 |
| Otros encoders multilingües pequeños (p. ej. familia multilingual-e5-small) | no disponible | no disponible | multilingüe | no disponible | no disponible |

La comparación directa más relevante es con su modelo base: el recortado sacrifica cobertura multilingüe a cambio de una reducción del 77,96 % en parámetros y del 86,89 % en vocabulario. No se dispone de datos de rendimiento comparado con alternativas de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- El recorte de vocabulario elimina tokens no frecuentes en árabe; el rendimiento en otros idiomas puede degradarse severamente, por lo que no debe usarse como encoder multilingüe general.
- La model card no documenta evaluaciones cuantitativas; la afirmación de rendimiento similar al original en árabe no está respaldada con métricas publicadas.
- Riesgo de sesgos heredados del corpus de minado (`fineweb-2-trimming`) y del modelo base de IBM; no se detallan análisis de sesgo.
- Como encoder de similitud, no genera texto; no debe emplearse para tareas generativas ni de razonamiento.
- La longitud de contexto de 32.768 tokens se infiere del identificador del modelo, no de una especificación explícita en la model card; conviene verificarla antes de usarla en producción.
- El modelo tiene muy poca adopción (5 descargas, 0 likes en el momento de la consulta), lo que reduce la validación comunitaria y el soporte.
- Licencia Apache 2.0 permite uso comercial, pero al ser un derivado conviene revisar también las condiciones del modelo base de IBM.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/alphaedge-ai/granite-embedding-107m-arb-32768
- Modelo base: https://huggingface.co/ibm-granite/granite-embedding-107m-multilingual
- Dataset de minado: https://huggingface.co/datasets/lbourdois/fineweb-2-trimming
- Blog sobre trimming: https://huggingface.co/blog/lbourdois/introduction-to-trimming
- Paper Granite Embedding Models: https://arxiv.org/abs/2502.20204
