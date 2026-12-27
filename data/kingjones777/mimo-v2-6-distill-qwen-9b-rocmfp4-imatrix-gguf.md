# kingjones777/MiMo-V2.6-Distill-Qwen-9B-ROCmFP4-imatrix-GGUF

## Resumen

MiMo-V2.6-Distill-Qwen-9B-ROCmFP4-imatrix-GGUF es una cuantización en formato GGUF del modelo XiaomiMiMo/MiMo-V2.6-Distill-Qwen-9B, publicada por el usuario kingjones777. El modelo base es un distill multimodal (pipeline image-text-to-text) de 9B parámetros orientado a razonamiento, uso de herramientas y trabajo agéntico, y esta versión concreta reempaqueta dos niveles de cuantización ROCmFP4 con matriz de importancia (imatrix) para GPUs AMD, específicamente el chip Strix Halo (gfx1151, Ryzen AI Max+ 395, Radeon 8060S).

La relevancia de esta ficha radica en que es una de las pocas builds GGUF de 4 bits diseñadas de forma nativa para ROCm en GPUs de consumo AMD de gran memoria (hasta 128 GB unificados), con cuantización ROCmFP4 (4,25–4,5 bits por peso) en lugar de Q4_0/Q4_K_M convencionales. Incluye dos variantes: FAST (4,76 GB, Q4_0-ROCmFP4 puro) y STRIX_LEAN (5,24 GB, mixta con cabeza de salida en Q6_K y embedding de entrada en Q5_K).

El autor advierte de forma explícita de que la imatrix aplicada no mejora la perplejidad en prosa respecto a las builds planas del mismo modelo; los datos medidos se publican en la propia model card, lo que permite evaluar el compromiso tamaño/calidad con transparencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text) con capas recurrentes; base XiaomiMiMo/MiMo-V2.6-Distill-Qwen-9B |
| Parametros totales | 8.953.803.264 (≈8,95B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 131.072 tokens (según la línea de comandos de Super Roc incluida en la model card) |
| Tipos de cuantizacion | ROCmFP4 4,25 bits (1 escala/32 pesos) y 4,5 bits (2 escalas/32 pesos); mezcla con Q6_K (6,56 bits) y Q5_K (5,5 bits) en la variante STRIX_LEAN |
| Idiomas soportados | no disponible (el modelo base es un distill de Qwen-9B, multilingüe por herencia, pero no se documenta lista) |
| Licencia | MIT |
| Formato de pesos | GGUF (llama.cpp y Super Roc); repo de 10,0 GB en total |

## Arquitectura y entrenamiento

El modelo es un distill de XiaomiMiMo/MiMo-V2.6-Distill-Qwen-9B, un modelo multimodal de ~9B parámetros que hereda la arquitectura de Qwen-9B con capacidad de visión (pipeline `image-text-to-text`). La model card menciona explícitamente "recurrent layers" dentro de las capas cuantizadas en ROCmFP4, lo que sugiere una arquitectura híbrida con componentes recurrentes además de atención, si bien no se detalla la proporción ni el diseño exacto. Normas y escalas se mantienen en FP32.

No se documentan datos de entrenamiento (número de tokens, composición del dataset, uso de RLHF/DPO) ni detalles del distillation en la información proporcionada. La cuantización utiliza un formato específico de AMD denominado ROCmFP4, que almacena los pesos en bloques de 32 con 1 o 2 escalas (4,25 o 4,5 bits efectivos), y el autor aplica una importancia-matrix (imatrix) generada con un corpus mixto (prosa, código y chat). La innovación técnica destacable es precisamente ese formato ROCmFP4 con kernels propios (proyecto Super Roc) y la variante STRIX_LEAN, que promueve a Q6_K la cabeza de salida y a Q5_K el embedding de entrada para preservar calidad donde más impacta.

## Capacidades

- Generación de texto con razonamiento en cadena (modo thinking activable por petición con `chat_template_kwargs.enable_thinking`).
- Visión multimodal: acepta imagen + texto como entrada (pipeline `image-text-to-text`; el `mmproj` de visión se distribuye en el repo hermano de builds planas, no en este).
- Soporte de tool calling / function calling: la model card reporta 5/8 tool calls correctos en modo required y 4/8 en modo auto.
- Razonamiento multi-paso y flujo agéntico: el modelo base es un distill orientado a uso de herramientas.
- Generación de código (la medición de rendimiento incluye dos prompts de código).
- Contexto largo de hasta 131.072 tokens con caché de prompt (se midió caché de 6.962/6.986 tokens en el segundo turno).
- Multilingüismo heredado del base Qwen-9B (no se lista oficialmente).

## Casos de uso

- Asistente local de código en un Ryzen AI Max+ 395: con 41–43 tok/s de generación medidos y 131k de contexto, es viable para autocompletado, revisión y refactorización de ficheros grandes en un portátil o mini-PC sin GPU dedicada NVIDIA.
- Agentes con tool calling en local: la propia medición (5/8 tool calls en required) indica que el modelo emite llamadas a funciones de forma razonable; encaja en flujos de automatización de escritorio o agentes de sistemas internos en hardware AMD.
- Procesamiento de documentos largos con imágenes: al ser multimodal con 131k de contexto, sirve para extraer información de PDFs, capturas o diagramas acompañados de texto largo.
- Chat de atención técnica offline: despliegue con Super Roc o Lemonade en una máquina con GPU AMD Strix Halo, sin conexión a internet, manteniendo la conversación en memoria con caché de prompt (ahorro de ~99% de tokens en turnos encadenados).
- Prototipado y evaluación de cuantizaciones: la model card publica perplejidades comparadas (FAST 8,7748 vs. plana 8,6603; STRIX_LEAN 8,3485 vs. 8,2378 en wikitext-2), útil para decidir entre tamaño y calidad en cargas de prosa vs. código.
- Despliegue en clústeres de GPUs AMD RDNA 3/3.5/4 (gfx1100, gfx1101, gfx1102, gfx1103, gfx1150, gfx1152, gfx1200, gfx1201) mediante la build preliminar de Super Roc, como alternativa a llama.cpp estándar en entornos ROCm.
- Generación de código en pipelines con verificación local: los 42,8 tok/s medidos en prompts de código lo hacen utilizable como asistente interactivo o como paso de generación en herramientas de CI con hardware AMD.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. La model card sí incluye perplejidad de wikitext-2 y métricas de inferencia:

| Metrica | Valor |
|---|---|
| PPL wikitext-2 (STRIX_LEAN imatrix v2) | 8,3485 ± 0,081 |
| PPL wikitext-2 (FAST imatrix v2) | 8,7748 ± 0,086 |
| PPL referencia (STRIX_LEAN plana) | 8,2378 ± 0,079 |
| PPL referencia (FAST plana) | 8,6603 ± 0,084 |
| PPL referencia (BF16 origen) | 8,4921 ± 0,084 |
| Prompt tok/s (p1k / p8k) | 1781,8 / 1786,0 |
| Generación tok/s (p1k / p8k) | 41,48 / 39,22 |
| Generación de código tok/s | 42,8 (media de 2 prompts) |
| Tool calls (required / auto) | 5/8 / 4/8 |
| Caché de prompt turno 2 | 6962 / 6986 tokens |

Medido en Ryzen AI Max+ 395, 128 GB, Super Roc 0.20.0, una petición a la vez, 2026-11-23. Cargado en 2 s.

## Requisitos de hardware

- VRAM estimada: 4,76 GB (FAST) o 5,24 GB (STRIX_LEAN) para los pesos; con 131k de contexto hay que sumar memoria de KV, no cuantificada en la información disponible.
- GPU objetivo: AMD Radeon 8060S / Ryzen AI Max+ 395 (gfx1151, Strix Halo), con hasta 128 GB de memoria unificada en el sistema.
- Otras AMD compatibles en modo preview: RDNA 3 (gfx1100, gfx1101, gfx1102, gfx1103), RDNA 3.5 (gfx1150, gfx1152) y RDNA 4 (gfx1200, gfx1201) mediante Super Roc "AMD Preview 1". No hay velocidades publicadas para estos chips.
- GPU con menos memoria que el modelo: puede mantener capas en memoria del sistema con menor velocidad (offload parcial).
- Despliegue: Super Roc (`superroc serve`) y Lemonade (`lemonade pull` / `lemonade chat`). Al ser GGUF compatible con llama.cpp, otras herramientas GGUF pueden cargarlo, aunque los tipos ROCmFP4 requieren soporte específico del runtime.
- Latencia/throughput medidos: 1781,8 tok/s de prompt, 41,48 tok/s de generación a p1k; 39,22 tok/s a p8k (Strix Halo, 1 petición concurrente).
- No es una build pensada para CUDA/NVIDIA; la compatibilidad con GPUs NVIDIA no está documentada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Hardware objetivo |
|---|---|---|---|---|---|
| MiMo-V2.6-Distill-Qwen-9B-ROCmFP4-imatrix (esta ficha) | 8,95B | 131.072 | ROCmFP4 4,25–4,5 bits + mixta | MIT | AMD Strix Halo (gfx1151) y preview RDNA |
| MiMo-V2.6-Distill-Qwen-9B-ROCmFP4-GGUF (repo hermano, plano) | 8,95B | 131.072 (misma config) | ROCmFP4 sin imatrix; incluye mmproj de visión | MIT (heredada) | AMD Strix Halo |
| MiMo-V2.6-Distill-Qwen-9B (base, BF16) | 8,95B | no disponible | BF16 (17,9 GB) | MIT | GPUs de ≥20 GB o CPU/offload |
| Modelos estándar GGUF Q4_K_M de ~9B (p. ej. Qwen2.5/3-9B) | ~9B | variable según base | GGUF Q4_K_M (llama.cpp) | según base | NVIDIA/AMD/CPU; soporte universal |

Las builds planas del mismo autor tienen perplejidad ligeramente mejor (+0,11 en la escala de wikitext-2) en los mismos tamaños; la base BF16 sirve de referencia de calidad. No hay comparación de rendimiento con modelos de других familias documentada en esta ficha.

## Limitaciones y advertencias

- La imatrix aplicada empeora la perplejidad medida en prosa: FAST 8,7748 frente a 8,6603 plana; STRIX_LEAN 8,3485 frente a 8,2378 plana. El propio autor lo señala y advierte de que no se ha medido si ayuda en código o tool use.
- Solo se ha evaluado PPL de wikitext-2; no hay benchmarks de tarea (HumanEval, MMLU, etc.) ni evaluación de visión publicada.
- Requiere soporte ROCmFP4 en el runtime (Super Roc o builds compatibles); llama.cpp estándar puede no leer estos tensores. Hugging Face no reconoce aún estos tipos y puede mostrar un etiquetado de precisión erróneo.
- La build está optimizada para gfx1151; en otras AMD es preview y sin cifras de provecho.
- La ventana de 131k consume memoria KV adicional no cuantificada; en equipos con menos de 128 GB unificados habría que reducirla u offloadear.
- El `mmproj` de visión no está en este repo: para imagen-texto hay que descargarlo del repo ROCmFP4-GGUF plano.
- Riesgo de alucinación estándar en modelos de ~9B, agravado por la cuantización de 4 bits; el modo thinking está desactivado por defecto en el comando de ejemplo y debe habilitarse por petición.
- Licencia MIT sobre la build; verificar la licencia y condiciones de uso del modelo base XiaomiMiMo/MiMo-V2.6-Distill-Qwen-9B antes de producción.
- Solo se han medido 1 petición concurrente; el comportamiento bajo batching no está documentado.
- Las cifras de tool calls (5/8 required, 4/8 auto) son bajas para un uso agéntico crítico sin validación adicional.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/kingjones777/MiMo-V2.6-Distill-Qwen-9B-ROCmFP4-imatrix-GGUF
- Repo hermano (builds planas y mmproj de visión): https://huggingface.co/kingjones777/MiMo-V2.6-Distill-Qwen-9B-ROCmFP4-GGUF
- Modelo base: https://huggingface.co/XiaomiMiMo/MiMo-V2.6-Distill-Qwen-9B
- Motor de inferencia Super Roc: https://github.com/kingjones30/superroc
- Release AMD Preview 1: https://github.com/kingjones30/superroc/releases/tag/amd-preview-1
- Issue de feedback para GPUs AMD: https://github.com/kingjones30/superroc/issues/4
- Documentación de integración con Lemonade: https://github.com/kingjones30/superroc/blob/main/docs/LEMONADE.md
