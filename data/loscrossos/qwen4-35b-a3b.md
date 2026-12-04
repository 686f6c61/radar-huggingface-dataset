# loscrossos/Qwen4-35B-A3B

## Resumen

Qwen4-35B-A3B es un modelo de lenguaje causal multimodal (texto e imagen) publicado bajo licencia Apache 2.0 en el repositorio `loscrossos/Qwen4-35B-A3B`. Segun la model card, pertenece a la familia Qwen4 y emplea una arquitectura hibrida que combina atencion lineal (Gated DeltaNet) con atencion dispersa (Qwen Sparse Attention) y una capa de mezcla de expertos (MoE). El modelo declara 35.000 millones de parametros con 3.000 millones activos por token, a los que se suman 20.000 millones de parametros de embeddings n-gram y 2.000 millones de un modulo MTP (multi-token prediction). El recuento real de parametros en los archivos safetensors asciende a 56.823.261.843, coherente con la suma de todos los componentes.

La propuesta central es la eficiencia en secuencias largas: la ventana de contexto nativa alcanza 1.048.576 tokens, con una huella de cache reducida gracias a la atencion lineal y un presupuesto de atencion dispersa de 2048 tokens por bloque. Esto lo orienta a tareas agénticas de horizonte largo, generacion de codigo, desarrollo frontend y flujos de trabajo profesionales que requieren mantener estado durante muchas interacciones.

Es relevante ahora porque representa la apertura de la arquitectura Qwen4 a la comunidad, con soporte declarado para Transformers, vLLM, SGLang y TokenSpeed, y porque incluye un codificador de vision que habilita el pipeline image-text-to-text. El repositorio tiene 113,7 GB y, en el momento de la consulta, cero descargas y cero likes, lo que sugiere una publicacion muy reciente o de escasa difusion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Causal Language Model con codificador de vision; hibrido de atencion lineal (Gated DeltaNet) y atencion dispersa (Qwen Sparse Attention) con MoE |
| Parametros totales | 35B declarados (3B activos) + 20B de embeddings n-gram + 2B de MTP; 56.823.261.843 reales en safetensors |
| Parametros activos | 3B (8 expertos enrutados + 1 compartido de 256 totales) |
| Longitud de contexto | 1.048.576 tokens nativos |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (formato Transformers) |

Otros datos tecnicos declarados: dimension oculta 2048, 40 capas, token embedding de 248.320 (con padding), 10.000.000 de embeddings n-gram (bigramas/trigramas en la capa 2), layout de 10 × (3 × (Gated DeltaNet → MoE) → 1 × (Qwen Sparse Attention → MoE)), Gated DeltaNet con 32 cabezas lineales para V y 16 para QK con dimension 128, Qwen Sparse Attention con 16 cabezas Q y 2 KV de dimension 256, RoPE de dimension 64, indexador MQA con 4 cabezas de query y 1 compartida de clave, presupuesto de 512 bloques o 2048 tokens, 256 expertos con dimension intermedia 512, Gated Residual con 4 ramas y rango de cuello de botella 256, y MTP de 1 capa entrenada con multiples pasos.

## Arquitectura y entrenamiento

La arquitectura es un transformer causal hibrido. En lugar de atencion completa en todas las capas, intercala bloques de Gated DeltaNet (atencion lineal con estado recurrente) con bloques de Qwen Sparse Attention, en una proporcion de tres a uno dentro de cada grupo de cuatro capas. La atencion dispersa no opera sobre todos los tokens, sino sobre un presupuesto fijo de 512 bloques (2048 tokens) seleccionados mediante un indexador MQA ligero. Esta combinacion reduce el coste de atencion de cuadratico a practicamente lineal en secuencias largas y disminuye drasticamente el tamano del KV cache.

La capa MoE contiene 256 expertos de dimension intermedia 512, de los que se activan 8 enrutados mas 1 compartido por token, lo que explica que solo 3B de los 35B de parametros del modelo base esten activos. Se anaden dos innovaciones: embeddings n-gram de 10 millones de entradas en la capa 2, que mejoran la calidad sin incrementar el coste de computo ni la memoria del acelerador, y un modulo MTP de una capa entrenado con multiples pasos, util para decodificacion especulativa y aceleracion de inferencia. El modelo se distribuye como modelo post-entrenado (pre-training y post-training), aunque la model card no detalla el volumen de tokens de entrenamiento, la composicion del dataset ni si se aplicaron RLHF, DPO u otras tecnicas de alineamiento.

## Capacidades

- Generacion de texto y razonamiento multi-turno con contexto de hasta 1.048.576 tokens.
- Comprension de imagenes: el pipeline es image-text-to-text, con codificador de vision integrado.
- Generacion de codigo, con enfasis declarado en desarrollo frontend, modelado 3D y desarrollo de videojuegos con herramientas profesionales.
- Capacidades agénticas de horizonte largo: la model card destaca mejoras en tareas que exigen entrega sostenida y multiples rondas de interaccion.
- Eficiencia de tokens: el autor afirma que las tareas requieren menos rondas y que el razonamiento es mas conciso en todos los niveles de esfuerzo, con niveles mejor separados.
- Soporte de decodificacion especulativa mediante el modulo MTP.
- Compatibilidad con tool calling y function calling: la model card menciona herramientas integradas en el servicio Qwen Cloud, aunque no detalla el formato exacto en el modelo abierto.
- Capacidades multilingues: no disponible en la informacion proporcionada.
- Modo de razonamiento (thinking): la model card alude a niveles de esfuerzo de razonamiento, lo que implica un modo de pensamiento configurable.

## Casos de uso

- Analisis de repositorios completos: con 1.048.576 tokens de contexto, el modelo puede ingerir un monorepo o una base de codigo extensa y responder preguntas sobre dependencias, arquitectura o impacto de cambios sin trocear el contenido.
- Desarrollo frontend asistido: genera componentes, maquetacion y logica de interfaz a partir de capturas o mockups, aprovechando el codificador de vision y el enfasis declarado en entregables visuales.
- Agentes de automatizacion de flujos profesionales: tareas de varias horas con multiples pasos, llamadas a herramientas y verificacion de resultados, donde el contexto largo y la eficiencia de tokens reducen el coste por tarea completada.
- Atencion al cliente con historial extenso: conversaciones multi-turno que acumulan mucho contexto (tickets, correos, transcripciones) sin perder informacion previa.
- Procesamiento de documentos largos con imagenes: informes, contratos o manuales tecnicos que combinan texto y figuras, resueltos en una sola pasada gracias al pipeline multimodal.
- Generacion de codigo en produccion: integracion en pipelines de CI/CD para revision automatica, generacion de tests y refactorizacion, con despliegue en vLLM o SGLang para alto throughput.
- Modelado 3D y desarrollo de videojuegos: generacion de scripts, shaders y logica de juego con herramientas profesionales, segun las capacidades declaradas por el autor.
- Despliegue autoalojado con privacidad: al ser Apache 2.0 y caber en infraestructura propia con cuantizacion, permite procesar datos sensibles sin salir de la organizacion.

## Benchmarks y rendimiento

La model card incluye una imagen con resultados de benchmarks, pero no proporciona los valores numericos en texto. Las metricas citadas son Terminal Bench 4.1, FrontierCode-AA 2.0, AA-Briefcase v1.1 y AutomationBench-AA (fuente: Artificial Analysis), APEX-Agents v1.1 (leaderboard de Mercor), Work360 (benchmark interno del autor) y ChartoGraphy. No se han publicado resultados numericos de benchmarks en la informacion disponible, por lo que no se presentan cifras.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial. Como referencia orientativa, los 56.823.261.843 parametros en safetensors implican unos 113,7 GB en precision original (bf16/fp16); en cuantizacion de 8 bits rondaria 57 GB y en 4 bits unos 28-30 GB, aunque estas cifras son estimaciones y no datos del autor.
- GPU recomendadas: para precision completa, multiples A100/H100 de 80 GB o un nodo con suficiente memoria agregada; para cuantizacion 4 bits, una RTX 4090 de 24 GB podria quedar justa y una RTX 5090 o A6000 de 48 GB seria mas holgada.
- Cabe en GPU de consumo: probablemente si en cuantizaciones agresivas, aunque no hay confirmacion oficial.
- Opciones de despliegue: Transformers, vLLM, SGLang y TokenSpeed, segun la model card. No se mencionan llama.cpp ni Ollama.
- Latencia y throughput: no disponibles. La arquitectura esta disenada para reducir el KV cache y acelerar secuencias largas, pero no se publican cifras.

## Comparativa con modelos similares

No se dispone de datos de rendimiento del modelo ni de especificaciones verificables de alternativas en la informacion proporcionada, por lo que la comparativa cuantitativa no esta disponible. A continuacion se indica la comparacion estructural basica con modelos MoE de tamano comparable, marcando como "no disponible" los campos sin datos confirmados.

| Modelo | Parametros totales / activos | Contexto | Licencia | Rendimiento |
|---|---|---|---|---|
| Qwen4-35B-A3B | 35B / 3B (+20B n-gram, +2B MTP) | 1.048.576 | Apache 2.0 | no disponible |
| Alternativa MoE de ~30-40B | no disponible | no disponible | no disponible | no disponible |

No se han podido identificar en la informacion proporcionada modelos comparables con datos verificables.

## Limitaciones y advertencias

- El repositorio figura bajo el usuario `loscrossos`, no bajo una organizacion oficial de Qwen, y tiene cero descargas y cero likes; conviene verificar la procedencia y la integridad de los pesos antes de usarlos en produccion.
- La model card no detalla el dataset de entrenamiento, el volumen de tokens, ni las tecnicas de alineamiento (RLHF, DPO), lo que dificulta evaluar sesgos y comportamiento en dominios sensibles.
- No se especifican los idiomas soportados; el rendimiento fuera del ingles y el chino es desconocido.
- Los benchmarks solo se presentan como imagen sin valores numericos, lo que impide verificar las afirmaciones de rendimiento.
- Riesgo de alucinacion inherente a los modelos de lenguaje; no hay evaluaciones publicadas de fidelidad factual.
- La ventana de 1.048.576 tokens es nativa, pero el rendimiento real en el extremo del contexto no esta documentado.
- Aunque la licencia es Apache 2.0, el uso comercial debe revisarse contra los terminos del servicio Qwen Cloud si se opta por la API gestionada.
- El tamano del repositorio (113,7 GB) y el recuento real de parametros (56,8B) implican requisitos de hardware considerables; la inferencia en GPU de consumo requiere cuantizacion agresiva y no esta confirmada.
- No hay informacion sobre cuantizaciones oficiales (GGUF, AWQ, GPTQ) ni sobre soporte en llama.cpp u Ollama.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/loscrossos/Qwen4-35B-A3B
- Qwen Cloud (servicio oficial): https://www.qwencloud.com
- Pagina del modelo en Qwen Cloud: https://www.qwencloud.com/models/qwen4-35b-a3b
- Blog de Qwen4-Max: https://qwen.ai/blog?id=qwen4-max
- Cookbook de SGLang para Qwen4-35B-A3B: https://docs.sglang.io/cookbook/autoregressive/Qwen/Qwen4-35B-A3B
- vLLM: https://vllm.ai/
- SGLang: https://www.sglang.io/
- Artificial Analysis: https://artificialanalysis.ai/
- Leaderboard APEX-Agents de Mercor: https://www.mercor.com/apex/apex-agents-leaderboard/
- Imagen de benchmarks: https://qianwen-res.oss-cn-beijing.aliyuncs.com/qwen4-35ba3b/score.png
