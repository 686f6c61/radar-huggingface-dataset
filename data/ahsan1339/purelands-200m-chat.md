# ahsan1339/purelands-200m-chat

## Resumen

PureLands-200M-Chat es un modelo de lenguaje conversacional de pequeno tamano (201 millones de parametros) desarrollado por el usuario ahsan1339. Se obtiene mediante ajuste fino supervisado (SFT) del modelo base PureLands-200M, un modelo entrenado desde cero sobre 2.270 millones de tokens, sobre el conjunto de datos SmolTalk. El resultado es un modelo capaz de mantener conversaciones sencillas, dar respuestas a preguntas generales, redactar poemas cortos y seguir instrucciones simples.

El modelo resuelve el problema de disponer de un asistente conversacional ligero y ejecutable en hardware muy modesto, a costa de renunciar a capacidades de razonamiento, matematicas y conocimiento factual fiable. Su relevancia radica en que es un ejemplo de pipeline completo de entrenamiento desde cero y ajuste conversacional reproducible: el autor documenta el numero de tokens, la estrategia de enmascarado de perdida, el uso de optimizadores Muon y AdamW, y el coste de entrenamiento (un solo H100 durante unos 29 minutos).

Arquitectura transformer de tipo decoder-only con 201.079.680 parametros, contexto de 1.024 tokens y licencia Apache-2.0. Esta pensado para experimentacion, docencia y despliegue en entornos con recursos limitados, no para produccion donde la exactitud o la seguridad sean criticas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (from scratch), con cargador personalizado (custom_code) |
| Parametros totales | 201.079.680 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 1.024 tokens |
| Tipos de cuantizacion | no disponible (pesos en safetensors; no se documentan variantes GGUF/AWQ/GPTQ) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (repo de 1,6 GB) |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only entrenado desde cero. El modelo base PureLands-200M se preentreno sobre 2.270 millones de tokens de FineWeb-Edu (licencia ODC-BY). El ajuste conversacional se realizo sobre smol-smoltalk, con 460.000 conversaciones que suman 418 millones de tokens, de los cuales 303 millones corresponden a respuestas del asistente sobre las que se calcula la perdida; los turnos de usuario y de sistema se enmascaran. Las conversaciones se empaquetan en filas de 1.024 tokens.

El entrenamiento consistio en una sola epoca de 3.187 pasos de 131.072 tokens cada uno. Se emplearon los mismos optimizadores que en el preentrenamiento con tasas de aprendizaje mas bajas: Muon a 0,002 para las matrices y AdamW a 6e-4 para embeddings y normalizaciones, con 30 pasos de calentamiento y decaimiento lineal hasta cero. Se ejecuto en una unica H100 en bf16 con `torch.compile`, a unos 268.000 tokens por segundo, durante aproximadamente 29 minutos. La perdida de validacion sobre respuestas de SmolTalk retenidas bajo de 2,375 (base) a 1,323 (chat), mientras que HellaSwag acc_norm paso de 32,05 a 32,22, lo que sugiere que el ajuste conversacional no degradó de forma apreciable lo aprendido en el preentrenamiento.

## Capacidades

- Generacion de texto conversacional multi-turno en ingles.
- Respuestas a preguntas generales y de cultura basica (con errores frecuentes de detalle).
- Redaccion de poemas cortos y textos breves.
- Seguimiento de instrucciones simples y listas de consejos paso a paso.
- Plantilla de chat con roles de usuario, asistente y sistema opcional.
- No dispone de tool calling ni function calling documentado.
- No dispone de capacidades de agente ni de razonamiento multi-paso.
- No dispone de modo de razonamiento (thinking), vision ni audio.
- Multilingue: solo ingles.

## Casos de uso

- Experimentacion educativa: servir como ejemplo reproducible de pipeline completo (preentrenamiento desde cero, SFT, evaluacion) para cursos y talleres, gracias a que el autor documenta datos, hiperparametros y coste de entrenamiento.
- Prototipado rapido de interfaces conversacionales: permite validar plantillas de chat, flujos de prompt y formato de respuestas antes de migrar a un modelo mayor, con un coste de inferencia minimo.
- Generacion de texto creativo corto: poemas, eslóganes o descripciones breves en ingles donde no se exige exactitud factual y el contexto cabe en 1.024 tokens.
- Asistente de respuestas guiadas: listas de consejos y explicaciones paso a paso para tareas sencillas, utiles en demos de producto o pruebas de UX.
- Despliegue en hardware muy limitado: al tener 201 millones de parametros, puede ejecutarse en CPU o en GPU de gama baja para pruebas de integracion de la libreria transformers con `trust_remote_code`.
- Investigacion sobre alineacion y ajuste fino: sirve como linea base de bajo coste para comparar tecnicas de SFT, enmascarado de perdida o empaquetado de secuencias.
- Generacion de datos sinteticos de baja calidad para pruebas de pipelines: util para rellenar entornos de test con texto conversacional plausible sin depender de APIs externas.

## Benchmarks y rendimiento

| Benchmark | Base (PureLands-200M) | Chat (PureLands-200M-Chat) |
|---|---|---|
| Perdida de validacion en respuestas SmolTalk retenidas | 2,375 | 1,323 |
| HellaSwag acc_norm (10.042 ejemplos) | 32,05 | 32,22 |
| HellaSwag acc | 29,70 | 29,50 |

No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: aproximadamente 0,4 GB solo para pesos (201 M de parametros x 2 bytes), mas activaciones y cache; en la practica cabe en cualquier GPU con 2 GB o mas.
- En cuantizacion de 8 bits: alrededor de 0,2 GB de pesos; en 4 bits, alrededor de 0,1 GB (no se distribuyen variantes cuantizadas oficiales).
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4060, RTX 4090) e incluso iGPU o CPU para pruebas. Una H100 o A100 es sobredimensionada para inferencia.
- Cabe en GPU consumer y en CPU; el cuello de botella es la latencia, no la memoria.
- Opciones de despliegue: transformers con `trust_remote_code=True` (requerido por el cargador personalizado). No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI; el cargador personalizado no implementa cache KV ni lotes con padding, lo que limita el throughput en produccion.
- Latencia y throughput: no disponibles para inferencia; solo se documenta el throughput de entrenamiento (unos 268.000 tokens por segundo en una H100).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| PureLands-200M-Chat | 201 M | 1.024 | Apache-2.0 | SFT sobre SmolTalk; cargador personalizado sin cache KV |
| SmolLM-135M-Instruct (HuggingFaceTB) | 135 M | 2.048 | Apache-2.0 | Modelo pequeno instructivo de referencia del ecosistema Smol; ampliamente soportado en llama.cpp y transformers |
| Qwen2.5-0.5B-Instruct | 494 M | 32.768 | Apache-2.0 | Mayor contexto y capacidades multilingues; soporte amplio de herramientas de despliegue |
| TinyLlama-1.1B-Chat | 1,1 B | 2.048 | Apache-2.0 | Mayor tamano y contexto; ecosistema maduro de cuantizacion |

Los datos de SmolLM-135M-Instruct, Qwen2.5-0.5B-Instruct y TinyLlama-1.1B-Chat corresponden a sus fichas publicas y no se han verificado contra la informacion proporcionada de este modelo; se incluyen como referencia de categoria.

## Limitaciones y advertencias

- Tamano muy reducido: afirma hechos falsos con seguridad y pierde el hilo en conversaciones largas.
- Contexto de solo 1.024 tokens, insuficiente para documentos o dialogos extensos.
- Sin capacidad real de razonamiento ni de matematicas.
- Sin ajuste de seguridad: no ha recibido RLHF ni entrenamiento de alineacion; no debe usarse donde la correccion o la seguridad sean criticas.
- Riesgo de alucinacion elevado, incluyendo invencion de personas (por ejemplo, un fotografio llamado Emily) por influencia de conversaciones de role-play en SmolTalk.
- Solo ingles; no se ha validado su comportamiento en castellano.
- El cargador personalizado no implementa cache KV ni soporta lotes con padding, lo que penaliza el throughput y complica el despliegue en servidores.
- Requiere `trust_remote_code=True`, lo que implica ejecutar codigo del autor; conviene auditar el codigo antes de usarlo en entornos sensibles.
- Licencia Apache-2.0 para pesos y codigo; los datos de preentrenamiento (FineWeb-Edu) son ODC-BY y los de ajuste (SmolTalk) Apache-2.0, sin restricciones adicionales conocidas para uso comercial.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ahsan1339/purelands-200m-chat
- Modelo base: https://huggingface.co/ahsan1339/PureLands-200M
- Dataset de ajuste fino: https://huggingface.co/datasets/HuggingFaceTB/smol-smoltalk
