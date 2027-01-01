# Dolerite-Models/Qwen4-35B-A3B-Ora-3.5bpw-Basalt

## Resumen

Qwen4-35B-A3B-Ora-3.5bpw-Basalt es una cuantizacion a 3,5 bits del modelo multimodal Qwen4-35B-A3B de Alibaba Cloud, empaquetada en un unico fichero para Dolerite, un motor de inferencia derivado de Basalt y orientado a GPU NVIDIA Blackwell. El modelo base es un transformer MoE (mixture of experts) de 35.000 millones de parametros totales con 3.000 millones activos por token, capaz de procesar texto e imagenes (pipeline image-text-to-text).

El paquete combina los pesos GGUF de 3,5 bits de Ora Computing para el modelo de texto, la torre de vision de Qwen y el drafter especulativo DFlash 2 de RadixArk, ambos copiados byte a byte del pack de 4 bits de Jesus Gulfo. El resultado es un unico fichero de 29,2 GB (27,2 GiB) que ocupa unos 15.417 MiB de memoria de tarjeta con 32K de contexto y vision dinamica, frente a los 21.085 MiB del pack de 4 bits, a costa de una velocidad de generacion menor (509 frente a 661 tokens por segundo en una RTX 5090).

Es relevante porque permite ejecutar un MoE multimodal de 35B en GPU de consumo con Blackwell y porque demuestra la viabilidad de cuantizaciones sub-4 bits con perdida de calidad casi nula en las pruebas del autor (82,5 frente a 81,9 sobre 100 en su test de calidad de 448 preguntas). La contrapartida es que exige compilar Dolerite desde la rama `dev`, no funciona con Basalt estandar y solo se ha validado en Linux x64 con una RTX 5090.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mixture of experts), con torre de vision y drafter especulativo DFlash 2 |
| Parametros totales | 35B (segun el nombre del modelo base, Qwen4-35B-A3B) |
| Parametros activos | 3B (segun el nombre del modelo base) |
| Longitud de contexto | 32.768 tokens en la configuracion de referencia (`--max-context 32768`) |
| Tipos de cuantizacion | 3,5 bits por peso (formato Ora, empaquetado en `.basalt`); tensores densos convertidos a otro formato por el conversor |
| Idiomas soportados | no disponible (la model card menciona pruebas con prompts en portugues, pero no declara lista de idiomas) |
| Licencia | Apache-2.0 |
| Formato de pesos | `.basalt` (fichero unico de 29,2 GB / 27,2 GiB, SHA-256 `f6bc2cfeec3fe5a683f0eb58ac4d344eea986b84c107780c571e4593bd0d335c`), derivado de GGUF 3,5 bits de Ora Computing |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer con arquitectura de mezcla de expertos: 35.000 millones de parametros totales y 3.000 millones activos por token, lo que reduce el coste computacional por token frente a un modelo denso del mismo tamano. El paquete anade dos componentes: la torre de vision de Qwen, que habilita la entrada de imagenes (image-text-to-text), y un drafter especulativo DFlash 2 de RadixArk para acelerar la decodificacion. Los pesos de texto provienen del GGUF 3,5 bits de Ora Computing, cuya segunda parte (la tabla de n-gramas) es de Unsloth; el conversor de Dolerite almacena algunos tensores densos en un formato distinto porque el motor los lee de esa manera.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si el modelo base uso RLHF o DPO: esos datos corresponden a la model card de Qwen/Qwen4-35B-A3B, que no forma parte de la informacion proporcionada. La innovacion tecnica destacable del paquete es la cuantizacion a 3,5 bits de Ora Computing: reduce el peso del fichero a 29,2 GB, ahorra unos 5,7 GiB de memoria de tarjeta frente al pack de 4 bits y, segun el autor, mantiene practicamente la misma calidad (82,5 frente a 81,9 sobre 100), a cambio de una velocidad menor porque NVIDIA multiplica de forma directa el formato de 4 bits y los formatos de este fichero requieren mas pasos.

## Capacidades

- Generacion de texto y razonamiento multimodal: procesa texto e imagenes en el mismo prompt (pipeline image-text-to-text).
- Razonamiento con modo thinking, expuesto a traves de la API del servidor de Dolerite.
- Tool calling y function calling, con API compatible con OpenAI y con Anthropic.
- Ejecucion de tareas de agente con multiples pasos y llamadas a herramientas: en el test del autor completa 7 de 10 tareas dificiles y 20 de 20 tareas normales.
- Generacion de codigo y prosa: la medicion de velocidad de escritura usa la media de un prompt de codigo, uno de prosa y uno en portugues.
- Decodificacion especulativa mediante el drafter DFlash 2 incluido en el fichero.
- Capacidades multilingues: no disponibles como lista explicita; la unica referencia es el uso de un prompt en portugues en las pruebas de velocidad.

## Casos de uso

- Asistente multimodal en escritorio con GPU de consumo: el paquete ocupa 15.417 MiB con 32K de contexto y vision dinamica, por lo que cabe en una RTX 5090 junto al resto del sistema y permite consultas sobre imagenes con contexto largo.
- Agentes con herramientas en produccion: el servidor de Dolerite expone API compatible con OpenAI y Anthropic con tool calls, y el modelo ha superado 20 de 20 tareas normales de agente en las pruebas del autor, lo que lo hace adecuado para automatizacion de flujos con llamadas a funciones.
- Generacion de codigo asistida: con 3B parametros activos por token y 509 tokens por segundo en una RTX 5090, es viable para autocompletado y generacion en entornos de desarrollo locales donde la VRAM es el limite principal.
- Analisis de documentos con imagenes: la entrada de vision permite extraer informacion de capturas, diagramas o formularios dentro de un contexto de hasta 32K tokens, sin salir de la maquina.
- Razonamiento con modo thinking en entornos de investigacion: la API compatible con Anthropic con thinking habilitado permite reproducir flujos de agentes de razonamiento en local, con la ventaja de que el historial no sale del equipo.
- Despliegue con llama.cpp para validacion de calidad: el autor obtuvo los resultados de calidad y de agente con los mismos pesos en llama.cpp, de modo que el fichero sirve como referencia para comparar cuantizaciones sub-4 bits frente al pack de 4 bits.

## Benchmarks y rendimiento

Datos publicados por el autor del paquete (medidos en una RTX 5090, un solo fichero, comparados con el pack de 4 bits de jesdga):

| Metrica | Este fichero (3,5 bpw) | Pack de 4 bits |
|---|---:|---:|
| Tamano de fichero | 29,2 GB | 34,4 GB |
| Memoria de tarjeta, 32K contexto, `--vision dynamic` | 15.417 MiB | 21.085 MiB |
| Velocidad de escritura (media de codigo, prosa y portugues) | 509 tokens/s | 661 tokens/s |
| Velocidad de lectura de prompt | 19.695 tokens/s | 30.595 tokens/s |
| Test de calidad del autor (448 preguntas, 10 conjuntos, 0 a 100) | 82,5 | 81,9 |
| Test de agente con tool calls: tareas dificiles (de 10) | 7 | 7 |
| Test de agente con tool calls: tareas normales (de 20) | 20 | 19 |

Los resultados de calidad y de agente de este fichero se obtuvieron con los mismos pesos en llama.cpp, que corto mas respuestas largas que Dolerite, por lo que el autor indica que pueden estar ligeramente subestimados. Una sola ejecucion del test de agente no basta para mostrar una diferencia real de una tarea.

No se han publicado resultados de benchmarks en la informacion disponible para el modelo base ni para el paquete (MMLU, HumanEval, GSM8K u otros no aparecen en la model card).

## Requisitos de hardware

- VRAM estimada para inferencia: 15.417 MiB de memoria de tarjeta con 32K de contexto y `--vision dynamic` en el caso medido del autor; el fichero pesa 29,2 GB en disco.
- GPU recomendadas: el autor solo ha probado con una RTX 5090 (NVIDIA Blackwell), entorno para el que esta optimizado Dolerite.
- Cabe en GPU de consumo: si, en una RTX 5090 sin necesidad de descargar expertos a RAM del sistema, a diferencia de lo que ocurre con el pack de 4 bits en una tarjeta de 16 GB.
- Opciones de despliegue: binario `basalt` compilado desde la rama `dev` de Dolerite (`git clone -b dev https://github.com/TigreGotico/dolerite` y `cmake --workflow --preset release`), con servidor de API compatible con OpenAI y Anthropic. Los pesos tambien se usaron en llama.cpp para las pruebas de calidad del autor; no se indica soporte directo en vLLM, Ollama o TGI.
- Latencia y throughput estimados: 509 tokens/s de escritura y 19.695 tokens/s de lectura de prompt con una peticion en una RTX 5090, segun la media de tres prompts (codigo, prosa y portugues).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Calidad del autor (0-100) | Memoria de tarjeta (32K) | Licencia | Disponibilidad |
|---|---|---:|---:|---:|---|---|
| Qwen4-35B-A3B-Ora-3.5bpw-Basalt | 35B totales / 3B activos | 32.768 tokens | 82,5 | 15.417 MiB | Apache-2.0 | Hugging Face, requiere Dolerite rama `dev` |
| Qwen4-35B-A3B-Basalt (pack de 4 bits) | 35B totales / 3B activos | no disponible en la informacion | 81,9 | 21.085 MiB | no disponible en la informacion | Hugging Face, Basalt, incluye drafter MTP |
| Qwen4-35B-A3B-Ora-GGUF (3,5 bits) | 35B totales / 3B activos | no disponible en la informacion | no disponible | no disponible | no disponible en la informacion | Hugging Face, formato GGUF |
| Qwen4-35B-A3B (modelo base) | 35B totales / 3B activos | no disponible en la informacion | no disponible | no disponible | Apache-2.0 | Hugging Face |

## Limitaciones y advertencias

- El fichero no incluye drafter MTP, por lo que la opcion `--drafter mtp` no funciona con el; el pack de 4 bits si lo tiene.
- Requiere Dolerite en la rama `dev`; los autores de Basalt no dan soporte a este fichero y el binario oficial de Basalt no lo carga.
- La model card fue escrita por IA (Claude Opus 5.6) y no ha sido revisada por humanos, segun declaracion del propio autor.
- Solo se ha probado en Linux x64 con una RTX 5090 y con una unica tarjeta grafica; el comportamiento en configuraciones multi-GPU no esta validado.
- Las capacidades de vision se probaron unicamente con una imagen sencilla, por lo que el rendimiento con imagenes complejas no esta caracterizado.
- Es mas lento que el pack de 4 bits (509 frente a 661 tokens/s de escritura), porque los formatos de cuantizacion de este fichero requieren mas pasos en las GPU Blackwell que el formato de 4 bits que NVIDIA multiplica directamente.
- No se comparo con el pack de 4 bits en tarjetas de 16 GB donde ese pack descarga expertos a RAM del sistema.
- Riesgo de alucinacion y sesgos conocidos: no disponibles; no se publican evaluaciones al respecto en la informacion proporcionada.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero el NOTICE del fichero recoge el aviso completo de Ora Computing y el paquete agrega material de Unsloth, RadixArk (drafter DFlash 2) y del pack de Jesus Gulfo; conviene revisar el NOTICE antes de redistribuir.
- Calidad medida en llama.cpp: los resultados de calidad y agente se obtuvieron con esos mismos pesos en llama.cpp, que trunco mas respuestas largas que Dolerite, por lo que las cifras pueden estar subestimadas; una unica ejecucion del test de agente no permite afirmar diferencias de una tarea.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Dolerite-Models/Qwen4-35B-A3B-Ora-3.5bpw-Basalt
- Modelo base Qwen4-35B-A3B: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Pesos GGUF 3,5 bits de Ora Computing: https://huggingface.co/oracomputing/Qwen4-35B-A3B-Ora-GGUF
- Pack de 4 bits de Basalt: https://huggingface.co/jesdga/Qwen4-35B-A3B-Basalt
- Drafter DFlash 2 de RadixArk: https://huggingface.co/RadixArk/Qwen4-35B-A3B-Dflash2
- Repositorio de Dolerite: https://github.com/TigreGotico/dolerite
- Guia del modelo en Dolerite: https://github.com/TigreGotico/dolerite/blob/dev/docs/models/qwen4-35b-a3b.md
- Repositorio de Basalt: https://github.com/jesdga95/basalt
- Imagen del proyecto: https://huggingface.co/spaces/Dolerite-Models/README/resolve/main/dolerite-mark.png
