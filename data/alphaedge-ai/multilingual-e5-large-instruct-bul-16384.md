# alphaedge-ai/multilingual-e5-large-instruct-bul-16384

## Resumen

`multilingual-e5-large-instruct-bul-16384` es un modelo de embeddings de frases (sentence-similarity) derivado de `intfloat/multilingual-e5-large-instruct` mediante la técnica de *trimming* de vocabulario, aplicada por el usuario `alphaedge-ai`. El modelo original, desarrollado por Microsoft Research, es un transformer XLM-RoBERTa-large de 24 capas entrenado con objetivos contrastivos multilingües. La variante aquí descrita reduce el vocabulario de 250.037 a 16.384 tokens, lo que rebaja el número de parámetros de 559.890.432 a 320.665.600 (un 42,73 % menos) y deja el repositorio en 0,6 GB.

El propósito del trimming es especializar el modelo en búlgaro (código de idioma `bg`), eliminando los tokens del vocabulario original que no se usan habitualmente en ese idioma. Para ello se minaron 200.000 textos del dataset `lbourdois/fineweb-2-trimming`. El resultado es un encoder más ligero y rápido de servir para recuperación y similitud semántica en búlgaro, a costa de perder cobertura en el resto de idiomas.

Es relevante ahora porque permite desplegar un modelo de embeddings de calidad E5 en infraestructura modesta y con menor huella de memoria, manteniendo presumiblemente el comportamiento del original en el idioma objetivo. No obstante, el modelo tiene un uso muy específico (búlgaro) y un ecosistema mínimo: 24 descargas y 0 likes en el momento de redactar esta ficha.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder XLM-RoBERTa-large (24 capas), derivado de intfloat/multilingual-e5-large-instruct |
| Parametros totales | 320.665.600 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (el sufijo 16384 hace referencia al tamano de vocabulario, no al contexto) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; cuantizacion posible via sentence-transformers/optimum, no documentada por el autor) |
| Idiomas soportados | búlgaro (bg); el autor advierte que puede no funcionar bien en otros idiomas |
| Licencia | MIT |
| Formato de pesos | safetensors |
| Dimension de embedding | no disponible en la informacion proporcionada (heredada del modelo base E5-large, habitualmente 1024) |
| Tamano del repositorio | 0,6 GB |
| Libreria | sentence-transformers |
| Pipeline | sentence-similarity |

## Arquitectura y entrenamiento

La arquitectura subyacente es la del modelo Multilingual E5 (Wang et al., 2024), un encoder XLM-RoBERTa-large con embeddings de 1024 dimensiones entrenado con aprendizaje contrastivo sobre pares texto-texto multilingües. El modelo base `intfloat/multilingual-e5-large-instruct` añade además ajuste por instrucciones para tareas de recuperación. Esta variante no reentrena el modelo: aplica *trimming*, una técnica que recorta el vocabulario del tokenizador a los 16.384 tokens más relevantes para el búlgaro, seleccionados a partir de 200.000 textos del dataset `lbourdois/fineweb-2-trimming`, y elimina las filas correspondientes de la matriz de embeddings de entrada. El resto de pesos (capas del encoder, proyecciones y cabecera de pooling) se mantiene intacto.

No se documenta en la información disponible ningún proceso adicional de fine-tuning, RLHF/DPO ni destilación. La innovación técnica es exclusivamente la reducción de vocabulario: al eliminar el 93,44 % de los tokens, se recorta drásticamente el tamaño de la matriz de embeddings y, con ello, el cómputo y la memoria necesarios para servir el modelo. El autor advierte explícitamente que los tokens poco frecuentes en búlgaro fueron eliminados, por lo que la cobertura multilingüe del original se pierde.

## Capacidades

- Generación de embeddings de frases para similitud semántica y recuperación de información (pipeline sentence-similarity).
- Codificación separada de consultas y documentos mediante `encode_query` y `encode_document`, con pooling y normalización heredados del modelo E5.
- Búsqueda semántica y ranking de fragmentos en búlgaro.
- Agrupamiento (clustering) y deduplicación de textos en búlgaro.
- Detección de duplicados y near-duplicates en corpus búlgaros.
- No soporta generación de texto, tool calling, agentes ni razonamiento multi-paso: es un encoder, no un modelo generativo.
- Capacidades multilingües limitadas: solo búlgaro de forma fiable según el autor.
- No dispone de modo thinking, visión ni audio.

## Casos de uso

- Búsqueda semántica en búlgaro: indexar un corpus de documentos búlgaros con `encode_document` y consultar con `encode_query` para recuperar los fragmentos más relevantes; el modelo es adecuado porque su vocabulario está optimizado para ese idioma y el tamaño reducido abarata el indexado.
- RAG (retrieval-augmented generation) sobre fuentes búlgaras: usar el modelo como recuperador en un pipeline RAG donde el generador sea un LLM aparte; su licencia MIT y su baja huella de memoria facilitan el despliegue junto al generador.
- Deduplicación de datasets en búlgaro: calcular embeddings de un corpus y agrupar por similitud coseno para eliminar documentos repetidos antes del entrenamiento.
- Clasificación y clustering de tickets de soporte en búlgaro: agrupar consultas de usuarios por temática sin necesidad de etiquetas, aprovechando la representación semántica densa.
- Motor de recomendación de contenido: comparar embeddings de artículos o productos búlgaros para sugerir elementos similares a partir de un ítem de referencia.
- Moderación y filtrado semántico: comparar mensajes entrantes contra una lista de patrones embebidos para detectar contenido similar en búlgaro.
- Evaluación de similitud entre pares de frases: usar `model.similarity` para puntuar pares en tareas de paráfrasis o control de calidad de traducciones hacia búlgaro.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El autor no incluye métricas de MTEB ni comparaciones numéricas con el modelo original; solo afirma que el modelo recortado "debería comportarse de forma similar al original" en búlgaro.

## Requisitos de hardware

- VRAM estimada para inferencia en FP32: en torno a 1,3 GB (320 M parámetros × 4 bytes), más overhead de activaciones y tokenizador.
- VRAM estimada en FP16/BF16: aproximadamente 0,65 GB de pesos.
- Cabe holgadamente en cualquier GPU consumer: RTX 3060, RTX 4060, RTX 4090, e incluso en CPU para lotes pequeños.
- GPU recomendadas para alto throughput: A100, H100 o L4 para servir con lotes grandes; para uso interactivo basta una GPU de gama media.
- Opciones de despliegue: `sentence-transformers` (referencia del autor), Text Embeddings Inference (TEI, etiqueta `text-embeddings-inference` presente en el Hub), y cualquier runtime compatible con safetensors (Optimum, ONNX Runtime). No se documenta soporte GGUF ni Ollama.
- Latencia y throughput: no disponibles en la información proporcionada. El recorte del 42,73 % de parámetros y del 93,44 % del vocabulario debería reducir el coste de la capa de embeddings de entrada frente al original, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Vocabulario | Idiomas | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| alphaedge-ai/multilingual-e5-large-instruct-bul-16384 | 320.665.600 | 16.384 | búlgaro | no disponible | MIT | Hugging Face (24 descargas) |
| intfloat/multilingual-e5-large-instruct | 559.890.432 | 250.037 | multilingüe (~100 idiomas) | 512 tokens (modelo base E5) | MIT | Hugging Face (modelo base, ampliamente usado) |
| intfloat/multilingual-e5-large | 559.890.432 | 250.037 | multilingüe | 512 tokens | MIT | Hugging Face |
| BAAI/bge-m3 | ~568 M | ~250 K | multilingüe | 8.192 tokens | MIT | Hugging Face |

El modelo aquí descrito es la opción más ligera de la comparativa y la única especializada en búlgaro, pero también la de menor cobertura idiomática y menor contexto documentado. Frente al modelo base, sacrifica multilingüismo y un 42,73 % de parámetros a cambio de un despliegue más barato en búlgaro. Frente a `bge-m3`, pierde la ventana de contexto larga (8.192 tokens) y el soporte multilingüe amplio.

## Limitaciones y advertencias

- Cobertura idiomática restringida: el autor advierte que el modelo puede no funcionar bien en idiomas distintos del búlgaro, ya que se eliminaron del vocabulario los tokens no habituales en `bg`.
- Sin métricas publicadas: no hay benchmarks que confirmen que el rendimiento en búlgaro se mantiene respecto al original; la afirmación del autor es una expectativa, no un resultado medido.
- Riesgo de degradación en dominios especializados: si el corpus de minería (200.000 textos de FineWeb-2) no cubre terminología técnica, médica o jurídica, esos tokens pueden haber sido eliminados y los textos correspondientes tokenizarse de forma subóptima.
- Licencia MIT: permite uso comercial sin restricciones, pero conviene conservar la atribución al modelo base y a la técnica de trimming según las citas del autor.
- Ecosistema mínimo: 24 descargas y 0 likes; no hay validación comunitaria ni issues que permitan evaluar su robustez en producción.
- No es un modelo generativo: no debe usarse para chat, razonamiento ni generación de código; su único propósito es producir embeddings.
- Sin información sobre cuantizaciones ni formatos GGUF: el despliegue en CPU vía llama.cpp no está soportado de forma documentada.
- El sufijo `16384` del nombre hace referencia al tamaño del vocabulario, no a la longitud de contexto; no debe interpretarse como ventana de 16.384 tokens.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/alphaedge-ai/multilingual-e5-large-instruct-bul-16384
- Modelo base: https://huggingface.co/intfloat/multilingual-e5-large-instruct
- Dataset de minería: https://huggingface.co/datasets/lbourdois/fineweb-2-trimming
- Blog sobre trimming: https://huggingface.co/blog/lbourdois/introduction-to-trimming
- Paper Multilingual E5: https://arxiv.org/abs/2402.05672
