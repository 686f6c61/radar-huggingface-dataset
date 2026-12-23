# Mr-J-369/Fancy_Special_LLMs

## Resumen

Fancy Special LLMs es una colección de builds GGUF cuantizados y adaptadores LoRA derivados de `Mr-J-369/gemma-4-E4B-it-heretic`, un fine-tuning de `google/gemma-4-E4B-it` realizado por el autor Mr-J-369. El modelo está especializado en roleplay conversacional sin censura, generación de escenas para Stable Diffusion mediante etiquetas `<scene_prompt>`, simulación de feeds sociales y llamadas a herramientas con formato JSON nativo. Su propósito principal es servir como motor de inferencia en dispositivo para la aplicación móvil Fancy AI, disponible en Google Play.

La relevancia del modelo radica en su orientación a despliegue en hardware móvil: se distribuye en variantes Q4_0-Pure, Q4_K_M y Q8_0 optimizadas para CPU con KleidiAI, GPU Adreno y NPU Hexagon de SoCs Snapdragon, además de builds estándar para escritorio. Cada carpeta de versión incluye los pesos GGUF, el adaptador LoRA y el dataset `.jsonl` exacto empleado en el entrenamiento, lo que facilita la reproducibilidad.

El modelo soporta diez idiomas declarados (inglés, árabe, español, japonés, francés, alemán, ruso, coreano, portugués e italiano) y se publica bajo licencia Apache 2.0. El repositorio ocupa 17,8 GB e incluye múltiples variantes de cuantización. No se dispone de información detallada sobre el número exacto de parámetros ni la longitud de contexto en la documentación proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer derivado de Gemma 4 E4B (detalles específicos no disponibles) |
| Parametros totales | No disponible |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q4_0-Pure, Q4_K_M, Q8_0 (GGUF, con calibración imatrix donde aplica) |
| Idiomas soportados | en, ar, es, ja, fr, de, ru, ko, pt, it |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF, safetensors (adaptador LoRA), JSONL (dataset de entrenamiento) |

## Arquitectura y entrenamiento

El modelo parte de `Mr-J-369/gemma-4-E4B-it-heretic`, una versión abliterada mediante Heretic v2.1.0 ARA de `google/gemma-4-E4B-it`. Según la model card, esta base presenta 5 rechazos por cada 100 solicitudes y una divergencia KL de 0,0206 respecto al modelo original, lo que indica que la abliteración reduce el comportamiento de rechazo manteniendo la distribución de salida cercana al modelo de referencia. La arquitectura subyacente es la de Gemma 4 E4B, aunque la documentación disponible no detalla el número de capas, dimensiones ni mecanismos de atención concretos.

El entrenamiento combina destilación desde profesores especializados en roleplay sin censura (como `Assistant_Pepe` y `Artemis-31B`) con profesores de alta instrucción para escenas y anclajes (como `Gemma-4-31B`). Se aplicaron adaptadores LoRA sobre la base, y cada carpeta de versión incluye el dataset `.jsonl` exacto utilizado. La cuantización se realiza convirtiendo primero a BF16 y aplicando `llama.cpp` con calibración `llama-imatrix` en las variantes k-quant. No se especifica el número total de tokens de entrenamiento ni la composición detallada del dataset más allá de la referencia a los profesores.

## Capacidades

- Generación de texto conversacional con voz de personaje en primera persona, orientada a roleplay sin censura.
- Generación de etiquetas `<scene_prompt>` en inglés para Stable Diffusion, describiendo apariencia física de los personajes sin filtrar nombres.
- Conversación multilingüe en diez idiomas con generación de `<scene_prompt>` siempre en inglés para generación de imágenes en dispositivo.
- Formateo de feeds sociales simulados (`Ustagram`, `Rebbit`, `Y`, `Dare`) con campos `#:`, `r/:`, `dare:`, `post:`, `caption:` y respuestas con foto opcional en comentarios.
- Creación de personajes estructurados (`Root Creator`) con campos `name`, `handle`, `personality`, `description`, `scene`, `first_message` y `appearance`, preservando los marcadores `{{char}}` y `{{user}}`.
- Modo terminal con etiquetas `<sudo>` para comandos Linux y de programación concisos.
- Llamadas a herramientas nativas con etiquetas `<tool_call>` y alineación con function calling en JSON.
- Compatibilidad con endpoints de inferencia estándar (etiqueta `endpoints_compatible`).
- Capacidad de razonamiento multi-paso y uso de agentes mediante tool calling.

## Casos de uso

- Aplicación móvil de roleplay conversacional: el modelo está optimizado para Fancy AI y sus variantes Q4_0-Pure y Q4_K_M reducen el consumo de RAM y el tiempo de arranque en SoCs Snapdragon, permitiendo conversaciones multi-turno fluidas en dispositivo sin conexión a servidores.
- Generación de ilustraciones en dispositivo: las etiquetas `<scene_prompt>` producen prompts en inglés para Stable Diffusion a partir de conversaciones en cualquiera de los diez idiomas soportados, lo que permite integrar generación de imágenes local en apps móviles.
- Simulación de redes sociales y feeds: el modelo formatea publicaciones y comentarios con campos estructurados (`#:`, `r/:`, `dare:`, `post:`, `caption:`), útil para prototipos de apps sociales, juegos de rol textuales o generación de contenido ficticio.
- Creación de personajes para juegos o narrativa interactiva: la capacidad `Root Creator` genera fichas completas con personalidad, descripción, escena inicial y apariencia, manteniendo los marcadores de plantilla para su uso posterior en motores de chat.
- Asistente de terminal y programación en móvil: el modo `<sudo>` permite obtener comandos Linux concisos desde el teléfono, adecuado para administración remota ligera o consultas rápidas de shell.
- Agentes con tool calling en aplicaciones Android: la alineación nativa con `<tool_call>` y JSON permite integrar el modelo en flujos de agentes que invocan funciones locales (calendario, archivos, APIs) desde una app móvil.
- Evaluación de modelos abliterados en investigación: al incluir el adaptador LoRA y el dataset `.jsonl` de entrenamiento, el repositorio sirve como referencia reproducible para estudiar técnicas de abliteración y destilación en modelos pequeños.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita. El repositorio ocupa 17,8 GB en total, pero incluye múltiples variantes de cuantización, adaptador LoRA y datasets, por lo que el tamaño de cada build individual no se detalla.
- GPU recomendadas: no se especifican modelos de GPU de escritorio. La model card menciona optimización para CPU con KleidiAI, GPU Adreno y NPU Hexagon en SoCs Snapdragon.
- Cabe en GPU consumer: no disponible. La orientación principal es móvil, aunque las variantes Q4_K_M y Q8_0 se describen como aptas para escritorio y dispositivos de alta RAM.
- Opciones de despliegue: llama.cpp (mencionado explícitamente), llama-imatrix para calibración, y compatibilidad con endpoints estándar. No se mencionan vLLM, Ollama ni TGI.
- Latencia y throughput: no disponibles. La model card indica que Q4_0-Pure ofrece el arranque en frío más rápido, el menor consumo de RAM y el mayor tok/s en SoCs Snapdragon, pero sin cifras concretas.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de especificaciones detalladas de los modelos comparables en la información proporcionada. La model card menciona como profesores de destilación a `Assistant_Pepe`, `Artemis-31B` y `Gemma-4-31B`, y como base a `google/gemma-4-E4B-it`, pero no se ofrecen tablas comparativas de rendimiento, contexto o licencia para estos modelos.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Fancy Special LLMs | No disponible | No disponible | Apache 2.0 | Hugging Face (GGUF, LoRA, JSONL) |
| gemma-4-E4B-it-heretic | No disponible | No disponible | No disponible | Hugging Face |
| google/gemma-4-E4B-it | No disponible | No disponible | No disponible | Hugging Face |
| Artemis-31B | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- El modelo está etiquetado como `not-for-all-audiences` y entrenado para roleplay sin censura, por lo que puede generar contenido explícito o inapropiado para menores o entornos profesionales.
- La abliteración reduce los rechazos (5/100 según la model card), lo que implica una menor adherencia a salvaguardas de seguridad y un mayor riesgo de generar contenido dañino.
- Riesgo de alucinación no cuantificado; no se han publicado benchmarks que permitan estimar su fiabilidad en tareas factuales.
- La longitud de contexto no está documentada, lo que dificulta planificar conversaciones largas o tareas de recuperación de información.
- Aunque la licencia es Apache 2.0, el modelo base `google/gemma-4-E4B-it` puede tener condiciones adicionales de uso que no se detallan en la información disponible; conviene verificar la licencia del modelo original antes de uso comercial.
- El modelo está optimizado para la aplicación Fancy AI y sus formatos específicos (`<scene_prompt>`, `<sudo>`, `<tool_call>`), por lo que su comportamiento fuera de esos patrones puede degradarse.
- No se proporcionan datos sobre sesgos por idioma o cultura; el soporte multilingüe declarado no garantiza calidad uniforme en los diez idiomas.
- La información sobre parámetros totales y arquitectura interna es insuficiente para estimar requisitos de hardware con precisión.

## Enlaces

- Hugging Face: https://huggingface.co/Mr-J-369/Fancy_Special_LLMs
- Modelo base: https://huggingface.co/Mr-J-369/gemma-4-E4B-it-heretic
- Fancy AI en Google Play: https://play.google.com/store/apps/details?id=com.fancyai
- Apoyo al autor: https://ko-fi.com/mrj369
