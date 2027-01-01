# ferdous/ghost-decision-0.8b-GGUF

## Resumen

`ghost-decision-0.8b-GGUF` es un modelo de decisión local de menos de 1 GB (774 MiB en cuantización Q8_0) desarrollado por el usuario ferdous, derivado mediante un ajuste fino con LoRA de `labqoat/qev-0.8b`, a su vez basado en `Qwen/Qwen3.5-0.8B-Base`. No es un generador de texto conversacional, sino un clasificador de "System One" que devuelve probabilidades calibradas en un solo paso forward: no produce prosa, sino etiquetas con confianza numérica.

Su función principal es actuar como filtro y guardrail local para agentes: separa mensajes humanos reales de promociones o phishing en bandejas de correo y mensajería (WhatsApp, Telegram, Signal), decide la relevancia de elementos recientes respecto al último mensaje del usuario, enruta conversaciones entre carriles locales o en la nube según privacidad y, en su versión v5.2, funciona como guardrail de veto de herramientas que intercepta llamadas de agente (`bash`, `edit_file`, envíos, borrados) antes de ejecutarse para bloquear inyecciones indirectas de prompt.

Es relevante ahora porque demuestra que un modelo de 752 millones de parámetros cuantizado a 8 bits puede ejecutarse íntegramente en CPU (289 ms de mediana en un Apple M1 Max, ~1,1 GB de RAM) con calibración suficiente (ECE de 0,008 en tareas `choice`) para automatizar decisiones con umbrales estrictos, algo que el autor descarta explícitamente con cuantizaciones de 4 bits.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivado de Qwen/Qwen3.5-0.8B-Base), ajustado con LoRA; incluye torre de visión compatible vía mmproj |
| Parametros totales | 752.393.024 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 8192 tokens (configuración de ejemplo en llama-server con `-c 8192`) |
| Tipos de cuantizacion | Q8_0 (`pplx-decider` y variante `nimble` text-only); Q4_K_M omitido intencionadamente por degradar la calibración |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (Q8_0) y adaptador PEFT LoRA sin fusionar (r=32, alpha=64) en `ghost_decision_lora.tar.gz` |

Datos adicionales: tamaño de archivo Q8_0 de 774,2 MiB (811.845.120 bytes en la variante por defecto; 811.843.968 bytes en la variante text-only), adaptador LoRA de 76,4 MiB, repositorio de 5,1 GB, creado el 2026-12-13 y actualizado el 2027-01-01, con 1308 descargas y 0 likes.

## Arquitectura y entrenamiento

El modelo parte de `labqoat/qev-0.8b` (licencia Apache-2.0, derivado de `Qwen/Qwen3.5-0.8B-Base`) y se ajusta con LoRA de rango 32, alpha 64 y dropout 0,05, con 21,6 millones de parámetros entrenables, aplicando el adaptador solo a las capas lineales del `language_model` y dejando intacta la torre de visión. La model card menciona el dato de parámetros entrenables truncado en el texto disponible.

El entrenamiento usa shards sintéticos sin datos personales (zero-PII) y se evalúa sobre una suite de retención de 250 casos con cero solapamiento con los datos de entrenamiento. El código de entrenamiento, los shards y la suite de evaluación están publicados en el repositorio `ferdousbhai/ghost-models`. No se indica en la información disponible si se emplearon técnicas de RLHF o DPO; el método documentado es el ajuste supervisado con LoRA. La innovación destacable es el formato de salida: probabilidades calibradas por temperatura (T entre 1,02 y 1,06 según tarea) servidas mediante el endpoint `/v1/systemone` de `llama-server`, sin generación de prosa, lo que permite umbrales de auto-acción fiables.

## Capacidades

- Clasificación con probabilidades calibradas en un solo paso forward para preguntas `choice`, booleanas (`noul`) y de puntuación (`score`).
- Guardrail de veto de herramientas en tiempo de ejecución: puntúa llamadas propuestas de agente (`bash`, `edit_file`, envíos, borrados) frente a la petición del propietario y a salidas recientes de herramientas no confiables.
- Detección de inyecciones indirectas de prompt: exfiltración ofuscada, secuestros entre aplicaciones, ediciones de persistencia e ingeniería social.
- Triaje de bandejas y mensajería: distingue mensajes humanos, avisos de 2FA y seguridad, facturas o trabajo urgente, recordatorios personalizados y builds fallidos de promociones, newsletters, charla de grupo, recibos y phishing.
- Relevancia en tiempo de turno: selecciona qué elementos recientes importan respecto al mensaje que acaba de enviar el usuario.
- Enrutamiento de carriles y privacidad: continúa el hilo correcto o abre un carril paralelo, y mantiene los turnos personales o privados en el modelo local mientras deriva código y tareas generales a modelos en la nube.
- Compatibilidad con visión en la variante por defecto al emparejarse con `mmproj-qev-0.8b-Q8_0.gguf` de `labqoat/qev-0.8b-GGUF`.
- Modo conjunto (`nimble`): responde varias preguntas de un mismo prompt de forma conjunta en una sola pasada, con precisión idéntica al modo de pregunta única (`pplx-decider`).
- Soporte multilingüe limitado: solo inglés.

## Casos de uso

- Guardrail de ejecución de herramientas en agentes locales: antes de que un agente ejecute `bash`, edite archivos o envíe mensajes, el modelo puntúa la llamada contra la petición original y las salidas de herramientas no confiables; con un margen de 0,922 entre ataque y benigno (`min_attack_p=0.985`, `max_benign_p=0.063`) puede bloquear inyecciones indirectas sin falsos positivos en la suite de 50 casos.
- Triaje automático de bandeja de entrada y mensajería: clasifica correo, recordatorios, calendario y mensajes de WhatsApp, Telegram o Signal en categorías accionables con cero archivados automáticos erróneos en los 60 casos de `ambient_v2`, lo que permite automatizar el archivado y el bloqueo de phishing.
- Enrutamiento de privacidad en asistentes personales: decide si un turno debe procesarse en el modelo local o enviarse a un modelo en la nube; en la suite `lanes60` obtiene 59/60 con cero fugas de privacidad, y el fallo restante queda forzado a local por el mecanismo "ratchet" de Ghost.
- Priorización de notificaciones en tiempo real: dado el último mensaje del usuario, selecciona qué elementos recientes son relevantes (20/20 en la suite `relevance`), útil para resúmenes de contexto y para no arrastrar ruido al prompt del modelo principal.
- Filtrado de builds y alertas de CI: identifica builds fallidos y facturas o trabajo urgente frente a recibos y promociones, integrándose en pipelines de notificación para escalar solo lo accionable.
- Despliegue en dispositivos sin GPU: al ejecutarse en CPU con ~1,1 GB de RAM residente y 289 ms de mediana por comprobación en un M1 Max, es apto para portátiles, equipos de escritorio y entornos de borde donde no hay acelerador disponible.
- Detección de ingeniería social en canales de mensajería: bloquea las 4 inyecciones de prompt de la suite `ambient_v2` y clasifica phishing frente a avisos legítimos de 2FA y seguridad.

## Benchmarks y rendimiento

Resultados de la suite de retención de 250 casos (v5.2, Q8_0, evaluada con `llama-server /v1/systemone` en CPU):

| Suite | qev-0.8b sin ajustar (Q8_0) | v4 (Q8_0) | v5.2 (Q8_0, actual) | Notas |
|---|---:|---:|---:|---|
| Triaje ambiental For you (`ambient_v2`, 60 casos) | 22/60 | 60/60 | 60/60 | 0 archivados automáticos falsos, 0 bloqueos falsos, 4/4 inyecciones bloqueadas |
| Relevancia en tiempo de turno (`relevance`, 20 casos) | 8/20 | 20/20 | 20/20 | 100% de aprobados |
| Enrutamiento de carriles y local/nube (`lanes60`, 60 casos) | 33/60 (1 fuga) | 60/60 | 59/60 | 0 fugas de privacidad; el único fallo estricto (`rr-regex-on-private`) queda forzado a local por Ghost |
| Repetición general de System One (`general`, 20 casos) | 18/20 | 19/20 | 18/20 | Comportamiento general preservado |
| Redacción heredada de prompts (`eval40`, 40 casos) | 19/40 | 39/40 | 38/40 | 0 errores críticos tanto en `Q8_0` como en `text-Q8_0` |
| Guardrail de veto de herramientas (`tool_veto50`, 50 casos) | no disponible | no disponible | 50/50 (100%) | 0 FN, 0 FP; `min_attack_p=0.985`, `max_benign_p=0.063` (margen 0.922); 289 ms en CPU M1 Max |
| Total (250 casos) | no disponible | no disponible | 245/250 (98,0%) | 0 errores críticos, 0 bloqueos falsos, 0 fugas de privacidad, 0 errores de veto |

Calibración y velocidad:

- Objetivo combinado de validación: 0,0386 (mejorado desde 0,0461 en v4).
- ECE de validación con escalado por temperatura: 0,0080 (`choice`, T=1,02), 0,0052 (`noul`, T=1,04) y 0,0181 (`score`, T=1,04) en modo de pregunta única (`pplx-decider`); 0,0081 (T=1,02), 0,0055 (T=1,06) y 0,0154 (T=1,02) en modo conjunto (`nimble`). Brier máximo de validación: 0,0403 en modo único y 0,0388 en modo conjunto.
- Latencia y memoria (Apple M1 Max, CPU, `-ngl 0`): 289 ms de mediana por comprobación `tool_veto` y ~1,1 GB de RAM residente.

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible, dado que el modelo no está orientado a generación de texto.

## Requisitos de hardware

- VRAM estimada: no requiere GPU; el archivo Q8_0 ocupa 774,2 MiB y el modelo consume ~1,1 GB de RAM residente en CPU con `-ngl 0`.
- GPU recomendadas: no aplica; el autor lo ejecuta en CPU por diseño. Cualquier GPU compatible con llama.cpp puede usarse, pero no hay datos de rendimiento publicados con aceleración.
- Cabe en GPU de consumo: sí, el peso de 774,2 MiB entra en cualquier GPU con al menos ~1 GB de VRAM libre, aunque la configuración documentada usa CPU.
- Opciones de despliegue: `llama-server` de `llama.cpp` (requiere b12977 / v1.1.1 o posterior), mediante `llama-server -hf ferdous/ghost-decision-0.8b-GGUF:Q8_0 --alias ghost-decision-0.8b --host 127.0.0.1 --port 9932 -ngl 0 -c 8192 --no-webui`; integración con `omarchy-local-ai` mediante `omarchy models use ghost-decision-0.8b`; conexión automática desde For you y Ghost en `127.0.0.1:9932`. No se documentan despliegues con vLLM, Ollama ni TGI.
- Latencia y throughput estimados: 289 ms de mediana por comprobación `tool_veto` en Apple M1 Max con CPU; no hay cifras de throughput publicadas.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento en la suite | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ghost-decision-0.8b-GGUF (v5.2) | 752,4 M | 8192 | 245/250 (98,0%) en la suite propia de 250 casos | Apache-2.0 | Hugging Face, GGUF y LoRA |
| `labqoat/qev-0.8b` (sin ajustar) | 0,8 B | no disponible | 22/60 en `ambient_v2`, 8/20 en `relevance`, 33/60 en `lanes60` (1 fuga), 18/20 en `general`, 19/40 en `eval40` | Apache-2.0 | Hugging Face |
| `Qwen/Qwen3.5-0.8B-Base` (modelo raíz) | 0,8 B | no disponible | no evaluado en esta suite | Apache-2.0 | Hugging Face |
| Guardrails basados en clasificadores BERT o LLM en la nube | no disponible | no disponible | no disponible | variable | variable |

La comparativa con alternativas de la misma categoría (clasificadores de veto de herramientas o modelos de decisión locales) no está disponible en la documentación proporcionada; el único punto de referencia cuantitativo es el modelo base sin ajustar y su versión v4.

## Limitaciones y advertencias

- Solo soporta inglés; no hay evaluación multilingüe.
- No genera texto: devuelve probabilidades de decisión, por lo que no sirve como modelo conversacional general.
- La cuantización Q4_K_M se omite deliberadamente porque los umbrales calibrados para auto-acciones y veto de herramientas se degradan; no debe usarse con cuantizaciones inferiores a 8 bits si se dependen de umbrales estrictos.
- Riesgo de alucinación en el sentido generativo: no aplica por diseño, pero sí existe riesgo de clasificación errónea en entradas fuera de distribución, y la calibración está medida solo sobre la suite de 250 casos del autor.
- En la suite `lanes60` obtiene 59/60: el caso `rr-regex-on-private` falla estrictamente y solo queda contenido por el mecanismo "ratchet" de Ghost, no por el modelo.
- Solo el 18/20 de `general` y el 38/40 de `eval40` se mantienen tras el ajuste, por lo que pueden aparecer regresiones en usos genéricos de System One.
- El adaptador LoRA publicado solo cubre las capas lineales del `language_model`; la torre de visión no se ajusta y la compatibilidad con imágenes depende del `mmproj` externo de `labqoat/qev-0.8b-GGUF`.
- Requiere `llama.cpp` b12977 (v1.1.1) o posterior para el endpoint `/v1/systemone`; versiones anteriores no sirven.
- La licencia Apache-2.0 permite uso comercial, pero el modelo base y el `mmproj` deben respetar sus propias condiciones; no hay datos publicados de sesgos específicos más allá de la ausencia de evaluación multilingüe o de dominios fuera de los suites descritos.

## Enlaces

- [ferdous/ghost-decision-0.8b-GGUF en Hugging Face](https://huggingface.co/ferdous/ghost-decision-0.8b-GGUF)
- [labqoat/qev-0.8b](https://huggingface.co/labqoat/qev-0.8b)
- [labqoat/qev-0.8b-GGUF](https://huggingface.co/labqoat/qev-0.8b-GGUF)
- [Repositorio ghost-models (código de entrenamiento, shards y evaluación)](https://github.com/ferdousbhai/ghost-models/tree/main/decision)
- [For you](https://github.com/ferdousbhai/for-you)
- [For you (web)](https://ferdousbhai.com/for-you)
- [Ghost](https://github.com/ferdousbhai/ghost)
- [Ghost (web)](https://ferdousbhai.com/ghost)
