# into-the-night/decima

## Resumen

Decima es un modelo de decisión fundamentada en evidencia (evidence-grounded decision model) de 2.000 millones de parámetros desarrollado por el usuario into-the-night. No es un modelo generativo: recibe un contexto (texto, documento largo o imágenes), una tarea de decisión y una lista de opciones candidatas, y devuelve una probabilidad para cada opción indicando cuál respalda la evidencia.

Técnicamente es un adaptador LoRA (rango 128, unos 125 millones de parámetros) más una pequeña cabeza de lectura combinada (combined readout head) sobre el modelo base Qwen/Qwen3.5-2B, cargado en cuantización 4-bit NF4 con cómputo en FP16. Soporta hasta 8.192 tokens de contexto y hasta 448×448 píxeles por imagen (máximo 4 imágenes por petición).

Su relevancia radica en cubrir una tarea poco habitual: evaluar y puntuar opciones en lugar de generar texto libre, con un diseño de doble lectura (línea de la opción y etiqueta en la línea final de respuesta) que reduce el sesgo por longitud y padding. La versión actual es v5.4; la v5.1 sigue disponible en la revisión `v5.1`. Se entrenó en la capa gratuita de Kaggle con 2× T4.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (base Qwen/Qwen3.5-2B) con adaptador LoRA rango 128 y cabeza de lectura combinada |
| Parametros totales | 2B (modelo base) + ~125M en el adaptador LoRA |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 8.192 tokens |
| Tipos de cuantizacion | Base cargada en 4-bit NF4 con cómputo FP16; adaptador y cabeza en safetensors |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (PEFT LoRA en `adapter/`, `pointer_head.safetensors`), más `decima_config.json` y `decima.py` |

## Arquitectura y entrenamiento

Decima se construye sobre Qwen/Qwen3.5-2B (commit `15852e8c16360a2fea060d615a32b45270f8a8fc`) mediante un adaptador LoRA de rango 128 y una cabeza de lectura combinada. La entrada se renderiza con un prompt fijo en el que las imágenes preceden al texto dentro de la plantilla de chat, con el modo de razonamiento desactivado. Una sola pasada forward produce los estados ocultos.

Cada opción candidata *i* se lee dos veces: en el último token de su propia línea ($h_i$) y en su etiqueta dentro de la línea final de respuesta ($t_i$). Dos cabezas pointer puntúan esas lecturas contra el estado del token final ($h_{last}$), y una compuerta (gate) las mezcla con un peso por petición: $s_i = g \cdot f_{line}([h_i; h_{last}]) + (1-g) \cdot f_{label}([t_i; h_{last}])$, con $p = \mathrm{softmax}(s)$. Cada función $f$ es LayerNorm → Linear(2d, 256) → GELU → Linear(256, 1), y $g$ proviene de una pequeña red sobre $[h_{last}; \overline{h}; \overline{t}]$. La lectura por etiqueta ve todas las opciones antes de puntuar, lo que reduce la sensibilidad al padding y a la longitud. En tareas de evidencia la compuerta promedia 0,88. Las opciones se etiquetan de A a P hasta 16 opciones; listas más largas usan A–Z y luego AA, AB, etc.

Los datasets citados en la model card son `tasksource/tasksource-jev-typed-decisions` y `allenai/wildguardmix`. No se detallan en la información disponible el número de tokens de entrenamiento, la composición exacta del dataset ni si hubo RLHF o DPO.

## Capacidades

- Puntuación de opciones candidatas: devuelve una probabilidad por opción, no texto generado.
- Decisión fundamentada en evidencia sobre texto, documentos largos e imágenes.
- Evaluación de respuestas (answer judging) con menor sesgo por longitud y padding gracias a la lectura por etiqueta.
- Modelado de recompensa (reward modeling) para comparar pares de respuestas.
- Preguntas de opción múltiple sobre imágenes (hasta 4 imágenes por petición, 448×448 píxeles cada una).
- Soporte de hasta 16 opciones con etiquetas A–P (y A–Z, AA, AB para listas mayores).
- Capacidad multilingüe: no disponible (solo inglés).
- Tool calling / function calling: no disponible.
- Modo thinking: desactivado en el prompt de entrenamiento.
- Agentes multi-paso: no disponible.

## Casos de uso

- Revisión de contratos y cláusulas: dado el texto de una cláusula y una pregunta (por ejemplo, si se permite compartir información con un subcontratista), Decima puntúa opciones como "Sí", "No" o "El contrato no lo dice". Su contexto de 8.192 tokens permite incluir cláusulas extensas y su lectura por etiqueta evita sesgos por la longitud de las opciones.
- Evaluación automática de respuestas de otros modelos: como juez de respuestas candidatas, puntúa cuál está mejor respaldada por la evidencia; la compuerta promedia 0,88 en tareas de evidencia y la lectura por etiqueta reduce el sesgo de longitud.
- Modelado de recompensa en pipelines de RLHF: con 75,3 de accuracy en RewardBench y 67,4 en RM-Bench, puede usarse como reward model para comparar pares de respuestas en ambos órdenes.
- Preguntas de opción múltiple sobre imágenes: con hasta 4 imágenes de 448×448 píxeles por petición, sirve para tareas de selección visual (por ejemplo, identificar qué objeto está más cerca de la cámara) con 63,2 de accuracy en MMStar.
- Clasificación de decisiones tipadas en datasets estructurados: el dataset `tasksource/tasksource-jev-typed-decisions` sugiere su uso en decisiones con tipos definidos; con 70,4 de accuracy en tasksource (500 ítems) es adecuado para flujos de clasificación con evidencia.
- Filtrado de contenido y moderación: el dataset `allenai/wildguardmix` apunta a su uso en evaluación de seguridad; como evaluador de opciones puede puntuar si una respuesta cumple o no una política.
- Documentos largos con preguntas condicionales: con 67,3 en documentos largos (150 ítems) y 73,3 en ConditionalQA (120 ítems), es utilizable para preguntas que dependen de condiciones dentro de documentos extensos.

## Benchmarks y rendimiento

Resultados declarados por el autor (una sola ejecución, semilla 43, mismos ítems para todos los modelos, límite de 8.192 tokens; los ítems que exceden el límite cuentan como incorrectos). Los modelos genéricos de visión-lenguaje se puntúan por probabilidad de la letra de opción; d1, decider-2b y Open-Jev-2B usan sus propias llamadas de decisión. Datos no verificados (`verified: false`).

| Modelo | Params | JevBench (231) | ContractNLI (300) | ConditionalQA (120) | tasksource (500) | Long docs (150) | Vision (564) | Vision official (106) | RewardBench (2.985 pares) |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Decima (v5.4) | 2B | 73,6 | 86,7 | 73,3 | 70,4 | 67,3 | 75,0 | 83,0 | 75,3 |
| d1-2B | 1,92B | 77,1 | 83,0 | 82,5 | 68,8 | 60,0 | 69,9 | 77,4 | 78,7 |
| d1-Omni-2B | 2,17B | 75,3 | 84,7 | 81,7 | 70,2 | 60,7 | no disponible | no disponible | no disponible |

Otros resultados declarados en el model-index: MMStar (1.500 ítems, imágenes de hasta 448×448) con 63,2 de accuracy; DecisionBench (23.900 filas, filas de entidad en rondas de 32) con 73,8 de accuracy; RM-Bench (1.327 prompts, estilos 3×3) con 67,4 de accuracy. La tabla head-to-head completa de ocho modelos de 2B no está íntegramente disponible en la información proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo base se carga en 4-bit NF4 con cómputo FP16; con 2B de parámetros en 4 bits más el adaptador y la cabeza (unos 125M parámetros), la huella ronda los 2–3 GB de VRAM, aunque no se publica una cifra oficial.
- GPU recomendadas: el autor entrenó con 2× T4 (capa gratuita de Kaggle); para inferencia cabe en GPUs consumer con al menos 4 GB de VRAM.
- Cabe en GPU consumer: sí, por el tamaño en 4-bit; no se especifican modelos concretos más allá de las T4 usadas en entrenamiento.
- Opciones de despliegue: el repositorio incluye `decima.py`, código de inferencia autocontenido que reproduce el prompt de entrenamiento y las posiciones de las opciones. Dependencias: `transformers>=5.19`, `peft`, `accelerate`, `bitsandbytes`, `flash-linear-attention`, `safetensors`, `pillow`. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Params | Contexto | JevBench | ContractNLI | ConditionalQA | tasksource | Long docs | Vision | RewardBench | Licencia |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---|
| Decima (v5.4) | 2B | 8.192 | 73,6 | 86,7 | 73,3 | 70,4 | 67,3 | 75,0 | 75,3 | Apache 2.0 |
| d1-2B | 1,92B | no disponible | 77,1 | 83,0 | 82,5 | 68,8 | 60,0 | 69,9 | 78,7 | no disponible |
| d1-Omni-2B | 2,17B | no disponible | 75,3 | 84,7 | 81,7 | 70,2 | 60,7 | no disponible | no disponible | no disponible |

Decima destaca en ContractNLI (86,7 frente a 83,0 y 84,7), tasksource (70,4), documentos largos (67,3) y visión (75,0), mientras que d1-2B obtiene mejores resultados en JevBench (77,1), ConditionalQA (82,5) y RewardBench (78,7). No se dispone de datos de licencia ni de contexto de los modelos comparados en la información proporcionada.

## Limitaciones y advertencias

- Solo soporta inglés; no hay capacidades multilingües declaradas.
- No genera texto: únicamente puntúa opciones candidatas, por lo que no sirve para tareas generativas.
- Contexto máximo de 8.192 tokens: las entradas que lo superan lanzan un error, y en evaluación los ítems demasiado largos cuentan como incorrectos.
- Máximo de 4 imágenes por petición, cada una redimensionada a 448×448 píxeles como máximo.
- Modo de razonamiento (thinking) desactivado en el prompt de entrenamiento; no se ha evaluado con etiquetas think activas.
- Todos los resultados de benchmarks están declarados por el autor y marcados como no verificados (`verified: false`); provienen de una única ejecución con semilla 43.
- Riesgo de alucinación: no aplica en el sentido generativo, pero las probabilidades pueden estar mal calibradas; no se publican métricas de calibración.
- Sesgos conocidos: no disponible.
- Licencia Apache 2.0: permite uso comercial, pero el modelo base Qwen/Qwen3.5-2B y sus términos deben verificarse por separado.
- El repositorio tiene 0 descargas y 1 like en el momento de la consulta; es un modelo reciente (creado el 20 de noviembre de 2026) con poca validación externa.
- Entrenado en hardware limitado (2× T4, capa gratuita de Kaggle); no se documenta la composición completa del dataset ni el número de tokens de entrenamiento.

## Enlaces

- Hugging Face: https://huggingface.co/into-the-night/decima
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Dataset tasksource: https://huggingface.co/datasets/tasksource/tasksource-jev-typed-decisions
- Dataset WildGuardMix: https://huggingface.co/datasets/allenai/wildguardmix
- Revisión v5.1: https://huggingface.co/into-the-night/decima/tree/v5.1
- Write-up y notebooks: enlazados en la model card cuando se publique el blog post (no disponible)
- Paper: no disponible
- Repositorio de código: no disponible (el código de inferencia `decima.py` está en el propio repositorio de Hugging Face)
- Demo: no disponible
