# kjarni-ai/all-mpnet-base-v2

## Resumen

`kjarni-ai/all-mpnet-base-v2` es un reempaquetado del modelo de embeddings de frases `sentence-transformers/all-mpnet-base-v2`, publicado por el equipo de Kjarni para su uso dentro de la librería nativa homónima. No introduce ningún cambio en los pesos: los ficheros safetensors, la configuración y el tokenizador son idénticos byte a byte a los del modelo original en la revisión `e8c3b32edf5434bc2275fc9bab85f82640a19130`. La única diferencia es que se eliminan las copias en formato PyTorch, ONNX y OpenVINO, y se sustituye la model card por una específica de Kjarni.

El modelo resuelve el problema de generar embeddings de texto para búsqueda semántica y similitud de frases sin necesidad de un entorno Python, PyTorch, ONNX Runtime ni un servidor dedicado. Kjarni ofrece bindings nativos en Rust, Python, C#, C++ (C++23) y Go, de modo que el mismo modelo puede ejecutarse embebido en aplicaciones de escritorio, servicios o pipelines sin dependencias pesadas. Con 109.486.978 parámetros y un tamaño de repositorio de 0,4 GB, es un modelo compacto orientado a despliegue local.

Es relevante ahora porque cubre un nicho concreto: equipos que quieren búsqueda semántica offline con una API nativa y sin arrastrar el stack de PyTorch. El modelo mapea texto en inglés a vectores de 768 dimensiones y acepta hasta 384 tokens de entrada. La licencia Apache 2.0 y la ausencia de dependencias de runtime lo hacen atractivo para integraciones en producción.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | MPNet (transformer encoder), fine-tuned para sentence embeddings |
| Parámetros totales | 109.486.978 |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | 384 tokens |
| Tipos de cuantización | no disponible (el repo solo incluye safetensors; no se documentan variantes GGUF/ONNX/OpenVINO en este reempaquetado) |
| Idiomas soportados | inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un MPNet de 110 millones de parámetros, es decir, un transformer encoder con atención completa y enmascaramiento permutado, entrenado originalmente por el equipo de sentence-transformers. La model card de este reempaquetado remite a la model card original para los detalles de entrenamiento, y solo confirma que fue fine-tuned sobre más de mil millones de pares de frases. No se proporcionan en la información disponible el desglose del dataset, el número exacto de tokens ni si hubo etapas de RLHF o DPO; esos datos deben consultarse en la ficha original de `sentence-transformers/all-mpnet-base-v2`.

No hay innovaciones técnicas propias en este reempaquetado: la contribución de Kjarni es de empaquetado y distribución, no de arquitectura ni de entrenamiento. El modelo produce embeddings normalizados de 768 dimensiones, adecuados para similitud coseno y para construir índices de búsqueda. La ventana de 384 tokens limita la longitud de los fragmentos que se pueden vectorizar de una vez, lo que obliga a trocear documentos largos antes de indexarlos.

## Capacidades

- Generación de embeddings de frases en inglés con 768 dimensiones, normalizados para similitud coseno.
- Similitud semántica entre consultas y textos, con puntuaciones interpretables (en los ejemplos de la model card, 0,603 y 0,625 para textos relevantes frente a 0,143 para un texto no relacionado).
- Búsqueda semántica mediante los componentes `Indexer` y `Searcher` de Kjarni, que construyen un índice a partir de una carpeta de documentos con búsqueda por palabra clave, por significado e híbrida.
- Ejecución local sin Python, PyTorch, ONNX Runtime ni servidor, a través de bindings nativos en Rust, Python, C#, C++23 y Go.
- Uso desde línea de comandos mediante el subcomando `similarity` (requiere Kjarni 0.8.8 o superior; la versión 0.8.7 rechaza este modelo en CLI, aunque las librerías sí lo ejecutan).
- No soporta tool calling, function calling, agentes, razonamiento multi-paso, visión, audio ni modo de pensamiento: es exclusivamente un modelo de embeddings.

## Casos de uso

- Búsqueda semántica en documentación técnica: se indexan los fragmentos de una base de conocimiento con `Indexer` y se recuperan los más relevantes para una consulta en lenguaje natural mediante similitud coseno sobre los vectores de 768 dimensiones.
- Motor de preguntas frecuentes en aplicaciones de escritorio: el modelo se embebe con los bindings de C# o C++ y responde comparando la pregunta del usuario contra una lista de respuestas canónicas, sin conexión a red.
- Deduplicación y agrupación de tickets de soporte: se vectorizan los asuntos y cuerpos de los tickets y se agrupan por similitud para detectar incidencias repetidas, aprovechando que el modelo distingue claramente textos no relacionados (0,143 en el ejemplo de la model card).
- Filtrado de contenido y moderación semántica: se comparan mensajes entrantes contra una lista de patrones conocidos y se marca como sospechoso lo que supere un umbral de similitud, con la ventaja de ejecutarse localmente sin enviar datos a terceros.
- Recomendación de artículos o productos: se generan embeddings de catálogo y de historial de usuario y se ordenan candidatos por similitud, integrándolo en un servicio Rust o Go sin dependencias de Python.
- Búsqueda híbrida en pipelines de CI/CD de documentación: se combina coincidencia de palabras clave con similitud semántica para validar que los cambios en la documentación mantienen la recuperabilidad de las consultas frecuentes.
- Enrutamiento de consultas en asistentes: se clasifica la intención del usuario comparando su mensaje contra ejemplos etiquetados de cada categoría, con latencia baja al ser un modelo de 110 millones de parámetros.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card de este reempaquetado remite explícitamente a la ficha original de `sentence-transformers/all-mpnet-base-v2` para benchmarks y datos de entrenamiento, y no reproduce cifras propias.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo pesa aproximadamente 440 MB en safetensors; en FP32 ocupa alrededor de 0,44 GB de pesos, y en FP16 unos 0,22 GB. Con overhead de activaciones y tokenizador, un presupuesto de 1-2 GB de memoria es suficiente.
- GPU recomendadas: cualquier GPU con al menos 2 GB de memoria libre sirve; para lotes grandes se recomiendan A100, H100 o RTX 4090, aunque el modelo es lo bastante pequeño para no necesitarlas.
- Cabe en GPU de consumo: sí, en cualquier GPU consumer moderna (RTX 3060 en adelante) e incluso en CPU, que es el modo de despliegue natural de Kjarni al no requerir runtime de PyTorch.
- Opciones de despliegue: la librería Kjarni con bindings en Rust, Python, C#, C++23 y Go; la CLI `kjarni similarity`; los componentes `Indexer` y `Searcher` para índices de documentos. No se documentan en esta información integraciones con vLLM, llama.cpp, Ollama o TGI, que además no aplican a un modelo de embeddings de este tipo.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Dimensiones | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| kjarni-ai/all-mpnet-base-v2 | 109,5 M | 384 tokens | 768 | Apache 2.0 | Hugging Face, vía Kjarni |
| sentence-transformers/all-mpnet-base-v2 | 109,5 M | 384 tokens | 768 | Apache 2.0 | Hugging Face (original) |
| sentence-transformers/all-MiniLM-L6-v2 | 22,7 M | 256 tokens | 384 | Apache 2.0 | Hugging Face |

La comparación con `all-MiniLM-L6-v2` es la que la propia model card establece: all-mpnet-base-v2 es más preciso que MiniLM-L6-v2 a aproximadamente cinco veces el coste computacional. Frente al original de sentence-transformers, este reempaquetado es funcionalmente idéntico en pesos, pero se distribuye sin las copias PyTorch, ONNX y OpenVINO y con una API nativa de Kjarni en lugar del stack de sentence-transformers.

## Limitaciones y advertencias

- Solo soporta inglés; no se ha entrenado ni evaluado para otros idiomas.
- Ventana de contexto de 384 tokens: los documentos largos deben trocearse, lo que puede perder contexto entre fragmentos.
- Es un modelo de embeddings, no generativo: no produce texto, no razona y no soporta tool calling ni agentes.
- Riesgo de similitud espuria en textos cortos o ambiguos; los umbrales deben calibrarse por dominio.
- No se han publicado benchmarks en esta información; el rendimiento debe validarse en el caso de uso concreto antes de producción.
- El reempaquetado no está afiliado ni respaldado por el equipo de sentence-transformers, según indica la propia model card.
- La CLI requiere Kjarni 0.8.8 o superior; versiones anteriores (0.8.7) rechazan el modelo en línea de comandos.
- Licencia Apache 2.0, que permite uso comercial, pero conviene conservar los avisos de atribución correspondientes.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/kjarni-ai/all-mpnet-base-v2
- Modelo original: https://huggingface.co/sentence-transformers/all-mpnet-base-v2
- Documentación de Kjarni: https://kjarni.ai
- Instalación de Kjarni (Linux/macOS): https://kjarni.ai/install.sh
- Instalación de Kjarni (Windows): https://kjarni.ai/install.ps1
- Repositorio Go: https://github.com/kjarni-ai/kjarni-go
