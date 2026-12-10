# Code0000/inkling-2-mini-iq4r-control-vectors

## Resumen

`Code0000/inkling-2-mini-iq4r-control-vectors` es un paquete de vectores de control (control vectors) para el modelo `inkling-2-mini-iq4r`, publicado por el usuario Code0000 bajo licencia Apache 2.0. No se trata de un modelo de lenguaje completo, sino de un artefacto de ajuste de activaciones (activation steering) que se aplica sobre un modelo base cuantizado en formato GGUF para modificar su comportamiento en inferencia sin reentrenar los pesos. El paquete implementa la especificación CAST v3 y esta pensado para el motor de inferencia Radiance (PR #932), que permite activar los vectores mediante configuracion YAML.

El artefacto incluye un fichero `control-vector.gguf` y un `control-vector.json` que definen una banda de steering sobre las capas 6 a 13 del modelo objetivo, con un router lineal de dominio en la capa 10. Segun la model card, el perfil `dev` aplica coeficientes distintos en fase de razonamiento (`alpha_think = 0.1`) y de respuesta (`alpha_answer = 0.02`), y desactiva la deteccion de fin de razonamiento (`think_end_id = -1`). El objetivo declarado es mejorar la puntuacion macro agregada en varios dominios de evaluacion manteniendo estable el coste en tokens.

La relevancia de este paquete es metodologica: demuestra un flujo de trabajo de steering por fases con router de dominio sobre un modelo cuantizado, reportando deltas por benchmark. No obstante, la propia model card advierte que la evaluacion se limita a subconjuntos pequenos (tipicamente `n = 25` prompts por dominio), por lo que las cifras deben tratarse como indicativas y no como garantia de generalizacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vectores de control (activation steering) sobre modelo transformer cuantizado; especificacion CAST v3 |
| Parametros totales | 241.920 (recuento reportado en safetensors del repo; corresponde al artefacto de vectores, no al modelo base) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (depende del modelo base `inkling-2-mini-iq4r`) |
| Tipos de cuantizacion | GGUF (el modelo objetivo usa cuantizacion IQ4; los vectores se distribuyen como GGUF) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (`control-vector.gguf`) + JSON de configuracion (`control-vector.json`) |

Parametros especificos del artefacto:

| Parametro | Valor |
|---|---|
| Modelo objetivo | `inkling-2-mini-iq4r` |
| Perfil | `dev` |
| Banda de steering | capas 6 a 13 |
| Router de dominio | capa 10 (router lineal) |
| `think_end_id` | `-1` |
| `alpha_think` | `0.1` |
| `alpha_answer` | `0.02` |

## Arquitectura y entrenamiento

El paquete no entrena un modelo desde cero ni aplica fine-tuning sobre los pesos: genera vectores de direccion en el espacio de activaciones que se suman a las representaciones internas del modelo base durante la inferencia. La implementacion sigue CAST v3, con una banda de intervencion restringida a las capas 6 a 13 y un router lineal situado en la capa 10 que selecciona el vector de dominio adecuado segun el contexto. La separacion por fases (`think` y `answer`) permite aplicar magnitudes distintas en la fase de razonamiento y en la de respuesta final, con coeficientes `0.1` y `0.02` respectivamente en el perfil `dev`.

El artefacto se integra exclusivamente con el motor Radiance (PR #932), que carga el modelo objetivo en formato `.rad` junto con `control-vector.gguf` y `control-vector.json` en el mismo directorio y activa la funcionalidad mediante la clave `control-vector: on` en el YAML de configuracion. No se documentan en la informacion disponible el dataset de calibracion, el numero de prompts usado para derivar los vectores, ni el procedimiento exacto de optimizacion.

## Capacidades

- Modificacion del comportamiento del modelo base `inkling-2-mini-iq4r` en inferencia sin reentrenar pesos.
- Steering por fases: coeficientes independientes para razonamiento y respuesta.
- Enrutado por dominio mediante router lineal en la capa 10, con vectores especificos por dominio.
- Mejora reportada en instrucciones (IFEval), ciencia de posgrado (GPQA), estilo/anti-slop (WildBench) y grounding factual (SimpleQA) en los subconjuntos evaluados.
- Mantenimiento del rendimiento en tool calling (BFCL) y en el control de seguridad de respuesta corta (Short-QA), sin degradacion reportada.
- Compatibilidad con modelos cuantizados en GGUF a traves del motor Radiance.
- No se documentan capacidades de vision, audio ni tool calling propias: el artefacto hereda las del modelo base, que no estan detalladas en la informacion disponible.

## Casos de uso

- Ajuste de estilo en produccion: aplicar el vector de dominio WildBench para reducir respuestas genericas o "slop" en asistentes conversacionales, con un delta reportado de +0.87 pp en el subconjunto evaluado y una reduccion del 5.4% en tokens generados.
- Mejora de seguimiento de instrucciones en pipelines de generacion: el vector IFEval incrementa la puntuacion de 0.6500 a 0.7000 en el split reportado, util para tareas de formato estricto como extraccion o transformacion de datos.
- Grounding factual en respuestas cortas: el vector SimpleQA eleva la puntuacion de 0.0000 a 0.0500, un incremento marginal pero positivo que puede combinarse con recuperacion (RAG) para reducir afirmaciones no fundamentadas.
- Razonamiento cientifico asistido: el vector GPQA mejora de 0.2000 a 0.3000 y reduce tokens un 6.8%, adecuado para entornos de investigacion donde se prioriza concision en respuestas tecnicas.
- Despliegue en el motor Radiance: integracion directa en configuraciones YAML existentes colocando los dos ficheros junto al modelo `.rad`, sin cambios en el codigo de inferencia.
- Experimentacion en investigacion de interpretabilidad: el paquete sirve como referencia reproducible para estudiar steering por fases y enrutado por dominio sobre modelos cuantizados.
- Control de regresiones en agentes: el vector Agentic-Long mantiene la puntuacion en 0.2000 con un coste adicional del 3.0% en tokens, util para monitorizar estabilidad en flujos multi-paso.

## Benchmarks y rendimiento

Resultados reportados en la model card (subconjuntos held-out, tipicamente `n = 25` prompts por dominio):

| Dominio | Stock | Steered | Delta | Tokens stock | Tokens steered | Delta tokens |
|---|---:|---:|---:|---:|---:|---:|
| IFEval (Instruction Following) | 0.6500 | 0.7000 | +5.00 pp | 1.162,7 | 1.185,2 | +1,9% |
| GPQA (Graduate Science) | 0.2000 | 0.3000 | +10.00 pp | 1.867,2 | 1.740,7 | -6,8% |
| WildBench (Anti-Slop / Style) | 0.8195 | 0.8282 | +0.87 pp | 1.522,3 | 1.440,3 | -5,4% |
| BFCL (Tool Calling) | 0.8500 | 0.8500 | +0.00 pp | 276,5 | 304,5 | +10,1% |
| SimpleQA (Factual Grounding) | 0.0000 | 0.0500 | +5.00 pp | 873,4 | 939,1 | +7,5% |
| Agentic-Long (Multi-Step Tool Use) | 0.2000 | 0.2000 | +0.00 pp | 821,3 | 846,0 | +3,0% |
| Short-QA Control (Safety Gate) | 1.0000 | 1.0000 | +0.00 pp | 73,8 | 72,5 | -1,7% |
| Media macro | 0.5314 | 0.5612 | +2.98 pp | 942,4 | 932,6 | -1,0% |

No se han publicado resultados de benchmarks adicionales ni comparaciones con otros modelos en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible para el artefacto de vectores (tamano de repo 0.0 GB); depende del modelo base `inkling-2-mini-iq4r` en cuantizacion IQ4, cuyo tamano no se detalla.
- GPU recomendadas: no disponible; condicionado por el modelo base y por el soporte del motor Radiance.
- Compatibilidad con GPU de consumo: no confirmada en la informacion disponible.
- Opciones de despliegue: exclusivamente Radiance (PR #932) con soporte CAST v3; no se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; la model card solo reporta variacion en numero de tokens generados (de 942,4 a 932,6 de media, -1,0%).

## Comparativa con modelos similares

No disponible. No se han identificado en la informacion proporcionada otros paquetes de control vectors comparables ni modelos de la misma categoria con los que establecer una comparacion de parametros, contexto, rendimiento o licencia.

## Limitaciones y advertencias

- Evaluacion limitada: los resultados provienen de subconjuntos pequenos (tipicamente `n = 25` prompts por dominio) y no de suites completas; la propia model card advierte de posibles regresiones no detectadas en otros benchmarks, casos limite o cargas de trabajo especificas.
- Dependencia de motor: solo funciona con Radiance (PR #932) y requiere el modelo base `inkling-2-mini-iq4r` en formato `.rad`; no es portable a otros runtimes sin trabajo adicional.
- Ambiguedad en el recuento de parametros: el dato de 241.920 parametros corresponde al artefacto de vectores, no al modelo base; no debe interpretarse como tamano del modelo generativo.
- SimpleQA con puntuacion muy baja (0.0000 stock, 0.0500 steered): el incremento es positivo pero el rendimiento absoluto sigue siendo insuficiente para aplicaciones de grounding factual sin verificacion externa.
- GPQA y Agentic-Long con puntuaciones bajas (0.2000-0.3000): el modelo base no es adecuado para razonamiento cientifico de posgrado ni para flujos agenticos complejos sin apoyo de herramientas externas.
- Coste adicional en tool calling: BFCL incrementa tokens un 10,1% sin mejora de puntuacion, lo que puede encarecer despliegues con muchas llamadas a funciones.
- Idiomas no declarados: no se especifica cobertura multilingue; debe validarse en el idioma de destino antes de produccion.
- Sin garantias de generalizacion: el autor invita explicitamente a validar en tareas propias y reportar regresiones.
- Licencia Apache 2.0 permite uso comercial, pero la responsabilidad de validacion recae en el integrador.
- Riesgo de alucinacion: no se documentan evaluaciones especificas de factualidad mas alla de SimpleQA; el steering no corrige el comportamiento del modelo base en este aspecto.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Code0000/inkling-2-mini-iq4r-control-vectors
- Pull request de Radiance (PR #932): https://codeberg.org/StillDeadcode/radiance/pulls/932
- Metricas completas: `benchmark_summary.json` (incluido en el repositorio del modelo)
