# austin-starks/Aurora-R1

## Resumen

Aurora-R1 es un adaptador LoRA de pesos abiertos desarrollado por austin-starks para la competicion White Circle Halo (pista `ft-inkling`). Se construye sobre el modelo base `thinkingmachines/Inkling-2-Mini` mediante post-entrenamiento con Halo 1.3.0: una fase de SFT multi-etapa con rango 16 seguida de tres rondas iterativas de GRPO offline on-policy (rondas 2 a 4, con una quinta ronda que confirma una meseta de validacion). El resultado se compone de forma sin perdida en un unico adaptador LoRA de 61,8 MB con rango 64 y alpha 128.

El modelo esta especializado en tres roles de trading algoritmico: planificador que emite JSON estricto de seis claves sobre un catalogo de 100 herramientas de NexusTrade, ejecutor autonomo de herramientas con razonamiento ReAct compacto multi-turno, y autor de estrategias cuantitativas en Python sobre el SDK `nexustrade`. Su relevancia radica en que demuestra que un adaptador pequeno sobre un modelo mini puede igualar o superar en tareas estructuradas de trading a modelos frontera cerrados mucho mas caros, con un coste de inferencia de 0,025/0,10 USD por millon de tokens.

El adaptador se distribuye bajo licencia Apache 2.0, con pesos en safetensors y configuracion PEFT, y esta pensado para integrarse en pipelines de agentes de trading sobre el modelo base Inkling-2-Mini.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer `thinkingmachines/Inkling-2-Mini` |
| Parametros totales | no disponible (adaptador de 61,8 MB; total del modelo base no disponible) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (PEFT: `adapter_config.json`, `adapter_model.safetensors`) |

## Arquitectura y entrenamiento

Aurora-R1 no es un modelo completo sino un adaptador LoRA compuesto sobre el modelo base Inkling-2-Mini (commit `fcd43a4241eb71e9f56f5f4d4bb125438cc613d9`). El entrenamiento se realizo con Halo 1.3.0 en dos fases: primero un SFT multi-etapa con rango 16, y despues tres rondas iterativas de GRPO offline on-policy (rondas 2 a 4), con una quinta ronda que confirmo una meseta en validacion. Los adaptadores resultantes se compusieron de forma espectral sin perdida en un unico LoRA de rango 64 y alpha 128, con un error de composicion maximo de 3,73e-09.

La seleccion del checkpoint ganador se realizo sobre el conjunto de validacion held-out Universe-B (checkpoint-150 de la ronda 4), antes de evaluar sobre el conjunto ciego Universe-C. El dataset de entrenamiento y evaluacion es `austin-starks/nexustrade-aurora-executor-v1`. Las barras de entrenamiento abarcan hasta 2023-12-29, con un embargo de seis meses y evaluacion sobre barras no vistas entre 2024-07-01 y 2026-11-24. El entrenamiento incorpora recompensas deterministas mediante un backtester OHLCV con paridad verificada en Rust, con 5 puntos base de slippage y ejecucion a siguiente apertura.

## Capacidades

- Generacion de planes JSON estrictos de seis claves sobre el catalogo de 100 herramientas de NexusTrade (rol de planificador).
- Ejecucion autonoma multi-turno de herramientas con razonamiento ReAct compacto en JSON (`exec48`).
- Generacion de estrategias de trading ejecutables en Python sobre el SDK `nexustrade`, respetando restricciones del usuario.
- Cumplimiento de esquemas estrictos y formato estructurado (alta tasa de conformidad de esquema reportada).
- Razonamiento multi-paso orientado a agentes con llamadas a herramientas.
- Capacidades multilingues limitadas al ingles.
- No se documentan capacidades de vision, audio ni modo de razonamiento extendido (se ejecuta con `reasoning_effort="none"`).

## Casos de uso

- Planificacion de operaciones de trading automatizadas: el modelo emite planes JSON estrictos de seis claves sobre el catalogo de herramientas, lo que permite orquestar agentes que seleccionan y encadenan acciones concretas con alta conformidad de esquema (97,44% en las puertas estrictas reportadas).
- Ejecucion autonoma de herramientas en agentes multi-turno: con ReAct-v3 compacto en JSON, puede gestionar cadenas de llamadas a herramientas en produccion, integrandose en pipelines de agentes que requieren formato estructurado fiable.
- Generacion de estrategias cuantitativas en Python: escribe estrategias ejecutables sobre el SDK `nexustrade` que pueden validarse contra un backtester OHLCV con slippage de 5 puntos base, adecuado para prototipado rapido de ideas de trading.
- Backtesting y validacion automatizada: al producir estrategias en codigo ejecutable, se pueden encadenar con el backtester determinista para filtrar estrategias antes de revision humana.
- Asistente de investigacion en finanzas cuantitativas: util para generar variantes de estrategias bajo restricciones del usuario y comparar resultados en ventanas out-of-sample.
- Despliegue de bajo coste en produccion: con un coste de 0,025/0,10 USD por millon de tokens y un adaptador de 61,8 MB, es viable para entornos con presupuesto ajustado que necesitan un agente de trading especializado.
- Evaluacion comparativa de agentes de trading: sirve como referencia open-weights para comparar con modelos frontera cerrados en tareas estructuradas de trading.

## Benchmarks y rendimiento

La model card reporta una evaluacion ciega sobre Blind Test-C (n=60 prompts, 48 tickers no vistos, ventanas entre 2024-07-01 y 2026-11-24, temperatura 0, slippage 5 puntos base).

| Modelo (proveedor) | Precio (USD/1M in/out) | Activo (All-60) | rel_v3 (All-60) | rel_v3 (Clean-44) | exec48 bruto | const30 (estricto) |
|---|---:|---:|---:|---:|---:|---:|
| Aurora-R1 | 0,025 / 0,10 | 100,0% | -0,2044 | -0,2050 | 95,70% | 90,0% |
| Claude Fable 5.2 (OpenRouter) | 8,00 / 40,00 | 100,0% | -0,2058 | -0,2070 | 85,97% | 76,7% |
| Gemini 4 Neon (OpenRouter) | 3,00 / 15,00 | 100,0% | -0,2482 | -0,2194 | 91,95% | 100,0% |
| DeepSeek-V4.1-Flash (Baseten) | 0,30 / 1,20 | 100,0% | -0,3083 | -0,2601 | 84,66% | 93,3% |
| Nemotron-3-Ultra-550B (Baseten) | 0,60 / 2,40 | 78,3% | -0,7006 | -0,8170 | 92,81% | 83,3% |

Datos adicionales reportados: retorno activo de -1,35% y alpha de -6,50% para Aurora-R1, con MaxDD de 21,23%. En `exec48` alcanza 95,70% bruto y 97,81% no imitacion, primer puesto de 10 modelos evaluados. En el rol de planificador logra 97,44% (38/39) de cumplimiento estricto de esquema frente a 0,0% del base Inkling. La model card no detalla resultados de benchmarks estandar como MMLU, HumanEval o GSM8K.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible (depende del modelo base Inkling-2-Mini y de la cuantizacion elegida; el adaptador en si ocupa 61,8 MB).
- GPU recomendadas: no disponible para el modelo base; el adaptador puede cargarse sobre cualquier despliegue que soporte Inkling-2-Mini.
- Compatibilidad con GPU de consumo: no disponible; depende del tamano del modelo base.
- Opciones de despliegue: PEFT sobre transformers; integracion con el modelo base en vLLM, TGI o llama.cpp si el base lo soporta (no confirmado en la informacion disponible).
- Latencia y throughput: no disponibles. El coste via OpenRouter del modelo base se situa entre 0,025/0,10 y 0,15/0,60 USD por millon de tokens segun proveedor.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Precio (USD/1M in/out) | exec48 bruto | Disponibilidad |
|---|---|---|---|---|---|---|
| Aurora-R1 | Adaptador LoRA sobre Inkling-2-Mini | no disponible | Apache 2.0 | 0,025 / 0,10 | 95,70% | Hugging Face (pesos abiertos) |
| Claude Fable 5.2 | no disponible | no disponible | Propietaria | 8,00 / 40,00 | 85,97% | OpenRouter |
| Gemini 4 Neon | no disponible | no disponible | Propietaria | 3,00 / 15,00 | 91,95% | OpenRouter |
| DeepSeek-V4.1-Flash | no disponible | no disponible | no disponible | 0,30 / 1,20 | 84,66% | Baseten |

Aurora-R1 destaca por su coste muy inferior y su licencia permisiva, con un rendimiento en tareas estructuradas de trading comparable o superior al de modelos frontera cerrados en las metricas reportadas por el autor.

## Limitaciones y advertencias

- Es un adaptador, no un modelo autonomo: requiere cargar el modelo base Inkling-2-Mini para funcionar.
- Solo soporta ingles; no se documentan capacidades multilingues.
- Los benchmarks son autoinformados por el autor y se centran en tareas especificas de trading; no hay resultados en benchmarks estandar de razonamiento o codigo.
- La evaluacion ciega presenta solapamiento de plantillas de prompt: 16/60 prompts eran copias verbatim de plantillas de entrenamiento y 2/60 eran casi duplicados parametricos; el autor reporta metricas Clean-44 y Clean-42, pero el solapamiento debe tenerse en cuenta.
- Riesgo de alucinacion en la generacion de estrategias y planes, especialmente fuera de la distribucion de entrenamiento.
- Sesgos potenciales derivados de los datos de mercado empleados (universo de tickers y ventanas temporales concretas).
- No apto como asesoramiento financiero: las estrategias generadas deben validarse antes de cualquier uso real.
- Algunos proveedores limitan los tokens de salida (por ejemplo, Kimi-K3.1-Pro se limito a 8192 tokens en 11/60 prompts), lo que puede afectar a la reproducibilidad.
- Licencia Apache 2.0 permite uso comercial, pero el modelo base puede tener condiciones propias que deben revisarse.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/austin-starks/Aurora-R1
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Dataset de entrenamiento: https://huggingface.co/datasets/austin-starks/nexustrade-aurora-executor-v1
- Repositorio de la competicion: https://github.com/austin-starks/halo/tree/work
- Blog tecnico: https://nexustrade.io/blog/aurora-r1-open-source-trading-ai-20261210
- Precios del modelo base en OpenRouter: https://openrouter.ai/thinkingmachines/inkling-2-mini
