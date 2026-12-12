# kers0nec/onyx-core-mini

## Resumen

Onyx (onyx-core-mini) es un ajuste fino de HuggingFaceTB/SmolLM2-135M-Instruct, un modelo de lenguaje de 135 millones de parametros, desarrollado por el usuario kers0nec. El modelo esta disenado especificamente para dar personalidad al asistente Onyx, un bot de Discord con una persona caracterizada como "sharp, dry-witted, monocle-and-scarf" (agudo, de humor seco, con monóculo y bufanda). El ajuste se realizo con LoRA sobre el modelo base y se fusiono y exporto en formato GGUF.

El modelo resuelve un problema muy concreto: proporcionar una personalidad consistente y reconocible a un bot de Discord sin requerir infraestructura de inferencia pesada. Al estar basado en un modelo de 135M de parametros, puede ejecutarse en proceso dentro del propio bot mediante node-llama-cpp, eliminando la necesidad de un servidor de inferencia separado. El entrenamiento se realizo sobre 219 ejemplos de preguntas y respuestas con estilo "onyx", con tematica de Lua y scripting.

La relevancia de este modelo es limitada y de nicho: no compite en capacidades generales con modelos de mayor tamano, sino que demuestra un caso de uso de ajuste fino ultra-ligero para personificacion de agentes conversacionales en entornos de comunidad (Discord). Su licencia Apache 2.0 permite reutilizacion y modificacion sin restricciones comerciales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de SmolLM2-135M-Instruct) |
| Parametros totales | 135 millones |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | GGUF Q4_K_S (unica cuantizacion publicada) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (onyx-core-mini-Q4_K_S); pesos fusionados tras LoRA |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de SmolLM2-135M-Instruct, un transformer decoder-only de 135 millones de parametros desarrollado por HuggingFaceTB. Sobre esta base se aplico un ajuste fino con LoRA (Low-Rank Adaptation), tecnica que entrena un conjunto reducido de parametros adicionales sin modificar los pesos originales, reduciendo drasticamente el coste computacional y de memoria del entrenamiento. Posteriormente, los adaptadores LoRA se fusionaron con los pesos base y el modelo resultante se exporto a formato GGUF con cuantizacion Q4_K_S.

El dataset de entrenamiento consta de 219 ejemplos de preguntas y respuestas con estilo "onyx", con tematica de Lua y scripting. Se trata de un volumen muy reducido de datos, lo que sugiere un ajuste orientado principalmente a la personificacion y al estilo de respuesta mas que a la adquisicion de capacidades nuevas. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion detallada del dataset, ni sobre si se emplearon tecnicas de RLHF o DPO. La plantilla de chat utilizada es ChatML, con tokens de sistema y fin de turno.

## Capacidades

- Generacion de texto conversacional en formato ChatML, orientada a respuestas con personalidad "onyx" (humor seco, tono agudo).
- Respuestas sobre tematica de Lua y scripting, segun el sesgo del dataset de ajuste.
- Ejecucion en proceso dentro de un bot de Discord mediante node-llama-cpp, sin servidor de inferencia externo.
- Capacidades generales de lenguaje heredadas de SmolLM2-135M-Instruct, limitadas por el reducido tamano del modelo base.
- Soporte de tool calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponibles (no se especifican idiomas).
- Capacidades especiales (modo thinking, vision, audio): no disponibles.

## Casos de uso

- Bot de Discord con personalidad definida: el modelo se integra en proceso dentro del bot mediante node-llama-cpp, gestionando conversaciones de comunidad con un tono consistente y reconocible sin necesidad de infraestructura externa.
- Asistente de scripting Lua en comunidades de desarrollo: dado el sesgo del dataset hacia Lua y scripting, puede emplearse para responder dudas basicas de sintaxis o patrones en ese lenguaje dentro de un canal de soporte.
- Prototipado de personajes conversacionales: sirve como plantilla para experimentar con ajuste fino LoRA de bajo coste sobre modelos de 135M y evaluar la viabilidad de personificaciones en entornos de chat.
- Despliegue en hardware muy limitado: al ser un modelo de 135M cuantizado a Q4_K_S, puede ejecutarse en CPU o en GPUs de gama baja, lo que lo hace adecuado para entornos con recursos restringidos.
- Moderacion ligera de comunidad o respuestas automaticas de bienvenida: puede generar mensajes de bienvenida o respuestas de cortesia con el tono del personaje en canales de Discord.
- Demostracion educativa de pipelines de ajuste fino: el flujo completo (LoRA sobre SmolLM2, fusion, exportacion a GGUF, integracion en node-llama-cpp) constituye un ejemplo didactico de extremo a extremo para quien quiera replicar el proceso.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB con cuantizacion Q4_K_S (modelo de 135M de parametros).
- GPU recomendadas: no requiere GPU dedicada; puede ejecutarse en CPU. Cualquier GPU consumer (GTX 1050, RTX 3050, RTX 4090) es sobradamente suficiente.
- Cabe en cualquier GPU consumer y en la mayoria de sistemas integrados; tambien en Raspberry Pi y dispositivos similares.
- Opciones de despliegue: node-llama-cpp (integracion prevista por el autor), llama.cpp, Ollama y cualquier runtime compatible con GGUF.
- Latencia y throughput estimados: no disponibles; por el tamano del modelo, se espera latencia muy baja en CPU y practicamente instantanea en GPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| onyx-core-mini | 135M | No disponible | Apache 2.0 | GGUF Q4_K_S | Ajuste LoRA para bot de Discord con personalidad |
| SmolLM2-135M-Instruct | 135M | No disponible | Apache 2.0 | Safetensors, GGUF | Modelo base; capacidades generales de instruct |
| Qwen2.5-0.5B-Instruct | 500M | 32K (segun model card publica) | Apache 2.0 | Safetensors, GGUF | Mayor capacidad general, mas recursos |
| TinyLlama-1.1B-Chat | 1.1B | 2K (segun model card publica) | Apache 2.0 | Safetensors, GGUF | Mayor capacidad, requiere mas recursos |

## Limitaciones y advertencias

- El dataset de ajuste es muy reducido (219 ejemplos), lo que limita la generalizacion y puede provocar respuestas rigidas o repetitivas fuera del dominio de entrenamiento.
- Riesgo elevado de alucinacion: los modelos de 135M de parametros tienen conocimiento factual muy limitado y tienden a inventar informacion.
- Capacidades generales muy restringidas por el tamano del modelo base; no es adecuado para tareas de razonamiento complejo, matematicas o codigo en produccion.
- No se especifican los idiomas soportados; el ajuste se realizo presumiblemente en ingles, por lo que el rendimiento en castellano u otros idiomas no esta garantizado.
- La unica cuantizacion publicada es Q4_K_S; no se ofrecen versiones en safetensors ni otras cuantizaciones, lo que limita la flexibilidad de despliegue.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base SmolLM2-135M-Instruct tambien es Apache 2.0, por lo que no hay restricciones adicionales conocidas.
- No hay informacion sobre sesgos especificos; al heredar del modelo base, puede reproducir sesgos presentes en los datos de entrenamiento originales.
- El modelo esta disenado para un caso de uso muy concreto (bot de Discord con personalidad); su uso fuera de ese contexto no esta validado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/kers0nec/onyx-core-mini
- Modelo base SmolLM2-135M-Instruct: https://huggingface.co/HuggingFaceTB/SmolLM2-135M-Instruct
- Repositorio de SmolLM2 (HuggingFaceTB): https://github.com/huggingface/smollm
- node-llama-cpp: https://github.com/withcatai/node-llama-cpp
