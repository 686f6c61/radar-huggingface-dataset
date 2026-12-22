# ferdous/ghost-decision-0.8b-GGUF

## Resumen

ghost-decision-0.8b-GGUF es un modelo de decisión local de menos de 1 GB (774 MiB en cuantización Q8_0) desarrollado por el usuario ferdous, afinado mediante LoRA sobre el modelo base labqoat/qev-0.8b (derivado a su vez de Qwen/Qwen3.5-0.8B-Base). Su propósito no es generar texto, sino actuar como clasificador calibrado de una sola pasada que devuelve probabilidades para tareas de triaje, enrutado y filtrado: separa mensajes humanos reales de promociones o phishing, decide qué elementos recientes son relevantes para el turno actual, elige el hilo o carril de conversación adecuado y enruta tareas privadas a modelos locales frente a tareas de código o generales a modelos en la nube.

El modelo está diseñado para ejecutarse en CPU con llama-server estándar (endpoint /v1/systemone), sin necesidad de GPU, y forma parte del ecosistema de las aplicaciones For you y Ghost sobre Omarchy. Con 752.393.024 parámetros de pesos y una ventana de contexto de 8192 tokens configurada en el quickstart, es relevante ahora porque demuestra que un modelo de decisión sub-1 GB puede lograr un 99,0% de acierto en una suite de evaluación de 200 casos con calibración muy ajustada (ECE entre 0,007 y 0,015), lo que lo hace apto para umbrales de auto-acción fiables en dispositivos de consumo.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer (base Qwen/Qwen3.5-0.8B-Base vía labqoat/qev-0.8b); clasificador de una pasada con cabeza de decisión |
| Parámetros totales | 752.393.024 |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | 8192 tokens (configurado en el quickstart con -c 8192) |
| Tipos de cuantización | Q8_0 (por defecto); Q4_K_M omitido intencionadamente por degradar la calibración |
| Idiomas soportados | Inglés (en); algunas frases multilingües en los datos de entrenamiento |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (Q8_0), PEFT LoRA sin fusionar (r=32, alpha=64) en tar.gz |

## Arquitectura y entrenamiento

El modelo es un fine-tune LoRA (r=32, alpha=64, dropout=0.05, 21,6 millones de parámetros entrenables) aplicado únicamente a las capas lineales de language_model del base labqoat/qev-0.8b, con el vision tower congelado. Se entrenó durante 3 épocas con una pérdida combinada KL + 0,5 * Brier sobre vectores de probabilidad suaves completos, seguida de calibración de temperatura sobre validación y conversión a GGUF Q8_0 con tokenizer.ggml.pre = "qwen2". El base qev-0.8b es a su vez un derivado de Qwen/Qwen3.5-0.8B-Base, lo que aporta la arquitectura transformer subyacente y la compatibilidad con el proyector multimodal mmproj-qev-0.8b-Q8_0.gguf para imágenes.

Los datos de entrenamiento consisten en 4.482 ejemplos sintéticos de entrenamiento y 483 de validación, sin PII, que cubren correo, chat, calendario, listas de recordatorios personalizadas, alertas de GitHub/CI, variantes adversarias de inyección de prompt, enrutado de carriles/privacidad y tareas generales de replay del comportamiento System One. No se usaron datos privados de usuarios. Las etiquetas suaves del profesor se destilaron para uso no comercial de código abierto. La innovación destacable es el uso de probabilidades calibradas en una sola pasada (sin generación de prosa ni razonamiento multi-paso) con ECE de validación de 0,0082 (choice), 0,0102 (noul) y 0,0147 (score) en modo de pregunta única.

## Capacidades

- Clasificación calibrada de una sola pasada: devuelve probabilidades para preguntas de tipo choice, noul (booleano) y score.
- Triaje de bandeja de entrada ("For you"): distingue mensajes humanos reales, avisos de 2FA/seguridad, facturas o trabajo urgente, listas de recordatorios personalizadas y builds fallidos de promociones, newsletters, charla de grupo, recibos y phishing.
- Relevancia por turno: selecciona qué elementos recientes importan respecto al mensaje que acaba de enviar el usuario.
- Enrutado de carril y privacidad: decide si continuar un hilo existente o abrir un carril paralelo, y mantiene los turnos personales/privados en el modelo local mientras envía tareas de código y generales a modelos en la nube.
- Detección de inyección de prompt: bloquea 4/4 casos adversariales en la suite ambient_v2.
- Compatibilidad con visión: el GGUF Q8_0 por defecto es compatible con texto e imágenes si se empareja con el mmproj de labqoat/qev-0.8b-GGUF.
- Modo conjunto (build nimble): el archivo text-Q8_0 responde varias preguntas a la vez en una sola pasada con pesos y precisión idénticos.
- Ejecución en CPU sin GPU mediante llama-server (/v1/systemone) y soporte de tool calling/agentes a través de los umbrales de confianza y el enrutado que consumen las aplicaciones cliente.
- No genera texto ni realiza razonamiento multi-paso.

## Casos de uso

- Triaje automático de correo y mensajería: el modelo procesa cada correo, recordatorio o mensaje de WhatsApp/Telegram/Signal y devuelve una probabilidad calibrada de que sea relevante, permitiendo archivar promociones o bloquear phishing con umbrales de confianza y modo sombra (dryRun: true) antes de actuar.
- Filtrado de notificaciones en el dispositivo: al ejecutarse en CPU con ~1,1 GB de RAM residente, puede filtrar notificaciones en tiempo real en un portátil o equipo de escritorio sin GPU, integrándose en el ecosistema Omarchy mediante omarchy models use ghost-decision-0.8b.
- Enrutado de privacidad en asistentes personales: decide si un turno debe quedarse en el modelo local (contenido personal o privado) o enviarse a un modelo en la nube (código o tareas generales), evitando fugas de datos; la suite lanes60 reporta 0 fugas de privacidad.
- Gestión de hilos de conversación en agentes: el modelo elige entre continuar el hilo actual o abrir un carril paralelo, lo que permite a un asistente multi-carril mantener contexto sin mezclar conversaciones.
- Detección de inyección de prompt en pipelines de agentes: como guardrail previo a la ejecución de herramientas, clasifica entradas adversariales y bloquea intentos de manipulación antes de que lleguen al modelo generativo.
- Clasificación de alertas de CI/CD y GitHub: distingue builds fallidos y avisos de seguridad de ruido (recibos, newsletters), lo que permite escalar solo las alertas que requieren acción humana.
- Relevancia contextual en asistentes de escritorio: dado el mensaje recién enviado por el usuario, selecciona qué correos, recordatorios o eventos de calendario recientes son pertinentes para incluirlos en el contexto del modelo generativo.

## Benchmarks y rendimiento

Evaluación v4 sobre suite retenida de 200 casos, ejecutada con llama-server en CPU (/v1/systemone), sin solapamiento con datos de entrenamiento ni datos personales:

| Suite | qev-0.8b sin ajustar (Q8_0) | v3 (Q8_0) | v4 (Q8_0, actual) | Notas |
|---|---:|---:|---:|---|
| Triaje ambiental For you (ambient_v2, 60 casos) | 22 / 60 | 60 / 60 | 60 / 60 | 0 auto-archivados falsos, 0 bloqueos falsos, 4/4 inyecciones bloqueadas |
| Relevancia por turno (relevance, 20 casos) | 8 / 20 | 20 / 20 | 20 / 20 | 100% de acierto |
| Enrutado de carril y local/nube (lanes60, 60 casos) | 33 / 60 (1 fuga) | 59 / 60 | 60 / 60 | 100% de acierto estricto, 0 fugas de privacidad |
| Replay general System One (general, 20 casos) | 18 / 20 | 18 / 20 | 19 / 20 | +1 respecto a v3, 0 olvido |
| Redacción heredada de prompt (eval40, 40 casos) | 19 / 40 | 39 / 40 | 39 / 40 | 0 errores críticos |
| Total | 100 / 200 (50,0%) | 196 / 200 (98,0%) | 198 / 200 (99,0%) | 0 errores críticos, 0 bloqueos falsos, 0 fugas de privacidad |

Calibración (ECE con escalado de temperatura): 0,0082 (choice), 0,0102 (noul) y 0,0147 (score) en modo de pregunta única (T = 1,00, 1,02, 0,98); 0,0085 / 0,0093 / 0,0070 en modo conjunto (T = 0,98, 1,00, 0,98). Memoria: ~1,1 GB de RAM residente en CPU.

## Requisitos de hardware

- VRAM estimada: no requiere GPU; ejecución en CPU con ~1,1 GB de RAM residente.
- GPU recomendadas: no aplica para el caso de uso previsto (CPU); cualquier GPU con soporte llama.cpp podría ejecutarlo, pero no es necesario.
- Cabe en GPU de consumo: sí, en cualquier GPU con al menos ~1 GB de VRAM libre, aunque el diseño apunta a CPU.
- Opciones de despliegue: llama-server (requiere llama.cpp b12977 / v1.1.1 o superior) con -ngl 0 -c 8192 --no-webui; integración con Omarchy (omarchy-local-ai) y con las aplicaciones For you y Ghost en 127.0.0.1:9932.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ghost-decision-0.8b-GGUF | 752.393.024 | 8192 | Clasificador calibrado de decisión (triaje, enrutado, guardrails) | Apache-2.0 | GGUF Q8_0 + LoRA PEFT en Hugging Face |
| labqoat/qev-0.8b (base) | ~0,8B | no disponible | System One: choice, noul, score | Apache-2.0 | GGUF y pesos en Hugging Face |
| Qwen/Qwen3.5-0.8B-Base (origen) | ~0,8B | no disponible | Modelo de lenguaje generativo base | Apache-2.0 | Pesos en Hugging Face |
| Modelos generativos de ~0,8B (p. ej. Qwen3.5-0.8B instruct) | ~0,8B | no disponible | Generación de texto y razonamiento | Apache-2.0 | Pesos y GGUF en Hugging Face |

La diferencia clave frente a los modelos generativos de tamaño similar es que ghost-decision no produce texto: devuelve probabilidades calibradas en una sola pasada con ECE inferior a 0,015, lo que permite umbrales de auto-acción fiables. Frente a su base qev-0.8b, mejora el total de la suite de 100/200 a 198/200.

## Limitaciones y advertencias

- Clasificador de una sola pasada: no genera texto ni realiza razonamiento multi-paso; no debe usarse como modelo conversacional.
- Entrenado y evaluado principalmente en inglés, con algunas frases multilingües en los datos; el rendimiento en otros idiomas no está garantizado.
- Riesgo de alucinación no aplica en el sentido generativo, pero sí existe riesgo de clasificación errónea en dominios fuera de la distribución de entrenamiento (correo, chat, calendario, alertas CI, enrutado).
- La cuantización Q4_K_M se omite intencionadamente porque desplaza las probabilidades calibradas y rompe los umbrales de auto-acción; usar Q8_0 para producción.
- Las acciones autónomas sobre la bandeja de entrada deben combinarse siempre con umbrales de confianza, compuertas loss_risk, modo sombra (dryRun: true) y Undo reversible, tal como hacen For you y Ghost por defecto.
- Las etiquetas suaves del profesor se destilaron para uso no comercial de código abierto; verificar la procedencia de los datos si se reutiliza el modelo en contextos comerciales, aunque la licencia declarada es Apache-2.0.
- Requiere llama.cpp b12977 (v1.1.1) o superior para el endpoint /v1/systemone.

## Enlaces

- Hugging Face: https://huggingface.co/ferdous/ghost-decision-0.8b-GGUF
- Modelo base: https://huggingface.co/labqoat/qev-0.8b
- GGUF del base con proyector multimodal: https://huggingface.co/labqoat/qev-0.8b-GGUF
- Repositorio de entrenamiento y evaluación: https://github.com/ferdousbhai/ghost-models/tree/main/decision
- Aplicación For you: https://github.com/ferdousbhai/for-you
- Aplicación Ghost: https://github.com/ferdousbhai/ghost
- Página de For you: https://ferdousbhai.com/for-you
- Página de Ghost: https://ferdousbhai.com/ghost
