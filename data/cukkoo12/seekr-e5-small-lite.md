# Cukkoo12/seekr-e5-small-lite

## Resumen

seekr-e5-small-lite es una versión podada y cuantizada del modelo de embeddings multilingüe intfloat/multilingual-e5-small, publicada por el usuario Cukkoo12 para la aplicación local de búsqueda de archivos Seekr. El modelo conserva la arquitectura transformer original (familia E5 small) y reduce el vocabulario de 250.000 tokens a los fragmentos formados por caracteres ASCII, letras turcas y símbolos, además de todos los caracteres latinos individuales, recortando en consecuencia la tabla de embeddings. Los pesos del transformer no se modifican respecto al export int8 en ONNX del modelo original.

El resultado es un archivo de aproximadamente 57 MB frente a los 118 MB del original, con una dimensión de embedding de 384. Para turco e inglés la tokenización y, por tanto, los embeddings, son idénticos al modelo base (similitud coseno de 1,0000 según el autor en su conjunto de pruebas). Para otros idiomas el modelo sigue funcionando mediante caracteres individuales, pero la tokenización produce muchos fragmentos pequeños y la calidad cae.

Es relevante porque muestra una técnica de optimización práctica para despliegues locales: reducir el vocabulario de un modelo de embeddings multilingüe para un par de idiomas concretos sin reentrenar pesos, con una reducción de tamaño de más del 50 % y sin pérdida de calidad en los idiomas objetivo.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer tipo encoder (familia E5 small, base intfloat/multilingual-e5-small) |
| Parámetros totales | no disponible |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | int8 (export ONNX cuantizado) |
| Idiomas soportados | turco (tr), inglés (en); otros idiomas con calidad degradada |
| Licencia | MIT |
| Formato de pesos | ONNX (model.onnx) + tokenizer.json |
| Dimensión de embedding | 384 |
| Tamaño del archivo | ~57 MB (model.onnx) |
| Repositorio | ~0,1 GB |

## Arquitectura y entrenamiento

El modelo es un encoder transformer de la familia E5 small, derivado de intfloat/multilingual-e5-small. No se ha reentrenado: los pesos del transformer son los del export int8 en ONNX del original (obtenido a partir de Xenova/multilingual-e5-small) y se mantienen intactos. La única modificación es la poda del vocabulario: de los 250.000 tokens del vocabulario multilingüe se conservan los fragmentos compuestos por caracteres ASCII, letras turcas y símbolos, más todos los caracteres latinos individuales, y la tabla de embeddings se recorta en consonancia.

El proceso de creación está documentado y es reproducible mediante el script `tools/prune_e5_vocab.py` del repositorio Seekr, que regenera los archivos bit a bit desde el export int8 ONNX del modelo original. El uso es idéntico al de E5: prefijar las consultas con `query: ` y los pasajes con `passage: `, aplicar mean-pooling sobre el último estado oculto usando la máscara de atención y normalizar L2. No se dispone de información sobre datos de entrenamiento, número de tokens ni técnicas de ajuste (RLHF/DPO), ya que el modelo hereda el entrenamiento del base sin modificaciones.

## Capacidades

- Generación de embeddings de texto de 384 dimensiones para búsqueda semántica y recuperación.
- Extracción de características (pipeline feature-extraction).
- Búsqueda semántica de consultas frente a pasajes mediante los prefijos `query: ` y `passage: `.
- Soporte nativo de turco e inglés con tokenización idéntica al modelo original.
- Soporte degradado de otros idiomas mediante tokenización por caracteres individuales.
- Ejecución local en ONNX con cuantización int8, apta para entornos con recursos limitados.
- No soporta tool calling, agentes, visión, audio ni modo de razonamiento; es un modelo exclusivamente de embeddings.

## Casos de uso

- Búsqueda local de archivos en escritorio: integrar el modelo en una aplicación como Seekr para indexar documentos y recuperar fragmentos relevantes mediante similitud coseno entre embeddings de consulta y pasajes, con un archivo de ~57 MB que cabe en cualquier equipo.
- Búsqueda semántica en aplicaciones turcas o bilingües turco-inglés: al conservar la tokenización original para estos idiomas, la calidad de recuperación es equivalente a la del modelo multilingüe completo con un tamaño mucho menor.
- Indexación de documentación técnica en inglés dentro de herramientas CLI o plugins de editor, donde el coste de almacenamiento y de carga del modelo importa.
- Clasificación y agrupamiento de textos por similitud de embeddings en pipelines ligeros de procesamiento por lotes.
- Sistemas de preguntas y respuestas extractivas (RAG) en entornos sin GPU: el modelo puede ejecutarse en CPU con ONNX Runtime para generar embeddings de chunks y consultas.
- Filtrado y deduplicación de contenidos en turco e inglés comparando embeddings normalizados L2.
- Prototipado rápido de funcionalidades de recomendación de contenido basada en similitud textual.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El autor únicamente reporta una similitud coseno de 1,0000 frente al modelo original en su conjunto de pruebas para turco e inglés, lo que indica equivalencia de embeddings en esos idiomas, pero no se proporcionan métricas de tareas estándar (MTEB, MMLU u otras).

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB; el archivo ONNX int8 ocupa ~57 MB y el modelo completo cabe holgadamente en memoria de cualquier GPU consumer.
- GPU recomendadas: no requiere GPU; funciona en CPU con ONNX Runtime. Cualquier GPU consumer (por ejemplo, RTX 3060 o superior) es más que suficiente.
- Cabe en cualquier GPU consumer e incluso en dispositivos de gama baja y entornos embebidos.
- Opciones de despliegue: ONNX Runtime (principal, dado el formato), y a través de él en aplicaciones Python, Rust o C++; no se distribuyen pesos en safetensors ni GGUF, por lo que llama.cpp u Ollama no son aplicables directamente sin conversión.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Idiomas | Licencia | Formato | Tamaño |
|---|---|---|---|---|---|---|
| seekr-e5-small-lite | no disponible (base E5 small) | no disponible | tr, en (otros degradados) | MIT | ONNX int8 | ~57 MB |
| intfloat/multilingual-e5-small | no disponible | no disponible | multilingüe | MIT | safetensors/ONNX | ~118 MB (ONNX int8) |
| Xenova/multilingual-e5-small | no disponible | no disponible | multilingüe | MIT | ONNX | no disponible |

La comparativa se limita al modelo base y a su export ONNX, ya que no se dispone de datos de rendimiento frente a otros modelos de embeddings de la misma categoría. La diferencia principal es el tamaño reducido y la especialización en turco e inglés a costa de la calidad en el resto de idiomas.

## Limitaciones y advertencias

- La poda del vocabulario degrada la calidad en idiomas distintos del turco y el inglés, que se tokenizan en fragmentos de un solo carácter.
- Riesgo de alucinación no aplica directamente al ser un modelo de embeddings, pero los embeddings pueden no capturar matices en textos fuera de los idiomas soportados.
- No se dispone de información sobre sesgos del modelo base ni sobre su comportamiento en dominios especializados.
- Licencia MIT: permite uso comercial, pero el crédito del modelo corresponde a los autores originales (Wang et al., arXiv:2402.05672).
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta; no hay validación comunitaria ni mantenimiento demostrado más allá del repositorio Seekr.
- No se especifica la longitud máxima de secuencia soportada; conviene verificar la del modelo base antes de usarlo con documentos largos.
- Al ser un export int8, puede existir una pequeña pérdida de precisión numérica frente a los pesos en punto flotante, aunque el autor afirma equivalencia de embeddings en turco e inglés.

## Enlaces

- Hugging Face: https://huggingface.co/Cukkoo12/seekr-e5-small-lite
- Modelo base: https://huggingface.co/intfloat/multilingual-e5-small
- Export ONNX de partida: https://huggingface.co/Xenova/multilingual-e5-small
- Repositorio Seekr: https://github.com/Cukkoo12/seekr
- Paper de referencia: arXiv:2402.05672 (Multilingual E5 Text Embeddings: A Technical Report)
