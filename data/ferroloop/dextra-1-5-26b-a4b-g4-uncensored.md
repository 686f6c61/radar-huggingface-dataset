# FerroLoop/Dextra-1.5-26B-A4B-G4-Uncensored

## Resumen

Dextra-1.5-26B-A4B-G4-Uncensored es un modelo de vision-lenguaje (image-text-to-text) desarrollado por FerroLoop, derivado mediante ajuste fino de la familia Gemma 4 de Google (concretamente de `google/gemma-4-26B-A4B-it` y del intermedio `trohrbaugh/gemma-4-26B-A4B-it-heretic-ara-v2`). El modelo está orientado a tareas de "computer use" y GUI grounding: interpretar capturas de pantalla o trayectos de cursor y actuar sobre interfaces gráficas, con innovaciones declaradas como "foveal zoom" y procesamiento de trayectorias de cursor.

Se trata de un modelo de arquitectura Mixture-of-Experts (MoE) con 26B parámetros totales y 4B activos (según la nomenclatura A4B), modificado para eliminar restricciones de contenido ("uncensored"/"abliterated"). Su relevancia radica en combinar capacidades de visión para agentes de escritorio con una ventana de contexto amplia y una licencia Apache 2.0, aunque el acceso está restringido (gated) en Hugging Face y el modelo es muy reciente y con escasa tracción (4 descargas, 0 likes en el momento de la consulta).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE) basada en Gemma 4, vision-lenguaje (image-text-to-text) |
| Parametros totales | 26B (según nomenclatura del ID; recuento sin verificar) |
| Parametros activos | 4B (según nomenclatura A4B; sin verificar) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; repo de 52.7 GB) |
| Idiomas soportados | inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (librería transformers) |

## Arquitectura y entrenamiento

El modelo emplea una arquitectura MoE de tipo transformer multimodal, heredada de Gemma 4, con 26B parámetros totales y 4B activos por token. El pipeline declarado es `image-text-to-text`, lo que implica un codificador visual acoplado a un decodificador de lenguaje. FerroLoop ha realizado un ajuste fino sobre el modelo base `FerroLoop/Dextra-1-26B-A4B-G4-Uncensored`, que a su vez deriva de `trohrbaugh/gemma-4-26B-A4B-it-heretic-ara-v2` y de `google/gemma-4-26B-A4B-it`.

Las innovaciones declaradas en las etiquetas del repositorio son: "pure-vision", "cursor-trajectory", "foveal-zoom" y "gui-grounding", orientadas a la interpretación de interfaces gráficas y trayectorias de cursor para agentes de computer use. El modelo ha sido sometido a un proceso de "abliteration" (eliminación de rechazos) para producir una variante "uncensored". No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, ni si se emplearon técnicas de RLHF o DPO.

## Capacidades

- Generación de texto conversacional en inglés.
- Comprensión de imágenes y texto combinados (image-text-to-text).
- GUI grounding: localización de elementos en capturas de pantalla.
- Computer use: interpretación de trayectorias de cursor y acciones sobre interfaces.
- Foveal zoom: mecanismo declarado de atención a regiones de la imagen (según etiquetas).
- Modo "uncensored"/abliterated: sin filtros de rechazo de contenido.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes multi-paso: no disponible explícitamente, aunque el enfoque computer use lo sugiere.
- Capacidades multilingües: limitadas al inglés.
- Capacidades de audio: no disponibles.

## Casos de uso

- Automatización de escritorio (computer use): el modelo puede interpretar capturas de pantalla y trayectorias de cursor para ejecutar acciones sobre aplicaciones de escritorio, aprovechando su entrenamiento específico en GUI grounding.
- Agentes de navegación web: integrado en un bucle de agente que recibe capturas del navegador y decide clics o entradas de texto, gracias a su pipeline image-text-to-text.
- Testing de interfaces gráficas: generación de pasos de prueba visuales a partir de capturas, comparando el estado esperado con el observado.
- Asistentes de accesibilidad: descripción de pantallas y localización de controles para usuarios con discapacidad visual, dado su enfoque en grounding visual.
- Extracción de información de documentos con layout complejo: el modelo puede procesar imágenes de documentos y devolver texto estructurado.
- Investigación en alineación y seguridad: al ser una variante abliterated, sirve como objeto de estudio para evaluar el impacto de eliminar rechazos en modelos multimodales.
- Prototipado de agentes RPA: sustitución de selectores frágiles por comprensión visual de la interfaz en flujos de automatización robótica de procesos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma fiable. El repositorio ocupa 52.7 GB en safetensors (probablemente en precisión bf16/fp16 para 26B parámetros), lo que sugiere del orden de 50-55 GB de VRAM en precisión completa; con cuantización a 8 bits rondaría 26-30 GB y a 4 bits unos 15-18 GB, aunque estos valores son estimaciones y no están confirmados.
- GPU recomendadas: no disponible en la información proporcionada; por tamaño, serían necesarias GPUs de datacenter (A100 80GB, H100) para precisión completa, o GPUs consumer de gama alta (RTX 4090 24GB) con cuantización agresiva.
- Cabe en consumer GPU: posiblemente en RTX 4090 con cuantización 4-bit, no confirmado.
- Opciones de despliegue: transformers (librería declarada); vLLM, llama.cpp, Ollama o TGI no están confirmados en la información proporcionada.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Dextra-1.5-26B-A4B-G4-Uncensored | 26B totales / 4B activos (MoE) | no disponible | Apache 2.0 | Gated en HF |
| google/gemma-4-26B-A4B-it | 26B totales / 4B activos (MoE) | no disponible | Gemma (términos propios) | Público en HF |
| FerroLoop/Dextra-1-26B-A4B-G4-Uncensored | 26B totales / 4B activos (MoE) | no disponible | Apache 2.0 | Gated en HF |

El modelo base de Google emplea la licencia Gemma con restricciones de uso comercial, mientras que Dextra-1.5 se distribuye bajo Apache 2.0, lo que facilita su uso comercial. La diferencia principal frente a Gemma 4 es el ajuste fino para computer use, GUI grounding y la eliminación de rechazos. No se dispone de datos de rendimiento comparativo.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados, pero el proceso de abliteration puede degradar la calidad en tareas que requieren matices de seguridad.
- Riesgo de alucinación: no evaluado; los modelos abliterated suelen mostrar mayor propensión a generar contenido no fiable al eliminar mecanismos de rechazo.
- Limitaciones de contexto o idioma: solo inglés; longitud de contexto no disponible.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el modelo base Gemma 4 tiene sus propios términos que podrían aplicar en cascada; conviene revisar la compatibilidad.
- Acceso restringido (gated): requiere aceptar condiciones en Hugging Face antes de descargar.
- Tracción mínima: 4 descargas y 0 likes; sin validación comunitaria ni benchmarks publicados.
- El recuento de parámetros no está verificado; no debe inferirse el tamaño de pesos ni la VRAM a partir del ID.
- Al ser "uncensored", no es adecuado para despliegues en producción sin filtros adicionales de moderación.

## Enlaces

- Hugging Face: https://huggingface.co/FerroLoop/Dextra-1.5-26B-A4B-G4-Uncensored
- Modelo base: https://huggingface.co/FerroLoop/Dextra-1-26B-A4B-G4-Uncensored
- Modelo intermedio: https://huggingface.co/trohrbaugh/gemma-4-26B-A4B-it-heretic-ara-v2
- Modelo original: https://huggingface.co/google/gemma-4-26B-A4B-it
