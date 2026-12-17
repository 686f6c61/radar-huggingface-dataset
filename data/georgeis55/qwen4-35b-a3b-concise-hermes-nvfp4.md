# georgeis55/Qwen4-35B-A3B-Concise-Hermes-NVFP4

## Resumen

Qwen4-35B-A3B-Concise-Hermes-NVFP4 es un ajuste fino de tipo LoRA fusionado sobre la version cuantizada en NVFP4 del modelo Qwen4-35B-A3B de NVIDIA, publicado por el usuario georgeis55. Se trata de un modelo de arquitectura Mixture of Experts (MoE) con 35.000 millones de parametros totales y 3.000 millones de parametros activos, orientado a generacion de texto y codigo con capacidad de tool calling y razonamiento conciso.

El objetivo declarado del autor es reducir el "sobrepensamiento" (overthinking) del agente dentro de Hermes Agent sin perder precision en tareas de codigo, entrenando un adaptador QLoRA de rango 16 sobre las 40 proyecciones de atencion completas que NVIDIA mantiene en BF16 sin cuantizar. El adaptador se fusiona de forma sin perdida directamente sobre esos tensores y el resto de shards (expertos enrutados NVFP4, tabla PLE en FP8, torre de vision y cabeza MTP) se copian byte a byte sin recuantizar.

El modelo es relevante para desarrolladores que despliegan agentes de codigo en hardware Blackwell, como la NVIDIA DGX Spark (GB10), y buscan reducir el consumo de tokens de razonamiento y la latencia de inferencia manteniendo el rendimiento de HumanEval y MBPP. El entrenamiento completo se realizo en aproximadamente 3,4 horas sobre una unica DGX Spark con GB10.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture of Experts (MoE), con torre de vision y cabeza MTP |
| Parametros totales | 35B (35.000 millones) |
| Parametros activos | 3B (3.000 millones) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | NVFP4 (expertos enrutados), FP8 (tabla n-gram/PLE), BF16 (40 proyecciones de atencion completas) |
| Idiomas soportados | en (ingles) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (shards, repo de 46,9 GB) |

## Arquitectura y entrenamiento

El modelo base, nvidia/Qwen4-35B-A3B-NVFP4, es una variante cuantizada de Qwen4-35B-A3B con arquitectura MoE: 35B parametros totales y 3B activos por token. La cuantizacion NVFP4 de NVIDIA (ModelOpt) aplica formato de 4 bits a los expertos enrutados y FP8 a la tabla n-gram/PLE, pero mantiene las 40 proyecciones de atencion completa (q_proj, k_proj, v_proj y o_proj) en BF16 sin cuantizar. Ademas incluye torre de vision (pipeline image-text-to-text) y cabeza MTP (multi-token prediction).

Sobre esa base se aplico un QLoRA con rango r=16 y alpha=16 (14 MB de adaptador) restringido a las 40 matrices BF16 de atencion, lo que supone 3,44 millones de parametros entrenables (0,01% de los pesos). El adaptador se fusiono con la formula W_new = W_bf16 + (alpha / r) * (B @ A) directamente sobre los 5 shards safetensors que contienen esas proyecciones, sin recuantizar ningun otro tensor. El entrenamiento se realizo en aproximadamente 3,4 horas sobre una unica NVIDIA DGX Spark (GB10, Blackwell) con el dataset georgeis55/hermes-sft-mix-curated (configuracion "concise"). No se especifica el numero total de tokens de entrenamiento ni si hubo fases de RLHF o DPO.

## Capacidades

- Generacion de texto y codigo en ingles, con soporte para tareas de programacion evaluadas en HumanEval y MBPP.
- Tool calling y function calling, con compatibilidad con el esquema de herramientas de OpenAI (Hermes OpenAI Tools).
- Razonamiento multi-paso y comportamiento de agente dentro de Hermes Agent, con modo de pensamiento conciso (etiquetas think) que reduce el numero de tokens y caracteres dedicados al razonamiento.
- Capacidades de vision por imagen (pipeline image-text-to-text), heredadas de la torre de vision del modelo base.
- Multilingue: solo ingles declarado.
- Decodificacion con cabeza MTP (multi-token prediction) heredada del modelo base.
- Compatible con endpoints y con el formato de pesos safetensors para transformers.

## Casos de uso

- Agentes de codigo autonomos: el modelo puede integrarse en Hermes Agent o en pipelines propios de generacion y correccion de codigo, donde la reduccion del 17,4% en caracteres de pensamiento y del 13,5% en tokens de evaluacion se traduce en menor coste y latencia por tarea.
- Asistentes de programacion en produccion: con tool calling compatible con el esquema de OpenAI, puede conectarse a herramientas de ejecucion de tests, busqueda en repositorios o APIs internas en flujos de CI/CD.
- Generacion de codigo en tareas de evaluacion estricta: sus resultados en HumanEval+ (92,7%) y MBPP (89,2%) lo hacen util para generacion de funciones y scripts con verificacion automatica mediante EvalPlus.
- Despliegue en hardware Blackwell de borde: al estar cuantizado en NVFP4 y FP8, es adecuado para servirse en una DGX Spark (GB10) con BARE y fp8-dense, escenario para el que fue entrenado y evaluado.
- Analisis de imagenes con descripcion textual: la torre de vision permite tareas image-text-to-text, como extraer informacion de capturas o diagramas y generar codigo o explicaciones a partir de ellas.
- Evaluacion comparativa de agentes: sirve como referencia para medir el efecto de tecnicas de pensamiento conciso frente al modelo base NVIDIA NVFP4 en tareas de codigo y herramientas.

## Benchmarks y rendimiento

Resultados declarados por el autor (562 tareas, temperatura 0.0, BARE sobre GB10):

| Benchmark | Base NVFP4 oficial | Concise-Hermes NVFP4 | Delta |
|---|---:|---:|---:|
| HumanEval (base, 164) | 95,1% | 97,0% | +1,9% |
| HumanEval+ (strict, 164) | 90,2% | 92,7% | +2,5% |
| MBPP (base, 378) | 88,1% | 89,2% | +1,1% |
| MBPP+ (strict, 378) | 73,0% | 72,8% | -0,2% (empate) |
| Tokens combinados EvalPlus (542 tareas) | 486.301 | 420.561 | -13,5% |
| Caracteres de pensamiento combinados | 859.264 | 710.186 | -17,4% |
| Tiempo de pared combinado | 120,1 min | 106,0 min | -11,7% |
| MBPP+ pensamiento / tokens / tiempo | 668k ch / 368k tok / 93,5m | 505k ch / 304k tok / 78,8m | -24,5% / -17,4% / -15,7% |
| Hermes OpenAI Tools (20 tareas) | 17/20 · 2.754 tok · 69,5s | 17/20 · 2.483 tok · 55,7s | -9,8% tok · -19,9% mas rapido |

Los valores de HumanEval, HumanEval+, MBPP y MBPP+ provienen del model-index declarado por el autor y no estan verificados externamente.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el repo ocupa 46,9 GB en safetensors, por lo que se requiere hardware con al menos esa capacidad o superior segun el runtime.
- GPU recomendadas: NVIDIA DGX Spark (GB10, Blackwell), unica plataforma usada y validada por el autor para el entrenamiento y las evaluaciones.
- Cabe en GPU consumer: no disponible; el formato NVFP4 y FP8 depende de soporte Blackwell.
- Opciones de despliegue: BARE (`bare serve ./Qwen4-35B-A3B-Concise-Hermes-NVFP4 --fp8-dense --host 127.0.0.1 --port 8887`), descarga con `hf download`, y compatibilidad declarada con transformers y endpoints.
- Latencia y throughput: el autor reporta tiempos de pared agregados en EvalPlus (106,0 min frente a 120,1 min del base) y 55,7 s frente a 69,5 s en Hermes OpenAI Tools, sin cifras de tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento codigo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Concise-Hermes-NVFP4 | 35B totales / 3B activos | no disponible | HumanEval 97,0%; HumanEval+ 92,7% | Apache-2.0 | Hugging Face (0 descargas, 0 likes en el momento de la ficha) |
| nvidia/Qwen4-35B-A3B-NVFP4 | 35B totales / 3B activos | no disponible | HumanEval 95,1%; HumanEval+ 90,2% | Apache-2.0 (heredada) | Hugging Face, modelo base oficial |
| georgeis55/Qwen4-35B-A3B-Concise-Hermes-LoRA | adaptador LoRA (r=16, alpha=16, 14 MB) | no disponible | no disponible de forma independiente | Apache-2.0 | Hugging Face, adaptador PEFT |

No se dispone de datos de otros modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Idioma: solo ingles declarado; no hay evaluacion en castellano ni en otros idiomas.
- Sesgos: no se documentan sesgos especificos en la model card; al derivar de Qwen4 y de NVIDIA NVFP4, hereda los del modelo base.
- Alucinacion: no se aportan metricas de fidelidad ni de tasa de alucinacion; los benchmarks se limitan a generacion de codigo y tool calling.
- Contexto: la longitud de contexto no esta disponible, lo que impide garantizar ventanas largas en produccion.
- Licencia: Apache-2.0 heredada de nvidia/Qwen4-35B-A3B-NVFP4 y Qwen/Qwen4-35B-A3B; el uso comercial esta permitido, pero conviene revisar las condiciones del modelo base.
- Hardware: la cuantizacion NVFP4/FP8 esta pensada para Blackwell (GB10); no se garantiza funcionamiento en GPUs sin soporte NVFP4.
- Verificacion: los benchmarks son declarados por el autor y no estan verificados externamente (verified: false en el model-index).
- Reproducibilidad: el adaptador y el dataset estan publicados, pero no se detalla el numero de tokens de entrenamiento ni hiperparametros completos mas alla de r=16, alpha=16 y las 40 matrices objetivo.
- Popularidad: el modelo registra 0 descargas y 0 likes en el momento de la ficha, por lo que no hay validacion de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/georgeis55/Qwen4-35B-A3B-Concise-Hermes-NVFP4
- Modelo base oficial: https://huggingface.co/nvidia/Qwen4-35B-A3B-NVFP4
- Adaptador LoRA y scripts de receta: https://huggingface.co/georgeis55/Qwen4-35B-A3B-Concise-Hermes-LoRA
- Dataset de entrenamiento: https://huggingface.co/datasets/georgeis55/hermes-sft-mix-curated
- Repositorio Hermes Agent: https://github.com/NousResearch/hermes-agent
