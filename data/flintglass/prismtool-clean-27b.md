# flintglass/PrismTool-Clean-27B

## Resumen

PrismTool-Clean-27B es un modelo de lenguaje denso de 27.781 millones de parámetros especializado en function calling, tool use y abstención (abstention) ante llamadas inválidas, desarrollado por Flintglass Labs. Se construye como un fine-tuning del modelo base Qwen/Qwen3.8-27B, también bajo licencia Apache-2.0, y se entrena mediante GRPO (RLVR) con rango 32 exclusivamente sobre el corpus sintético propio flintglass/PrismTool-Clean-Corpus, sin datos de terceros ni datasets con licencias restrictivas.

El modelo resuelve un problema concreto en pipelines de agentes: no solo generar llamadas a herramientas sintácticamente válidas, sino también abstenerse correctamente cuando falta un parámetro obligatorio o cuando la acción solicitada no está soportada por el esquema. Esta capacidad de abstención es la que el autor destaca frente al modelo base, con una mejora de 2,21 puntos en exactitud de abstención sobre un test sintético disjunto.

Es relevante ahora porque combina tres características poco habituales en modelos de su tamaño: licencia Apache-2.0 limpia de extremo a extremo (base, datos y fine-tuning), un enfoque de entrenamiento por RL verificable (RLVR) y una evaluación con decodificación idéntica entre base y modelo entrenado. El contexto, la composición exacta del dataset y los detalles de arquitectura interna del base no se detallan en la información disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (heredada de Qwen/Qwen3.8-27B; detalles internos no disponibles) |
| Parametros totales | 27.781.427.952 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF Q4_K_M, Q5_K_M, Q6_K (repo separado); safetensors en precisión original |
| Idiomas soportados | en (inglés) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors; GGUF en flintglass/PrismTool-Clean-27B-GGUF |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.8-27B, un transformer denso de 27,78 mil millones de parámetros, y se ajusta mediante GRPO (Group Relative Policy Optimization) con verificación programática de recompensas, es decir, RLVR (Reinforcement Learning with Verifiable Rewards), con rango 32. El entrenamiento utiliza exclusivamente el split de entrenamiento de flintglass/PrismTool-Clean-Corpus, compuesto por 5.000 tareas sintéticas verificadas por esquema y por verificación ciega, distribuidas en cinco categorías: llamada única, llamadas en paralelo, desambiguación con distractores, abstención por parámetro obligatorio ausente y abstención por acción no soportada.

El checkpoint final corresponde al paso 40, seleccionado estrictamente sobre el split de validación (n = 500), donde alcanza un 100,00% de exactitud. La evaluación comparativa entre base y modelo entrenado se realizó una única vez sobre el split de test (n = 500) con decodificación greedy idéntica (temperature=0,0, max_tokens=512, enable_thinking=False). El corpus de test tiene dominios disjuntos de train y validación, pero comparte la misma pipeline de generación sintética, lo que constituye una limitación metodológica declarada por el propio autor. No se especifican el número de tokens de entrenamiento ni la composición detallada del corpus más allá de las cinco categorías citadas.

## Capacidades

- Generación de llamadas a funciones (function calling) en formato JSON válido, con soporte para llamadas únicas y llamadas en paralelo.
- Abstención explícita ante parámetros obligatorios ausentes y ante acciones no soportadas por el esquema de herramientas.
- Desambiguación entre herramientas candidatas cuando el prompt incluye distractores.
- Integración en flujos de agentes de un solo paso con salida estructurada verificable.
- Generación de texto conversacional (pipeline text-generation), aunque el foco del ajuste es el uso de herramientas.
- Capacidad multilingüe limitada al inglés según la model card.
- No se documentan capacidades de visión, audio, modo thinking explícito ni razonamiento multi-paso autónomo más allá de la selección de herramienta.

## Casos de uso

- Orquestación de agentes con esquemas estrictos: el modelo puede recibir un conjunto de herramientas en formato JSON Schema y emitir la llamada correcta o abstenerse si el prompt no encaja, lo que evita ejecuciones erróneas en producción.
- Pasarelas de herramientas con validación previa: antes de invocar una API real, se usa el modelo para decidir si la petición del usuario es ejecutable; su tasa de abstención del 99,45% en el test sintético reduce llamadas fallidas.
- Enrutamiento de intenciones en asistentes conversacionales: dado un catálogo de funciones (consulta de pedidos, cancelaciones, devoluciones), el modelo selecciona la función y extrae argumentos en una sola pasada con decodificación greedy.
- Generación de trazas de entrenamiento para otros modelos: al producir llamadas JSON válidas y abstenerse de forma consistente, sirve como generador de datos sintéticos de alta precisión para destilar modelos menores.
- Automatización de back office con APIs internas: integrado en pipelines de CI/CD o en servicios de mensajería, transforma lenguaje natural en invocaciones verificables contra esquemas OpenAPI.
- Evaluación de robustez de esquemas: al exponerlo a esquemas con parámetros opcionales y obligatorios mezclados, se detectan ambigüedades de diseño en las definiciones de herramientas antes de desplegarlas.
- Despliegue en entornos con requisitos de licencia laxa: al ser Apache-2.0 de extremo a extremo (base, datos y ajuste), puede incorporarse a productos comerciales sin obligaciones de atribución adicionales más allá de las de Apache-2.0.

## Benchmarks y rendimiento

Resultados declarados por el autor sobre test sintético disjunto (n = 500), decodificación greedy idéntica entre base y modelo entrenado:

| Modelo | Modo de evaluacion | Overall exact | Tool call exact | Abstention exact | JSON valido | Tokens medios |
|---|---|---:|---:|---:|---:|---:|
| Qwen/Qwen3.8-27B (base) | Greedy identico, max 512 | 98,80% | 99,69% | 97,24% | 100,00% | 120,0 |
| PrismTool-Clean-27B | Greedy identico, max 512 | 99,60% | 99,69% | 99,45% | 100,00% | 120,7 |
| Delta vs base | — | +0,80 pts | 0,00 pts | +2,21 pts | 0,00 pts | +0,7 |

Baselines de referencia no ajustados, ejecutados vía OpenRouter API sobre el mismo test (n = 500):

| Modelo | Overall exact | Tool call exact | Abstention exact | JSON valido |
|---|---:|---:|---:|---:|
| Gemma-4-31B-IT (generador del corpus) | 100,00% | 100,00% | 100,00% | 100,00% |
| GPT-OSS-120B (verificador ciego) | 98,80% | 99,06% | 98,34% | 100,00% |
| Qwen3.8-27B (referencia OpenRouter) | 98,00% | 99,06% | 96,13% | 99,80% |
| DeepSeek-V3.2 | 95,80% | 99,37% | 89,50% | 100,00% |
| Qwen3.6-35B-A3B | 93,60% | 94,04% | 92,82% | 96,40% |

Advertencia del autor: los baselines vía OpenRouter se ejecutaron con reasoning.effort="low" y max_tokens=2800, mientras que base y modelo entrenado se evaluaron en local con decodificación greedy no-thinking y max_tokens=512, por lo que la comparación entre filas no es estrictamente homogénea. No se han publicado resultados en benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en precisión original (safetensors, ~56,5 GB de repo): aproximadamente 56-60 GB, requiere GPU de 80 GB (A100, H100) o reparto multi-GPU.
- Cuantización GGUF Q4_K_M: en torno a 16-17 GB, cabe en una RTX 4090 (24 GB) o RTX 3090 (24 GB).
- Cuantización GGUF Q5_K_M: en torno a 19-21 GB, ajustada en GPUs de 24 GB con contexto moderado.
- Cuantización GGUF Q6_K: en torno a 22-24 GB, al límite de una RTX 4090; puede requerir offload parcial de capas a CPU.
- Despliegue recomendado: llama.cpp u Ollama para GGUF; vLLM o TGI para safetensors en A100/H100. No se documentan latencia ni throughput medidos.
- Para cargas de agentes con muchas llamadas concurrentes, se recomienda vLLM con safetensors en H100 o A100 80 GB por su gestión de batching continuo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| PrismTool-Clean-27B | 27,78B denso | no disponible | Function calling y abstención vía RLVR | Apache-2.0 | Hugging Face (safetensors + GGUF) |
| Qwen/Qwen3.8-27B (base) | 27,78B denso | no disponible | Modelo generalista | Apache-2.0 | Hugging Face |
| Qwen3.6-35B-A3B | 35B totales, 3B activos (MoE) | no disponible | Modelo generalista MoE | no disponible en la información | Hugging Face |
| DeepSeek-V3.2 | no disponible | no disponible | Modelo generalista | no disponible en la información | API / pesos según versión |

La comparación directa con alternativas especializadas en function calling de tamaño similar no está disponible en la información proporcionada. El modelo base Qwen3.8-27B es el competidor más relevante, ya que el ajuste solo aporta mejoras medibles en abstención (+2,21 pts) manteniendo el resto de métricas.

## Limitaciones y advertencias

- Evaluación exclusivamente sobre un test sintético generado por la misma pipeline que el corpus de entrenamiento; los resultados no garantizan generalización a esquemas de herramientas reales ni a dominios fuera de la distribución sintética.
- El propio autor advierte que Gemma-4-31B-IT generó el corpus y GPT-OSS-120B lo verificó de forma ciega, lo que introduce un posible sesgo de estilo y de criterio de verificación en los datos.
- Idioma limitado al inglés según la model card; el rendimiento en castellano u otros idiomas no está evaluado.
- Longitud de contexto no documentada; no se recomienda asumir ventanas largas sin verificación empírica.
- Riesgo de alucinación en argumentos de herramientas no cubiertos por el corpus de entrenamiento, especialmente en esquemas con anidamiento profundo o tipos complejos.
- Aunque la licencia es Apache-2.0, conviene revisar las condiciones del modelo base Qwen3.8-27B y del corpus sintético antes de uso comercial, así como las obligaciones de atribución de Apache-2.0.
- No se publican benchmarks estándar de razonamiento, código o matemáticas; el modelo no debe evaluarse como generalista a partir de los datos de la model card.
- Sin métricas de latencia ni throughput; el dimensionamiento para producción debe hacerse con pruebas propias.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/flintglass/PrismTool-Clean-27B
- Cuantizaciones GGUF: https://huggingface.co/flintglass/PrismTool-Clean-27B-GGUF
- Corpus de entrenamiento: https://huggingface.co/datasets/flintglass/PrismTool-Clean-Corpus
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
