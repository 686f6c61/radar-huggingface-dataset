# mradermacher/Ordinary-Night-26B-A4B-GGUF

## Resumen

Ordinary-Night-26B-A4B-GGUF es una coleccion de cuantizaciones estaticas en formato GGUF del modelo base Ordinary-Night-26B-A4B, publicado por el usuario Sorihon en Hugging Face y convertido a GGUF por mradermacher. El nombre del modelo sugiere una arquitectura de mezcla de expertos (MoE) con aproximadamente 26.000 millones de parametros totales y unos 4.000 millones de parametros activos por token, aunque esta informacion no aparece confirmada de forma explicita en la model card. El repositorio pesa 91,2 GB e incluye las cuantizaciones de tipo F16, Q8_0, Q6_K, Q5_K_M, Q5_K_S, Q4_K_M, Q4_K_S, Q3_K_L, Q3_K_M, Q3_K_S, Q2_K e IQ4_XS.

El modelo esta orientado a uso conversacional, segun la etiqueta "conversational" del repositorio, y esta pensado para su despliegue en entornos locales mediante llama.cpp u otras herramientas compatibles con GGUF. No se dispone de informacion sobre la licencia, los idiomas soportados, la longitud de contexto ni los datos de entrenamiento, ya que la model card se limita a indicar que se trata de cuantizaciones estaticas del modelo de Sorihon.

La relevancia de este repositorio radica en que facilita el acceso al modelo base en formatos cuantizados que permiten su ejecucion en hardware de consumo, algo especialmente util para una arquitectura MoE de este tamano. Sin embargo, la ausencia de documentacion tecnica y de datos de evaluacion limita seriamente su uso en produccion sin una validacion previa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (inferida del sufijo A4B; no confirmada en la model card) |
| Parametros totales | 25.971.339.550 (~26B) |
| Parametros activos | ~4B (inferido del sufijo A4B; no confirmado) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | F16, Q8_0, Q6_K, Q5_K_M, Q5_K_S, Q4_K_M, Q4_K_S, Q3_K_L, Q3_K_M, Q3_K_S, Q2_K, IQ4_XS |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | GGUF (cuantizaciones estaticas); el modelo original se distribuye presumiblemente en safetensors |

## Arquitectura y entrenamiento

No se dispone de informacion detallada sobre la arquitectura del modelo base. El sufijo "A4B" en el nombre sugiere una arquitectura de mezcla de expertos con aproximadamente 4.000 millones de parametros activos sobre un total de 26.000 millones, patron habitual en modelos como las variantes A3B de Qwen. No obstante, la model card del repositorio de cuantizaciones no confirma esta estructura ni proporciona detalles sobre el numero de expertos, el mecanismo de enrutamiento o la atencion utilizada.

Tampoco hay informacion sobre el proceso de entrenamiento: numero de tokens, composicion del dataset, tecnicas de alineacion como RLHF o DPO, ni innovaciones tecnicas especificas. El repositorio de mradermacher es unicamente una conversion a GGUF del modelo original de Sorihon, por lo que cualquier detalle arquitectonico o de entrenamiento deberia consultarse en el repositorio del modelo base.

## Capacidades

- Generacion de texto y conversacion multi-turno, segun la etiqueta "conversational" del repositorio.
- Compatibilidad con endpoints de inferencia (etiqueta "endpoints_compatible").
- Ejecucion local mediante llama.cpp y herramientas derivadas (Ollama, LM Studio, etc.) gracias al formato GGUF.
- Capacidades de razonamiento, codigo, matematicas, tool calling o agentes: no disponibles en la informacion proporcionada.
- Capacidades multilingues: no disponibles.
- Capacidades especiales (vision, audio, modo thinking): no disponibles.

## Casos de uso

- Despliegue local en estaciones de trabajo: las cuantizaciones Q4_K_M e IQ4_XS permiten ejecutar un modelo de ~26B con ~4B activos en GPUs de consumo, lo que facilita prototipado sin depender de servicios en la nube.
- Experimentacion con arquitecturas MoE: util para investigadores que quieran estudiar el comportamiento de un modelo MoE de este tamano en hardware limitado, comparando el rendimiento entre cuantizaciones.
- Chat conversacional offline: la etiqueta "conversational" sugiere uso en asistentes locales donde la privacidad de los datos es prioritaria y no se desea enviar informacion a terceros.
- Evaluacion comparativa de cuantizaciones: el repositorio ofrece doce variantes de cuantizacion, lo que permite medir la degradacion de calidad y el ahorro de memoria entre Q2_K y F16 en un mismo modelo.
- Integracion en pipelines con llama.cpp: al ser GGUF, puede integrarse en aplicaciones basadas en la API de llama.cpp o en servidores compatibles con OpenAI para tareas de generacion de texto.
- Fine-tuning o destilacion sobre el modelo base: aunque el repositorio solo contiene GGUF, el modelo original de Sorihon podria servir como base para experimentos de ajuste, siempre que su licencia lo permita (no disponible).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: depende de la cuantizacion. En F16 el modelo requiere aproximadamente 52 GB solo para los pesos; en Q8_0 unos 28 GB; en Q4_K_M alrededor de 16 GB; en Q2_K cerca de 10 GB. Estas cifras son estimaciones a partir del numero de parametros y no estan confirmadas por el autor.
- GPU recomendadas: para F16 o Q8_0 se necesitan GPUs de datacenter como A100 80 GB o H100; para Q4_K_M es viable una RTX 4090 (24 GB) o una RTX 3090; para Q2_K podria caber en GPUs de 12-16 GB.
- Cabe en GPU de consumo: si, en cuantizaciones Q4 y menores, siempre que el contexto utilizado no incremente demasiado el uso de memoria KV.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, servidores compatibles con la API de OpenAI basados en llama.cpp. vLLM y TGI no soportan GGUF de forma nativa en todas sus versiones, por lo que requeririan los pesos originales en safetensors.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros totales | Parametros activos | Contexto | Licencia | Formato |
|---|---|---|---|---|---|
| Ordinary-Night-26B-A4B | ~26B | ~4B (inferido) | no disponible | no disponible | GGUF |
| Qwen3-30B-A3B | ~30B | ~3B | no disponible en la busqueda | no disponible en la busqueda | GGUF (via mradermacher) |
| Qwen3.8-9B-Distill | ~9B | no aplica (denso) | no disponible | no disponible | GGUF (via mradermacher) |

La comparativa se limita a otros modelos cuantizados por el mismo autor y mencionados en la busqueda web. No se dispone de datos de rendimiento que permitan una comparacion cuantitativa fiable.

## Limitaciones y advertencias

- Ausencia total de documentacion tecnica: no se especifican licencia, idiomas, contexto ni datos de entrenamiento, lo que impide evaluar su idoneidad para uso comercial.
- Riesgo de alucinacion: sin datos de evaluacion ni de alineacion, no es posible estimar la fiabilidad factual del modelo.
- Sesgos desconocidos: al no documentarse el dataset de entrenamiento, no se pueden identificar sesgos conocidos.
- Degradacion por cuantizacion: las variantes Q2_K y Q3_K pueden perder calidad de forma notable en tareas de razonamiento; se recomienda Q4_K_M o superior para uso serio.
- Modelo base de origen no verificado: la model card solo enlaza al repositorio de Sorihon, sin garantias sobre su procedencia, entrenamiento o licencia.
- Sin soporte oficial: al ser una cuantizacion de terceros, no hay garantias de mantenimiento ni de correccion de errores.
- Uso en produccion desaconsejado sin validacion previa: la falta de benchmarks y de licencia clara supone un riesgo legal y tecnico.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mradermacher/Ordinary-Night-26B-A4B-GGUF
- Modelo base: https://huggingface.co/Sorihon/Ordinary-Night-26B-A4B
- Perfil del autor en Hugging Face: https://huggingface.co/mradermacher
- Repositorio de solicitudes de modelos del autor: https://huggingface.co/mradermacher/model_requests
- Perfil de GitHub del autor: https://github.com/mradermacher
- Ejemplo de otra cuantizacion del autor: https://huggingface.co/mradermacher/Qwen3-30B-A3B-abliterated-GGUF
