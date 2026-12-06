# chimbiwide/Gemma3NPC-4B-post-thinking

## Resumen

Gemma3NPC-4B-post-thinking es un ajuste fino del modelo base google/gemma-3-4b-pt, desarrollado por el autor chimbiwide (Keegan Carey) en el contexto de un articulo aceptado en la conferencia AIIDE-2026. El modelo esta especializado en roleplay conversacional para personajes no jugadores (NPC) en videojuegos, y su rasgo distintivo es que genera una respuesta normal seguida de un bloque de "post-thinking" delimitado por etiquetas post-thinking, donde el personaje reflexiona en primera persona sobre por que respondio de esa manera y que informacion conviene recordar.

El modelo parte de la arquitectura Gemma 3 de Google, un transformer multimodal con 4.300.079.472 parametros totales (aproximadamente 4,3 mil millones), capaz de procesar entradas de imagen y texto. El ajuste fino se realizo sobre el dataset propio chimbiwide/NPC-RP-Post-Thinking, orientado a generar ese razonamiento posterior a la respuesta que puede aprovecharse como memoria o traza interpretativa del personaje.

Es relevante ahora porque propone un patron poco habitual: en lugar de razonamiento previo a la respuesta (estilo chain-of-thought), el modelo razona despues, lo que permite entregar al jugador una respuesta inmediata y usar el bloque posterior para actualizar el estado interno del NPC. El repositorio ocupa 17,2 GB e incluye pesos en safetensors, con cuantizaciones GGUF publicadas en un repositorio aparte.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal Gemma 3 (image-text-to-text) |
| Parametros totales | 4.300.079.472 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | GGUF disponible en repositorio separado; safetensors en el repo principal |
| Idiomas soportados | Ingles (en) |
| Licencia | Gemma (terminos de uso de Google, acceso con gate) |
| Formato de pesos | Safetensors; GGUF en repositorio aparte |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura Gemma 3 en su variante de 4B parametros, un transformer multimodal disenado para entradas de imagen y texto. El ajuste fino se realizo sobre el checkpoint preentrenado google/gemma-3-4b-pt, no sobre la version instruct, y utiliza el dataset chimbiwide/NPC-RP-Post-Thinking, creado especificamente para esta investigacion. No se detallan en la informacion disponible el numero de tokens de entrenamiento, la composicion exacta del dataset ni si se aplicaron tecnicas de RLHF o DPO.

La innovacion principal es el esquema de "post-thinking": el modelo produce primero la respuesta conversacional del personaje y despues un bloque delimitado por etiquetas post-thinking con una reflexion en primera persona sobre su propia respuesta y los elementos a recordar. Este patron permite separar la salida visible al jugador de la traza de razonamiento interna, que puede almacenarse como memoria del NPC o emplearse para depuracion. El modelo card recomienda un system prompt especifico con marcadores de nombre, trasfondo y ubicacion del personaje para obtener el comportamiento esperado.

## Capacidades

- Generacion de texto conversacional orientada a roleplay e interpretacion de personajes.
- Generacion de razonamiento posterior a la respuesta mediante etiquetas post-thinking, con reflexion en primera persona del personaje.
- Procesamiento de entradas de imagen y texto (pipeline image-text-to-text heredado de Gemma 3).
- Mantenimiento de coherencia de personaje a partir de un system prompt con nombre, trasfondo y ubicacion.
- Reaccion al contenido del jugador dentro de una conversacion multi-turno.
- Capacidad multimodal potencial para incorporar referencias visuales en el contexto de juego.
- No se documenta soporte explicito de tool calling ni de function calling en la informacion disponible.
- No se documenta soporte de agentes multi-paso mas alla del patron de post-thinking.
- Capacidades multilingues limitadas al ingles segun los metadatos del modelo.

## Casos de uso

- NPC conversacionales en videojuegos: el modelo puede encarnar a un personaje con trasfondo y ubicacion definidos en el system prompt, generando dialogos coherentes con su identidad y reaccionando a las palabras del jugador en cada turno.
- Memoria de personaje entre turnos: el bloque post-thinking puede parsearse y almacenarse como estado interno del NPC, de modo que el modelo disponga de un resumen de lo que considera relevante recordar en interacciones posteriores.
- Prototipado rapido de sistemas de dialogo para diseno de juego: el repositorio del paper incluye una demo que permite evaluar el comportamiento del modelo antes de integrarlo en un motor real.
- Investigacion sobre razonamiento posterior: util como linea base para estudiar si el razonamiento despues de la respuesta mejora la coherencia conversacional frente al razonamiento previo, en el marco del paper de AIIDE-2026.
- Depuracion e interpretabilidad de personajes: el bloque post-thinking ofrece una traza explicita de por que el personaje respondio de una manera, util para ajustar prompts y detectar desviaciones de personalidad.
- Generacion de dialogos para guiones y narrativa interactiva: el modelo puede producir intercambios con voz de personaje consistente para prototipos de ficcion interactiva o pruebas de usabilidad.
- Despliegue en entornos con recursos limitados: con 4,3 mil millones de parametros y cuantizaciones GGUF disponibles, puede ejecutarse en hardware de consumo para demos y pruebas internas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en precision completa (BF16): en torno a 9-10 GB solo para pesos, mas overhead de activaciones y cache KV.
- VRAM estimada con cuantizacion de 8 bits: aproximadamente 5-6 GB.
- VRAM estimada con cuantizacion de 4 bits (GGUF Q4): aproximadamente 3-4 GB, con margen para contexto adicional.
- GPU profesionales recomendadas: A100, H100 o L40S para despliegues concurrentes con contexto largo.
- GPU de consumo: cabe en RTX 4090, RTX 4080, RTX 3090 y, con cuantizacion agresiva, en GPUs de 8 GB como RTX 3070 o RTX 4060.
- Opciones de despliegue: transformers (libreria declarada), text-generation-inference (tag endpoints_compatible), llama.cpp u Ollama mediante los GGUF del repositorio separado, y vLLM si la variante multimodal lo soporta.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Multimodal | Licencia | Enfoque |
|---|---|---|---|---|---|
| Gemma3NPC-4B-post-thinking | 4,3 B | No disponible | Si (image-text-to-text) | Gemma | Roleplay con razonamiento posterior |
| google/gemma-3-4b-it | 4,3 B | No disponible | Si | Gemma | Asistente general instruido |
| google/gemma-3-4b-pt | 4,3 B | No disponible | Si | Gemma | Modelo base preentrenado |
| Qwen2.5-3B-Instruct | 3 B | 32 K (tipico de la familia) | No | Apache 2.0 | Asistente general |

La comparacion directa con alternativas especializadas en roleplay no esta disponible en la informacion proporcionada. Frente a Gemma 3 4B instruct, este modelo sacrifica generalidad a cambio de un formato de salida especifico (respuesta mas bloque post-thinking) y de un sesgo fuerte hacia el roleplay en ingles.

## Limitaciones y advertencias

- Entrenado exclusivamente en ingles; el rendimiento en castellano u otros idiomas no esta garantizado.
- Especializado en roleplay de NPC; su utilidad fuera de ese dominio es limitada y probablemente inferior a la del modelo instruct de referencia.
- Riesgo de alucinacion en el contenido del personaje: puede inventar detalles de trasfondo o de la ubicacion no especificados en el system prompt.
- El formato de salida incluye siempre un bloque post-thinking; las aplicaciones que consuman la salida deben parsearlo y filtrarlo para no mostrarlo al jugador.
- Requiere respetar el formato de system prompt recomendado; desviarse de el puede degradar la coherencia del personaje.
- Licencia Gemma con acceso condicionado (gate) en Hugging Face; el uso comercial esta sujeto a los terminos de uso de Google.
- Modelo de investigacion con 74 descargas y 0 likes en el momento de la consulta; no hay evidencia de validacion en produccion a gran escala.
- No se documentan evaluaciones de sesgo, robustez frente a entradas adversarias ni comportamiento en conversaciones muy largas.
- El repositorio ocupa 17,2 GB, lo que incluye posibles copias de pesos en distintos formatos; conviene revisar que ficheros se descargan.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/chimbiwide/Gemma3NPC-4B-post-thinking
- Cuantizaciones GGUF: https://huggingface.co/chimbiwide/Gemma3NPC-4B-post-thinking-GGUF
- Repositorio del proyecto: https://github.com/KeeganCarey/Post-Thinking-AIIDE
- Paper (DOI): https://doi.org/10.1609/aiide.v22i1.43599
- Conferencia AIIDE-2026: https://sites.google.com/view/aiide2026/home
- Dataset de entrenamiento: https://huggingface.co/datasets/chimbiwide/NPC-RP-Post-Thinking
- Modelo base: https://huggingface.co/google/gemma-3-4b-pt
