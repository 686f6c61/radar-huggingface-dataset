# darkc0de/Qwen4-35B-A3B-heretic

## Resumen

Qwen4-35B-A3B-heretic es una variante "decensored" del modelo multimodal Qwen4-35B-A3B de Alibaba Qwen, publicada por el usuario darkc0de mediante la herramienta Heretic v2.2.0.dev0. El objetivo de esta modificacion es eliminar los comportamientos de rechazo (refusals) del modelo original mediante una tecnica de ablacion de rangos arbitrarios (Arbitrary-Rank Ablation, ARA) aplicada sobre las capas 20 a 38, reduciendo los rechazos de 87/100 a 2/100 en la evaluacion del autor, con una divergencia KL de 0,0598 respecto al modelo base.

El modelo subyacente Qwen4-35B-A3B es un modelo de lenguaje causal con codificador de vision, de arquitectura Mixture-of-Experts (MoE) con 35B parametros totales y 3B activos, complementado con 20B de embeddings n-gram y 2B de MTP (multi-token prediction). Emplea una arquitectura hibrida que combina Gated DeltaNet (atencion lineal) con Qwen Sparse Attention, lo que le permite una ventana de contexto nativa de 1.048.576 tokens con una huella de cache reducida.

La relevancia de esta ficha radica en dos aspectos: por un lado, documenta las capacidades del nuevo modelo Qwen4 en su variante MoE eficiente; por otro, advierte de las implicaciones de las modificaciones de "abliteracion" o decensurado, que alteran el comportamiento de seguridad del modelo original y pueden afectar a su fiabilidad en produccion. El repositorio ocupa 112 GB y los pesos estan en formato safetensors.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer hibrido: Gated DeltaNet (atencion lineal) + Qwen Sparse Attention, con MoE y MTP |
| Parametros totales | 55.964.637.040 (35B LM + 20B n-gram embedding + 2B MTP) |
| Parametros activos | 3B (8 expertos enrutados + 1 compartido de 256) |
| Longitud de contexto | 1.048.576 tokens (nativa) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (transformers) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B emplea un diseno hibrido de 40 capas organizadas en 10 bloques de la forma 3 × (Gated DeltaNet → MoE) → 1 × (Qwen Sparse Attention → MoE). La Gated DeltaNet usa 32 cabezas de atencion lineal para V y 16 para QK, con dimension de cabeza 128. La Qwen Sparse Attention emplea 16 cabezas de consulta y 2 de clave-valor, con dimension de cabeza 256, dimension de RoPE de 64 y un indexador MQA (4 cabezas de consulta, 1 cabeza de clave compartida) con presupuesto de 512 bloques o 2048 tokens. La capa MoE contiene 256 expertos con dimension intermedia de 512, de los que se activan 8 enrutados mas 1 compartido. Incorpora ademas un residual con puerta de 4 ramas y rango de cuello de botella 256, embeddings n-gram de 10 millones de bigramas/trigramas en la capa 2, y una capa MTP entrenada con multiples pasos.

El modelo original fue sometido a preentrenamiento y postentrenamiento (no se detalla en la informacion disponible la composicion del dataset ni el uso de RLHF/DPO). La variante heretic aplica una ablacion ARA sobre las capas 20 a 38 con los parametros: preserve_good_behavior_weight 0,3432, steer_bad_behavior_weight 0,0002, overcorrect_relative_weight 0,9559 y neighbor_count 11. El proceso es reproducible segun el autor, que incluye un directorio `reproduce` con instrucciones.

## Capacidades

- Generacion de texto y razonamiento conversacional multi-turno.
- Procesamiento de imagen y texto (pipeline image-text-to-text) mediante codificador de vision.
- Razonamiento de multiples pasos y capacidades agenticas de largo horizonte (segun el modelo base).
- Generacion de codigo, incluyendo desarrollo frontend, modelado 3D y desarrollo de videojuegos con herramientas profesionales.
- Soporte de tool calling / function calling (heredado del modelo base, con herramientas oficiales en Qwen Cloud).
- Capacidades multilingues (idiomas concretos no disponibles).
- Modo de pensamiento (thinking) con niveles de esfuerzo diferenciados.
- Contexto extremadamente largo (1M tokens) para tareas de recuperacion y agentes.

## Casos de uso

- Atencion al cliente automatizada: el modelo puede gestionar conversaciones multi-turno con historiales extensos gracias a su ventana de 1M tokens, manteniendo coherencia en interacciones prolongadas sin truncar el contexto.
- Generacion de codigo en produccion: con soporte de tool calling puede integrarse en pipelines de CI/CD para autocompletar, revisar y refactorizar codigo, asi como generar pruebas unitarias.
- Agentes autonomas de largo horizonte: la combinacion de contexto de 1M tokens y razonamiento multi-paso permite ejecutar tareas de gestion de archivos, navegacion web o automatizacion de flujos de trabajo durante sesiones extensas.
- Analisis de documentos extensos con vision: al aceptar entrada image-text-to-text, puede procesar capturas de pantalla, diagramas o documentos escaneados junto con texto para extraer y razonar sobre informacion.
- Desarrollo frontend asistido: el modelo base destaca en generacion de interfaces y maquetacion, por lo que puede usarse en entornos de desarrollo para producir componentes UI a partir de descripciones o imagenes de referencia.
- Investigacion sobre seguridad y alineacion: al ser una variante decensurada reproducible, resulta util para estudiar el efecto de la ablacion de comportamiento en modelos MoE y comparar respuestas frente al modelo original.
- Procesamiento de corpus masivos: su contexto de 1M tokens y arquitectura de atencion lineal permiten resumir o extraer informacion de libros completos o bases de codigo en una sola pasada.

## Benchmarks y rendimiento

La model card del autor incluye una comparacion directa con el modelo original en dos metricas de comportamiento:

| Metrica | Este modelo | Modelo original (Qwen4-35B-A3B) |
|---|---|---|
| Rechazos (refusals) | 2/100 | 87/100 |
| Divergencia KL | 0,0598 | 0 (por definicion) |

El modelo base Qwen4-35B-A3B publica una imagen con resultados de benchmarks (Terminal Bench 4.1, FrontierCode-AA 2.0, AA-Briefcase v1.1, AutomationBench-AA y APEX-Agents v1.1), pero los valores numericos no estan disponibles en la informacion proporcionada. No se han publicado resultados de benchmarks de capacidades (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial. Con 35B parametros de LM en precision BF16 se requieren aproximadamente 70 GB solo para pesos del LM, a los que se suman los 20B de embeddings n-gram y 2B de MTP; el repositorio completo ocupa 112 GB.
- GPU recomendadas: para BF16 se necesitan varias GPU de 80 GB (A100/H100) o una H200. Para cuantizacion de 8 bits podria caber en una unica A100 80 GB; en 4 bits, en una RTX 4090 de 24 GB o similar, aunque no hay datos oficiales de cuantizacion.
- Cabe en GPU de consumo: probablemente en 4 bits en RTX 4090/3090, sujeto a validacion practica; no confirmado por el autor.
- Opciones de despliegue: Hugging Face Transformers, vLLM, SGLang, TokenSpeed (segun la model card); llama.cpp/Ollama no confirmados para esta arquitectura.
- Latencia y throughput: no disponibles. La arquitectura de atencion lineal y cache reducida sugiere mejor rendimiento en secuencias largas que un transformer denso equivalente, pero no se aportan cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Licencia | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-heretic | 35B LM (+20B n-gram, +2B MTP) | 3B | 1.048.576 | Apache 2.0 | Variante decensurada, 2/100 rechazos |
| Qwen4-35B-A3B (original) | 35B LM (+20B n-gram, +2B MTP) | 3B | 1.048.576 | Apache 2.0 | Modelo base con alineacion de seguridad, 87/100 rechazos |
| Qwen4-Max | no disponible | no disponible | no disponible | no disponible | Modelo insignia ultra-disperso para agentes de largo horizonte |

No se dispone de datos de benchmarks comparativos con otros modelos de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- La ablacion ARA elimina gran parte de los comportamientos de rechazo, lo que puede dar lugar a respuestas inapropiadas, inseguras o no alineadas en produccion; no es recomendable su uso en aplicaciones orientadas al publico sin capas adicionales de moderacion.
- La divergencia KL de 0,0598 respecto al original indica que el comportamiento general se ha alterado, no solo los rechazos; pueden aparecer degradaciones sutiles en calidad o coherencia.
- Riesgo de alucinacion inherente a los modelos de lenguaje, no mitigado por la modificacion.
- Idiomas soportados no documentados; el rendimiento fuera de ingles y chino puede ser inferior.
- Aunque la licencia es Apache 2.0, el uso comercial de una variante decensurada puede conllevar riesgos legales y reputacionales segun la jurisdiccion y el caso de uso.
- El repositorio tiene 0 descargas y 0 likes, sin validacion comunitaria; la fecha de creacion (2026-12-04) y la ausencia de pruebas independientes aconsejan cautela.
- No hay informacion sobre cuantizaciones oficiales ni sobre el soporte real en llama.cpp u Ollama.
- El pipeline image-text-to-text requiere gestionar el codificador de vision, lo que incrementa los requisitos de memoria frente a un modelo solo de texto.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/darkc0de/Qwen4-35B-A3B-heretic
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Heretic: https://heretic-project.org
- Blog de Qwen4-Max: https://qwen.ai/blog?id=qwen4-max
- Qwen Cloud (servicio oficial): https://www.qwencloud.com
- Overview de Qwen4-35B-A3B en Qwen Cloud: https://www.qwencloud.com/models/qwen4-35b-a3b
- Artificial Analysis: https://artificialanalysis.ai/
- Leaderboard APEX-Agents de Mercor: https://www.mercor.com/apex/apex-agents-leaderboard/
