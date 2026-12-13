# ferdous/ghost-decision-0.8b-GGUF

## Resumen

ghost-decision-0.8b es un modelo de decisión de menos de 1 GB (774 MiB en Q8_0) desarrollado por ferdous como fine-tune del modelo base labqoat/qev-0.8b, que a su vez deriva de Qwen3.5-0.8B-Base. No es un modelo generativo de propósito general: está especializado en clasificación y enrutamiento de baja latencia, devolviendo probabilidades calibradas en un único forward pass para tareas como triaje de mensajes, relevancia contextual, enrutamiento entre modelos locales y en la nube, y detección de inyección de prompts.

El modelo está pensado para integrarse en Ghost, un asistente local sobre Omarchy, donde filtra correos, recordatorios, calendario y mensajes de mensajería (WhatsApp, Telegram, Signal) para surfacear únicamente lo que requiere atención. Funciona en CPU con llama-server estándar a través del endpoint `/v1/systemone`, sin generación de prosa y sin necesidad de GPU.

Su relevancia actual reside en el enfoque: en lugar de un LLM grande que redacta, un modelo pequeño y calibrado que toma decisiones binarias o de elección con umbrales de auto-acción fiables. La calibración (ECE de 0,0076 a 0,0162 según el tipo de pregunta) es el dato diferencial frente a alternativas generativas, y la omisión deliberada de cuantización Q4_K_M refleja que la precisión de las probabilidades es un requisito de diseño, no un detalle.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivado de Qwen3.5-0.8B-Base), fine-tune LoRA sobre capas lineales del language_model |
| Parametros totales | 752.393.024 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 8192 tokens (configurado en llama-server) |
| Tipos de cuantizacion | Q8_0 (por defecto, `pplx-decider`); Q8_0 text-only (`nimble`); LoRA sin fusionar (r=32, alpha=64). Q4_K_M omitido intencionadamente |
| Idiomas soportados | en (inglés) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (Q8_0), PEFT LoRA (tar.gz), SHA256SUMS |

## Arquitectura y entrenamiento

El modelo parte de labqoat/qev-0.8b, un transformer de 752 millones de parámetros derivado de Qwen3.5-0.8B-Base. El fine-tune se realizó con LoRA (r=32, alpha=64, dropout=0,05) sobre las capas lineales del language_model, con 21,6 millones de parámetros entrenables y el vision tower congelado. El entrenamiento duró 3 épocas con una pérdida compuesta `KL + 0,5 * Brier` sobre vectores completos de probabilidad suave, seguida de calibración de temperatura sobre validación y conversión a GGUF Q8_0 con `tokenizer.ggml.pre = "qwen2"`.

Los datos de entrenamiento consisten en 4.404 casos de train y 483 de validación (el texto de la model card se corta en ese punto). El modelo conserva la torre de visión del base, por lo que el GGUF por defecto es compatible con imágenes si se empareja con `mmproj-qev-0.8b-Q8_0.gguf` del repositorio del modelo base. La innovación técnica principal no es arquitectónica sino de calibración: el modelo devuelve probabilidades directamente utilizables como umbrales de auto-acción, y por eso se descarta la cuantización de 4 bits, que desplaza demasiado esas probabilidades.

## Capacidades

- Clasificación binaria (`noul`) con probabilidad calibrada, por ejemplo "¿requiere atención ahora?".
- Elección entre categorías (`choice`) con distribución de probabilidad sobre opciones definidas por el usuario (handle, fyi, dismiss, archive, junk).
- Puntuación (`score`) para ranking de relevancia.
- Triaje ambiental "For you": separa mensajes humanos reales, avisos 2FA y de seguridad, facturas y trabajo urgente, y builds fallidos de promociones, newsletters, conversaciones de grupo, recibos y phishing.
- Relevancia en tiempo de turno: selecciona qué elementos recientes importan para el mensaje que se acaba de enviar.
- Enrutamiento de carril y privacidad: decide si continuar un hilo existente o abrir un carril paralelo, y mantiene turnos personales en el modelo local mientras envía tareas de código y generales a modelos en la nube.
- Detección de inyección de prompts (4/4 bloqueados en la suite de evaluación).
- Respuesta conjunta a múltiples preguntas en un solo pase (build text-only `nimble`).
- Compatibilidad con imágenes mediante el proyector multimodal del modelo base.
- Sin generación de prosa: no produce texto libre, solo decisiones estructuradas.

## Casos de uso

- Triaje de bandeja de entrada: el modelo recibe remitente, asunto y snippet de cada correo y devuelve probabilidades para `needs_attention` y `action`, permitiendo archivar o descartar automáticamente con umbrales fiables gracias a su ECE de 0,0076 en `choice`. Los 60/60 casos de la suite de triaje con 0 falsos archivados respaldan este uso.
- Filtrado de notificaciones en mensajería: procesa mensajes de WhatsApp, Telegram o Signal para distinguir conversación humana de ruido de grupo, recibos o promociones, con latencia de 1,42 s para el triaje completo de 6 preguntas en CPU.
- Guardrail contra inyección de prompts: clasifica entradas sospechosas antes de pasarlas a un modelo mayor, bloqueando intentos de manipulación sin coste de GPU.
- Enrutamiento local/nube con privacidad: decide si un turno debe quedarse en el modelo local (personal/privado) o enviarse a un modelo en la nube (código, tareas generales), con 0 fugas de privacidad en los 60 casos de la suite de enrutamiento.
- Gestión de hilos conversacionales: determina si un mensaje continúa el hilo activo o inicia un carril paralelo, con 493 ms de mediana para 2 preguntas de enrutamiento en M1 Max.
- Asistente on-device en portátiles sin GPU: al residir en ~1,1 GB de RAM y ejecutarse con `-ngl 0`, cabe en cualquier equipo con CPU moderna, incluidos portátiles de gama baja.
- Prefiltro en pipelines de agentes: reduce el volumen de contexto que se envía a modelos grandes descartando elementos irrelevantes con un modelo de 752 M de parámetros.

## Benchmarks y rendimiento

Evaluación sobre 200 casos held-out vía `llama-server /v1/systemone` en CPU, sin solapamiento con datos de entrenamiento ni datos personales:

| Suite | qev-0.8b sin ajustar (Q8_0) | ghost-decision-0.8b (Q8_0) | Notas |
|---|---:|---:|---|
| Triaje ambiental For you (60 casos, 6 preguntas) | 22/60 | 60/60 | 0 falsos archivados, 0 falsos bloqueos, 4/4 inyecciones bloqueadas |
| Relevancia en tiempo de turno (20 casos, 2 preguntas) | 8/20 | 20/20 | 100% de acierto |
| Enrutamiento de carril y local/nube (60 casos, 2 preguntas) | 33/60 (1 fuga de privacidad) | 59/60 (60/60 efectivo) | 0 fugas de privacidad |
| Replay general System One (20 casos) | 18/20 | 18/20 | Sin olvido en tareas generales |
| Redacción de prompt legacy (40 casos) | 19/40 | 39/40 | 0 errores críticos |
| Total | 100/200 (50,0%) | 196/200 (98,0%) | 140/140 (100%) de precisión efectiva en Ghost |

Calibración (ECE con escalado de temperatura): 0,0076 (`choice`), 0,0162 (`noul`), 0,0115 (`score`) en modo de pregunta única con T = 1,02, 1,06, 1,02; 0,0111, 0,0113, 0,0072 en modo conjunto con T = 1,00, 1,04, 1,02.

Rendimiento en Apple Silicon M1 Max (CPU `-ngl 0 -t 6`, contexto 8192): 493 ms de mediana para enrutamiento de carril/privacidad con 2 preguntas; 1,42 s de mediana para el triaje completo For you con 6 preguntas. Memoria residente en CPU: ~1,1 GB.

## Requisitos de hardware

- VRAM: no requiere GPU; inferencia en CPU con ~1,1 GB de RAM residente.
- GPU recomendadas: no aplica (diseñado para `-ngl 0`); puede ejecutarse en cualquier GPU compatible con llama.cpp si se desea, sin datos publicados de speedup.
- Cabe en cualquier consumer GPU y en CPU de portátiles; el límite práctico es la RAM del sistema, no la VRAM.
- Despliegue: llama-server (llama.cpp b12977 / v1.1.1 o superior) con el endpoint `/v1/systemone`; integración nativa vía `ghost setup`, que instala un servicio de usuario en `127.0.0.1:9932`.
- Latencia: 493 ms (2 preguntas) y 1,42 s (6 preguntas) de mediana en M1 Max; throughput no publicado.
- Contexto de ejecución recomendado: `-c 8192`.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ghost-decision-0.8b | 752 M | 8192 | Clasificación y decisión calibrada, sin prosa | Apache-2.0 | GGUF + LoRA en HF |
| labqoat/qev-0.8b (base) | ~0,8 B | no disponible | System One genérico (choice, noul, score) | Apache-2.0 | GGUF en HF |
| Qwen3.5-0.8B-Base (raíz) | ~0,8 B | no disponible | LLM generativo base | no disponible en la información | HF |

No se dispone de datos de benchmarks de modelos comparables de la misma categoría (clasificadores de decisión calibrados de menos de 1 GB) en la información proporcionada.

## Limitaciones y advertencias

- Solo soporta inglés (`language: en`); no hay evidencia de funcionamiento en castellano ni en otros idiomas.
- No genera prosa: no puede usarse como chatbot ni para redacción; su salida son decisiones estructuradas.
- La cuantización Q4_K_M se omite deliberadamente porque desplaza las probabilidades calibradas; usar cuantizaciones más agresivas invalida los umbrales de auto-acción.
- Riesgo de alucinación en el sentido generativo no aplica, pero sí existe riesgo de clasificación errónea en dominios alejados de los datos de entrenamiento (4.404 casos sintéticos), especialmente en jerga, idiomas distintos del inglés o formatos de mensaje no vistos.
- La suite de evaluación es de 200 casos; el rendimiento en producción real puede diferir, y el único fallo estricto en enrutamiento (59/60) indica que los umbrales deben validarse en el dominio concreto.
- El modelo depende de la API `/v1/systemone` de llama-server; requiere llama.cpp b12977 o superior.
- Licencia Apache-2.0 permite uso comercial, pero el modelo base y la raíz Qwen3.5 deben verificarse por separado (la licencia de la raíz no se detalla en la información disponible).
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: ecosistema y soporte comunitario muy limitados.

## Enlaces

- Hugging Face: https://huggingface.co/ferdous/ghost-decision-0.8b-GGUF
- Modelo base: https://huggingface.co/labqoat/qev-0.8b
- GGUF del modelo base (proyector multimodal): https://huggingface.co/labqoat/qev-0.8b-GGUF
- Repositorio de Ghost: https://github.com/ferdousbhai/ghost
- Modelo raíz: https://huggingface.co/Qwen/Qwen3.5-0.8B-Base
