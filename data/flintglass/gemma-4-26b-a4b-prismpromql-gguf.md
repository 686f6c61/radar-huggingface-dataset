# flintglass/Gemma-4-26B-A4B-PrismPromQL-GGUF

## Resumen

Gemma-4-26B-A4B-PrismPromQL-GGUF es la cuantizacion GGUF en formato Q4_K_M del modelo flintglass/Gemma-4-26B-A4B-PrismPromQL, un ajuste fino de google/gemma-4-26b-a4b-it especializado en la generacion de consultas PromQL para Prometheus y sistemas de observabilidad. Lo publica el usuario flintglass y esta pensado para inferencia local inmediata en Ollama, llama.cpp y LM Studio, sin necesidad de infraestructura de servidor.

El modelo parte de una arquitectura Gemma 4 de tipo Mixture-of-Experts con 26B de parametros totales y aproximadamente 4B activos (de ahi la denominacion A4B), lo que permite un coste de computo por token propio de un modelo de ~4B manteniendo la capacidad de uno de 26B. El ajuste se realizo sobre el corpus flintglass/PrismPromQL-Hard-Corpus y el autor reporta mejoras sustanciales en tareas de PromQL verificadas por ejecucion: pasa de un 20,40% de All-Pass@1 en el modelo base a un 83,20% en la version ajustada, con un 100% de PromQL valido segun el parser en Rust promql-parser.

Su relevancia actual reside en que cubre un nicho muy concreto (SRE, DevOps y observabilidad) donde los modelos generalistas fallan con frecuencia al generar consultas PromQL sintacticamente validas y semanticamente correctas frente a un TSDB real. Al distribuirse como GGUF Q4_K_M de 16,8 GB en un repositorio, se puede desplegar en una estacion de trabajo con GPU de consumo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (Gemma 4, variante 26B-A4B) |
| Parametros totales | 25.233.142.046 (~25,2B) |
| Parametros activos | ~4B (denominacion A4B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M (GGUF); el modelo base en BF16 esta en el repo flintglass/Gemma-4-26B-A4B-PrismPromQL |
| Idiomas soportados | en |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (llama.cpp); modelo base en safetensors/BF16 |

## Arquitectura y entrenamiento

El modelo es un ajuste fino (fine-tuning) de google/gemma-4-26b-a4b-it, un transformer con arquitectura Mixture-of-Experts de 26B de parametros totales y ~4B activos por token. Esta configuracion reduce el coste de inferencia respecto a un modelo denso de 26B, ya que solo se activa una fraccion de los expertos en cada paso, manteniendo la capacidad representacional del modelo completo. No se dispone de informacion detallada sobre el numero de capas, dimensiones de atencion, numero de expertos ni longitud de contexto nativa en la informacion proporcionada.

El entrenamiento del ajuste se realizo sobre el dataset flintglass/PrismPromQL-Hard-Corpus, orientado a tareas de generacion de PromQL de dificultad alta. El autor indica que los resultados se verificaron por ejecucion (execution-verified) contra un TSDB real y mediante el parser promql-parser en Rust, lo que sugiere un pipeline de evaluacion con validacion sintactica y semantica. No se especifica si se emplearon tecnicas de RLHF, DPO o solo supervised fine-tuning, ni el numero de tokens de entrenamiento. La cuantizacion Q4_K_M se aplico sobre el modelo fusionado en BF16.

## Capacidades

- Generacion de consultas PromQL para Prometheus, con validacion sintactica del 100% segun promql-parser en el conjunto de evaluacion hard_test (n=500).
- Razonamiento sobre metricas y series temporales: el modelo produce consultas que pasan ejecucion real contra un TSDB en el 83,20% de los casos (4/4 Exec Pass).
- Generacion de texto conversacional en ingles (tag conversational en el Hub).
- Capacidad de seguir instrucciones tecnicas del dominio SRE/DevOps/observabilidad.
- No se documenta soporte de tool calling, function calling, agentes multi-paso, vision, audio ni modo de razonamiento extendido en la informacion disponible.
- Capacidades multilingues: solo ingles (en); no se declara soporte de otros idiomas.
- Integracion con ecosistema llama.cpp/Ollama/LM Studio mediante formato GGUF.

## Casos de uso

- Asistente de SRE para redaccion de alertas: el modelo traduce descripciones en lenguaje natural ("p99 de latencia por servicio en 5 minutos") a consultas PromQL validas, reduciendo el tiempo de configuracion de reglas de alerta en Prometheus.
- Generacion automatica de dashboards: integrado en una herramienta que, a partir de una especificacion textual del panel deseado, produce las consultas PromQL que alimentan cada grafica de Grafana.
- Revision de consultas existentes en pipelines de CI: el modelo puede validar y corregir consultas PromQL antes de desplegarlas, aprovechando su 100% de validez sintactica en el conjunto de evaluacion.
- Chatbot interno de observabilidad: asistente conversacional para equipos de desarrollo que responde preguntas sobre metricas disponibles y sugiere consultas, con inferencia local en Ollama sin enviar datos a la nube.
- Automatizacion de runbooks: generacion de consultas de diagnostico a partir de descripciones de incidentes, para inclusion en runbooks y scripts de postmortem.
- Formacion y onboarding de equipos: herramienta interactiva que explica y genera PromQL para ingenieros que se inician en Prometheus, ejecutandose en local en una estacion de trabajo.
- Generacion de reglas de grabacion (recording rules): el modelo produce expresiones PromQL complejas que pueden convertirse en recording rules de Prometheus para precomputar metricas agregadas.

## Benchmarks y rendimiento

Resultados reportados por el autor en el conjunto PrismPromQL hard_test (n=500), con el modelo fusionado en BF16 antes de la cuantizacion Q4_K_M:

| Modelo | All-Pass@1 | Valid PromQL | 4/4 Exec Pass | Snapshot Pass | Avg Tokens |
|---|---:|---:|---:|---:|---:|
| Gemma-4-26B-A4B-PrismPromQL (26B-A4B) | 83,20% | 100,00% | 83,20% | 84,30% | 62,6 |
| Gemma-4-31B-IT (Frontier) | 68,00% | 96,40% | 68,00% | 69,45% | 61,6 |
| Qwen3.8-27B (Frontier) | 56,20% | 86,40% | 56,20% | 56,90% | 56,4 |
| Qwen3.6-35B-A3B (Frontier) | 54,80% | 78,80% | 54,80% | 55,85% | 55,6 |
| DeepSeek-V3.2 (Frontier) | 47,40% | 87,60% | 47,40% | 49,10% | 61,8 |
| GPT-OSS-120B (Frontier) | 42,80% | 51,00% | 42,80% | 43,10% | 423,1 |
| google/gemma-4-26b-a4b-it (Base) | 20,40% | 26,00% | 20,40% | 20,40% | 264,3 |

La mejora del ajuste respecto al modelo base es de +62,80 puntos en All-Pass@1 y el modelo ajustado supera a todos los modelos frontier listados en la comparativa del autor. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el archivo GGUF Q4_K_M ocupa 16,8 GB, por lo que se necesita al menos ~17-18 GB de VRAM para cargarlo completo en GPU; con offload parcial a CPU puede ejecutarse con menos VRAM a costa de latencia.
- GPU recomendadas: NVIDIA RTX 4090 (24 GB), RTX 3090 (24 GB), A100 (40/80 GB), H100 (80 GB), L40S (48 GB). Cabe en GPU de consumo de gama alta con 24 GB de VRAM.
- No cabe en GPUs de consumo con 8-16 GB de VRAM sin offload parcial a CPU o cuantizacion adicional (no se ofrece Q2/Q3 en el repo).
- Opciones de despliegue: Ollama (`ollama run hf.co/flintglass/Gemma-4-26B-A4B-PrismPromQL-GGUF:Q4_K_M`), llama.cpp (`llama-cli -hf ...`), LM Studio. No se documenta despliegue con vLLM ni TGI en la informacion disponible.
- Latencia y throughput estimados: no disponibles. El modelo tiene ~4B parametros activos por token, lo que reduce el coste de computo respecto a un denso de 26B, pero no se publican cifras de tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | All-Pass@1 (PromQL hard_test) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Gemma-4-26B-A4B-PrismPromQL-GGUF | 26B totales / ~4B activos | no disponible | 83,20% | Apache-2.0 | GGUF en HF |
| Gemma-4-31B-IT | 31B | no disponible | 68,00% | no disponible | no disponible |
| Qwen3.8-27B | 27B | no disponible | 56,20% | no disponible | no disponible |
| Qwen3.6-35B-A3B | 35B totales / ~3B activos | no disponible | 54,80% | no disponible | no disponible |
| DeepSeek-V3.2 | no disponible | no disponible | 47,40% | no disponible | no disponible |
| GPT-OSS-120B | 120B | no disponible | 42,80% | no disponible | no disponible |
| google/gemma-4-26b-a4b-it | 26B totales / ~4B activos | no disponible | 20,40% | no disponible | no disponible |

La comparativa se limita al benchmark PromQL del autor; no se dispone de datos de contexto, licencias ni disponibilidad de los modelos frontier listados en la informacion proporcionada.

## Limitaciones y advertencias

- Especializacion muy estrecha: el ajuste esta orientado a PromQL y puede degradar capacidades generalistas del modelo base en otras tareas.
- Solo ingles: el modelo no declara soporte de castellano ni otros idiomas; las consultas y explicaciones se generaran en ingles.
- Riesgo de alucinacion en nombres de metricas y etiquetas: aunque la sintaxis PromQL sea valida, la consulta puede referirse a metricas inexistentes en el TSDB del usuario; se recomienda validacion contra el esquema real antes de produccion.
- El benchmark reportado (83,20% All-Pass@1) procede del autor y no ha sido replicado de forma independiente; el conjunto hard_test es propio del autor.
- Tamano del repositorio de 16,8 GB: requiere hardware con VRAM suficiente o aceptar offload a CPU con la consiguiente penalizacion de latencia.
- Licencia Apache-2.0 permite uso comercial, pero se debe verificar la licencia del modelo base google/gemma-4-26b-a4b-it, que no se detalla en la informacion disponible.
- El modelo tiene 0 descargas y 0 likes en el Hub en el momento de la consulta: no hay evidencia de uso en produccion por terceros.
- No se documenta longitud de contexto, por lo que no se puede garantizar el rendimiento en conversaciones largas o consultas con muchas metricas de referencia.

## Enlaces

- Repositorio GGUF: https://huggingface.co/flintglass/Gemma-4-26B-A4B-PrismPromQL-GGUF
- Modelo base ajustado: https://huggingface.co/flintglass/Gemma-4-26B-A4B-PrismPromQL
- Dataset de entrenamiento: https://huggingface.co/datasets/flintglass/PrismPromQL-Hard-Corpus
- Modelo original de Google: google/gemma-4-26b-a4b-it (referenciado en la model card; URL no proporcionada en la informacion disponible)
