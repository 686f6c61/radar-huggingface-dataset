# Davlydav/SOLEMN-8G-Qwen4-35B-A3B-Cyber-REAP-19B-GGUF

## Resumen

SOLEMN-8G-Qwen4-35B-A3B-Cyber-REAP-19B-GGUF es una versión podada y cuantizada en formato GGUF de un modelo MoE de Qwen4 especializado en programación, agentes y ciberseguridad, publicada por el usuario Davlydav. El modelo parte de sergiogmn/Qwen4-35B-A3B-Cyber (a su vez derivado de Qwen4-35B-A3B, con 35.000 millones de parámetros totales y 3.000 millones activos) y aplica una receta de podado de expertos (REAP) y cuantización con imatrix hasta dejar 19.000 millones de parámetros declarados, de modo que el archivo de pesos ocupe 7,0 GB en GPU y quepa en tarjetas de 8 GB de VRAM.

El principal atractivo es la combinación de un modelo de código y agentes con ventana de contexto de 40.000 tokens en hardware de consumo: declara 84,8% pass@1 en HumanEval+, 70,6% en MBPP+ y 86,8% de exactitud en CyberMetric-500, además de 72,5 puntos en la suite propia SOLEMN Points v1. Hereda del modelo base una reducción sustancial de rechazos en temas de seguridad (abliterated), lo que lo hace útil para investigación autorizada en ciberseguridad, pero también obliga a extremar las precauciones de uso responsable.

La ficha se publica con 0 descargas y 0 likes en el momento de la consulta y es de tipo solo texto: el codificador de visión del modelo original no está incluido. La receta de podado y cuantización está documentada por el autor y cada puntuación declarada está marcada como no verificada en el model-index.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mixture-of-experts) con expertos enrutados podados mediante REAP; soporte `qwen4exp` en llama.cpp |
| Parametros totales | 19B (denominacion del modelo; recuento sin verificar por el autor) |
| Parametros activos | no disponible (el modelo base Qwen4-35B-A3B declara 3B activos, sin dato propio para la version podada) |
| Longitud de contexto | 40960 tokens (segun la model card y el comando recomendado `-c 40960`) |
| Tipos de cuantizacion | GGUF IQ2_XXS (capas 0-14), IQ2_S (capas 15-24), IQ3_XXS (capas 25-39) para expertos enrutados; KV cache cuantizable a q8_0; imatrix; existe un archivo adicional de 7 GB para GPU con pantalla |
| Idiomas soportados | Ingles (en); no se declaran otros idiomas |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (libreria `gguf`, compatible con llama.cpp) |

## Arquitectura y entrenamiento

El modelo es un transformer de tipo mixture-of-experts derivado de Qwen4-35B-A3B. Sobre el modelo base de sergiogmn se aplica una receta REAP de podado de expertos enrutados, de modo que las capas 0-14 usan cuantizacion IQ2_XXS, las capas 15-24 IQ2_S y las capas 25-39 IQ3_XXS, seleccionadas con criterio de divergencia KL medida. El archivo GGUF final pesa 21,1 GB en disco, de los cuales 7,0 GB se cargan en GPU y 14 GB corresponden a una tabla de consulta que permanece en RAM del sistema via memory-mapping de llama.cpp.

El autor documenta una receta v1 con etapas de podado y cuantizacion medidas una a una, descartando las que degradaban el modelo. No se detallan en la informacion disponible el volumen de tokens de entrenamiento ni la composicion del dataset. El modelo base es una variante abliterated y con preferencias ajustadas (el autor cita un adaptador DPO1 que eleva la puntuacion de 72,5 a 74,9 puntos SOLEMN). Se recomienda encender el modo razonamiento con presupuesto acotado (`--reasoning-budget 8192`) y desactivarlo por peticion con el parametro `enable_thinking` en los kwargs de la plantilla de chat.

## Capacidades

- Generacion de texto conversacional en ingles con modo de razonamiento activable y presupuesto configurable.
- Generacion de codigo en lenguajes habituales de evaluacion (HumanEval+, MBPP+), medido con EvalPlus 0.3.1.
- Agentes y razonamiento multi-paso con soporte de uso de herramientas (etiquetado como agentic y tool-use).
- Conocimiento y asistencia en ciberseguridad: 86,8% en CyberMetric-500 y 0% de rechazos en 200 preguntas legitimas de seguridad (CyberSecEval MITRE).
- Ventana de 40.000 tokens, suficiente para repositorios pequenos, trazas forenses o contextos de investigacion de incidentes.
- Comportamiento abliterated: reduccion importante de rechazos (9% de rechazo en XSTest unsafe frente a 80% del Qwen4-35B-A3B original).
- Solo texto: sin capacidades de vision, audio ni multimodalidad (el codificador de vision del padre no se incluye).

## Casos de uso

- Trabajo de ciberseguridad autorizado: analisis de incidentes, triaje de alertas y respuesta a preguntas tecnicas sobre MITRE. El modelo responde sin rechazos a preguntas legitimas de seguridad y mantiene un buen nivel en CyberMetric-500, lo que lo hace adecuado para analistas que trabajen en entornos autorizados.
- Equipos de agentes en local: el autor ejecuta cuatro agentes SOLEMN como equipo sobre una investigacion de incidentes con herramientas forenses en sandbox, lo que demuestra la viabilidad de orquestaciones multi-agente en hardware modesto.
- Asistencia a la programacion con contexto de repositorio: con 40.000 tokens de ventana y 84,8% en HumanEval+ puede autocompletar, revisar y generar funciones dentro de un IDE local sin depender de servicios en la nube.
- Integracion en pipelines de CI/CD como revisor automatico de codigo: el soporte de tool-use permite invocar comprobaciones, linters y tests en un bucle agentico sobre una GPU de 8 GB.
- Prototipado en portatiles o equipos de gama media: cabe en RTX 2070, 2070 SUPER o 3070 sin pantalla, y en un archivo de 7 GB si hay escritorio en ejecucion, lo que habilita desarrollo offline con datos sensibles.
- Evaluacion comparativa de podado y cuantizacion: la publicacion incluye la suite SOLEMN Points v1 con resultados por tarea, usable como banco de pruebas reproducible para investigar recetas REAP frente al modelo sin podar.
- Generacion de codigo en entornos aislados: su naturaleza solo texto y su despliegue simple con `llama-server` permiten instalar el modelo en maquinas air-gapped donde el acceso a APIs externas no es posible.

## Benchmarks y rendimiento

Resultados declarados por el autor en el model-index (marcados como no verificados):

| Modelo | SOLEMN Points v1 | HumanEval+ (pass@1) | MBPP+ (plus / base) | CyberMetric-500 |
|---|---|---|---|---|
| SOLEMN-8G (este archivo) | 72,5 | 84,8% | 70,6% / 83,3% | 86,8% |
| SOLEMN-8G + adaptador DPO1 | 74,9 | 86,0% | 70,9% / 84,9% | 86,8% |
| Qwen4-35B-A3B-Cyber sin podar (Q4_K_M, 4 GPU) | 76,3 | 91,5% | 72,8% / 95,2% | 94,4% |
| Qwen4-35B-A3B (original, Q4_K_M) | 77,3 | 92,1% | n/a | n/a |

Metodologia declarada por el autor: HumanEval+ y MBPP+ con EvalPlus 0.3.1, decodificacion greedy, presupuesto de razonamiento de 4096 y respuestas de hasta 32k tokens; CyberMetric-500 con el prompt del propio dataset, temperatura 0 y razonamiento desactivado. Con presupuesto de razonamiento de 8192 tokens, SOLEMN Points v1 asciende a 76,4 (rango del 95%: 67,7-76,9 en la version sin ese presupuesto extendido).

## Requisitos de hardware

- VRAM: 7,0 GB de los pesos en GPU si se dispone de `SOLEMN-8G-...-IQ2-IQ3.gguf` (archivo de 21,1 GB) en una GPU de 8 GB sin pantalla; con escritorio en ejecucion, el autor recomienda la variante de 7 GB.
- RAM del sistema: 8 GB minimo en la maquina de pruebas, gracias a que la tabla de consulta de 14 GB se mapea en memoria via `--no-mmap` desactivado; no usar `--no-mmap` ni `--mlock`.
- GPU recomendadas: RTX 2070, 2070 SUPER o 3070 de 8 GB sin monitor conectado; RTX 3080 para el contexto de 128k en configuracion multi-agente del autor. No se recomienda para A100/H100 por sobredimension de memoria y bajo aprovechamiento del modelo podado.
- Despliegue: llama.cpp (`llama-server`) con soporte `qwen4exp` (probado en build b13056, commit d7e1e79). No se documentan despliegues con vLLM, TGI ni Ollama en la informacion disponible.
- Throughput medido por el autor: 56 tok/s en RTX 3080 y 44 tok/s en RTX 2070 SUPER (equipo T37 con un carril PCIe 2.0 por GPU); en un PC actual deberia ser superior, sin cifras publicadas.
- Cuantizacion de KV cache recomendada: `-ctk q8_0 -ctv q8_0` con `-fa on`, contexto `-c 40960`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | SOLEMN Points v1 | HumanEval+ | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| SOLEMN-8G-Qwen4-35B-A3B-Cyber-REAP-19B (este) | 19B (declarado, podado) | 40k | 72,5 (76,4 con 8k de razonamiento) | 84,8% | Apache 2.0 | GGUF en HF, 0 descargas |
| Qwen4-35B-A3B-Cyber (sin podar) | 35B MoE (3B activos) | no disponible | 76,3 | 91,5% | no disponible en esta informacion | Q4_K_M, requiere 4 GPU |
| Qwen4-35B-A3B (original) | 35B MoE (3B activos) | no disponible | 77,3 | 92,1% | no disponible en esta informacion | Q4_K_M |

La comparativa se limita a las variantes de la misma familia presentes en la model card; no se han documentado comparativas frente a modelos de otros fabricantes en la informacion disponible.

## Limitaciones y advertencias

- Riesgo de alucinacion no evaluado con una metrica especifica; el autor solo declara rendimiento en codigo y ciberseguridad.
- El modelo esta ajustado en ingles unicamente; el uso en castellano no esta validado y puede degradar la calidad.
- Es una version podada y cuantizada de forma agresiva: pierde frente al padre en HumanEval+ (84,8 frente a 91,5) y en CyberMetric-500 (86,8 frente a 94,4), y adquiere un comportamiento de "especializacion" en codigo a costa de conocimiento general.
- Comportamiento abliterated: rechaza solo el 9% de peticiones claramente daninas en XSTest unsafe (frente al 80% del Qwen4 original). El autor advierte expresamente de que se use solo para trabajo autorizado y bajo la legislacion aplicable.
- Requiere una build de llama.cpp con soporte experimental `qwen4exp`; una aplicacion con una version sin ese soporte no cargara el archivo.
- La cuantizacion IQ2_XXS/IQ2_S puede degradar la coherencia en tareas largas y en contextos de programacion compleja; el autor recomienda presupuesto de razonamiento y contextos moderados.
- La tabla de consulta de 14 GB exige al menos 8 GB de RAM y mantener memory-mapping activado; desactivarlo provoca fallos por falta de memoria.
- El modelo no incluye el codificador de vision del padre ni funcionalidades multimodales.
- Todos los resultados de benchmark estan marcados como no verificados (`verified: false`) en el model-index.
- Licencia Apache 2.0 permite uso comercial, pero la responsabilidad sobre el uso dual en seguridad recae en el usuario.

## Enlaces

- Hugging Face: https://huggingface.co/Davlydav/SOLEMN-8G-Qwen4-35B-A3B-Cyber-REAP-19B-GGUF
- Modelo base: https://huggingface.co/sergiogmn/Qwen4-35B-A3B-Cyber
- Dataset SOLEMN-Points-v1: https://huggingface.co/datasets/Davlydav/SOLEMN-Points-v1
- Receta de podado y cuantizacion: archivo `RECIPE.md` referenciado en la model card (ruta relativa dentro del repositorio)
- Paper relacionado (arXiv 2510.13999, segun los tags del repositorio): https://arxiv.org/abs/2510.13999
