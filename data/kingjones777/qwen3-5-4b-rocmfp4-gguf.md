# kingjones777/Qwen3.5-4B-ROCmFP4-GGUF

## Resumen

Qwen3.5-4B-ROCmFP4-GGUF es una cuantización GGUF del modelo multimodal Qwen/Qwen3.5-4B (aproximadamente 4,2 mil millones de parámetros) creada por el usuario kingjones777 y orientada a GPUs AMD con soporte ROCm. El repositorio ofrece cuatro variantes cuantizadas (ROCmFP4 de 4 bits mixto y ROCmFPX de 6 y 8 bits) junto con el proyector multimodal `mmproj-BF16.gguf`, construidas directamente a partir del GGUF BF16 publicado en el Hub, sin reconversión.

La particularidad del proyecto es que emplea formatos de cuantización propietarios de ROCm (ROCmFP4, de 4,5 bits por peso con dos escalas por cada 32 pesos, y ROCmFPX), diseñados específicamente para GPUs AMD. Esto exige un build de llama.cpp compatible con ROCmFPX (el fork ROCmFPX o el motor Super Roc del autor); estos ficheros no cargan en llama.cpp estándar, Ollama ni LM Studio.

El modelo es relevante porque demuestra una ruta práctica para ejecutar un modelo multimodal de 4B en hardware AMD integrado de memoria unificada (Strix Halo, gfx1151), con velocidades medidas de 2077 tokens/s en preprocesado de prompt y 63,7 tokens/s en generación sobre un Ryzen AI Max+ 395 con 128 GB. La licencia Apache 2.0 permite uso comercial.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | No disponible en detalle; el modelo base es un transformer multimodal (pipeline image-text-to-text) con capas recurrentes, según la descripción de los ficheros de cuantización |
| Parámetros totales | 4.205.751.296 (metadatos del Hub) |
| Parámetros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | 131072 tokens (cargado en las pruebas del autor) |
| Tipos de cuantización | ROCmFP4 4,5 bits + Q6_K (4,82 bits/peso medio); ROCmFPX 6 y 8 bits combinados con Q8_0 (7,46 y 8,29–8,4 bits/peso medio); escalas y normas en FP32 |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (safetensors no disponible) |

## Arquitectura y entrenamiento

No se dispone de información detallada sobre la arquitectura interna ni sobre el proceso de entrenamiento del modelo base Qwen3.5-4B en la información proporcionada. La model card del repositorio cuantizado menciona que el modelo contiene capas feed-forward, capas de atención y capas recurrentes, lo que sugiere una arquitectura híbrida que combina atención con mecanismos recurrentes, pero no se especifica el detalle técnico. Tampoco se indican el número de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas de RLHF o DPO.

El trabajo técnico destacable de este repositorio es la cuantización en sí: cuatro variantes construidas a partir del GGUF BF16 del Hub, con normas y escalas en FP32, y un proyector multimodal `mmproj-BF16.gguf` de 0,68 GB. La variante Q4_0_ROCMFP4_COHERENT usa ROCmFP4 (4,5 bits por peso, dos escalas por cada 32 pesos) en capas feed-forward, atención y recurrentes, y Q6_K en el embedding de entrada. Las variantes ROCmFPX usan 6 u 8 bits según la capa. El autor indica que la receta AGENT eleva la aceptación de borradores especulativos, pero que Qwen3.5-4B no incluye drafter, por lo que ese beneficio no aplica; tampoco se proporciona un borrador MTP/EAGLE.

## Capacidades

- Generación de texto conversacional multi-turno, con ventana de contexto de hasta 131072 tokens.
- Entrada de imagen (pipeline image-text-to-text) mediante el proyector `mmproj-BF16.gguf`, aunque el build medido por el autor no soporta visión («Vision: unsupported by this build») y el uso de imagen requiere `-fa off`.
- Modo de razonamiento opcional (thinking) controlable por petición con `chat_template_kwargs.enable_thinking`; en el comando de ejemplo se desactiva con `--think off`. La model card menciona etiquetas think para dicho modo.
- Soporte de tool calling / function calling: el autor reporta 7/8 aciertos en llamadas a herramientas en modo required y 7/8 en modo auto.
- Generación de código: se midió una velocidad de 64,5 tokens/s (media de dos prompts de código).
- Capacidades multilingües: no disponibles.
- Caché de prompt: en la segunda vuelta se cachearon 6962 de 6986 tokens de prompt.

## Casos de uso

- Asistente local en hardware AMD Strix Halo: un usuario con un Ryzen AI Max+ 395 puede ejecutar el modelo con Super Roc o el fork ROCmFPX para un chatbot conversacional con contexto de 131072 tokens, aprovechando la memoria unificada de 128 GB y la cuantización de 4,82 bits/peso que reduce el fichero a 2,53 GB.
- Generación de código asistida en entorno local: con 64,5 tokens/s en generación de código y soporte de tool calling (7/8 en las pruebas del autor), el modelo puede integrarse en editores o flujos de revisión de código sin depender de la nube, siempre que el equipo tenga GPU AMD con los drivers y el fork compatibles.
- Agentes con llamadas a herramientas: el soporte de function calling permite construir flujos multi-paso donde el modelo decide qué herramienta invocar, útil para automatizaciones locales y pruebas de agentes en hardware AMD.
- Procesamiento de imágenes con texto (si el build lo soporta): el repositorio incluye el proyector multimodal BF16, por lo que en builds compatibles podría usarse para descripción de imágenes o preguntas sobre documentos escaneados, aunque el build medido por el autor no soporta visión y se requiere `-fa off`.
- Evaluación de cuantizaciones de precisión reducida: el repositorio incluye cuatro variantes con distintos bits por peso (4,82 a 8,4) y verificaciones de corrección (3/3 en todas), lo que permite comparar calidad y velocidad de cuantización en un mismo equipo.
- Despliegue en servidor local compatible con OpenAI: el autor ejecuta el modelo con `superroc serve` en localhost:8080 con nombre `qwen3.5-4b`, lo que permite desplegar un endpoint local para aplicaciones que consuman la API.
- Pruebas de integración con Lemonade: la model card documenta la instalación en Lemonade (`lemonade pull Qwen3.5-4B-ROCmFP4`), útil para desarrolladores que ya usen esa plataforma en equipos AMD.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks académicos (MMLU, HumanEval, GSM8K, etc.) en la información disponible. Los únicos datos de rendimiento son mediciones del autor en hardware específico:

| Métrica | Valor |
|---|---|
| Prompt tok/s (p1k) | 2077,3 |
| Prompt tok/s (p8k) | 2086,9 |
| Generation tok/s (p1k) | 63,7 |
| Generation tok/s (p8k) | 57,03 |
| Code generation tok/s | 64,5 (media de 2 prompts) |
| Tool calls (required / auto) | 7/8 / 7/8 |
| Prompt cache turno 2 (cacheado / prompt) | 6962 / 6986 tokens |
| Contexto cargado | 131072 tokens |
| Vision | no soportado por este build |
| Drafter | desactivado |
| Tiempo de carga | 2 s |

Medido en Ryzen AI Max+ 395, 128 GB, Super Roc 0.20.0 (candidata de release), una petición a la vez, el 2026-11-23.

Rendimiento por variante de cuantización (medido con `-ngl 999 -c 4096 -fa on -fit off`, 300 tokens, mediana de 3 ejecuciones, sobre la misma GPU):

| Fichero | ftype | Tamaño | token_embd | Decode | Corrección |
|---|---|---|---|---|---|
| `Qwen3.5-4B-Q4_0_ROCMFP4_COHERENT.gguf` | 102 | 2,37 GiB (2,53 GB) | Q6_K | 55,57 tok/s | 3/3 |
| `Qwen3.5-4B-Q6_0_ROCMFPX_AGENT.gguf` | 114 | 3,67 GiB (3,92 GB) | Q8_0 | 37,13 tok/s | 3/3 |
| `Qwen3.5-4B-Q8_0_ROCMFPX.gguf` | 111 | 4,07 GiB (4,36 GB) | Q8_0 | 37,25 tok/s | 3/3 |
| `Qwen3.5-4B-Q8_0_ROCMFPX_AGENT.gguf` | 115 | 4,12 GiB (4,42 GB) | Q8_0 | 36,92 tok/s | 3/3 |

## Requisitos de hardware

- El autor recomienda específicamente Strix Halo (Ryzen AI Max+ 395, gfx1151) con 128 GB de memoria unificada.
- Existe una build de vista previa (AMD Preview 1) para RDNA 3 (gfx1100, gfx1101, gfx1102, gfx1103), otras variantes RDNA 3.5 (gfx1150, gfx1152) y RDNA 4 (gfx1200, gfx1201), sin velocidades publicadas todavía.
- La variante 4-bit ocupa 2,53 GB de fichero y las de 8 bits entre 3,92 y 4,42 GB, más 0,68 GB del proyector `mmproj-BF16.gguf`. Si la GPU tiene menos memoria que el modelo, algunas capas pueden residir en memoria de sistema a menor velocidad.
- No constan requisitos de VRAM para NVIDIA ni datos de ejecución en GPUs consumer NVIDIA; el formato está orientado a AMD.
- Opciones de despliegue documentadas: Super Roc (`superroc serve`), builds de ROCmFPX en las «Strix Halo toolboxes» de kyuz0 y Lemonade (`lemonade pull Qwen3.5-4B-ROCmFP4`). No carga en llama.cpp estándar, Ollama ni LM Studio.
- Latencia y throughput estimados: 2 s de carga, 2077,3 tokens/s de prompt (p1k) y 63,7 tokens/s de generación (p1k) en Ryzen AI Max+ 395; en la comparativa por variante con `-c 4096`, entre 36,92 y 55,57 tokens/s de decodificación según el fichero.
- Recomendación del autor: elegir la variante 4-bit (ftype 102), la más rápida y pequeña, con las mismas respuestas que las de 8 bits. La variante Q6_0_ROCMFPX_AGENT (114) se describe como la peor opción porque es más grande que la de 4 bits y más lenta que la de 8 bits.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Cuantización objetivo | Licencia | Plataforma |
|---|---|---|---|---|---|
| Qwen3.5-4B-ROCmFP4-GGUF (este) | 4.205.751.296 | 131072 | ROCmFP4 / ROCmFPX (4,82 a 8,4 bits/peso) | Apache 2.0 | AMD ROCm (gfx1151 prioritario; vista previa RDNA 3, 3.5 y 4) |
| Qwen/Qwen3.5-4B (base del repositorio) | No disponible | No disponible | GGUF BF16 de origen | Apache 2.0 | Generico |
| llama.cpp estándar / Ollama | No disponible | No disponible | No compatible con estos ficheros ROCmFP4/ROCmFPX | No aplica | GPU variadas; incompatible con este repo |

No se dispone de información sobre modelos comparables de la misma categoría (4B multimodal cuantizado para AMD) en la información proporcionada.

## Limitaciones y advertencias

- Requiere un build de llama.cpp compatible con ROCmFPX (fork ROCmFPX o Super Roc); los ficheros no cargan en llama.cpp estándar, Ollama ni LM Studio.
- Hugging Face no reconoce los tipos de tensor ROCmFP4 y puede mostrar una etiqueta de cuantización incorrecta para el repositorio; los datos fiables se leen en la tabla de precisión de los propios ficheros.
- El build medido por el autor no soporta visión, pese a ser un modelo image-text-to-text; el uso de imagen requiere `-fa off` y un build que sí la soporte.
- La variante Q6_0_ROCMFPX_AGENT no aprovecha la receta AGENT porque Qwen3.5-4B no incluye drafter especulativo.
- Las velocidades publicadas solo corresponden a Strix Halo; para RDNA 3, RDNA 4 y otras RDNA 3.5 no hay datos y solo existe una build de vista previa.
- Idiomas soportados: no disponibles en la información del repositorio.
- No se han publicado benchmarks académicos de calidad, por lo que no hay evidencia objetiva del impacto de la cuantización en tareas de razonamiento o código más allá de las comprobaciones de corrección 3/3 del autor.
- Riesgo de alucinación, sesgos conocidos y restricciones comerciales específicas más allá de la licencia Apache 2.0: no disponibles en la información proporcionada.
- Si la GPU tiene menos memoria que el modelo, parte de las capas pasa a memoria de sistema con la consiguiente pérdida de velocidad.

## Enlaces

- Hugging Face: https://huggingface.co/kingjones777/Qwen3.5-4B-ROCmFP4-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- ROCmFPX (fork de llama.cpp): https://github.com/charlie12345/ROCmFPX
- Super Roc: https://github.com/kingjones30/superroc
- AMD Preview 1: https://github.com/kingjones30/superroc/releases/tag/amd-preview-1
- Issue #4 (reportes de compatibilidad): https://github.com/kingjones30/superroc/issues/4
- Documentación de Lemonade: https://github.com/kingjones30/superroc/blob/main/docs/LEMONADE.md
