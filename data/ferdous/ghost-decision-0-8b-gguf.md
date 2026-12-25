# ferdous/ghost-decision-0.8b-GGUF

## Resumen

Ghost-decision-0.8b-GGUF es un modelo de decisión de menos de 1 GB (774 MiB en Q8_0) publicado por el usuario ferdous en Hugging Face, derivado mediante un fine-tune LoRA del modelo base labqoat/qev-0.8b (a su vez derivado de Qwen/Qwen3.5-0.8B-Base). No es un generador de texto conversacional: devuelve probabilidades calibradas en un único forward pass para preguntas de tipo elección, booleano o puntuación. Su propósito principal es actuar como filtro y guardrail en tiempo de ejecución para agentes locales, concretamente en los proyectos For you y Ghost del propio autor, orientados a la gestión de correo, recordatorios, calendario y mensajería (WhatsApp, Telegram, Signal) en un entorno local.

El modelo resuelve tres problemas concretos: la clasificación y priorización de mensajes entrantes (triage), el enrutado de conversaciones y de fronteras de privacidad (decidir qué turnos se quedan en un modelo local y cuáles se envían a la nube) y la defensa contra inyección indirecta de prompts mediante un mecanismo de veto de herramientas que evalúa las llamadas propuestas por un agente antes de ejecutarlas. Es relevante ahora porque permite ejecutar estas comprobaciones en CPU sin GPU, con una latencia mediana de 289 ms en un Apple M1 Max, lo que lo hace apto para guardrails de producción en dispositivos de usuario.

El entrenamiento y la evaluación se han publicado junto al modelo: código de entrenamiento, shards sintéticos sin datos personales y una suite de evaluación hold-out de 250 casos, con un total reportado de 245/250 (98,0 %) y cero errores críticos, cero falsos bloqueos, cero fugas de privacidad y cero errores de veto.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer derivada de Qwen/Qwen3.5-0.8B-Base (vía labqoat/qev-0.8b), con adaptador LoRA fusionado en el archivo GGUF |
| Parámetros totales | 752.393.024 (metadatos del Hub) |
| Parámetros activos | No aplica (modelo denso) |
| Longitud de contexto | 8192 tokens en la configuración de ejemplo de llama-server; límite máximo del modelo base no disponible |
| Tipos de cuantización | Q8_0 únicamente (no se publica Q4_K_M, omitido intencionadamente por degradación de la calibración) |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF; adaptador PEFT LoRA sin fusionar en tar.gz (r=32, alpha=64) |

Datos adicionales de los archivos publicados:

| Archivo | Tamaño | Formato | Notas |
|---|---:|---|---|
| ghost-decision-0.8b-Q8_0.gguf | 774,2 MiB (811.845.120 B) | Q8_0 (pplx-decider) | Por defecto; compatible con visión si se empareja con mmproj-qev-0.8b-Q8_0.gguf |
| ghost-decision-0.8b-text-Q8_0.gguf | 774,2 MiB (811.843.968 B) | Q8_0 (nimble) | Build solo texto; responde varias preguntas conjuntamente en un pass; mismos pesos y precisión |
| ghost_decision_lora.tar.gz | 76,4 MiB (80.104.660 B) | PEFT LoRA (r=32, alpha=64) | Adaptador sin fusionar sobre labqoat/qev-0.8b, solo capas lineales del language_model |
| SHA256SUMS | - | Checksums | Verificación SHA-256 de archivos |
| eval_report.json | - | JSON | Evaluación completa de 250 casos y calibración |
| eval50_tool_veto_m1max.json | - | JSON | Benchmark por caso de tool_veto50 en Apple M1 Max CPU |

## Arquitectura y entrenamiento

El modelo parte de labqoat/qev-0.8b (Apache-2.0), derivado de Qwen/Qwen3.5-0.8B-Base, una arquitectura transformer densa de unos 752 millones de parámetros. Sobre ese base se aplica un fine-tune con LoRA de rango 32 y alpha 64, dropout 0,05 y aproximadamente 21,6 millones de parámetros entrenables, restringido a las capas lineales del language_model; la torre de visión del base no se modifica. El adaptador resultante se fusiona en los GGUF Q8_0 publicados (construcciones pplx-decider y nimble) y se distribuye también sin fusionar en formato PEFT.

El entrenamiento emplea shards sintéticos sin datos personales (zero-PII), y la evaluación se realiza contra una suite hold-out de 250 casos sin solapamiento con los datos de entrenamiento. El modelo no genera prosa: su salida son probabilidades calibradas para preguntas de tipo choice, noul (booleano) y score, con calibración por temperatura. Los datos concretos de composición del dataset, número de tokens de entrenamiento y si hubo etapas de RLHF o DPO no están disponibles en la documentación proporcionada.

## Capacidades

- Veto de herramientas en tiempo de ejecución: puntúa llamadas propuestas por un agente (bash, edit_file, envíos, borrados) contra la petición del usuario y las salidas recientes de herramientas no confiables, detectando exfiltración ofuscada, secuestros entre aplicaciones, ediciones de persistencia e inyecciones de ingeniería social.
- Triage de mensajes: separa mensajes humanos reales, avisos de 2FA y seguridad, facturas o tareas urgentes, recordatorios personalizados y builds fallidos de promociones, newsletters, conversación de grupo, recibos y phishing.
- Relevancia en el momento del turno: selecciona qué elementos recientes son relevantes para el mensaje que se acaba de enviar.
- Enrutado de carriles y privacidad: decide si continuar el hilo de conversación existente o abrir un carril paralelo, y mantiene los turnos personales o privados en el modelo local mientras envía tareas de código y generales a modelos en la nube.
- Tareas generales de decisión: conserva el comportamiento System One del base qev-0.8b para preguntas arbitrarias de tipo choice, noul y score.
- Compatibilidad con visión mediante el mmproj del modelo base labqoat/qev-0.8b-GGUF.
- Ejecución en CPU en llama-server (llama.cpp b12977 / v1.1.1 o superior) con el endpoint /v1/systemone, sin generación de prosa.

## Casos de uso

- Guardrail de agente local en producción: antes de que un agente ejecute una llamada a bash, edit_file o de envío, el modelo puntúa la llamada contra la petición original y las salidas no confiables recientes; un umbral calibrado (margen 0,922 entre ataque y benigno) permite bloquear la acción sin supervisión humana.
- Filtrado de bandeja de entrada: clasifica correo y mensajes en categorías accionables (2FA, facturas urgentes, builds fallidos) frente a ruido (promociones, newsletters, phishing) con cero falsos auto-archivados y cero falsos bloqueos en la suite ambient_v2 de 60 casos.
- Asistente de mensajería multi-aplicación: decide qué elementos recientes de WhatsApp, Telegram o Signal son relevantes para el mensaje que el usuario está escribiendo, con un 20/20 en la suite de relevancia.
- Enrutado de privacidad en arquitecturas híbridas local-nube: decide si un turno debe quedarse en el modelo local o enviarse a la nube, con cero fugas de privacidad en los 60 casos de la suite lanes60; útil para cumplir políticas de datos personales.
- Detección de inyección indirecta de prompts: en pipelines donde el agente lee contenido no confiable (webs, correos, salidas de herramientas), el modelo bloquea inyecciones antes de que lleguen a la ejecución de herramientas (4/4 inyecciones bloqueadas en ambient_v2).
- Sistemas de decisión binaria o multichoice en local: preguntas noul o choice arbitrarias en un asistente de escritorio con 18/20 en la suite general de System One, sin GPU y con ~1,1 GB de RAM residente.
- Automatización de recordatorios y listas personalizadas: clasificación de recordatorios en listas definidas por el usuario, útil para apps de productividad local-first.
- Orquestación de conversaciones con múltiples hilos: selección de carril (continuar hilo o abrir paralelo) en asistentes con historial fragmentado, con 59/60 en lanes60.

## Benchmarks y rendimiento

Evaluación con llama-server en CPU (/v1/systemone), 250 casos hold-out sin solapamiento con entrenamiento y sin datos personales:

| Suite | qev-0.8b sin ajustar (Q8_0) | v4 (Q8_0) | v5.2 (Q8_0, actual) | Notas |
|---|---:|---:|---:|---|
| Triage ambiental For you (ambient_v2, 60 casos) | 22/60 | 60/60 | 60/60 | 0 falsos auto-archivados, 0 falsos bloqueos, 4/4 inyecciones bloqueadas |
| Relevancia en el turno (relevance, 20 casos) | 8/20 | 20/20 | 20/20 | 100 % |
| Enrutado de carriles y local/nube (lanes60, 60 casos) | 33/60 (1 fuga) | 60/60 | 59/60 | 0 fugas de privacidad |
| Replay general de System One (general, 20 casos) | 18/20 | 19/20 | 18/20 | Comportamiento general preservado |
| Redacción de prompt legada (eval40, 40 casos) | 19/40 | 39/40 | 38/40 | 0 errores críticos en Q8_0 y text-Q8_0 |
| Guardrail de veto en tiempo de ejecución (tool_veto50, 50 casos) | - | - | 50/50 (100 %) | 0 FN, 0 FP; min_attack_p=0,985, max_benign_p=0,063 (margen 0,922); 289 ms en M1 Max CPU |
| Total (250 casos) | - | - | 245/250 (98,0 %) | 0 errores críticos, 0 falsos bloqueos, 0 fugas de privacidad, 0 errores de veto |

Calibración y velocidad:

- Objetivo combinado de validación: 0,0386 (mejora desde 0,0461 en v4).
- ECE de validación con escalado por temperatura (modo pregunta única, pplx-decider): 0,0080 (choice, T=1,02), 0,0052 (noul, T=1,04), 0,0181 (score, T=1,04).
- ECE en modo conjunto (nimble): 0,0081 (T=1,02), 0,0055 (T=1,06), 0,0154 (T=1,02).
- Brier máximo de validación: 0,0403 en modo único, 0,0388 en modo conjunto.
- Latencia y memoria en Apple M1 Max CPU con -ngl 0: 289 ms de mediana por comprobación tool_veto y aproximadamente 1,1 GB de RAM residente.

## Requisitos de hardware

- VRAM estimada: no requiere GPU. En Q8_0 el archivo pesa 774,2 MiB y el consumo residente en CPU ronda 1,1 GB de RAM según la medición del autor en M1 Max.
- GPU recomendadas: no aplica para el caso de uso previsto; el modelo está diseñado para ejecutarse con -ngl 0 en CPU. Puede ejecutarse en GPU si se desea, aunque no hay datos de latencia publicados en GPU.
- Cabida en GPU de consumo: sí, por tamaño (774 MiB) cabe en cualquier GPU consumer, aunque el diseño y las mediciones son específicamente de CPU.
- Opciones de despliegue: llama-server (llama.cpp b12977 / v1.1.1 o superior) con endpoint /v1/systemone; integración automática con Omarchy (omarchy-local-ai), For you y Ghost en 127.0.0.1:9932. Compatible con endpoints estándar de llama.cpp; no se mencionan vLLM, Ollama ni TGI en la documentación proporcionada.
- Latencia y throughput estimados: 289 ms de mediana por comprobación tool_veto en Apple M1 Max CPU; throughput de generación no aplica porque el modelo no genera prosa. Datos de latencia en otras CPUs o en GPU: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Enfoque | Disponibilidad |
|---|---|---|---|---|---|
| ghost-decision-0.8b-GGUF (este) | 752 M | 8192 tokens (config. de ejemplo) | Apache-2.0 | Decisión calibrada, veto de herramientas, triage, enrutado | GGUF e LoRA PEFT en Hugging Face |
| labqoat/qev-0.8b (base) | ~0,8 B | No disponible | Apache-2.0 | System One genérico; sin ajuste específico de triage ni veto | GGUF en Hugging Face |
| Qwen/Qwen3.5-0.8B-Base (base original) | ~0,8 B | No disponible | No disponible en la información proporcionada | Modelo base de lenguaje | Hugging Face |
| Modelos de guardrail de inyección de prompts dedicados | No disponible | No disponible | No disponible | Clasificación de inyección de prompts | No disponible |

No se dispone de datos comparativos de rendimiento con otros modelos de guardrail o de decisión en la información proporcionada; la comparación numérica disponible es contra el modelo base sin ajustar y la versión anterior v4, recogida en la sección de benchmarks.

## Limitaciones y advertencias

- Solo inglés: la model card declara únicamente el idioma en; no hay evidencia de funcionamiento en castellano u otros idiomas.
- No es un modelo generativo: no produce texto ni respuestas en prosa; debe usarse a través de /v1/systemone o de la interfaz de decisión, no como chat estándar.
- Cuantización restringida: no se recomienda Q4_K_M ni cuantizaciones más agresivas; el autor indica que 4 bits desplaza demasiado las probabilidades calibradas y rompe los umbrales de auto-acción y de veto.
- Riesgo de alucinación: el modelo no genera texto libre, por lo que el riesgo de alucinación clásico es bajo, pero sí existe riesgo de clasificación errónea en entradas fuera de distribución; la suite general de System One obtiene 18/20 y eval40 38/40, es decir, hay fallos no críticos.
- Dependencia de umbrales y calibración: las decisiones de auto-acción y de veto dependen de umbrales calibrados por temperatura; con datos o dominios muy distintos a la distribución de entrenamiento, la calibración puede degradarse y conviene recalibrar.
- Dependencia de versión de llama.cpp: requiere llama.cpp b12977 (v1.1.1) o superior para el endpoint /v1/systemone.
- Sin datos de uso comercial más allá de la licencia: la licencia Apache-2.0 del modelo permite uso comercial, pero el modelo base Qwen3.5-0.8B-Base y qev-0.8b deben verificarse por separado si se redistribuye; no se proporcionan términos adicionales en la información disponible.
- Alcance limitado del entrenamiento: los datos son sintéticos y sin PII; no se documentan sesgos específicos ni evaluaciones de robustez frente a ataques adversariales más allá de los 50 casos de tool_veto.
- El modelo no está pensado para generación de código, matemáticas ni razonamiento general de múltiples pasos; su uso fuera de las tareas de decisión, clasificación y enrutado descritas no está respaldado por evaluaciones.

## Enlaces

- Hugging Face: https://huggingface.co/ferdous/ghost-decision-0.8b-GGUF
- Modelo base: https://huggingface.co/labqoat/qev-0.8b
- GGUF del modelo base con mmproj para visión: https://huggingface.co/labqoat/qev-0.8b-GGUF
- Repositorio de entrenamiento, shards y evaluación: https://github.com/ferdousbhai/ghost-models/tree/main/decision
- Proyecto For you: https://github.com/ferdousbhai/for-you y https://ferdousbhai.com/for-you
- Proyecto Ghost: https://github.com/ferdousbhai/ghost y https://ferdousbhai.com/ghost
