# Lucasgitguy-co/LvW-CLI-Copilot-2B

## Resumen

LvW-CLI-Copilot-2B es un ajuste fino (fine-tuning) del modelo base Qwen3.5-2B, desarrollado por el usuario Lucasgitguy-co, especializado en una única tarea: traducir una peticion en lenguaje natural, en ingles o neerlandes, a un comando de shell exacto para un conjunto concreto de herramientas de terminal. El modelo no pretende ser un asistente general, sino un componente acotado dentro de un pipeline de generacion de comandos con validacion posterior. Se distribuye con licencia Apache 2.0 y un total de 2.274.069.824 parametros segun los pesos safetensors.

El problema que resuelve es la traduccion fiable de intencion a comando para herramientas como skyhold, needle, container, textarea-cli y pakket, ademas de utilidades estandar como rclone, ffmpeg, git, tar, fd y rg. El ajuste se realizo mediante QLoRA sobre una conversion a 4 bits del modelo base, y el repositorio publica tanto el modelo completo en bf16 (con los pesos lineales y de embedding dequantizados del base 4-bit mas el adaptador LoRA fusionado) como el adaptador LoRA en formato MLX dentro de `adapter/`.

Su relevancia actual radica en el enfoque de ingenieria que lo acompana: el autor publica un validador (`validate.py`) que rechaza binarios, subcomandos y flags inexistentes, y un harness (`LvW-harness`) que reintenta la generacion hasta obtener un comando valido y siempre pide confirmacion antes de ejecutar. El modelo, por si solo, no alcanza el 100% de comandos validos, de ahi la importancia del componente de validacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen3.5-2B, familia Qwen3.5) |
| Parametros totales | 2.274.069.824 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | bf16 (safetensors), Q8_0 GGUF (repositorio separado), base entrenado sobre 4-bit MLX/QLoRA |
| Idiomas soportados | en, nl |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (bf16), GGUF (Q8_0), adaptador LoRA en MLX |

## Arquitectura y entrenamiento

El modelo parte de Qwen3.5-2B, un transformer de 2.274 millones de parametros. El ajuste se realizo con QLoRA sobre una conversion a 4 bits del modelo base en formato MLX, y el adaptador LoRA resultante se fusiono posteriormente con los pesos dequantizados para producir el checkpoint completo en bf16 que se publica en el repositorio principal. El modelo conserva la torre de vision del base en los ficheros, pero esta no fue entrenada y `AutoModelForCausalLM` carga unicamente el modelo de texto.

El entrenamiento se realizo sobre el dataset `Lucasgitguy-co/cli-copilot-commands`, con una unica linea de instruccion fija: "Translate the request into one shell command. Output only the command." seguida de la peticion. La model card reporta dos versiones del ajuste: v1 con 2 epocas sobre los primeros datos y v2 con 1 y 2 epocas. El conjunto de test contiene 500 peticiones reservadas (21% en neerlandes) cuyas formulaciones y valores de slot nunca aparecen en entrenamiento. No se detalla el numero total de tokens de entrenamiento ni si hubo RLHF o DPO; la tarea es de generacion supervisada de comandos. El modelo debe usarse con el modo de razonamiento desactivado (etiquetas think desactivadas).

## Capacidades

- Generacion de comandos de shell a partir de peticiones en ingles o neerlandes, con salida de un unico comando.
- Cobertura de herramientas propias: skyhold, needle, container, textarea-cli y pakket.
- Cobertura de utilidades estandar: rclone, ffmpeg, git, tar, fd y rg.
- Generacion de pipelines encadenados (por ejemplo, `fd -e go | xargs rg -l 'context.Background'`).
- Manejo de peticiones con dry-run, flags de volumen, formato de compresion y checksums.
- Capacidad de rechazo implicito: el validador externo descarta comandos con flags inexistentes y el harness remuestrea.
- Soporte multilingue limitado a ingles y neerlandes.
- No soporta tool calling generico ni razonamiento multi-paso fuera del dominio de comandos; el modo thinking debe ir desactivado.

## Casos de uso

- Asistente de terminal integrado: el modelo recibe la peticion del usuario y devuelve un comando que el harness valida y muestra para confirmacion antes de ejecutarse. Adecuado por su alta tasa de binario correcto (96,8%) y subcomando correcto (95,4%).
- Automatizacion de copias de seguridad: peticiones como "back up ~/Photos to my skyhold vault" se traducen a `skyhold add ~/Photos && skyhold push`, integrable en scripts de respaldo programados.
- Sincronizacion con almacenamiento en la nube: traduccion de peticiones de sincronizacion a comandos rclone con `--dry-run` para previsualizar cambios antes de aplicar.
- Procesamiento de medios por lotes: generacion de comandos ffmpeg y needle para reproduccion, conversion o extraccion, con 96,0% de exactitud en la categoria ffmpeg del conjunto de test.
- Operaciones sobre repositorios git: generacion de comandos como `git log --oneline -n 5` a partir de peticiones en lenguaje natural, con 100% de binario y subcomando correctos en la categoria git.
- Busqueda y filtrado de ficheros: construccion de pipelines con fd y rg para localizar patrones en arboles de directorios, con 100% de binario correcto en la categoria fd.
- Empaquetado y compresion: generacion de comandos pakket o tar con formato, checksums y estructura de salida, sujeto a validacion para evitar flags inexistentes.

## Benchmarks y rendimiento

Resultados sobre 500 peticiones de test reservadas, decodificacion greedy, thinking desactivado, segun la model card:

| Modelo | Exact | Normalized | Right binary | Right subcommand | Valid flags | Valid after retries |
|---|---|---|---|---|---|---|
| Qwen3.5-2B sin fine-tune | 1,2% | 1,8% | 17,4% | 14,4% | 20,2% | 29,6% |
| v1 GGUF (2 epocas, primeros datos) | 82,0% | 82,4% | 96,4% | 95,2% | 97,6% | 98,6% |
| v2 tras 1 epoca, GGUF | 81,0% | 81,8% | 93,4% | 91,8% | 96,6% | 98,8% |
| v2 tras 2 epocas, adaptador MLX | 84,0% | 84,4% | 97,0% | 95,6% | 96,2% | 98,4% |
| v2 tras 2 epocas, Q8_0 GGUF (publicado) | 84,2% | 84,4% | 96,8% | 95,4% | 96,2% | 98,8% |

Desglose por idioma y herramienta del GGUF publicado:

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
| needle | 56 | 94,6% | 94,6% | 98,2% | 96,4% | 9... (dato truncado en la model card) | no disponible |

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: aproximadamente 4,5 GB solo para pesos, mas memoria para KV cache y activaciones; en la practica, entre 6 y 8 GB para contexto moderado.
- VRAM estimada en Q8_0 GGUF: aproximadamente 2,4 GB de pesos, con un consumo total tipico de 3 a 4 GB.
- GPU recomendadas: cualquier GPU consumer con 8 GB o mas (RTX 3060, 4060, 4070, 4090) es suficiente en Q8_0 o bf16; para despliegue en servidor, A100 o H100 no son necesarias dado el tamano.
- Cabe en GPU consumer: si, practicamente en todas las GPU modernas con 8 GB o mas.
- Opciones de despliegue: transformers (bf16 safetensors), llama.cpp u Ollama (GGUF Q8_0), MLX en Apple Silicon (adaptador y modelo base 4-bit).
- Latencia y throughput estimados: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| LvW-CLI-Copilot-2B | 2,27B | no disponible | NL2bash especializado en herramientas concretas | apache-2.0 | Hugging Face (safetensors, GGUF, LoRA MLX) |
| Qwen3.5-2B (base) | 2,27B | no disponible | Modelo generalista | no disponible en la informacion | Hugging Face |
| Modelos generalistas de ~2-3B para codigo | no disponible | no disponible | Generacion de codigo y shell generica | variable | variable |

No se dispone de datos de benchmarks comparativos con alternativas especializadas en generacion de comandos dentro de la informacion proporcionada.

## Limitaciones y advertencias

- El modelo puede generar comandos incorrectos; un comando erroneo puede borrar ficheros. Es obligatorio pasar cada respuesta por el validador (`python validate.py "<command>"`) y leer el comando antes de ejecutarlo.
- El modelo por si solo no alcanza el 100% de comandos validos (96,2% de flags validos en el GGUF publicado); el harness remuestrea hasta tres veces a temperatura 0,7 y conserva la primera respuesta valida, alcanzando el 98,8%.
- Rendimiento notablemente inferior en neerlandes (74,8% exact) frente a ingles (86,7% exact).
- La categoria negative (peticiones que no deberian producir comando) obtiene un 70,3% de exactitud.
- El modelo esta entrenado para una unica linea de instruccion fija; desviarse de ella degrada la calidad de salida.
- Debe usarse con el modo de razonamiento desactivado (etiquetas think desactivadas).
- La torre de vision del base permanece en los ficheros pero no fue entrenada; no debe esperarse capacidad de vision.
- El dominio esta acotado a las herramientas listadas; peticiones fuera de ese conjunto no estan cubiertas.
- Licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantias sobre la correccion de los comandos generados.
- Riesgo de alucinacion de flags o subcomandos inexistentes, mitigado por el validador externo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Lucasgitguy-co/LvW-CLI-Copilot-2B
- GGUF Q8_0: https://huggingface.co/Lucasgitguy-co/LvW-CLI-Copilot-2B-GGUF
- Dataset: https://huggingface.co/datasets/Lucasgitguy-co/cli-copilot-commands
- Repositorio de codigo, validador y constructor de datos: https://github.com/Gitguy268/cli-copilot
- Harness de validacion y reintentos: https://github.com/Gitguy268/LvW-harness
- Herramienta skyhold: https://github.com/Gitguy268/skyhold
- Herramienta needle: https://github.com/Gitguy268/needle
- Herramienta container: https://github.com/Gitguy268/container
- Herramienta textarea-cli: https://github.com/Gitguy268/textarea-cli
- Herramienta pakket: https://github.com/Gitguy268/pakket
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
