# kjarni-ai/all-MiniLM-L6-v2

## Resumen

`kjarni-ai/all-MiniLM-L6-v2` es una réplica sin modificaciones del modelo `sentence-transformers/all-MiniLM-L6-v2`, publicada por kjarni-ai para su uso con la librería nativa Kjarni. Se trata de un modelo de embeddings de frases y párrafos cortos en inglés, con 22,7 millones de parámetros y una dimensión de salida de 384, que convierte texto en vectores normalizados para tareas de búsqueda semántica, similitud y recuperación.

El modelo resuelve el problema de generar representaciones densas de texto sin depender de un entorno Python, PyTorch, ONNX Runtime ni un servidor dedicado. Los pesos safetensors, la configuración y el tokenizador son idénticos byte a byte a los del modelo original en la revisión `1110a243fdf4706b3f48f1d95db1a4f5529b4d41`, pero el repositorio omite las copias PyTorch, ONNX y OpenVINO y sustituye la model card por una guía de uso en Kjarni.

Es relevante porque permite desplegar búsqueda semántica y sistemas de recuperación en entornos sin runtime Python, con un modelo de unos 90 MB que se descarga en el primer uso y se ejecuta en local mediante bindings en Python, Rust, C#, C++ y Go. La licencia Apache 2.0 y el tamaño reducido lo hacen adecuado para aplicaciones embebidas y despliegues offline.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BERT / MiniLM (transformer encoder) |
| Parametros totales | 22.713.728 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 256 tokens (entradas más largas se truncan) |
| Tipos de cuantizacion | no disponible (solo pesos safetensors en el repo) |
| Idiomas soportados | inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |
| Dimension de embedding | 384 |
| Tamano del repositorio | 0,1 GB (modelo de unos 90 MB) |
| Libreria | kjarni |
| Pipeline | sentence-similarity |

## Arquitectura y entrenamiento

El modelo es un transformer encoder de tipo MiniLM con 22 millones de parámetros, derivado de la familia BERT y afinado por el equipo de sentence-transformers sobre más de mil millones de pares de frases. Produce embeddings normalizados de 384 dimensiones para frases y párrafos cortos en inglés, con un límite de 256 tokens por entrada.

Esta publicación no introduce cambios en el modelo: los pesos safetensors, la configuración y el tokenizador son byte a byte los mismos que los del modelo original `sentence-transformers/all-MiniLM-L6-v2` en la revisión `1110a243fdf4706b3f48f1d95db1a4f5529b4d41`. La única diferencia respecto al repositorio original es que se eliminan las copias de pesos en PyTorch, ONNX y OpenVINO y se reemplaza la model card. No se dispone de información adicional sobre la composición exacta del dataset de entrenamiento ni sobre técnicas de alineación como RLHF o DPO en la información proporcionada; el autor remite a la model card original para esos detalles.

## Capacidades

- Generación de embeddings de frases y párrafos cortos en inglés con vectores normalizados de 384 dimensiones.
- Cálculo de similitud semántica entre textos mediante distancia coseno.
- Búsqueda semántica y recuperación de información sobre índices vectoriales.
- Búsqueda híbrida (palabra clave, significado y combinación de ambas) a través de los componentes `Indexer` y `Searcher` de Kjarni.
- Ejecución local sin Python, PyTorch, ONNX Runtime ni servidor, mediante bindings nativos en Python, Rust, C#, C++23 y Go.
- No es un modelo generativo: no soporta tool calling, function calling, razonamiento multi-paso ni modo thinking.
- No dispone de capacidades de visión, audio ni multilingües más allá del inglés.

## Casos de uso

- Búsqueda semántica en documentación técnica: el modelo indexa fragmentos de documentación y permite recuperar los pasajes más relevantes para una consulta en lenguaje natural, gracias a sus embeddings de 384 dimensiones y a la búsqueda híbrida de Kjarni.
- Atención al cliente basada en FAQ: se indexan las respuestas del centro de ayuda y se recupera la más similar a la pregunta del usuario; el ejemplo de la model card muestra una similitud de 0,735 para la respuesta correcta frente a 0,060 para una pregunta no relacionada.
- Deduplicación y agrupación de textos: al comparar embeddings normalizados se detectan documentos o tickets duplicados o semánticamente cercanos en un corpus en inglés.
- Clasificación zero-shot por similitud: se comparan las representaciones de un texto con las de etiquetas descriptivas para asignar categorías sin entrenamiento adicional.
- Recuperación aumentada (RAG) en aplicaciones embebidas: el modelo actúa como codificador de consultas y documentos en pipelines RAG que deben ejecutarse offline o en dispositivos sin runtime Python.
- Filtrado de contenido y moderación: se compara el texto entrante con un conjunto de referencias para detectar similitud con patrones conocidos, aprovechando la latencia baja y el tamaño reducido del modelo.
- Búsqueda dentro de aplicaciones de escritorio o móviles: los bindings en C++, C#, Rust y Go permiten integrar la búsqueda semántica directamente en el binario de la aplicación sin dependencias externas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El autor remite a la model card original de `sentence-transformers/all-MiniLM-L6-v2` para consultar benchmarks y datos de evaluación.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB; el modelo ocupa unos 90 MB en pesos safetensors y el repositorio completo 0,1 GB.
- GPU recomendadas: no se especifican; por su tamaño, cualquier GPU consumer es suficiente y también puede ejecutarse en CPU.
- Cabe en cualquier GPU consumer (por ejemplo, RTX 3060, RTX 4090) y en equipos sin GPU.
- Opciones de despliegue: librería nativa Kjarni con bindings en Python, Rust, C#, C++23 y Go; no se mencionan vLLM, llama.cpp, Ollama ni TGI en la información disponible.
- Latencia y throughput estimados: no disponibles. El ejemplo de la model card muestra similitudes calculadas en línea de comandos sin tiempos reportados.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Dimension | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| kjarni-ai/all-MiniLM-L6-v2 | 22,7 M | 256 tokens | 384 | inglés | Apache 2.0 | Hugging Face, librería Kjarni |
| sentence-transformers/all-MiniLM-L6-v2 | 22,7 M | 256 tokens | 384 | inglés | Apache 2.0 | Hugging Face, sentence-transformers |
| Otros modelos de embeddings | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |

La única alternativa comparable documentada en la información proporcionada es el modelo original `sentence-transformers/all-MiniLM-L6-v2`, del que esta publicación es una copia exacta de pesos, configuración y tokenizador. La diferencia práctica está en el ecosistema de ejecución: el original se usa con sentence-transformers y PyTorch, mientras que esta versión se distribuye para la librería nativa Kjarni sin runtime Python.

## Limitaciones y advertencias

- Solo soporta inglés; no está entrenado ni validado para otros idiomas.
- La longitud máxima de entrada es de 256 tokens; los textos más largos se truncan, lo que puede degradar la calidad de los embeddings en documentos extensos.
- No es un modelo generativo: no produce texto, no razona ni ejecuta herramientas.
- Riesgo de alucinación no aplicable en el sentido generativo, pero sí existe riesgo de recuperar pasajes semánticamente similares pero incorrectos en tareas de búsqueda; se recomienda combinar con búsqueda híbrida y validación posterior.
- Sesgos conocidos: no se documentan sesgos específicos en la información disponible; al derivar de un modelo entrenado con datos web en inglés, es esperable heredar los sesgos del corpus original.
- Restricciones de licencia: Apache 2.0 permite uso comercial, modificación y redistribución con atribución y aviso de cambios.
- La publicación no está afiliada ni respaldada por el equipo de sentence-transformers; para detalles de entrenamiento, benchmarks y uso previsto hay que consultar la model card original.
- El repositorio no incluye pesos en PyTorch, ONNX ni OpenVINO, por lo que no puede cargarse directamente con sentence-transformers sin convertir o descargar el modelo original.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/kjarni-ai/all-MiniLM-L6-v2
- Modelo original: https://huggingface.co/sentence-transformers/all-MiniLM-L6-v2
- Guía de uso: https://kjarni.ai/blog/sentence-transformers-without-pytorch/
- Documentación de Kjarni: https://kjarni.ai
- Repositorio de Kjarni: https://github.com/kjarni-ai/kjarni
- Releases de Kjarni: https://github.com/kjarni-ai/kjarni/releases/latest
- Paquete Go: https://github.com/kjarni-ai/kjarni-go
