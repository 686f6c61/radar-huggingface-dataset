# anik-jha/Flint-v1.1-8GB-GGUF

## Resumen

Flint-v1.1-8GB-GGUF es una cuantizacion GGUF del modelo RecursiveSI/flint-v1.1, un transformer de mezcla de expertos (MoE) desarrollado por RecursiveSI y adaptado por el usuario anik-jha para que quepa en GPUs de consumo de 8 GB. El modelo original cuenta con unos 20.850 millones de parametros, de los cuales solo una fraccion se activa por token gracias a su arquitectura MoE, y esta pensado principalmente para generacion de codigo y razonamiento.

La innovacion clave de esta version es la poda de expertos mediante la tecnica REAP (expert pruning): se conservan 128 de los 256 expertos de cada una de las 47 capas principales, seleccionados por su contribucion sobre texto mayoritariamente de codigo. El resultado es un archivo de 6,1 GB que ocupa unos 6,8 GB de VRAM con contexto de 32K y cache KV en 8 bits, frente a los 10,6 GB minimos del archivo sin podar de unsloth.

Es relevante ahora porque permite ejecutar un modelo MoE de ~20,8B parametros con contexto de 32.768 tokens en tarjetas de 8 GB, un escenario historicamente reservado a modelos mucho mas pequenos. El precio es una perdida medible de rendimiento en tareas de codigo (entre el 79,5% y el 90,8% de la puntuacion del archivo de 8 bits sin podar), documentada de forma transparente por el autor. La licencia es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de mezcla de expertos (MoE), 47 capas principales, 256 expertos por capa (128 tras poda REAP50), 6 expertos activos por token y capa |
| Parametros totales | 20.848.267.040 (~20,85B) |
| Parametros activos | no disponible (la model card indica 6 expertos activos por capa y que los expertos son el 95% de los parametros) |
| Longitud de contexto | 32.768 tokens |
| Tipos de cuantizacion | GGUF: UD-IQ2_XXS (build de 8 GB, 6,1 GB) y UD-Q3_K_XL (build de 12 GB, 9,5 GB); cache KV en q8_0 o 16 bits |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp) |
| Tamano del repo | 16,8 GB |
| Version minima de llama.cpp | release b11803 (verificado con commit 36cbf415) |
| Descargas / likes | 1.892 descargas, 2 likes |

## Arquitectura y entrenamiento

Flint v1.1 es un modelo de mezcla de expertos: cada una de sus 47 capas principales contiene un pool de 256 sub-redes (expertos) y, para cada token, el modelo enruta hacia 6 expertos por capa. Los expertos concentran aproximadamente el 95% de los parametros totales, lo que explica por que la poda de expertos es la palanca efectiva para reducir el tamano del modelo. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset original ni si hubo RLHF o DPO en la model card proporcionada.

La adaptacion de anik-jha aplica la tecnica REAP: se procesaron 6,4 millones de tokens (piezas de palabra) a traves del archivo de 8 bits de unsloth y se registro la contribucion de cada experto. El corpus de calibracion consistio en 2.047 conversaciones en el formato de chat propio de Flint (35% instrucciones de codigo, 30% chat general, 17,5% registros de sesiones de agente de codigo, 17,5% conversaciones de uso de herramientas) mas 768 respuestas de razonamiento generadas por el propio Flint v1.1. Cada experto recibio una puntuacion REAP (relevancia del enrutado multiplicada por magnitud de la contribucion, promediada sobre las palabras en que se uso) y se conservaron los 128 mejores de cada capa. Todos los pesos restantes son copias byte a byte del archivo de unsloth del que se partio; no hay reentrenamiento.

## Capacidades

- Generacion de texto y razonamiento: el modelo siempre razona antes de responder; su plantilla de chat no permite desactivar ese modo.
- Generacion de codigo: capacidad principal del modelo, con el corpus de calibracion de la poda centrado en codigo.
- Uso de herramientas (tool calling / function calling): el corpus de calibracion incluye un 17,5% de conversaciones de function calling.
- Flujos de agente de codigo: se calibraron expertos con registros de sesiones de agente (17,5% del corpus).
- Conversacion multi-turno con contexto largo: ventana de 32.768 tokens.
- Capacidades multilingues: no disponible.
- Vision, audio u otras modalidades: no disponibles (pipeline text-generation).

## Casos de uso

- Asistencia de codigo en equipos con GPUs de 8 GB: el modelo cabe en una RTX 3060 Ti, 4060 Ti o 3070 con contexto de 32K y cache KV en q8_0, lo que permite desplegar un asistente de programacion local sin depender de la nube.
- Generacion de tests unitarios y parches en pipelines de CI: con soporte de tool calling, puede integrarse en un servidor llama.cpp y recibir instrucciones estructuradas para proponer correcciones sobre fragmentos de codigo.
- Agentes de codigo de un solo paso: los expertos se seleccionaron con registros de sesiones de agente, por lo que el modelo es adecuado para tareas de edicion de ficheros y ejecucion de comandos en entornos controlados.
- Prototipado en estaciones de trabajo modestas: un investigador puede evaluar el comportamiento de un MoE de ~20,8B en hardware de consumo antes de decidir si escala a la version completa o al build de 12 GB.
- Chat tecnico con contexto largo: la ventana de 32K permite cargar documentacion de API o varios ficheros de codigo en una misma conversacion.
- Despliegue de bajo coste en produccion interna: el archivo de 6,1 GB reduce los requisitos de VRAM y permite servir el modelo con llama-server en una unica GPU consumer, con la advertencia de aplicar penalizacion de presencia para evitar repeticiones.

## Benchmarks y rendimiento

Resultados publicados por el autor en la model card (una respuesta por problema, hasta 32.768 tokens de razonamiento y respuesta):

| Prueba | Q8_0 sin podar (39,4 GB) | UD-IQ2_XXS sin podar (11,1 GB) | Build 8 GB | Build 12 GB |
|---|---|---|---|---|
| HumanEval+ (164 problemas Python) | 153 | 145 | 134 (87,6% del 8 bits) | 136 (88,9%) |
| MBPP+ (378 problemas Python) | 298 | 290 | 237 (79,5%) | 245 (82,2%) |
| LiveCodeBench (130 problemas de concurso) | 119 | 123 | 108 (90,8%) | 112 (94,1%) |

El coste de eliminar la mitad de los expertos a la misma precision (comparando el build de 8 GB con el archivo de 2 bits del que se corto) es de 11 problemas en HumanEval+, 53 en MBPP+ y 15 en LiveCodeBench. El autor fijo un umbral interno del 80% de la puntuacion del archivo de 8 bits en HumanEval+ y MBPP+: el build de 12 GB lo cumple en ambas, y el de 8 GB lo cumple en HumanEval+ pero se queda a 2 problemas del umbral en MBPP+ (237 frente a 238,4). Solo se midio codigo.

## Requisitos de hardware

- VRAM con contexto de 32K y cache KV q8_0: 6,8 GB (build de 8 GB) y 10,0 GB (build de 12 GB).
- VRAM con contexto de 32K y cache KV de 16 bits: 7,2 GB (build de 8 GB) y 10,5 GB (build de 12 GB).
- VRAM con contexto de 16K y cache KV q8_0: 6,5 GB (build de 8 GB) y 9,8 GB (build de 12 GB).
- GPU consumer compatibles: cualquier tarjeta con 8 GB o mas para el build de 8 GB (RTX 3060 Ti, 3070, 4060 Ti, 4070); 12 GB o mas para el build de 12 GB (RTX 3060 de 12 GB, 4070 Ti, 4080).
- GPU de datacenter: A100, H100 y similares sobran para ambos builds, aunque el interes del modelo es precisamente el segmento consumer.
- Despliegue: llama.cpp release b11803 o superior (verificado con commit 36cbf415), mediante `llama-server` o `llama-cli`. LM Studio y Ollama no han sido probados por el autor.
- Parametros de ejecucion recomendados: `-ngl 99 -c 32768 -ctk q8_0 -ctv q8_0 -fa on --temp 1.0 --top-p 0.95 --top-k 20`, con `--presence-penalty 0.5` para mitigar repeticiones.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tamano en disco | Licencia | Notas |
|---|---|---|---|---|---|
| Flint-v1.1-8GB-REAP50 (este) | ~20,85B (MoE, 128 expertos/capa) | 32K | 6,1 GB (IQ2_XXS) | Apache 2.0 | Poda REAP50, enfoque en codigo, 6,8 GB de VRAM a 32K |
| Flint v1.1 UD-IQ2_XXS (unsloth, sin podar) | ~20,85B (MoE, 256 expertos/capa) | 32K | 11,1 GB | Apache 2.0 | Referencia de calidad a 2 bits; no cabe en 8 GB |
| Flint v1.1 UD-Q3_K_XL (unsloth, sin podar) | ~20,85B (MoE, 256 expertos/capa) | 32K | 17,3 GB | Apache 2.0 | Referencia de calidad a 3 bits; requiere 12 GB o mas |
| Flint v1.1 Q8_0 (sin podar) | ~20,85B (MoE, 256 expertos/capa) | 32K | 39,4 GB | Apache 2.0 | Referencia de maxima calidad; impractical en consumer |

No se dispone de datos sobre otros modelos comparables de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- Perdida de calidad documentada: el build de 8 GB retiene entre el 79,5% y el 90,8% de la puntuacion del archivo de 8 bits sin podar en pruebas de codigo; el build de 12 GB, entre el 82,2% y el 94,1%.
- Enfoque exclusivo en codigo: los expertos se seleccionaron con texto mayoritariamente de codigo y solo se midio rendimiento en codigo; el comportamiento en otras tareas no esta evaluado.
- Repeticiones en respuestas largas: en una prueba de 200 peticiones con respuestas limitadas a 8.192 tokens, 48 respuestas del build de 8 GB entraron en bucle repetitivo; con `--presence-penalty 0.5` se redujo a 21. El build de 12 GB no se probo en este aspecto.
- Modo de razonamiento obligatorio: la plantilla de chat no permite desactivar el razonamiento previo, lo que incrementa el consumo de tokens por respuesta.
- Idiomas soportados: no disponible; no hay evaluacion multilingue publicada.
- Sesgos y alucinaciones: no se han publicado analisis especificos en la informacion disponible; como todo modelo generativo, existe riesgo de alucinacion, especialmente en codigo y APIs poco comunes.
- Licencia Apache 2.0: permite uso comercial, pero conviene verificar las condiciones del modelo base RecursiveSI/flint-v1.1 y de los archivos de unsloth de los que se corto, ya que la model card no detalla obligaciones adicionales de atribucion.
- Compatibilidad limitada: requiere llama.cpp b11803 o superior; LM Studio y Ollama no han sido validados por el autor.
- El autor recomienda fijar siempre un limite de longitud de respuesta (`max_tokens` o `-n`) para evitar generaciones descontroladas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/anik-jha/Flint-v1.1-8GB-GGUF
- Modelo base: https://huggingface.co/RecursiveSI/flint-v1.1
- Paper de referencia (arxiv:2607.16721): https://arxiv.org/abs/2607.16721
- llama.cpp (release b11803 o superior): https://github.com/ggml-org/llama.cpp
- Archivos de unsloth para Flint v1.1: no disponible (enlace no incluido en la informacion proporcionada)
