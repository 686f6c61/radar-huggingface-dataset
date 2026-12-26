# lingwy/Qwen4-35B-A3B

## Resumen

Qwen4-35B-A3B es un modelo causal de lenguaje multimodal (texto e imagen) con mezcla de expertos dispersa, publicado en el Hub bajo el identificador lingwy/Qwen4-35B-A3B con licencia Apache 2.0. Segun los metadatos del repositorio, los pesos completos suman 56.823.261.843 parametros, mientras que la model card describe un nucleo de lenguaje de 35B parametros con 3B activados, mas 20B de embeddings n-gram y 2B de modulos MTP (Multi-Token Prediction). El repositorio ocupa 113,7 GB.

El modelo pertenece a la generacion Qwen4, cuya arquitectura combina atencion lineal (Gated DeltaNet) y atencion dispersa (Qwen Sparse Attention), con una ventana de contexto nativa de 1.048.576 tokens. Esta diseno busca reducir la huella de cache KV y acelerar la inferencia en secuencias largas, orientandolo a cargas de trabajo agenticas de horizonte largo, programacion y tareas profesionales sostenidas.

Su relevancia ahora radica en que combina eficiencia de inferencia (3B parametros activos), contexto de un millon de tokens y capacidad vision-lenguaje en un unico checkpoint compatible con Transformers, vLLM, SGLang y TokenSpeed. La madurez del modelo es baja en el momento de la consulta: el repositorio tiene 0 descargas y 0 likes, por lo que conviene verificar la procedencia antes de usarlo en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Hipotride: Gated DeltaNet (atencion lineal) + Qwen Sparse Attention, con MoE, embeddings n-gram y encoder de vision |
| Parametros totales | 56.823.261.843 (metadatos Hub); 35B nucleo LM + 20B embedding n-gram + 2B MTP segun model card |
| Parametros activos | 3B (8 expertos enrutados + 1 compartido sobre 256 expertos) |
| Longitud de contexto | 1.048.576 tokens nativos (1M) |
| Tipos de cuantizacion | No disponible (solo se distribuyen pesos safetensors sin cuantizar) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (Transformers) |

Especificaciones adicionales detalladas en la model card:

| Parametro | Valor |
|---|---|
| Dimension oculta | 2048 |
| Embedding de tokens | 248320 (con padding) |
| Embedding n-gram | 10.000.000 (bigramas/trigramas en la capa 2) |
| Numero de capas | 40 |
| Disposicion | 10 x (3 x (Gated DeltaNet -> MoE) -> 1 x (Qwen Sparse Attention -> MoE)) |
| Cabezas Gated DeltaNet | 32 para V y 16 para QK, dimension 128 |
| Cabezas Qwen Sparse Attention | 16 para Q y 2 para KV, dimension 256, RoPE 64 |
| Indexer | MQA con 4 cabezas Q y 1 cabeza K compartida, dimension 128 |
| Presupuesto de atencion dispersa | 512 bloques o 2048 tokens |
| Expertos MoE | 256 totales, 8 enrutados + 1 compartido, dimension intermedia 512 |
| Residual con puerta | 4 ramas, rango de cuello de botella 256 |
| MTP | 1 capa, entrenada con multiples pasos |
| Salida LM | 248320 (con padding) |

## Arquitectura y entrenamiento

El modelo es un LM causal con encoder de vision (pipeline image-text-to-text). La columna vertebral alterna bloques de Gated DeltaNet, un mecanismo de atencion lineal con 32 cabezas de valor y 16 de QK de dimension 128, con bloques de Qwen Sparse Attention, una atencion dispersa de 16 cabezas de consulta y 2 de clave-valor de dimension 256, con RoPE de dimension 64 y un indexer MQA (4 cabezas de consulta, 1 cabeza de clave compartida, dimension 128) que selecciona un presupuesto de 512 bloques o 2048 tokens. Cada bloque va seguido de una capa MoE de 256 expertos con 8 expertos enrutados mas 1 compartido y dimension intermedia de 512, lo que deja solo 3B parametros activos de los 35B del nucleo.

La innovacion principal es la combinacion de atencion lineal y dispersa, que reduce drasticamente la cache KV y permite una ventana nativa de 1.048.576 tokens con coste de inferencia bajo. Se anaden embeddings n-gram de 10 millones de entradas (bigramas y trigramas en la capa 2) para mejorar la calidad sin coste computacional extra, una residual con puerta de 4 ramas y rango 256, y un modulo MTP de 1 capa entrenado con multiples pasos que acelera la generacion (actualizado el 2026-12-07 sin modificar los pesos principales). La model card no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si se emplearon RLHF o DPO; solo indica que el modelo pasa por pre-entrenamiento y post-entrenamiento.

## Capacidades

- Generacion de texto multimodal: entrada de imagen y texto (pipeline image-text-to-text) con encoder de vision integrado.
- Razonamiento de horizonte largo y tareas agenticas multi-paso, con modos de esfuerzo de razonamiento separados y thinking mas conciso.
- Programacion y desarrollo de software, incluido desarrollo frontend, modelado 3D y desarrollo de videojuegos con herramientas profesionales.
- Comprension de graficos y diagramas (el benchmark ChartoGraphy figura en la model card).
- Eficiencia de tokens: menos rondas de interaccion y cadenas de pensamiento mas cortas.
- Contexto de 1.048.576 tokens nativo para documentos extensos y sesiones largas.
- Compatibilidad de despliegue con Transformers, vLLM, SGLang y TokenSpeed.
- Generacion acelerada mediante modulo MTP de 1 capa.
- Capacidad exacta de tool calling y function calling: no disponible en la informacion proporcionada.
- Idiomas soportados: no disponible.

## Casos de uso

- Asistentes agenticos de horizonte largo: el contexto de 1M tokens y las mejoras en eficiencia de tokens permiten mantener sesiones prolongadas con multiples round-trips sin reenviar el historial completo.
- Automatizacion de flujos profesionales (Work360-like): procesamiento de documentos y datos de negocio con razonamiento multi-paso y salida estructurada.
- Desarrollo frontend y prototipado visual: el pipeline image-text-to-text permite iterar sobre capturas de interfaz y codigo generado en el mismo bucle.
- Vision por computador aplicada a documentacion tecnica: lectura de diagramas, planos y graficos (evaluado en ChartoGraphy) para extraer informacion y generar resumenes o codigo.
- Analisis de repositorios grandes: con 1M de tokens se puede indexar un repositorio completo o una base de codigo extensa y responder preguntas sobre ella.
- Aplicaciones de analisis de imagen en produccion: clasificacion, descripcion y extraccion de informacion de imagenes con un unico modelo que tambien genera texto.
- Investigacion sobre arquitecturas hibridas: el modelo sirve como referencia reproducible para estudiar atencion lineal + dispersa y MoE ultra-disperso en entornos locales.
- Despliegue local self-hosted: al activar solo 3B parametros, es viable en GPUs de consumo o servidores de una sola GPU con vLLM o SGLang.

## Benchmarks y rendimiento

La model card incluye una imagen de resultados (`score.png`) sin valores numericos en el texto. Los benchmarks citados son Terminal Bench 4.1, FrontierCode-AA 2.0, AA-Briefcase v1.1, AutomationBench-AA (fuente: Artificial Analysis), APEX-Agents v1.1 (fuente: leaderboard de Mercor), Work360 (benchmark interno) y ChartoGraphy (con min_pixels 4096x32x32). No se han publicado resultados numericos de benchmarks en la informacion disponible; no es posible construir una tabla comparativa con valores.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial. Con 56,8B parametros totales en safetensors (113,7 GB en FP16/BF16), la carga completa requiere del orden de 114 GB solo de pesos; con solo 3B parametros activos, una cuantizacion agresiva (por ejemplo 4 bits) reduciria los pesos a unos 28-30 GB, pero las cifras exactas no estan publicadas.
- GPU recomendadas: no disponibles en la informacion proporcionada. Por tamano, un despliegue sin cuantizar requiere multiples aceleradores (por ejemplo, 2 x H100 80 GB o superior); con cuantizacion cabria en una A100 80 GB o H100 80 GB.
- GPU de consumo: no disponible oficialmente. El tamaño total de pesos impide cargar el modelo completo en GPUs de consumo de 24 GB sin cuantizar; con cuantizacion de 4 bits y offload podria ser viable en RTX 4090, pero no esta confirmado.
- Opciones de despliegue: Transformers, vLLM, SGLang y TokenSpeed (recomendados por el autor para produccion y alto throughput). Tambien se menciona la API gestionada Qwen Cloud con el nombre `qwen4-35b-a3b`.
- Latencia y throughput: no disponibles. El modulo MTP de 1 capa se actualizo para mejorar la velocidad de generacion.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Qwen4-35B-A3B (este) | 56,8B totales / 3B activos | 1.048.576 | Apache 2.0 | Hugging Face y Qwen Cloud |
| Qwen4-Max | No disponible | No disponible | No disponible | Mencionado en el blog de Qwen |
| Qwen3.8-Flash-Next | No disponible | No disponible | No disponible | Mencionado en la model card |

La model card menciona Qwen4-Max como el modelo insignia de la serie (ultra-disperso para aplicaciones agenticas de horizonte largo) y Qwen3.8-Flash-Next como el predecesor que introdujo la arquitectura Qwen4 en la comunidad. No se dispone de datos comparativos de otras alternativas de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- Repositorio con 0 descargas y 0 likes en el momento de la consulta: la procedencia y la calidad de los pesos no estan verificadas por la comunidad.
- El identificador del Hub (lingwy/Qwen4-35B-A3B) no coincide con una organizacion oficial de Qwen; conviene contrastar la integridad del checkpoint antes de usarlo.
- Riesgo de alucinacion inherente a modelos de lenguaje, agravado en tareas agenticas de multiples pasos.
- No se especifican sesgos conocidos ni composicion del conjunto de entrenamiento.
- Idiomas soportados no disponibles: no se puede garantizar calidad multilingue fuera del ingles.
- La ventana de 1M tokens no implica atencion uniforme sobre todo el contexto: la atencion dispersa usa un presupuesto de 512 bloques o 2048 tokens, lo que puede degradar la recuperacion de informacion muy distante.
- Licencia Apache 2.0 permite uso comercial, pero la ausencia de informacion sobre datos de entrenamiento impide evaluar obligaciones adicionales.
- Capacidades de tool calling y function calling no documentadas en la informacion disponible: hay que validarlas antes de desplegar agentes que dependan de ellas.
- La actualizacion del modulo MTP del 2026-12-07 cambia artefactos de generacion; no se garantiza compatibilidad con pipelines ya fijados a la version anterior.

## Enlaces

- Hugging Face: https://huggingface.co/lingwy/Qwen4-35B-A3B
- Blog Qwen4-Max: https://qwen.ai/blog?id=qwen4-max
- Qwen Cloud (servicio gestionado): https://www.qwencloud.com
- Qwen4-35B-A3B Overview en Qwen Cloud: https://www.qwencloud.com/models/qwen4-35b-a3b
- SGLang: https://www.sglang.io/
- Cookbook de Qwen4-35B-A3B en SGLang: https://docs.sglang.io/cookb (enlace truncado en la model card)
- Artificial Analysis: https://artificialanalysis.ai/
- Mercor APEX-Agents leaderboard: https://www.mercor.com/apex/apex-agents-leaderboard/
- Imagen de resultados de benchmarks: https://qianwen-res.oss-cn-beijing.aliyuncs.com/qwen4-35ba3b/score.png
