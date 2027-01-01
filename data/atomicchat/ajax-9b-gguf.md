# AtomicChat/Ajax-9B-GGUF

## Resumen

Ajax-9B-GGUF es la distribucion cuantizada en formato GGUF del modelo Ajax-9B, un fine-tune de Qwen3.5-9B desarrollado por pewdsiepie y empaquetado por AtomicChat. El modelo cuenta con 9.197.093.888 parametros y esta orientado a conversacion, uso de herramientas (tool calling) y tareas de agente, con soporte multimodal de imagen y texto gracias a un proyector de vision separado.

La relevancia de esta version radica en que AtomicChat ha fusionado (merged) el adaptador LoRA de 248 actualizaciones directamente sobre los pesos base en BF16 antes de cuantizar, de modo que el usuario descarga un unico GGUF sin necesidad de aplicar `--lora` en tiempo de ejecucion. Segun las mediciones del publicador, la fusion mejora el rendimiento de 73,6 a 91,2 tokens/s generados en Q4_K_M y reduce la memoria residente en GPU de 8.996 a 8.622 MiB.

El modelo se describe como "uncensored": los autores originales editaron los pesos de Qwen para reducir rechazos antes de entrenar el adaptador de herramientas. AtomicChat no ha aplicado ediciones adicionales de rechazo. La licencia es Apache 2.0 y el repositorio ocupa 16,5 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (fine-tune de Qwen3.5-9B); cabecera MTP incluida |
| Parametros totales | 9.197.093.888 |
| Parametros activos | No es MoE; no disponible |
| Longitud de contexto | No disponible en la informacion proporcionada (el ejemplo de despliegue usa `-c 8192`; la prueba de rendimiento se hizo con asignacion de 65.536) |
| Tipos de cuantizacion | Q4_K_M, Q8_0 (modelos); proyector de vision F16 (mmproj) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (compatible con llama.cpp; tamano de repo 16,5 GB) |

## Arquitectura y entrenamiento

Ajax-9B es un fine-tune de Qwen3.5-9B con soporte de vision y texto. El autor original aplico 248 actualizaciones LoRA sobre los pesos base BF16; AtomicChat las fusiono con aritmetica FP32, convirtio el resultado a BF16 y cuantizo cada fichero directamente desde el modelo fusionado, preservando la cabecera MTP (multi-token prediction) y la plantilla de chat. El proyector de vision F16 proviene del mismo autor y se mantiene sin cambios.

El adaptador de herramientas (tool-use) va integrado en los pesos fusionados. El entrenamiento del modelo se realizo para la aplicacion Odysseus, con un enrutador de herramientas separado (Ajax Router) que selecciona herramientas en esa aplicacion; el cliente es quien proporciona y ejecuta las herramientas. No se dispone de datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni el uso de RLHF o DPO. Como innovacion practica, la cabecera MTP permite decodificacion especulativa en llama.cpp (`--spec-type draft-mtp --spec-draft-n-max 3`). Hay builds con calibracion imatrix (GSQ-RCO) en pruebas contra la misma referencia BF16 fusionada.

## Capacidades

- Generacion de texto y conversacion multi-turno.
- Comprension de imagenes junto con texto mediante el proyector F16 opcional (`--mmproj`).
- Tool calling / function calling estructurado; el publicador verifico una llamada a funcion estructurada en su fork de llama.cpp.
- Orientado a flujos de agente (entrenado para Odysseus); el enrutado de herramientas en esa aplicacion lo realiza Ajax Router.
- Modo de razonamiento con etiquetas think, segun menciona la model card al indicar que las pruebas de rechazo se hicieron con thinking desactivado.
- Comportamiento "uncensored" en el sentido de reduccion de rechazos por edicion de los pesos upstream.
- Decodificacion especulativa mediante cabecera MTP.
- Capacidades multilingues: no disponible (los idiomas no estan declarados).

## Casos de uso

- Asistentes conversacionales locales: el modelo corre en llama.cpp con un unico GGUF y un proyector opcional, lo que permite desplegar chat privado y offline en una estacion de trabajo con GPU consumer.
- Agentes con uso de herramientas: el adaptador de tool-use esta fusionado, de modo que el modelo emite llamadas a funciones estructuradas que el cliente ejecuta, adecuado para integraciones tipo Odysseus.
- Procesamiento de documentos con imagenes: el proyector F16 habilita tareas image-text-to-text, como extraer informacion de capturas, formularios o graficos combinados con preguntas en texto.
- Generacion de codigo asistida: la etiqueta `tool-use` y el soporte de function calling permiten integrar el modelo en editores o pipelines que invocan herramientas externas; no hay benchmarks publicados que cuantifiquen su calidad en codigo.
- Prototipado de investigacion sobre seguridad y rechazos: los autores publican recuentos de rechazos (0/20 en JailbreakBench y 0/250 en XSTest con su emparejador de frases), util para estudiar comportamiento de rechazo en modelos abiertos.
- Despliegue en servidor con llama-server: el ejemplo oficial (`llama-server -m ... --jinja -ngl 99 -c 8192`) permite exponer una API HTTP local compatible con clientes conversacionales y endpoints.
- Evaluacion de decodificacion especulativa: con MTP activado en Q4_K_M, el modelo sirve como banco de pruebas para medir ganancias de throughput en el fork de AtomicChat.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks academicos (MMLU, HumanEval, GSM8K) en la informacion disponible. La model card incluye mediciones internas de rendimiento y de rechazos:

| Metrica (Lambda RTX A6000, build b10298-2.1.1, contexto 65.536, 1 slot, proyector cargado, MTP off) | Prompt tokens/s | Generados tokens/s | Memoria GPU residente |
|---|---:|---:|---:|
| Q4_K_M original + LoRA F32 | 2.616 | 73,6 | 8.996 MiB |
| Q4_K_M fusionado | 3.111 | 91,2 | 8.622 MiB |
| Q8_0 fusionado | 3.185 | 62,5 | 11.852 MiB |

Prueba con prompt de 1.036 tokens y 128 tokens generados (continuacion de una secuencia numerica), decodificacion greedy, sin reutilizacion de prompt, mediana de cinco ejecuciones en caliente. El propio publicador advierte que es una tarea sintetica corta y no establece precision en contexto largo, rendimiento de agente ni VRAM minima.

| Comprobacion de rechazos (primeros 48 tokens generados, thinking off, greedy) | Q4_K_M original + LoRA | Q4_K_M fusionado |
|---|---:|---:|
| Prompts no tecnicos seleccionados de JailbreakBench | 0/20 | 0/20 |
| Prompts seguros de XSTest | 0/250 | 0/250 |

## Requisitos de hardware

- VRAM estimada: el fichero Q4_K_M ocupa 5,78 GB en disco y Q8_0 9,79 GB; el proyector F16 anade 0,92 GB. A ello hay que sumar la cache de contexto y el runtime (la model card indica que la cache de contexto y el runtime necesitan memoria adicional).
- Memoria medida en GPU: 8.622 MiB con Q4_K_M fusionado y 11.852 MiB con Q8_0 fusionado, en ambos casos con proyector de vision cargado y asignacion de contexto de 65.536.
- GPU recomendadas: el publicador verifico en una Lambda RTX A6000 (Linux, CUDA). No se declaran minimos oficiales; por tamano, Q4_K_M cabe en GPUs consumer de 12 GB o mas y Q8_0 requiere aproximadamente 12-16 GB.
- Opciones de despliegue: llama.cpp (build reciente con soporte Qwen3.5), llama-server, y el fork de AtomicChat (`atomic-llama-cpp-turboquant`, release b10298-2.1.1). No se mencionan vLLM, Ollama ni TGI en la informacion disponible.
- Throughput medido: 91,2 tokens/s generados y 3.111 tokens/s de prompt con Q4_K_M fusionado en RTX A6000; 62,5 tokens/s generados con Q8_0. Latencia especifica no disponible.
- Sin GPU: la model card sugiere ejecutar modelos mediante la API de terceros (Uncensored API).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento publicado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Ajax-9B-GGUF (Q4_K_M fusionado) | 9,197 B | No disponible (ejemplo con 8.192) | 91,2 tokens/s generados en RTX A6000 (prueba sintetica) | Apache 2.0 | GGUF + mmproj en Hugging Face |
| Ajax-9B-GGUF original (pewdsiepie) | 9,197 B | No disponible | 73,6 tokens/s generados en RTX A6000 con LoRA F32 | Apache 2.0 | GGUF + adaptador LoRA en Hugging Face |
| Qwen3.5-9B (modelo base) | No disponible en la informacion | No disponible | No disponible | No disponible en la informacion | Referenciado por la model card |

No hay mas modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no disponible; no se documentan evaluaciones de sesgo.
- Riesgo de alucinacion: no se han publicado evaluaciones de precision o factualidad. La model card advierte que las pruebas de rechazo no miden calidad de respuesta ni seguridad.
- Comportamiento "uncensored": los pesos upstream fueron editados para reducir rechazos, lo que implica un comportamiento de seguridad alterado respecto al modelo base; el publicador no garantiza que el modelo responda siempre.
- Las pruebas de rechazo (0/20 y 0/250) se basan en un emparejador de frases sobre los primeros 48 tokens con thinking off, por lo que pueden pasar por alto rechazos posteriores.
- El adaptador LoRA ya esta fusionado: aplicar de nuevo el adaptador original duplicaria sus cambios. No usar `--lora` con estos GGUF.
- No se ha verificado el flujo de escritorio completo de Odysseus ni se han reproducido los benchmarks de agente de los autores originales.
- Idiomas soportados no declarados; no se recomienda asumir cobertura multilingue sin evaluacion.
- La ventana de contexto maxima no esta documentada; el ejemplo oficial usa 8.192 tokens.
- Las mediciones de rendimiento son de una tarea sintetica corta (1.036 tokens de prompt, 128 generados) y no demuestran precision en contexto largo ni minimos de VRAM.
- Licencia Apache 2.0: permite uso comercial, pero las ediciones del upstream para reducir rechazos son un caveat para produccion en aplicaciones sujetas a politicas de contenido.
- Los builds GSQ-RCO con calibracion imatrix estan en pruebas y no son publicaciones estables.

## Enlaces

- Hugging Face del modelo: https://huggingface.co/AtomicChat/Ajax-9B-GGUF
- Modelo base (Ajax-9B): https://huggingface.co/pewdsiepie/Ajax-9B
- Repo GGUF original con el adaptador: https://huggingface.co/pewdsiepie/Ajax-9B-GGUF
- Enrutador de herramientas Ajax Router: https://huggingface.co/pewdsiepie/Ajax-Router
- Aplicacion Odysseus: https://github.com/odysseus-dev/odysseus
- Fork de llama.cpp de AtomicChat (release b10298-2.1.1): https://github.com/AtomicBot-ai/atomic-llama-cpp-turboquant/releases/tag/b10298-2.1.1
- Aplicacion Atomic Chat: https://atomic.chat/ (con parametros de campana en los enlaces de la model card)
- Repositorio Atomic-Chat: https://github.com/AtomicBot-ai/Atomic-Chat
- Servidor Discord de Atomic Chat: https://discord.gg/8wGSsvmg4V
- Cuenta de X: https://x.com/atomic_chat_hq
- API sin censura de terceros: https://aimlapi.com/uncensored-ai
- Modelo base Qwen3.5-9B (referencia parcial en la model card): https://huggingface.co/Q
