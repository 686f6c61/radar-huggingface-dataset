# MagmaStudios/VERO-Ember-Agent

## Resumen

VERO Ember Agent es un modelo de lenguaje de 8.000 millones de parámetros desarrollado por Magma Studios, obtenido mediante ajuste QLoRA sobre Qwen/Qwen3-8B. Su propósito es actuar como agente de navegador web: en lugar de describir cómo realizar una tarea, emite acciones JSON por líneas que un runtime basado en Chromium y Playwright ejecuta en un navegador real, y cierra con una respuesta en lenguaje natural anclada a lo que efectivamente leyó en las páginas visitadas.

El modelo combina una base cuantizada a 4 bits (bitsandbytes nf4) con un adaptador LoRA v6 (r=32, alpha=64) activo en fp16, entrenado con 1.619 ejemplos bilingües propios (812 en español, 807 en inglés) mediante pérdida enmascarada solo sobre los tokens del asistente. Opera en modo rápido con `enable_thinking=False`, decodificación greedy y un límite de 180 tokens por paso, lo que reduce la latencia en bucles de agente multi-paso.

Su relevancia radica en que demuestra que es viable entrenar un agente de navegador funcional sobre una GPU T4 gratuita de Google Colab en 42,2 minutos, con licencia Apache-2.0 y pesos publicados en el Hub, lo que facilita su evaluación y despliegue por parte de desarrolladores e investigadores interesados en automatización web con modelos abiertos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Qwen3-8B) con adaptador LoRA sobre base cuantizada a 4 bits |
| Parametros totales | 8B (modelo base Qwen3-8B); adaptador LoRA r=32, alpha=64 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 1024 tokens (max_seq_length de entrenamiento); no se especifica contexto máximo de inferencia |
| Tipos de cuantizacion | 4 bits nf4 (bitsandbytes) para la base; adaptador LoRA en fp16 |
| Idiomas soportados | Español e inglés (la model card declara es y en; el campo `language` del Hub solo lista en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (transformers); adaptador LoRA incluido en `lora_adapter/` |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3-8B, un transformer denso de 8.000 millones de parámetros, y se ajusta mediante QLoRA sobre la copia cuantizada a 4 bits `unsloth/Qwen3-8B-unsloth-bnb-4bit`. La configuración LoRA emplea r=32, lora_alpha=64 y dropout de 0,05, con una longitud máxima de secuencia de 1024 tokens. La pérdida se calcula exclusivamente sobre los tokens del asistente, enmascarando system y user con -100, lo que evita que el modelo aprenda a reproducir instrucciones o preguntas del usuario.

El dataset de la versión v6 contiene 1.619 ejemplos bilingües (812 en español y 807 en inglés), divididos en 1.542 de entrenamiento y 77 de validación. El entrenamiento se ejecutó durante 193 pasos (una época, batch 2 con acumulación de gradiente 4, learning rate 8e-5 con decodificación coseno y warmup del 5 %) en una única NVIDIA T4 de 15,6 GB, con un tiempo total de 42,2 minutos. La pérdida partió de 3,2038 sobre 24 ejemplos. La versión v6 se reentrenó desde la base limpia con 20 instrucciones de sistema cortas y variadas, corrigiendo el comportamiento de versiones anteriores en las que el modelo se presentaba en cada mensaje y repetía lo dicho por el usuario.

## Capacidades

- Generación de acciones JSON por líneas para ejecución en navegador real (Chromium + Playwright): navegación, búsqueda, apertura de páginas, lectura de contenido, relleno de formularios y clics.
- Respuesta directa en prosa cuando el usuario formula una pregunta normal, sin presentarse en cada mensaje ni repetir el contenido del usuario.
- Cierre de tareas con la acción `done` y la respuesta final en el campo `answer`, anclada a lo que el modelo leyó efectivamente en las páginas.
- Interpretación de observaciones estructuradas del runtime: URL, título, texto visible, datos estructurados extraídos (tablas, precios, listas, bloques comparativos) y elementos interactivos etiquetados (`[input]`, `[textarea]`, `[select]`, `[submit]`, `[button]`, `[link]`, `[search]`).
- Soporte bilingüe español e inglés.
- Modo rápido sin razonamiento explícito (`enable_thinking=False`), decodificación greedy y 180 tokens por paso.
- Capacidad de agente multi-paso: los modos del Space permiten 2 pasos (Lite) o 5 pasos (Normal) con este modelo.

## Casos de uso

- Automatización de consultas web concretas: el modelo navega a una URL, lee el texto visible y los datos estructurados extraídos (por ejemplo, una tabla de precios) y responde con cifras concretas ancladas a lo leído, lo que reduce el riesgo de alucinación en tareas de extracción.
- Relleno de formularios y flujos de inicio de sesión: el modelo identifica campos etiquetados como `[input]`, `[textarea]`, `[select]` y el botón `[submit]`, y emite las acciones JSON correspondientes para completar y enviar el formulario dentro del runtime de Playwright.
- Comparación de productos o planes entre sitios: con observaciones estructuradas de tablas y bloques comparativos, el agente puede visitar dos páginas y sintetizar diferencias de precios y características en una respuesta final.
- Asistente de escritorio conversacional: cuando no se requiere navegación, el modelo responde en prosa directa sin presentarse ni repetir la pregunta, lo que lo hace adecuado como capa de conversación en una interfaz de escritorio.
- Extracción de titulares o resúmenes de fuentes: tareas como leer las noticias principales de un portal o resumir un artículo de Wikipedia en dos líneas se resuelven con uno o dos pasos de agente.
- Integración en pipelines de automatización de QA web: el modelo puede emitir secuencias de acciones JSON que un runner de Playwright ejecuta para verificar flujos de navegación, siempre que el contexto de cada paso quepa en la ventana de 1024 tokens.
- Evaluación de agentes de navegador en investigación: al publicarse pesos, adaptador y dataset de entrenamiento con licencia Apache-2.0, sirve como referencia reproducible para estudiar QLoRA en agentes web con hardware consumer.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card menciona comparativas "antes vs después" del reentrenamiento v6, pero no incluye cifras de benchmarks estándar (MMLU, HumanEval, GSM8K u otros) en la información proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el modelo se distribuye como base cuantizada a 4 bits (bitsandbytes nf4) más adaptador LoRA en fp16, y el repositorio ocupa 32,0 GB.
- GPU recomendadas: no disponible; el entrenamiento se realizó en una NVIDIA T4 de 15,6 GB, lo que sugiere que la inferencia en 4 bits es viable en GPUs con al menos esa capacidad.
- Cabe en GPU consumer: el entrenamiento se completó en una T4 (gama consumer/prosumer de datacenter), por lo que es razonable esperar que quepa en GPUs consumer con 16 GB o más, aunque no se proporcionan cifras verificadas.
- Opciones de despliegue: transformers (librería declarada), text-generation-inference y endpoints compatibles según los tags del Hub; no se mencionan llama.cpp, Ollama ni vLLM en la información disponible.
- Latencia y throughput estimados: no disponible. El modo rápido (greedy, 180 tokens por paso, sin thinking) está diseñado para reducir la latencia en bucles de agente, pero no se publican medidas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| VERO Ember Agent | 8B (Qwen3-8B + LoRA) | 1024 tokens de entrenamiento | Agente de navegador (JSON + Playwright) | Apache-2.0 | Hugging Face Hub |
| Qwen/Qwen3-8B (base) | 8B | No disponible en la información | LLM generalista con modo thinking | No disponible en la información | Hugging Face Hub |
| MagmaStudios/VERO-One-Axom | 7B | No disponible | Agente de navegador (modo MAX, 10 pasos) | No disponible en la información | Hugging Face Hub |

La comparación con alternativas de la misma categoría (agentes de navegador open source) no está disponible en la información proporcionada. Frente a su modelo base Qwen3-8B, VERO Ember Agent sustituye el comportamiento generalista por un formato de acciones JSON específico para Playwright y desactiva el modo thinking para priorizar latencia.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos específicos en la información disponible; al heredar la base Qwen3-8B, es previsible que arrastre los sesgos del modelo original, aunque no se cuantifican.
- Riesgo de alucinación: la model card afirma que el modelo cierra con `done` solo con lo que leyó y no inventa datos no leídos, pero no se aportan métricas que cuantifiquen la tasa de alucinación.
- Limitaciones de contexto: la longitud máxima de secuencia de entrenamiento es de 1024 tokens, lo que restringe el tamaño de las observaciones de página y el número de pasos acumulables en un mismo contexto.
- Limitaciones de idioma: aunque la model card declara español e inglés, el campo `language` del Hub solo lista inglés; el rendimiento fuera de esos dos idiomas no está documentado.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero el modelo base Qwen3-8B tiene su propia licencia que debe verificarse antes de producción.
- Caveats para producción: el modelo está entrenado para un runtime concreto (Chromium + Playwright con observaciones etiquetadas); fuera de ese formato de observación el comportamiento puede degradarse. El adaptador LoRA requiere cargarse sobre la base cuantizada a 4 bits, lo que añade dependencias de bitsandbytes y PEFT. El repositorio de 32,0 GB incluye la base cuantizada, lo que incrementa los requisitos de almacenamiento.
- El recuento de parámetros del Hub está marcado como no verificado; el tamaño de 8B procede de la model card y del modelo base declarado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/MagmaStudios/VERO-Ember-Agent
- Adaptador LoRA: https://huggingface.co/MagmaStudios/VERO-Ember-Agent/tree/main/lora_adapter
- Modelo base: https://huggingface.co/Qwen/Qwen3-8B
- Space de demostración: https://huggingface.co/spaces/MagmaStudios/AI-Desk-Agent
- Demo directa: https://magmastudios-ai-desk-agent.hf.space
- Perfil del autor: https://huggingface.co/MagmaStudios
- Colección VERO AI Series: https://huggingface.co/collections/MagmaStudios/vero-ai-series-magma-studios-6b1ad202723743076b878e57
