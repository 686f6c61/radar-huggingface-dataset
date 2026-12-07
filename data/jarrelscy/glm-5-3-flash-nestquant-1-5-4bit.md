# jarrelscy/GLM-5.3-Flash-NestQuant-1.5-4bit

## Resumen

GLM-5.3-Flash-NestQuant-1.5-4bit es una cuantizacion agresiva del modelo multimodal GLM-5.3-Flash de zai-org, publicada por el usuario jarrelscy. Se trata de un transformer de tipo mezcla de expertos (MoE) con capacidad de vision, disenado para tareas de image-text-to-text, que ha sido comprimido mediante la tecnica propietaria NestQuant para reducir su huella de memoria hasta el punto de poder ejecutarse en un unico dispositivo NVIDIA DGX Spark con arquitectura ARM64.

El modelo base GLM-5.3-Flash es un modelo multimodal conversacional de la familia GLM. Esta version cuantizada emplea una configuracion mixta de 1,5 bits para los expertos base y 4 bits para los expertos "calientes" enrutados, junto con una asignacion dinamica de slots de expertos activos (2.630 slots, de los cuales 526 son fijos y 2.104 flotantes). El resultado es un checkpoint de aproximadamente 16.917 millones de parametros totales con un repositorio de 370,7 GB.

La relevancia de esta publicacion radica en que demuestra la viabilidad de servir un modelo MoE multimodal de gran tamano en hardware de un solo nodo con memoria unificada, algo que tradicionalmente requeria multiples GPU. El autor proporciona un pipeline reproducible de evaluacion (Spark Bench) con resultados documentados tanto en modo razonamiento activado como desactivado, lo que anade trazabilidad al proceso. No obstante, requiere un runtime especifico (NestQuant) y no es cargable directamente con Transformers, vLLM o MLX estandar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal (familia GLM, tag `glm5_next`) |
| Parametros totales | 16.917.224.286 |
| Parametros activos | no disponible |
| Longitud de contexto | 262.144 tokens (segun configuracion validada) |
| Tipos de cuantizacion | 1,5 bits base / 4 bits expertos calientes; FP4-g16 MLA + FP8 KV |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (requiere runtime NestQuant y ficheros de expertos preparados) |

## Arquitectura y entrenamiento

El modelo subyacente es un transformer de mezcla de expertos con capacidad multimodal (vision e image-text-to-text), identificado con la arquitectura `glm5_next` dentro de la familia GLM. La cuantizacion NestQuant aplica una estrategia diferenciada: los expertos base se almacenan a 1,5 bits mientras que los expertos enrutados "calientes" se mantienen a 4 bits, con una asignacion dinamica de slots activos (2.630 slots: 526 fijos al 20% y 2.104 flotantes, mas 8 de reserva). La seleccion de expertos se actualiza en cada token comprometido (G=1) mediante un predictor que combina 75% de jT y 25% de EMA, con semivida de 64 y hysteresis de 4.

La configuracion validada incluye decodificacion especulativa MTP2 probabilistica, atencion MLA en FP4-g16 con KV en FP8, TP1 (una sola GPU), una secuencia y un presupuesto de 2 GiB de KV para 262.144 tokens de contexto. El autor no detalla en la informacion disponible el numero de tokens de entrenamiento del modelo base, la composicion del dataset ni si hubo fases de RLHF o DPO. La innovacion principal de esta publicacion es el propio esquema de cuantizacion NestQuant y su pipeline de evaluacion reproducible, no el entrenamiento del modelo base.

## Capacidades

- Generacion de texto conversacional multi-turno.
- Procesamiento de imagenes y tareas image-text-to-text (multimodal).
- Razonamiento con modo "thinking" activable mediante `chat_template_kwargs` con `enable_thinking`.
- Razonamiento multi-paso y modo agente (el benchmark incluye preflight de herramientas estructuradas y tareas tipo IF).
- Soporte de tool calling / function calling estructurado (se menciona un "structured-tool preflight" en la validacion).
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Vision: si, segun el pipeline `image-text-to-text` y los tags.

## Casos de uso

- Evaluacion de modelos multimodales en hardware de un solo nodo: el modelo permite ejecutar un MoE multimodal de ~17B parametros en una DGX Spark, lo que facilita laboratorios de investigacion con recursos limitados.
- Asistencia conversacional con imagenes: al soportar image-text-to-text y contexto de 262.144 tokens, puede gestionar dialogos largos con documentos o capturas adjuntas.
- Razonamiento agentico con herramientas: el soporte de tool calling estructurado y el modo thinking lo hacen adecuado para pipelines de agentes que requieren planificacion multi-paso.
- Reproduccion de benchmarks: el autor publica un launcher reproducible (Spark Bench) que permite validar el modelo con 80 tareas y dos repeticiones, util para auditoria de cuantizaciones.
- Prototipado de aplicaciones multimodales en entornos ARM64: el uso de Docker linux/arm64 permite desplegar el modelo en infraestructura basada en DGX Spark.
- Investigacion sobre cuantizacion extrema: el esquema 1,5/4 bits con slots dinamicos sirve como referencia para estudiar el impacto de la compresion en calidad (KLD de 0,09006744 medido sobre 8.188 posiciones).
- Generacion de codigo y matematicas: aunque no se detallan benchmarks especificos, el modelo base GLM suele cubrir estas tareas; la informacion disponible no confirma resultados concretos.

## Benchmarks y rendimiento

| Metrica | Modo thinking on | Modo thinking off |
|---|---:|---:|
| Spark Bench TrueScore | 89,2151 / 100 | 86,6870 / 100 |
| Quality | 94,1884 / 100 | 84,3660 / 100 |
| Completion | 160/160 | 160/160 |
| Errores de transporte | 0 | 0 |
| Decode KLD | 0,09006744 (8.188 posiciones) | no disponible |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma directa; el modelo esta disenado para memoria unificada de un DGX Spark GB10 (ARM64).
- GPU recomendadas: NVIDIA DGX Spark GB10 nativo (ARM64); no se documenta soporte para A100, H100 o RTX 4090.
- Cabe en consumer GPU: no confirmado; el requisito documentado es un DGX Spark con al menos 400 GB de disco.
- Opciones de despliegue: exclusivamente el runtime NestQuant mediante la imagen Docker `docker.io/jarrelscy/nestquant@sha256:3859a4e...` mas overlays de codigo fijados. No es compatible con Transformers, vLLM ni MLX estandar.
- Latencia y throughput: no disponibles; se documenta decodificacion especulativa MTP2 y TP1 con una secuencia.
- Requisitos adicionales: soporte Docker GPU, telemetria de memoria en `/proc/spl/kstat/zfs/arcstats`, y reinicio automatico tras el primer empaquetado para limpiar la cache de memoria unificada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato / runtime | Notas |
|---|---|---|---|---|---|
| GLM-5.3-Flash-NestQuant-1.5-4bit | 16,9B totales | 262.144 | MIT | safetensors + NestQuant | Cuantizacion 1,5/4 bits para DGX Spark |
| zai-org/GLM-5.3-Flash (base) | no disponible | no disponible | no disponible | Transformers estandar | Modelo original sin cuantizar |
| Alternativas de la misma categoria | no disponible | no disponible | no disponible | no disponible | No se dispone de datos comparables en la informacion proporcionada |

## Limitaciones y advertencias

- Requiere el runtime NestQuant y ficheros de expertos preparados; no es cargable con Transformers, vLLM o MLX estandar.
- El esquema de cuantizacion es de 1,5 bits base / 4 bits expertos calientes, lo que puede degradar la calidad frente al modelo BF16 original; el KLD medido es de 0,09006744.
- Los resultados de Spark Bench son "stochastic observed outcomes"; el comando fija la metodologia y configuracion, no las trayectorias generadas.
- El modelo esta pensado para un unico DGX Spark ARM64; no se documenta soporte para otras GPU.
- Riesgo de alucinacion: no cuantificado en la informacion disponible.
- Sesgos conocidos: no disponibles.
- Idiomas soportados: no disponibles; no se puede confirmar cobertura multilingue.
- Restricciones de licencia: MIT, lo que permite uso comercial, pero el modelo base puede tener condiciones adicionales no reflejadas.
- El repositorio ocupa 370,7 GB y requiere al menos 400 GB de disco.
- Se recomienda validar el comportamiento en produccion con el pipeline de evaluacion reproducible antes de desplegar.

## Enlaces

- Hugging Face: https://huggingface.co/jarrelscy/GLM-5.3-Flash-NestQuant-1.5-4bit
- Modelo base: https://huggingface.co/zai-org/GLM-5.3-Flash
- Resultados Spark Bench thinking on (GitHub): https://github.com/jarrelscy/spark-bench/tree/39b1edbcf41058e3313491a062e95b0fa87d6a11/results/nestquant-spark-thinking-on-20261015
- Resultados Spark Bench thinking off (GitHub): https://github.com/jarrelscy/spark-bench/tree/d6efbe8/results/nestquant-spark-sampled-ahead-20261013
- Evidencia KLD y capturas: https://huggingface.co/jarrelscy/GLM-5.3-Flash-NestQuant-1.5-4bit/tree/98e1106f01798a942fb824c55d1e223a4dd8a0b7/evaluations/spark-decode-sampled-ahead-20261013
- Receta fuente fijada (NestQuant): https://github.com/jarrelscy/nestquant/tree/spark-bench-reproduction-20261015-v9/spark/flash/sampled_ahead_sentinel
- Launcher de reproduccion: https://raw.githubusercontent.com/jarrelscy/spark-bench/228ff83a27608189efb82349e4adf13bfb253e8f/scripts/reproduce_nestquant_single_spark.sh
