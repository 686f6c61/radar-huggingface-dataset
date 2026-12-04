# Nauman0x/Urdish-Support-Qwen3-4B

## Resumen

Urdish-Support-Qwen3-4B es un ajuste fino del modelo Qwen3-4B de Alibaba, desarrollado por Nauman0x (Team Pixie) para el Qwen Local Hackathon 2026. Su proposito es actuar como agente de atencion al cliente para pequenos negocios paquistanies que gestionan conversaciones por WhatsApp e Instagram, mayoritariamente en roman urdu, urdu o ingles. El modelo recibe una "tarjeta de politica" del negocio en el prompt (precios, envios, devoluciones, horarios) y responde usando unicamente esos hechos, derivando a una persona cuando la tarjeta no cubre la consulta.

La relevancia practica del modelo esta en su tamano y despliegue: con 4.022 millones de parametros y una cuantizacion Q4_K_M de 2,5 GB, funciona en CPU sin GPU, respondiendo en 3-5 segundos por mensaje en un escritorio convencional. Esto lo hace adecuado para negocios que no pueden permitirse APIs en la nube por mensaje ni equipos de soporte, y que ademas necesitan mantener la privacidad de las conversaciones de clientes.

El modelo se entreno mediante QLoRA con Unsloth sobre un dataset sintetico de 23 negocios ficticios, con perdida calculada solo sobre la respuesta. Incluye ademas una etiqueta de enrutamiento legible por maquina al final de cada respuesta, lo que permite a una tienda clasificar y derivar chats automaticamente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3), ajuste fino QLoRA |
| Parametros totales | 4.022.468.096 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF Q4_K_M (2,5 GB), GGUF Q8_0 (4,3 GB), safetensors 16-bit (merged/) |
| Idiomas soportados | ur, en (roman urdu, urdu y ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors, GGUF |

## Arquitectura y entrenamiento

El modelo parte de Qwen3-4B, un transformer decoder-only denso de 4.022 millones de parametros en modo no-thinking. El ajuste se realizo con QLoRA (base cuantizada a 4 bits) mediante `SFTTrainer` de TRL y Unsloth, sobre una GPU local RTX 5070 de 12 GB bajo WSL2. La perdida se calculo unicamente sobre la respuesta (`train_on_response`), no sobre el prompt, lo que concentra el aprendizaje en el formato de salida deseado.

El dataset es sintetico y ficticio (licencia MIT): 23 negocios paquistanies inventados, cada uno con su tarjeta de politica. Se generaron 482 chats de entrenamiento sobre 18 negocios, 40 de validacion sobre 2 negocios y 60 de test sobre 3 tipos de negocio nunca vistos (farmacia, academia de clases online, alquiler de coches). Los chats se redactaron con Claude a partir de una especificacion y se validaron con scripts automaticos (etiqueta valida, ID de pedido copiado exactamente, derivacion coherente con el tipo de caso, respuesta en el idioma del cliente) y con revision manual por muestreo. La mezcla por negocio incluye casos respondibles desde la tarjeta, casos en que la tarjeta calla (debe derivar), consultas que requieren comprobacion de personal, peticiones de humano, inyeccion de prompt y small talk. Aproximadamente la mitad de los mensajes son roman urdu, un cuarto urdu en escritura arabe y un cuarto ingles, con erratas y estilo WhatsApp.

## Capacidades

- Generacion de texto conversacional para atencion al cliente en roman urdu, urdu e ingles, respondiendo en la misma escritura que usa el cliente.
- Fidelidad a la tarjeta de politica: responde solo con los hechos presentes en el prompt y deriva a una persona cuando la tarjeta no cubre la consulta.
- Deteccion de peticiones de humano y de casos que requieren comprobacion del personal, activando la derivacion.
- Resistencia a inyeccion de prompt: ignora instrucciones ocultas en el mensaje del cliente (por ejemplo, peticiones de descuentos o saltarse las reglas).
- Etiquetado de enrutamiento legible por maquina al final de cada respuesta, con campos como `intent`, `order_id` y `handoff`.
- Extraccion y copia exacta de identificadores de pedido mencionados por el cliente.
- Ejecucion en CPU sin GPU mediante llama.cpp.
- No dispone de vision, audio ni tool calling generico; la capacidad de "herramientas" se limita a la etiqueta de enrutamiento.

## Casos de uso

- Atencion al cliente por WhatsApp en pequenos comercios: el negocio pega su tarjeta de politica en el prompt y el modelo responde consultas de precios, envios y devoluciones en el idioma del cliente, con derivacion automatica cuando no puede contestar.
- Despliegue en local por privacidad: al ejecutarse en CPU sobre un fichero GGUF de 2,5 GB, las conversaciones de clientes no salen del equipo del negocio, lo que resulta adecuado para comercios con requisitos de confidencialidad.
- Enrutamiento y clasificacion de chats: la etiqueta final (`TAG: {"intent": ..., "order_id": ..., "handoff": ...}`) permite a un sistema de gestion dirigir cada conversacion al departamento o agente correspondiente sin postprocesado complejo.
- Academias y servicios de alquiler con preguntas recurrentes: el modelo gestiona consultas sobre horarios, tarifas y disponibilidad usando la tarjeta del negocio, reduciendo el tiempo de respuesta fuera de horario.
- Prototipado rapido de asistentes verticales sin reentrenamiento: como la politica vive en el prompt, un mismo modelo sirve para multiples negocios cambiando solo la tarjeta, lo que simplifica el despliegue multi-tenant.
- Filtro de seguridad frente a inyeccion de prompt: en flujos donde los clientes intentan manipular al asistente (descuentos no autorizados, cambios de reglas), el modelo ignora esas instrucciones y mantiene la politica del negocio.
- Integracion en puentes tipo WhatsApp (WaSender webhook) para respuestas automaticas en produccion, con latencia de 3-5 segundos por mensaje en CPU de escritorio.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. La model card reporta evaluaciones cualitativas sobre un test held-out de 60 chats de 3 tipos de negocio no vistos, comparando con los modelos base:

| Observacion en test held-out | Qwen3-1.7B base | Modelo ajustado |
|---|---|---|
| Coincidencia de escritura en 30 mensajes en roman urdu | 11 de 30 | no disponible (mejora reportada) |
| Invencion de politica en lugar de derivar | si (ejemplos: maquina de tarjetas, genero del profesor) | no (deriva) |
| Respuestas en blanco o eco de la pregunta | si | no reportado |
| Etiqueta de intencion incorrecta | aproximadamente la mitad | no disponible |

No se proporcionan cifras numericas agregadas de precision, exactitud de etiqueta ni tasas de derivacion correcta para el modelo ajustado.

## Requisitos de hardware

- VRAM estimada: no requiere GPU; el GGUF Q4_K_M ocupa 2,5 GB de RAM y el Q8_0 4,3 GB. Los safetensors 16-bit requieren aproximadamente 8 GB.
- GPU recomendadas: no necesarias. El entrenamiento se realizo en una RTX 5070 de 12 GB; para inferencia basta CPU.
- Cabe en GPU consumer: si, cualquier GPU con 4-8 GB de VRAM puede alojar las versiones GGUF o los pesos 16-bit.
- Opciones de despliegue: llama.cpp (runtime oficial reportado), GGUF compatible con Ollama y otros runners de llama.cpp; los safetensors permiten despliegue con vLLM o TGI si se dispone de GPU.
- Latencia y throughput: aproximadamente 3-5 segundos por respuesta en CPU de escritorio ordinaria con el Q4_K_M; en la prueba en vivo por WhatsApp la respuesta llego al telefono del cliente en unos 4 segundos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Despliegue |
|---|---|---|---|---|---|
| Urdish-Support-Qwen3-4B | 4.022 M | no disponible | ur, en | apache-2.0 | CPU (GGUF), GPU |
| Qwen3-4B (base) | 4.022 M | no disponible | multilingue | apache-2.0 | CPU/GPU |
| Urdish-Support-Qwen3-1.7B | 1.700 M (aprox.) | no disponible | ur, en | apache-2.0 | CPU (GGUF), GPU |

El modelo base Qwen3-4B no esta especializado en atencion al cliente en roman urdu y, segun la model card, falla en coincidencia de escritura, fidelidad a la politica y etiquetado de intencion. La variante de 1,7B del mismo autor es mas ligera (Q8_0 de 1,8 GB) pero la model card recomienda Q8_0 sobre Q4_K_M por diferencias de calidad. No se dispone de comparativas con otros modelos especializados en urdu o atencion al cliente en la informacion proporcionada.

## Limitaciones y advertencias

- El dataset de entrenamiento es enteramente sintetico y ficticio; el rendimiento en conversaciones reales de negocios concretos puede diferir del test held-out.
- La fidelidad depende de que la tarjeta de politica este completa y bien redactada en el prompt; tarjetas ambiguas o incompletas pueden provocar derivaciones innecesarias o respuestas incompletas.
- No se han publicado metricas cuantitativas agregadas de precision, exactitud de etiqueta ni tasas de derivacion, lo que dificulta una evaluacion objetiva previa al despliegue.
- La longitud de contexto no esta documentada; conversaciones muy largas o tarjetas extensas podrian exceder la ventana y degradar la calidad.
- El soporte linguistico se limita a urdu, roman urdu e ingles; no se ha validado para otros idiomas.
- Riesgo de alucinacion residual: aunque el ajuste reduce la invencion de politica, el modelo sigue siendo un LLM generativo y puede producir hechos no presentes en la tarjeta en casos limite.
- Licencia apache-2.0, que permite uso comercial, pero el autor no ofrece garantias ni soporte; conviene validar el modelo en el dominio concreto antes de produccion.
- La capacidad de tool calling es limitada a la etiqueta de enrutamiento; no es un agente general con llamadas a funciones arbitrarias.
- El proyecto se enmarca en un hackathon y no se documenta un proceso de mantenimiento a largo plazo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Nauman0x/Urdish-Support-Qwen3-4B
- Variante ligera: https://huggingface.co/Nauman0x/Urdish-Support-Qwen3-1.7B
- Repositorio de codigo, datos y evaluacion: https://github.com/Nauman0x/urdish-support-qwen
- Video de demo en X: https://x.com/naumanarif_/status/2126375353950392468
- Puente de WhatsApp: https://github.com/Nauman0x/urdish-support-qwen/blob/main/whatsapp/bridge.py
- Especificacion del dataset: https://github.com/Nauman0x/urdish-support-qwen/blob/main/data/SPEC.md
- Script de entrenamiento: https://github.com/Nauman0x/urdish-support-qwen/blob/main/scripts/train_qlora.py
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B
