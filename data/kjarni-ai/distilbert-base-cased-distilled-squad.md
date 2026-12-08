# kjarni-ai/distilbert-base-cased-distilled-squad

## Resumen

`kjarni-ai/distilbert-base-cased-distilled-squad` es un reempaquetado del modelo original de Hugging Face `distilbert/distilbert-base-cased-distilled-squad`, publicado por kjarni-ai para su uso dentro de la librería nativa Kjarni. No introduce ningún cambio en los pesos: los ficheros safetensors, la configuración y el tokenizer son idénticos byte a byte a los del modelo original en la revisión `564e9b582944a57a3e586bbb98fd6f0a4118db7f`. El repositorio elimina las copias en PyTorch, ONNX y OpenVINO y sustituye la model card original.

El modelo subyacente es DistilBERT, un transformer de 66 millones de parámetros (65.192.450 según safetensors) destilado a partir de BERT-base y afinado por Hugging Face para question answering sobre SQuAD. Kjarni lo expone como generador de embeddings de 768 dimensiones mediante mean pooling de los estados ocultos, con una ventana máxima de 512 tokens y un tamaño de descarga de unos 260 MB.

Es relevante por su perfil de despliegue: permite obtener embeddings de texto desde una librería nativa (Rust con bindings para Python, C#, C++, Go y CLI) sin runtime de Python, sin PyTorch, sin ONNX Runtime y sin servidor. Ahora bien, el propio autor advierte que este modelo no fue entrenado como sentence embedder y que, para búsqueda semántica, conviene usar `all-MiniLM-L6-v2` o `all-mpnet-base-v2`, también reempaquetados en el mismo espacio de nombres.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder tipo DistilBERT (destilación de BERT-base, 6 capas) |
| Parametros totales | 65.192.450 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 512 tokens |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en (inglés) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (se excluyen PyTorch, ONNX y OpenVINO) |

## Arquitectura y entrenamiento

DistilBERT es un transformer encoder de 6 capas y 66 millones de parámetros obtenido por destilación de conocimiento desde BERT-base, lo que reduce el tamaño aproximadamente un 40 % manteniendo en torno al 97 % del rendimiento de BERT en las tareas evaluadas por sus autores. La versión `distilled-squad` fue afinada por Hugging Face para question answering extractivo sobre el dataset SQuAD, es decir, para localizar el fragmento de respuesta dentro de un contexto dado, no para producir representaciones de frase.

Kjarni no reentrena ni modifica el modelo: usa los estados ocultos con mean pooling para generar vectores de 768 dimensiones normalizados. Esta decisión de diseño explica el comportamiento descrito en la propia model card: al comparar una consulta con tres textos, el texto no relacionado ("What time does the shop open on Saturdays?") obtiene 0.863 frente a 0.880 del texto correcto, una separación muy escasa que refleja que el espacio de embeddings no está optimizado para similitud semántica. No se dispone de información sobre datos adicionales de entrenamiento, RLHF, DPO ni innovaciones técnicas propias más allá de la destilación original.

## Capacidades

- Generación de embeddings de texto de 768 dimensiones mediante mean pooling de los estados ocultos.
- Cálculo de similitud semántica entre pares de textos (coseno sobre vectores normalizados).
- Construcción de índices de búsqueda con los componentes `Indexer` y `Searcher` de Kjarni, con modos keyword, meaning e híbrido.
- Ejecución totalmente offline y local, sin servidor ni runtime de Python.
- API nativa en Rust, con bindings para Python, C#, C++, Go y línea de comandos.
- Capacidad heredada de question answering extractivo (el modelo base fue afinado para SQuAD), aunque Kjarni no la expone como pipeline.
- Sin soporte de tool calling, agentes, visión, audio ni modo de razonamiento.
- Multilingüismo limitado al inglés.

## Casos de uso

- Búsqueda semántica sobre documentación interna en inglés: indexar un corpus con `Indexer` y recuperar fragmentos por similitud; adecuado por su tamaño reducido y ejecución offline, aunque conviene validar la calidad de ranking por la debilidad del espacio de embeddings.
- Deduplicación y agrupación de textos cortos: comparar pares de frases para detectar duplicados en pipelines de ingesta, aprovechando los 512 tokens de contexto y la velocidad de un modelo de 66 M de parámetros.
- Clasificación por similitud a prototipos: asignar etiquetas comparando cada texto con frases de referencia, útil en entornos sin GPU y con requisitos de privacidad.
- Búsqueda híbrida keyword + semántica en aplicaciones de escritorio: el modo híbrido de Kjarni compensa las limitaciones del embedding puro combinándolo con coincidencia léxica.
- Despliegue embebido en aplicaciones nativas: integrar el modelo en binarios Rust, C++ o C# sin dependencias de Python, por ejemplo en herramientas de escritorio o plugins.
- Filtrado previo en pipelines RAG: usar el modelo como primera etapa de recuperación barata antes de un reranker más costoso, dado su bajo consumo de recursos.
- Prototipado rápido de sistemas de recomendación de contenido textual: calcular similitudes entre artículos o descripciones con la CLI o el binding de Python.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

La model card únicamente incluye un ejemplo cualitativo de similitud coseno (0.880, 0.784 y 0.863 para los tres textos del ejemplo), que el propio autor presenta como evidencia de que el modelo no es adecuado como sentence embedder.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en FP32 (65 M de parámetros, ~260 MB de pesos); cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: no requiere GPU; puede ejecutarse en CPU. Cualquier GPU consumer (GTX 1050 en adelante, RTX 3060, RTX 4090) es más que suficiente.
- Cabe en GPU consumer: sí, en todas las generaciones recientes.
- Opciones de despliegue: librería Kjarni (Rust, Python, C#, C++, Go, CLI). No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, ya que no es un modelo generativo.
- Latencia y throughput estimados: no disponible en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Dimensiones | Licencia | Uso previsto |
|---|---|---|---|---|---|
| kjarni-ai/distilbert-base-cased-distilled-squad | 65,2 M | 512 tokens | 768 | apache-2.0 | Embeddings vía mean pooling (no entrenado para ello) |
| kjarni-ai/all-MiniLM-L6-v2 | no disponible | no disponible | no disponible | no disponible | Sentence embeddings para búsqueda |
| kjarni-ai/all-mpnet-base-v2 | no disponible | no disponible | no disponible | no disponible | Sentence embeddings para búsqueda |
| distilbert/distilbert-base-cased-distilled-squad (original) | 66 M | 512 tokens | 768 | apache-2.0 | Question answering extractivo |

El propio autor recomienda `all-MiniLM-L6-v2` o `all-mpnet-base-v2` para tareas de búsqueda semántica, ya que están entrenados específicamente como sentence embedders. Los datos concretos de esos dos modelos no están disponibles en la información proporcionada.

## Limitaciones y advertencias

- No fue entrenado como sentence embedder: el espacio de embeddings no separa bien textos semánticamente distintos, como demuestra el ejemplo de la model card (0.863 para un texto no relacionado frente a 0.880 para el correcto).
- Uso de mean pooling sobre un modelo de question answering: los vectores resultantes no están calibrados para similitud coseno.
- Solo inglés: no hay soporte multilingüe.
- Ventana de contexto limitada a 512 tokens; los textos más largos deben truncarse o fragmentarse.
- Riesgo de alucinación no aplicable directamente al no ser generativo, pero sí riesgo de falsos positivos en recuperación por la baja discriminación del embedding.
- Sesgos: no se documentan sesgos específicos en la información disponible, aunque hereda los del corpus de preentrenamiento de BERT.
- Licencia apache-2.0, permisiva para uso comercial, sin restricciones adicionales conocidas.
- Dependencia de la librería Kjarni: el modelo se distribuye para ese ecosistema y no se garantiza su uso directo con otras herramientas sin convertir los pesos.
- El repositorio tiene 117 descargas y 0 likes en el momento de la consulta, lo que indica una adopción muy limitada y poca validación comunitaria.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/kjarni-ai/distilbert-base-cased-distilled-squad
- Modelo original: https://huggingface.co/distilbert/distilbert-base-cased-distilled-squad
- Documentación de Kjarni: https://kjarni.ai
- Repositorio de Kjarni: https://github.com/kjarni-ai/kjarni
- Releases de Kjarni: https://github.com/kjarni-ai/kjarni/releases/latest
- Binding de Go: https://github.com/kjarni-ai/kjarni-go
- Alternativa recomendada all-MiniLM-L6-v2: https://huggingface.co/kjarni-ai/all-MiniLM-L6-v2
- Alternativa recomendada all-mpnet-base-v2: https://huggingface.co/kjarni-ai/all-mpnet-base-v2
