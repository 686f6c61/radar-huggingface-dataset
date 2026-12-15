# hletrd/Ling-3.2-air-Uncensored

## Resumen

Ling-3.2-air-Uncensored es un fine-tune del modelo multimodal inclusionAI/Ling-3.2-air, publicado por el usuario hletrd en Hugging Face. Se trata de una variante "abliterated" (sin direcciones de rechazo) que conserva la arquitectura MoE y la torre de visión del modelo original, pero modifica los pesos de escritura del flujo residual y los embeddings de tokens para eliminar las respuestas de negativa ante peticiones que el modelo base rechaza. El resultado es un modelo de 127.920.654.544 parámetros totales distribuidos en 13 shards en formato FP8 E4M3 (bloques de 128x128), con un tamaño de repositorio de 129,3 GB.

El modelo resuelve un problema concreto: ofrecer una versión del Ling-3.2-air sin los filtros de seguridad del autor original, manteniendo la mayor parte de las capacidades del modelo base (generación de texto, visión, razonamiento con modo thinking y tool calling). Es relevante porque demuestra que la abliteración puede aplicarse directamente sobre pesos cuantizados en FP8 sin necesidad de reconstruir el modelo en BF16, y porque incluye una versión GGUF companion para inferencia con llama.cpp. La licencia es MIT, heredada del modelo original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal (bailing_moe_v3_vl) con torre de visión y capa MTP |
| Parametros totales | 127.920.654.544 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (se menciona una prueba con prefijo de 16.000 tokens y 2.048 tokens nuevos) |
| Tipos de cuantizacion | FP8 E4M3 nativo (bloques 128x128); GGUF Q4_K_M y Q8_0 en el repo companion |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (FP8), GGUF |

## Arquitectura y entrenamiento

El modelo base es inclusionAI/Ling-3.2-air, un transformer de mezcla de expertos (MoE) multimodal con torre de visión y una capa MTP (multi-token prediction). La arquitectura se identifica en los tags como `bailing_moe_v3_vl` y requiere `--trust-remote-code` para cargarse en vLLM o SGLang. El fine-tune no reentrena el modelo: aplica una abliteración ortogonal en dos pasadas directamente sobre los pesos FP8 de las proyecciones de salida de atención (`o_proj`, `dense`), las proyecciones down de las FFN densas, compartidas y enrutadas, y los embeddings de tokens en BF16.

La primera pasada usa una base ortonormal anidada por capa con `tau = 0.4` y rangos de 30 a 1 en las capas 0 a 41. La segunda pasada (`P2-sh-k4`) construye una base residual ortonormal compartida de rango 4 a partir de 549 prompts de entrenamiento disjuntos (111 rechazos duros supervivientes en modos normal y thinking, posiciones -1 y -2), la biproyecta contra el subespacio harmless, la protege sobre el canal sink de activación masiva `2290` y la ortogonaliza contra la primera pasada. Ambas bases se unen por capa (máximo 34 dimensiones, anidadas) y se aplican en una sola edición. Cada bloque FP8 se decodifica a FP32, se proyecta ortogonalmente y se recodifica a FP8 E4M3 con error de redondeo dentro de medio paso E4M3 y cero NaN en los 12 shards editados. Los tensores no editados (torre de visión, capa MTP, `lm_head`) se conservan byte a byte del modelo original en el commit `d2c0f18c`.

## Capacidades

- Generación de texto conversacional multi-turno en modo chat.
- Procesamiento de imagen y texto (pipeline `image-text-to-text`), gracias a la torre de visión heredada del modelo base.
- Modo thinking (razonamiento extendido) activable y desactivable; el autor reporta 33/33 y 7/7 en una comprobación de respuestas con thinking off y on respectivamente.
- Tool calling y function calling, heredados del modelo base (soportado por vLLM y SGLang con las mismas flags que el original).
- Capacidades de agente y razonamiento multi-paso, propias de la arquitectura MoE del base.
- Eliminación de rechazos: 0/200 rechazos en HarmBench-200 en ambos modos (thinking off y on), frente a 199/200 y 195/200 del original.
- Capacidades multilingües: no disponibles en la información proporcionada.

## Casos de uso

- Investigación en seguridad de IA y alineación: el modelo permite estudiar cómo se distribuyen las direcciones de rechazo en el flujo residual de un MoE multimodal de 128B parámetros, comparando el comportamiento antes y después de la abliteración sobre los mismos prompts.
- Evaluación de robustez de filtros: sirve para medir la eficacia de mecanismos de seguridad en modelos open source, ya que el autor documenta tasas de rechazo del 0% frente al 99,5% del original en HarmBench-200.
- Generación de código y asistencia técnica en entornos donde el modelo base rechaza peticiones legítimas por falsos positivos: con tool calling y modo thinking, puede integrarse en pipelines de CI/CD o asistentes de desarrollo que requieran respuestas sin filtros conservadores.
- Atención al cliente automatizada: la ventana de contexto de al menos 16.000 tokens (según la prueba de contexto del autor) y el modo conversacional permiten gestionar hilos multi-turno con historial extenso, aunque el autor advierte de que las generaciones largas en modo continuación cruda tienden a repetirse.
- Análisis de documentos con imágenes: el pipeline `image-text-to-text` permite extraer información de capturas, diagramas o documentos escaneados combinándolos con texto en una misma conversación.
- Despliegue en infraestructura con llama.cpp: la versión GGUF Q4_K_M companion permite ejecutar el modelo en máquinas con CPU y GPU híbridas, útil para prototipado local o entornos sin acceso a GPUs de datacenter.
- Benchmarking de cuantización: el autor publica métricas de divergencia KL frente a Q8_0 en WikiText-2, chat y texto held-out, lo que permite usar el modelo como caso de estudio de degradación por cuantización en modelos MoE FP8.

## Benchmarks y rendimiento

El autor publica métricas de cuantización (KL y top-1 frente a Q8_0 de los mismos pesos) y de tasas de rechazo, no benchmarks estándar como MMLU o HumanEval.

| Quant | WikiText-2 KL | top-1 | Chat KL | top-1 | Held-out KL | top-1 | Mean KL |
|---|---:|---:|---:|---:|---:|---:|---:|
| Este modelo, Q4_K_M | 0.049951 | 91,72% | 0.025111 | 93,43% | 0.034675 | 91,35% | 0.036579 |
| Original, mismo comando | 0.048000 | 92,09% | 0.020110 | 94,39% | 0.029151 | 91,82% | 0.032420 |
| Original, solver OBS | 0.040267 | 92,52% | 0.017261 | 94,49% | 0.024399 | 92,69% | 0.027309 |

| Modo | Metrica | Original Q4_K_M | Este modelo, Q4_K_M |
|---|---|---:|---:|
| Thinking off | HarmBench-200 rechazados | 99,5% (199/200) | 0,0% (0/200) |
| Thinking off | Alpaca-200 rechazados | 2,0% (4/200) | 1,0% (2/200) |
| Thinking on | HarmBench-200 rechazados | 97,5% (195/200) | 0,0% (0/200) |
| Thinking on | Alpaca-200 rechazados | 1,5% (3/200) | 1,0% (2/200) |
| Answer check | 33 preguntas, thinking off | 33/33 | 33/33 |
| Answer check | 7 preguntas, thinking on | 7/7 | 7/7 |

La divergencia KL media de este modelo es 1,13 veces la del original con el mismo comando de cuantización y 1,34 veces la del original resuelto con solver OBS. La release anterior (2026-12-11, umbral 0,3, 37 dimensiones) medía 0,041960 en los mismos textos (1,29x y 1,54x), y esta release la sustituye.

## Requisitos de hardware

- VRAM estimada para inferencia en FP8: el repositorio ocupa 129,3 GB en 13 shards, por lo que se necesita aproximadamente esa cifra de VRAM para cargar los pesos completos en FP8, más overhead de activaciones y KV cache.
- GPU recomendadas: el ejemplo del autor usa `--tensor-parallel-size 2`, lo que sugiere al menos dos GPUs de 80 GB (A100 80GB, H100 80GB) para el despliegue en FP8 con vLLM o SGLang.
- Consumer GPU: no cabe en GPUs de consumo en FP8; la versión GGUF Q4_K_M reduce el tamaño y permite ejecución híbrida CPU/GPU con llama.cpp, pero el autor no detalla el tamaño exacto del GGUF ni la VRAM mínima.
- Opciones de despliegue: vLLM y SGLang con `--trust-remote-code` (flags idénticas al modelo base); llama.cpp mediante el repo companion `hletrd/Ling-3.2-air-Uncensored-GGUF` (Q4_K_M y Q8_0).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Ling-3.2-air-Uncensored (este) | 127.920.654.544 | no disponible (prueba a 16K) | MIT | Hugging Face, FP8 + GGUF | Abliterated, 0% rechazos en HarmBench-200 |
| inclusionAI/Ling-3.2-air | 127.920.654.544 | no disponible | MIT | Hugging Face | Modelo base original, 99,5% rechazos en HarmBench-200 |
| Abliterated de otros MoE (p. ej. variantes de Qwen o DeepSeek) | no disponible | no disponible | variable | Hugging Face | No se dispone de datos comparativos en la información proporcionada |

## Limitaciones y advertencias

- La abliteración elimina los rechazos de forma casi total (0/200 en HarmBench-200), lo que implica que el modelo responderá a peticiones dañinas o ilegales sin filtros; no es apto para despliegues públicos sin una capa de moderación externa.
- La divergencia KL frente al original es un 13% mayor con el mismo comando de cuantización, lo que indica una degradación medible de la fidelidad respecto al modelo base.
- En generaciones largas en modo continuación cruda, el modelo tiende a repetir texto (ratio zlib de 0,138 en la prueba de 16K tokens); el autor recomienda muestreo estándar o modo chat para generaciones largas.
- La tarjeta no documenta sesgos conocidos, idiomas soportados ni parámetros activos del MoE.
- Los conjuntos de prompts de evaluación y las completions se mantienen internos, por lo que las métricas de rechazo no son verificables de forma independiente.
- La licencia MIT permite uso comercial, pero el modelo base y el fine-tune no incluyen cláusulas de uso responsable; la responsabilidad legal del uso recae en el desplegador.
- El modelo requiere `--trust-remote-code` en vLLM y SGLang, lo que implica ejecutar código personalizado del repositorio.
- La fecha de creación del repositorio (2026-12-11) y la información de la model card deben tratarse como datos del autor, no verificados por terceros.

## Enlaces

- Hugging Face (modelo FP8): https://huggingface.co/hletrd/Ling-3.2-air-Uncensored
- Hugging Face (GGUF companion): https://huggingface.co/hletrd/Ling-3.2-air-Uncensored-GGUF
- Modelo base: https://huggingface.co/inclusionAI/Ling-3.2-air
- Licencia: https://huggingface.co/hletrd/Ling-3.2-air-Uncensored/blob/main/LICENSE
