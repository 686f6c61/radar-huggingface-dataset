# allenai/olmicro-275m-base

## Resumen

Olmicro 275M Base es el modelo de menor tamaño de la familia Olmicro, una suite de cinco modelos base de lenguaje desarrollada por el Allen Institute for AI (Ai2). Todos comparten una única arquitectura híbrida que intercala capas Gated DeltaNet y capas de atención completa en una proporción 4:1, sin codificación posicional, con una dimensión de cabeza de 128 y una ventana de contexto de 65.536 tokens. El modelo tiene 275,5 millones de parámetros totales (211,3 millones no de embedding) y está pensado como banco de pruebas abierto y controlado para investigación en modelado del lenguaje.

El entrenamiento sigue una receta en tres etapas: preentrenamiento sobre Dolma 3 (423B tokens), mid-training sobre Dolma 3 Dolmino (100B tokens) y extensión de contexto largo sobre Dolma 3 Longmino (100B tokens), sumando 623B tokens en total, aproximadamente 100 veces la cantidad óptima según Chinchilla para sus parámetros no de embedding. Ai2 publica no solo los pesos finales, sino también 212 checkpoints intermedios y el estado completo de entrenamiento (optimizador y data-loader) para reproducibilidad.

Su relevancia actual reside en la combinación de apertura total, licencia Apache 2.0, documentación de la receta completa y una arquitectura híbrida eficiente en cómputo, lo que lo convierte en una referencia útil para estudiar dinámicas de entrenamiento, evaluar alternativas a la atención cuadrática y experimentar con contexto largo en hardware modesto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Híbrida transformer con capas Gated DeltaNet y atención completa en proporción 4:1, sin codificación posicional |
| Parametros totales | 275.493.760 (275,5M) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 65.536 tokens |
| Tipos de cuantizacion | No disponible en la información proporcionada; los pesos se distribuyen en safetensors (bfloat16 presumiblemente, no confirmado) |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (transformers, con `trust_remote_code=True`) |

## Arquitectura y entrenamiento

El modelo es un transformer híbrido de 10 capas: 8 capas Gated DeltaNet y 2 capas de atención completa. Tiene un tamaño oculto de 640, 8 cabezas de consulta y 8 cabezas clave-valor, y una capa feed-forward con dimensión oculta de 5.120. La dimensión de cabeza es 128 y no emplea codificación posicional explícita. La caché KV ocupa 8 KiB por token en 16 bits, un valor notablemente reducido frente a transformers convencionales de tamaño similar gracias a la mezcla con capas DeltaNet.

El entrenamiento consta de tres etapas: preentrenamiento sobre Dolma 3 (423B tokens, secuencias de 8.192), mid-training sobre Dolma 3 Dolmino (100B tokens, secuencias de 8.192) y extensión de contexto largo sobre Dolma 3 Longmino (100B tokens, secuencias de 65.536). El cómputo total de entrenamiento se estima en 7,9 × 10^20 FLOPs (6ND). No se menciona en la información disponible el uso de RLHF, DPO ni ajuste por preferencias; se trata de un modelo base sin alineamiento. La innovación técnica principal es la integración de Gated DeltaNet con atención completa, que reduce el coste de la caché KV y permite contexto largo con menor huella de memoria.

## Capacidades

- Generación de texto autoregresiva en inglés, como modelo base sin ajuste instructivo.
- Razonamiento y continuación de texto a partir de contexto largo (hasta 65.536 tokens).
- Capacidad de procesamiento de secuencias extensas gracias a la extensión de contexto entrenada explícitamente.
- Soporte de decodificación estándar en transformers con kernels rápidos mediante `flash-linear-attention`; sin esta librería se usa una ruta PyTorch más lenta.
- Integración con vLLM mediante plugins del repositorio oficial de Olmicro.
- No dispone de tool calling, function calling, agentes multi-paso ni modo thinking documentados.
- No soporta visión, audio ni otras modalidades.
- Multilingüismo limitado al inglés según la model card.

## Casos de uso

- Investigación en arquitecturas híbridas: permite estudiar el comportamiento de capas Gated DeltaNet frente a atención completa en un modelo pequeño, con checkpoints intermedios para analizar la evolución del aprendizaje.
- Experimentos de contexto largo en hardware modesto: con 65.536 tokens de ventana y 8 KiB de caché KV por token, se pueden probar tareas de recuperación en contexto largo en una sola GPU consumer.
- Reproducibilidad de recetas de entrenamiento: el estado completo (optimizador y data-loader) permite reanudar y auditar el entrenamiento, útil para trabajos de investigación sobre dinámicas de preentrenamiento.
- Generación de texto base y evaluación de modelos: sirve como línea base para comparativas de perplejidad, evaluación de sesgos y estudios de escalado.
- Fine-tuning ligero para tareas específicas de inglés: al ser un modelo base de 275M con licencia Apache 2.0, se puede ajustar para clasificación, extracción o generación controlada en dominios concretos.
- Prototipado de pipelines de inferencia: su tamaño permite validar integraciones con transformers, vLLM y kernels de `flash-linear-attention` antes de escalar a los modelos mayores de la suite.
- Educación y docencia: el conjunto de checkpoints y el código de reproducción facilitan prácticas sobre entrenamiento y evaluación de modelos de lenguaje.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card indica que, en conjunto, Olmicro es competitivo con modelos abiertos de tamaño similar usando menos cómputo de entrenamiento, y referencia una página de evaluaciones externa, pero no se incluyen cifras concretas (MMLU, HumanEval, GSM8K, etc.) en los datos proporcionados.

## Requisitos de hardware

- VRAM estimada para inferencia: los pesos en bfloat16 ocupan aproximadamente 0,55 GB; en cuantización de 8 bits, en torno a 0,28 GB, y en 4 bits, unos 0,14 GB. La caché KV añade 8 KiB por token en 16 bits, es decir, unos 512 MiB para llenar los 65.536 tokens de contexto.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM para inferencia en precisión reducida; una RTX 3060, RTX 4060 o superior es suficiente. Para contexto completo, se recomienda al menos 4-8 GB de VRAM.
- Cabe en GPU consumer: sí, en prácticamente cualquier GPU consumer moderna, incluidas GTX 1660, RTX 3050 y modelos integrados con suficiente memoria compartida.
- Opciones de despliegue: transformers (con `trust_remote_code=True` y `flash-linear-attention` para kernels rápidos), vLLM mediante los plugins de Olmicro. No se documenta soporte nativo en llama.cpp, Ollama o TGI en la información disponible.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Arquitectura | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Olmicro 275M Base | 275,5M | 65.536 | Híbrida Gated DeltaNet + atención | Apache 2.0 | Hugging Face, checkpoints intermedios |
| Olmicro 450M Base | 454,2M | 65.536 | Híbrida Gated DeltaNet + atención | Apache 2.0 | Hugging Face |
| Olmicro 810M Base | 810,4M | 65.536 | Híbrida Gated DeltaNet + atención | Apache 2.0 | Hugging Face |

No se dispone en la información proporcionada de datos de rendimiento ni de comparativas con modelos de otros autores (por ejemplo, familias de 270M-500M de otros laboratorios), por lo que la comparación se limita a los miembros de la propia suite.

## Limitaciones y advertencias

- Es un modelo base sin ajuste instructivo ni alineamiento; no está diseñado para seguir instrucciones ni para uso conversacional directo.
- Solo soporta inglés; no se ha entrenado ni evaluado en castellano ni en otros idiomas.
- Riesgo de alucinación y de generar contenido factualmente incorrecto, inherente a los modelos base.
- La model card advierte de que las evaluaciones de seguridad son una línea base y no indican que el modelo sea seguro para desplegar; se miden sesgos sociales (BBQ), rechazo de peticiones dañinas (HarmBench, StrongReject, WildJailbreak, WildGuard, Do-Anything-Now), sobre-rechazo (XSTest) y conocimiento peligroso (WMDP).
- Licencia Apache 2.0 permite uso comercial, pero al ser un modelo base sin salvaguardas, el despliegue en producción requiere evaluación y filtros adicionales.
- Requiere `trust_remote_code=True` y la librería `flash-linear-attention` para un rendimiento adecuado; sin ella, la inferencia es mucho más lenta.
- El tamaño del repositorio (116,8 GB) se debe a los 212 checkpoints intermedios; descargar solo el modelo final requiere filtrar revisiones.
- No se documentan capacidades de tool calling, agentes ni multimodalidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/allenai/olmicro-275m-base
- Paper: https://allenai.org/papers/olmicro
- Código: https://github.com/allenai/olmicro
- Colección Olmicro: https://huggingface.co/collections/allenai/olmicro-6afa148b120d5e7cae0286e1
- Checkpoints de entrenamiento: https://huggingface.co/buckets/allenai/olmicro-275m-base
- Evaluaciones: https://huggingface.co/buckets/allenai/olmicro-evaluations
- Dataset Dolma 3: https://huggingface.co/datasets/allenai/dolma3_mix-6T
- Dataset Dolma 3 Dolmino: https://huggingface.co/datasets/allenai/dolma3_dolmino_mix-100B-1025
- Dataset Dolma 3 Longmino: https://huggingface.co/datasets/allenai/dolma3_longmino_mix-50B-1025
