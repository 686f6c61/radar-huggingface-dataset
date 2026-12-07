# abazaearn/Sayyad-v1

## Resumen

Sayyad-v1 es un ajuste fino mediante LoRA del modelo base saai-sa/ASL-4B-v1, que a su vez sigue la arquitectura Qwen3.5-4B. Lo desarrolla el usuario abazaearn y su proposito no es ampliar conocimientos, sino imponer una capa de estilo y voz: respuestas cortas, directas y practicas en arabe egipcio coloquial, imitando la forma de expresarse de una persona concreta (Ahmed El-Sayyad). Se distribuye como archivo GGUF cuantizado Q4_K_M para su uso con llama.cpp.

El modelo resuelve un problema de personalizacion conversacional: adaptar un LLM de 4.300 millones de parametros a un dialecto y a un registro muy especificos con un coste de entrenamiento minimo (una unica GPU T4 gratuita de Colab). Es relevante como ejemplo de flujo completo de especializacion linguistica de bajo presupuesto y como caso de estudio de las limitaciones de un dataset de solo 537 pares de conversacion.

La ficha tecnica debe leerse con cautela: el autor documenta explicitamente que el seguimiento de instrucciones es poco fiable y que el modelo no debe emplearse como fuente de datos factuales (precios, disponibilidad, politicas). Su utilidad esta acotada a la capa de tono y dialecto sobre un sistema con recuperacion externa de informacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Qwen3.5-4B, segun el autor) |
| Parametros totales | 4.326.350.848 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (entrenamiento con max seq len 768) |
| Tipos de cuantizacion | GGUF Q4_K_M (unico archivo publicado) |
| Idiomas soportados | Arabe (incluye dialecto egipcio) e ingles |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo parte de saai-sa/ASL-4B-v1, un transformer decoder-only de 4.326 millones de parametros que el autor identifica con la arquitectura Qwen3.5-4B. Sobre esa base se entreno un adaptador LoRA con rango 16, alpha 16 y dropout 0, durante 2 epocas y 110 pasos, con longitud maxima de secuencia de 768 tokens. El entrenamiento se ejecuto en una GPU T4 de Colab en fp16, con AdamW de 8 bits y tamano de lote efectivo de 8 (batch 1 x acumulacion de gradientes 8).

El dataset consta de 537 pares de conversacion construidos a partir de mensajes reales del propietario y ejemplos escritos a mano en su voz. No se documenta un corpus de preentrenamiento adicional ni fases de RLHF o DPO; el ajuste es exclusivamente supervisado sobre el adaptador. Una decision tecnica destacable es el uso de la plantilla de chat con `enable_thinking=False` durante el entrenamiento, y la exigencia en inferencia de `--jinja` junto con `--reasoning-budget 0`: sin esos parametros el modelo filtra razonamiento en ingles y se desvia del tema. El autor indica que esta es la ejecucion de entrenamiento v1.1 y que una pasada de comportamiento y reglas (v1.2) esta planificada.

## Capacidades

- Generacion de texto conversacional en arabe egipcio coloquial con un tono corto, directo y practico.
- Reproduccion de estilo y registro de una persona concreta (fraseo, brevedad, dialecto).
- Conversacion multi-turno basica en arabe e ingles.
- Capacidad residual de la base: el modelo conserva los conocimientos del modelo ASL-4B-v1, sin transferencia de conocimiento de terceros.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso fiable.
- No se documenta vision, audio ni modo de razonamiento explicito; de hecho, el razonamiento debe desactivarse en inferencia.
- El autor reporta un fallo observado: emision ocasional de un token espurio `[image]`.

## Casos de uso

- Capa de estilo sobre un asistente con RAG: el modelo redacta la respuesta final en el dialecto y tono del propietario, mientras los hechos (precios, horarios, politicas) se inyectan desde una base de conocimiento en vivo. Es el uso para el que el autor lo disena explicitamente.
- Atencion al cliente de un pequeno negocio egipcio: respuestas breves y coloquiales a preguntas frecuentes, siempre que la informacion factual provenga de un sistema externo y no de los pesos.
- Prototipado de personajes conversacionales: servir como voz de un personaje o marca en demos y pruebas de producto, aprovechando que el coste de entrenamiento fue una sola T4.
- Investigacion sobre ajuste de dialectos: caso de referencia para medir cuanto dialecto y tono se captura con 537 pares y LoRA r=16, y donde falla el seguimiento de instrucciones.
- Generacion de borradores de mensajes en arabe egipcio: redaccion inicial de respuestas a clientes que un humano revisa y completa con datos reales.
- Despliegue en hardware modesto: al ser un GGUF Q4_K_M de 2,8 GB, permite ejecutar un asistente dialectal en CPU o en GPU de consumo para pruebas internas.
- Filtro de reformulacion: reescribir respuestas generadas por otro modelo en el registro coloquial objetivo antes de mostrarlas al usuario.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor solo reporta observaciones cualitativas: seguimiento de instrucciones poco fiable, desvio ocasional de la pregunta y emision de un token `[image]` espurio en una prueba. No hay cifras de MMLU, HumanEval, GSM8K ni evaluaciones de dialecto.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 2,8 GB solo para los pesos en Q4_K_M; con cache KV y overhead de llama.cpp, un entorno de 4 a 6 GB es suficiente para contextos moderados.
- GPU recomendadas: cualquier GPU con 6 GB o mas; cabe en RTX 3060, RTX 4060, RTX 4090, A100 y H100 sin problema. Tambien funciona en CPU.
- Cabe en GPU de consumo: si, en practicamente todas las GPU consumer con 6 GB o mas de VRAM.
- Opciones de despliegue: llama.cpp (`llama-cli`, `llama-server`) con `--jinja` y `--reasoning-budget 0` obligatorios; tambien es compatible con Ollama y otros frontends basados en llama.cpp. No se documenta soporte verificado en vLLM o TGI para este GGUF.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Sayyad-v1 | 4.326 M | no disponible | LoRA de estilo en arabe egipcio sobre ASL-4B-v1, GGUF Q4_K_M | Apache-2.0 | Hugging Face (GGUF) |
| saai-sa/ASL-4B-v1 (base) | 4.326 M | no disponible | Modelo base sin la capa de estilo | Apache-2.0 | Hugging Face |
| Qwen3.5-4B (familia referenciada) | ~4.000 M | no disponible | Modelo generalista multilingue | Apache-2.0 (segun el autor) | Hugging Face |

No se dispone de datos de rendimiento comparativo entre estos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- Seguimiento de instrucciones poco fiable: en pruebas directas el modelo se desvia de la pregunta formulada.
- Dataset muy pequeno (537 pares): el dialecto y el tono se adaptan, pero la fiabilidad en tareas no mejora.
- Sin transferencia de conocimiento: solo sabe lo que sabe el modelo base mas la voz aprendida.
- Sin datos factuales por diseno: precios, disponibilidad, horarios y politicas se excluyeron del entrenamiento; el comportamiento correcto ante una pregunta de precio es responder que no lo sabe y ofrecer consultarlo.
- Requiere configuracion de inferencia especifica (`--jinja` y `--reasoning-budget 0`); sin ella filtra razonamiento en ingles y pierde el hilo.
- Fallo observado de emision de un token `[image]` espurio.
- Riesgo de alucinacion no evaluado cuantitativamente; el autor lo mitiga delegando los hechos en fuentes externas.
- Sesgos: no documentados por el autor; al entrenarse con mensajes de una sola persona, cabe esperar sesgo de estilo y de perspectiva individual.
- Licencia Apache-2.0 permite uso comercial, pero el modelo es una capa de estilo, no un sistema listo para produccion sin RAG y supervision humana.
- Estado v1.1: pendiente una pasada v1.2 de comportamiento y reglas con evaluacion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/abazaearn/Sayyad-v1
- Modelo base: https://huggingface.co/saai-sa/ASL-4B-v1
- Repositorio de llama.cpp: https://github.com/ggml-org/llama.cpp
