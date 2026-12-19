# infosave/Embryo-56M-cmf

## Resumen

Embryo-56M-cmf es un modelo de lenguaje de 55,9 millones de parametros desarrollado por infosave (Oleg Kirichenko) y entrenado desde cero en una unica GPU de portatil (Apple M4), sin reutilizar pesos de terceros. Utiliza una arquitectura propia denominada CMF (Cortiq Model Format), con mecanismos patentados de enrutamiento por resonancia, ejecucion unificada y atencion de memoria constante, y se distribuye en un formato de archivo propio (.cmf) ejecutado mediante el runtime cortiq (Rust).

El modelo combina una red neuronal pequena (55,9 M de parametros totales, 34,7 M activos por token) con un sistema de registros factuales embebidos en el mismo archivo: 4.265 plantas medicinales y 663 fichas sobre paises, elementos quimicos, ciencia, informatica, historia, libros y guias practicas. Las preguntas factuales se responden de forma literal desde esos registros, mientras que la red se encarga de conversacion breve y tareas simples; cuando la pregunta queda fuera de los registros, el modelo devuelve una negativa explicita en lugar de inventar.

Su relevancia radica en ser una prueba de concepto completa de una pila tecnologica propia (arquitectura, formato, router, runtime y entrenador) con un consumo de memoria constante independiente de la longitud de contexto (10,1 MB de estado por secuencia) y velocidades de decodificacion de 470 a 925 tokens por segundo segun hardware. Es un modelo experimental de primera version, orientado a investigacion sobre enrutamiento de conocimiento y ejecucion eficiente, no a produccion generalista.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Propietaria CMF (Cortiq Model Format): backbone compartido con mezcladores delta con compuerta (gated delta mixers), dos anclas acotadas y enrutamiento por resonancia a subespacios de registros y expertos FFN |
| Parametros totales | 55,9 M |
| Parametros activos | 34,7 M por token |
| Longitud de contexto | No disponible como cifra explicita; el estado por secuencia es constante (10,1 MB) a cualquier longitud, con pruebas de recuperacion hasta 1.800 tokens |
| Tipos de cuantizacion | q8_2f (pesos cuantizados incluidos en el archivo de 91 MB) |
| Idiomas soportados | Ingles (en) y ruso (ru) |
| Licencia | Apache 2.0 |
| Formato de pesos | .cmf (formato propietario Cortiq Model Format); no se distribuye en safetensors ni GGUF |

## Arquitectura y entrenamiento

La arquitectura es propietaria y no corresponde a un transformer estandar. Segun la model card, se apoya en tres mecanismos con solicitud de patente en EE. UU.: enrutamiento por resonancia (cada registro es un subespacio aislado de estados ocultos y la peticion se dirige al registro con menor error de reconstruccion, sin clasificador ni reglas de palabras clave; el mismo principio selecciona un experto FFN por token), ejecucion unificada (un unico contenedor con backbone compartido al que se anaden registros sin modificar un solo byte del backbone) y atencion de memoria constante (mezcladores delta con compuerta y dos anclas acotadas, sin KV cache que expulsar y con estado que no crece con el contexto).

El entrenamiento se realizo integramente en la GPU de un Apple M4 con kernels Metal propios: primero texto crudo y despues ajuste sobre respuestas (la model card se corta en ese punto, por lo que no se detalla el numero de tokens, la composicion del dataset ni si hubo RLHF o DPO). Los registros factuales se anaden al archivo sin reentrenar la red. El autor indica que se trata de la primera version experimental de un modelo construido enteramente con sus tecnologias (arquitectura, formato, router, runtime y entrenador) y que habra modelos mayores y mecanismos de entrenamiento en el futuro.

## Capacidades

- Generacion de texto breve en ingles y ruso, con respuestas cortas y gramaticalmente correctas pero debiles en calidad general.
- Respuesta factual literal desde registros embebidos: 4.265 plantas medicinales y 663 fichas sobre paises, elementos quimicos, ciencia, informatica, historia, libros y guias practicas (how-to).
- Negativa explicita ("I don't know") ante preguntas factuales fuera de los registros, en lugar de alucinar.
- Seguimiento de conversacion (follow-ups) mediante subespacios de resonancia propios: 900 de 1.200 aciertos en preguntas de seguimiento sobre plantas con formulaciones no vistas en el ajuste.
- Recuperacion de informacion en contexto largo (recall de una palabra clave en texto): 62 %, 70 %, 56 % y 47 % a distancias de 128, 512, 1.024 y 1.800 tokens respectivamente (K = 4).
- Servidor con API compatible con OpenAI (`cortiq serve`), con campo `x_cortiq_route` en la respuesta para identificar que registro respondio.
- No se documentan capacidades de vision, audio, tool calling, function calling ni razonamiento multi-paso.

## Casos de uso

- Consulta de fichas de plantas medicinales: el modelo responde de forma literal preguntas como "What is valerian used for?" desde el registro `herbs`, con 218 de 223 aciertos en preguntas retenidas, lo que lo hace adecuado para demos de recuperacion factual exacta sin generacion libre.
- Base de conocimiento offline de paises y elementos quimicos: responde con datos estructurados (capital, moneda, idioma oficial) desde el registro `countries`, util como ejemplo de sustitucion de RAG por registros embebidos en el propio archivo.
- Asistente de guias practicas (how-to): responde consejos concretos sobre sueno, rutinas o tareas cotidianas desde el registro `howto`, con la ventaja de que la respuesta es verbatim y auditable.
- Demostracion de negativa calibrada: en escenarios donde se requiere que el sistema admita desconocimiento (38 de 44 preguntas fuera de registros rechazadas), sirve como banco de pruebas para evaluar alucinacion en modelos pequenos.
- Investigacion sobre enrutamiento por resonancia: el campo `x_cortiq_route` permite instrumentar que subespacio o registro atiende cada peticion, util para estudiar routers sin clasificador.
- Despliegue en entornos con memoria limitada: con 10,1 MB de estado por secuencia independientemente del contexto y un archivo de 91 MB, es viable en portatiles y equipos de borde para tareas de chat breve o consulta de registros.
- Pruebas de inferencia de alto rendimiento en CPU/GPU modestas: 470 tok/s en CPU de Apple M4 y 612 tok/s en EPYC 7443P lo convierten en un banco de pruebas para runtimes en Rust y kernels Metal/CUDA propios.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. La model card incluye mediciones propias de calidad y velocidad:

| Metrica | Resultado |
|---|---|
| Preguntas sencillas sobre plantas con formulacion no vista en el ajuste | 155 de 180 |
| Hechos sobre plantas, preguntas retenidas | 218 de 223 |
| Seguimientos sobre una planta en lenguaje llano, formulacion no vista | 900 de 1.200 |
| Mensajes no relacionados tomados por seguimiento | 41 de 1.380 |
| Preguntas factuales fuera de registros rechazadas | 38 de 44 (6 respondidas por un registro) |
| Peticiones ordinarias rechazadas por error | 1 de 40 |
| Preguntas sobre entidades del mundo excluidas del ajuste | 367 de 445 |
| Prompts generales respondidos desde un registro | 86 de 1.444 (aproximadamente un quinto con tarjeta correcta pero fuera de pregunta) |
| Prompts generales rechazados | 243 de 1.444, casi todos preguntas factuales |
| Recall de palabra clave en texto (K = 4) a 128 / 512 / 1.024 / 1.800 tokens | 62 / 70 / 56 / 47 % |

| Velocidad de decodificacion | Valor |
|---|---|
| Apple M4 GPU | ~650 tok/s |
| Apple M4 CPU | ~470 tok/s |
| NVIDIA RTX 2000 Ada (host EPYC 7443P) | 925 / 612 tok/s |
| NVIDIA RTX A5000, CUDA (cortiq 0.8.96, `CMF_GPU=cuda CMF_EMBRYO_RESIDENT=1`) | 870-920 tok/s |
| Tras prompt de 2.000 tokens, M4 GPU / CPU | 535 / 379 tok/s |
| Tras prompt de 2.000 tokens, RTX 2000 Ada / EPYC | 796 / 405 tok/s |
| 3.000 tokens en una ejecucion en M4, GPU / CPU | 389 / 398 tok/s (la GPU se ralentiza tras unos segundos de trabajo continuo) |

## Requisitos de hardware

- VRAM estimada: el archivo completo ocupa 91 MB (pesos q8_2f mas registros), por lo que cabe en cualquier GPU consumer actual; el estado por secuencia es de 10,1 MB a cualquier longitud de contexto.
- GPU recomendadas: cualquier GPU con soporte CUDA o Metal; el autor ha medido en Apple M4 (GPU y CPU), NVIDIA RTX 2000 Ada y NVIDIA RTX A5000, ademas de CPU EPYC 7443P.
- Cabe holgadamente en GPU consumer (por ejemplo, RTX 4090) y en portatiles Apple Silicon; no requiere GPU dedicada para funcionar.
- Opciones de despliegue: runtime `cortiq` (Rust) mediante `cargo install cortiq-cli --features gpu` (requiere cortiq 0.8.53 o superior); `cortiq run` para CLI y `cortiq serve --port 8000` para API compatible con OpenAI. No hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI, ya que el formato .cmf es propietario.
- Latencia y throughput: 470-925 tok/s segun hardware; tras un prompt de 2.000 tokens baja a 379-796 tok/s; en ejecuciones largas (3.000 tokens) en M4 se estabiliza en torno a 389-398 tok/s.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Embryo-56M-cmf | 55,9 M (34,7 M activos) | Constante en memoria (pruebas hasta 1.800 tokens) | Red pequena + registros factuales embebidos, formato .cmf propio | Apache 2.0 | Hugging Face (repo 0,1 GB) |
| SmolLM-135M | 135 M | 2.048 tokens | Transformer denso estandar | Apache 2.0 | Hugging Face, GGUF, llama.cpp |
| Qwen2.5-0.5B | 494 M | 32.768 tokens | Transformer denso con RoPE | Apache 2.0 | Hugging Face, GGUF, vLLM, Ollama |
| TinyLlama-1.1B | 1,1 B | 2.048 tokens | Transformer denso | Apache 2.0 | Hugging Face, GGUF, llama.cpp |

La comparativa es orientativa: Embryo-56M no compite en conocimiento general con transformers densos de mayor tamano, sino en memoria constante, velocidad en hardware modesto y respuestas factuales auditables desde registros. No se dispone de benchmarks estandar comparables publicados para Embryo-56M.

## Limitaciones y advertencias

- La red neuronal es debil: la propia model card la describe como "short, grammatical, and weak"; las respuestas generativas (por ejemplo, historias) son de baja calidad.
- Solo cubre ingles y ruso; no hay soporte documentado de otros idiomas.
- El conocimiento factual esta limitado a los registros embebidos (plantas medicinales, paises, elementos quimicos, ciencia, informatica, historia, libros y how-to); fuera de ellos el modelo rechaza o responde de forma generica.
- Riesgo de falsos positivos de enrutamiento: 86 de 1.444 prompts generales fueron respondidos desde un registro, aproximadamente un quinto de ellos con una tarjeta correcta pero que no responde a la pregunta; 41 de 1.380 mensajes no relacionados se tomaron por seguimiento.
- El recall en contexto largo decae con la distancia (47 % a 1.800 tokens), por lo que no es adecuado para recuperacion fiable en ventanas muy extensas.
- El formato .cmf y el runtime cortiq son propietarios: no hay integracion con ecosistemas estandar (llama.cpp, vLLM, TGI, Ollama) y la portabilidad depende del proyecto cortiq.
- La licencia Apache 2.0 permite uso comercial, pero los mecanismos de enrutamiento, ejecucion unificada y atencion tienen solicitudes de patente en EE. UU. (19/452,440; 19/731,402; 19/738,763), lo que conviene revisar antes de un uso comercial.
- Es una primera version experimental; el autor anuncia modelos mayores y mecanismos de entrenamiento futuros, por lo que la API y el formato pueden cambiar.
- En ejecuciones largas en Apple M4 la GPU se ralentiza tras unos segundos de trabajo continuo (389 tok/s frente a 398 tok/s en CPU a 3.000 tokens).

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/infosave/Embryo-56M-cmf
- Space de pruebas y chat: https://huggingface.co/spaces/infosave/embryo-56m
- Repositorio del proyecto CMF: https://github.com/infosave2007/cmf
- Crate cortiq-core en crates.io: https://crates.io/crates/cortiq-core
- Perfil del autor en Hugging Face: https://huggingface.co/infosave
- Badge de descargas de todos los modelos: https://raw.githubusercontent.com/infosave2007/cmf/badges/model-downloads.json
