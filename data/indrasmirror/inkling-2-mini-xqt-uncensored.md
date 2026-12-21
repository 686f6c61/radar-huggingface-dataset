# IndrasMirror/Inkling-2-Mini-XQT-Uncensored

## Resumen

Inkling-2-Mini-XQT-Uncensored es una cuantización de precisión mixta del modelo multimodal Inkling-2-Mini de Thinking Machines, publicada por IndrasMirror. Se trata de una variante "uncensored" (abliterated) que incorpora la edición de rechazo Unbound v3 de nokeep, orientada a eliminar las negativas del modelo base ante peticiones legítimas. El modelo conserva la arquitectura `inkling2_loop` del original, un transformer con bucles (looped transformer) y mezcla de expertos (MoE), con 26.070.390.272 parámetros totales en pesos completos.

Su relevancia radica en el empaquetado: el archivo GGUF ocupa 10,94 GB, lo que permite cargar el modelo completo junto con 32K de contexto en una GPU de 12 GB (RTX 3060 12 GB, RTX 4070, RTX 5070). Esto se logra mediante tipos de tensor con codificación trellis (TQP5/TQP6/TQP7, de 2,6 a 3,6 bits por peso) aplicados a los expertos enrutados, manteniendo el backbone denso en 8 bits (Q8_0). Es una alternativa al archivo estándar XQ (13,93 GB) para equipos con menos VRAM.

La contrapartida es que solo funciona en el motor Xolotl (versión main del 28 de noviembre de 2026 o posterior), ya que llama.cpp, LM Studio y Ollama no reconocen los tipos trellis y rechazan cargar el archivo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Looped transformer con MoE (`inkling2_loop`) |
| Parametros totales | 26.070.390.272 |
| Parametros activos | no disponible |
| Longitud de contexto | Hasta 524.288 con `--kv-vram 32768`; 32K en 12 GB de VRAM; 262.144 en RTX 4090 |
| Tipos de cuantizacion | Mixta: NVFP4 (expertos seleccionados), trellis TQP5/TQP6/TQP7 (2,6/3,1/3,6 bits por peso), tipos estándar de 2 bits, backbone denso Q8_0 |
| Idiomas soportados | Inglés (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (10,94 GB) con tipos trellis propietarios de Xolotl |

## Arquitectura y entrenamiento

El modelo base es Inkling-2-Mini de Thinking Machines, con arquitectura `inkling2_loop`: un transformer con capas en bucle y mezcla de expertos. La cuantización XQT aplica precisión mixta por capa y por experto: los expertos enrutados donde más importa conservan el NVFP4 oficial bit a bit, mientras que el resto se almacena en formatos trellis TQP5/TQP6/TQP7 o en tipos estándar de 2 bits. El backbone denso se mantiene en Q8_0, idéntico al archivo XQ, incluyendo la atención modificada por Unbound v3 de nokeep.

La edición Unbound v3 es una intervención de tipo abliteration que elimina la dirección de rechazo en la atención, permitiendo respuestas sin negativas ante contenido que el modelo base rechazaría. El proceso de cuantización incluyó una pasada de reparación que gastó los últimos 0,5 GB del presupuesto de 11 GB en las capas de expertos con mayor daño medido, reduciendo los flips de token en posiciones sensibles de 327 (en un build plano de 10,4 GB) a 303.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO en el modelo base.

## Capacidades

- Generación de texto y razonamiento, con modo de thinking opcional (etiquetas think) desactivable.
- Comprensión de imágenes: el pipeline es `image-text-to-text`, aunque el codificador visual (`mmproj-...-F16.gguf`) se descarga por separado desde el repo XQ y ocupa aproximadamente 1 GB de VRAM.
- Generación de código: 21/21 en HumanEval (cada 8.º problema) en la evaluación del autor.
- Matemáticas: 83,3-91,7 % en MATH-24 con thinking activado y temperatura 1.
- Tool calling y function calling: 10/10 en selección de herramienta en la evaluación del autor.
- Agentes y razonamiento multi-paso: 3/3 en bucles de corrección de bugs y 2 de 6 tareas resueltas en Gauntlet v3-small (contexto de 128K).
- Multilingüe: solo inglés según los metadatos.
- Sin censura: la edición Unbound v3 elimina los rechazos del modelo base.
- Edición opcional think-less mediante vectores de dirección WSP (`think-less/wsp-inkling-loop.gguf`, 37 KB) sobre las capas de bucle 10-16.

## Casos de uso

- Asistente de código en local con GPU de 12 GB: el modelo cabe completo en VRAM con 32K de contexto, permitiendo autocompletado y generación de código en un equipo de escritorio con RTX 3060 12 GB sin depender de la nube.
- Atención al cliente automatizada: los 32K de contexto en 12 GB (o hasta 500K con `--kv-vram`) permiten conversaciones multi-turno con historial extenso y documentos de referencia adjuntos.
- Agentes autónomos con tool calling: el 10/10 en selección de herramienta y el soporte de bucles de corrección de bugs lo hacen adecuado para pipelines agénticos que invocan APIs y corrigen errores de forma iterativa.
- Análisis de documentos e imágenes: el pipeline image-text-to-text permite extraer información de capturas, diagramas o PDFs escaneados cargando el codificador visual (1 GB adicional de VRAM).
- Investigación sobre modelos sin censura: útil para estudiar el comportamiento de modelos abliterated y comparar con el modelo base en tareas de seguridad y alineamiento.
- Procesamiento de contexto largo en local: con `--kv-vram 32768` y `--kv-sparse 2048` se pueden manejar prompts de hasta 500K tokens en una GPU de 12 GB, adecuado para resúmenes de repositorios o análisis de logs extensos.
- Despliegue en estaciones de trabajo con RTX 4090: el modelo completo y todo el KV en VRAM (16,3 GB usados con contexto de 262.144) ofrece 2.361-2.937 tok/s de prefill y 124-132 tok/s de decode, suficiente para servir a varios usuarios en local.

## Benchmarks y rendimiento

Resultados publicados por el autor en Xolotl sobre RTX 4090 (28 de noviembre de 2026), comparando con el XQT anterior de 13,9 GB (Unbound v2):

| Benchmark | XQT anterior (13,9 GB) | Este archivo (10,9 GB) |
|---|---|---|
| MMLU (muestra de 100, greedy, thinking off) | 78 % | 77 % |
| HumanEval (cada 8.º problema, 21) | 20/21 | 21/21 |
| Tool choice (10) / bucles de corrección (3) | 10/10, 3/3 | 10/10, 3/3 |
| MATH-24 (temp 1, thinking on, 3 semillas) | 83,3 / 87,5 / 83,3 % | 91,7 / 91,7 / 83,3 % |
| Gauntlet v3-small (6 tareas agénticas, greedy, 128K) | no ejecutado | 2 de 6 resueltas, puntuación media 0,72 |

Fidelidad respecto al modelo original Unbound v3 (18.710 posiciones de siguiente token generadas por el modelo a precisión completa; "flip" es un cambio de token en las 1.338 posiciones sensibles donde el original duda):

| Modelo | Tamaño | Flips en posiciones sensibles |
|---|---|---|
| Original Unbound v3 (expertos NVFP4) | 22,9 GB | 0 |
| XQ estándar | 13,9 GB | 222 |
| Este archivo | 10,9 GB | 303 |
| Build plano de 10,4 GB (antes de la pasada de reparación) | 10,4 GB | 327 |

Rendimiento en RTX 3060 12 GB (modelo completo en VRAM, `--kv-type k8v4`, prompt de 8K y 512 tokens generados):

| Contexto | VRAM usada | Prefill | Decode |
|---|---|---|---|
| 32K | 10,9 GB | 765 tok/s | 48,3 tok/s |
| 64K | 11,3 GB | 516 tok/s | 48,4 tok/s |

Rendimiento en RTX 4090 24 GB (modelo y todo el KV en VRAM, `--context 262144 --kv-type k8v4`, 16,3 GB usados, 256 tokens generados):

| Prompt | Prefill | Decode |
|---|---|---|
| 8K | 2.361 tok/s | 132,2 tok/s |
| 32K | 2.937 tok/s | 124,6 tok/s |

## Requisitos de hardware

- VRAM para inferencia: 10,9 GB con contexto de 32K; 11,3 GB con 64K; 16,3 GB en RTX 4090 con contexto de 262.144 y KV completo en VRAM.
- GPU recomendadas: RTX 3060 12 GB, RTX 4070, RTX 5070 para el archivo completo con 32K; RTX 4090 24 GB para contexto largo (262K).
- Cabe en GPU de consumo de 12 GB: sí, es el objetivo del empaquetado. El codificador visual añade aproximadamente 1 GB de VRAM.
- Opciones de despliegue: exclusivamente Xolotl (main del 28 de noviembre de 2026 o posterior). llama.cpp, LM Studio, Ollama y otros motores GGUF rechazan el archivo por los tipos trellis. Para esos motores debe usarse el archivo XQ estándar.
- Contexto largo en 12 GB: `--kv-vram 32768` mantiene 32K de la caché K/V en la GPU y el resto en RAM del sistema, permitiendo `--context 524288` con 10,9-11,6 GB de VRAM. `--kv-sparse 2048` acelera el decode a contexto largo leyendo solo las páginas K/V más relevantes.
- Latencia y throughput: 48,3-48,4 tok/s de decode en RTX 3060 12 GB; 124,6-132,2 tok/s en RTX 4090 24 GB. El prefill en RTX 3060 requiere `XOLOTL_TQP_MMQ=1` (lo activa el wrapper `xol-inkling-3060`).

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Inkling-2-Mini-XQT-Uncensored (este) | 26,07B | Hasta 524K con KV en RAM; 32K en 12 GB | Apache 2.0 | Solo Xolotl |
| Inkling-2-Mini-XQ-Uncensored | 26,07B | Igual que el anterior | Apache 2.0 | Motores GGUF estándar |
| Inkling-2-Mini-Unbound (nokeep) | no disponible | no disponible | Apache 2.0 | no disponible |
| Inkling-2-Mini (base, Thinking Machines) | 26,07B | no disponible | Apache 2.0 | no disponible |

El archivo XQ estándar (13,93 GB) es 3 GB más grande y ligeramente más fiel al original (222 flips frente a 303), pero no cabe en 12 GB. El original Unbound v3 con expertos NVFP4 ocupa 22,9 GB y no es viable en GPU de consumo. No se dispone de datos de benchmarks de los modelos comparables en la información proporcionada.

## Limitaciones y advertencias

- Solo inglés: los metadatos indican `language: en`; el rendimiento en otros idiomas no está garantizado.
- Dependencia total de Xolotl: los tipos trellis TQP5/TQP6/TQP7 son propietarios y ningún otro motor GGUF los soporta. Requiere Xolotl main del 28 de noviembre de 2026 o posterior.
- Pérdida de fidelidad por cuantización: 303 flips en posiciones sensibles frente a 0 del original; mayor deriva que el archivo XQ estándar (222 flips).
- Edición uncensored: la abliteration Unbound v3 elimina los rechazos, lo que aumenta el riesgo de generar contenido inapropiado o dañino sin salvaguardas. No es adecuado para despliegues públicos sin filtros adicionales.
- Riesgo de alucinación: no se han publicado tasas de alucinación; como cualquier modelo cuantizado de 2-3 bits en expertos, puede degradarse en tareas fuera de la distribución evaluada.
- Benchmarks limitados: MMLU con muestra de 100 preguntas y HumanEval con 21 problemas; los resultados tienen alta varianza y no equivalen a evaluaciones completas.
- Contexto largo en 12 GB: el decode más allá de 32K está limitado por el ancho de banda de la RAM con atención exacta; `--kv-sparse 2048` es una aproximación opt-in que puede afectar a la precisión.
- Licencia Apache 2.0: permite uso comercial, pero el modelo base y la edición Unbound deben cumplir también sus respectivas licencias.
- El archivo XQT anterior (13,9 GB, Unbound v2) fue reemplazado bajo el mismo nombre; permanece en el historial del repo.

## Enlaces

- Hugging Face (este modelo): https://huggingface.co/IndrasMirror/Inkling-2-Mini-XQT-Uncensored
- Archivo XQ estándar: https://huggingface.co/IndrasMirror/Inkling-2-Mini-XQ-Uncensored
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Edición Unbound de nokeep: https://huggingface.co/nokeepai/Inkling-2-Mini-Unbound
- Motor Xolotl: https://github.com/Indras-Mirror/Xolotl
- Documentación de Inkling en Xolotl: https://github.com/Indras-Mirror/Xolotl/blob/main/docs/INKLING.md
- Weight-space programming (Concept Country): https://concept.country/research/weight-space-programming
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
- Paper referenciado en tags (arXiv:2406.11235): https://arxiv.org/abs/2406.11235
