# GCSA-AiLab/Qwen3.8-Flash-Next-FP8-Abliterated-GGUF-oMLX

## Resumen

Qwen3.8-Flash-Next-FP8-Abliterated-GGUF-oMLX es un archivo público de cuantizaciones GGUF (y variantes MLX) del modelo multimodal Qwen3.8-Flash-Next, publicado por el usuario GCSA-AiLab. No es un modelo entrenado desde cero: es una redistribución cuantizada del checkpoint FP8 oficial Qwen/Qwen3.8-Flash-Next-FP8, al que se le ha aplicado el procedimiento Abliterix (modificación de pesos orientada a reducir el comportamiento de rechazo) antes de convertirlo a formatos para llama.cpp.

El modelo base es un mixto de expertos (MoE) de 48 capas con un backbone de lenguaje de 125.000 millones de parámetros que activa 6.000 millones por token, más 51.000 millones adicionales en embeddings de n-gramas y 4.000 millones en un módulo de predicción multi-token (MTP) para decodificación especulativa. Su ventana de contexto nativa es de 262.144 tokens y puede ampliarse hasta 1.000.000 con YaRN. Qwen3.8-Flash-Next es la vista previa experimental de la arquitectura de Qwen4, con atención dispersa (sparse attention) que selecciona pasajes relevantes en bloques pequeños para abaratar el procesamiento de entradas largas.

Es relevante ahora porque permite ejecutar en llama.cpp un modelo de ~177.000 millones de parámetros totales con ventana de contexto muy grande y soporte de decodificación especulativa MTP, algo impracticable en precisión original para la mayoría de equipos. Conviene advertir de dos limitaciones de este export en concreto: no incluye proyector de visión separado, por lo que debe usarse primero con texto y código, y no se han publicado métricas de capacidades ni de tasas de rechazo para la versión modificada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer mixto de expertos (MoE), 48 capas, con atención dispersa y módulo MTP |
| Parametros totales | 176.943.899.520 (~177 B), segun metadatos del Hub |
| Parametros activos | 6 B en el backbone de lenguaje; el autor reporta 125 B en el backbone + 51 B en embeddings de n-gramas + 4 B en MTP |
| Longitud de contexto | 262.144 tokens nativos; hasta 1.000.000 con YaRN |
| Tipos de cuantizacion | GGUF: Q4_K_M (110,946 GiB), Q6_K (156,105 GiB), Q8_0 (175,281 GiB); variantes MLX; checkpoints MTP opcionales en las mismas precisiones |
| Idiomas soportados | Multilingue (tag `multilingual`; idiomas concretos no disponibles) |
| Licencia | qwen-community-license-1.0 (license: other), enlazada en la model card del modelo base |
| Formato de pesos | GGUF (libreria llama.cpp) y MLX; el checkpoint fuente es FP8 |

## Arquitectura y entrenamiento

El backbone es un MoE de 48 capas con 125.000 millones de parámetros y 6.000 millones activos por token. A esto se suman 51.000 millones de parámetros en embeddings de n-gramas y 4.000 millones en un módulo de predicción multi-token (MTP) que actúa como cabecera auxiliar para decodificación especulativa, reduciendo el coste de generación autorregresiva a costa de descargar un fichero sidecar coherente en precisión con el modelo principal. La innovación central del base es la atención dispersa en bloques pequeños, que descarta contexto irrelevante y reduce el coste computacional de entradas de cientos de miles de tokens.

Sobre los datos de entrenamiento del modelo original (número de tokens, composición del corpus, si hubo RLHF, DPO o entrenamiento con refuerzo) no hay información disponible en la documentación proporcionada. El modelo base admite ajuste del esfuerzo de razonamiento ("reasoning effort"). La modificación aplicada por GCSA-AiLab es Abliterix, una técnica de edición de pesos para atenuar la dirección de rechazo; la documentación describe el método, pero no cuantifica tasas de rechazo ni comparativas de capacidad frente al modelo sin modificar.

## Capacidades

- Generación de texto y razonamiento con esfuerzo ajustable.
- Generación y análisis de código, incluido análisis de código repartido en varios documentos.
- Interpretación de gráficas, imágenes y vídeo (entrada text+image+video → salida de texto, código o peticiones de herramienta), aunque este export GGUF concreto no incluye proyector de visión y debe arrancarse primero en modo texto.
- Solicitud de llamadas a herramientas (tool calling / function calling) declarada en la model card.
- Predicción multi-token (MTP) para decodificación especulativa, si el runtime soporta `draft-mtp`.
- Multilingüe, con documentación distribuida en inglés, chino simplificado, chino tradicional, japonés, coreano, francés y portugués.
- Uso conversacional con etiquetas think para el modo de razonamiento del base.

## Casos de uso

- Auditar documentación de API en varios ficheros: el modelo compara versiones de documentos y clientes, lista parámetros obsoletos, sus sustituciones y los tests que habría que añadir, aprovechando la ventana de 262.144 tokens para cargar los documentos completos sin trocear.
- Análisis de bases de código extensas: con atención dispersa y contexto nativo de 256 K, se pueden pasar repositorios medianos completos y pedir migraciones, detección de llamadas a APIs deprecadas o generación de parches con llamada a herramientas.
- Asistencia sobre informes con gráficas: interpretación de gráficas y tablas incrustadas en documentos, con la salvedad de que hace falta un runtime con el proyector de visión del base (este export no lo incluye).
- Revisión de pipelines de larga duración: el soporte de tool calling y MTP permite agentes de varios pasos que consultan servicios externos y reducen la latencia de generación con especulación.
- Resumen y preguntas sobre vídeo o material audiovisual largo: el base admite entrada de vídeo y texto; require el componente multimodal del modelo original.
- Despliegue local con restricciones de censura: la variante Abliterix está orientada a casos donde el comportamiento de rechazo del base resulta un obstáculo (análisis de seguridad, red teaming, literatura), a cambio de asumir riesgos adicionales de salida.
- Generación multilingüe en etapas intermedias: el modelo está etiquetado como multilingüe y su documentación cubre siete idiomas, útil para traducción o atención multilingüe sin modelo auxiliar.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explícitamente que las puntuaciones oficiales del base solo aplican al modelo sin modificar y que no hay métricas de capacidad ni de rechazo para las versiones Abliterix.

## Requisitos de hardware

- Q4_K_M: 110,946 GiB en disco. Requiere aproximadamente 112-120 GiB de VRAM o memoria unificada para inferencia con contexto moderado; con contexto cercano a 256 K hay que sumar la caché KV, no cuantificada en la documentación.
- Q6_K: 156,105 GiB en disco. Necesita del orden de 160 GiB de VRAM.
- Q8_0: 175,281 GiB en disco. Por encima de 180 GiB de VRAM; práctico en nodos de varios aceleradores.
- GPU recomendadas: ninguna GPU consumer alcanza estas cifras; se requieren configuraciones multi-GPU de centro de datos (H100 80 GB, A100 80 GB, H200) o Apple Silicon con memoria unificada alta para las variantes MLX. Para una RTX 4090 (24 GB) no es viable ninguna precisión de este export.
- MTP opcional: añade un fichero sidecar con la misma precisión que el modelo principal y exige runtime con soporte `draft-mtp`.
- Despliegue: llama.cpp (build con soporte `qwen4exp`) y ecosistema MLX para las variantes correspondientes. vLLM, Ollama o TGI no están listados como soportados en la información proporcionada.
- Latencia y throughput: no disponibles. La decodificación especulativa con MTP debería mejorar el throughput frente a decodificación directa, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Qwen3.8-Flash-Next (base FP8) | ~177 B totales, 6 B activos | 262.144 (1 M con YaRN) | qwen-community-license-1.0 | FP8, safetensors | Modelo oficial, con proyector de visión y benchmarks oficiales |
| Este export (Abliterated GGUF) | ~177 B totales, 6 B activos | 262.144 (1 M con YaRN) | qwen-community-license-1.0 | GGUF/MLX | Sin proyector de visión, pesos modificados con Abliterix, sin métricas publicadas |
| Variantes Abliterated MLX del mismo autor | ~177 B | 262.144 | qwen-community-license-1.0 | MLX | Mismo modelo, orientado a Apple Silicon |
| Otros modelos #177 B tipo Qwen MoE | no disponible | no disponible | no disponible | no disponible | No hay valores concretos en la información suministrada |

## Limitaciones y advertencias

- Los pesos están modificados con Abliterix; la documentación no publica tasas de rechazo ni comparativas de capacidad frente al base, por lo que se desconoce el impacto real en seguridad y calidad.
- Los benchmarks oficiales de Qwen3.8-Flash-Next no aplican a esta versión.
- Este export GGUF no incluye proyector de visión: las capacidades de imagen y vídeo del base no estarán disponibles hasta usar el modelo completo o un componente multimodal añadido.
- Requiere una build de llama.cpp que soporte la arquitectura `qwen4exp`; versiones antiguas no cargarán el GGUF.
- El tamaño de descarga (110-175 GiB por variante, 475 GB el repositorio completo) exige infraestructura de almacenamiento seria; descargar el repo entero es un error común.
- Licencia qwen-community-license-1.0: no es una licencia permisiva estándar y hay que revisar sus condiciones antes de uso comercial.
- Contexto de 1 M solo disponible con YaRN; los resultados degradan fuera del rango entrenado si no se ajusta la escala.
- Riesgo de alucinación y sesgos: no hay evaluación publicada para esta variante; los sesgos del base no están documentados en la información disponible.
- No hay soporte declarado para vLLM, Ollama ni TGI; el uso en producción queda ligado a llama.cpp/MLX.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/GCSA-AiLab/Qwen3.8-Flash-Next-FP8-Abliterated-GGUF-oMLX
- Variante Q4_K_M: https://huggingface.co/GCSA-AiLab/Qwen3.8-Flash-Next-FP8-Abliterated-GGUF-Q4_K_M
- Variante Q6_K: https://huggingface.co/GCSA-AiLab/Qwen3.8-Flash-Next-FP8-Abliterated-GGUF-Q6_K
- Variante Q8_0: https://huggingface.co/GCSA-AiLab/Qwen3.8-Flash-Next-FP8-Abliterated-GGUF-Q8_0
- MTP Q4_K_M: https://huggingface.co/GCSA-AiLab/Qwen3.8-Flash-Next-FP8-Abliterated-GGUF-MTP-Q4_K_M
- MTP Q6_K: https://huggingface.co/GCSA-AiLab/Qwen3.8-Flash-Next-FP8-Abliterated-GGUF-MTP-Q6_K
- MTP Q8_0: https://huggingface.co/GCSA-AiLab/Qwen3.8-Flash-Next-FP8-Abliterated-GGUF-MTP-Q8_0
- Archivo confidencial GGUF: https://huggingface.co/GCSA-AiLab/Qwen3.8-Flash-Next-FP8-Abliterated-GGUF-Archive
- Archivo MLX: https://huggingface.co/GCSA-AiLab/Qwen3.8-Flash-Next-FP8-Abliterated-MLX-Archive
- Modelo base oficial: https://huggingface.co/Qwen/Qwen3.8-Flash-Next-FP8
- Configuración oficial: https://huggingface.co/Qwen/Qwen3.8-Flash-Next-FP8/blob/main/config.json
- Licencia: https://huggingface.co/Qwen/Qwen3.8-Flash-Next/blob/main/LICENSE
