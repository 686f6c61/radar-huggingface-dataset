# electroglyph/Qwen4-35B-A3B-uncensored

## Resumen

Qwen4-35B-A3B-uncensored es una variante "decensored" del modelo multimodal Qwen4-35B-A3B desarrollado por el equipo Qwen (Alibaba). El autor de esta version, electroglyph, ha aplicado la herramienta Heretic v2.2.0.dev0 para eliminar los mecanismos de rechazo del modelo original mediante una tecnica de intervencion en las activaciones internas (ARA, *activation representation abliteration*), sin reentrenar los pesos desde cero. El resultado es un modelo que responde a practicamente cualquier peticion (0/11 rechazos medidos por clasificador, frente a 10/11 del original), a costa de una divergencia KL de 0.0405 respecto al modelo base.

El modelo hereda la arquitectura Qwen4, un transformer hibrido que combina atencion lineal (Gated DeltaNet) con atencion dispersa (Qwen Sparse Attention), un Mixture of Experts de 256 expertos (8 enrutados + 1 compartido activos), embeddings de n-gramas y una cabeza MTP (*multi-token prediction*). El modelo declara 35B parametros con 3B activados, aunque el recuento real en safetensors asciende a 56.823.261.843 parametros, incluyendo los 20B del embedding de n-gramas y los 2B de la cabeza MTP. La ventana de contexto nativa es de 1.048.576 tokens, lo que lo posiciona en la categoria de modelos de contexto ultralargo.

Es relevante ahora porque combina tres tendencias: modelos MoE de inferencia eficiente, contexto de un millon de tokens con cache reducida gracias a la atencion lineal, y capacidades agenticas de largo horizonte. Esta variante concreta anade el interes de ser reproducible (el autor publica los parametros exactos del proceso de abliteration) y de eliminar restricciones de contenido, algo que atrae a investigadores que necesitan estudiar el comportamiento del modelo sin sesgo de rechazo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer hibrido causal con vision encoder: 10 bloques de (3 × Gated DeltaNet + MoE → 1 × Qwen Sparse Attention + MoE), Gated Residual de 4 ramas, MTP de 1 capa |
| Parametros totales | 56.823.261.843 (segun safetensors); 35B declarados por el autor + 20B de n-gram embedding + 2B de MTP |
| Parametros activos | 3B (8 expertos enrutados + 1 compartido de 256 totales) |
| Longitud de contexto | 1.048.576 tokens nativo |
| Tipos de cuantizacion | no disponible (el autor no especifica; el repo contiene safetensors en precision completa) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (compatible con Transformers, vLLM, SGLang, TokenSpeed) |

## Arquitectura y entrenamiento

La arquitectura Qwen4 combina atencion lineal y atencion dispersa para reducir el coste del cache KV en secuencias largas. Cada bloque intercala tres subcapas Gated DeltaNet (32 cabezas lineales para V, 16 para QK, dimension de cabeza 128) con una subcapa de Qwen Sparse Attention (16 cabezas de query, 2 de KV, dimension 256, RoPE de 64 dimensiones, indexador MQA con 4 cabezas de query y 1 compartida, presupuesto de 512 bloques o 2048 tokens). El MoE tiene 256 expertos con dimension intermedia 512, de los que se activan 8 enrutados mas 1 compartido. La dimension oculta es 2048, con 40 capas y un vocabulario de 248.320 tokens (con padding). Ademas incorpora un embedding de n-gramas de 10 millones de bigramas y trigramas en la capa 2, y una cabeza MTP de una capa entrenada con multiples pasos, que habilita decodificacion especulativa.

El entrenamiento del modelo base incluye fases de preentrenamiento y postentrenamiento; la model card no detalla el numero de tokens ni la composicion del dataset. Esta variante concreta aplica Heretic v2.2.0.dev0 sobre el modelo base: una intervencion ARA informada por LiberShift que actua sobre las capas 20 a 31 (start_layer_index 20, end_layer_index 31) con gamma 0.5817, lambda_preserve 0.6511, top_atom_fraction 0.0934, steer_weight 0.0002, overcorrect_weight 0.9017 y neighbor_count 5. El proceso es reproducible y los parametros exactos estan publicados en el directorio `reproduce` del repositorio.

## Capacidades

- Generacion de texto y razonamiento con modo de pensamiento configurable en varios niveles de esfuerzo (*effort levels*).
- Procesamiento de imagen y texto (pipeline `image-text-to-text`) gracias al vision encoder integrado.
- Generacion de codigo, incluido codigo para entregables visuales: desarrollo frontend, modelado 3D y desarrollo de videojuegos con herramientas profesionales.
- Razonamiento agentico de largo horizonte: tareas que requieren multiples pasos e interacciones sostenidas.
- Soporte de tool calling y function calling (el modelo base lo soporta; la version oficial en Qwen Cloud anade herramientas integradas).
- Capacidades multilingues: no detalladas en la informacion disponible.
- Decodificacion especulativa mediante la cabeza MTP.
- Ausencia practicamente total de rechazos (0/11 en clasificador) por la intervencion de abliteration.

## Casos de uso

- Investigacion sobre alineacion y seguridad: el modelo permite estudiar el comportamiento de un LLM sin mecanismos de rechazo, comparando respuestas con el modelo base para analizar que se modifica en la intervencion ARA (divergencia KL de 0.0405). Util para equipos de interpretabilidad.
- Analisis de documentos extensos: con 1.048.576 tokens de contexto y cache KV reducida por la atencion lineal, puede procesar libros completos, expedientes o bases de codigo en una sola pasada sin trocear.
- Agentes autonomos de larga duracion: el modelo esta disenado para tareas de horizonte largo con multiples rondas de interaccion; su eficiencia de tokens reduce el numero de turnos necesarios.
- Desarrollo frontend y creativo: genera componentes de interfaz, escenas 3D y logica de videojuegos, integrable en pipelines que combinan vision y codigo.
- Procesamiento multimodal de documentos: al ser image-text-to-text, puede extraer y razonar sobre informacion de capturas, diagramas y formularios escaneados junto con texto.
- Generacion de contenido sin restricciones editoriales: escritura creativa, guiones o material de ficcion donde el modelo base rechazaria peticiones por contenido sensible; util en entornos de investigacion controlados.
- Despliegue self-hosted en produccion: compatible con vLLM, SGLang y TokenSpeed, lo que permite servirlo con decodificacion especulativa y parallelismo tensorial en infraestructura propia.

## Benchmarks y rendimiento

La model card incluye una imagen con resultados de benchmarks del modelo base (Terminal Bench 4.1, FrontierCode-AA 2.0, AA-Briefcase v1.1, AutomationBench-AA, APEX-Agents v1.1 y Work360), pero los valores numericos no estan disponibles en formato texto en la informacion proporcionada. Los unicos datos numericos publicados son los de la intervencion:

| Metrica | Este modelo | Modelo original (Qwen4-35B-A3B) |
|---|---|---|
| Rechazos (clasificador) | 0/11 | 10/11 |
| Divergencia KL | 0.0405 | 0 (por definicion) |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en formato legible en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el repo ocupa 123,4 GB en safetensors, por lo que en precision completa (BF16) se necesitan al menos 2 × H100 80 GB o 4 × A100 80 GB. Con cuantizacion a 4 bits el peso se reduciria aproximadamente a 30-35 GB, aunque el autor no publica versiones cuantizadas.
- GPU recomendadas: H100 80 GB, A100 80 GB o H200 para precision completa; el modelo esta pensado para despliegue en servidor.
- Cabe en GPU de consumo: no en precision completa; con cuantizacion agresiva (4 bits o inferior) podria caber en una RTX 4090 de 24 GB o una RTX 5090, pero no hay pesos GGUF publicados.
- Opciones de despliegue: Transformers, vLLM, SGLang y TokenSpeed (segun la model card del base). No se mencionan llama.cpp ni Ollama.
- Latencia y throughput: no disponibles. La arquitectura promete inferencia rapida y cache reducida en secuencias largas, pero no se publican cifras concretas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Qwen4-35B-A3B-uncensored (este) | 56,8B totales / 3B activos | 1.048.576 | Apache 2.0 | Variante abliterated, 0/11 rechazos |
| Qwen4-35B-A3B (base) | 56,8B totales / 3B activos | 1.048.576 | Apache 2.0 | Modelo original, 10/11 rechazos |
| Qwen4-Max | no disponible | no disponible | no disponible | Flagship ultradisperso de la serie Qwen4, orientado a agentes de largo horizonte |

No se dispone de datos de benchmarks comparativos entre estos modelos en la informacion proporcionada, por lo que la comparacion se limita a parametros, contexto y licencia.

## Limitaciones y advertencias

- La eliminacion de rechazos implica que el modelo puede generar contenido danino, ilegal o sensible sin filtro; no es apto para exposicion directa a usuarios finales sin moderacion externa.
- La intervencion ARA introduce una divergencia KL de 0.0405 respecto al modelo base, lo que puede degradar ligeramente la calidad en tareas que no tienen que ver con el rechazo.
- Riesgo de alucinacion: como cualquier LLM, puede inventar hechos, citas o codigo; la ausencia de rechazos no implica mayor fiabilidad.
- Idiomas soportados no documentados; el rendimiento fuera de ingles y chino es incierto.
- La licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantias sobre el comportamiento del modelo modificado ni sobre el cumplimiento normativo en jurisdicciones que regulan contenido generado.
- El modelo base declara 35B parametros pero el recuento real es de 56,8B; los requisitos de memoria deben calcularse sobre el total, no sobre la cifra nominal.
- No hay pesos cuantizados publicados (GGUF, AWQ, GPTQ), lo que limita el despliegue en hardware de consumo.
- El proceso de abliteration es experimental y el autor lo etiqueta como tal; los resultados pueden variar con prompts fuera de la distribucion de evaluacion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/electroglyph/Qwen4-35B-A3B-uncensored
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Heretic (herramienta de abliteration): https://heretic-project.org
- Blog de Qwen4-Max: https://qwen.ai/blog?id=qwen4-max
- Qwen Cloud (servicio oficial): https://www.qwencloud.com
- Ficha de Qwen4-35B-A3B en Qwen Cloud: https://www.qwencloud.com/models/qwen4-35b-a3b
- Leaderboard APEX-Agents (Mercor): https://www.mercor.com/apex/apex-agents-leaderboard/
- Artificial Analysis (fuente de benchmarks citados): https://artificialanalysis.ai/
