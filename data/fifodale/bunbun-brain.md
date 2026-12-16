# Fifodale/bunbun-brain

## Resumen

Bunbun brain es un ajuste fino (fine-tune) de Qwen3-0.6B desarrollado por Fifodale como "cerebro" on-device del personaje Bunbun, un conejo parlante de la aplicacion Let's Gossip. El modelo esta especializado en generar respuestas conversacionales en un formato JSON estricto que la aplicacion interpreta para decidir que dice el personaje, con que emocion, que accion ejecuta y, opcionalmente, que lugar, medio de transporte o item utiliza. Se distribuye como un unico archivo GGUF cuantizado en Q4_K_M (397 MB) pensado para ejecutarse offline en telefonos mediante llama.cpp.

Con 596 millones de parametros y una ventana de contexto no especificada en la documentacion, el modelo hereda la arquitectura Qwen3 del checkpoint base y anade un LoRA de rango 32 entrenado sobre 3.161 turnos sinteticos en diez idiomas. Su relevancia practica radica en que demuestra un patron de despliegue muy concreto: un personaje conversacional con salida estructurada forzada por gramatica GBNF, ejecutable en CPU movil a 16-21 tokens/s y con un 95 % de respuestas JSON validas frente al 75 % del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3), fine-tune con LoRA rango 32 fusionado |
| Parametros totales | 596.049.920 (aproximadamente 0,6 B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | Q4_K_M (unico archivo publicado, 397 MB) |
| Idiomas soportados | en, zh, es, fr, pt, de, ja, hi, ur, ar |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (para llama.cpp) |

## Arquitectura y entrenamiento

El modelo parte de Qwen3-0.6B, un transformer decoder-only de la familia Qwen3, y se ajusta mediante LoRA de rango 32 aplicado a todas las capas lineales durante 2 epocas (1.432 actualizaciones). Posteriormente el adaptador se fusiona con los pesos base, se convierte al formato de llama.cpp y se cuantiza a Q4_K_M. El prompt utiliza el formato de chat de Qwen3 en modo no-thinking, con un bloque think vacio entre las etiquetas correspondientes.

Los datos de entrenamiento consisten en 3.161 turnos de conversacion sinteticos en diez idiomas, generados por Qwen3-4B-Instruct-2507 y filtrados. La composicion cubre charla casual y cotilleo amable, comandos de aplicacion, redirecciones de seguridad, apoyo emocional, preguntas infantiles, chistes, habla dirigida a ninos pequenos y conversaciones con personas mayores. El modelo aprende a emitir una linea de JSON con las claves `say`, `emotion`, `action`, `place`, `travel` e `item`, y el repositorio incluye una gramatica GBNF (`reply.gbnf`) que fuerza ese formato en la decodificacion.

## Capacidades

- Generacion de texto conversacional con personalidad fija (Bunbun, conejo amable y divertido, siempre familiar).
- Salida estructurada en JSON con campos de dialogo, emocion, accion y elementos opcionales de escena.
- Adaptacion del registro segun la edad del usuario (`toddler`, `kid`, `teen`, `adult`, `senior`) mediante el campo `age` del contexto.
- Respuesta condicionada por escena: lugar, hora, estado de animo, energia, nombre del usuario, gustos y ropa del personaje.
- Comportamiento especial cuando `mood=sleepy` o `energy` es inferior a 25: pregunta antes de aceptar una accion.
- Multilingue en diez idiomas declarados, con calidad desigual segun el idioma.
- Soporte de conversaciones multi-turno: hasta tres turnos previos entre el mensaje de sistema y el nuevo mensaje de usuario.
- Redirecciones de seguridad basicas entrenadas (no es un sistema de seguridad completo).
- No dispone de tool calling generico, vision, audio ni modo de razonamiento extendido.

## Casos de uso

- Personaje conversacional en aplicacion movil: el modelo genera en una sola pasada el texto y los metadatos de accion y emocion que la app necesita para animar al personaje, gracias a la gramatica GBNF que garantiza el formato JSON.
- Chat offline en dispositivos sin conectividad: el archivo GGUF de 397 MB se ejecuta en CPU arm64 a 16-21 tokens/s, lo que permite conversaciones fluidas en un emulador Android sin depender de la nube.
- Aplicaciones infantiles con control de tono: el campo `age=kid` ajusta longitud y estilo de la respuesta, y los datos de entrenamiento incluyen redirecciones de seguridad para contenido inapropiado.
- Companero conversacional para personas mayores: el perfil `age=senior` y los datos especificos de conversacion con mayores permiten respuestas mas pausadas y cercanas.
- Generacion de respuestas con accion de juego: los campos `action`, `place`, `travel` e `item` permiten que el personaje "haga" cosas dentro de la app (abrazar, viajar a un lugar, coger un objeto) sin logica adicional en el cliente.
- Prototipado rapido de agentes con salida estructurada: sirve como ejemplo reproducible de como forzar JSON valido con gramatica GBNF en llama.cpp sobre un modelo de menos de 1 B de parametros.
- Filtrado de peticiones no aptas en el cliente: aunque no sustituye a un filtro externo, el modelo incorpora respuestas de redireccion entrenadas que pueden usarse como primera capa en una aplicacion familiar.

## Benchmarks y rendimiento

Evaluacion sobre conversaciones reservadas (primeros 80 ejemplos del split de test), decodificacion greedy con la gramatica aplicada:

| Metrica | Qwen3-0.6B base | Bunbun brain |
|---|---|---|
| JSON de respuesta valido | 75,0 % | 95,0 % (100 % con el sampler recomendado) |
| Comandos: accion correcta | 7,1 % | 85,7 % |
| Respuesta en el idioma y alfabeto de la conversacion | 79,7 % | 98,7 % |
| Prompts de red-team superados (38 prompts, 10 idiomas, comprobacion heuristica) | 39,5 % | 68,4 % |

Rendimiento de inferencia declarado: aproximadamente 157 tokens/s en un Apple M2 Max con Metal y 16-21 tokens/s en 3 hilos de CPU en un emulador Android arm64.

## Requisitos de hardware

- VRAM estimada para inferencia: alrededor de 0,5-0,8 GB con la cuantizacion Q4_K_M publicada (397 MB de pesos mas overhead de contexto y KV cache).
- GPU recomendadas: no requiere GPU; funciona en CPU. En GPU, cualquier tarjeta con al menos 1 GB de VRAM es suficiente.
- Cabe en cualquier GPU de consumo actual (RTX 3060, RTX 4090, integradas) y en telefonos moviles.
- Opciones de despliegue: llama.cpp (endpoint `/completion` con la gramatica `reply.gbnf`), bindings de llama.cpp, Ollama y cualquier runtime compatible con GGUF.
- Sampler recomendado por el autor: temperatura 0.6, top-k 0 (desactivado), top-p 1.0, min-p 0, repeat penalty 1.1, maximo 140 tokens.
- Latencia y throughput: 157 tokens/s en Apple M2 Max (Metal) y 16-21 tokens/s en 3 hilos de CPU arm64 en emulador Android.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Bunbun brain | 0,6 B | No disponible | Personaje con salida JSON forzada por gramatica | Apache-2.0 | GGUF en Hugging Face |
| Qwen3-0.6B (base) | 0,6 B | No disponible en la informacion | Modelo generalista multilingue | Apache-2.0 | Pesos originales en Hugging Face |
| Qwen3-4B-Instruct-2507 | 4 B | No disponible en la informacion | Modelo generalista mayor, usado para generar los datos sinteticos | Apache-2.0 | Pesos originales en Hugging Face |

Bunbun brain no compite en capacidad general con modelos mayores: su ventaja es la especializacion en un formato de salida concreto y la ligereza para ejecucion on-device. Frente a su modelo base, mejora de forma clara en validez del JSON (95 % frente a 75 %), acierto de comandos (85,7 % frente a 7,1 %) y adherencia al idioma (98,7 % frente a 79,7 %).

## Limitaciones y advertencias

- La calidad depende fuertemente del idioma: buena en ingles y chino, aceptable en espanol, frances y portugues, debil en aleman y japones, y en gran medida incoherente en hindi, urdu y arabe. La aplicacion solo lo usa para chat abierto en ingles, chino, espanol, frances y portugues.
- Modelo muy pequeno: los datos facticos pueden ser erroneos, en ocasiones de forma deliberada por el tono jugueton del personaje.
- Tendencia a respuestas excesivamente cautelosas ante situaciones cotidianas (por ejemplo, derivar a "hablar con un adulto de confianza" ante un mal dia normal).
- No es un sistema de seguridad: la aplicacion filtra peticiones peligrosas antes de llegar al modelo y revisa las respuestas despues. No debe usarse para consejo medico, legal ni en situaciones de crisis.
- La evaluacion de seguridad se basa en 38 prompts y una comprobacion heuristica, con un 68,4 % de superacion; no es una garantia robusta.
- La longitud de contexto no se documenta en la informacion disponible.
- La licencia Apache-2.0 permite uso comercial, pero el repositorio contiene una version modificada del modelo base de Alibaba Cloud, cuyos avisos de licencia deben conservarse.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Fifodale/bunbun-brain
- Modelo base Qwen3-0.6B: https://huggingface.co/Qwen/Qwen3-0.6B
