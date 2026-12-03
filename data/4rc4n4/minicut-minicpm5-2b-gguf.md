# 4rc4n4/minicut-minicpm5-2b-GGUF

## Resumen

minicut-minicpm5-2b-GGUF es un adaptador LoRA en formato GGUF para el modelo base openbmb/MiniCPM5-2B, desarrollado por el usuario 4rc4n4 como componente de inferencia del proyecto MiniCut, un editor de vídeo local que traduce instrucciones en lenguaje natural a llamadas de herramienta JSON sobre ffmpeg. No es un modelo conversacional: ha sido entrenado específicamente para responder al system prompt y a los turnos few-shot de MiniCut con exactamente una llamada JSON restringida por una gramática GBNF, entre las acciones trim, cut_out, concat, scale, speed, convert, extract_audio, mute y clarify.

El adaptador se distribuye como un fichero GGUF de 100.507.584 bytes que se carga sobre los pesos stock de MiniCPM5-2B en cuantización Q4_K_M (1.561.318.368 bytes), servido mediante llama-server con `--lora`. La relevancia de esta ficha es doble: por un lado documenta un caso de uso muy concreto de adaptación de un modelo pequeño a una tarea de tool calling con gramática restringida; por otro, sirve como referencia de cómo se publican y verifican adaptadores LoRA en GGUF con hashes SHA-256 y benchmarks reproducibles.

El modelo base MiniCPM5-2B pertenece a la familia MiniCPM de OpenBMB y, según la model card, piensa por defecto (thinking mode), lo que obliga a desactivar el modo razonamiento mediante `chat_template_kwargs: {"enable_thinking": false}` para que la respuesta contenga la llamada a herramienta. La licencia del adaptador es Apache 2.0 y el idioma declarado es inglés.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA sobre transformer MiniCPM5-2B (adaptador GGUF) |
| Parametros totales | 25.116.672 (dato de safetensors del adaptador); base MiniCPM5-2B de 2B |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 2048 tokens en la configuración de servicio (`-c 2048`) |
| Tipos de cuantizacion | GGUF LoRA (adaptador) sobre base Q4_K_M |
| Idiomas soportados | en |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (adaptador LoRA); base en GGUF Q4_K_M |
| Tamano del repo | 0.1 GB |
| Tamano del adaptador | 100.507.584 bytes |
| SHA-256 del adaptador | 15a3406774eb85b81efaf0e325e23d05d5f6c25df7b3a798497ca6efa51a25e9 |
| Version de llama.cpp medida | 01818e495 |
| Escala del adaptador | 1.0 |

## Arquitectura y entrenamiento

El adaptador es un LoRA entrenado sobre openbmb/MiniCPM5-2B y exportado como GGUF LoRA para llama.cpp. Se aplica en tiempo de servicio sobre los pesos stock Q4_K_M del modelo base, de modo que la inferencia combina el transformer de 2B con la modificación de bajo rango. La model card no detalla la composición del dataset de entrenamiento, el número de tokens ni si hubo RLHF o DPO; únicamente indica que se entrenó la receta con tres semillas (1, 2 y 3) y que la semilla 1 fue la seleccionada según una regla predeclarada (la más baja si las tres superaban la puerta de desarrollo), no por mejor puntuación.

La innovación técnica principal no está en la arquitectura sino en el pipeline de decodificación restringida: cada petición incluye el system prompt de MiniCut, 8 turnos few-shot, una gramática GBNF que limita la salida a una única llamada JSON válida, temperatura 0 y `max_tokens` 256. El modo thinking del modelo base debe permanecer desactivado, ya que de lo contrario la respuesta no contiene tool call. El adaptador se sirve con `llama-server -m MiniCPM5-2B-Q4_K_M.gguf --lora minicut-v1-minicpm5-2b-lora.gguf --jinja -c 2048 -np 1 -ngl all`.

## Capacidades

- Generación de una única llamada JSON de herramienta entre nueve acciones: trim, cut_out, concat, scale, speed, convert, extract_audio, mute y clarify.
- Tool calling restringido por gramática GBNF, con salida estructurada garantizada por el sampler.
- Petición de aclaración (clarify) cuando la instrucción es ambigua, con campos específicos esperados.
- Comprensión de instrucciones en inglés en lenguaje natural sobre edición de vídeo (recortar, eliminar tramos, concatenar, escalar, cambiar velocidad, convertir formato, extraer audio, silenciar).
- Manejo de parámetros de tiempo en segundos y de orden de ficheros en concatenaciones.
- No es un modelo conversacional ni de propósito general: no se debe usar como chat.
- Capacidades multilingües: solo inglés declarado.
- No dispone de visión, audio ni otras modalidades según la información disponible.

## Casos de uso

- Edición de vídeo local por lenguaje natural: el usuario escribe "keep only 5 to 12 seconds of clip.mp4" y el adaptador emite la llamada trim con los segundos correctos, que MiniCut valida con ffprobe y ejecuta con ffmpeg sin shell.
- Eliminación de tramos concretos: instrucciones como "remove 5 to 12 seconds from clip.mp4" se traducen a cut_out, con verificación posterior del fichero resultante.
- Aceleración o ralentización de clips: "make clip.mp4 twice as fast" se convierte en una llamada speed con el factor adecuado.
- Concatenación ordenada de ficheros: el adaptador resuelve el orden de los ficheros distintos en una llamada concat, un caso en el que la suite de release obtuvo 6/6.
- Conversión de formato y extracción de audio: llamadas convert y extract_audio para generar nuevos ficheros sin modificar los originales.
- Gestión de ambigüedad: ante peticiones incompletas como "trim clip.mp4", el adaptador emite clarify con los campos esperados y MiniCut devuelve código de salida 3 para preguntar al usuario.
- Automatización por lotes de ediciones repetitivas: al ser un modelo de 2B en Q4_K_M con latencia mediana de 0,27 s por llamada, puede procesar muchas instrucciones en una máquina con una sola GPU consumer.
- Integración en pipelines de preprocesado de vídeo: al ejecutarse sobre llama-server local y con salida JSON restringida, encaja en scripts que necesitan una capa de interpretación de lenguaje natural antes de invocar ffmpeg.

## Benchmarks y rendimiento

La model card publica dos suites comparando el adaptador con el modelo base stock, con el mismo GGUF, servidor, prompt, gramática y decodificación, sobre una RTX 3090.

Release benchmark (38 casos fijados, congelados antes de seleccionar el adaptador, ejecutados una vez):

| Categoria | Adaptador | Stock |
|---|---:|---:|
| Keep vs remove | 13/16 | 11/16 |
| Ambiguous (should ask) | 7/8 | 1/8 |
| Concat order (distinct files) | 6/6 | 5/6 |
| Other tools | 8/8 | 8/8 |
| **Total** | **34/38** | **25/38** |

El adaptador superó 9 casos que el stock falló y el stock no superó ninguno que el adaptador fallara; test de signos bilateral exacto con p ≈ 0,004. Los ficheros fuente quedaron byte-idénticos tras los 76 intentos. Los controles de la suite pasan: 38/38 resultados esperados; 30/30 ediciones erróneas pero ejecutables, 30/30 aclaraciones innecesarias y 8/8 ediciones adivinadas fallan la calificación.

Development suite (200 peticiones en cuatro splits de 50, iteradas durante el proyecto):

| Split | Adaptador | Stock |
|---|---:|---:|
| Seen | 48/50 | 43/50 |
| Unseen combo | 47/50 | 39/50 |
| Unseen fixture | 49/50 | 44/50 |
| Unseen paraphrase | 45/50 | 41/50 |
| **Total** | **189/200** | **167/200** |

Keep vs remove en desarrollo: 60/64 frente a 52/64, con 26 ganancias pareadas, 4 regresiones y ninguna nueva inversión keep/remove. Aclaraciones innecesarias: 1 frente a 12 del stock. Latencia mediana por llamada: 0,27 s.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo base Q4_K_M ocupa 1.561.318.368 bytes (≈1,46 GiB) más el adaptador de 100.507.584 bytes (≈96 MiB); con overhead de contexto de 2048 tokens y KV cache, cabe holgadamente en GPUs consumer de 8 GB o más.
- GPU recomendadas: RTX 3090 (usada para todas las mediciones), así como RTX 4090, A100 o H100; cualquier GPU con al menos 4-6 GB libres debería bastar.
- Cabe en GPU consumer: sí, en RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070, RTX 4080, RTX 4090 y similares.
- Opciones de despliegue: llama.cpp mediante `llama-server` con `--lora` y `--jinja` (configuración medida); el proyecto MiniCut ofrece `minicut serve` con GPU por defecto y `minicut setup --cpu` para CPU. No se documenta soporte para vLLM, TGI u Ollama en la información disponible.
- Latencia y throughput: latencia mediana de 0,27 s por llamada al modelo en la RTX 3090 con la configuración indicada; no se publica throughput agregado.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| minicut-minicpm5-2b-GGUF (este) | 25,1 M en adaptador sobre base 2B | 2048 en servicio | LoRA para tool calling JSON restringido por GBNF en edición de vídeo | apache-2.0 | Hugging Face (GGUF) |
| openbmb/MiniCPM5-2B (stock) | 2B | no disponible | Modelo base generalista con thinking mode | no disponible en la información | Hugging Face |
| openbmb/MiniCPM5-2B-GGUF (stock Q4_K_M) | 2B | no disponible | Pesos base cuantizados para llama.cpp | no disponible en la información | Hugging Face |

No se dispone de datos de benchmarks de otros adaptadores LoRA comparables en la información proporcionada.

## Limitaciones y advertencias

- No es un modelo de chat: solo debe usarse a través de MiniCut con su system prompt, few-shot, gramática GBNF y pipeline de verificación.
- El modo thinking del modelo base debe permanecer desactivado; si se activa, la respuesta no contiene tool call.
- Inestabilidad entre semillas: la receta se entrenó con tres semillas y dio 189, 188 y 178 en desarrollo; la semilla más débil sobre-preguntaba en peticiones simples (18 aclaraciones innecesarias). Solo la semilla 1 ejecutó el release benchmark.
- Fallo documentado en release: "take 4 to 11 seconds out of interview.mp4" mantuvo 4-11 s en lugar de eliminarlo, generando un fichero incorrecto que reportó `done`.
- Dos peticiones keep/remove se respondieron con una pregunta en lugar de una edición ("save the stretch between 2.5 and 7 seconds … and lose the rest", "I don't want seconds 1 to 5"), y "make interview.mp4 a little shorter" preguntó pero no con los campos esperados.
- La verificación de MiniCut prueba que el fichero coincide con el plan, no que el modelo haya entendido al usuario; hay que leer la línea `done:` que imprime cada edición.
- Idioma limitado a inglés; no se declaran capacidades multilingües.
- Contexto de servicio limitado a 2048 tokens, suficiente para el prompt y los 8 turnos few-shot de MiniCut pero no para conversaciones largas.
- Riesgo de alucinación en los parámetros de tiempo o de fichero: la gramática garantiza JSON válido, no semánticamente correcto.
- Licencia Apache 2.0 permite uso comercial, pero el modelo base MiniCPM5-2B tiene su propia licencia que debe verificarse por separado (no disponible en la información).
- El adaptador depende de los bytes exactos del GGUF base de openbmb (hash ec2d5801640099e97d8d7e8003ad4d81f336e757811f03a26173dddf386602fd); MiniCut rechaza cualquier fichero cuyo hash difiera.

## Enlaces

- Repositorio Hugging Face del adaptador: https://huggingface.co/4rc4n4/minicut-minicpm5-2b-GGUF
- Modelo base: https://huggingface.co/openbmb/MiniCPM5-2B
- GGUF del modelo base: https://huggingface.co/openbmb/MiniCPM5-2B-GGUF
- Repositorio del proyecto MiniCut: https://github.com/4-R-C-4-N-4/minicut
- llama.cpp: https://github.com/ggml-org/llama.cpp
