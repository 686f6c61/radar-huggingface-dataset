# eschatialabs/Deixis-0.8B-GGUF

## Resumen

Deixis-0.8B-GGUF es la distribucion en formato GGUF de Deixis-0.8B, un modelo vision-lenguaje de 752 millones de parametros desarrollado por Eschatia Labs (eschatialabs) especializado en GUI grounding: recibe una captura de pantalla y una instruccion en lenguaje natural y devuelve una accion concreta (una coordenada de clic, una caja delimitadora, un arrastre o la respuesta "not_found" cuando el objetivo no esta visible). Esta pensado para agentes de computer-use y automatizacion de interfaces que necesitan localizar controles visuales cuando el arbol de accesibilidad no es suficiente.

El modelo es deliberadamente pequeno (0,8B) para ejecutarse en local, en el borde y en equipos de consumo, con cuantizaciones que van desde 1,52 GB en F16 hasta 431 MB en Q2_K. Soporta seis idiomas: ingles, turco, aleman, japones, coreano y chino simplificado. La relevancia actual reside en que permite construir agentes GUI completamente locales y sin coste de API, integrados en herramientas como localdive (alternativa open source a OpenAI Skydive) o en pipelines de automatizacion web y de escritorio.

La ficha se centra en la version GGUF para llama.cpp, publicada bajo licencia Apache-2.0, con el modelo base Deixis-0.8B como referencia para la version en Transformers (bf16).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-lenguaje (image-text-to-text); arquitectura interna no detallada en la informacion disponible |
| Parametros totales | 752.393.024 (0,8B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | F16, Q8_0, Q6_K, Q5_K_M, Q4_K_M, IQ4_XS, Q3_K_M, Q2_K (estas dos ultimas descartadas por el autor) |
| Idiomas soportados | Ingles, turco, aleman, japones, coreano y chino simplificado |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (llama.cpp), con proyector de vision separado `mmproj-*.gguf` (F16 o Q8_0) |

## Arquitectura y entrenamiento

Deixis-0.8B es un modelo multimodal de tipo image-text-to-text que combina un codificador visual con un modelo de lenguaje de 0,8B parametros. El repositorio GGUF distribuye el modelo de texto en un archivo cuantizado y el proyector de vision en un archivo `mmproj-*.gguf` independiente; cada cuantizacion requiere su proyector, y las puntuaciones publicadas se obtuvieron con el proyector F16 (el Q8_0 es mas pequeno pero no se evaluo por separado).

El entrenamiento se orienta a una tarea muy especifica: localizacion de elementos en interfaces graficas. La salida esta restringida a JSON valido con un esquema fijo (`{"x": int, "y": int}` para clic, cajas delimitadoras, arrastre o `{"not_found": true}`), lo que explica que la metrica de "parse" sea del 100% en casi todas las cuantizaciones. El autor no detalla en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si se aplico RLHF o DPO. El modelo base en Transformers (bf16) sirve de referencia: el resultado F16 en llama.cpp queda a menos de 1 punto de bf16 en todas las metricas.

## Capacidades

- GUI grounding: localiza un elemento descrito en lenguaje natural sobre una captura de pantalla y devuelve una coordenada de clic o una caja delimitadora.
- Deteccion de ausencia: devuelve `{"not_found": true}` cuando el objetivo no esta visible en la pantalla, con una tasa de rechazo correcto del 72,5% en la evaluacion publicada.
- Arrastre (drag): soporta instrucciones de arrastre ademas de clic y caja.
- Salida estructurada: genera JSON valido conforme al esquema proporcionado en el prompt, con tasa de parseo del 100% en F16, Q8_0, Q6_K, Q5_K_M, Q4_K_M e IQ4_XS.
- Multilingue: instrucciones en ingles, turco, aleman, japones, coreano y chino simplificado.
- Computer-use y agentes GUI: disenado para integrarse en agentes que operan interfaces de escritorio y web.
- Ejecucion local y en el borde: tamano reducido compatible con llama.cpp, Ollama y LM Studio.
- No se documentan en la informacion disponible capacidades de generacion de texto libre, razonamiento general, codigo, matematicas, tool calling ni modo de razonamiento extendido.

## Casos de uso

- Agentes de computer-use locales: un agente recibe una instruccion ("pulsa el boton Guardar") y Deixis devuelve las coordenadas del control sobre la captura; al ejecutarse en local, no se envian pantallazos a servicios externos, lo que es adecuado para entornos con datos sensibles.
- Automatizacion de escritorio con localdive: localdive, alternativa open source a OpenAI Skydive, usa Deixis-0.8B para localizar el control nombrado cuando el arbol de accesibilidad no lo expone; el modelo actua como respaldo visual en el bucle del agente.
- Automatizacion web y RPA: en pipelines de pruebas o scraping guiado, el modelo localiza botones, enlaces o campos por descripcion textual y devuelve la caja o el punto de clic para que el driver ejecute la accion.
- Asistentes de accesibilidad: dado un objetivo descrito por el usuario, el modelo senala el elemento en pantalla, util para interfaces controladas por voz o por texto en lugar de raton.
- Automatizacion de juegos y tableros: la variante Deixis-0.8B-Games del mismo autor emplea la misma familia para localizar elementos en juegos de mesa y pantallas de aplicaciones; el modelo base sirve para tareas equivalentes en interfaces genericas.
- Despliegue en el borde y dispositivos de consumo: con cuantizaciones Q4_K_M (535 MB) o Q5_K_M (581 MB) cabe en GPUs de consumo y en equipos con poca VRAM, permitiendo agentes GUI en portatiles o mini-PC.
- Clasificacion de presencia de controles: el modo "not_found" permite verificar si un boton o campo existe en una pantalla antes de intentar interactuar, reduciendo errores en flujos automatizados.

## Benchmarks y rendimiento

Resultados publicados por el autor sobre el subconjunto fijo de 280 elementos de DeixisBench (100 clic, 100 caja, 40 objetivo ausente y 40 arrastre), en porcentajes salvo el tamano de archivo:

| Cuantizacion | Tamano modelo texto | Parse | Click | Box IoU50 | Drag | Ausente rechazado | Falsos rechazos | Decision |
|---|---:|---:|---:|---:|---:|---:|---:|---|
| F16 | 1,52 GB | 100,0 | 44,0 | 29,0 | 30,0 | 72,5 | 4,0 | Keep |
| Q8_0 | 812 MB | 100,0 | 43,0 | 29,0 | 30,0 | 72,5 | 4,0 | Keep |
| Q6_K | 630 MB | 100,0 | 45,0 | 26,0 | 30,0 | 75,0 | 4,0 | Keep |
| Q5_K_M | 581 MB | 100,0 | 44,0 | 28,0 | 30,0 | 70,0 | 2,0 | Keep |
| Q4_K_M | 535 MB | 100,0 | 42,0 | 34,0 | 27,5 | 62,5 | 0,0 | Keep |
| IQ4_XS | 512 MB | 100,0 | 42,0 | 27,0 | 25,0 | 65,0 | 2,0 | Keep |
| Q3_K_M | 472 MB | 86,4 | 36,0 | 25,0 | 0,0 | 0,0 | 0,0 | Dropped |
| Q2_K | 431 MB | 0,0 | 0,0 | 0,0 | 0,0 | 0,0 | 0,0 | Dropped |

Linea base en Transformers bf16: parse 100,0, click 43,0, box IoU50 28,0, drag 30,0, ausente rechazado 72,5, falsos rechazos 3,0. El resultado F16 en llama.cpp queda a menos de 1 punto de bf16 en todas las metricas. Con Ollama (0.40.22) y el endpoint `/api/chat`, el subconjunto de 280 elementos da Q8_0 click 45,0, box 29,0, drag 30,0, ausente rechazado 72,5; y Q4_K_M click 44,0, box 32,0, drag 27,5, ausente rechazado 62,5, a menos de 2 puntos de las filas de llama.cpp.

## Requisitos de hardware

- VRAM estimada para inferencia: entre ~0,43 GB (Q2_K, descartada) y ~1,52 GB (F16) solo para el modelo de texto, mas el proyector de vision (`mmproj-*.gguf`, F16 o Q8_0); el repo completo ocupa 5,8 GB.
- GPU recomendadas: cualquier GPU con al menos 2-3 GB de VRAM libre es suficiente para las cuantizaciones Q4_K_M o Q5_K_M; para F16 conviene disponer de 3 GB o mas.
- GPU de consumo: cabe en practicamente cualquier GPU de consumo moderna (RTX 3060, RTX 4060, RTX 4090, etc.) e incluso en CPU por ser un modelo de 0,8B.
- Opciones de despliegue: llama.cpp (`llama-mtmd-cli`, `llama-server`), Ollama (`mertkayacs/deixis-0.8b`, con variante `:q4_k_m`), LM Studio (`mertkayaai/deixis-0.8b`), Docker Hub (`mertkayacs/deixis-0.8b`) y ModelScope.
- Latencia y throughput: no se publican cifras concretas; por el tamano del modelo se espera una inferencia muy rapida, pero no hay datos medidos en la informacion disponible.
- Nota de integracion: en Ollama, la imagen debe enviarse antes que la instruccion; si el texto precede a la imagen en el mismo mensaje, el modelo falla la mayoria de objetivos (1 de 40 clics frente a 19 de 40 con imagen primero). En `/v1/chat/completions` funciona cuando la parte `image_url` va antes que la de texto.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Deixis-0.8B-GGUF | 0,8B | No disponible | GUI grounding multilingue (6 idiomas) | Apache-2.0 | Hugging Face, Ollama, LM Studio, Docker Hub, ModelScope |
| Deixis-4B | ~4B (no detallado) | No disponible | GUI grounding multilingue (6 idiomas) | No disponible en la informacion | Hugging Face, ModelScope, Ollama |
| Deixis-0.8B-Games | 0,8B | No disponible | Grounding de juegos de mesa y pantallas de apps en 6 idiomas | No disponible en la informacion | Hugging Face |
| Modelos GUI grounding genericos | No disponible | No disponible | Localizacion de elementos en interfaces | No disponible | No disponible |

La comparativa se limita a la propia familia Deixis porque la informacion proporcionada no incluye datos de modelos de terceros equivalentes. El autor posiciona Deixis-4B como la version mayor para grounding de capturas en seis idiomas y Deixis-0.8B-Games como variante especializada en juegos de mesa y pantallas de aplicaciones.

## Limitaciones y advertencias

- Precision limitada: en la evaluacion publicada, el acierto de clic ronda el 42-45% y el box IoU50 el 26-34%, con un 62,5-75% de rechazo correcto de objetivos ausentes; no es un modelo de grounding de alta precision y conviene combinarlo con heuristicas o verificacion.
- Cuantizaciones bajas no utilizables: Q3_K_M (parse 86,4%, drag y rechazo 0%) y Q2_K (todo 0%) fueron descartadas por el autor; no deben usarse en produccion.
- Sensibilidad al orden de entrada: el modelo falla si la instruccion de texto precede a la imagen; en Ollama hay que enviar la imagen en un mensaje propio antes del prompt.
- Contexto e idiomas: la longitud de contexto no esta documentada; los idiomas soportados son solo seis (ingles, turco, aleman, japones, coreano y chino simplificado), sin garantia para otros.
- Alcance reducido: el modelo esta especializado en localizacion de elementos GUI; no se documentan capacidades de generacion libre, razonamiento general, codigo ni tool calling.
- Licencia: el modelo de texto se publica bajo Apache-2.0; la informacion disponible no detalla la licencia del proyector de vision ni de los pesos base, por lo que conviene verificarla antes de uso comercial.
- Riesgo de alucinacion de coordenadas: al devolver siempre un JSON valido, el modelo puede apuntar a un elemento incorrecto en lugar de devolver `not_found`; los falsos rechazos y los fallos de deteccion de ausencia estan cuantificados en la tabla de benchmarks.
- Repositorio de 5,8 GB: incluye todas las cuantizaciones y proyectores; para despliegue conviene descargar solo los archivos necesarios.

## Enlaces

- Repositorio GGUF: https://huggingface.co/eschatialabs/Deixis-0.8B-GGUF
- Modelo base: https://huggingface.co/eschatialabs/Deixis-0.8B
- Deixis-4B: https://huggingface.co/eschatialabs/Deixis-4B
- Deixis-0.8B-Games: https://huggingface.co/eschatialabs/Deixis-0.8B-Games
- Coleccion de modelos: https://huggingface.co/collections/eschatialabs/deixis-6b179a00cb06ec3bde1181fc
- Dataset DeixisBench: https://huggingface.co/datasets/eschatialabs/DeixisBench
- Codigo: https://github.com/EschatiaLabs/Deixis
- localdive (proyecto que lo integra): https://github.com/EschatiaLabs/localdive
- Sitio de localdive: https://localdive.mertkayacs.com
- Sitio del proyecto: https://deixisai.com
- Ollama: https://ollama.com/mertkayacs/deixis-0.8b
- LM Studio: https://lmstudio.ai/mertkayaai/deixis-0.8b
- Docker Hub: https://hub.docker.com/r/mertkayacs/deixis-0.8b
- ModelScope: https://www.modelscope.ai/models/mertkayaai/Deixis-0.8B-GGUF
- Contacto de patrocinio: founders@eschatialabs.com
