# audience024/adaption_logmedic_incident_diagnosis

## Resumen

`adaption_logmedic_incident_diagnosis` es un adaptador LoRA (PEFT) entrenado mediante SFT sobre el modelo base Qwen/Qwen3.5-2B. Lo publica el usuario audience024 y su entrenamiento se ha realizado con la plataforma AutoScientist de Adaption Labs sobre un conjunto de datos sintetico denominado LogMedic, orientado al diagnostico de incidentes en backends de produccion a partir de fragmentos anonimizados de logs.

El adaptador resuelve una tarea muy acotada: dada una porcion corta de log de produccion, generar un diagnostico estructurado con causa raiz, evidencia citada del log, mitigacion inmediata y pasos de verificacion. Al estar construido sobre un modelo de 2B parametros y ocupar apenas 0.1 GB en el repositorio, es ligero y desplegable en hardware modesto, lo que lo hace relevante para equipos de SRE y plataforma que quieran automatizar el triaje inicial de incidentes sin depender de modelos de gran tamano.

No es un modelo de proposito general: se distribuye como adaptador LoRA que debe combinarse con el modelo base Qwen/Qwen3.5-2B, y su utilidad esta restringida al dominio de diagnostico de incidentes con logs en ingles y notas de ingenieros en chino.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (adaptador LoRA sobre Qwen/Qwen3.5-2B) |
| Parametros totales | No disponible (adaptador LoRA con r=16, alpha=32 sobre modelo base de 2B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (heredada del modelo base Qwen/Qwen3.5-2B) |
| Tipos de cuantizacion | Adaptador guardado en FP32; el modelo base admite las cuantizaciones soportadas por transformers/peft |
| Idiomas soportados | Ingles (en) y chino (zh) |
| Licencia | other (la misma que el modelo base Qwen/Qwen3.5-2B) |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen/Qwen3.5-2B, un transformer decoder-only de 2.000 millones de parametros. El entrenamiento es SFT con LoRA: rango 16, alpha 32, dropout 0, modulos entrenables `k_proj, up_proj, o_proj, q_proj, down_proj, v_proj, gate_proj`. Se han usado 3 epocas, batch size 8, learning rate 2e-4, scheduler coseno con 0.5 ciclos, warmup ratio 0.1, weight decay 0.01, max grad norm 1 y `train_on_inputs` desactivado. El entrenamiento se ha hecho en precision mixta BF16, con pesos maestros FP32 del adaptador, que se guardan directamente en FP32 sin cuantizar.

Los datos de entrenamiento son sinteticos: la model card menciona 962 filas de datos adaptados con distribucion de dominio code (81%), technology (19%) y science (1%), y en la seccion de LogMedic se describe un conjunto de 1.200 ejemplos sinteticos de log-a-diagnostico que cubren agotamiento de pool de base de datos, consultas lentas y deadlocks, stampede y eviction en Redis, backlog de colas, fallos DNS/TLS, timeouts y errores 429 de servicios upstream, OOM y GC de JVM, OOMKilled y CrashLoopBackOff en Kubernetes, disco lleno, saturacion de thread pool y regresiones de configuracion o despliegue. El pipeline Adaptive Data de Adaption mejoro su puntuacion de calidad de 8/10 a 9.1/10 (+13.7%). No se detalla el numero total de tokens de entrenamiento ni si hubo etapas de RLHF o DPO.

## Capacidades

- Generacion de texto en ingles y chino, orientada a diagnosticos tecnicos estructurados.
- Analisis de fragmentos de log de produccion anonimizados para extraer causa raiz.
- Generacion de evidencia citando explicitamente lineas del log de entrada.
- Propuesta de mitigacion inmediata y pasos de verificacion.
- Cobertura de un catalogo concreto de fallos: pool de base de datos, deadlocks, Redis, colas, DNS/TLS, timeouts, 429, OOM/GC de JVM, Kubernetes (OOMKilled, CrashLoopBackOff), disco, thread pool y regresiones de despliegue.
- No se documenta soporte de tool calling, function calling, agentes multi-paso, vision, audio ni modo de razonamiento explicito.

## Casos de uso

- Triaje automatizado de alertas en guardia: al recibir una alerta de PagerDuty con un extracto de log, el adaptador genera un diagnostico preliminar con causa raiz probable y mitigacion inmediata, acelerando la primera respuesta del on-call.
- Asistente de postmortems: a partir de logs anonimizados de un incidente, produce un borrador estructurado con evidencia citada que el equipo de SRE revisa antes de publicar el postmortem.
- Enriquecimiento de tickets de soporte interno: en una cola de incidencias tecnicas, el modelo clasifica y resume el fallo subyacente y propone acciones de verificacion para el ingeniero asignado.
- Automatizacion en pipelines de observabilidad: integrado en un sistema que consume logs de Loki o Elastic y genera diagnosticos candidatos que se adjuntan a alertas o canales de Slack.
- Formacion de ingenieros junior: como generador de casos de estudio sinteticos a partir de logs historicos, con diagnostico de referencia para comparar con la respuesta del alumno.
- Prototipado rapido de asistentes de operaciones: al ser un adaptador ligero sobre un modelo de 2B, sirve para validar flujos de diagnostico asistido en entornos de staging antes de invertir en modelos mayores.
- Analisis de regresiones de despliegue: ante logs de un rollout fallido, el modelo propone hipotesis de regresion de configuracion o despliegue y pasos de rollback verificables.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. La model card reporta una evaluacion propia de Adaption AutoScientist con una tasa de victoria del 97% frente al 3% del modelo base en su conjunto de evaluacion, y menciona evaluaciones en un conjunto de test held-out in-distribution y en un conjunto de test de dominio mas amplio para medir generalizacion. No se proporcionan metricas numericas detalladas de esos conjuntos.

## Requisitos de hardware

- VRAM estimada para inferencia: al tratarse de un adaptador LoRA sobre un modelo base de 2B, la huella en inferencia la determina el modelo base. En FP16/BF16 se situa en torno a 4-6 GB de VRAM; en cuantizacion de 8 bits, alrededor de 2-3 GB; en 4 bits, en torno a 1,5-2 GB. El adaptador en si ocupa una fraccion minima (repositorio de 0.1 GB).
- GPU recomendadas: cualquier GPU consumer con 6-8 GB de VRAM o superior es suficiente en cuantizacion; para FP16 comodo se recomienda una RTX 3060 12 GB, RTX 4070, RTX 4090 o superior. En entornos de servidor, A100, H100, L40S o L4 son mas que suficientes.
- Cabe en GPU consumer: si, en tarjetas con 6-8 GB de VRAM o mas, especialmente con cuantizacion de 4 u 8 bits.
- Opciones de despliegue: transformers + peft (con `merge_and_unload` para fusionar el adaptador y acelerar la inferencia), vLLM (soportando adaptadores LoRA), TGI, llama.cpp u Ollama si se convierte el modelo fusionado a GGUF. El snippet de la model card usa `transformers` y `peft`.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de comparativas publicadas frente a modelos equivalentes en la informacion proporcionada. Como referencia estructural, el adaptador comparte base con Qwen/Qwen3.5-2B (2B parametros, licencia del modelo base) y su nicho es el diagnostico de incidentes sobre logs, donde no se identifican alternativas publicas comparables en la informacion disponible.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| adaption_logmedic_incident_diagnosis | LoRA r=16 sobre base 2B | No disponible | 97% win rate vs base (evaluacion propia) | other (heredada) | Hugging Face |
| Qwen/Qwen3.5-2B (base) | 2B | No disponible | 3% win rate en la evaluacion propia del adaptador | Licencia de Qwen | Hugging Face |
| Alternativas comparables | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Entrenado exclusivamente con datos sinteticos: la generalizacion a logs reales de produccion no esta garantizada y puede degradarse ante formatos, servicios o patrones de error no presentes en el conjunto de entrenamiento.
- Cobertura linguistica limitada a ingles y chino; no se ha entrenado para logs o notas en castellano ni en otros idiomas.
- Riesgo de alucinacion en la causa raiz o en las citas de evidencia: el modelo puede inventar lineas de log o atribuir causas no respaldadas por la entrada, por lo que toda salida debe verificarse contra telemetria real.
- No sustituye el juicio del on-call: la propia model card advierte de que no es un reemplazo de la toma de decisiones humana.
- Licencia "other" heredada de Qwen/Qwen3.5-2B: es necesario revisar los terminos del modelo base antes de cualquier uso comercial o redistribucion.
- El adaptador requiere cargar el modelo base Qwen/Qwen3.5-2B; no es un modelo autonomo y su despliegue depende de la disponibilidad y licencia de la base.
- No se documentan capacidades de tool calling, agentes o vision, por lo que no debe asumirse su disponibilidad.
- No hay informacion sobre sesgos especificos, longitud de contexto efectiva ni metricas de latencia en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/audience024/adaption_logmedic_incident_diagnosis
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Adaption Labs: https://adaptionlabs.ai
