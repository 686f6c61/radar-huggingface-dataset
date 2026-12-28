# MrCoquin/LFM3-1.7B-ru-home-assistant

## Resumen
LFM3-1.7B-ru-home-assistant es un ajuste fino (LoRA fusionado) del modelo LiquidAI/LFM3-1.7B, publicado por el usuario MrCoquin. Está especializado en respuestas breves en ruso para un asistente doméstico, y se ha destilado a partir de un profesor de 30B (Muse Glimmer 1.5 30B). El modelo ofrece dos modos de funcionamiento: modo rápido, que contesta directamente, y modo con etiquetas think, que razona brevemente antes de responder.

El modelo nace del proyecto privado home-ai-server y viene acompañado de un conjunto de evaluación propio de 115 preguntas en ruso, de las cuales 99 se califican automáticamente y 27 miden la resistencia a la alucinación. Con un tamaño de 1.7B parámetros y soporte nativo en llama.cpp, apunta a un despliegue local de bajo consumo para interacciones cotidianas: recordatorios, cálculos, fechas, clima, divisas y enrutamiento de peticiones.

Su relevancia está en el equilibrio entre capacidades de razonamiento y coste computacional: según las métricas del autor, el modo con etiquetas think alcanza 88/99 respuestas correctas con unas 112 fichas por respuesta, frente a las 76/99 y 723 fichas del modelo base. Este modelo no tiene usos ni descargas publicados en Hugging Face en el momento de redactar la ficha.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | No disponible (familia LFM3, Liquid; requirió código personalizado, `custom_code`) |
| Parámetros totales | 1.7B (indicado en el nombre del modelo y en el modelo base) |
| Parámetros activos | No disponible (no se documenta como MoE) |
| Longitud de contexto | No disponible en la ficha; la guía de llama.cpp recomienda `-c 8192` |
| Tipos de cuantización | GGUF (incluye Q8_0); pesos safetensors en el repo |
| Idiomas soportados | Ruso (`ru`) |
| Licencia | LFM1.0 (`license: other`, `license_name: lfm1.0`) |
| Formato de pesos | safetensors, GGUF |
| Modelo base | LiquidAI/LFM3-1.7B |
| Tamaño del repositorio | 5.3 GB |
| Librería | transformers; compatible con endpoints; soporte en llama.cpp (build b13552) |
| Fecha de publicación | 2026-12-28 |

## Arquitectura y entrenamiento

El modelo base del que parte es LiquidAI/LFM3-1.7B, un modelo de tipo causal para generación de texto. La ficha del autor no describe la arquitectura interna (transformer, híbrida o SSM), pero la carga requiere `trust_remote_code`/código personalizado (`custom_code`), al igual que el modelo base. Sobre ese modelo se ha aplicado un ajuste fino con LoRA de rango 16, alpha 32 y dropout 0.05, después fusionado en los pesos finales.

El entrenamiento es una destilación realizada con el profesor Muse Glimmer 1.5 30B (licencia Apache 2.0), empleado en GGUF INT4 Q4_K con esfuerzo de razonamiento bajo. El conjunto de datos consta de 3.250 ejemplos sintéticos en ruso repartidos en 14 familias de tareas; los datos, las respuestas, las notas personales y los fragmentos web fueron inventados por Glimmer, sin datos personales. Las cifras de aritmética, fechas, clima y divisas se calcularon por código, y se filtraron respuestas incorrectas mediante comprobaciones automáticas y un evaluador basado en Glimmer. Cada ejemplo se usó dos veces (respuesta directa y con razonamiento breve), lo que dio 6.234 filas de entrenamiento con 195 de validación. Se descartó cualquier ejemplo demasiado parecido a las preguntas del examen propio. El modelo fue entrenado con un prompt de sistema fijo en ruso y soporta un cambio de modo entre respuesta directa y modo con etiquetas think.

## Capacidades

- Generación de texto breve en ruso, orientada a 1-3 frases por respuesta.
- Dos modos: rápido (respuesta inmediata) y con etiquetas think (razonamiento breve previo).
- Aritmética y lógica de razonamiento básico, con una mejora notable en modo con etiquetas think (7/8 en aritmética y 4/4 en lógica, según el autor).
- Manipulación de fechas, cálculo de días de la semana y uso de zona horaria.
- Consulta de clima y tipos de cambio a partir de resultados web suministrados en el prompt.
- Manejo de notas de memoria personal e indicación de que no sabe dar datos nuevos si no se proporcionan.
- Edición de texto, conversación multi-turno y enrutamiento de peticiones.
- Rechazo controlado de nombres o acontecimientos inventados (27/27 en las preguntas anti-alucinación del autor con etiquetas think).
- Compatibilidad con el endpoint de chat de llama-server, con el razonamiento devuelto en el campo `reasoning_content`.
- No documenta visión, audio, soporte multilingüe fuera del ruso ni tool calling explícito.

## Casos de uso

- Asistente doméstico local en un servidor casero: el modelo responde a peticiones breves de voz o texto con latencia baja en llama-server y un contexto de 8.192 tokens, ideal para un Raspberry o GPU doméstica.
- Gestión de recordatorios y memoria personal: el usuario adjunta notas en el formato `[ЗАМЕТКИ ИЗ МОЕЙ ЛИЧНОЙ ПАМЯТИ ...]` y el modelo responde solo a lo preguntado sin inventar.
- Consultas meteorológicas y financieras: con fragmentos `<web_results>` insertados en el mensaje, devuelve cifras concretas y cita la fuente, algo que el modelo base tiende a hacer mal.
- Procesamiento de fechas y cálculos domésticos: conversión de fechas, recetas a escala o cuentas simples, donde el modo con etiquetas think corrige los errores del modo rápido.
- Enrutamiento de intenciones en un sistema multiagente: el modelo decide a qué especialista derivar una petición y reconoce que no puede escribir en la memoria personal.
- Filtro de seguridad y detección de solicitudes fuera de alcance: el examen incluye categorías de seguridad y peticiones no realizables, en las que el modelo responde declarando su límite.
- Prototipado offline en rusos de aplicaciones hogareñas con GGUF Q8_0 en llama.cpp, sin dependencia de servicios en la nube.

## Benchmarks y rendimiento

Datos del autor sobre el conjunto `MrCoquin/ru-home-assistant-exam` (115 preguntas rusas, 99 corregidas automáticamente, 27 de anti-alucinación):

| Modelo | Modo | Correctas de 99 | No inventa de 27 | Fichas por respuesta |
|---|---|---|---|---|
| LFM3-1.7B | sin etiquetas think | 56 | 12 | 114 |
| LFM3-1.7B | con etiquetas think | 76 | 22 | 723 |
| Este modelo | sin etiquetas think | 77 | 26 | 29 |
| Este modelo | con etiquetas think | 88 | 27 | 112 |
| Muse Glimmer 1.5 30B (profesor) | esfuerzo bajo | 96 | 26 | 94 |

Notas del autor: las comparaciones se ejecutaron en llama.cpp b13552 con ajustes por defecto y muestreo guardado en cada GGUF; el profesor se midió un día antes con su muestreo recomendado. En aritmética el modelo obtiene 7/8 con etiquetas think frente a 3/8 sin ellas; en lógica, 4/4 frente a 1/4. Repetir el examen con el mismo modelo varía hasta 4 puntos, por lo que diferencias menores son ruido. El autor publica todas las respuestas en la carpeta `exam` del repositorio.

## Requisitos de hardware

- Pesos safetensors en `bfloat16`: con 1.7B parámetros, el fichero en bf16 rondaría los 3,4 GB, aunque el repositorio completo ocupa 5,3 GB por incluir GGUF. No se publican requisitos de VRAM exactos.
- GGUF Q8_0: aproximadamente 1,8-2 GB de pesos; apto para GPU de consumo con 8 GB o más (RTX 3060, RTX 4060, RTX 4070) y ejecutable en CPU con llama.cpp.
- VRAM estimada para inferencia en Q8_0: entre 3 y 4 GB incluyendo caché KV para contexto de 8.192 tokens (estimación orientativa, no indicada por el autor).
- Despliegue: llama.cpp (obligatorio un build con soporte LFM3, recomendado b13552), `llama-server` con `--jinja -c 8192`; posibilidad de usar transformers 5.24.1 con `trust_remote_code` y `dtype="bfloat16"`.
- Opciones como vLLM, TGI u Ollama no están documentadas por el autor.
- No se publican datos de latencia ni throughput.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento (examen del autor) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este modelo (LFM3-1.7B-ru-home-assistant) | 1.7B | No disponible | 88/99 con etiquetas think, 112 fichas | LFM1.0 | Hugging Face, GGUF + safetensors |
| LiquidAI/LFM3-1.7B base | 1.7B | No disponible | 76/99 con etiquetas think, 723 fichas | LFM1.0 | Hugging Face, GGUF oficial Q8_0 |
| Muse Glimmer 1.5 30B (profesor) | 30B | No disponible | 96/99, 94 fichas | Apache 2.0 | GGUF INT4 Q4_K disponible según el autor |

El modelo base es la comparación natural: este ajuste gana 12 puntos en el examen del autor y reduce fichas por respuesta de 723 a 112. El profesor de 30B obtiene 96/99, pero requiere del orden de 17 veces más parámetros y una GPU de gama alta o cuantización INT4 de tamaño mucho mayor.

## Limitaciones y advertencias

- Licencia LFM1.0 (etiquetada como `other`): puede imponer restricciones para uso comercial; conviene revisar `LICENSE` en el repositorio antes de usar en producción.
- Solo entrenado y evaluado en ruso; se desconoce su comportamiento en castellano u otros idiomas.
- Riesgo de alucinación residual: aunque obtiene 27/27 en las preguntas anti-invención del propio autor, el conjunto es pequeño y elaborado por el propio creador.
- El examen de 115 preguntas es privado y propio del autor; no está validado por terceros.
- El modo rápido comete errores en aritmética y lógica (3/8 y 1/4), por lo que no debe usarse en tareas de cálculo sin activar las etiquetas think.
- El prompt de sistema menciona otro modelo del entorno del autor («Qwen4 con memoria»); debe modificarse antes de usar fuera de ese ecosistema.
- Variabilidad de hasta 4 puntos entre ejecuciones del mismo modelo en el examen.
- Requiere soporte específico de LFM3 en llama.cpp (build b13552 o posterior) y código personalizado en transformers; algunas herramientas y servidores pueden no reconocer la arquitectura.
- No dispone de tool calling nativo, visión, audio ni capacidad de escritura en memoria.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/MrCoquin/LFM3-1.7B-ru-home-assistant
- Modelo base: https://huggingface.co/LiquidAI/LFM3-1.7B
- Conjunto de evaluación: https://huggingface.co/datasets/MrCoquin/ru-home-assistant-exam
- Repositorio del proyecto: https://github.com/Mr-Coquin/home-ai-server
- Licencia: `LICENSE` incluido en el repositorio de Hugging Face
