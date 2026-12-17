# B3coder/vaak-qwen3-1.7b-delivery-lora

## Resumen

Vaak es un adaptador LoRA sobre Qwen3-1.7B desarrollado por B3coder, disenado para decidir el siguiente paso en llamadas de atencion al cliente de reparto de paqueteria. El modelo lee la transcripcion de una conversacion y elige una accion: invocar una herramienta, hacer una pregunta al interlocutor, esperar, responder o derivar a un agente humano. Su nicho es el multilingueismo indio: maneja hinglish, hindi, guyarati, guyarati en alfabeto latino y guyarati mezclado con ingles.

El modelo base es Qwen3-1.7B, un transformer denso de 1.700 millones de parametros con ventana de contexto de 32.768 tokens. El adaptador LoRA tiene rango 16 en todas las capas lineales y se distribuye como safetensors con la libreria peft. El repositorio ocupa 0,1 GB. La licencia es Apache 2.0, igual que el modelo base.

Es relevante porque demuestra que un adaptador pequeno y barato (entrenado en unas 4 horas sobre una T4 de Kaggle) puede convertir un modelo generalista de 1,7B en un agente de tool calling especializado en un dominio vertical y en idiomas de bajos recursos, pasando de un 8,0% de acierto en la eleccion de siguiente paso a un 81,5% en el conjunto de prueba del autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Qwen3-1.7B) con adaptador LoRA (rango 16 en todas las capas lineales) |
| Parametros totales | 1.700 millones (modelo base); adaptador LoRA de rango 16, tamano exacto no disponible |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible en la model card; el modelo base Qwen3-1.7B soporta 32.768 tokens |
| Tipos de cuantizacion | No disponible (el adaptador se distribuye en safetensors; la cuantizacion depende del modelo base) |
| Idiomas soportados | Hindi (hi), guyarati (gu), ingles (en); en la practica tambien hinglish y guyarati en alfabeto latino |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen3-1.7B, un transformer denso de 1,7B parametros. El LoRA tiene rango 16 en todas las capas lineales y se entreno con tasa de aprendizaje 1e-4 durante 3 pasadas sobre 4.941 ejemplos guionizados, en aproximadamente 4 horas sobre una unica GPU T4 de Kaggle. No se menciona uso de RLHF ni DPO; el entrenamiento es supervisado sobre datos sinteticos.

Los datos de entrenamiento son conversaciones sinteticas escritas con ayuda de IA, con muchas variaciones de patrones de frase compartidos. El conjunto de prueba (200 decisiones: 40 situaciones en 5 formas linguisticas) se fijo antes del entrenamiento y la version ganadora se eligio sobre preguntas de desarrollo separadas. El autor documenta una correccion de datos relevante: una version anterior tenia 312 ejemplos etiquetados con la palabra literal "awb" en lugar del numero de seguimiento del interlocutor; corregir los datos y el prompt, manteniendo la misma receta, subio la puntuacion de 95/200 a 139/200, y entrenar mas capas durante mas tiempo la llevo a 163/200.

El modelo conoce seis herramientas: `lookup_order`, `get_delivery_policy`, `get_delivery_slots`, `reschedule_delivery`, `confirm_cod_order` y `create_support_ticket`. No fue entrenado con otras herramientas. Requiere usar el `system_prompt.txt` incluido, porque el modelo se entreno con ese prompt exacto. El helper de inferencia (`Vaak.decide`) aplica comprobaciones posteriores: convierte nombres de dia en fechas, bloquea cambios para interlocutores no verificados, bloquea pedidos incorrectos, slots no ofrecidos y slots llenos, y marca `needs_confirmation` en reservas, confirmaciones de COD y reclamaciones.

## Capacidades

- Generacion de texto y decision estructurada del siguiente paso en una conversacion (JSON con accion, herramienta y argumentos).
- Tool calling / function calling restringido a las seis herramientas de reparto mencionadas.
- Razonamiento multi-turno sobre el historial de la llamada y un diccionario de contexto (fecha, estado de verificacion, pedido activo, pedidos candidatos, slots ofrecidos, importe y estado de COD, tickets abiertos).
- Capacidad multilingue: hindi, guyarati, guyarati en alfabeto latino, hinglish y guyarati mezclado con ingles.
- Gestion de confirmaciones: distingue entre oir un importe y aprobarlo, y pide confirmacion explicita antes de cambios.
- Derivacion a agente humano y creacion de tickets de soporte.
- No tiene capacidades de vision, audio ni modo de razonamiento extendido; lee texto, por lo que necesita un sistema de reconocimiento de voz propio.

## Casos de uso

- Atencion al cliente automatizada en llamadas de reparto: el modelo decide si consultar el estado de un pedido (`lookup_order`), ofrecer franjas horarias (`get_delivery_slots`) o pedir un dato al interlocutor, manteniendo el contexto de la conversacion y el estado de verificacion del llamante.
- Reprogramacion de entregas con confirmacion obligatoria: el helper marca `needs_confirmation` en toda reserva y el flujo exige leer los detalles al cliente y obtener un si explicito antes de ejecutar `reschedule_delivery`.
- Gestion de pagos contra reembolso (COD): con `cod_amount_inr` y `cod_status` en el contexto, el modelo propone `confirm_cod_order` y el helper bloquea la accion si el llamante no esta verificado.
- Soporte de incidencias: ante una queja por articulo danado, el modelo propone `create_support_ticket` con el ticket abierto correspondiente, y el helper exige confirmacion.
- Agente de voz en produccion: al ser un modelo de 1,7B con latencia de 192 ms al primer token y 1,5 s de respuesta completa en una T4 sin optimizaciones de serving, es viable integrarlo en un pipeline de ASR + LLM + TTS para llamadas en tiempo real.
- Filtrado y enrutado de llamadas: el modelo puede decidir "esperar", "responder" o "derivar a un humano" en funcion del historial, lo que permite construir un triaje previo antes de pasar la llamada a un operador.
- Base para fine-tuning en otro negocio vertical: el autor indica explicitamente que para otro dominio hay que reentrenar con ejemplos propios; el adaptador sirve como plantilla de receta (LoRA rango 16, 1e-4, ~5.000 ejemplos).

## Benchmarks y rendimiento

El autor publica resultados sobre un conjunto de prueba de 200 decisiones (40 situaciones x 5 formas linguisticas), fijado antes del entrenamiento:

| Metrica | Qwen3-1.7B original | Vaak |
|---|---:|---:|
| Siguiente paso correcto | 16/200 (8,0%) | 163/200 (81,5%) |
| Intervalo de confianza al 95% | 2% a 16% | 72% a 90% |
| Cambios de pedido incorrectos propuestos | 0 | 17 |
| GSM8K matematicas (100 preguntas) | 78 | 75 |

Con las comprobaciones del helper activadas, Vaak obtiene 168/200 con 14 cambios incorrectos propuestos. El autor senala que la comprobacion de slot lleno es la mas importante y se anadio despues de ver estos resultados.

Desglose por forma linguistica:

| Forma linguistica | Aciertos |
|---|---:|
| Guyarati mezclado con ingles | 37/40 |
| Hinglish | 34/40 |
| Hindi | 34/40 |
| Guyarati | 34/40 |
| Guyarati en alfabeto latino | 24/40 |

Rendimiento en una T4 sin optimizaciones de serving: primer token 192 ms (p95 208 ms), respuesta completa 1,5 s (p95 1,8 s).

Fallos documentados por el autor: dos slots coinciden con lo dicho por el llamante (0/5, elige uno en lugar de preguntar); hora no oida claramente (0/5, adivina un slot); el llamante insiste en un slot lleno (1/5 solo con el modelo, el helper lo detecta); fechas vagas como "la semana que viene" (1/5); consultar otro dia manteniendo la reserva actual (1/5).

## Requisitos de hardware

- VRAM estimada para inferencia: alrededor de 4 GB en fp16 para el modelo base de 1,7B (estimacion basada en el tamano de parametros; el autor no publica cifras de VRAM); en cuantizacion de 4 bits cabe en torno a 1,5-2 GB.
- GPU recomendadas: el autor reporta mediciones en una T4 de 16 GB. Cualquier GPU consumer con 4 GB o mas de VRAM (RTX 3060, RTX 4060, RTX 4090) es suficiente en fp16; en cuantizacion 4-bit cabe en GPUs integradas y en CPU.
- Cabe en GPU consumer: si.
- Opciones de despliegue: el repositorio incluye un wrapper Python propio (`vaak.Vaak` con metodo `decide`) y un `example.py`; el adaptador PEFT puede cargarse con transformers + peft, y el modelo base puede servirse con vLLM, TGI o llama.cpp (convirtiendo el adaptador a GGUF). El autor no documenta estas rutas de serving.
- Latencia y throughput: en una T4 sin optimizaciones, primer token 192 ms (p95 208 ms) y respuesta completa 1,5 s (p95 1,8 s). No se publica throughput.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Vaak (Qwen3-1.7B + LoRA) | 1,7B | No disponible (base: 32.768) | Tool calling en hinglish/guyarati para reparto | Apache 2.0 | Hugging Face, 0 descargas |
| Qwen3-1.7B (base) | 1,7B | 32.768 | Modelo generalista multilingue | Apache 2.0 | Hugging Face |
| Qwen3-4B | 4B | 32.768 | Modelo generalista multilingue, tool calling | Apache 2.0 | Hugging Face |
| Llama 3.2 3B Instruct | 3B | 128.000 | Modelo generalista, tool calling | Llama 3.2 Community License | Hugging Face |

La comparativa directa en la tarea especifica (tool calling en hinglish y guyarati para reparto) solo esta disponible frente al modelo base: 8,0% frente a 81,5% de acierto en el siguiente paso. No hay datos publicados de otros modelos en ese mismo conjunto de prueba.

## Limitaciones y advertencias

- Experimental: entrenado y probado sobre conversaciones guionizadas, no sobre llamadas reales. Los ejemplos de entrenamiento y el conjunto de prueba provienen del mismo proceso de autoria y cubren situaciones similares, por lo que cabe esperar puntuaciones mas bajas en llamadas reales.
- Riesgo de cambios incorrectos: propone 17 cambios de pedido incorrectos en 200 decisiones; con el helper activado, 14. El autor advierte de no permitir cambios de pedido sin un si explicito del llamante.
- Fallos conocidos: dos slots que coinciden con lo dicho (0/5), hora no oida (0/5), insistencia en slot lleno (1/5), fechas vagas (1/5), consultar otro dia manteniendo la reserva (1/5).
- Datos sinteticos escritos con ayuda de IA y con muchos patrones de frase repetidos, lo que limita la generalizacion.
- Solo conoce seis herramientas de reparto; no fue entrenado con otras.
- Requiere el `system_prompt.txt` exacto con el que se entreno.
- No sirve para cambios reales de pedido sin confirmacion humana o del llamante, pagos, verificacion de identidad ni ningun uso donde una accion erronea tenga coste alto.
- Solo procesa texto: necesita un sistema de reconocimiento de voz propio.
- Licencia Apache 2.0, sin restricciones para uso comercial; el modelo base Qwen3-1.7B tiene la misma licencia.
- Sesgos conocidos: no documentados en la model card.

## Enlaces

- Hugging Face: https://huggingface.co/B3coder/vaak-qwen3-1.7b-delivery-lora
- Modelo base: https://huggingface.co/Qwen/Qwen3-1.7B
- Dataset de entrenamiento: https://huggingface.co/datasets/B3coder/vaak-bench-delivery
