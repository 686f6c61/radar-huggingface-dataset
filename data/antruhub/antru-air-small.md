# ANTRUhub/ANTRU-Air-Small

## Resumen

ANTRU Air Small es un ajuste fino (LoRA) de Ministral 3 3B Instruct de Mistral AI, desarrollado por ANTRUhub y publicado en diciembre de 2026 en formato GGUF. Su objetivo es actuar como agente de codigo de contexto largo capaz de leer un ticket, explorar un proyecto Python real, editar ficheros, ejecutar tests y corregir errores de forma iterativa, ademas de procesar imagenes gracias al modulo de vision heredado del modelo base.

El modelo parte de Ministral 3 3B Instruct 2512 (3.850 millones de parametros segun la model card, 3.429.006.336 segun metadatos del Hub) y hereda su ventana de contexto de hasta 262.000 tokens. El ajuste se realizo sobre 29 sesiones reales de depuracion del conjunto megabit-trajectories, con un entrenamiento deliberadamente corto: 16 pasos totales en dos ejecuciones sobre una unica GPU T4 gratuita de Kaggle, unos 34 minutos.

Es relevante como experimento abierto bajo licencia Apache 2.0 de destilacion de trayectorias de agente en un modelo pequeno, distribuido directamente en GGUF para llama.cpp y LM Studio. El autor lo califica explicitamente como preview: la mejora demostrada (reduccion del 32% en la perdida sobre 3 sesiones no vistas) indica que el modelo ha captado el estilo de las sesiones, no que resuelva bugs reales de forma fiable.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (hereda la de Ministral 3 3B Instruct 2512; vision como modulo mmproj separado) |
| Parametros totales | 3.850 millones segun model card; 3.429.006.336 segun metadatos del Hub |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | Hasta 262.000 tokens (heredada del modelo base; no entrenada en longitudes superiores a 8.192 tokens) |
| Tipos de cuantizacion | Q4_K_M y Q8_0; modulo de vision en F16 (mmproj) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (llama.cpp, LM Studio y herramientas compatibles) |

## Arquitectura y entrenamiento

La arquitectura corresponde integramente a Ministral 3 3B Instruct 2512, incluidas las capas de vision, que se mantuvieron congeladas durante el ajuste. El proceso consistio en un LoRA de rango 16, alpha 16 y dropout 0 sobre el modelo base cuantizado a 4 bits mediante Unsloth, con un unico T4 de Kaggle. Tras el entrenamiento, el adaptador se fusiono en el modelo base y se convirtio a GGUF con llama.cpp; el modulo mmproj se publica por separado y, salvo un parche de un token ausente corregido el 25 de diciembre de 2026, es identico al del base.

Los datos provienen de megabit-trajectories (Sumama Jameel, licencia MIT): 72 sesiones de las que se filtro por terminos de uso y estado de tests, seleccionando 29 (tiers cpt y sft, escritas por deepseek-v4.1-flash, con tests pasados), unos 550.000 tokens de los que unos 85.000 corresponden a los pasos del agente. Se excluyeron las sesiones de un modelo "stealth" de terminos desconocidos y una de Codestral. Cada sesion se troceo en piezas de hasta 8.192 tokens repitiendo el prompt de sistema, la lista de herramientas y el ticket, y la perdida se calculo unicamente sobre los mensajes y llamadas del agente, nunca sobre las salidas de herramientas, que se recortaron a 3.200 caracteres. El entrenamiento completo fueron 16 pasos (11 en la primera ejecucion con tasa 1e-4 coseno y 3 pasos de calentamiento; 5 en la segunda a 7e-5 constante, continuando el adaptador). No se empleo RLHF ni DPO.

## Capacidades

- Generacion de texto y razonamiento en ingles, heredados de Ministral 3 3B Instruct 2512.
- Generacion de codigo Python centrada en tareas de edicion y correccion dentro de cinco librerias: attrs, click, httpie/cli, packaging y tenacity.
- Llamada a herramientas y function calling, con soporte especifico para flujos de agente que invocan `bash`, leen errores y reintentan.
- Razonamiento multi-paso propio de agentes: lectura de ticket, exploracion del proyecto, edicion de ficheros y ejecucion de tests en bucle.
- Comprension de imagenes (image-text-to-text) mediante el fichero mmproj, con capacidad identica a la del modelo base.
- Contexto largo de hasta 262.000 tokens segun la model card del base (sin entrenamiento especifico mas alla de 8.192).
- Servidor OpenAI-compatible mediante `llama-server --jinja`, con tool calling activado.

## Casos de uso

- Correccion automatica de bugs en repositorios Python: el modelo puede recibir un ticket, explorar el proyecto, aplicar parches y ejecutar la suite de tests en bucle hasta que pasen, imitando las trays de depuracion con las que fue entrenado.
- Replicacion de風格 de sesiones de agente (destilacion): util en investigacion para generar trayectorias de agente con un modelo de 3B cuantizable y asi reducir costes frente a orquestaciones con modelos de gran tamano.
- Agentes de CI limitados a lectura de fallos y proposicion de parches: su contexto de hasta 262.000 tokens permite incorporar logs extensos y ficheros fuente completos en un mismo prompt.
- Prototipado local de asistentes de desarrollo: con Q4_K_M y `llama-server` se obtiene una API OpenAI-compatible con tool calling en una GPU consumer.
- Tareas multimodales de bajo coste: carga de capturas de error o diagramas como entrada junto con el ticket, aprovechando la capa de vision del modelo base.
- Experimentacion academica con LoRA y cuantizacion: el autor documenta todo el pipeline (LoRA r16, 4 bits, Unsloth, conversion a GGUF), sirviendo como referencia reproducible en una T4 gratuita.
- Evaluacion comparativa de filtros de datos de entrenamiento: las decisiones de exclusion por terminos de uso y estado de tests (de 64 sesiones a 29) son un ejemplo concreto de curacion de datasets para agentes.

## Benchmarks y rendimiento

| Modelo | Perdida media en 3 sesiones no vistas |
|---|---|
| Ministral 3 3B (base) | 0.982 |
| Tras la ejecucion 1 (11 pasos) | 0.721 |
| ANTRU Air Small (16 pasos totales) | 0.673 (32% inferior al base) |

La metrica es la perdida media del modelo sobre los propios pasos del agente en 3 sesiones retenidas para test, con 11 piezas de hasta 8.192 tokens. No se han publicado resultados sobre MMLU, HumanEval, GSM8K ni otros benchmarks estandar.

## Requisitos de hardware

- VRAM estimada: el fichero Q4_K_M de un modelo de 3B ocupa aproximadamente 2-2,5 GB de pesos; con KV cache para contexto largo puede superar los 4-8 GB. No se publican cifras de VRAM en la model card.
- GPU recomendadas: el entrenamiento se hizo en un T4 gratuito de Kaggle; para inferencia, GPU consumer como RTX 3060/4060 (8 GB) o superiores son suficientes para Q4_K_M con contexto moderado; A100 o H100 no son necesarias.
- Cabe en GPU consumer: si, en Q4_K_M y Q8_0, siempre que la memoria permita el KV cache segun el contexto elegido.
- Opciones de despliegue: llama.cpp (`llama-server -m antru-air-small-Q4_K_M.gguf --mmproj antru-air-small-mmproj-f16.gguf --jinja -c 32768`), LM Studio y cualquier herramienta compatible con GGUF. El repositorio tiene la etiqueta endpoints_compatible.
- Latencia y throughput: no disponibles; el autor no publica mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| ANTRU Air Small | 3,85B (aprox.) | 262.000 tokens | GGUF | Apache-2.0 | Ajuste LoRA de 16 pasos sobre Ministral 3 3B |
| Ministral 3 3B Instruct 2512 | 3,85B | 262.000 tokens | safetensors y GGUF | Apache-2.0 | Modelo base; ANTRU Air Small difiere ligeramente en perdida sobre sesiones de agente |
| DeepSeek V4.1 Flash | No disponible | No disponible | No disponible | No disponible | Generador de las sesiones usadas en el entrenamiento; sin comparativa de tamanos |

No se dispone de datos publicados que permitan comparar ANTRU Air Small con alternativas de la misma categoria en benchmarks estandar.

## Limitaciones y advertencias

- Entrenamiento muy corto: 16 pasos sobre 29 sesiones; la mayor parte del conocimiento procede del modelo base.
- Sobreuso de la shell: la model card advierte que el dataset original induce a ejecutar `bash` en exceso.
- Solo Python y solo cinco librerias (attrs, click, httpie/cli, packaging, tenacity); no hay datos de web, sistemas ni frontend.
- Vision no entrenada: rinde exactamente como Ministral 3 3B en imagenes, sin mejora.
- Contexto largo no entrenado: las piezas de entrenamiento no superan los 8.192 tokens, de modo que el comportamiento en contextos muy largos es el del modelo base.
- Prueba muy pequena: la evaluacion se basa en 3 sesiones y 11 piezas.
- Publicacion preliminar: el autor la marca como preview y pide prudencia; el modulo de vision requirio correccion el 25 de diciembre de 2026 (`v.token_embd.img_break`), por lo que conviene redescargar el fichero mmproj si se obtuvo antes de esa fecha.
- Riesgo de alucinacion y sesgos: no documentados por el autor; al ser un ajuste corto sobre un modelo base, conviene asumir los del base.
- Licencia Apache-2.0: permisiva para uso comercial, pero las sesiones de entrenamiento proceden de un dataset MIT y las modificaciones se distribuyen bajo la misma licencia; los proyectos Python implicados conservan sus propias licencias.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ANTRUhub/ANTRU-Air-Small
- Modelo base: https://huggingface.co/mistralai/Ministral-3-3B-Instruct-2512
- Dataset megabit-trajectories: https://github.com/Sumama-Jameel/megabit-trajectories
- Unsloth: https://github.com/unslothai/unsloth
- Ficheros publicados: `antru-air-small-Q4_K_M.gguf`, `antru-air-small-Q8_0.gguf`, `antru-air-small-mmproj-f16.gguf`, `training_result.json`
