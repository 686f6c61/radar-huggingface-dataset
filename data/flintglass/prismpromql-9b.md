# flintglass/PrismPromQL-9B

## Resumen

PrismPromQL-9B es un adaptador LoRA (PEFT) desarrollado por flintglass que especializa el modelo base Qwen/Qwen3.5-9B en la generacion y validacion de consultas PromQL para Prometheus. Resuelve un problema muy concreto del ambito SRE y observabilidad: los modelos generalistas producen PromQL sintacticamente valido pero semanticamente incorrecto o directamente invalido frente a un TSDB real, lo que rompe alertas y paneles en produccion. El adaptador se entrena exclusivamente sobre el corpus sintetico flintglass/PrismPromQL-Hard-Corpus, con tareas verificadas mediante ejecucion contra instancias Prometheus reales.

La propuesta es relevante porque demuestra que un adaptador ligero (0,2 GB de pesos, sobre un modelo de 9B) puede superar a modelos frontera de 27B a 120B en una tarea vertical, reduciendo ademas el numero medio de tokens de salida (54,6 frente a 61,3 del base). El autor reporta un salto de All-Pass@1 del 27,60% al 83,80% en su conjunto hard_test de 500 tareas y 2.000 evaluaciones contra TSDB en vivo.

No se dispone de informacion sobre longitud de contexto, parametros activos ni tipos de cuantizacion del adaptador en la model card; el contexto y la arquitectura heredan del modelo base Qwen/Qwen3.5-9B.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de Qwen/Qwen3.5-9B) + adaptador LoRA (PEFT) |
| Parametros totales | 9B (modelo base); tamano del adaptador LoRA: 0,2 GB en el repo |
| Parametros activos | no disponible (no es MoE segun la informacion disponible) |
| Longitud de contexto | no disponible (heredada de Qwen/Qwen3.5-9B) |
| Tipos de cuantizacion | no disponible para el adaptador; existe GGUF Q4_K_M publicado en flintglass/PrismPromQL-9B-GGUF |
| Idiomas soportados | en |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA); GGUF Q4_K_M en repo separado |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA acoplado a Qwen/Qwen3.5-9B, un transformer decoder-only de 9.000 millones de parametros. El adaptador se carga mediante PEFT sobre el modelo base en bfloat16 y no modifica los pesos originales, lo que permite mantener el repositorio en 0,2 GB. El checkpoint seleccionado es la epoca 3, elegida con seleccion estricta sobre el split de validacion (80,00% de All-Pass@1 en validacion).

El entrenamiento se realizo exclusivamente sobre flintglass/PrismPromQL-Hard-Corpus, un corpus sintetico 100% Apache-2.0 de tareas PromQL verificadas por ejecucion. Los splits train, validation y hard_test son disjuntos. La verificacion por ejecucion implica que cada consulta generada se evalua contra snapshots reales de TSDB Prometheus, de modo que la recompensa o filtro de calidad se basa en el resultado de ejecucion y no solo en coincidencia textual. No se menciona en la informacion disponible el uso de RLHF, DPO ni datos de fuentes no sinteticas.

## Capacidades

- Generacion de consultas PromQL para metricas, alertas y recording rules.
- Validacion sintactica frente al parser oficial de Rust promql-parser (99,60% de tasa de validez reportada).
- Verificacion de ejecucion multi-snapshot contra TSDB Prometheus en vivo (4/4 snapshots en el 83,80% de las tareas).
- Razonamiento de varios pasos sobre expresiones PromQL complejas (agregaciones, rate, histogram_quantile, selectores con etiquetas).
- Reduccion de verbosidad: 54,6 tokens medios de salida frente a 61,3 del base.
- Soporte de tool calling y agentes: no disponible en la informacion proporcionada.
- Capacidades multilingues: limitadas al ingles segun el campo language.
- Capacidades de vision o audio: no disponibles.

## Casos de uso

- Generacion automatica de alertas de Prometheus: el modelo traduce una descripcion en lenguaje natural ("alerta si la tasa de errores 5xx supera el 1% durante 5 minutos") a una expresion PromQL valida y ejecutable, reduciendo el ciclo de prueba y error en el diseno de reglas.
- Asistente de SRE en incidentes: integrado en un chatbot interno, ayuda a redactar consultas ad hoc para diagnosticar latencia, saturacion o errores durante un incidente, con la ventaja de que las consultas pasan el parser oficial en el 99,60% de los casos.
- Generacion de recording rules en pipelines de observabilidad: el adaptador puede formar parte de un pipeline que convierte dashboards o especificaciones en recording rules versionadas, validandolas antes de desplegarlas en Prometheus.
- Migracion de dashboards y reglas: al reescribir consultas heredadas o adaptarlas entre entornos, el modelo propone expresiones equivalentes y ejecutables, reduciendo el trabajo manual de validacion.
- Formacion y documentacion tecnica: genera ejemplos comentados de PromQL para guias internas de SRE, con la ventaja de que las consultas son ejecutables contra metricas reales del entorno.
- Evaluacion de calidad de reglas existentes: el modelo puede revisar consultas propuestas por ingenieros y senalar errores sintacticos o semanticos antes de que lleguen a produccion.
- Agente de autoservicio para equipos de producto: un asistente que responde preguntas sobre metricas internas traduciendo la pregunta a PromQL y devolviendo el resultado, siempre que las consultas se validen contra el TSDB antes de ejecutarse.

## Benchmarks y rendimiento

Resultados reportados por el autor en PrismPromQL hard_test (n=500 tareas, 2.000 evaluaciones contra TSDB en vivo, temperature=0.0, 0 errores de API):

| Modelo | All-Pass@1 | PromQL valido | 4/4 Exec Pass | Snapshot Pass | Tokens medios |
|---|---:|---:|---:|---:|---:|
| PrismPromQL-9B (9B) | 83,80% | 99,60% | 83,80% | 84,60% | 54,6 |
| Gemma-4-31B-IT (frontera) | 68,00% | 96,40% | 68,00% | 69,45% | 61,6 |
| Qwen3.8-27B (frontera) | 56,20% | 86,40% | 56,20% | 56,90% | 56,4 |
| Qwen3.6-35B-A3B (frontera) | 54,80% | 78,80% | 54,80% | 55,85% | 55,6 |
| DeepSeek-V3.2 (frontera) | 47,40% | 87,60% | 47,40% | 49,10% | 61,8 |
| GPT-OSS-120B (frontera) | 42,80% | 51,00% | 42,80% | 43,10% | 423,1 |
| Qwen/Qwen3.5-9B (base) | 27,60% | 71,40% | 27,60% | 28,50% | 61,3 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bfloat16: aproximadamente 18-20 GB para el modelo base de 9B mas el adaptador LoRA (0,2 GB); no confirmado en la model card.
- VRAM estimada con cuantizacion GGUF Q4_K_M: aproximadamente 6-7 GB, segun el repo flintglass/PrismPromQL-9B-GGUF.
- GPU recomendadas: A100 40GB, H100, L40S o RTX 4090 (24 GB) para bfloat16; RTX 3090, RTX 4070 Ti o GPUs con 8-12 GB para la version Q4_K_M.
- Cabe en GPU de consumo: si, en RTX 4090 con bfloat16 y en GPUs de 8 GB o mas con la version GGUF Q4_K_M.
- Opciones de despliegue: transformers + peft (recomendado para bfloat16), llama.cpp, Ollama y LM Studio con el GGUF Q4_K_M. vLLM y TGI no estan confirmados para adaptadores PEFT en la informacion disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | All-Pass@1 (hard_test) | Licencia | Disponibilidad |
|---|---:|---:|---:|---|---|
| PrismPromQL-9B | 9B (LoRA) | no disponible | 83,80% | Apache-2.0 | Hugging Face (adaptador PEFT y GGUF) |
| Qwen/Qwen3.5-9B (base) | 9B | no disponible | 27,60% | Apache-2.0 | Hugging Face |
| Gemma-4-31B-IT | 31B | no disponible | 68,00% | no disponible | no disponible |
| DeepSeek-V3.2 | no disponible | no disponible | 47,40% | no disponible | no disponible |

La comparativa se limita a los datos reportados por el autor en su hard_test; no hay evaluaciones independientes en la informacion disponible.

## Limitaciones y advertencias

- Entrenado exclusivamente con datos sinteticos: el rendimiento en metricas reales de produccion puede diferir del reportado en hard_test. El propio autor recomienda validar las consultas generadas contra el Prometheus en vivo antes de usarlas en alertas de produccion.
- El campo language se limita a ingles; no hay evidencia de calidad en castellano ni en otros idiomas.
- La tasa de All-Pass@1 del 83,80% implica que aproximadamente 1 de cada 6 tareas falla en ejecucion; no es un modelo para generar reglas sin validacion.
- La licencia Apache-2.0 permite uso comercial, pero el modelo base Qwen/Qwen3.5-9B y el corpus de entrenamiento deben cumplir sus propias condiciones; el autor declara el corpus como 100% Apache-2.0.
- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Riesgo de alucinacion en nombres de metricas y etiquetas: el modelo puede inventar metricas plausibles que no existen en el TSDB, por lo que la validacion contra el esquema real es imprescindible.
- El adaptador depende de Qwen/Qwen3.5-9B; no es un modelo autonomo y requiere cargar el base en bfloat16 o convertir a GGUF para su uso en llama.cpp/Ollama.
- No hay informacion sobre tool calling, agentes o modo de razonamiento extendido; no asumir estas capacidades sin verificacion.

## Enlaces

- Hugging Face del adaptador: https://huggingface.co/flintglass/PrismPromQL-9B
- Repositorio GGUF Q4_K_M: https://huggingface.co/flintglass/PrismPromQL-9B-GGUF
- Dataset de entrenamiento: https://huggingface.co/datasets/flintglass/PrismPromQL-Hard-Corpus
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Paper, blog o demo adicionales: no disponibles en la informacion proporcionada.
