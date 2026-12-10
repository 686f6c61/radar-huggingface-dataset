# Lucasgitguy-co/LvW-CLI-Copilot-2B-GGUF

## Resumen

LvW-CLI-Copilot-2B-GGUF es la distribucion cuantizada en formato GGUF del modelo LvW-CLI-Copilot-2B, un fine-tuning de Qwen3.5-2B desarrollado por Lucasgitguy-co. Su proposito es muy concreto: traducir una peticion en lenguaje natural (ingles o neerlandes) a un unico comando de shell exacto para un conjunto cerrado de herramientas de terminal, entre las que se incluyen utilidades propias del autor (skyhold, needle, container, textarea-cli, pakket) y herramientas estandar como rclone, ffmpeg, git, tar, fd y rg. No es un asistente generalista, sino un generador de comandos especializado con un validador asociado.

El modelo parte de una arquitectura transformer densa de aproximadamente 1.880 millones de parametros (1.881.825.088 segun los pesos en safetensors) y se distribuye como un unico fichero Q8_0 de 2,0 GB, sin torre de vision ni cabeza MTP. La relevancia practica del proyecto reside en su pipeline de validacion: el modelo por si solo no alcanza el 100% de comandos validos, de modo que el harness (LvW-harness) descarta respuestas invalidas, remuestrea y pide confirmacion antes de ejecutar, lo que lo convierte en un caso de estudio de generacion de comandos con verificacion en bucle.

La ficha se centra en el artefacto GGUF publicado (Q8_0), que es el que ofrece resultados de evaluacion medidos sobre 500 peticiones retenidas. El modelo base y el repositorio de codigo y validador estan enlazados desde la model card.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (fine-tuning de Qwen3.5-2B) |
| Parametros totales | 1.881.825.088 (aprox. 1,88 B) |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q8_0 (unico fichero publicado) |
| Idiomas soportados | ingles (en), neerlandes (nl) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (Q8_0); el modelo base en safetensors |
| Tamano del repo | 2,0 GB |
| Libreria | gguf / llama.cpp |
| Modelo base | Lucasgitguy-co/LvW-CLI-Copilot-2B |
| Descargas | 211 |

## Arquitectura y entrenamiento

El modelo es un fine-tuning supervisado de Qwen3.5-2B, un transformer denso de unos 1,88 mil millones de parametros. La model card describe el proceso de conversion: se aplica la LoRA sobre los pesos dequantizados a 4 bits con los que se entreno (`mlx_lm fuse --dequantize`), se devuelven esos pesos al layout original de Hugging Face y se convierten a GGUF con `convert_hf_to_gguf.py --no-mtp --outtype q8_0`. El flag `--no-mtp` confirma que la cabeza de prediccion multi-token (MTP) del modelo base no se incluye en el artefacto publicado, y tampoco hay torre de vision.

El entrenamiento se realizo sobre el dataset cli-copilot-commands, con variantes de 1 y 2 epocas documentadas. La evaluacion compara el modelo sin fine-tunear (Qwen3.5-2B base) con la v1 (2 epocas sobre los primeros datos) y la v2 (1 y 2 epocas), lo que permite ver el salto de rendimiento que aporta el ajuste. No se detalla en la informacion disponible el numero de tokens de entrenamiento ni si hubo RLHF o DPO; el enfasis esta en el ajuste supervisado y en el bucle de validacion externo. La innovacion destacable no es arquitectonica sino de proceso: el prompt debe comenzar con una linea de instruccion exacta y las respuestas se validan con un script (`validate.py`) antes de ejecutarse.

## Capacidades

- Generacion de comandos de shell a partir de lenguaje natural en ingles y neerlandes, con salida de un unico comando.
- Cobertura de herramientas propias: skyhold, needle, container, textarea-cli y pakket.
- Cobertura de herramientas estandar: rclone, ffmpeg, git, tar, fd y rg.
- Generacion de pipelines de shell (por ejemplo, `fd | xargs rg`, cadenas con `&&`).
- Generacion de variantes seguras (dry runs, listar antes de borrar).
- Manejo de peticiones "negativas" que se parecen al trabajo de otra herramienta (pakket frente a tar, `fd -e` frente a `rg -t`).
- Modo thinking desactivable mediante `chat_template_kwargs` (`enable_thinking: false`), usado en todas las evaluaciones.
- Integracion con API compatible con OpenAI a traves de `llama-server` (`/v1/chat/completions`).
- No dispone de vision, audio ni tool calling general; su "herramienta" es la generacion de comandos validados por el harness.

## Casos de uso

- Asistente de terminal interactivo: el usuario escribe "busca TODO en todos los ficheros python" y el modelo devuelve `rg -t py 'TODO'`; encaja en un flujo de linea de comandos donde el harness valida y pide confirmacion antes de ejecutar.
- Automatizacion de tareas de copia de seguridad: peticiones como "haz copia de ~/Photos en mi vault de skyhold" se traducen a `skyhold add ~/Photos && skyhold push`, util para scripts de respaldo guiados por lenguaje natural.
- Sincronizacion con almacenamiento en la nube: "sincroniza ~/Photos a b2:photos, primero en dry run" produce `rclone sync ~/Photos b2:photos --dry-run`, adecuado para operaciones sensibles donde se exige una previsualizacion.
- Procesamiento multimedia por lotes: con un 96,0% de acierto exacto en la categoria ffmpeg, el modelo es fiable para generar comandos de conversion, recorte o transcodificacion a partir de descripciones.
- Operaciones de control de versiones: genera comandos git (79,3% exacto, 100% de binario y subcomando correctos) para consultas y flujos cotidianos como `git log --oneline -n 5`.
- Empaquetado y compresion: con pakket (94,0% exacto) y tar (92,9% exacto), sirve para construir comandos de compresion con opciones concretas, siempre que el validador confirme que las flags existen.
- Entornos de contenedores: "ejecuta un shell ubuntu en un contenedor aqui" se traduce a `container here ubuntu bash`, con un 100% de flags validas en esa categoria.
- Soporte bilingue para equipos neerlandofonos: el 21% del conjunto de test es neerlandes, con un 74,8% de acierto exacto, lo que permite usar el modelo en equipos que alternan ingles y neerlandes.

## Benchmarks y rendimiento

Resultados sobre 500 peticiones retenidas del split `test` de cli-copilot-commands (21% neerlandes), decodificacion greedy, thinking desactivado:

| Modelo | Exact | Normalized | Right binary | Right subcommand | Valid flags | Valid after retries |
|---|---|---|---|---|---|---|
| Qwen3.5-2B sin fine-tune | 1,2% | 1,8% | 17,4% | 14,4% | 20,2% | 29,6% |
| v1 GGUF (2 epocas, primeros datos) | 82,0% | 82,4% | 96,4% | 95,2% | 97,6% | 98,6% |
| v2 tras 1 epoca, GGUF | 81,0% | 81,8% | 93,4% | 91,8% | 96,6% | 98,8% |
| v2 tras 2 epocas, adaptador MLX | 84,0% | 84,4% | 97,0% | 95,6% | 96,2% | 98,4% |
| v2 tras 2 epocas, Q8_0 GGUF (publicado) | 84,2% | 84,4% | 96,8% | 95,4% | 96,2% | 98,8% |

Desglose por idioma, categoria y herramienta del GGUF publicado:

| Grupo | n | Exact | Normalized | Right binary | Right subcommand | Valid flags | Valid after retries |
|---|---|---|---|---|---|---|---|
| en | 397 | 86,7% | 86,9% | 98,7% | 97,2% | 96,2% | 98,7% |
| nl | 103 | 74,8% | 74,8% | 89,3% | 88,3% | 96,1% | 99,0% |
| single | 352 | 85,5% | 85,5% | 97,7% | 96,0% | 96,3% | 98,9% |
| pipeline | 55 | 85,5% | 85,5% | 94,5% | 94,5% | 98,2% | 98,2% |
| safe | 56 | 83,9% | 85,7% | 96,4% | 94,6% | 92,9% | 98,2% |
| negative | 37 | 70,3% | 70,3% | 91,9% | 91,9% | 97,3% | 100,0% |
| container | 50 | 78,0% | 78,0% | 98,0% | 98,0% | 100,0% | 100,0% |
| fd | 25 | 72,0% | 72,0% | 100,0% | 100,0% | 96,0% | 100,0% |
| ffmpeg | 50 | 96,0% | 96,0% | 100,0% | 100,0% | 100,0% | 100,0% |
| git | 58 | 79,3% | 81,0% | 100,0% | 100,0% | 94,8% | 100,0% |
| needle | 56 | 94,6% | 94,6% | 98,2% | 96,4% | 98,2% | 100,0% |
| pakket | 50 | 94,0% | 94,0% | 100,0% | 98,0% | 100,0% | 100,0% |
| rclone | 72 | 94,4% | 94,4% | 95,8% | 95,8% | 97,2% | 98,6% |
| rg | 54 | 57,4% | 57,4% | 90,7% | 90,7% | 94,4% | 100,0% |
| skyhold | 49 | 75,5% | 75,5% | 87,8% | 79,6% | 81,6% | 89,8% |
| tar | 14 | 92,9% | 92,9% | 100,0% | 100,0% | 100,0% | 100,0% |
| text | 22 | 95,5% | 95,5% | 100,0% | 95,5% | 100,0% | 100,0% |

## Requisitos de hardware

- VRAM estimada para inferencia: el fichero Q8_0 ocupa 2,0 GB, por lo que se necesita algo mas de 2 GB de VRAM o memoria unificada para cargar los pesos, mas el espacio de contexto y el runtime de llama.cpp.
- GPU recomendadas: cualquier GPU consumer con 4 GB o mas de VRAM (por ejemplo, RTX 3050, RTX 4060, RTX 4090) es suficiente; tambien cabe en Apple Silicon con memoria unificada.
- Cabe en GPU consumer: si, con holgura, dado el tamano reducido del modelo.
- Opciones de despliegue: llama.cpp (`llama-server` con `--jinja`), LvW-harness (`lvw model pull` y `lvw cmd`), y cualquier runtime compatible con GGUF. No se mencionan vLLM ni TGI en la informacion disponible.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

No se han publicado comparativas con modelos de la misma categoria en la informacion disponible. La unica comparacion documentada es interna: frente al Qwen3.5-2B sin fine-tunear, que obtiene un 1,2% de acierto exacto y un 29,6% de comandos validos tras reintentos, el modelo ajustado alcanza un 84,2% exacto y un 98,8% de validez tras reintentos.

| Modelo | Parametros | Contexto | Exact (500 test) | Valid after retries | Licencia |
|---|---|---|---|---|---|
| LvW-CLI-Copilot-2B Q8_0 | 1,88 B | no disponible | 84,2% | 98,8% | Apache 2.0 |
| Qwen3.5-2B sin fine-tune | 1,88 B (aprox.) | no disponible | 1,2% | 29,6% | no disponible |
| Alternativas de generacion de comandos | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- El modelo por si solo no alcanza el 100% de comandos validos: el 96,2% de flags validas y el 84,2% de acierto exacto implican que una parte de las respuestas contiene errores, como el ejemplo de la model card donde inventa flags inexistentes (`--output-structure`, `--checksums`).
- Depende de un validador externo (`validate.py`) y del harness para descartar respuestas invalidas y remuestrear; sin ese bucle, el riesgo de ejecutar un comando incorrecto es real.
- El prompt debe comenzar con la linea de instruccion exacta indicada en la model card; desviarse de ese formato puede degradar la calidad de la salida.
- Cobertura limitada a un conjunto cerrado de herramientas (skyhold, needle, container, textarea-cli, pakket, rclone, ffmpeg, git, tar, fd, rg); fuera de ese ambito no hay garantia de comportamiento.
- Rendimiento desigual por herramienta: rg obtiene un 57,4% exacto y skyhold un 75,5% exacto con solo un 81,6% de flags validas, muy por debajo de ffmpeg (96,0%) o needle (94,6%).
- Brecha de idioma: el neerlandes rinde un 74,8% exacto frente al 86,7% del ingles.
- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Riesgo de alucinacion de flags y subcomandos, mitigado solo parcialmente por el validador.
- Licencia Apache 2.0, que permite uso comercial, pero el modelo se distribuye sin garantias y depende de herramientas de terceros con sus propias licencias.
- No incluye vision ni cabeza MTP, por lo que no debe esperarse multimodalidad ni decodificacion especulativa.

## Enlaces

- Modelo GGUF en Hugging Face: https://huggingface.co/Lucasgitguy-co/LvW-CLI-Copilot-2B-GGUF
- Modelo base: https://huggingface.co/Lucasgitguy-co/LvW-CLI-Copilot-2B
- Dataset cli-copilot-commands: https://huggingface.co/datasets/Lucasgitguy-co/cli-copilot-commands
- Codigo y validador: https://github.com/Gitguy268/cli-copilot
- Harness LvW-harness: https://github.com/Gitguy268/LvW-harness
- Herramienta skyhold: https://github.com/Gitguy268/skyhold
- Herramienta needle: https://github.com/Gitguy268/needle
- Herramienta container: https://github.com/Gitguy268/container
- Herramienta textarea-cli: https://github.com/Gitguy268/textarea-cli
- Herramienta pakket: https://github.com/Gitguy268/pakket
