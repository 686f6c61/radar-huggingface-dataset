# Manas200/shellm

## Resumen

shellm (v19, 0.5B) es un ajuste fino de Qwen2.5-Coder-0.5B-Instruct desarrollado por Manas200 que convierte una peticion en lenguaje natural en un unico comando de shell para Linux. El modelo se distribuye como un GGUF cuantizado a 8 bits de aproximadamente 530 MB (sha256 `e54e80cfdf1d338f7cb939d1a933ccc244e9a435f10b3be1889656228220c7f1`) y esta pensado para integrarse en la herramienta homonima shellm, que se instala mediante un script de shell y se encarga de marcar comandos peligrosos y de no ejecutar nada de forma automatica.

El modelo recibe una peticion del usuario con una etiqueta de distribucion o familia (posix, debian, rhel, arch, alpine o suse) y devuelve solo el comando, sin explicaciones, usando un prompt de sistema fijo. Con 494 millones de parametros y un objetivo muy acotado, es relevante como ejemplo de ajuste fino pequeno y especializado: cabe en cualquier equipo, se ejecuta en CPU y resuelve una tarea concreta de productividad en terminal sin necesidad de un LLM grande.

El autor lo califica como beta y publica sus propias metricas: un 86 % de acierto en 160 peticiones cotidianas y un 50 % en 1.000 peticiones dificiles, evaluadas por dos calificadores independientes basados en modelos de lenguaje.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (derivada de Qwen2.5-Coder-0.5B-Instruct) |
| Parametros totales | 494.032.768 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF 8 bits (archivo `shellm-q8.gguf`, ~530 MB) |
| Idiomas soportados | no disponible (las peticiones de ejemplo y el prompt estan en ingles) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

El modelo parte de Qwen2.5-Coder-0.5B-Instruct, un transformer decoder-only de 0,5B parametros orientado a codigo e instrucciones, y se ajusta para una unica tarea: traducir una peticion en lenguaje natural a un comando de shell Linux. El prompt de sistema es `Convert the request to one Linux shell command. Output only the command.` y el mensaje de usuario sigue el formato `[tag] request`, donde la etiqueta indica la familia de sistema objetivo (posix, debian, rhel, arch, alpine o suse).

El autor indica que los datos de entrenamiento incluyen tldr-pages (CC BY 4.0), NL2Bash (MIT) y NL2SH-ALFA (MIT), y remite al archivo NOTICE del repositorio de shellm para los detalles de atribucion. No se especifican en la informacion disponible el numero total de tokens de entrenamiento, la composicion exacta del dataset ni si se aplicaron tecnicas de RLHF o DPO. Tampoco se documentan innovaciones tecnicas adicionales como decodificacion especulativa o atencion lineal.

## Capacidades

- Generacion de comandos de shell Linux a partir de peticiones en lenguaje natural, con salida restringida a un unico comando.
- Adaptacion a la familia de sistema mediante etiquetas: posix, debian, rhel, arch, alpine y suse.
- Formato conversacional (etiqueta `conversational` en el Hub) con prompt de sistema y mensaje de usuario.
- Compatibilidad con endpoints (etiqueta `endpoints_compatible`).
- Ejecucion local en CPU mediante GGUF, sin dependencias de GPU.
- No se documentan capacidades de razonamiento multi-paso, tool calling, agentes, vision, audio ni modo de pensamiento; el diseno del prompt limita la salida a un solo comando.

## Casos de uso

- Asistente de terminal integrado: el modelo se invoca desde la herramienta shellm para convertir una frase como una peticion de busqueda de archivos o de compresion en el comando equivalente; la herramienta marca comandos riesgosos y no los ejecuta, lo que reduce el riesgo de errores.
- Generacion de comandos especificos por distribucion: al pasar la etiqueta `debian`, `rhel`, `arch`, `alpine` o `suse`, el modelo produce comandos ajustados al gestor de paquetes y utilidades propias de cada familia, util en entornos heterogeneos.
- Automatizacion de documentacion y runbooks: un pipeline puede generar el comando correspondiente a cada paso descrito en lenguaje natural y almacenarlo como snippet revisable antes de su uso.
- Formacion y soporte a usuarios noveles: el modelo traduce peticiones cotidianas a comandos POSIX, util en guias interactivas o tutoriales donde el usuario no recuerda la sintaxis.
- Filtrado y sugerencia en editores o notebooks: como modelo de 0,5B cuantizado a 8 bits, puede cargarse en local para ofrecer sugerencias de comandos en entornos sin conexion.
- Evaluacion de pipelines NL2Bash: sirve como linea base ligera para comparar tecnicas de ajuste fino en la tarea de traduccion de lenguaje natural a comandos.
- Prototipado de agentes de terminal en entornos restringidos: al ocupar ~530 MB y ejecutarse en CPU, es adecuado para pruebas en contenedores o dispositivos con recursos limitados donde no cabe un modelo mayor.

## Benchmarks y rendimiento

El autor publica metricas propias evaluadas por dos calificadores independientes basados en modelos de lenguaje:

| Conjunto de evaluacion | Tamano | Acierto |
|---|---|---|
| Peticiones cotidianas | 160 | 86 % |
| Peticiones dificiles | 1.000 | 50 % |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica en CPU; en GPU, el archivo GGUF de 8 bits ocupa aproximadamente 530 MB, por lo que la VRAM necesaria es inferior a 1 GB mas el espacio de contexto.
- GPU recomendadas: cualquier GPU con al menos 1-2 GB de VRAM libre es suficiente; no se requieren A100, H100 ni RTX 4090.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU consumer, e incluso en CPU.
- Opciones de despliegue: llama.cpp y cualquier runtime compatible con GGUF (Ollama, entre otros); la etiqueta `endpoints_compatible` sugiere compatibilidad con endpoints gestionados. La herramienta oficial se instala con `curl -fsSL https://shellm.derpx06.com/install.sh | sh`.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| shellm (v19, 0.5B) | 494 M | no disponible | NL a comando de shell Linux | Apache-2.0 | GGUF en Hugging Face |
| Qwen2.5-Coder-0.5B-Instruct (base) | 0,5 B | no disponible en esta ficha | Codigo e instrucciones generales | Apache-2.0 | Pesos originales en Hugging Face |
| Modelos NL2Bash de mayor tamano | no disponible | no disponible | NL a comandos Bash | no disponible | no disponible |

La comparativa se limita al modelo base, ya que no se dispone de datos verificados de alternativas especializadas en la misma tarea dentro de la informacion proporcionada.

## Limitaciones y advertencias

- El autor lo marca como beta: aproximadamente la mitad de las peticiones dificiles se resuelven de forma incorrecta, por lo que conviene revisar el comando antes de ejecutarlo.
- Riesgo de alucinacion en comandos: puede generar opciones, rutas o utilidades inexistentes o peligrosas; la herramienta shellm mitiga esto marcando comandos riesgosos y sin ejecutar nada automaticamente.
- La salida se restringe a un unico comando, lo que impide resolver tareas que requieran pipelines complejos o varios pasos.
- El prompt de sistema y los ejemplos estan en ingles; no se documenta el comportamiento en castellano ni en otros idiomas.
- No se especifica la longitud de contexto soportada, lo que limita el diseno de peticiones muy largas.
- Licencia Apache-2.0: permite uso comercial, pero los datos de entrenamiento incluyen tldr-pages (CC BY 4.0) y NL2Bash/NL2SH-ALFA (MIT), por lo que deben respetarse las atribuciones indicadas en el archivo NOTICE del repositorio de shellm.
- No se han publicado resultados en benchmarks estandar, lo que dificulta comparar su rendimiento con otros modelos de forma objetiva.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Manas200/shellm
- Repositorio de la herramienta shellm: https://github.com/derpx06/shellm
- Script de instalacion: https://shellm.derpx06.com/install.sh
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-Coder-0.5B-Instruct
