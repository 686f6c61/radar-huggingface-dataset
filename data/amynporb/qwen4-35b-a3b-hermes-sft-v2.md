# amynporb/Qwen4-35B-A3B-Hermes-SFT-v2

## Resumen

Qwen4-35B-A3B-Hermes-SFT-v2 es un adaptador LoRA de ajuste supervisado (SFT) publicado por el usuario amynporb sobre el modelo base Qwen/Qwen4-35B-A3B, un modelo de mezcla de expertos (MoE) de 35B parametros totales y 3B activos. El adaptador se entrena con QLoRA (r=32, alfa=64) sobre las proyecciones q/k/v/o y los expertos MoE en 4 bits, utilizando exclusivamente trazas publicas de profesores en formato Pi procedentes de tareas de SWE-bench y agentes de terminal.

El objetivo declarado es mejorar el comportamiento agente en entornos de terminal (Terminal-Bench 2.1), pero el propio autor advierte de que los resultados quedan por debajo del modelo base sin modificar y del modelo fusionado, y que no lo recomienda como modelo de produccion. En la submuestra de 25 tareas obtiene 8/25 aciertos frente a 17/25 del base y 13/25 del fusionado, con 7 tareas terminadas por tiempo de espera agotado (AgentTimeoutError). Es, por tanto, un artefacto de investigacion con valor documental sobre el proceso de SFT, no una alternativa lista para desplegar.

El repositorio pesa 0.0 GB y contiene unicamente el adaptador (27.5 MB, 80 tensores), no los pesos completos del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (mezcla de expertos) sobre transformer, segun el modelo base Qwen4-35B-A3B; el adaptador es un LoRA QLoRA |
| Parametros totales | 35B (heredados del modelo base; el adaptador anade 80 tensores, 27.5 MB) |
| Parametros activos | 3B (heredados del modelo base, segun el nombre A3B) |
| Longitud de contexto | 8,192 tokens (ventana usada en entrenamiento; la del base no se especifica) |
| Tipos de cuantizacion | QLoRA 4 bits para expertos MoE durante entrenamiento; en inferencia se reportan IQ3_S y q4_g64 |
| Idiomas soportados | no disponible |
| Licencia | other (heredada del modelo base; condiciones no detalladas) |
| Formato de pesos | safetensors (adapter_model.safetensors + adapter_config.json), compatible con el base Qwen/Qwen4-35B-A3B |

## Arquitectura y entrenamiento

El adaptador se aplica sobre la revision 849378c8db0d4537b7c6731738147378729d8920 de Qwen/Qwen4-35B-A3B sin modificar. El entrenamiento es un SFT con QLoRA de rango 32 y alfa 64, dirigido a las proyecciones q/k/v/o y a los expertos MoE cuantizados en 4 bits. Se uso tasa de aprendizaje 2e-5 con decaimiento coseno, 1 epoca, secuencia de 8,192 tokens, micro-batch 1 con acumulacion de gradiente 16, precision bf16 y 651 pasos, con un coste total de 14 h 17 m en una A100 de 80 GB.

Los datos son 10,402 filas de entrenamiento y 216 de desarrollo, con retencion por familia de 500, extraidos de trazas publicas de profesores en formato Pi: pupno/swe-rebench-v2.1-deepseek-v4.1-flash-pi-agent-successful-traces (3,573), pupno/...-a11-agent-... (3,524) y whitecircle/swe-rebench-v2-glm-5.1-pi-agent-successful-traces (7,767). Las trazas se recortaron a 8,192 tokens con reparto 50/50 entre prefijo y cola, se filtraron con un escaneo de 13-gramas contra TB21, SWE-bench y cybench (629 filas eliminadas) y se deduplicaron (75 filas eliminadas). La perdida de evaluacion en desarrollo evoluciono de 0.5176 en el paso 0 a 0.3931 en el paso 651, con meseta desde el paso 400 (0.3942).

## Capacidades

- Generacion de texto y razonamiento sobre el modelo base Qwen4-35B-A3B; el adaptador no anade capacidades nuevas, solo ajusta el estilo de actuacion agente.
- Ejecucion de tareas de agente en terminal: el entrenamiento se orienta a trazas de agentes Pi en entornos de terminal, con tareas como gestion de git, edicion de ficheros y analisis de logs.
- Soporte de tool calling y uso de herramientas de sistema, inferido del formato de trazas de agente empleado en el dataset.
- Razonamiento multi-paso en tareas de ingenieria de software, con ventana de 8,192 tokens.
- Capacidades multilingues: no disponibles (el campo de idiomas no esta informado).
- Capacidades especiales (modo thinking, vision, audio): no disponibles en la informacion proporcionada.

## Casos de uso

- Investigacion sobre SFT de agentes en entornos de terminal: el adaptador sirve como referencia reproducible de un pipeline QLoRA sobre un MoE de 35B, con hiperparametros, datos y curva de perdida documentados, para estudiar por que el ajuste degrada el rendimiento agente respecto al base.
- Analisis de fallos de bucle en agentes: el autor documenta que el bucle patologico de la v1 (173 comandos identicos) se reduce a un maximo de 15 comandos repetidos en el filtro de corte, lo que permite estudiar estrategias de deteccion de bucles.
- Generacion de codigo asistida en tareas de mantenimiento de repositorios: tareas como fix-git, git-leak-recovery, git-multibranch y modernize-scientific-stack pasan en la evaluacion, por lo que el adaptador puede emplearse en prototipos de automatizacion de tareas git concretas.
- Evaluacion comparativa de adaptadores: sirve para comparar tecnicas de SFT (v1 frente a v2, base frente a fusionado) en un conjunto fijo de tareas de Terminal-Bench 2.1.
- Extraccion de patrones de trazas de profesores: el dataset filtrado y deduplicado puede reutilizarse para entrenar otros adaptadores de agente con criterios de limpieza reproducibles.
- Formacion y benchmarking de infraestructura de inferencia: los experimentos usan motores y cuantizaciones concretas (IQ3_S, q4_g64, NInfer 2026-12-17.9), utiles para validar pipelines de inferencia MoE en 4 bits.
- No se recomienda su uso en atencion al cliente, produccion ni tareas generales de texto: el propio autor lo desaconseja explicitamente.

## Benchmarks y rendimiento

Resultados publicados en Terminal-Bench 2.1 (Harbor 0.28.0, agente pi 1.10.0), una unica tentativa por tarea (k=1):

| Ejecucion | Pesos | Motor / artefacto | Aciertos | Media |
|---|---|---|---:|---:|
| Base sin modificar | Qwen4-35B-A3B | IQ3_S nativo, NInfer 2026-12-15.1 | 59/89 | 0.678 |
| Fusionado | base + adaptador Hermes | IQ3_S vision, NInfer 2026-12-16.5 | 34/89 | 0.395 |
| SFT v1 | fusionado + SFT v1 | v4 q4_g64, NInfer 2026-12-17.9 | 2/15 (subconjunto de 25, abortado) | 0.18 |
| SFT v2 (este) | base + este adaptador | v4 q4_g64, NInfer 2026-12-17.9 | 8/25 (subconjunto) | no disponible |

En el subconjunto de 25 tareas, el modelo obtiene 8/25 aciertos con 7 AgentTimeoutError; en las mismas tareas el base logra 17/25 y el fusionado 13/25. En el micro-conjunto de 6 tareas obtiene 3/6 (fix-git, git-leak-recovery, log-summary-date-ranges) frente a 5/6 del control fusionado pre-SFT y 2/6 de la v1. Las tareas superadas son fix-git, git-leak-recovery, git-multibranch, headless-terminal, hf-model-inference, modernize-scientific-stack, mteb-leaderboard y nginx-request-logging. El autor advierte de que la comparacion con el base no es con el mismo motor (version eliminada). No hay datos de MMLU, HumanEval, GSM8K ni otros benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el base tiene 35B parametros totales y 3B activos, por lo que en 4 bits (q4_g64) el peso ronda los 18-20 GB y en IQ3_S algo menos, pero son estimaciones no confirmadas por el autor.
- GPU recomendadas: el entrenamiento se realizo en una A100 de 80 GB; para inferencia no se indican GPU concretas.
- GPU de consumo: no confirmado; con cuantizacion de 4 bits el modelo podria acercarse al limite de tarjetas de 24 GB, pero no hay dato publicado.
- Opciones de despliegue: el autor reporta ejecuciones con NInfer (versiones 2026-12-15.1, 2026-12-16.5 y 2026-12-17.9) y cuantizaciones IQ3_S y q4_g64. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; 7 de 25 tareas terminaron por AgentTimeoutError, lo que sugiere tiempos de ejecucion elevados en el entorno de evaluacion.
- Almacenamiento: el adaptador ocupa 27.5 MB; los pesos del base se descargan aparte.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Terminal-Bench 2.1 | Licencia | Disponibilidad |
|---|---|---|---:|---|---|
| Qwen4-35B-A3B (base) | 35B totales / 3B activos | no disponible | 59/89 (media 0.678) | no disponible | Hugging Face |
| Base + adaptador Hermes | 35B / 3B | no disponible | 34/89 (media 0.395) | other | Hugging Face |
| Qwen4-35B-A3B-Hermes-SFT-v2 | 35B / 3B | 8,192 en entrenamiento | 8/25 en subconjunto | other | Hugging Face |
| Qwen4-35B-A3B-Hermes-SFT-v1 | 35B / 3B | no disponible | 2/15 en subconjunto | other | no disponible |

La comparativa se limita a variantes del mismo base; no se dispone de datos de modelos alternativos de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- Rendimiento inferior al modelo base: 8/25 frente a 17/25 en el subconjunto de 25 tareas de Terminal-Bench 2.1, y 3/6 frente a 5/6 en el micro-conjunto de 6 tareas.
- El autor lo declara explicitamente no recomendado como modelo de produccion.
- 7 de 25 tareas terminan en AgentTimeoutError, lo que indica problemas de latencia o de finalizacion de tareas.
- Persisten bucles de comandos repetidos, aunque reducidos respecto a la v1 (maximo de 15 comandos repetidos frente a 173).
- La comparacion con el base no se hizo con el mismo motor de inferencia, por lo que la magnitud de la degradacion no es directamente atribuible solo al adaptador.
- Evaluacion con una unica tentativa por tarea (k=1), sin intervalos de confianza ni repeticiones.
- Licencia "other" heredada del base: las condiciones de uso comercial no estan detalladas y deben verificarse en el repositorio del modelo base.
- Idiomas soportados no informados; no hay garantia de comportamiento multilingue.
- Sesgos conocidos y riesgo de alucinacion: no documentados en la informacion disponible.
- Solo se distribuye el adaptador; es imprescindible descargar Qwen/Qwen4-35B-A3B y fusionarlo o cargarlo como LoRA.

## Enlaces

- Repositorio del adaptador: https://huggingface.co/amynporb/Qwen4-35B-A3B-Hermes-SFT-v2
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Dataset de trazas (DeepSeek): https://huggingface.co/datasets/pupno/swe-rebench-v2.1-deepseek-v4.1-flash-pi-agent-successful-traces
- Dataset de trazas (GLM): https://huggingface.co/datasets/whitecircle/swe-rebench-v2-glm-5.1-pi-agent-successful-traces
- Dataset de trazas (a11): https://huggingface.co/datasets/pupno/swe-rebench-v2.1-a11-agent-successful-traces (nombre inferido del texto de la model card; no verificado)
- Paper, blog, repositorio de codigo y demos: no disponibles en la informacion proporcionada.
