# Magma-Studios/VERO-Ember-Agent

## Resumen

VERO Ember Agent es un modelo de lenguaje de 8.000 millones de parámetros desarrollado por Magma Studios, orientado a la actuación como agente de navegador web. Se trata de un ajuste LoRA sobre Qwen3-8B-Instruct, fusionado y publicado en cuantización de 4 bits (bitsandbytes nf4), que en lugar de generar prosa libre emite acciones JSON que un runtime externo basado en Chromium y Playwright ejecuta sobre páginas reales. El modelo decide el siguiente paso, el runtime lo ejecuta y le devuelve una observación de la página, cerrando el bucle hasta que el modelo emite una acción `done` con la respuesta final.

El modelo está entrenado con 375 ejemplos bilingües propios (201 en español y 174 en inglés) mediante LoRA de rango 16 sobre la copia cuantizada a 4 bits de Unsloth, en 130 pasos sobre una única NVIDIA T4. Opera en modo rápido con las etiquetas think desactivadas (`enable_thinking=False`), decodificación greedy y un límite de 180 tokens por paso, lo que reduce la latencia en tareas de navegación iterativa.

Su relevancia radica en que cubre un nicho concreto: agentes web que interactúan con sitios reales mediante un contrato JSON sencillo y verificable, con soporte nativo para español e inglés, licencia Apache-2.0 y un adaptador LoRA publicado junto a los pesos fusionados. El repositorio ocupa 7,7 GB y el modelo base declarado es Qwen/Qwen3-8B.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3-8B-Instruct como base), ajustado con LoRA y fusionado en 4 bits |
| Parametros totales | No disponible (el tamaño del repo es de 7,7 GB; el recuento de parámetros del Hub no está verificado) |
| Parametros activos | No disponible (no es un modelo MoE) |
| Longitud de contexto | 2048 tokens durante el entrenamiento (`max_seq_length=2048`); contexto máximo del modelo base no disponible |
| Tipos de cuantizacion | 4 bits (bitsandbytes nf4, `merged_4bit_forced`) |
| Idiomas soportados | Español (es), inglés (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (transformers); adaptador LoRA incluido en `lora_adapter/` |

## Arquitectura y entrenamiento

El modelo parte de Qwen3-8B-Instruct y aplica un ajuste LoRA con rango 16 y `lora_alpha=16` sobre la copia cuantizada a 4 bits de Unsloth (`unsloth/Qwen3-8B-unsloth-bnb-4bit`). Los adaptadores se fusionan posteriormente y se publican en 4 bits con bitsandbytes nf4 (`merged_4bit_forced`). El entrenamiento se realizó con Unsloth 2026.12.5, Transformers 5.17.0 y TRL, en 130 pasos con batch 1 y acumulación de gradiente 8, tasa de aprendizaje 2e-4 y warmup de 5 pasos. Se entrenaron 43.646.976 parámetros sobre una NVIDIA T4 de 15,6 GB en 55,4 minutos, con una pérdida final media de 0,4188 y un último paso registrado de 0,0953.

El dataset de entrenamiento consta de 375 ejemplos bilingües (201 en español y 174 en inglés), que incluyen los 349 ejemplos de la versión anterior del 7B con la identidad adaptada a VERO Ember Agent (8B) y el mismo contrato JSON de salida (`{"action": "done", "answer": ...}`), además de ejemplos reescritos de bloqueo y login protegido. La innovación principal no está en la arquitectura, sino en el formato de interacción: el modelo emite líneas JSON con acciones que un runtime Chromium + Playwright ejecuta, y recibe como observación la URL, el título, el texto visible, datos estructurados extraídos (tablas, precios, listas) y una lista etiquetada de elementos interactivos (`[input: ...]`, `[textarea: ...]`, `[select: ...]`, `[submit: ...]`, `[button: ...]`, `[link: ...]`, `[search: ...]`). El chat template se aplica con `enable_thinking=False`, de modo que Qwen3 cierra un bloque de razonamiento vacío y pasa directamente a la acción.

## Capacidades

- Emisión de acciones JSON estructuradas para navegación web: abrir URLs, buscar, hacer clic, rellenar formularios y leer contenido.
- Soporte de tool calling mediante el contrato JSON propio del agente (acciones y acción `done` con campo `answer`).
- Ejecución de tareas multi-paso: el modelo encadena acciones a lo largo de varios turnos, recibiendo observaciones del runtime entre pasos.
- Modo rápido sin razonamiento explícito (`enable_thinking=False`), con decodificación greedy y 180 tokens por paso.
- Capacidades bilingües en español e inglés, tanto en la comprensión de la tarea como en la respuesta final.
- Extracción de datos estructurados de páginas (tablas, precios, listas y bloques comparativos) suministrados por el runtime como parte de la observación.
- Generación de respuestas finales en lenguaje natural ancladas al contenido leído durante la navegación.
- Gestión de formularios de inicio de sesión y flujos con campos protegidos (según los ejemplos reescritos del dataset).

## Casos de uso

- Atención al cliente automatizada con verificación en web: el agente puede consultar páginas de ayuda, estado de pedidos o políticas de devolución en sitios reales y responder con datos concretos extraídos de la página, en lugar de responder de memoria.
- Extracción de precios y comparativas de planes: tareas como comparar los planes de Notion y Linear o consultar el precio del plan Pro de Hugging Face se resuelven navegando a las páginas de precios y leyendo las tablas estructuradas que el runtime entrega como observación.
- Monitorización de contenidos y titulares: el agente puede abrir portales como Hacker News o Wikipedia, leer el texto visible y devolver un resumen de los elementos solicitados, útil para boletines o alertas internas.
- Automatización de formularios y flujos de login: con la lista etiquetada de elementos interactivos (`[input: ...]`, `[submit: ...]`), el modelo puede rellenar credenciales y enviar formularios en flujos controlados, siempre que el runtime gestione el almacenamiento seguro de secretos.
- Asistente de investigación en español: al estar entrenado con 201 ejemplos en español, es adecuado para tareas de búsqueda y síntesis en sitios hispanohablantes, con respuestas finales en castellano ancladas a lo leído.
- Integración en pipelines de agentes con Playwright: el contrato JSON permite sustituir el modelo por otro compatible sin cambiar el runtime, lo que facilita pruebas A/B y despliegues progresivos en entornos de automatización de QA web.
- Demos interactivas en Spaces: el modelo está pensado para ejecutarse dentro de un Space con vista en vivo del navegador, con modos Lite (2 pasos) y Normal (5 pasos) que ajustan el presupuesto de interacción.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

Los únicos datos de rendimiento reportados por el autor son de entrenamiento: pérdida final media de 0,4188 y último paso registrado de 0,0953, sobre 130 pasos y 375 ejemplos. No hay métricas de evaluación en tareas de navegación (tasas de éxito, pasos medios, exactitud de extracción) publicadas en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita. El modelo se publica en 4 bits (nf4) y el repositorio ocupa 7,7 GB, por lo que la inferencia en 4 bits debería caber en GPUs consumer de 8-12 GB, aunque el dato no está confirmado por el autor.
- GPU recomendadas: el entrenamiento se realizó en una NVIDIA T4 de 15,6 GB; para inferencia se espera que funcione en T4, RTX 3090/4090 y GPUs de datacenter como A100 o H100, sin cifras publicadas.
- Cabe en GPU consumer: probablemente sí en GPUs de 8-12 GB o superiores en cuantización de 4 bits, pero no hay confirmación oficial.
- Opciones de despliegue: transformers (librería declarada), text-generation-inference (tag `text-generation-inference`), endpoints compatibles (`endpoints_compatible`) y bitsandbytes para la cuantización nf4. No se mencionan llama.cpp, Ollama ni vLLM en la información disponible.
- Latencia y throughput estimados: no disponibles. El autor indica modo rápido con decodificación greedy y 180 tokens por paso, pero sin mediciones de latencia.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| VERO Ember Agent | 8B (base Qwen3-8B, 4 bits) | 2048 en entrenamiento | Agente web con acciones JSON y runtime Playwright | Apache-2.0 | Hugging Face (repo y Space) |
| Qwen3-8B-Instruct (base) | 8B | No disponible en esta ficha | Chat generalista, sin contrato de acciones web | Apache-2.0 | Hugging Face |
| VERO-One-Axom (Magma Studios) | 7B | No disponible | Agente web para el modo MAX (10 pasos) | No disponible en esta ficha | Hugging Face (colección VERO AI) |

La comparativa se limita a estos tres modelos porque la información proporcionada no incluye otros agentes web comparables con datos verificables. Frente a Qwen3-8B-Instruct, VERO Ember Agent añade el contrato JSON de acciones, el modo rápido sin razonamiento y el ajuste bilingüe específico para navegación; frente a VERO-One-Axom, se diferencia por tamaño (8B frente a 7B) y por el presupuesto de pasos del modo en que se usa (2 y 5 pasos frente a 10).

## Limitaciones y advertencias

- El modelo no genera prosa libre en el bucle de navegación: emite acciones JSON y requiere un runtime compatible (Chromium + Playwright) para funcionar; fuera de ese contrato su utilidad es limitada.
- El dataset de entrenamiento es pequeño (375 ejemplos), lo que puede provocar sobreajuste al formato y poca generalización a sitios o flujos no representados.
- Riesgo de alucinación en la respuesta final si el runtime no proporciona observaciones completas o si la página cambia su estructura entre pasos.
- Contexto de entrenamiento limitado a 2048 tokens, lo que restringe el tamaño de las observaciones de página y el número de pasos acumulados.
- Soporte de idiomas limitado a español e inglés; no hay datos sobre otros idiomas.
- El modelo se publica en 4 bits, lo que puede degradar ligeramente la precisión frente a los pesos en precisión completa; no hay evaluación publicada de esa degradación.
- No se han publicado benchmarks ni métricas de éxito en tareas de navegación, por lo que el rendimiento en producción no está validado.
- Aunque la licencia es Apache-2.0, el uso en producción con credenciales y formularios requiere controles de seguridad externos (gestión de secretos, aislamiento del navegador, límites de pasos).
- El recuento de parámetros del Hub no está verificado; el tamaño real de los pesos debe comprobarse antes de dimensionar hardware.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Magma-Studios/VERO-Ember-Agent
- Adaptador LoRA: https://huggingface.co/MagmaStudios/VERO-Ember-Agent/tree/main/lora_adapter
- Space en vivo: https://huggingface.co/spaces/MagmaStudios/VERO-Ember-Agent
- Demo directa: https://magmastudios-vero-ember-agent.hf.space
- Perfil de Magma Studios: https://huggingface.co/MagmaStudios
- Colección VERO AI Series: https://huggingface.co/collections/MagmaStudios/vero-ai-series-magma-studios-6b1ad202723743076b878e57
- Modelo base Qwen3-8B: https://huggingface.co/Qwen/Qwen3-8B
