# 1bit-MONSTER/Qwen3.5-4B-GGUF-loom

## Resumen

Qwen3.5-4B-GGUF-loom es una tarjeta de despliegue (Loom card) publicada por 1bit-MONSTER para ejecutar el modelo Qwen3.5-4B de Qwen en hardware AMD con GPU integrada, concretamente el Ryzen AI Max+ 395 con arquitectura Strix Halo (gfx1151). No contiene pesos propios: actúa como envoltorio de programas `.loom` y un fichero `model.json` que apuntan al GGUF oficial de unsloth (Qwen3.5-4B-UD-Q4_K_XL) en una revisión fijada con su sha256. El objetivo es ofrecer una ruta de inferencia optimizada (Loom) sobre el stack HRX de AMD, con una ruta de respaldo basada en llama.cpp.

El modelo subyacente es un transformer de 4.000 millones de parámetros con capacidad multimodal (el repositorio base incluye un proyector `mmproj-F16.gguf`) y modo de razonamiento explícito (etiquetas think). La tarjeta añade, además, la carga de un modelo drafter de decodificación especulativa (Qwen3.5-4B-DFlash-Q8_0 de magnitudedev) para acelerar la generación.

La relevancia es doble: por un lado, demuestra la viabilidad de servir modelos de 4B con decodificación especulativa en una APU de consumo con memoria unificada; por otro, el autor marca explícitamente la cuantización UD-Q4_K_XL como por debajo de su umbral de calidad (93,1 % de coincidencia top-1 frente a BF16, con KLD medio de 0,0167, frente a un umbral del 95 %), por lo que recomienda Q8_0 o superior para uso en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (modelo base Qwen3.5-4B); tarjeta de despliegue Loom con decodificación especulativa DFlash |
| Parametros totales | 4 000 millones (modelo base) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF UD-Q4_K_XL (pesos principales), Q8_0 (drafter DFlash), F16 (proyector multimodal mmproj) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (pesos alojados en el repositorio upstream; esta tarjeta no los incluye) |

## Arquitectura y entrenamiento

El modelo base Qwen3.5-4B es un transformer de 4B parámetros distribuido en formato GGUF. La tarjeta Loom no reentrena ni modifica los pesos: define programas `.loom` y metadatos (`model.json` / `model.json.lock`) que indican a `loom-serve` qué ficheros descargar (con verificación sha256), cómo renderizar el prompt y qué drafter usar. Los programas derivan de `loom-fun/unsloth-Qwen3.5-4B-loom` y se regeneraron con `loom-skills port.sh` para la cuantización UD-Q4_K_XL de unsloth.

La innovación técnica principal es la integración de decodificación especulativa mediante el drafter DFlash Q8_0 (repositorio `magnitudedev/Qwen3.5-4B-DFlash-GGUF`, revisión fijada), que eleva el throughput de decodificación de aproximadamente 61,5 a 103 tok/s en prompts cortos y de 59,0 a 107,9 tok/s en prompts de 2K, según las mediciones del autor. No se dispone de información sobre el dataset de entrenamiento, el número de tokens, ni sobre si hubo RLHF o DPO en el modelo base.

## Capacidades

- Generación de texto y razonamiento con modo thinking explícito (etiquetas think), verificado en la comprobación de renderizado de prompt (21-23 tokens de entrada según el modo).
- Capacidad multimodal: el repositorio upstream incluye `mmproj-F16.gguf`, lo que habilita entrada de imagen además de texto.
- Decodificación especulativa con drafter DFlash para acelerar la generación.
- Inferencia en GPU AMD integrada (gfx1151) mediante el stack HRX/Loom, con ruta de respaldo llama.cpp.
- Soporte de tool calling, function calling y comportamiento agéntico: no disponible en la información proporcionada.
- Cobertura multilingüe: no disponible en la información proporcionada.

## Casos de uso

- Asistente local en estaciones de trabajo con APU Strix Halo: el modelo se sirve íntegramente en la GPU integrada con memoria unificada, sin necesidad de GPU discreta, lo que permite asistentes de texto y razonamiento en entornos de escritorio.
- Procesamiento de documentos con imagen: gracias al proyector multimodal `mmproj-F16.gguf`, se puede alimentar el modelo con capturas o páginas escaneadas para extracción de información y resumen.
- Razonamiento con traza explícita: el modo thinking permite obtener la cadena de razonamiento separada de la respuesta final, útil en tareas de verificación y auditoría de decisiones.
- Generación interactiva de baja latencia: con el drafter DFlash, la decodificación supera los 100 tok/s en la APU, adecuado para chat en streaming y autocompletado.
- Evaluación y benchmarking de stacks de inferencia: la tarjeta incluye una fila de gate (engine#3158) con métricas de prefill y decode comparando la ruta Loom con llama.cpp, útil como referencia reproducible para ingenieros de rendimiento.
- Prototipado de pipelines de IA en hardware de consumo: al requerir solo una APU Ryzen AI Max+ 395, permite desarrollar y validar flujos de trabajo antes de migrarlos a GPUs de datacenter.
- Servicio de inferencia en el borde (edge): el consumo moderado de una APU y la licencia Apache 2.0 facilitan despliegues en dispositivos locales con requisitos de privacidad.

## Benchmarks y rendimiento

Calidad de la cuantización UD-Q4_K_XL frente a BF16 (16 ventanas de 512 tokens de wikitext-2, CPU, `llama-perplexity --kl-divergence`):

| Metrica | Valor |
|---|---|
| KLD medio vs BF16 | 0,0167 |
| Coincidencia top-1 | 93,1 % |
| Umbral de calidad del autor | 95 % (no alcanzado) |

Rendimiento en AMD Ryzen AI Max+ 395 (gfx1151), 4 rondas intercaladas, un servidor a la vez:

| Prompt | Metrica | Ruta llama.cpp | Loom raw | Loom via `1bit serve` |
|---|---|---|---|---|
| Corto | prefill tok/s | 261,8 | 1328,5 | 1249,4 |
| Corto | decode tok/s | 61,5 | 105,2 | 103,0 |
| Largo 2K | prefill tok/s | 2156,0 | 3299,6 | 3294,8 |
| Largo 2K | decode tok/s | 59,0 | 107,9 | 107,9 |

Precisión del gate engine#3158 (greedy, thinking activado, 512 tokens, 8 prompts, comparación de la traza de razonamiento): 37,5 % de coincidencia con el árbitro CPU para esta tarjeta frente al 25,0 % de la ruta de referencia, ignorando espacios en blanco en los extremos (engine#3433). No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- GPU: exclusivamente AMD Ryzen AI Max+ 395 "Strix Halo" (gfx1151). La tarjeta está limitada a esa plataforma.
- VRAM/memoria: no se especifica cifra exacta; al tratarse de memoria unificada en una APU, los pesos de 4B en Q4_K_XL (aproximadamente 2,5 GB) más el drafter Q8_0 y el proyector F16 caben holgadamente en la memoria del sistema.
- GPU de consumo: no aplica a NVIDIA/AMD discretas; el stack está restringido a la APU indicada.
- Despliegue: `hrx-loom` 0.3.0 con `loom-fetch` y `loom-serve`; ruta de respaldo mediante llama.cpp.
- Latencia y throughput: prefill de 1249-3295 tok/s y decode de 103-108 tok/s en las mediciones del autor.
- Almacenamiento: los pesos se descargan del repositorio upstream y se verifican por sha256; esta tarjeta no los incluye.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Qwen3.5-4B (GGUF unsloth) | 4B | no disponible | Apache 2.0 | Hugging Face | Pesos de referencia; esta tarjeta los envuelve |
| Qwen3.5-4B-DFlash-GGUF | 4B | no disponible | Apache 2.0 | Hugging Face | Drafter de decodificación especulativa usado por la tarjeta |
| Qwen3.5-4B-GGUF-loom (esta ficha) | 4B | no disponible | Apache 2.0 | Hugging Face | Solo despliegue en Strix Halo; no portable a otras GPUs |

No se dispone de datos de benchmarks comparativos con otras alternativas de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- La cuantización UD-Q4_K_XL está por debajo del umbral de calidad del propio autor (93,1 % frente al 95 % exigido); se recomienda Q8_0 o superior para uso en producción.
- La tarjeta está restringida a AMD Ryzen AI Max+ 395 (gfx1151); no es portable a otras GPUs ni a CPU.
- No incluye los pesos: depende de la disponibilidad del repositorio upstream de unsloth en la revisión fijada.
- El modo thinking puede aumentar la latencia y el consumo de tokens; la comparación de trazas de razonamiento muestra discrepancias de espacios en blanco entre rutas (engine#3433).
- No se dispone de información sobre sesgos, tasas de alucinación ni cobertura idiomática del modelo base.
- La licencia Apache 2.0 permite uso comercial, pero debe verificarse la licencia de los artefactos auxiliares (drafter y proyector) en sus repositorios de origen.
- El rendimiento medido corresponde a una configuración concreta (1bit OS appliance, modo de energía balanced); los valores pueden variar en otros entornos.

## Enlaces

- Tarjeta en Hugging Face: https://huggingface.co/1bit-MONSTER/Qwen3.5-4B-GGUF-loom
- Repositorio base (unsloth): https://huggingface.co/unsloth/Qwen3.5-4B-GGUF
- Modelo original (Qwen): https://huggingface.co/Qwen/Qwen3.5-4B
- Drafter DFlash: https://huggingface.co/magnitudedev/Qwen3.5-4B-DFlash-GGUF
- Stack HRX de AMD: https://github.com/ROCm/hrx-system
- Programas Loom de origen: https://huggingface.co/loom-fun
- Issue del gate de rendimiento: https://github.com/1bit-MONSTER/engine/issues/3158#issuecomment-7115828650
- Perfil del autor: https://huggingface.co/1bit-MONSTER
