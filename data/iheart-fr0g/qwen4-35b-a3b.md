# iheart-fr0g/Qwen4-35B-A3B

## Resumen

Qwen4-35B-A3B es un modelo de lenguaje causal multimodal (texto e imagen) publicado en el Hub de Hugging Face bajo el identificador `iheart-fr0g/Qwen4-35B-A3B`, con licencia Apache 2.0. Segun la model card, pertenece a la serie abierta Qwen4 y sigue la arquitectura Qwen4, que combina atencion lineal (Gated DeltaNet) con atencion dispersa (Qwen Sparse Attention) en un esquema de mezcla de expertos (MoE) de gran dispersion. El modelo declara 35.000 millones de parametros totales con 3.000 millones activos, mas 20.000 millones en embeddings n-gram y 2.000 millones en un modulo de prediccion multi-token (MTP).

Su relevancia principal es la ventana de contexto nativa de 1.048.576 tokens, disenada para cargas de trabajo agenticas de largo horizonte y para reducir el coste de la cache KV mediante atencion lineal. Ademas, incorpora un codificador de vision, lo que lo habilita para tareas de imagen-a-texto. El pipeline declarado en el Hub es `image-text-to-text`.

Conviene senalar una discrepancia tecnica relevante: los metadatos del Hub indican 56.823.261.843 parametros de pesos completos y un tamano de repositorio de 113,7 GB, mientras que la model card describe 35B totales y 3B activos (mas 20B de embeddings n-gram y 2B de MTP). Esa diferencia es coherente con la suma 35 + 20 + 2 = 57B, pero debe verificarse antes de planificar el despliegue.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer hibrido causal con codificador de vision: Gated DeltaNet (atencion lineal) + Qwen Sparse Attention + MoE, con embeddings n-gram y MTP |
| Parametros totales | 35B (modelo de lenguaje) + 20B embeddings n-gram + 2B MTP; metadatos del Hub: 56.823.261.843 |
| Parametros activos | 3B |
| Longitud de contexto | 1.048.576 tokens nativos |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (formato Hugging Face Transformers) |

Detalles adicionales de arquitectura declarados en la model card:

| Componente | Valor |
|---|---|
| Dimension oculta | 2048 |
| Capas | 40 |
| Layout | 10 x (3 x (Gated DeltaNet -> MoE) -> 1 x (Qwen Sparse Attention -> MoE)) |
| Token embedding | 248.320 (con padding) |
| N-gram embedding | 10.000.000 (bigramas/trigramas en la capa 2) |
| Cabezas de atencion lineal | 32 para V y 16 para QK, dimension 128 |
| Cabezas de atencion dispersa | 16 para Q y 2 para KV, dimension 256 |
| RoPE | dimension 64 |
| Indexer | MQA con 4 cabezas de consulta y 1 cabeza de clave compartida, dimension 128 |
| Presupuesto de atencion dispersa | 512 bloques o 2048 tokens |
| Expertos | 256 en total, 8 enrutados + 1 compartido activos |
| Dimension intermedia de experto | 512 |
| Gated residual | 4 ramas, rango de cuello de botella 256 |
| Salida LM | 248.320 (con padding) |
| MTP | 1 capa, entrenada con multiples pasos |

## Arquitectura y entrenamiento

El modelo es un transformer causal hibrido. La mayor parte de las capas usa Gated DeltaNet, un mecanismo de atencion lineal con estado recurrente que reduce el coste de la cache KV en secuencias largas. Cada tres capas de Gated DeltaNet se intercala una capa de Qwen Sparse Attention con un indexer MQA y un presupuesto fijo de 512 bloques (2048 tokens) por consulta. Todas las capas de atencion van seguidas de una capa MoE con 256 expertos, de los cuales se activan 8 enrutados y 1 compartido, con dimension intermedia de 512. El layout completo son 40 capas organizadas como 10 repeticiones de tres bloques DeltaNet-MoE seguidos de un bloque Sparse Attention-MoE.

Como innovaciones adicionales, la model card cita embeddings n-gram de bigramas/trigramas en la capa 2 (10 millones de entradas) para mejorar la calidad sin coste adicional de computo ni memoria, un modulo Gated Residual de 4 ramas con rango 256, y un modulo MTP de una capa entrenado con multiples pasos para acelerar la decodificacion. La model card indica que el modulo MTP se actualizo el 7 de diciembre de 2026 para mejorar la velocidad de generacion, sin cambios en los pesos principales.

No se especifican en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset, ni si se emplearon tecnicas de RLHF o DPO. La model card solo indica que el modelo paso por pre-entrenamiento y post-entrenamiento.

## Capacidades

- Generacion de texto y razonamiento en modo causal.
- Procesamiento de imagen y texto (pipeline `image-text-to-text`), con un codificador de vision integrado.
- Ventana de contexto nativa de 1.048.576 tokens, adecuada para documentos muy largos y sesiones agenticas prolongadas.
- Capacidades agenticas de largo horizonte: la model card destaca mejoras en tareas de conocimiento profesional y flujos de trabajo sostenidos.
- Generacion de codigo, incluidos casos de desarrollo frontend, modelado 3D y desarrollo de videojuegos con herramientas y software profesional, segun la model card.
- Modo de razonamiento con niveles de esfuerzo configurables ("thinking" con distintos niveles de esfuerzo), descrito como mas conciso que en versiones anteriores.
- Soporte de decodificacion especulativa mediante el modulo MTP.
- Compatibilidad con tool calling y function calling: la model card menciona que la API oficial `qwen4-35b-a3b` incluye herramientas integradas, pero no detalla el formato de tool calling del modelo abierto.
- Capacidades multilingues: no disponibles en la informacion proporcionada.

## Casos de uso

- Atencion al cliente automatizada: la ventana de 1.048.576 tokens permite mantener conversaciones multi-turno con historial extenso y documentos adjuntos sin truncar, y la atencion lineal reduce el coste de la cache KV a medida que crece el historial.
- Analisis de documentacion tecnica extensa: el modelo puede procesar manuales, codigos legales o repositorios completos en una sola pasada gracias al contexto nativo de un millon de tokens, con menor huella de memoria que un transformer de atencion densa equivalente.
- Agentes de software de largo horizonte: la model card enfatiza las capacidades agenticas; el modelo encaja en pipelines que ejecutan tareas de varios pasos con herramienta externa, ya que el modulo MTP acelera la generacion y los niveles de esfuerzo permiten ajustar el coste por tarea.
- Generacion de codigo frontend y creativo: la model card menciona mejoras especificas en desarrollo frontend, modelado 3D y videojuegos; puede integrarse en pipelines de CI/CD para generar componentes, pruebas o borradores de interfaz.
- Asistencia con imagenes: el pipeline `image-text-to-text` permite describir capturas, extraer informacion de diagramas o revisar interfaces graficas junto con texto, sin necesidad de un segundo modelo de vision.
- Despliegue autoalojado con vLLM, SGLang o TokenSpeed: la model card indica compatibilidad con estos motores de inferencia, lo que lo hace apto para entornos donde no se puede usar la API en la nube y se necesita control sobre los datos.
- Evaluacion de flujos de trabajo profesionales: la model card cita el benchmark interno Work360 para flujos industriales y profesionales, lo que sugiere uso en tareas de automatizacion de conocimiento estructurado.

## Benchmarks y rendimiento

La model card incluye una imagen con resultados de benchmarks (`score.png`) pero no publica los valores numericos en texto. Los benchmarks citados son:

| Benchmark | Fuente citada |
|---|---|
| Terminal Bench 4.1 | Artificial Analysis |
| FrontierCode-AA 2.0 | Artificial Analysis |
| AA-Briefcase v1.1 | Artificial Analysis |
| AutomationBench-AA | Artificial Analysis |
| APEX-Agents v1.1 | Leaderboard de Mercor |
| Work360 | Benchmark interno de Qwen |
| ChartoGraphy | Qwen (con min_pixels 4096x32x32) |

No se han publicado resultados numericos de benchmarks en la informacion disponible. No se incluyen valores de MMLU, HumanEval, GSM8K ni comparaciones numericas con modelos similares.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita. Como referencia de orden de magnitud, el repositorio ocupa 113,7 GB en safetensors, lo que corresponde a pesos sin cuantizar; la model card no publica requisitos de VRAM por cuantizacion.
- GPU recomendadas: no disponibles en la informacion proporcionada. La model card recomienda SGLang, vLLM y TokenSpeed para cargas de produccion, sin listar modelos de GPU concretos.
- Cabe en GPU de consumo: no disponible. Con 35B parametros totales y 3B activos, el modelo es un candidato razonable para cuantizacion en GPU de consumo de gama alta, pero no hay datos publicados que lo confirmen.
- Opciones de despliegue: Hugging Face Transformers, vLLM, SGLang y TokenSpeed, segun la model card. No se mencionan llama.cpp ni Ollama.
- Latencia y throughput estimados: no disponibles. La model card afirma que el modulo MTP mejora la velocidad de generacion y que la arquitectura reduce la huella de cache, pero no aporta cifras.

## Comparativa con modelos similares

No se dispone de datos comparativos publicados en la informacion proporcionada. La model card menciona otros modelos de la familia (Qwen3.8-Flash-Next, Qwen4-Max) y la existencia de la serie abierta Qwen4, pero no incluye tablas comparativas con parametros, contexto, rendimiento ni licencia de esos modelos.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Qwen4-35B-A3B | 35B totales / 3B activos (+20B n-gram, +2B MTP) | 1.048.576 | Apache 2.0 | Hugging Face |
| Qwen4-Max | no disponible | no disponible | no disponible | Blog de Qwen |
| Qwen3.8-Flash-Next | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Discrepancia de parametros: los metadatos del Hub indican 56.823.261.843 parametros y 113,7 GB de repositorio, frente a los 35B totales y 3B activos de la model card. Hay que verificar la configuracion real antes de dimensionar hardware.
- Sin datos de idiomas: la ficha del Hub no lista idiomas soportados, por lo que no se puede garantizar calidad multilingue.
- Sin datos de cuantizacion: no se publican formatos GGUF ni recetas de cuantizacion, lo que complica el despliegue en entornos con poca memoria.
- Riesgo de alucinacion: no se documenta en la informacion disponible; como en cualquier modelo generativo, debe validarse en produccion.
- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Licencia Apache 2.0: permite uso comercial con atribucion y sin restricciones copyleft, pero conviene revisar las condiciones de los pesos y del codificador de vision antes de distribuirlo.
- Repositorio sin traccion: el modelo tiene 0 descargas y 0 likes en el momento de la consulta, y el autor es `iheart-fr0g`, no la organizacion oficial de Qwen. La procedencia de los pesos no esta verificada por la organizacion Qwen.
- La model card cita la API oficial en Qwen Cloud, pero no detalla el formato de tool calling del modelo abierto, lo que puede requerir adaptacion manual.
- El modulo MTP se actualizo el 7 de diciembre de 2026; hay que fijar la version de los pesos para reproducibilidad.

## Enlaces

- Hugging Face: https://huggingface.co/iheart-fr0g/Qwen4-35B-A3B
- Blog de Qwen4-Max: https://qwen.ai/blog?id=qwen4-max
- Qwen Cloud (modelo qwen4-35b-a3b): https://www.qwencloud.com/models/qwen4-35b-a3b
- Qwen Cloud: https://www.qwencloud.com
- SGLang: https://www.sglang.io/
- Cookbook de SGLang para Qwen4-35B-A3B: https://docs.sglang.io/cookb (URL truncada en la informacion proporcionada)
- Artificial Analysis: https://artificialanalysis.ai/
- Leaderboard APEX-Agents de Mercor: https://www.mercor.com/apex/apex-agents-leaderboard/
- Imagen de benchmarks: https://qianwen-res.oss-cn-beijing.aliyuncs.com/qwen4-35ba3b/score.png
