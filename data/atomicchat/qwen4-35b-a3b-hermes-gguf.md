# AtomicChat/Qwen4-35B-A3B-Hermes-GGUF

## Resumen

Qwen4-35B-A3B-Hermes-GGUF es una cuantizacion GGUF publicada por AtomicChat sobre el modelo base Qwen/Qwen4-35B-A3B, un modelo de tipo Mixture-of-Experts (MoE) con 35.000 millones de parametros totales y aproximadamente 3.000 millones activos por token, segun indica el propio nombre del identificador. La ficha corresponde a una distribucion lista para usar con llama.cpp que incorpora fusionado el adaptador Hermes de Atomic Chat en la base cuantizada AD-IQ4_XS, de modo que basta un unico fichero para ejecutar el modelo ajustado.

El modelo esta orientado a generacion de texto y tareas de codigo, con soporte de conversacion multi-turno y plantilla de chat incluida en los metadatos del GGUF. La relevancia practica de esta publicacion reside en que empaqueta un ajuste de refuerzo (etiquetado como reinforcement-learning y hermes-agent) dentro de un formato cuantizado de 35,5 GB, verificado por el autor en una NVIDIA A100 SXM4 de 40 GB con una ventana de contexto de 65.536 tokens.

La licencia es Apache 2.0, lo que permite uso comercial sin restricciones adicionales conocidas, y el repositorio incluye tambien el adaptador Hermes por separado en formato GGUF y PEFT para quien prefiera cargarlo sobre el modelo base original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (MoE), segun el identificador del modelo base |
| Parametros totales | 35B (35.000 millones, segun nombre del modelo base) |
| Parametros activos | 3B (aproximadamente, segun el sufijo A3B del nombre) |
| Longitud de contexto | 65.536 tokens (verificado por el autor en A100 SXM4 40 GB) |
| Tipos de cuantizacion | AD-IQ4_XS (base); proyecciones query y value de la capa 39 almacenadas en Q8_0 en la base y en F32 tras la fusion del adaptador; factores del adaptador en F16 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp); el adaptador tambien en PEFT safetensors |
| Tamano del repositorio | 35,5 GB |
| Fichero GGUF principal | 35.482.583.328 bytes (SHA-256: faf54e0648d0a6025ca4fc71497a515db81bbb8f887d30439bfdf24023a7e437) |
| Adaptador GGUF | 205.792 bytes |
| Adaptador PEFT | 410.152 bytes |
| Rank del adaptador | 8 (alpha 16, escala de ejecucion 1) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B emplea una arquitectura Mixture-of-Experts con 35.000 millones de parametros totales y unos 3.000 millones activos por token, lo que reduce el coste computacional por token frente a un modelo denso del mismo tamano. No se dispone en la informacion proporcionada de detalles sobre el numero de tokens de entrenamiento, la composicion del dataset ni el proceso de alineacion del modelo base.

Sobre ese base, AtomicChat aplica un adaptador Hermes entrenado mediante aprendizaje por refuerzo (tags reinforcement-learning, hermes-agent y harness-adapter). El adaptador tiene rank 8 con alpha 16 y se ha fusionado en las proyecciones query y value de la capa 39: la matriz base se decodifica, se le suma 2 x B x A de los factores F16 del adaptador y el resultado se almacena en F32 para evitar que una segunda cuantizacion Q8_0 elimine actualizaciones pequenas. Los otros 910 de los 912 tensores conservan tipo y bytes originales, y los metadatos del GGUF (tokenizador y plantilla de chat) son identicos a los del base. El autor advierte que cargar el adaptador externo sobre el GGUF fusionado aplicaria la actualizacion dos veces.

## Capacidades

- Generacion de texto conversacional con plantilla de chat incluida en el GGUF.
- Enfoque principal en tareas de codigo, segun la model card ("Qwen4 coding model").
- Razonamiento y resolucion de problemas aritmeticos basicos (el smoke test del autor verifica la respuesta a "What is 17 plus 25?" con decodificacion greedy).
- Soporte de conversaciones multi-turno con ventana de hasta 65.536 tokens.
- Compatibilidad con endpoints estilo OpenAI Chat Completions a traves de llama-server.
- Integracion con el ecosistema Atomic Chat y su adaptador Hermes para agentes.
- Capacidades multilingues: no disponible en la informacion proporcionada.
- Tool calling / function calling: no disponible de forma explicita en la informacion proporcionada.
- Vision, audio o modo thinking: no disponible.

## Casos de uso

- Asistencia a la programacion en local: el modelo puede ejecutarse con llama.cpp en una A100 de 40 GB con contexto de 65.536 tokens, lo que permite mantener en memoria ficheros de codigo extensos y conversaciones largas sobre un mismo repositorio sin truncar el contexto.
- Agentes de codigo con el adaptador Hermes: el ajuste de refuerzo esta disenado para un harness de agente; en las nueve ejecuciones pareadas del autor, el adaptador redujo un 9,8% los tokens generados de media y un 7,6% el tiempo de pared, lo que se traduce en menor coste por tarea en pipelines agenticos.
- Despliegue self-hosted con API compatible con OpenAI: el servidor llama-server expone /v1 y el alias qwen4-hermes, de modo que un cliente Chat Completions existente puede apuntar a localhost:1369 sin cambios de codigo.
- Generacion de codigo en pipelines de CI/CD: al ser un unico fichero GGUF con licencia Apache 2.0, puede versionarse por checksum SHA-256 y desplegarse en runners con GPU para tareas de revision o generacion de parches.
- Prototipado de asistentes conversacionales: la ventana de 65.536 tokens y la plantilla de chat integrada permiten construir chatbots multi-turno con historial extenso sin infraestructura adicional.
- Evaluacion comparativa de ajustes: el repositorio incluye el adaptador en GGUF y PEFT, lo que permite reproducir la comparacion base frente a base+LoRA con el mismo harness y medir el efecto del ajuste antes de adoptarlo en produccion.
- Uso en entornos con requisitos de soberania de datos: al ejecutarse integramente en local con llama.cpp, no requiere enviar prompts a servicios externos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. El autor solo reporta una evaluacion interna de nueve ejecuciones pareadas sobre tres tareas de desarrollo:

| Metrica | Base AD-IQ4_XS | Base + LoRA Hermes (escala 1) | Variacion |
|---|---|---|---|
| Sesiones superadas | 9/9 | 9/9 | sin cambio |
| Tokens generados (media) | referencia | -9,8% | mejora |
| Tiempo de pared (media) | referencia | -7,6% | mejora |

El orden de ejecucion fue siempre base primero en cada par. El GGUF fusionado solo paso una prueba de carga y generacion (smoke test), no la evaluacion pareada completa.

## Requisitos de hardware

- VRAM estimada para inferencia: el fichero GGUF principal ocupa 35,48 GB, por lo que se necesita al menos esa cantidad de memoria mas el espacio para la cache KV del contexto. Con 65.536 tokens de contexto y -ngl 99, el autor lo verifico en una A100 SXM4 de 40 GB.
- GPU recomendadas: NVIDIA A100 SXM4 40 GB (configuracion verificada por el autor, con CMAKE_CUDA_ARCHITECTURES=80). Por tamano de pesos, tambien encajaria en H100 80 GB, A100 80 GB o GPUs con 48 GB o mas, aunque no se han verificado en la informacion proporcionada.
- GPU de consumo: no cabe en RTX 4090 (24 GB) ni en tarjetas de 16 GB con la cuantizacion AD-IQ4_XS de 35,5 GB; haria falta una cuantizacion de menor precision no publicada en este repositorio o descarga parcial a CPU.
- Opciones de despliegue: llama.cpp con la revision concreta del commit c1ba741d4b2f9f4a05b3689f21ccfd74c59e3b06 (compatible con Qwen4), compilada con GGML_CUDA=ON; el servidor se lanza con llama-server -m ... --alias qwen4-hermes -c 65536 -np 1 --jinja -ngl 99. No se mencionan otras opciones como vLLM, Ollama o TGI en la informacion disponible.
- Latencia y throughput: no disponible. Solo se reporta una reduccion del 7,6% en tiempo de pared medio con el adaptador externo en las nueve ejecuciones pareadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Hermes-GGUF (este) | 35B totales / ~3B activos | 65.536 | Apache 2.0 | GGUF | Adaptador Hermes fusionado; verificado en A100 40 GB |
| Qwen/Qwen4-35B-A3B (base) | 35B totales / ~3B activos | no disponible | no disponible | safetensors | Modelo base sin adaptador; referencia de comparacion |
| Base AD-IQ4_XS + LoRA externo | 35B totales / ~3B activos | 65.536 | Apache 2.0 | GGUF + adaptador | Mismo modelo con adaptador cargado en tiempo de ejecucion; resultados pareados publicados |

No se dispone en la informacion proporcionada de datos de otros modelos comparables de la misma categoria (mismo tamano MoE o misma tarea) para ampliar la tabla.

## Limitaciones y advertencias

- Sesgos conocidos: no disponible en la informacion proporcionada.
- Riesgo de alucinacion: no se han publicado evaluaciones de fidelidad; el unico smoke test verifica una suma aritmetica simple.
- Idiomas soportados: no disponibles; no se puede garantizar el rendimiento en castellano ni en otros idiomas.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero se recomienda revisar las condiciones del modelo base Qwen4-35B-A3B, cuya licencia no se detalla en la informacion proporcionada.
- Doble aplicacion del adaptador: cargar el adaptador Hermes externo sobre el GGUF fusionado aplicaria la actualizacion dos veces; usar uno u otro.
- Diferencias de redondeo: el GGUF fusionado almacena una unica matriz por proyeccion, por lo que el redondeo y las secuencias generadas pueden diferir respecto al adaptador en tiempo de ejecucion; los resultados pareados se midieron con LoRA en runtime.
- Revision de llama.cpp obligatoria: el modelo requiere el commit c1ba741d4b2f9f4a05b3689f21ccfd74c59e3b06; versiones anteriores pueden no cargar la arquitectura Qwen4.
- Huella de memoria: 35,5 GB de pesos mas cache KV hacen inviable el despliegue en GPUs de consumo de 24 GB o menos con esta cuantizacion.
- Verificacion de integridad: el autor publica SHA-256 del GGUF; conviene comprobarlo antes de desplegar en produccion.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/AtomicChat/Qwen4-35B-A3B-Hermes-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B/tree/849378c8db0d4537b7c6731738147378729d8920
- Evaluacion pareada del adaptador: https://huggingface.co/AtomicChat/Qwen4-35B-A3B-Hermes-RL-Step-003/blob/9c79b025d08ef1a60f1dfca358bed12a3da63e8b/README.md
- Revision de llama.cpp compatible con Qwen4: https://github.com/ggml-org/llama.cpp/commit/c1ba741d4b2f9f4a05b3689f21ccfd74c59e3b06
- Repositorio llama.cpp: https://github.com/ggml-org/llama.cpp
- Atomic Chat: https://atomic.chat/
- Repositorio Atomic Chat en GitHub: https://github.com/AtomicBot-ai/Atomic-Chat
- Discord de Atomic Chat: https://discord.gg/8wGSsvmg4V
- Cuenta de X de Atomic Chat: https://x.com/atomic_chat_hq
