# dryson/zet-1-granite-v4

## Resumen

zet-1-granite-v4 es un ajuste fino completo (*full fine-tune*) del modelo ibm-granite/granite-4.2-3b, desarrollado por el usuario dryson y publicado en Hugging Face. Su propósito es la revisión rigurosa de código (*code review*) y la corrección de defectos (*bugfix*), tareas en las que el modelo produce listas de defectos, análisis de causa raíz, código corregido, pruebas de regresión y una nota final de refuerzo. A diferencia de su predecesor zet-1-granite, que solo distribuía un adaptador LoRA, esta versión contiene los pesos completos fusionados y puede cargarse directamente con AutoModelForCausalLM.

El modelo se entrenó mediante QLoRA de 4 bits sobre el modelo base de IBM (3B parámetros, licencia Apache-2.0) y se exportó en fp16. El corpus de entrenamiento, dryson/zet-1-data-v3, abarca Python, Node.js, HTML, Rust y shell, con tareas de seguridad en terminal y problemas estilo SWE. Se trata de un checkpoint experimental: solo se realizaron 150 pasos de optimización en una única NVIDIA T4, por lo que su rendimiento debe interpretarse con cautela.

Su relevancia actual radica en ser un ejemplo de ajuste fino de bajo coste orientado a una tarea concreta de ingeniería de software, con benchmarks publicados y reproducibles mediante lm-evaluation-harness, aunque con muestras pequeñas y sin evaluación en TerminalBench ni DeepSWE.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivado de ibm-granite/granite-4.2-3b) |
| Parametros totales | 3B (modelo base; recuento sin verificar) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (entrenamiento con secuencia de 640 tokens) |
| Tipos de cuantizacion | fp16 (exportación); entrenamiento en QLoRA 4-bit NF4 con doble cuantización |
| Idiomas soportados | no disponible (explicaciones en inglés; líneas de coach bilingües) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (transformers) |

## Arquitectura y entrenamiento

El modelo parte de ibm-granite/granite-4.2-3b, un transformer de 3B parámetros en bf16 con licencia Apache-2.0. El ajuste se realizó con QLoRA de 4 bits (NF4 con doble cuantización), con rango r=32, alpha=64 y dropout 0.05, aplicado a las proyecciones q_proj, k_proj, v_proj, o_proj, gate_proj, up_proj y down_proj. Se ejecutaron 150 pasos de optimización con batch 1, acumulación de gradiente 4, tasa de aprendizaje 1e-4 con warmup y decaimiento coseno, y longitud de secuencia de 640 tokens en una única NVIDIA T4. Posteriormente, el adaptador se fusionó en el modelo base y se exportó en fp16.

El corpus de entrenamiento es dryson/zet-1-data-v3, con 60 GB y 7.966.741 filas, generado a partir de 30 semillas expandidas paramétricamente en 6 dominios y 8 líneas de coach. Cubre Python, Node.js, HTML, Rust y shell, incluyendo tareas de seguridad en terminal y problemas estilo SWE. Todas las semillas base fueron validadas sintácticamente. El formato objetivo incluye lista de defectos, causa raíz, código corregido, prueba de regresión y nota de coach. No se menciona el uso de RLHF ni DPO.

## Capacidades

- Revisión de código con enumeración de defectos concretos y análisis de causa raíz.
- Generación de código corregido y propuesta de pruebas de regresión.
- Soporte de conversación multi-turno mediante plantilla de chat (apply_chat_template).
- Modo de pensamiento desactivable mediante el parámetro enable_thinking en la plantilla de chat.
- Cobertura de lenguajes: Python, Node.js, HTML, Rust y shell.
- Tareas de seguridad en terminal (contenido defensivo únicamente).
- Tareas de tipo issue-to-fix estilo SWE.
- Capacidades multilingües limitadas: explicaciones en inglés y líneas de coach bilingües.
- No se documenta soporte de tool calling, function calling, agentes, visión ni audio.

## Casos de uso

- Revisión automática de pull requests: el modelo puede recibir un diff o fragmento de código y devolver una lista de defectos con causa raíz y código corregido, integrándose en pipelines de CI/CD para revisiones preliminares antes de la revisión humana.
- Generación de pruebas de regresión: a partir de un bug reportado, el modelo propone una prueba que reproduce el fallo y valida la corrección, útil en equipos que exigen cobertura de regresión en cada fix.
- Asistencia en corrección de bugs en Python y Node.js: el modelo analiza funciones con defectos lógicos (por ejemplo, pérdida de orden al usar set) y sugiere implementaciones corregidas con explicación técnica.
- Auditoría de scripts de shell y seguridad en terminal: dado su entrenamiento en terminal-safety, puede señalar prácticas inseguras en scripts y proponer alternativas defensivas.
- Formación y mentoría técnica: las líneas de coach incluidas en el formato de salida permiten usar el modelo como asistente educativo que explica el razonamiento detrás de cada corrección.
- Triaje de issues estilo SWE: el modelo puede transformar una descripción de problema en un plan de corrección con código y prueba, acelerando la clasificación de incidencias en repositorios.
- Revisión de código en Rust y HTML: aunque el foco principal es Python y Node.js, el corpus incluye Rust y HTML, permitiendo revisiones básicas en esos lenguajes.

## Benchmarks y rendimiento

Evaluado con lm-evaluation-harness (0.4.14.dev0) en una única NVIDIA T4, en fp16 salvo redmask-coder-merged (4-bit NF4). Tareas core con n=100 por tarea y acc_norm; tareas expandidas con n=50 por tarea.

### Tareas core (n=100, acc_norm)

| Modelo | ARC-e | HellaSwag | PIQA |
|---|---:|---:|---:|
| zet-1 | 0.61 | 0.50 | 0.68 |
| zet-1-granite-v4 | 0.77 | 0.58 | 0.73 |
| zet-1.1-flash | 0.78 | 0.65 | 0.73 |
| zet-1.3-flash | 0.47 | 0.57 | 0.73 |
| redmask-1.0 | 0.29 | 0.28 | 0.50 |
| redmask-1.0-chat | 0.29 | 0.25 | 0.46 |
| redmask-1-flash | 0.80 | 0.68 | 0.84 |
| redmask-coder-superflash | 0.65 | 0.52 | 0.65 |

### Tareas expandidas (n=50)

| Modelo | WinoGrande | OBQA | TruthfulQA | LAMBADA acc | LAMBADA ppl ↓ |
|---|---:|---:|---:|---:|---:|
| zet-1 | 0.48 | 0.30 | 0.51 | 0.24 | 78.73 |
| zet-1-granite-v4 | 0.74 | 0.38 | 0.62 | 0.44 | 10.10 |
| zet-1.1-flash | 0.72 | 0.50 | 0.56 | 0.44 | 11.66 |
| zet-1.3-flash | 0.66 | 0.32 | 0.38 | 0.34 | 25.43 |
| redmask-1.0 | 0.50 | 0.26 | 0.46 | 0.00 | 4.41e6 |
| redmask-1.0-chat | 0.52 | 0.28 | 0.43 | 0.00 | 5.59e7 |
| redmask-1-flash | 0.72 | 0.38 | 0.60 | 0.62 | 4.87 |
| redmask-coder-superflash | 0.64 | 0.34 | 0.46 | 0.08 | 378.35 |

Benchmarks no ejecutados: TerminalBench y DeepSWE (requieren Docker y endpoint externo, no disponibles en el entorno Colab usado); GSM8K y HumanEval (no ejecutados por coste computacional y necesidad de ejecución sandboxed). No se ejecutó ningún benchmark con muestra completa; el error estándar estimado es de 0.04-0.07, por lo que diferencias inferiores a 0.05 no son significativas. Los resultados crudos están en dryson/model-benchmarks.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 6-7 GB en fp16 para un modelo de 3B parámetros; el repositorio ocupa 7.6 GB. En cuantización de 4 bits podría reducirse a unos 2-3 GB, aunque no se distribuyen pesos cuantizados oficiales.
- GPU recomendadas: NVIDIA T4 (usada en entrenamiento y evaluación), A100, H100 para mayor throughput; RTX 4090 y GPUs consumer con 8 GB o más de VRAM son suficientes en fp16.
- Cabe en GPU consumer: sí, en tarjetas con al menos 8 GB de VRAM en fp16 (por ejemplo, RTX 3060 Ti, RTX 3070, RTX 4060 Ti, RTX 4090).
- Opciones de despliegue: transformers con AutoModelForCausalLM (documentado); vLLM, llama.cpp, Ollama y TGI no están documentados en la información disponible, aunque al ser un modelo transformers estándar deberían ser compatibles.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| zet-1-granite-v4 | 3B | no disponible | Apache-2.0 | Pesos completos fusionados (fp16) | Fine-tune de granite-4.2-3b para code review |
| zet-1-granite | 3B (base) | no disponible | Apache-2.0 | Solo adaptador LoRA (125 MB) | Predecesor, corpus de 2.700 filas |
| ibm-granite/granite-4.2-3b | 3B | no disponible | Apache-2.0 | Modelo base | Base sin ajuste para code review |
| zet-1.1-flash | no disponible | no disponible | no disponible | no disponible | Mejor ARC-e (0.78) y HellaSwag (0.65) que v4 |
| redmask-1-flash | no disponible | no disponible | no disponible | no disponible | Mejor PIQA (0.84) y LAMBADA acc (0.62) |

## Limitaciones y advertencias

- Entrenado sobre patrones expandidos paramétricamente a partir de 30 semillas; la diversidad semántica es más estrecha que la de informes de bugs escritos de forma independiente.
- Solo 150 pasos de optimización en una única T4; es un checkpoint experimental y no se reclama mejora en benchmarks de código.
- Las explicaciones son en inglés; las líneas de coach son bilingües. No hay datos sobre otros idiomas.
- El contenido de ciberseguridad es exclusivamente defensivo.
- TerminalBench y DeepSWE no se ejecutaron; GSM8K y HumanEval tampoco. No se ejecutó ningún benchmark con muestra completa y el error estándar (0.04-0.07) limita la interpretación de diferencias pequeñas.
- Riesgo de alucinación en revisiones de código no documentado explícitamente, pero inherente a modelos de 3B ajustados con datos sintéticos.
- Licencia Apache-2.0 heredada del modelo base; el dataset de entrenamiento es MIT. Uso comercial permitido bajo los términos de Apache-2.0.
- El recuento de parámetros figura como no verificado en la información de Hugging Face; no debe inferirse el tamaño de pesos ni la VRAM a partir de él.
- Longitud de contexto no documentada; el entrenamiento usó secuencias de 640 tokens, lo que puede limitar el rendimiento en contextos largos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dryson/zet-1-granite-v4
- Modelo base: https://huggingface.co/ibm-granite/granite-4.2-3b
- Dataset de entrenamiento: https://huggingface.co/datasets/dryson/zet-1-data-v3
- Resultados crudos de benchmarks: https://huggingface.co/datasets/dryson/model-benchmarks
- lm-evaluation-harness: https://github.com/EleutherAI/lm-evaluation-harness
