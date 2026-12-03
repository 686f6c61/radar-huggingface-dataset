# flintglass/Inkling-2-Mini-PrismAgent

## Resumen

Flintglass Inkling-2-Mini-PrismAgent es un ajuste fino por posentrenamiento del modelo thinkingmachines/Inkling-2-Mini, un transformer MoE con vision nativa de 26.388.641.280 parametros (128 expertos, 8 activos) y 1M de contexto. Lo desarrolla el usuario flintglass y aplica RLVR (Reinforcement Learning with Verifiable Rewards) puro on-policy mediante GRPO con cuatro verificadores deterministas, sin jueces LLM ni destilacion de modelos propietarios. El objetivo es mejorar la fiabilidad en tareas agénticas (tool calling, salida estructurada, text-to-SQL y generacion de codigo) reduciendo drasticamente la verbosidad.

La propuesta de valor es concreta: a `reasoning_effort=0.0` sube un +4.15 % de precision media en una suite estrictamente held-out de 4.775 tareas (80.44 % a 84.59 %), mejora las cinco categorias de BFCL v3 Live y recorta el numero de tokens de salida entre un 58 % y un 67 %, lo que se traduce en una inferencia local aproximadamente 2.5 veces mas rapida. Tambien alcanza 97.00 % de cumplimiento estricto de JSON Schema (+9.40 puntos) y 89.63 % en HumanEval+ (+6.09 puntos).

Es relevante ahora porque combina tres tendencias: modelos MoE con vision nativa y contexto muy largo, entrenamiento con recompensas verificables ejecutables y la exigencia practica de agentes que no malgasten tokens en trazas de razonamiento. Se distribuye bajo licencia Apache-2.0 con pesos BF16 completos, adaptador LoRA `r=16` y cuantizaciones GGUF.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con bucle (looped transformer), 128 expertos con 8 activos; vision nativa; pesos MTP preservados |
| Parametros totales | 26.388.641.280 |
| Parametros activos | 8 de 128 expertos por token (numero exacto de parametros activos no disponible) |
| Longitud de contexto | 1.000.000 tokens (heredada del modelo base) |
| Tipos de cuantizacion | GGUF Q4_K_M, Q6_K, Q8_0; BF16 en safetensors; proyector vision mmproj-BF16 |
| Idiomas soportados | Ingles y multilingue (sin listado completo de idiomas) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (BF16 fusionado), GGUF, adaptador PEFT LoRA (adapter_model.safetensors) |

## Arquitectura y entrenamiento

El modelo base es un transformer MoE con mecanismo de bucle (looped transformer) de 26.4B parametros, 128 expertos con 8 activos por token, vision nativa y ventana de 1M tokens. El ajuste conserva intactos los pesos de vision y de prediccion multi-token (MTP). El posentrenamiento se aplica como LoRA `r=16`, `alpha=32` sobre todas las proyecciones de atencion y de MLP de los 128 expertos, con el modulo `unembed` congelado; despues se fusiona en pesos BF16 completos.

El algoritmo es GRPO puro on-policy con `loss_fn="ppo"`, K=8 rollouts por prompt y 40 prompts estratificados por paso (320 rollouts verificados por paso). Las recompensas provienen de cuatro verificadores deterministas: equivalencia AST y de argumentos en el formato nativo de tool calling `<|content_invoke_tool_json|>` mas 2.178 casos multilingues de abstencion dificil; validacion estructural con `jsonschema` (Draft-4, Draft-7 y Draft-2020-12); equivalencia de conjuntos de resultados en SQLite en memoria; y ejecucion de tests unitarios de Python en subproceso aislado, con 832 solapamientos de EvalPlus eliminados antes del entrenamiento. Un desempate de concision otorga un bonus acotado de +0.12 solo a rollouts correctos que se mantienen cerca del presupuesto objetivo de tokens, de modo que la precision siempre domina sobre la brevedad.

## Capacidades

- Generacion de texto y razonamiento con modo de esfuerzo de razonamiento configurable (`reasoning_effort`), incluido un modo conciso a 0.0.
- Tool calling y function calling con el formato nativo `<|content_invoke_tool_json|>`, incluyendo llamadas simples, multiples y en paralelo.
- Abstencion dura: detecta cuando no procede invocar herramienta (categoria `live_irrelevance` de BFCL v3).
- Salida estructurada estricta conforme a JSON Schema en Draft-4, Draft-7 y Draft-2020-12.
- Text-to-SQL con ejecucion verificable sobre SQLite.
- Generacion de codigo Python validada contra tests unitarios reales.
- Capacidades de vision nativa heredadas del modelo base (pipeline image-text-to-text).
- Soporte multilingue, con enfasis en ingles y casos de abstencion multilingues.
- Capacidades agénticas de varios pasos: planificacion de llamadas, encadenamiento de herramientas y razonamiento iterativo.
- Adaptador LoRA independiente para PEFT/Tinker, ademas de los pesos fusionados.

## Casos de uso

- Agentes de atencion al cliente con herramientas: el modelo decide entre responder o invocar APIs (pedidos, devoluciones, facturacion) con bajo indice de falsas invocaciones gracias a su abstencion entrenada y a sus 1M de contexto para historiales largos.
- Pipelines de extraccion de datos con salida estructurada: genera JSON validado contra esquemas Draft-2020-12 con 97.00 % de cumplimiento estricto, adecuado para ETL, formularios y APIs internas sin post-procesado correctivo.
- Asistentes de analitica self-service: traduce preguntas en lenguaje natural a SQL ejecutable sobre SQLite con 80.10 % de equivalencia de resultados, integrable en herramientas de BI para consultas ad hoc.
- Generacion de codigo en produccion: 89.63 % en HumanEval+ con un 66.8 % menos de tokens, lo que reduce coste y latencia en pipelines de CI/CD y en asistentes de IDE.
- Automatizacion de back office con llamadas en paralelo: la mejora de +12.50 puntos en `live_parallel` (87.50 %) lo hace apto para orquestar varias herramientas simultaneas, como consultas a CRM y ERP a la vez.
- Agentes sobre documentos e imagenes: al conservar vision nativa y 1M de contexto, puede procesar capturas, PDFs rasterizados y contratos largos en un mismo flujo multimodal.
- Despliegue local con GGUF: las cuantizaciones Q4_K_M, Q6_K y Q8_0 con proyector `mmproj-BF16` permiten ejecutar el modelo en entornos con GPU de gama alta o configuraciones hibridas, con inferencia aproximadamente 2.5 veces mas rapida que el base.
- Clasificacion y enrutado con abstención: util en triaje de tickets donde el modelo debe decidir si escala a un humano en lugar de inventar una respuesta.

## Benchmarks y rendimiento

Evaluacion determinista (`temperature=0.0`, `reasoning_effort=0.0`) sobre 4.775 tareas held-out sin fuga de datos.

| Benchmark (tareas) | Base Inkling-2-Mini | PrismAgent | Delta | Tokens medios (base a PrismAgent) |
|---|---:|---:|---:|---:|
| BFCL v3 Live (2.233) | 72.86 % | 74.74 % | +1.88 | 213.0 a 88.9 (-58.3 %) |
| JSONSchemaBench Test (1.000) | 87.60 % | 97.00 % | +9.40 | 435.0 a 180.6 (-58.5 %) |
| SQLite Text-to-SQL (1.000) | 77.50 % | 80.10 % | +2.60 | 266.3 a 97.1 (-63.5 %) |
| HumanEval+ (164) | 83.54 % | 89.63 % | +6.09 | 753.1 a 250.1 (-66.8 %) |
| MBPP+ (378) | 80.69 % | 81.48 % | +0.79 | 537.3 a 220.6 (-58.9 %) |
| Media de 5 benchmarks | 80.44 % | 84.59 % | +4.15 | aprox. 60 % menos |

| Categoria BFCL v3 Live | Tareas | Base | PrismAgent | Delta | Tokens medios |
|---|---:|---:|---:|---:|---:|
| `live_simple` | 258 | 69.38 % | 72.87 % | +3.49 | 199.5 a 87.3 |
| `live_multiple` | 1.053 | 70.28 % | 72.17 % | +1.89 | 150.0 a 75.5 |
| `live_parallel` | 16 | 75.00 % | 87.50 % | +12.50 | 251.9 a 144.8 |
| `live_parallel_multiple` | 24 | 54.17 % | 58.33 % | +4.16 | 209.0 a 118.5 |
| `live_irrelevance` | 882 | 77.44 % | 78.57 % | +1.13 | 291.7 a 103.7 |
| Media macro BFCL v3 Live | 2.233 | 69.25 % | 73.89 % | +4.64 | 213.0 a 88.9 |

## Requisitos de hardware

- VRAM estimada en BF16: aproximadamente 53 GB solo para pesos (26.4B parametros), mas cache KV; con 1M de contexto la cache KV crece de forma considerable y exige atencion eficiente o particionado.
- Cuantizacion Q8_0: en torno a 28-30 GB, viable en una RTX 4090 de 24 GB solo con offload parcial o en A100 40 GB.
- Cuantizacion Q6_K: en torno a 22-24 GB, ajustada en RTX 4090 de 24 GB con contexto corto.
- Cuantizacion Q4_K_M: en torno a 16-18 GB, cabe en RTX 4090, RTX 3090, RTX 4080 Super y GPUs de 24 GB o mas; con offload a RAM puede ejecutarse en GPUs de 16 GB.
- GPU recomendadas: A100 80 GB o H100 para BF16 con contexto largo; A100 40 GB o L40S para Q8_0; RTX 4090 y RTX 3090 para Q4_K_M y Q6_K.
- Despliegue: transformers con el codigo `inkling2_loop`, llama.cpp u Ollama con los GGUF publicados (incluido `mmproj-BF16` para vision), vLLM y TGI previsiblemente compatibles si soportan la arquitectura, aunque no se confirma en la informacion disponible.
- Latencia y throughput: la model card reporta generacion entre 2.4 y 3.0 veces mas rapida que el base por la reduccion de tokens de salida; no se publican tokens por segundo absolutos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento agéntico | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Inkling-2-Mini-PrismAgent | 26.4B (MoE, 8/128 activos) | 1M | 84.59 % media en 5 benchmarks; 74.74 % BFCL v3 Live | Apache-2.0 | Pesos BF16, GGUF y LoRA en Hugging Face |
| Inkling-2-Mini (base) | 26.4B (MoE, 8/128 activos) | 1M | 80.44 % media; 72.86 % BFCL v3 Live | Apache-2.0 | Pesos en Hugging Face |
| Alternativas de tamano similar con tool calling | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks de terceros comparables en la informacion proporcionada, por lo que la comparativa se limita al modelo base.

## Limitaciones y advertencias

- Los benchmarks proceden del propio autor y de su suite de evaluacion; no hay validacion independiente publicada.
- El entrenamiento se centra en cuatro tareas (tool calling, JSON Schema, SQLite y tests de Python); el rendimiento en otras tareas agénticas o de razonamiento abierto no esta medido.
- Las cifras de BFCL en categorias como `live_parallel` (16 tareas) y `live_parallel_multiple` (24 tareas) se basan en muestras muy pequenas, con alta varianza.
- El modo conciso a `reasoning_effort=0.0` puede penalizar tareas que requieran cadenas de razonamiento largas; conviene subir el esfuerzo en esos casos.
- Riesgo de alucinacion y de invocacion erronea de herramientas en dominios no cubiertos por los verificadores de entrenamiento.
- Idiomas: el enfasis esta en ingles; el soporte multilingue no detalla cobertura y la calidad fuera de ingles no esta medida.
- La ventana de 1M tokens implica un coste de memoria y latencia elevado; en produccion conviene limitar el contexto efectivo.
- Licencia Apache-2.0 permite uso comercial, pero se recomienda revisar las condiciones del modelo base y de los datasets citados (Apache-2.0, MIT y CC-BY-4.0).
- El modelo requiere el codigo de arquitectura `inkling2_loop`; la compatibilidad con servidores de inferencia de terceros no esta garantizada.
- El adaptador LoRA se entreno con `unembed` congelado; modificaciones posteriores del vocabulario o de la cabeza de salida pueden degradar el comportamiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/flintglass/Inkling-2-Mini-PrismAgent
- Cuantizaciones GGUF: https://huggingface.co/flintglass/Inkling-2-Mini-PrismAgent-GGUF
- Dataset de entrenamiento: https://huggingface.co/datasets/flintglass/PrismAgent-RLVR-Dataset
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
