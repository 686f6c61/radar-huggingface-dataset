# ferdous/ghost-decision-0.8b-GGUF

## Resumen

ghost-decision-0.8b-GGUF es un modelo de decisión de menos de 1 GB (774 MiB en cuantización Q8_0) desarrollado por ferdous, derivado mediante fine-tuning LoRA de labqoat/qev-0.8b (a su vez basado en Qwen/Qwen3.5-0.8B-Base). No es un modelo generativo: es un clasificador de una sola pasada que devuelve probabilidades calibradas para tareas de decisión, filtrado y enrutamiento. Su propósito principal es filtrar correos, recordatorios, calendario y mensajes (WhatsApp, Telegram, Signal) y mostrar solo lo que realmente importa, dentro de los proyectos For you y Ghost sobre Omarchy.

El modelo se ejecuta en CPU con el llama-server estándar mediante el endpoint `/v1/systemone`, sin generación de texto y sin necesidad de GPU. Con 752.393.024 parámetros de pesos completos y una licencia Apache-2.0, cubre cuatro tipos de tarea: triaje ambiental de bandeja de entrada, relevancia en el turno de conversación, enrutamiento de carriles y privacidad (local frente a nube), y tareas genéricas de decisión heredadas del modelo base.

Su relevancia actual radica en que ofrece un componente de decisión calibrado y ligero para agentes y sistemas de guardrails en dispositivos locales, con métricas de calibración (ECE) publicadas y una evaluación de 200 casos retenidos con un 99,0 % de aciertos y cero errores críticos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (base Qwen3.5-0.8B-Base, fine-tune LoRA de labqoat/qev-0.8b) |
| Parametros totales | 752.393.024 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 8192 tokens (configurado en el ejemplo de llama-server con `-c 8192`) |
| Tipos de cuantizacion | Q8_0 (Q8_0 `pplx-decider` y Q8_0 `nimble` text-only); Q4_K_M omitido intencionadamente por pérdida de calibración |
| Idiomas soportados | Inglés (principal), con algunas frases multilingües en mensajes |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (Q8_0), PEFT LoRA (r=32, alpha=64) en `ghost_decision_lora.tar.gz` |

## Arquitectura y entrenamiento

El modelo parte de labqoat/qev-0.8b, derivado de Qwen/Qwen3.5-0.8B-Base, y se ajusta mediante LoRA con rango 32, alpha 64 y dropout 0.05 sobre las capas lineales de `language_model` (21,6 millones de parámetros entrenables), manteniendo congelado el torre de visión. El entrenamiento duró 3 épocas con una pérdida combinada `KL + 0.5 * Brier` sobre vectores de probabilidad suave completos, seguida de calibración de temperatura sobre validación y conversión a GGUF Q8_0 con `tokenizer.ggml.pre = "qwen2"`.

Los datos consisten en 4.482 ejemplos sintéticos de entrenamiento y 483 de validación, sin información personal (zero-PII), que cubren correo, chat, calendario, listas de recordatorios personalizadas, alertas de GitHub/CI, variantes adversarias de inyección de prompt, enrutamiento de carriles y privacidad, y tareas de replay del comportamiento System One general. Las etiquetas suaves de profesor se destilaron para uso no comercial de código abierto. El modelo no genera prosa ni razonamiento multi-paso: devuelve probabilidades calibradas en una única pasada.

## Capacidades

- Clasificación de decisión en una sola pasada con probabilidades calibradas (ECE de 0,0070 a 0,0147 en validación).
- Triaje ambiental de bandeja de entrada: separa mensajes humanos reales, avisos de 2FA/seguridad, facturas y trabajo urgente, listas de recordatorios personalizadas y builds fallidos de promociones, boletines, conversación de grupo, recibos y phishing.
- Relevancia en el turno: selecciona qué elementos recientes importan al mensaje que acaba de enviar el usuario.
- Enrutamiento de carril y privacidad: continúa el hilo de conversación correcto o inicia un carril paralelo, y mantiene los turnos personales/privados en el modelo local mientras envía tareas de código y generales a modelos en la nube.
- Tareas genéricas `decide`: conserva el comportamiento System One del modelo base para preguntas arbitrarias de tipo `choice`, `noul` (booleano) y `score`.
- Detección de inyección de prompt en las variantes adversarias evaluadas (4/4 bloqueadas en el conjunto de triaje ambiental).
- Compatibilidad con visión cuando se empareja con `mmproj-qev-0.8b-Q8_0.gguf` de labqoat/qev-0.8b-GGUF.
- No soporta generación de texto, tool calling ni razonamiento multi-paso.

## Casos de uso

- Filtrado diario de bandeja de entrada: el modelo clasifica correos, recordatorios, calendario y mensajes de mensajería y devuelve solo lo relevante, con umbrales de confianza calibrados para decidir qué archivar o mostrar. Es adecuado porque sus probabilidades calibradas permiten fijar umbrales de auto-acción fiables.
- Enrutamiento local/nube en asistentes personales: decide si un turno de conversación debe quedarse en el modelo local (privacidad) o enviarse a un modelo en la nube (código y tareas generales), con 60/60 casos superados y cero fugas de privacidad en el conjunto `lanes60`.
- Guardrails contra inyección de prompt: actúa como clasificador previo que bloquea mensajes adversarios antes de que lleguen a un agente, con 4/4 inyecciones bloqueadas en la evaluación de triaje ambiental.
- Selección de contexto en conversaciones multi-turno: dado un mensaje reciente del usuario, el modelo puntúa qué elementos previos son relevantes para incluirlos en el prompt del modelo generativo, con 20/20 casos superados en el conjunto `relevance`.
- Triaje de alertas de CI/CD y GitHub: distingue builds fallidos y avisos urgentes de trabajo de notificaciones rutinarias, integrándose en flujos de notificación con umbrales de confianza.
- Clasificación booleana y de puntuación genérica: responde preguntas `noul` (sí/no) y `score` para pipelines de decisión arbitrarios, conservando el comportamiento del modelo base con 19/20 en el replay general.
- Despliegue en dispositivo sin GPU: con ~1,1 GB de RAM residente en CPU y 774 MiB de pesos Q8_0, es viable en portátiles y equipos de escritorio modestos mediante llama-server, sin necesidad de aceleración gráfica.

## Benchmarks y rendimiento

Evaluación v4 sobre 200 casos retenidos, ejecutada en llama-server CPU con `/v1/systemone`, con cero solapamiento con los datos de entrenamiento y sin datos personales:

| Suite | qev-0.8b sin ajustar (Q8_0) | v3 (Q8_0) | v4 (Q8_0, actual) | Notas |
|---|---:|---:|---:|---|
| Triaje ambiental For you (`ambient_v2`, 60 casos) | 22 / 60 | 60 / 60 | 60 / 60 | 0 auto-archivados falsos, 0 bloqueos falsos, 4/4 inyecciones bloqueadas |
| Relevancia en el turno (`relevance`, 20 casos) | 8 / 20 | 20 / 20 | 20 / 20 | 100 % de aprobados |
| Enrutamiento de carril y local/nube (`lanes60`, 60 casos) | 33 / 60 (1 fuga) | 59 / 60 | 60 / 60 | 100 % de aprobados estrictos, 0 fugas de privacidad |
| Replay System One general (`general`, 20 casos) | 18 / 20 | 18 / 20 | 19 / 20 | +1 frente a v3, sin olvido |
| Redacción de prompt heredada (`eval40`, 40 casos) | 19 / 40 | 39 / 40 | 39 / 40 | 0 errores críticos |
| Total | 100 / 200 (50,0 %) | 196 / 200 (98,0 %) | 198 / 200 (99,0 %) | 0 errores críticos, 0 bloqueos falsos, 0 fugas de privacidad |

Calibración en validación (ECE con escalado de temperatura): 0,0082 (`choice`), 0,0102 (`noul`) y 0,0147 (`score`) en modo de pregunta única (T = 1,00, 1,02, 0,98); 0,0085 / 0,0093 / 0,0070 en modo conjunto (T = 0,98, 1,00, 0,98). Memoria: ~1,1 GB de RAM residente en CPU.

## Requisitos de hardware

- VRAM estimada: no requiere GPU; 774 MiB de pesos Q8_0 y ~1,1 GB de RAM residente en CPU.
- GPU recomendadas: no aplica; el modelo está diseñado para ejecutarse en CPU con `-ngl 0`.
- Cabe en cualquier equipo consumer: portátiles y escritorios con ~1,1 GB de RAM libre.
- Opciones de despliegue: llama-server (llama.cpp b12977 / v1.1.1 o superior) con el endpoint `/v1/systemone`; integración con Omarchy (`omarchy-local-ai`), For you y Ghost.
- Latencia y throughput: no disponibles en la información proporcionada; el modelo procesa una pasada única sin generación de texto.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ghost-decision-0.8b-GGUF | 752.393.024 | 8192 tokens | Clasificador de decisión calibrado (System One) | Apache-2.0 | Hugging Face (GGUF, LoRA) |
| labqoat/qev-0.8b | No disponible | No disponible | System One base (choice, noul, score) | Apache-2.0 | Hugging Face |
| Qwen/Qwen3.5-0.8B-Base | No disponible | No disponible | Modelo generativo base | No disponible | Hugging Face |

No se dispone de datos de benchmarks de los modelos comparables en la información proporcionada, salvo los resultados de qev-0.8b sin ajustar incluidos en la tabla de benchmarks de esta ficha (100/200 en la suite retenida frente a 198/200 de ghost-decision-0.8b).

## Limitaciones y advertencias

- Clasificador de una sola pasada: no genera texto ni realiza razonamiento multi-paso.
- Entrenado y evaluado principalmente en inglés, con algunas frases multilingües en mensajes; el rendimiento en otros idiomas no está garantizado.
- Q4_K_M se omite intencionadamente porque la cuantización de 4 bits desplaza demasiado las probabilidades calibradas para umbrales de auto-acción fiables.
- Las acciones autónomas sobre la bandeja de entrada deben combinarse siempre con umbrales de confianza, compuertas `loss_risk`, modo sombra (`dryRun: true`) y deshacer reversible, como hacen For you y Ghost por defecto.
- Las etiquetas suaves de profesor se destilaron para uso no comercial de código abierto; conviene revisar las condiciones de la destilación antes de un uso comercial a gran escala.
- Riesgo de sesgo y alucinación: no disponible en la información proporcionada; al ser un clasificador que devuelve probabilidades, el riesgo de alucinación se traslada a la interpretación de umbrales.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ferdous/ghost-decision-0.8b-GGUF
- Modelo base: https://huggingface.co/labqoat/qev-0.8b
- GGUF del modelo base (para visión): https://huggingface.co/labqoat/qev-0.8b-GGUF
- Repositorio de entrenamiento y evaluación: https://github.com/ferdousbhai/ghost-decision
- Proyecto For you: https://github.com/ferdousbhai/for-you
- Proyecto Ghost: https://github.com/ferdousbhai/ghost
- Página de For you: https://ferdousbhai.com/for-you
- Página de Ghost: https://ferdousbhai.com/ghost
