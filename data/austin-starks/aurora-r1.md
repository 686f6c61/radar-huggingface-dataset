# austin-starks/Aurora-R1

## Resumen

Aurora-R1 es un adaptador LoRA de 61,8 MB publicado por el desarrollador independiente austin-starks sobre el modelo base `thinkingmachines/Inkling-2-Mini`. No es un modelo completo, sino un ajuste fino orientado a un dominio muy concreto: la generación de estrategias de trading algorítmico y la orquestación de agentes sobre la plataforma NexusTrade. El adaptador se entrenó con supervisión fina multi-etapa seguida de tres rondas de GRPO offline on-policy, y se distribuye bajo licencia Apache 2.0.

El modelo resuelve tres tareas encadenadas dentro de NexusTrade: actuar como planificador que emite planes JSON estrictos sobre un catálogo de 100 herramientas, como ejecutor de llamadas a herramientas con esquemas Compact ReAct-v3, y como autor de estrategias en Python ejecutables sobre el SDK `nexustrade`. Según la model card, el adaptador mejora de forma notable al modelo base en las tres: del 0,0% al 97,44% en planificación, del 90,86% al 95,70% en ejecución de herramientas y del 73,3% al 100% en estrategias activas fuera de muestra.

La relevancia del proyecto es doble. Por un lado, demuestra que un adaptador pequeño puede especializarse en un dominio financiero concreto con un coste de inferencia muy bajo. Por otro lado, su benchmark de 60 pruebas ciegas con acciones enmascaradas y ejecución real en sandbox es un ejercicio de evaluación poco habitual en modelos de trading, aunque conviene leerlo con cautela por las limitaciones que se detallan más abajo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer `thinkingmachines/Inkling-2-Mini`; r=64, alpha=128 |
| Parametros totales | No disponible (adaptador de 61,8 MB; el modelo base no se especifica) |
| Parametros activos | No disponible (no es MoE según la informacion disponible) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (el adaptador se distribuye en safetensors; la cuantizacion depende del modelo base) |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT); requiere cargar el modelo base por separado |

## Arquitectura y entrenamiento

Aurora-R1 es un adaptador LoRA de rango 64 y alpha 128 con un error de composición espectral máximo declarado de 3,73e-09. Se entrena sobre `thinkingmachines/Inkling-2-Mini` (commit `fcd43a4241eb71e9f56f5f4d4bb125438cc613d9`) mediante la herramienta Halo 1.3.0: primero una fase de ajuste fino supervisado multi-etapa con r=16, y después tres rondas iterativas de GRPO offline on-policy (rondas 2 a 4). Una quinta ronda confirmó una meseta de validación en el conjunto retenido Universe-B, fijando el checkpoint-150 de la ronda 4 antes de evaluar el test ciego C.

El entrenamiento usa el dataset `austin-starks/nexustrade-aurora-executor-v1`. Todas las barras de entrenamiento terminan el 29 de diciembre de 2023 sobre 73 acciones del Universe-A, con un embargo de seis meses antes de las pruebas ciegas. El adaptador se ejecuta de forma determinista con temperatura 0 y `reasoning_effort="none"`, lo que implica que no se apoya en cadenas de razonamiento largas en tiempo de inferencia. La innovación principal no es arquitectónica sino de proceso: un único adaptador compacto cubre los tres roles del pipeline de trading, evitando desplegar modelos separados para planificación, ejecución y autoría de estrategias.

## Capacidades

- Generación de planes JSON estrictos de seis claves sobre el catálogo de 100 herramientas de NexusTrade (rol de planificador).
- Llamada a herramientas multi-turno con esquemas Compact ReAct-v3 en formato JSON.
- Autoría de estrategias en Python ejecutables sobre el SDK `nexustrade` (licencia MIT), respetando restricciones estructurales.
- Razonamiento orientado a decisiones de trading algorítmico con datos de mercado enmascarados.
- Ejecución determinista a temperatura 0, adecuada para pipelines reproducibles.
- Soporte de agentes multi-paso dentro del bucle planificar-ejecutar-autorizar.
- Capacidades multilingües limitadas al inglés.
- No se declaran capacidades de visión, audio ni modo de razonamiento extendido.

## Casos de uso

- Planificación de agentes de trading: el adaptador genera planes JSON estructurados sobre el catálogo de herramientas de NexusTrade, lo que permite orquestar pipelines de análisis y ejecución sin parsear texto libre.
- Ejecución de llamadas a API en producción: con un 95,70% de acierto en el conjunto `exec48`, puede integrarse como capa de tool calling en un agente que consulte precios, carteras o históricos a través de la plataforma.
- Generación automática de estrategias en Python: escribe código ejecutable sobre el SDK `nexustrade` que cumple restricciones estructurales, útil para prototipar estrategias y pasarlas a un sandbox de validación.
- Backtesting asistido: al producir estrategias en código estándar, se pueden lanzar directamente en un motor de backtest con datos históricos y comparar métricas de Sortino o drawdown.
- Investigación en agentes financieros: sirve como referencia reproducible para estudiar cómo un adaptador pequeño especializado se comporta frente a modelos frontera en tareas de dominio cerrado.
- Automatización de informes de cartera: el rol de planificador puede encadenar consultas a herramientas y componer respuestas estructuradas sobre el estado de una cartera.
- Evaluación comparativa de modelos: su benchmark abierto con ejecución en sandbox y acciones enmascaradas puede reutilizarse para medir otros modelos en tareas de trading.

## Benchmarks y rendimiento

Los datos provienen de la model card y corresponden a 60 pruebas ciegas sobre 48 acciones no vistas (julio de 2024 a noviembre de 2026), con tickers enmascarados y ejecución real en microVMs de Baseten.

| Metrica | Aurora-R1 | Base Inkling-2-Mini | Referencia |
|---|---:|---:|---|
| Test-C activo valido | 100,0% (60/60) | No disponible | — |
| `rel_v3` (All-60) | -0,2044 | No disponible | #1 de 10 modelos |
| `rel_v3` (Clean-44) | -0,2050 | No disponible | #1 de 10 modelos |
| `rel_v3` (Clean-42) | -0,2168 | No disponible | — |
| `uncapped` (All-60) | -0,1005 | No disponible | — |
| Retorno activo / alfa | -1,35% / -6,50% | No disponible | — |
| MaxDD | 21,23% | No disponible | — |
| `exec48` (tool calling) | 95,70% | 90,86% | #1 de 11 modelos |
| `const30` (full / strict) | 90,0% / 90,0% | No disponible | — |
| Planificador (`planner_chrono_39`) | 97,44% (38/39) | 0,0% (0/39) | — |
| Estrategia activa fuera de muestra | 100,0% (-0,2044) | 73,3% (-0,8016) | — |

La model card afirma que Aurora-R1 igualó a Claude Fable 5.2 y superó a GPT-6.3 Astra en estas pruebas, con un coste de inferencia base de 0,025/0,10 USD por millón de tokens (suelo de OpenRouter para Inkling-2-Mini). No se han publicado resultados independientes que verifiquen estas cifras.

## Requisitos de hardware

- El adaptador pesa 61,8 MB; el requisito real de VRAM lo determina el modelo base `Inkling-2-Mini`, cuyas especificaciones no se detallan en la información disponible.
- GPU recomendadas: no disponible para el modelo base; el adaptador en sí no añade requisitos significativos.
- No se confirma que quepa en GPU de consumo, ya que se desconoce el tamaño del modelo base.
- Opciones de despliegue: carga mediante PEFT sobre el modelo base; el autor indica que el adaptador requiere autoalojamiento y no está disponible vía API.
- Latencia y throughput: no disponibles. El benchmark reporta 42,7 s y 0,0099 USD para el lote inicial de 540 ejecuciones en sandbox, pero no mide latencia de inferencia del modelo.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Aurora-R1 | LoRA sobre Inkling-2-Mini | No disponible | No disponible | Apache 2.0 | Hugging Face, autoalojado |
| Claude Fable 5.2 | Modelo propietario | No disponible | No disponible | Propietaria | OpenRouter |
| GPT-6.3 Astra | Modelo propietario | No disponible | No disponible | Propietaria | API de OpenAI |
| DeepSeek-V4.1-Flash | Modelo abierto (según benchmark) | No disponible | No disponible | No disponible | Pesos abiertos |

La comparación directa con estos modelos solo es posible en las métricas del benchmark del autor (`rel_v3`, `exec48`, `const30`), donde Aurora-R1 aparece primero en varias categorías. No hay datos públicos de parámetros ni contexto de los modelos comparados en la información proporcionada.

## Limitaciones y advertencias

- El benchmark lo diseña y ejecuta el propio autor del modelo; no hay validación independiente de las cifras.
- El conjunto Clean-44 elimina 16 de 60 plantillas de restricciones que aparecen literalmente en los datos de GRPO, lo que sugiere cierta contaminación por plantillas en el conjunto original.
- El rendimiento financiero reportado es negativo en términos absolutos (retorno activo -1,35%, alfa -6,50%, MaxDD 21,23%); las métricas relativas favorables no implican rentabilidad.
- Riesgo de alucinación en la generación de planes y código, especialmente fuera del catálogo de herramientas o del SDK para el que fue entrenado.
- El modelo solo soporta inglés y está especializado en un dominio muy estrecho; su uso generalista no está validado.
- El adaptador requiere autoalojamiento y el modelo base, cuyas especificaciones y licencia no se detallan aquí, condiciona el despliegue.
- La licencia Apache 2.0 del adaptador no exime de comprobar la licencia del modelo base `Inkling-2-Mini` para uso comercial.
- No debe usarse como asesor financiero ni para tomar decisiones de inversión sin supervisión humana y validación fuera de muestra.
- La fecha de creación del repositorio (diciembre de 2026) y las referencias a modelos como GPT-6.3 Astra o Claude Fable 5.2 no han podido contrastarse con fuentes independientes en la información disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/austin-starks/Aurora-R1
- Dataset: https://huggingface.co/datasets/austin-starks/nexustrade-aurora-executor-v1
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Código y benchmarks: https://github.com/austin-starks/halo
- Explorador interactivo: https://aurora-r1.lovable.app/
- Blog técnico: https://nexustrade.io/blog/aurora-r1-open-source-trading-ai-20261210
