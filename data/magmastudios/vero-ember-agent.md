# MagmaStudios/VERO-Ember-Agent

## Resumen

VERO Ember Agent es un ajuste fino de tipo LoRA sobre Qwen3-8B-Instruct, desarrollado por Magma Studios dentro de su familia VERO AI. No es un modelo conversacional al uso: está especializado en emitir acciones JSON que un navegador real (Chromium con Playwright) ejecuta paso a paso, de modo que el modelo actúa como el "cerebro" de un agente web que navega, busca, lee páginas, rellena formularios y hace clic para completar tareas. El modelo decide el siguiente paso y el runtime le devuelve una observación de la página (URL, título, texto visible, datos estructurados y elementos interactivos etiquetados).

Técnicamente es un transformer denso de 8.190.735.360 parámetros (8B) con una ventana de contexto de 2.048 tokens configurada durante el entrenamiento. El adaptador LoRA se entrenó sobre la copia cuantizada a 4 bits de Unsloth (`unsloth/Qwen3-8B-unsloth-bnb-4bit`) y se fusionó y publicó en 4 bits con `bitsandbytes` en formato nf4. Se entrenó con Unsloth y TRL en una única GPU T4 de Google Colab durante 55,4 minutos, con un dataset propio de 375 ejemplos bilingües (201 en español, 174 en inglés).

Su relevancia actual radica en que demuestra que un ajuste fino pequeño y económico (130 pasos, 43,6 millones de parámetros entrenables) sobre un modelo abierto de 8B puede producir un agente de navegador funcional con licencia Apache-2.0 y desplegable en hardware de consumo. Está pensado para operar en modo rápido (`enable_thinking=False`), con decodificación greedy y un límite de 180 tokens por paso.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Qwen3), ajuste LoRA fusionado |
| Parametros totales | 8.190.735.360 (8B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 2.048 tokens (`max_seq_length` de entrenamiento); contexto nativo de Qwen3-8B no disponible en la informacion proporcionada |
| Tipos de cuantizacion | 4 bits nf4 (`bitsandbytes`, `merged_4bit_forced`); adaptador LoRA en `lora_adapter/` |
| Idiomas soportados | Español e inglés (la model card declara `es` y `en`; los tags del Hub solo listan `en`) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (repo de 23,1 GB, incluye pesos fusionados en 4 bits y adaptador LoRA) |

## Arquitectura y entrenamiento

El modelo parte de Qwen3-8B-Instruct, un transformer denso con atención estándar y modo de razonamiento opcional. Sobre esa base se aplicó un LoRA con `r=16`, `lora_alpha=16` y `max_seq_length=2048`, entrenado con Unsloth 2026.12.5, Transformers 5.17.0 y TRL. El entrenamiento usó 375 ejemplos bilingües propios (201 en español, 174 en inglés), `batch 1 × grad-accum 8`, `lr 2e-4`, `warmup 5` y 130 pasos, con 43.646.976 parámetros entrenables. La pérdida final media fue de 0,4188 y el último paso registrado quedó en 0,0953.

La innovación principal no está en la arquitectura, sino en el contrato de interacción: el modelo se entrena para emitir líneas JSON con acciones que un runtime de Playwright ejecuta, y para cerrar la tarea con `{"action": "done", "answer": …}`. Se usa `apply_chat_template(..., enable_thinking=False)`, de modo que Qwen3 cierra un bloque de razonamiento vacío (etiquetas think) y pasa directamente a la acción, lo que reduce latencia y tokens por paso. El dataset v5 reutiliza los 349 ejemplos del dataset del modelo 7B anterior, con la identidad cambiada a VERO Ember Agent (8B) y el mismo contrato JSON, e incorpora ejemplos reescritos de bloqueo y login protegido.

## Capacidades

- Generación de acciones JSON para navegación web: clics, relleno de formularios, envío de formularios, selección de enlaces y uso de cajas de búsqueda.
- Interpretación de observaciones de página: URL, título, texto visible, tablas, precios, listas y bloques comparativos extraídos por el runtime.
- Tool use implícito mediante el contrato JSON de acciones, ejecutado por el runtime de Chromium y Playwright.
- Razonamiento multi-paso dentro de una tarea: encadena varias acciones hasta completar el objetivo o agotar el límite de pasos.
- Respuesta final en lenguaje natural anclada a lo leído, con datos concretos extraídos de las páginas.
- Capacidades bilingües español e inglés, tanto en la tarea del usuario como en la observación de la página.
- Modo rápido sin razonamiento explícito (etiquetas think vacías), con decodificación greedy y 180 tokens por paso.
- No se documentan capacidades de visión, audio ni matemáticas avanzadas en la informacion proporcionada.

## Casos de uso

- Extracción de precios y planes: el agente abre la página de precios de un servicio, lee los datos estructurados que el runtime extrae (tablas y bloques comparativos) y devuelve el coste del plan solicitado con la respuesta anclada a la página.
- Investigación y resumen de fuentes: busca en Wikipedia o en un motor de búsqueda, abre el artículo y resume su contenido en pocas líneas, usando el texto visible de la observación.
- Monitorización de titulares: entra en Hacker News o en un portal de noticias y devuelve las N noticias principales, aprovechando la lista de enlaces etiquetados como `[link: …]`.
- Comparativa de productos o servicios: navega por dos o tres páginas de planes (por ejemplo, Notion y Linear), recoge precios y diferencias y las presenta en una respuesta estructurada.
- Automatización de formularios: rellena campos `[input: …]`, `[textarea: …]` y `[select: …]`, pulsa el botón `[submit: …]` correcto y verifica el resultado en la página siguiente.
- Tareas de login guiado: inicia sesión con correo y contraseña en un servicio, con ejemplos de bloqueo y login protegido incorporados al dataset de entrenamiento.
- Asistencia en tareas repetitivas de navegación dentro de un flujo de trabajo interno, dado que el modelo cabe en una GPU de consumo y puede desplegarse en local.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo reporta métricas de entrenamiento (pérdida final media de 0,4188 y último paso en 0,0953), no evaluaciones estandarizadas como MMLU, HumanEval o GSM8K.

## Requisitos de hardware

- VRAM estimada para inferencia en 4 bits: el repo pesa 23,1 GB, pero los pesos fusionados en nf4 ocupan aproximadamente 4-5 GB; con overhead de runtime conviene disponer de 6-8 GB de VRAM.
- GPU de consumo: cabe en tarjetas con 8 GB o más, como RTX 3060 Ti, RTX 3070, RTX 4060 Ti o RTX 4070; el entrenamiento se realizó en una T4 de 15,6 GB.
- GPU de datacenter: A100, H100 o L40S para mayor throughput y concurrencia; también válidas las T4 y L4 en entornos cloud.
- Opciones de despliegue: transformers con bitsandbytes (configuración nativa del modelo), text-generation-inference (el Hub lo marca como `endpoints_compatible`), y previsiblemente llama.cpp u Ollama si se generan pesos GGUF a partir de los safetensors (no se proporcionan GGUF en el repo).
- Latencia y throughput: no disponibles en la informacion proporcionada; el modo rápido con 180 tokens por paso y decodificación greedy está diseñado para minimizar la latencia por acción.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| VERO Ember Agent | 8B | 2.048 (entrenamiento) | Agente web con acciones JSON sobre Playwright | Apache-2.0 | Hugging Face + Space |
| Qwen3-8B-Instruct (base) | 8B | Contexto nativo no disponible | Chat general y razonamiento | Apache-2.0 | Hugging Face |
| MagmaStudios/VERO-One-Axom | 7B | No disponible | Agente web (modo MAX del Space, 10 pasos) | No disponible en la informacion proporcionada | Hugging Face |
| KaliGPT | No disponible | No disponible | Agente para hacking ético (Gemini, ChatGPT, Ollama, OpenRouter) | No disponible | GitHub |

La comparación con Qwen3-8B-Instruct es la más directa: mismo tamaño y licencia, pero el ajuste de Magma Studios sacrifica el modo de razonamiento explícito y la conversación general en favor de un contrato JSON de acciones de navegador. VERO-One-Axom es el modelo hermano de 7B usado en el modo MAX del mismo Space, con más pasos por tarea.

## Limitaciones y advertencias

- El modelo está especializado en emitir acciones JSON; fuera de ese contrato su comportamiento conversacional general no está garantizado y puede degradarse respecto a Qwen3-8B-Instruct.
- El dataset de entrenamiento es muy pequeño (375 ejemplos, 130 pasos), lo que limita la cobertura de sitios web, patrones de formulario y flujos de navegación no vistos durante el ajuste.
- La ventana de contexto de entrenamiento es de solo 2.048 tokens, lo que puede truncar observaciones de páginas largas o tareas con muchas acciones acumuladas.
- Riesgo de alucinación: aunque la respuesta final se ancla a lo leído, el modelo puede interpretar mal datos estructurados o inventar valores si la observación es ambigua o incompleta.
- Los ejemplos de login y bloqueo protegido están incluidos en el dataset; conviene revisar el uso de credenciales en producción y cumplir los términos de servicio de los sitios visitados.
- La model card declara español e inglés, pero los tags del Hub solo listan inglés; el soporte real del español debe validarse en el caso de uso concreto.
- Licencia Apache-2.0: permite uso comercial, pero al derivar de Qwen3-8B conviene conservar los avisos de licencia y atribución correspondientes.
- El modelo no incluye visión: depende del texto y de los datos estructurados que el runtime extrae de la página, no de capturas de pantalla.
- No hay benchmarks publicados, por lo que la calidad frente a otros agentes web debe evaluarse empíricamente antes de desplegarlo en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/MagmaStudios/VERO-Ember-Agent
- Space en vivo: https://huggingface.co/spaces/MagmaStudios/VERO-Ember-Agent
- Demo directa: https://magmastudios-vero-ember-agent.hf.space
- Perfil de Magma Studios: https://huggingface.co/MagmaStudios
- Colección VERO AI Series: https://huggingface.co/collections/MagmaStudios/vero-ai-series-magma-studios-6b1ad202723743076b878e57
- Modelo base Qwen3-8B: https://huggingface.co/Qwen/Qwen3-8B
- Copia cuantizada de Unsloth usada para entrenar: https://huggingface.co/unsloth/Qwen3-8B-unsloth-bnb-4bit
- Adaptador LoRA incluido en el repo: https://huggingface.co/MagmaStudios/VERO-Ember-Agent/tree/main/lora_adapter
- KaliGPT (resultado de búsqueda web, agente de hacking ético): https://github.com/SudoHopeX/KaliGPT
