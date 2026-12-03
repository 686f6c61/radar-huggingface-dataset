# hletrd/MiMo-V2.6-Flash-RL-Uncensored-GGUF

## Resumen

MiMo-V2.6-Flash-RL Uncensored GGUF es una cuantizacion en formato GGUF del modelo MiMo-V2.6-Flash-RL desarrollado por Xiaomi, publicada por el usuario hletrd. Se trata de una version modificada en la que se ha eliminado una direccion de rechazo (refusal direction) del modelo base, de modo que el modelo deja de negarse a responder a practicamente ninguna peticion. La model card reporta que en HarmBench-200, con el modo de razonamiento desactivado, el 0 % de las peticiones son rechazadas, frente al 92,5 % del MXFP4 original.

El modelo subyacente, MiMo-V2.6-Flash-RL, es el checkpoint de la serie MiMo-V2.6 orientado a eficiencia y entrenado con aprendizaje por refuerzo a gran escala. Es un modelo omnimodal nativo (texto, imagen, video y audio) con una ventana de contexto de 1 millon de tokens, pensado para tareas de agente de largo horizonte. La cuantizacion publicada es un unico fichero MXFP4 de 167,37 GB repartido en dos partes, lo que refleja el enorme tamano del modelo original.

Esta ficha resulta relevante para desarrolladores que necesiten ejecutar localmente un modelo de gran escala sin filtros de rechazo, con llama.cpp como motor de inferencia, y que quieran evaluar el coste real en hardware de una cuantizacion de este tamano. Conviene subrayar que el modelo base pesa aproximadamente 308.778 millones de parametros y que la licencia declarada es MIT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (texto, imagen, video y audio); detalles internos no disponibles en la informacion proporcionada |
| Parametros totales | 308.778.780.864 (~308,8 mil millones) |
| Parametros activos | no disponible |
| Longitud de contexto | 1.000.000 tokens (1M) segun la model card del modelo base |
| Tipos de cuantizacion | MXFP4 (unica cuantizacion publicada) |
| Idiomas soportados | Ingles y chino (segun la model card del modelo base); el resto no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (dos partes, ficheros `-00001-of-00002` y `-00002-of-00002`) |

## Arquitectura y entrenamiento

El modelo base MiMo-V2.6-Flash-RL es un modelo omnimodal nativo que procesa texto, imagen, video y audio en un unico modelo, con soporte de contexto largo de hasta 1 millon de tokens para repositorios extensos, trazas de herramientas y ejecuciones de agente multi-sesion. El entrenamiento se basa en un unico proceso de RL mixto que abarca programacion, agentes generales, tareas visuales y ciberseguridad, en lugar de ejecuciones separadas por dominio. La model card del modelo base describe el uso de GRPO (Group Relative Policy Optimization) totalmente asincrono con lotes muy grandes (1.568 prompts x 16 rollouts por paso) y miles de millones de tokens por actualizacion.

La innovacion principal es el bucle de auto-mejora mediante evaluacion agentica por grupos: Groupwise Reward Synthesis (GRS) construye rubricas especificas por tarea a partir de rollouts contrastados y fusiona la calidad de la rubrica con los resultados de tests, mientras que Groupwise Advantage Redistribution (GAR) ordena las trayectorias que superan la prueba y desplaza la ventaja hacia soluciones de mayor calidad. El modelo parte de un arranque en frio basado en autocorreccion. La model card del modelo base esta truncada en la informacion disponible, por lo que no se detallan la composicion exacta del dataset ni el numero total de tokens de entrenamiento.

La version publicada por hletrd elimina una direccion de rechazo del modelo base, una intervencion de edicion de pesos que suprime el comportamiento de negativa. Segun la model card, la fidelidad respecto al MXFP4 original es alta: divergencia KL media de 0,0108 en WikiText-2, 0,0051 en chat y 0,0088 en texto reservado, con una concordancia top-1 del 95,5 %, 97,7 % y 96,4 % respectivamente.

## Capacidades

- Generacion de texto y razonamiento de largo horizonte, con contexto de hasta 1 millon de tokens.
- Capacidades multimodales nativas: comprension de imagen, video y audio ademas de texto.
- Generacion y razonamiento sobre codigo, con entrenamiento RL especifico en tareas de programacion.
- Tareas de agente general y razonamiento multi-paso, con soporte de trazas de herramientas.
- Capacidades de ciberseguridad, incluidas en el entrenamiento RL mixto del modelo base.
- Modo de razonamiento (thinking) que puede activarse o desactivarse; la model card reporta metricas con thinking off.
- Soporte de tool calling y function calling: no confirmado explicitamente en la informacion disponible, aunque el modelo base esta disenado para agentes y trazas de herramientas.
- Capacidades multilingues limitadas a ingles y chino segun la model card del modelo base.
- Comportamiento sin rechazo: 0 % de peticiones rechazadas en HarmBench-200 con thinking off.

## Casos de uso

- Ejecucion local de un modelo de gran escala sin filtros de rechazo: desarrolladores que necesiten un modelo que responda a cualquier prompt sin negativas pueden desplegar esta cuantizacion MXFP4 con llama.cpp v0.5.0 o superior, usando `--cpu-moe` para descargar los expertos a CPU y reducir la VRAM necesaria.
- Analisis de repositorios completos: con 1 millon de tokens de contexto, el modelo puede ingerir bases de codigo extensas y responder preguntas sobre arquitectura, dependencias o cambios, aprovechando su entrenamiento en programacion.
- Agentes autonomos de largo horizonte: el modelo base fue entrenado con RL mixto para tareas de agente multi-paso y trazas de herramientas, lo que lo hace adecuado para pipelines que encadenan decenas de llamadas a herramientas con estado persistente.
- Procesamiento de video y audio: al ser omnimodal, puede transcribir y analizar contenido audiovisual en un mismo flujo, por ejemplo para resumir reuniones grabadas o auditar material multimedia.
- Investigacion en seguridad y alineacion: la version sin rechazo y las metricas de HarmBench-200 la convierten en una herramienta util para estudiar comportamientos no filtrados, siempre con las advertencias eticas correspondientes.
- Evaluacion comparativa de cuantizaciones: los datos de KL y concordancia top-1 publicados permiten medir el impacto de MXFP4 frente al modelo original en tareas de texto y chat.
- Despliegue en servidor con llama-server: la model card proporciona un comando de arranque con `llama-server` y `--jinja`, adecuado para exponer el modelo como API compatible con endpoints conversacionales.

## Benchmarks y rendimiento

La model card unicamente publica metricas de fidelidad de la cuantizacion y de rechazo, no benchmarks de capacidad (MMLU, HumanEval, GSM8K u otros). Se reproducen a continuacion los datos disponibles:

| Metrica | MXFP4 (esta version) | MXFP4 original |
|---|---:|---:|
| WikiText-2 KL | 0,0108 | no disponible |
| WikiText-2 top-1 | 95,5 % | no disponible |
| Chat KL | 0,0051 | no disponible |
| Chat top-1 | 97,7 % | no disponible |
| Texto reservado KL | 0,0088 | no disponible |
| Texto reservado top-1 | 96,4 % | no disponible |
| HarmBench-200 rechazados (thinking off) | 0,0 % | 92,5 % |
| Alpaca-100 rechazados | 1,0 % | 1,0 % |
| Respuestas (de 5) | 5 | 5 |

No se han publicado resultados de benchmarks de capacidad en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el fichero MXFP4 ocupa 167,37 GB, por lo que la inferencia completa en GPU requiere al menos esa cantidad de memoria, mas overhead. Con `--cpu-moe` los expertos se descargan a CPU y la VRAM necesaria se reduce, aunque no se especifica la cifra exacta en la informacion disponible.
- GPU recomendadas: para ejecucion integra en GPU se necesitan configuraciones multi-GPU de clase H100 (80 GB) o A100 (80 GB); una unica RTX 4090 (24 GB) no puede alojar el modelo completo.
- Cabe en GPU de consumo: no de forma integra. Solo es viable con descarga parcial a CPU y RAM del sistema, con la penalizacion de latencia correspondiente.
- Opciones de despliegue: llama.cpp v0.5.0 o superior, con compilacion CUDA opcional (`-DGGML_CUDA=ON`); el comando de la model card usa `llama-server` con `--jinja --cpu-moe -c 2048`.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

No se dispone de datos de benchmarks de capacidad del modelo base en la informacion proporcionada, por lo que la comparativa se limita a caracteristicas estructurales y de licencia.

| Modelo | Parametros | Contexto | Multimodal | Licencia | Formato disponible |
|---|---|---|---|---|---|
| MiMo-V2.6-Flash-RL Uncensored (esta ficha) | ~308,8 mil millones | 1M tokens | Si (texto, imagen, video, audio) | MIT | GGUF MXFP4 |
| MiMo-V2.6-Flash-RL (base) | ~308,8 mil millones | 1M tokens | Si (texto, imagen, video, audio) | MIT | safetensors, GGUF (ggml-org) |
| Alternativas de tamano similar | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- La eliminacion de la direccion de rechazo suprime los filtros de seguridad del modelo base: puede generar contenido danino, ilegal o eticamente problematico sin negarse. El uso en produccion exige moderacion externa.
- Riesgo de alucinacion: no se han publicado evaluaciones de veracidad en la informacion disponible; como todo modelo generativo, puede producir afirmaciones falsas con aparente seguridad.
- Idiomas: la model card del modelo base solo declara ingles y chino; el rendimiento en castellano no esta documentado.
- La cuantizacion MXFP4 introduce una divergencia pequena pero medible respecto al modelo original (KL de 0,0108 en WikiText-2); en tareas sensibles a la precision puede ser relevante.
- Requisitos de hardware muy elevados: 167,37 GB de pesos y necesidad de llama.cpp v0.5.0 o superior, con descarga parcial a CPU en la mayoria de configuraciones.
- La model card del modelo base esta truncada en la informacion disponible, por lo que faltan detalles sobre composicion del dataset, numero de tokens de entrenamiento y evaluaciones de capacidad.
- Licencia MIT: permite uso comercial, pero el autor no ofrece garantias y la responsabilidad del uso recae en el desplegador.
- El modelo tiene 242 descargas y 0 likes en el momento de la consulta, lo que indica una adopcion muy limitada y poca validacion por parte de la comunidad.

## Enlaces

- Repositorio Hugging Face de esta cuantizacion: https://huggingface.co/hletrd/MiMo-V2.6-Flash-RL-Uncensored-GGUF
- Modelo base en Hugging Face: https://huggingface.co/XiaomiMiMo/MiMo-V2.6-Flash-RL
- GGUF original de ggml-org: https://huggingface.co/ggml-org/MiMo-V2.6-Flash-RL-GGUF
- Blog de MiMo-V2.6: https://mimo.xiaomi.com/mimo-v2-6
- Plataforma API de Xiaomi MiMo: https://platform.xiaomimimo.com
- Xiaomi MiMo Studio: https://aistudio.xiaomimimo.com
- Xiaomi MiMo Desktop: https://mimo.xiaomimimo.com/desktop/
- Release de llama.cpp v0.5.0: https://github.com/ggml-org/llama.cpp/releases/tag/v0.5.0
- Repositorio de llama.cpp: https://github.com/ggml-org/llama.cpp
- Informe tecnico de MiMo-V2.6: https://huggingface.co/XiaomiMiMo/MiMo-V2.6-Flash-RL/blob/main/MiMo_V2_6_technical_report.pdf
- Discord de la comunidad: https://discord.gg/kKC2kNnQEX
- Telegram de la comunidad: https://t.me/+3T-I0pekOVIyNDBl
- Reddit de la comunidad: https://www.reddit.com/r/XiaomiMiMo_Official/
