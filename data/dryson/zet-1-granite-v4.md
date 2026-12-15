# dryson/zet-1-granite-v4

## Resumen

`dryson/zet-1-granite-v4` es un ajuste fino completo (full fine-tune fusionado) del modelo `ibm-granite/granite-4.2-3b` de IBM, desarrollado por el usuario dryson y publicado en Hugging Face. Su propósito es especializarse en revisiones de código rigurosas: detectar defectos, explicar su causa raíz, proponer el código corregido y sugerir un test de regresión. A diferencia de su predecesor `dryson/zet-1-granite`, que era solo un adaptador LoRA, esta versión contiene los pesos fusionados en fp16 y puede cargarse directamente con `AutoModelForCausalLM`.

El modelo parte de una base de 3.000 millones de parámetros con licencia Apache-2.0 y se entrenó mediante QLoRA de 4 bits (NF4 con doble cuantización) sobre un corpus de aproximadamente 60 GB y 7.966.741 filas que cubre Python, Node.js, HTML, Rust y shell, incluyendo tareas de seguridad en terminal y de estilo SWE (issue-to-fix). El entrenamiento fue muy contenido: 150 pasos de optimizador con un único T4, por lo que el autor lo describe explícitamente como un checkpoint experimental.

Su relevancia actual radica en que demuestra un flujo de especialización vertical sobre un modelo abierto pequeño, con resultados medidos en el harness de lm-evaluation-harness que mejoran de forma clara respecto al adaptador v1 y a otros modelos de la misma familia publicados por el mismo autor, aunque sin datos de benchmarks específicos de código (HumanEval, TerminalBench, DeepSWE).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (derivado de `ibm-granite/granite-4.2-3b`) |
| Parametros totales | 3B (según el modelo base; el recuento del repo no está verificado) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la información proporcionada (entrenamiento con secuencia de 640 tokens) |
| Tipos de cuantizacion | bf16 (base), fp16 (exportación final), QLoRA NF4 con doble cuantización durante entrenamiento; no se publican GGUF ni otras cuantizaciones |
| Idiomas soportados | explicaciones en inglés; líneas de "coach" bilingües; no se detallan más idiomas |
| Licencia | Apache-2.0 (heredada del modelo base); el dataset de entrenamiento es MIT |
| Formato de pesos | safetensors (transformers), fp16 |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only de 3B parámetros derivado de `ibm-granite/granite-4.2-3b`. El ajuste se realizó con QLoRA en 4 bits (NF4, doble cuantización) aplicando LoRA con r=32, alpha=64 y dropout 0,05 sobre las proyecciones `q_proj`, `k_proj`, `v_proj`, `o_proj`, `gate_proj`, `up_proj` y `down_proj`. El entrenamiento consistió en 150 pasos de optimizador con batch 1, acumulación de gradiente 4, tasa de aprendizaje 1e-4 con warmup y decaimiento coseno, y longitud de secuencia de 640 tokens, todo sobre una única NVIDIA T4. Posteriormente, el adaptador se fusionó en el modelo base y se exportó en fp16.

El corpus de entrenamiento (`dryson/zet-1-data-v3`) consta de aproximadamente 60 GB y 7.966.741 filas, generadas a partir de 30 semillas expandidas paramétricamente en 6 dominios y 8 líneas de coach, cubriendo Python, Node.js, HTML, Rust y shell, además de tareas de seguridad en terminal y de resolución de issues al estilo SWE. Todas las semillas base se validaron sintácticamente. El formato objetivo del modelo es: lista de defectos, causa raíz, código corregido, test de regresión y una nota breve de coach. No se menciona RLHF ni DPO en la información disponible.

## Capacidades

- Generación de texto conversacional orientada a revisiones de código con estructura fija (defectos, causa raíz, código corregido, test de regresión, coach).
- Detección de defectos en código Python, Node.js, HTML, Rust y shell.
- Explicación de causas raíz de errores de programación.
- Generación de código corregido y de tests de regresión.
- Tareas de seguridad en terminal y de estilo SWE (issue-to-fix).
- Contenido de ciberseguridad limitado a defensa.
- Soporte de chat template con opción `enable_thinking=False` (etiquetas think del modelo base).
- Capacidades multilingües limitadas: explicaciones en inglés y líneas de coach bilingües.
- No se documenta soporte de tool calling, function calling, agentes ni visión.

## Casos de uso

- Revisión automática de pull requests en Python: el modelo recibe un fragmento de código y devuelve una lista enumerada de defectos, la causa raíz y el código corregido, integrándose en un pipeline de CI que comenta en el PR.
- Generación de tests de regresión a partir de un bug reportado: dado un fragmento defectuoso, el modelo propone un test que reproduce el fallo y el parche correspondiente.
- Detección de problemas de seguridad en scripts de shell y comandos de terminal: el modelo está entrenado con contenido defensivo de terminal-safety y puede señalar riesgos en scripts antes de su ejecución.
- Tareas issue-to-fix al estilo SWE en Node.js y Rust: el modelo puede recibir una descripción de issue y un fragmento de código y proponer un parche acotado.
- Asistente de revisión para equipos de desarrollo con presupuesto de hardware limitado: al ser un modelo de 3B en fp16, cabe en GPUs de consumo y puede servir como revisor local sin depender de APIs externas.
- Educación y mentoría en ingeniería: las líneas de coach del formato de salida permiten usar el modelo como tutor que explica defectos y refuerza buenas prácticas.
- Análisis de fragmentos HTML y JavaScript en revisiones de front-end, señalando defectos estructurales y proponiendo correcciones.

## Benchmarks y rendimiento

Evaluado con `lm-evaluation-harness` (0.4.14.dev0) en una única NVIDIA T4. Tareas core con 100 ejemplos por tarea y precisión normalizada; tareas expandidas con 50 ejemplos por tarea. Precisión fp16 salvo `redmask-coder-merged`, cargado en 4 bits NF4.

### Tareas core (n=100 por tarea, acc_norm)

| Modelo | ARC-e | HellaSwag | PIQA |
|---|---:|---:|---:|
| zet-1 | 0.61 | 0.50 | 0.68 |
| zet-1-granite-v4 | 0.77 | 0.58 | 0.73 |
| zet-1.1-flash | 0.78 | 0.65 | 0.73 |
| zet-1.3-flash | 0.47 | 0.57 | 0.73 |
| redmask-1.0 | 0.29 | 0.28 | 0.50 |
| redmask-1.0-chat | 0.29 | 0.25 | 0.46 |
| redmask-coder-merged | 0.80 | 0.68 | 0.84 |

### Tareas expandidas (n=50 por tarea)

| Modelo | WinoGrande | OBQA | TruthfulQA | LAMBADA acc | LAMBADA ppl ↓ |
|---|---:|---:|---:|---:|---:|
| zet-1 | 0.48 | 0.30 | 0.51 | 0.24 | 78.73 |
| zet-1-granite-v4 | 0.74 | 0.38 | 0.62 | 0.44 | 10.10 |
| zet-1.1-flash | 0.72 | 0.50 | 0.56 | 0.44 | 11.66 |
| zet-1.3-flash | 0.66 | 0.32 | 0.38 | 0.34 | 25.43 |
| redmask-1.0 | 0.50 | 0.26 | 0.46 | 0.00 | 4.41e6 |
| redmask-1.0-chat | 0.52 | 0.28 | 0.43 | 0.00 | 5.59e7 |
| redmask-coder-merged | 0.72 | 0.38 | 0.60 | 0.62 | 4.87 |

### Benchmarks no ejecutados

- TerminalBench y DeepSWE: requieren Docker y contenedores de agente, no disponibles en el entorno Colab usado.
- GSM8K y HumanEval: no ejecutados en esta pasada (GSM8K es demasiado lento en T4 con los valores por defecto del harness; HumanEval requiere ejecución de código en sandbox).
- No se ejecutó ningún benchmark con muestra completa; con n=50-100 el error estándar ronda 0,04-0,07 y las diferencias inferiores a 0,05 no son significativas.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16: aproximadamente 6-7 GB para los pesos de un modelo de 3B, más overhead de KV cache y activaciones.
- VRAM estimada en 4 bits (si se cuantiza con herramientas externas): aproximadamente 2-3 GB, aunque el autor no publica cuantizaciones GGUF.
- GPU recomendadas: cualquier GPU con al menos 8 GB de VRAM para fp16 (RTX 3060 12 GB, RTX 4070, RTX 4090); A100 y H100 son sobredimensionadas para este tamaño.
- Cabe en GPU de consumo: sí, en tarjetas con 8 GB o más en fp16; en 4 bits podría caber en 4-6 GB.
- Opciones de despliegue: `transformers` con `AutoModelForCausalLM` y `device_map="auto"` (documentado por el autor); vLLM, llama.cpp, Ollama y TGI son compatibles en principio con el modelo base, pero no están documentados ni se han verificado para este checkpoint.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| zet-1-granite-v4 | 3B | no disponible | Apache-2.0 | Hugging Face, safetensors | Checkpoint fusionado, especializado en code review |
| zet-1-granite | 3B (base) | no disponible | Apache-2.0 | Hugging Face, solo adaptador LoRA (125 MB) | Predecesor; requiere cargar el base y el adaptador |
| zet-1.1-flash | no disponible | no disponible | no disponible | Hugging Face | Mejor HellaSwag (0.65) y OBQA (0.50) que v4 |
| redmask-coder-merged | no disponible | no disponible | no disponible | Hugging Face | Mejores resultados globales en el harness (ARC-e 0.80, PIQA 0.84, LAMBADA acc 0.62) |
| ibm-granite/granite-4.2-3b | 3B | no disponible | Apache-2.0 | Hugging Face | Modelo base sin ajuste de code review |

## Limitaciones y advertencias

- El modelo se entrenó sobre patrones expandidos paramétricamente a partir de 30 semillas; la diversidad semántica es más estrecha que la de informes de bugs escritos de forma independiente.
- Solo se realizaron 150 pasos de optimizador en una única T4; el autor lo califica explícitamente como checkpoint experimental.
- Las explicaciones son en inglés; las líneas de coach son bilingües, pero no se garantiza un buen rendimiento en otros idiomas.
- El contenido de ciberseguridad es únicamente defensivo.
- No se ejecutaron TerminalBench, DeepSWE, GSM8K ni HumanEval; no se reclama ninguna mejora en benchmarks de código.
- Los benchmarks publicados usan muestras pequeñas (n=50-100) con error estándar de 0,04-0,07; diferencias inferiores a 0,05 no son significativas.
- Riesgo de alucinación en explicaciones de causa raíz no verificadas contra el código real; conviene validar las correcciones propuestas con tests.
- Licencia Apache-2.0 heredada del base: permite uso comercial, pero el modelo no incluye garantías ni soporte.
- No se documentan cuantizaciones GGUF ni despliegue con vLLM/Ollama; el uso en producción requeriría validar esas rutas.
- El recuento de parámetros del repo no está verificado; el tamaño de 3B se infiere del modelo base.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dryson/zet-1-granite-v4
- Dataset de entrenamiento: https://huggingface.co/datasets/dryson/zet-1-data-v3
- Resultados crudos de benchmarks: https://huggingface.co/datasets/dryson/model-benchmarks
- Modelo base: https://huggingface.co/ibm-granite/granite-4.2-3b
- Predecesor (adaptador LoRA): https://huggingface.co/dryson/zet-1-granite
- Harness de evaluación: https://github.com/EleutherAI/lm-evaluation-harness
