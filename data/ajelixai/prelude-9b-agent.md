# AjelixAI/prelude-9b-agent

## Resumen

Prelude-9B-Agent es un modelo de lenguaje denso de 9.090 millones de parámetros desarrollado por AjelixAI como un fine-tune de `openeurollm/prelude-base`, un modelo base con arquitectura Qwen3 densa. Se distribuye bajo licencia Apache 2.0, lo que permite uso comercial sin restricciones de atribución más allá de las habituales de dicha licencia. El modelo está orientado a tareas de agente: razonamiento paso a paso, generación de código y llamada estructurada a funciones (tool calling).

Su propuesta diferencial es el modo dual de inferencia: mediante el parámetro `enable_thinking` del chat template se puede activar o desactivar el razonamiento explícito con etiquetas think por petición, sin necesidad de cargar dos modelos distintos. Dispone de una ventana de contexto verificada de 65.536 tokens (64K) y un RoPE nativo que soporta hasta 262.144 tokens. El modelo está publicado en dos repositorios: pesos en safetensors BF16 y cuantizaciones GGUF (Q4_K_M, Q6_K y Q8_0).

La relevancia actual del modelo radica en que combina en un único checkpoint de 9B capacidades que habitualmente requieren modelos más grandes: razonamiento con presupuesto de tokens configurable, tool calling con formato JSON estructurado y un rendimiento competitivo en benchmarks de matemáticas, código y función calling frente a alternativas de tamaño similar como Qwen3-8B, Ministral-3-8B-IT o Granite-3.3-8B-IT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (arquitectura Qwen3) |
| Parametros totales | 9.093.567.488 (9,09B) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 65.536 tokens verificados (64K); RoPE nativo hasta 262.144 tokens |
| Tipos de cuantizacion | BF16 (safetensors); GGUF Q4_K_M, Q6_K y Q8_0 disponibles en repositorio separado |
| Idiomas soportados | Ingles (segun metadatos y model card) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (BF16, ~17 GiB) y GGUF |

## Arquitectura y entrenamiento

El modelo emplea una arquitectura transformer densa heredada del base `openeurollm/prelude-base`, que a su vez sigue el diseño Qwen3. Con 9,09B de parámetros y pesos en BF16 de aproximadamente 17 GiB, se trata de un modelo denso sin mezcla de expertos, por lo que todos los parámetros participan en cada token generado. El control de razonamiento se implementa mediante `chat_template_kwargs={"enable_thinking": True | False}`, que activa o desactiva la generación de etiquetas think dentro de la conversación. El formato de llamada a herramientas es `<tool_call>{"name": ..., "arguments": {...}}</tool_call>` en variante `qwen3_json`.

La información disponible no detalla el número de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas de RLHF, DPO u otras fases de alineación. Tampoco se documentan innovaciones como decodificación especulativa o atención lineal. La model card sí incluye recomendaciones de muestreo: advierte de que la decodificación greedy (`temperature=0.0`) con razonamiento activado puede provocar bucles repetitivos en las etiquetas think, y recomienda `temperature=0.6, top_p=0.95, top_k=20, presence_penalty=0.3`, ajuste que en MMLU-Pro con presupuesto de 8K elevó el cierre limpio de las etiquetas think del 79,7% al 92,3% y la precisión en 5,4 puntos.

## Capacidades

- Generación de texto en inglés con razonamiento paso a paso opcional (modo thinking activable por petición).
- Razonamiento matemático: resolución de problemas de competición y aritmética compleja (GSM8K, MATH-500, AIME 2024).
- Generación de código: HumanEval, HumanEval+, MBPP y MBPP+ evaluados con EvalPlus.
- Tool calling y function calling estructurado en formato JSON (`qwen3_json`), con soporte de llamadas simples, múltiples y detección de irrelevancia.
- Modo agente con razonamiento multi-paso y capacidad de abstención cuando la herramienta solicitada no es relevante.
- Contexto largo verificado hasta 64K tokens con recuperación needle-in-a-haystack del 100%.
- Modo dual de inferencia: respuestas directas sin razonamiento explícito o cadenas de pensamiento con etiquetas think.
- Instrucciones complejas: IFEval con 73,86% en modo estricto y 75,18% en modo laxo.
- No se documentan capacidades de visión, audio ni multilingüismo más allá del inglés.

## Casos de uso

- Agentes de automatización con herramientas: el modelo puede decidir cuándo invocar una función externa, encadenar varias llamadas y abstenerse cuando la petición no requiere herramienta, gracias a su BFCL v3 de 90,22% sobre 900 pruebas.
- Asistentes de soporte técnico con contexto largo: con 64K tokens verificados y recuperación needle-in-a-haystack del 100%, puede manejar conversaciones multi-turno con documentación extensa adjunta sin perder información intermedia.
- Generación de código en pipelines de CI/CD: HumanEval de 74,4% y MBPP de 75,9% permiten usarlo como generador de parches o tests, integrándolo vía vLLM o TGI para peticiones con latencia controlada.
- Razonamiento matemático en herramientas educativas: GSM8K de 90,98% y MATH-500 de 69,40% lo hacen adecuado para resolución guiada de problemas con explicación paso a paso activando `enable_thinking=True`.
- Enrutamiento y clasificación de intenciones con salida estructurada: el formato JSON de tool calling permite usarlo como clasificador de peticiones en sistemas de orquestación de agentes.
- Modo rápido para atención al cliente automatizada: desactivando `enable_thinking` se obtienen respuestas directas con menor consumo de tokens, adecuadas para chats de alto volumen donde no se requiere razonamiento explícito.
- Evaluación de instrucciones y generación de contenidos controlados: IFEval de 73,86% en modo estricto lo sitúa como opción para tareas de seguimiento de instrucciones complejas con formato.

## Benchmarks y rendimiento

Evaluación controlada en BF16 sobre la misma infraestructura GPU, con `EleutherAI/lm-evaluation-harness` para MMLU (5-shot) y vLLM con `temperature=0.6, top_p=0.95, top_k=20, presence_penalty=0.3`.

| Benchmark | Protocolo | Prelude-9B-Agent (9,1B) | Ministral-3-8B-IT (8B) | Qwen3-8B (8B) | Granite-3.3-8B-IT (8B) | EuroLLM-9B-IT (9B) |
|---|---|---|---|---|---|---|
| GSM8K | Full 1.319, T=0,6 | 90,98% | 89,23% | 90,67% | 87,57% | — |
| MATH-500 | Full 500, T=0,6 | 69,40% | 68,40% | 55,60%* | 62,40% | — |
| MMLU-Pro | CoT, 994 estratificado | 61,97% | 68,21% | 59,36%* | 43,66% | — |
| SuperGPQA | 494 estratificado, 10 opciones | 30,97% | 36,23% | 35,02% | 24,29% | — |
| AIME 2024 | Full 30, T=0,6 | 10,00% | 23,33% | 6,67%* | 16,67% | — |
| IFEval | Full 541, estricto/laxo | 73,86% / 75,18% | 72,54% / 76,86% | 89,81% / 91,85% | 79,14% / 83,57% | — |
| MMLU | 5-shot LL | 70,40% (+1,51 vs base) | — | 74,93% | 65,07% | 58,54% |
| BFCL v3 Simple | Non-Live, 150 | 98,00% | — | 98,00% | — | — |
| BFCL v3 Live Irrel. | 150 | 88,67% | — | 88,67% | — | — |
| BFCL v3 Overall | 900 pruebas | 90,22% | — | 93,33% | — | — |

*Nota de la model card: Qwen3-8B se evaluó con `max_tokens=4096` frente a 8192 para Prelude-9B-Agent, lo que truncó el 34,8% de sus trazas think en MATH-500 y el 20,9% en MMLU-Pro; con presupuesto de 16K-32K obtiene puntuaciones superiores. El base `openeurollm/prelude-base` obtuvo 68,89% en MMLU 5-shot.*

| Benchmark | Split / protocolo | Puntuación |
|---|---|---|
| HumanEval / HumanEval+ | EvalPlus greedy pass@1 (164) | 74,4% / 66,5% |
| MBPP / MBPP+ | EvalPlus greedy pass@1 (378) | 75,9% / 63,8% |
| BFCL v3 (900 pruebas) | Simple + Multiple + Irrelevance | 90,22% (812/900) |
| BFCL v3 Non-Live | Simple / Multiple / Irrelevance | 98,0% / 94,0% / 77,3% |
| BFCL v3 Live | Simple / Multiple / Irrelevance | 89,3% / 94,0% / 88,7% |
| 64K Needle-in-a-Haystack | 8K, 16K, 32K, 48K, 60K × 3 profundidades | 100,0% (15/15) |
| HellaSwag / ARC-Challenge | lm-eval 0-shot acc_norm | 79,32% / 57,59% |

## Requisitos de hardware

- VRAM estimada en BF16: aproximadamente 17-18 GiB solo para pesos, más overhead de activaciones y caché KV; se recomienda GPU de 24 GB o superior para contexto completo.
- VRAM estimada con cuantización GGUF Q4_K_M: en torno a 5-6 GB de pesos, manejable en GPU consumer de 8 GB con contexto reducido.
- VRAM estimada con Q8_0: aproximadamente 9-10 GB de pesos, cabe en GPUs de 12-16 GB.
- GPU recomendadas: A100 40/80 GB, H100 u L40S para producción en BF16 con contexto largo; RTX 4090 (24 GB) para BF16 con contexto moderado; RTX 3090/4080 para cuantizado Q8_0; RTX 3060/4060 Ti de 12 GB o inferiores para Q4_K_M.
- Opciones de despliegue: vLLM y TGI (compatibles con endpoints, etiquetas `vllm` y `text-generation-inference`), llama.cpp u Ollama mediante los pesos GGUF, y transformers como librería base.
- Latencia y throughput: no disponible en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | MMLU | GSM8K | BFCL v3 | Licencia |
|---|---|---|---|---|---|---|
| Prelude-9B-Agent | 9,09B | 64K | 70,40% | 90,98% | 90,22% | Apache 2.0 |
| Qwen3-8B | 8B | No disponible | 74,93% | 90,67% | 93,33% | No disponible |
| Ministral-3-8B-IT | 8B | No disponible | No disponible | 89,23% | No disponible | No disponible |
| Granite-3.3-8B-IT | 8B | No disponible | 65,07% | 87,57% | No disponible | No disponible |
| EuroLLM-9B-IT | 9B | No disponible | 58,54% | No disponible | No disponible | No disponible |

Prelude-9B-Agent destaca en GSM8K (90,98%, el mejor del grupo), MATH-500 (69,40%) y en tool calling, donde empata con Qwen3-8B en las pruebas simples y se queda a 3 puntos en el agregado. Qwen3-8B mantiene ventaja en MMLU, IFEval y BFCL overall, aunque parte de la comparación en matemáticas está sesgada por el presupuesto de tokens, según reconoce la propia model card. Ministral-3-8B-IT supera a Prelude en MMLU-Pro, SuperGPQA y AIME 2024.

## Limitaciones y advertencias

- El modelo solo está entrenado y documentado en inglés; no se garantiza rendimiento en castellano ni en otros idiomas.
- Riesgo de bucles repetitivos en las etiquetas think con decodificación greedy (`temperature=0.0`); la model card recomienda explícitamente usar muestreo con temperatura 0,6.
- En AIME 2024 el resultado (10,00%) es bajo frente a Ministral-3-8B-IT (23,33%) y Granite-3.3-8B-IT (16,67%), lo que limita su uso en matemáticas de competición de alta dificultad.
- MMLU-Pro (61,97%) y SuperGPQA (30,97%) quedan por debajo de Ministral-3-8B-IT, lo que indica menor rendimiento en conocimiento experto de múltiples opciones.
- La ventana verificada es de 64K tokens; el RoPE nativo soporta 262.144 tokens, pero no hay pruebas publicadas de recuperación más allá de 60K.
- La licencia Apache 2.0 permite uso comercial sin restricciones, pero el modelo base `openeurollm/prelude-base` debe verificarse por separado por si tuviera condiciones adicionales.
- Los benchmarks son evaluación propia del autor en su infraestructura; no se han replicado de forma independiente en la información disponible.
- No hay datos publicados de sesgos, tasas de alucinación ni comportamiento en dominios sensibles.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/AjelixAI/prelude-9b-agent
- Cuantizaciones GGUF: https://huggingface.co/AjelixAI/prelude-9b-agent-GGUF
- Modelo base: https://huggingface.co/openeurollm/prelude-base
- Sitio del autor: https://ajelix.com
