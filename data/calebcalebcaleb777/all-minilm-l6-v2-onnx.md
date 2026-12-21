# Calebcalebcaleb777/all-MiniLM-L6-v2-onnx

## Resumen

`Calebcalebcaleb777/all-MiniLM-L6-v2-onnx` es una réplica en formato ONNX del conocido modelo de embeddings de frases `sentence-transformers/all-MiniLM-L6-v2`, subida por el usuario Caleb Caleb. Se trata de un modelo BERT miniaturizado (MiniLM) orientado a la extracción de características y a la similitud semántica entre frases, con una dimensión de embedding de 384 y una longitud máxima de secuencia de 256 tokens.

El repositorio empaqueta en un único archivo ONNX los módulos de Transformer, Pooling y Normalize, lo que simplifica el despliegue en entornos de inferencia ligeros sin necesidad de cargar el pipeline completo de sentence-transformers. El tamaño del repositorio es de aproximadamente 0,1 GB (el archivo ONNX ocupa unos 0,08 GB), lo que lo hace adecuado para ejecución en CPU y dispositivos con recursos limitados.

Su relevancia radica en que all-MiniLM-L6-v2 es uno de los modelos de embeddings más utilizados en la comunidad para búsqueda semántica, RAG y sistemas de recomendación por similitud, y esta versión ONNX facilita su integración en pipelines de producción mediante librerías como `light-embed` o servidores compatibles con text-embeddings-inference. La ficha se basa únicamente en la información pública del repositorio, que es escasa en cuanto a procedencia, licencia e idiomas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BERT miniaturizado (MiniLM) con modulos Transformer, Pooling y Normalize en un unico ONNX |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 256 tokens |
| Tipos de cuantizacion | no disponible (el repo contiene un ONNX de ~0,08 GB, sin detallar precision) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | ONNX |

## Arquitectura y entrenamiento

El modelo es una versión ONNX del original `sentence-transformers/all-MiniLM-L6-v2`, que emplea una arquitectura Transformer tipo BERT destilada y comprimida mediante MiniLM. El ONNX incorpora de forma conjunta las etapas de Transformer, Pooling (agregación de tokens en un vector de frase) y Normalize (normalización L2 del embedding resultante), de modo que la salida es directamente un vector de 384 dimensiones listo para calcular similitud coseno.

No se dispone de información en el repositorio sobre el número de tokens de entrenamiento, la composición del dataset, ni si se aplicaron técnicas de RLHF o DPO. Tampoco se documentan innovaciones técnicas adicionales más allá del propio port a ONNX. La información heredada del modelo original (destilación de un modelo BERT grande, entrenamiento con pares de frases para similitud semántica) no figura explícitamente en esta ficha porque el repositorio no la detalla.

## Capacidades

- Generación de embeddings de texto de 384 dimensiones para frases y párrafos cortos.
- Cálculo de similitud semántica entre frases (pipeline `sentence-similarity`).
- Extracción de características (`feature-extraction`) para tareas descendentes como clasificación o clustering.
- Normalización L2 integrada en el grafo ONNX, lo que permite usar directamente similitud coseno.
- Compatible con `light-embed` para inferencia ligera en Python.
- Compatible con servidores de text-embeddings-inference y endpoints compatibles.
- No soporta tool calling, agentes, razonamiento multi-paso ni generación de texto: es un modelo exclusivamente de embeddings.
- No se documentan capacidades multilingües ni modos especiales (thinking, visión, audio).

## Casos de uso

- Búsqueda semántica en bases de conocimiento: el modelo convierte consultas y documentos en vectores de 384 dimensiones que se indexan en un motor vectorial (FAISS, Qdrant, pgvector) para recuperar los fragmentos más relevantes por similitud coseno. Es adecuado por su tamaño reducido y su contexto de 256 tokens, suficiente para pasajes cortos.
- RAG (retrieval-augmented generation): se usa como modelo de embeddings del recuperador en pipelines de generación aumentada, emparejado con un LLM generador. Su formato ONNX permite desplegarlo en el mismo entorno de inferencia sin dependencias pesadas.
- Deduplicación y clustering de textos: agrupando embeddings de titulares, reseñas o tickets de soporte mediante k-means o DBSCAN para detectar duplicados y temas recurrentes.
- Clasificación de texto zero-shot mediante similitud: comparando el embedding de un documento con los embeddings de etiquetas descriptivas para asignar categorías sin entrenamiento adicional.
- Sistemas de recomendación por contenido: calculando la similitud entre la descripción de un ítem y el perfil textual del usuario para ordenar candidatos.
- Filtrado de moderación o spam: comparando mensajes entrantes con embeddings de ejemplos etiquetados como spam o abuso para una primera criba rápida en CPU.
- Búsqueda en catálogos de preguntas frecuentes: indexar preguntas y respuestas y recuperar la más cercana a la consulta del usuario en un chatbot de atención al cliente.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB; el archivo ONNX ocupa unos 0,08 GB, por lo que cabe holgadamente en cualquier GPU consumer e incluso en CPU.
- GPU recomendadas: cualquier GPU con al menos 1 GB de memoria (GTX 1050, RTX 3060, RTX 4090, A100, H100); el modelo no aprovecha GPUs de gama alta por su tamaño.
- Cabe en GPU consumer: sí, en todas las GPU consumer actuales y en dispositivos de borde (Raspberry Pi, Jetson Nano) en modo CPU.
- Opciones de despliegue: `light-embed`, ONNX Runtime, servidores de text-embeddings-inference, endpoints compatibles; también puede integrarse en pipelines de sentence-transformers si se dispone del modelo original.
- Latencia y throughput estimados: no disponible en la información proporcionada; por el tamaño del modelo se espera latencia de milisegundos en CPU y sub-milisegundo en GPU, pero no hay cifras publicadas en el repositorio.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Dimension embedding | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Calebcalebcaleb777/all-MiniLM-L6-v2-onnx | no disponible | 256 tokens | 384 | no disponible | ONNX, repo de 0,1 GB |
| sentence-transformers/all-MiniLM-L6-v2 | ~22,7 M (modelo original) | 256 tokens | 384 | Apache 2.0 (modelo original) | PyTorch/safetensors en Hugging Face |
| onnx-models/all-MiniLM-L6-v2-onnx | ~22,7 M (modelo original) | 256 tokens | 384 | no disponible en este repo | ONNX en Hugging Face |
| sentence-transformers/all-MiniLM-L12-v2 | ~33,4 M (modelo original) | 256 tokens | 384 | Apache 2.0 (modelo original) | PyTorch/safetensors en Hugging Face |

La comparativa se limita a variantes del mismo modelo base, ya que el repositorio no documenta métricas propias que permitan comparar rendimiento frente a alternativas de otros autores. Los datos de parámetros y licencia de los modelos originales provienen de la información pública de sentence-transformers y no del repositorio analizado.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en el repositorio; al derivar de all-MiniLM-L6-v2, hereda los sesgos del modelo original, pero no hay evidencia explícita en esta ficha.
- Riesgo de alucinación: no aplica directamente porque el modelo no genera texto, solo embeddings; sin embargo, los resultados de similitud pueden ser engañosos en dominios muy especializados.
- Limitación de contexto: 256 tokens; textos más largos se truncan, lo que puede degradar la calidad del embedding en documentos extensos.
- Idiomas: no disponibles; el modelo original está entrenado principalmente en inglés, pero el repositorio no lo declara.
- Licencia: no disponible en el repositorio; antes de uso comercial conviene verificar la licencia del modelo original (Apache 2.0 en sentence-transformers) y la del port ONNX.
- Caveat de producción: el repositorio tiene 0 descargas y 0 likes, y fue creado y actualizado en la misma fecha (2026-12-21), lo que sugiere un artefacto reciente sin validación comunitaria. Se recomienda contrastar el ONNX con el modelo original antes de desplegarlo.
- No se documenta la precisión numérica del ONNX (fp32, fp16 o int8), lo que afecta a la reproducibilidad de los embeddings.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Calebcalebcaleb777/all-MiniLM-L6-v2-onnx
- Modelo original: https://huggingface.co/sentence-transformers/all-MiniLM-L6-v2
- Librería light-embed: https://pypi.org/project/light-embed/
- Repositorio de referencia onnx-models: https://huggingface.co/onnx-models/all-MiniLM-L6-v2-onnx
