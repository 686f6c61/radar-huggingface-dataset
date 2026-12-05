# mlx-works/Qwen4-35B-A3B-oQ2e-mtp

## Resumen

Qwen4-35B-A3B-oQ2e-mtp es una cuantización mixta del modelo Qwen4-35B-A3B, publicada por el usuario mlx-works para su ejecución en Apple Silicon mediante la librería MLX. El checkpoint original es un transformer de tipo mezcla de expertos (MoE) con 35.038B parámetros en el modelo de lenguaje y 20.480B adicionales en una tabla de embeddings N-gram, lo que eleva el total almacenado a 56.823B parámetros lógicos. La cuantización emplea la herramienta oQ (oMLX v0.8.5) con precisión mixta, logrando un promedio efectivo de 3.184 bits por peso sin contar la tabla N-gram, o 3.838 bits por peso para el checkpoint completo.

El interés de esta ficha radica en que demuestra una técnica de compresión agresiva: la mayor parte de los pesos del transformer (32.212B, un 56,7% del total) se almacena en 2 bits afín con grupo de 64, mientras que capas sensibles como las proyecciones de atención o las normas se conservan en 8 bits o BF16. El resultado es un repositorio de 27,3 GB que, en teoría, podría caber en equipos con 32 GB de memoria unificada, algo impensable para un MoE de 35B en BF16 (que rondaría los 70 GB). No obstante, la información pública disponible es muy limitada: no se especifican licencia, idiomas, contexto ni resultados de evaluación.

La relevancia actual del modelo es doble: por un lado, valida el ecosistema de cuantización para MLX en modelos MoE de gran tamaño; por otro, incorpora una cabeza MTP (multi-token prediction) de 0.859B parámetros, pensada para decodificación especulativa y generación de varios tokens por paso. Sin embargo, al tratarse de una publicación con cero descargas y cero likes, y sin model card más allá de las tablas de cuantización, debe considerarse un artefacto experimental más que un modelo listo para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (qwen4_moe) con cabeza MTP y embeddings N-gram; cuantización mixta afín |
| Parametros totales | 56.823.261.843 (56,823B) |
| Parametros activos | no disponible (el nombre sugiere ~3B activos, sin confirmar) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Afín 2-bit grupo 64, afín 4-bit grupo 64, afín 8-bit grupo 64 y 128, BF16, N-gram afín 4-bit grupo 32 |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (librería MLX) |

## Arquitectura y entrenamiento

La arquitectura subyacente es un transformer de mezcla de expertos denominado qwen4_moe, del que no se detallan en la información disponible el número de expertos, la estrategia de enrutamiento ni la dimensión oculta. El checkpoint cuantizado desglosa sus componentes en cuatro bloques: el modelo de lenguaje (35.038B parámetros lógicos, 13,086 GB), la tabla de embeddings N-gram (20.480B, 12,800 GB), la torre de visión (0.447B, 0,893 GB) y la cabeza MTP (0.859B, 0,485 GB). La presencia de una torre de visión confirma que el modelo original es multimodal, aunque no se especifican resolución de imagen, número de parches ni estrategia de fusión.

El proceso de cuantización, realizado con oQ (oMLX v0.8.5), asigna precisiones distintas según la sensibilidad de cada tensor. Los pesos del transformer se reparten en 2 bits afín con grupo de 64 (2,50 bits efectivos), 4 bits afín grupo 64 (4,50 bits), 8 bits afín grupo 64 (8,50 bits) y 8 bits afín grupo 128 (8,25 bits), con una pequeña fracción en BF16 (0,470B parámetros, 16 bits). La tabla N-gram se cuantiza a 4 bits afín con grupo de 32, lo que arroja 5,00 bits efectivos. No se dispone de información sobre el dataset de entrenamiento original, el número de tokens, ni si hubo fases de RLHF o DPO. La innovación técnica destacable es la cabeza MTP, que permite predecir varios tokens futuros y habilita decodificación especulativa, y la propia mezcla de precisiones, que busca preservar calidad en capas críticas mientras comprime agresivamente el grueso de los pesos.

## Capacidades

- Generación de texto y razonamiento: el modelo de lenguaje de 35B parámetros lógicos sostiene conversaciones multi-turno y tareas de razonamiento, aunque la cuantización a 2 bits en la mayoría de los pesos puede degradar la coherencia en cadenas largas.
- Procesamiento de visión: la torre de visión de 0.447B parámetros indica soporte de entrada de imágenes, si bien no se detallan tareas concretas (VQA, OCR, captioning).
- Decodificación especulativa: la cabeza MTP de 0.859B parámetros está diseñada para generar varios tokens por paso de decodificación, lo que puede aumentar el throughput en inferencia.
- Capacidades multilingües: no disponible.
- Tool calling y function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Modo de pensamiento explícito: no disponible.

## Casos de uso

- Prototipado local en Apple Silicon: el checkpoint de 27,3 GB puede cargarse en un Mac con 32 GB o 64 GB de memoria unificada mediante MLX, lo que permite experimentar con un MoE de 35B sin GPU dedicada. Es adecuado para desarrolladores que quieran evaluar arquitecturas MoE en hardware de consumo.
- Investigación en cuantización extrema: las tablas de distribución de bits permiten estudiar el impacto de asignar 2 bits a la mayoría de los pesos y 8 bits a capas selectivas, comparando la perplejidad frente al modelo original en BF16.
- Evaluación de decodificación especulativa: la cabeza MTP integrada sirve para medir la tasa de aceptación de tokens especulados y el speedup real en MLX, un área con poca literatura práctica en modelos MoE.
- Pruebas de pipeline multimodal: al incluir torre de visión, puede emplearse para validar flujos de imagen-texto en entornos MLX, siempre que se acepte la posible pérdida de calidad por la cuantización.
- Benchmarking de memoria y latencia: útil para medir el consumo real de un MoE cuantizado a ~3,8 bits por peso en chips M-series, comparando con alternativas GGUF en llama.cpp.
- Docencia y demostraciones: para explicar cómo funciona una cuantización mixta y qué componentes (embeddings N-gram, MTP, visión) dominan el tamaño final de un checkpoint.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria unificada estimada: el repositorio ocupa 27,3 GB, por lo que se necesita al menos 32 GB de memoria unificada en Apple Silicon para cargarlo con margen para el contexto y los buffers de inferencia. Con 24 GB no es viable.
- GPU recomendadas: Apple M-series con 32 GB o más (M1 Max, M2 Max, M2 Ultra, M3 Max, M4 Max). No está pensado para CUDA; la librería es MLX.
- ¿Cabe en GPU de consumo? En GPUs NVIDIA de consumo (RTX 4090 con 24 GB) no cabe por tamaño; requeriría dos GPUs o una cuantización aún más agresiva. En Apple Silicon de 32 GB sí cabe, con limitaciones de contexto.
- Opciones de despliegue: MLX (librería nativa), mlx-lm para generación de texto, y potencialmente conversión a GGUF para llama.cpp u Ollama, aunque no se documenta un proceso oficial de conversión.
- Latencia y throughput: no disponibles. La cabeza MTP sugiere mejoras de throughput mediante decodificación especulativa, pero no se han publicado cifras.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Cuantización | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-oQ2e-mtp | 56,823B lógicos (35,038B LM) | no disponible | Mixta 2/4/8 bits, 3,838 bits/peso | no disponible | Hugging Face (MLX) |
| Qwen4-35B-A3B (original, presumiblemente) | ~35B LM | no disponible | BF16 | no disponible | no confirmado en la información |
| Alternativas MoE de tamaño similar en MLX | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks ni de especificaciones del modelo original que permitan una comparación cuantitativa rigurosa. La comparativa se limita a parámetros y formato.

## Limitaciones y advertencias

- La cuantización a 2 bits afín en el 56,7% de los pesos lógicos es extremadamente agresiva; es esperable una degradación notable en razonamiento, matemáticas y coherencia de formato frente al modelo en BF16, aunque no se han publicado evaluaciones que lo cuantifiquen.
- La tabla de embeddings N-gram (20.480B parámetros, 11,921 GiB) representa el 36% del total y se almacena a 4 bits con grupo de 32; su impacto en la calidad de recuperación léxica no está documentado.
- No se especifica la licencia, lo que impide determinar si el uso comercial está permitido. Cualquier despliegue en producción debe tratar el modelo como no licenciado hasta confirmación del autor original.
- No se declaran idiomas soportados ni longitud de contexto; usar el modelo en aplicaciones multilingües o con contextos largos es una apuesta sin garantías.
- Riesgo de alucinación: inherente a los modelos de lenguaje, y potencialmente amplificado por la compresión de pesos y por la falta de datos sobre el entrenamiento original (RLHF, DPO).
- Sesgos conocidos: no disponibles; al no documentarse la composición del dataset, no puede evaluarse el sesgo de género, etnia o ideología.
- El repositorio tiene cero descargas y cero likes, y la model card se limita a tablas de cuantización; no hay garantía de mantenimiento, corrección de errores ni soporte del autor.
- La dependencia de MLX limita el despliegue a hardware Apple; no hay pesos GGUF ni versiones para vLLM, TGI o llama.cpp en la información disponible.
- La cabeza MTP y la torre de visión añaden complejidad de integración; no se documenta cómo invocarlas desde mlx-lm ni qué API exponen.

## Enlaces

- Hugging Face: https://huggingface.co/mlx-works/Qwen4-35B-A3B-oQ2e-mtp
- Repositorio de la herramienta de cuantización oQ (oMLX): https://github.com/jundot/omlx
