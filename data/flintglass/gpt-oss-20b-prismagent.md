# flintglass/GPT-OSS-20B-PrismAgent

## Resumen

GPT-OSS-20B-PrismAgent es un ajuste fino del modelo abierto `openai/gpt-oss-20b` desarrollado por el usuario flintglass. Se trata de un modelo de arquitectura Mixture-of-Experts (MoE) con 20.914.757.184 parámetros totales y aproximadamente 3.600 millones de parámetros activos por token, según declara el autor. El objetivo del ajuste es especializar el modelo base en tareas de agentes: tool calling, function calling, generación de salida estructurada conforme a JSON Schema, text-to-SQL y generación de código.

El modelo se entrena exclusivamente mediante RLVR (Reinforcement Learning with Verifiable Rewards) con GRPO y PPO-clipped, sin SFT sintético ni destilación de modelos propietarios. Cada rollout se puntúa con cuatro verificadores deterministas de ejecución: validación AST de llamadas a herramientas en formato Harmony, validación estricta con `jsonschema`, ejecución real en SQLite y ejecución de tests unitarios de Python en subproceso aislado. El autor reporta una mejora media de +7,56 puntos en una batería de cinco benchmarks (4.775 tareas) respecto al modelo base, con una reducción del 61% en tokens de salida.

Es relevante ahora porque combina una licencia Apache-2.0 con pesos BF16 nativos (los 336 tensores LoRA de atención y expertos MoE se han fusionado y desquantizado desde MXFP4), lo que facilita su despliegue en producción y su uso comercial sin restricciones adicionales. Además, se publican cuantizaciones GGUF en un repositorio separado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (MoE), clase `GptOssForCausalLM` |
| Parametros totales | 20.914.757.184 (21B aprox.) |
| Parametros activos | 3.6B aprox. (según model card) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16 nativo; GGUF Q4_K_M, Q5_K_M, Q6_K (repo separado) |
| Idiomas soportados | en, multilingual |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (BF16) y GGUF |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura MoE del `openai/gpt-oss-20b` base: un transformer con capas de atención y capas de expertos con tres matrices por experto (`w1`, `w2`, `w3`). El ajuste se aplica mediante LoRA sobre los tensores de atención y de expertos MoE (336 tensores en total), que posteriormente se fusionan en los pesos base y se desquantizan de MXFP4 a BF16 nativo. El resultado es un checkpoint limpio en safetensors BF16, verificado en GPU sin NaN y con validación de BFCL en vivo según el autor.

El entrenamiento es puramente on-policy con RLVR: se usa GRPO con recorte tipo PPO y no se emplea SFT sintético ni destilación de modelos propietarios. La señal de recompensa proviene de cuatro verificadores deterministas: (1) validación AST de llamadas a herramientas en el formato Harmony nativo de OpenAI (`to=functions.<name>...<|message|>{...}<|call|>`), incluida la abstención dura cuando no procede llamar a una herramienta; (2) validador estricto con la librería `jsonschema` sobre esquemas Draft-4/7/2020-12; (3) motor de ejecución SQLite en memoria con equivalencia de conjuntos de resultados normalizados tras DDL, INSERT y SELECT; y (4) ejecución de tests unitarios de Python en subproceso aislado. No se detalla el volumen de tokens de entrenamiento ni la composición exacta del dataset.

## Capacidades

- Generación de texto y razonamiento general, heredados del modelo base.
- Tool calling y function calling en formato Harmony nativo de OpenAI, con validación AST de las llamadas.
- Abstención dura: el modelo aprende a no invocar herramientas cuando la petición es irrelevante (`live_irrelevance`).
- Salida estructurada conforme a JSON Schema (Draft-4, Draft-7 y 2020-12) con validación estricta.
- Text-to-SQL: generación de consultas SQL ejecutables y verificación de equivalencia de resultados en SQLite.
- Generación de código Python con capacidad de pasar tests unitarios (HumanEval+, MBPP+).
- Soporte de agentes y razonamiento multi-paso, orientado a pipelines de herramientas.
- Capacidades multilingües declaradas, aunque la evaluación se centra en inglés.
- Modo de razonamiento configurable mediante el parámetro `reasoning_effort` (el autor evalúa con `"low"`).

## Casos de uso

- Atención al cliente automatizada con agentes: el modelo puede emitir llamadas a funciones estructuradas (consultar pedidos, abrir tickets, consultar estado) con abstención cuando la consulta no requiere herramienta, lo que reduce llamadas erróneas en producción.
- Orquestación de agentes en pipelines de CI/CD: la mejora en BFCL Live (`live_simple` +56,98 pts, `live_multiple` +50,80 pts) lo hace adecuado para enrutar peticiones a herramientas de build, test o despliegue con baja tasa de errores de esquema.
- Generación de salida estructurada para APIs: con un 97,20% de cumplimiento estricto de JSON Schema, encaja en backends que exigen respuestas válidas contra un esquema fijo (formularios, extracción de datos, configuración).
- Text-to-SQL en asistentes de analítica: genera consultas SQL verificadas por ejecución real en SQLite, útil para interfaces de consulta en lenguaje natural sobre bases de datos relacionales.
- Asistente de código en entornos de desarrollo: HumanEval+ al 87,20% con una reducción del 54% en tokens de salida, lo que abarata la integración en editores o revisiones automáticas de parches.
- Enrutamiento y clasificación con herramientas: la capacidad de abstención (`live_irrelevance` 73,13%) permite usarlo como primer filtro que decide si una petición necesita invocar una función o responder directamente.
- Despliegue local con cuantización GGUF: las versiones Q4_K_M, Q5_K_M y Q6_K permiten ejecutar el modelo en estaciones de trabajo sin GPU de datacenter para prototipos de agentes.

## Benchmarks y rendimiento

Resultados reportados por el autor con decodificación greedy (`temperature=0.0`, `reasoning_effort="low"`, token de parada Harmony `<|return|>`):

| Benchmark | Tareas | Base `openai/gpt-oss-20b` | PrismAgent | Delta | Tokens medios (base -> PrismAgent) |
|---|---:|---:|---:|---:|---:|
| BFCL Live Overall | 2.233 | 42,10% | 74,83% | +32,73 pts | 241,8 -> 67,3 |
| BFCL Live Macro Avg (5 cat.) | 2.233 | 40,75% | 69,53% | +28,78 pts | no disponible |
| JSONSchema Strict | 1.000 | 93,20% | 97,20% | +4,00 pts | 126,7 -> 55,2 |
| SQLite Live Execution | 1.000 | 80,20% | 80,90% | +0,70 pts | 66,5 -> 49,5 |
| HumanEval+ (EvalPlus) | 164 | 86,59% | 87,20% | +0,61 pts | 340,0 -> 156,7 |
| MBPP+ (EvalPlus) | 378 | 76,72% | 76,46% | -0,26 pts | 284,9 -> 88,2 |
| Media 5 benchmarks | 4.775 | 75,76% | 83,32% | +7,56 pts | 212,0 -> 83,4 |

Desglose por categoría de BFCL Live:

| Categoría | Tareas | Base | PrismAgent | Delta |
|---|---:|---:|---:|---:|
| `live_simple` | 258 | 20,54% | 77,52% | +56,98 pts |
| `live_multiple` | 1.053 | 25,36% | 76,16% | +50,80 pts |
| `live_parallel` | 16 | 43,75% | 62,50% | +18,75 pts |
| `live_parallel_multiple` | 24 | 45,83% | 58,33% | +12,50 pts |
| `live_irrelevance` (abstención) | 882 | 68,25% | 73,13% | +4,88 pts |

No se han publicado resultados de benchmarks adicionales (MMLU, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 42 GB solo para pesos (21B parámetros x 2 bytes), más overhead de contexto y caché KV.
- VRAM estimada en GGUF Q4_K_M: del orden de 12-14 GB para pesos, según el tamaño típico de una cuantización de 21B; Q5_K_M y Q6_K requieren algo más.
- GPU recomendadas para BF16: A100 80 GB, H100 80 GB o configuraciones multi-GPU. En una RTX 4090 (24 GB) no cabe en BF16 sin cuantización.
- GPU de consumo: cabe en RTX 4090, RTX 3090 o similares con cuantización Q4_K_M o Q5_K_M vía llama.cpp u Ollama; en Q6_K puede requerir 24 GB o más.
- Opciones de despliegue: `transformers` (BF16 nativo), vLLM (`--tool-call-parser openai`), llama.cpp, Ollama y LM Studio mediante los GGUF del repo `flintglass/GPT-OSS-20B-PrismAgent-GGUF`.
- Latencia y throughput: el autor reporta una reducción del 63% en tokens de salida medios (2,7x más rápido en generación de agentes), pero no publica cifras absolutas de latencia ni tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parámetros | Activos | Contexto | Licencia | Notas |
|---|---|---|---|---|---|
| `flintglass/GPT-OSS-20B-PrismAgent` | 20,9B | 3,6B aprox. | no disponible | Apache-2.0 | Ajuste RLVR para agentes y salida estructurada |
| `openai/gpt-oss-20b` | 21B aprox. | 3,6B aprox. | no disponible | Apache-2.0 | Modelo base; BFCL Live 42,10%, JSONSchema 93,20% |
| Alternativas de 20-30B para agentes | no disponible | no disponible | no disponible | no disponible | No se dispone de datos comparables en la información proporcionada |

La comparación directa más fiable es contra el modelo base, del que se dispone de resultados en la misma batería de evaluación. No se han proporcionado datos de otros modelos de la misma categoría para una comparativa más amplia.

## Limitaciones y advertencias

- Los benchmarks son autoinformados por el autor y no se han replicado de forma independiente; conviene tratarlos con cautela.
- El modelo se ha evaluado principalmente en inglés; el soporte multilingüe está declarado pero no cuantificado.
- No se especifica la longitud de contexto soportada, lo que limita la planificación de despliegues con ventanas largas.
- El ajuste se centra en tool calling, JSON Schema, SQL y código; el rendimiento en otras tareas (razonamiento general, matemáticas, conocimiento factual) no se ha medido y podría haberse degradado respecto al base.
- Riesgo de alucinación inherente a los modelos de lenguaje, especialmente en llamadas a herramientas con parámetros ambiguos; la abstención mejora pero no elimina los errores (`live_irrelevance` al 73,13%).
- La licencia Apache-2.0 permite uso comercial, pero el modelo base y los datos de entrenamiento subyacentes pueden tener sus propias condiciones; conviene revisar la licencia del `openai/gpt-oss-20b`.
- El entrenamiento RLVR con verificadores deterministas puede sobreajustar el modelo a los formatos exactos evaluados (Harmony, JSON Schema, SQLite, tests de Python), con posible pérdida de generalización fuera de esos formatos.
- El repo tiene 288 descargas y 0 likes en el momento de la consulta; el ecosistema de validación externa es aún muy reducido.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/flintglass/GPT-OSS-20B-PrismAgent
- Cuantizaciones GGUF: https://huggingface.co/flintglass/GPT-OSS-20B-PrismAgent-GGUF
- Colección Prism Open-Source Agent & RAG Stack: https://huggingface.co/collections/flintglass/flintglass-prism-open-agent-and-rag-stack-6b0df22104aefbb7e8d4fe11
- Modelo base: https://huggingface.co/openai/gpt-oss-20b
