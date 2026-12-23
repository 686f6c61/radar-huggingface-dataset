# Lucasgitguy-co/LvW-CLI-Copilot-2B-GGUF

## Resumen

LvW-CLI-Copilot-2B-GGUF es la version cuantizada en Q8_0 (formato GGUF, 2,0 GB) de LvW-CLI-Copilot-2B, un modelo de 1.881.825.088 parametros (~1,88 B) desarrollado por Lucasgitguy-co. Se trata de un fine-tune de Qwen3.5-2B especializado en una tarea muy concreta: traducir una peticion en lenguaje natural (en ingles o neerlandes) a un unico comando de shell exacto para un conjunto cerrado de herramientas de terminal, entre ellas skyhold, needle, container, textarea-cli y pakket, ademas de rclone, ffmpeg, git, tar, fd y rg.

El modelo resuelve el problema de la generacion de comandos CLI (nl2bash) con precision suficiente para uso interactivo: segun la model card, alcanza un 84,2% de coincidencia exacta y un 98,8% de comandos validos tras reintentos sobre un conjunto de test de 500 peticiones retenidas. Su relevancia practica reside en el ecosistema que lo acompania: el harness LvW-harness valida cada respuesta con un validador de flags y subcomandos, reintenta si el comando es invalido y pide confirmacion antes de ejecutar, de modo que el modelo nunca llega a ofrecer un comando no valido al usuario.

Es un modelo pequeno, orientado a inferencia local en CPU o GPU de gama baja, distribuido bajo licencia Apache 2.0 y con soporte para llama.cpp y endpoints compatibles con la API de OpenAI.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (fine-tune de Qwen3.5-2B; detalles internos de la arquitectura base no disponibles) |
| Parametros totales | 1.881.825.088 (~1,88 B) |
| Parametros activos | No disponible (no es un modelo MoE segun la informacion disponible) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q8_0 (publicada); el modelo base admite cuantizaciones GGUF adicionales no listadas en esta ficha |
| Idiomas soportados | Ingles (en) y neerlandes (nl) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (fichero `LvW-CLI-Copilot-2B-Q8_0.gguf`, 2,0 GB, con `SHA256SUMS`); el modelo base en formato original de Hugging Face |
| Libreria | gguf / llama.cpp |
| Pipeline | text-generation |
| Modelo base | Lucasgitguy-co/LvW-CLI-Copilot-2B (a su vez fine-tune de Qwen3.5-2B) |
| Dataset de entrenamiento | Lucasgitguy-co/cli-copilot-commands |
| Descargas (Hub) | 437 |
| Fecha de creacion / actualizacion | 2026-12-10 / 2026-12-22 |

## Arquitectura y entrenamiento

El modelo parte de Qwen3.5-2B y se afina mediante LoRA sobre una tarea de generacion de comandos de shell. La model card indica que la conversion a GGUF se realizo fusionando el adaptador LoRA sobre los pesos de 4 bits dequantizados (`mlx_lm fuse --dequantize`) y devolviendo esos pesos al layout original de Hugging Face antes de convertirlos con llama.cpp. El checkpoint publicado en GGUF es solo el modelo de texto: no incluye torre de vision ni cabeza MTP.

El entrenamiento se realizo sobre el dataset Lucasgitguy-co/cli-copilot-commands. La version publicada (v2) corresponde a 2 epocas de fine-tune; la model card reporta tambien resultados de v1 (2 epocas sobre los primeros datos) y de v2 tras 1 epoca. No se detalla el numero total de tokens de entrenamiento, la composicion exacta del dataset ni si se aplicaron tecnicas de RLHF o DPO. La evaluacion se hizo sobre 500 peticiones retenidas del split `test` (21% en neerlandes), con decodificacion greedy y modo thinking desactivado.

La innovacion tecnica destacable no esta en la arquitectura sino en el diseno del sistema: el prompt debe comenzar con una linea de instruccion exacta ("Translate the request into one shell command. Output only the command.") y las respuestas se validan contra un validador de binarios, subcomandos y flags (`validate.py`), con reintentos a temperatura 0,7 en caso de fallo.

## Capacidades

- Generacion de comandos de shell a partir de peticiones en lenguaje natural, en ingles y neerlandes.
- Cobertura de un conjunto cerrado de herramientas: skyhold, needle, container, textarea-cli, pakket, rclone, ffmpeg, git, tar, fd y rg.
- Generacion de comandos simples, pipelines (`fd -e go | xargs rg -l '...'`, `needle --json | jq`, cadenas con `&&`) y variantes seguras (dry runs, listados previos a borrados).
- Discriminacion entre herramientas con propositos solapados (por ejemplo, `pakket` frente a `tar`, o `fd -e` frente a `rg -t`).
- Modo thinking desactivable mediante `chat_template_kwargs: {"enable_thinking": false}` en el servidor llama.cpp.
- Compatibilidad con endpoints OpenAI (`/v1/chat/completions`) a traves de llama-server.
- No soporta vision, audio ni tool calling generico segun la informacion disponible; su salida es un unico comando de texto.

## Casos de uso

- Asistente de terminal integrado en el shell: el modelo traduce una peticion como "back up ~/Photos to my skyhold vault" a `skyhold add ~/Photos && skyhold push`. Encaja en un flujo interactivo donde el usuario confirma antes de ejecutar, gracias a la validacion previa de LvW-harness.
- Automatizacion de tareas de sincronizacion con rclone: peticiones como "sync ~/Photos to b2:photos, dry run first" se resuelven con `rclone sync ~/Photos b2:photos --dry-run`, util en scripts de copia de seguridad donde el dry run es obligatorio.
- Busqueda y refactorizacion sobre repositorios: comandos con `fd` y `rg` para localizar ficheros por extension y contenido (`fd -e go | xargs rg -l 'context.Background'`), adecuado para integrarse en atajos de editor o en hooks de pre-commit.
- Gestion de contenedores desde la linea de comandos: "run an ubuntu shell in a container right here" se traduce a `container here ubuntu bash`, util para entornos de desarrollo efimeros.
- Operaciones con git de uso frecuente: "toon de laatste 5 commits op één regel" produce `git log --oneline -n 5`; el soporte de neerlandes lo hace apto para equipos neerlandofonos.
- Compresion y empaquetado de directorios: peticiones con `pakket` o `tar` para crear archivos comprimidos con checksums; el validador descarta flags inexistentes antes de ejecutar.
- Procesamiento multimedia con ffmpeg y reproduccion con needle: peticiones como "shuffle play ~/Music at volume 60 with needle" se resuelven con `needle play --shuffle --volume 60 ~/Music`, util en scripts de escritorio o alias personalizados.
- Formacion y demos de tecnicas de nl2bash: al ser un modelo de 1,88 B con dataset y evaluador publicos, sirve como caso de estudio reproducible de fine-tuning con LoRA y validacion posterior.

## Benchmarks y rendimiento

Resultados sobre 500 peticiones retenidas del split `test` de `cli-copilot-commands` (21% neerlandes), decodificacion greedy, thinking desactivado, evaluados con `eval.py`:

| Modelo | Exact | Normalized | Right binary | Right subcommand | Valid flags | Valid after retries |
|---|---|---|---|---|---|---|
| Qwen3.5-2B sin fine-tune | 1,2% | 1,8% | 17,4% | 14,4% | 20,2% | 29,6% |
| v1 GGUF (2 epocas, primeros datos) | 82,0% | 82,4% | 96,4% | 95,2% | 97,6% | 98,6% |
| v2 tras 1 epoca, GGUF | 81,0% | 81,8% | 93,4% | 91,8% | 96,6% | 98,8% |
| v2 tras 2 epocas, adaptador MLX | 84,0% | 84,4% | 97,0% | 95,6% | 96,2% | 98,4% |
| v2 tras 2 epocas, Q8_0 GGUF (publicado) | 84,2% | 84,4% | 96,8% | 95,4% | 96,2% | 98,8% |

Desglose del GGUF publicado por idioma, categoria y herramienta:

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

Definiciones segun la model card: "Exact" es coincidencia literal con la referencia; "Normalized" compara binario, subcomando, conjunto de flags y argumentos parseados, ignorando orden de flags y la forma `--x=v` frente a `--x v`; "Valid after retries" es el resultado de LvW-harness al muestrear hasta tres respuestas adicionales a temperatura 0,7 y quedarse con la primera valida. El modelo por si solo no alcanza el 100% de validez.

## Requisitos de hardware

- VRAM estimada: el fichero Q8_0 ocupa 2,0 GB, por lo que la inferencia requiere aproximadamente 2,5-3 GB de VRAM o memoria del sistema, incluyendo overhead de contexto.
- GPU recomendadas: cualquier GPU con 4 GB o mas de VRAM; el modelo cabe sin problemas en RTX 3060, RTX 4060, RTX 4090, A100 o H100. En estas ultimas el cuello de botella sera la latencia de red, no el computo.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU consumer moderna con 4 GB o mas de VRAM, y tambien en CPU con cuantizacion Q8_0.
- Opciones de despliegue: llama.cpp (`llama-server -hf Lucasgitguy-co/LvW-CLI-Copilot-2B-GGUF:Q8_0 --jinja --port 7891`), LvW-harness (`lvw model pull ...` y `lvw cmd "..."`), y cualquier runtime compatible con GGUF y API OpenAI. No se menciona soporte especifico para vLLM, TGI u Ollama en la informacion disponible.
- Latencia y throughput estimados: no disponibles. Al tratarse de un modelo de 1,88 B en Q8_0, la latencia por comando sera baja en GPU consumer, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| LvW-CLI-Copilot-2B-GGUF (este) | ~1,88 B | No disponible | Generacion de comandos CLI (en/nl) | Apache 2.0 | GGUF en Hugging Face |
| Qwen3.5-2B (base) | ~2 B | No disponible | Modelo generalista | No disponible en la informacion | Hugging Face |
| Modelos nl2bash genericos | No disponible | No disponible | Generacion de comandos shell | No disponible | No disponible |

La comparativa mas directa disponible en la informacion proporcionada es contra el propio Qwen3.5-2B sin fine-tune, evaluado en el mismo conjunto: el fine-tune pasa de un 1,2% de coincidencia exacta a un 84,2%, y de un 29,6% de comandos validos tras reintentos a un 98,8%. No se dispone de datos de otros modelos especializados en nl2bash en la informacion consultada.

## Limitaciones y advertencias

- Especializacion estrecha: el modelo esta entrenado para un conjunto cerrado de herramientas y devuelve un unico comando. No es un asistente generalista ni responde preguntas fuera de ese formato.
- Riesgo de alucinacion de flags y subcomandos: la model card documenta un caso real en el que el modelo invento `--output-structure` y `--checksums` para `pakket`. El validador externo es obligatorio para uso en produccion.
- El modelo por si solo no garantiza comandos validos: la tasa de validez tras reintentos es del 98,8%, no del 100%, y depende de LvW-harness para muestrear de nuevo.
- Idiomas: solo ingles y neerlandes. El rendimiento en neerlandes es notablemente inferior (74,8% exacto frente a 86,7% en ingles).
- Herramientas con peor rendimiento: `rg` (57,4% exacto), `skyhold` (75,5% exacto, 81,6% de flags validos) y `fd` (72,0% exacto). Las tareas que dependan de estas herramientas requieren revision manual.
- No soporta vision ni audio; el GGUF publicado excluye la torre de vision y la cabeza MTP.
- Requiere un prompt con una linea de instruccion exacta al principio ("Translate the request into one shell command. Output only the command."); desviarse de ese formato degrada la salida.
- Licencia Apache 2.0: permite uso comercial, pero conviene verificar las obligaciones de atribucion y las condiciones del modelo base Qwen3.5-2B.
- No hay informacion sobre sesgos, longitud de contexto maxima ni comportamiento en dominios fuera de las herramientas listadas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Lucasgitguy-co/LvW-CLI-Copilot-2B-GGUF
- Modelo base: https://huggingface.co/Lucasgitguy-co/LvW-CLI-Copilot-2B
- Dataset de entrenamiento: https://huggingface.co/datasets/Lucasgitguy-co/cli-copilot-commands
- Repositorio de codigo y validador: https://github.com/Gitguy268/cli-copilot
- Harness de ejecucion: https://github.com/Gitguy268/LvW-harness
- Herramienta skyhold: https://github.com/Gitguy268/skyhold
- Herramienta needle: https://github.com/Gitguy268/needle
- Herramienta container: https://github.com/Gitguy268/container
- Herramienta textarea-cli: https://github.com/Gitguy268/textarea-cli
- Herramienta pakket: https://github.com/Gitguy268/pakket
