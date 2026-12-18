# dryson/zet-1-granite

## Resumen

zet-1-granite es un adaptador LoRA (entrenado con QLoRA de 4 bits) para el modelo base ibm-granite/granite-4.2-3b de IBM, desarrollado por el usuario dryson. No es un modelo independiente: el repositorio contiene únicamente los pesos del adaptador (0,1 GB), que deben cargarse sobre el modelo base Granite de 3.000 millones de parámetros. Su propósito es especializar al modelo en revisiones de código: detectar defectos concretos, explicarlos con precisión, mostrar una versión corregida y cerrar con una breve nota de refuerzo sobre buenas prácticas de ingeniería.

El adaptador se entrenó sobre el dataset dryson/zet-1-data-v2, con 2.700 pares validados sintácticamente en Python, Node.js, HTML, Rust y shell, incluyendo tareas de seguridad en terminal y tareas tipo SWE de problema a solución. El entrenamiento se realizó con QLoRA (NF4 con doble cuantización), rango 16, alpha 32, sobre una única NVIDIA T4 de 16 GB durante 200 pasos, con una longitud máxima de secuencia de 512 tokens. Solo se entrenaron 31.129.600 parámetros (0,84 % del total).

Su relevancia es limitada pero concreta: es un ejemplo de adaptación ligera y de bajo coste de un modelo de 3B para una tarea acotada de revisión de código, publicada con licencia Apache-2.0 heredada del base y con un conjunto de evaluación propio. El propio autor advierte de sobreajuste al estilo de entrenamiento y de que no se ejecutaron benchmarks estándar de código como TerminalBench o DeepSWE.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (QLoRA 4 bits, NF4 con doble cuantizacion) sobre transformer decoder-only ibm-granite/granite-4.2-3b |
| Parametros totales | 3B en el modelo base; 31.129.600 parametros entrenables en el adaptador (0,84 %) |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (el entrenamiento uso max_sequence_length de 512 tokens) |
| Tipos de cuantizacion | 4-bit NF4 con doble cuantizacion (BitsAndBytes) para el base; el adaptador se distribuye en safetensors |
| Idiomas soportados | No disponible en los metadatos; las explicaciones de entrenamiento son en ingles |
| Licencia | Apache-2.0 (heredada del modelo base); dataset de entrenamiento MIT |
| Formato de pesos | safetensors (adaptador PEFT/LoRA); requiere cargar el base ibm-granite/granite-4.2-3b |

## Arquitectura y entrenamiento

El adaptador se aplica sobre ibm-granite/granite-4.2-3b, un modelo transformer decoder-only de 3.000 millones de parámetros en precisión bf16. El ajuste se realizó con QLoRA de 4 bits (NF4 con doble cuantización), rango LoRA r=16, alpha=32, dropout=0,05, y módulos objetivo q_proj, k_proj, v_proj, o_proj, gate_proj, up_proj y down_proj. El entrenamiento se ejecutó en una sola NVIDIA T4 de 16 GB, 200 pasos, batch 1 con acumulación de gradiente 4, tasa de aprendizaje 2e-4 con AdamW y longitud máxima de secuencia de 512 tokens. La pérdida de entrenamiento pasó de 8,78 a 0,0025.

Los datos provienen de dryson/zet-1-data-v2: 2.700 pares validados sintácticamente en Python, Node.js, HTML, Rust y shell, con tareas de seguridad en terminal y tareas tipo SWE de issue a fix. Solo se usaron los campos de explicación en inglés para el entrenamiento, aunque las líneas bilingües del coach se incluyeron como objetivos. El autor señala explícitamente que la pérdida final tan baja sugiere sobreajuste al estilo de los datos, y que los 2.700 ejemplos derivan de 18 patrones curados expandidos en variantes, por lo que la diversidad semántica es limitada.

## Capacidades

- Revisión de código: identificación de defectos concretos, explicación precisa y propuesta de versión corregida.
- Generación de texto conversacional con plantilla de chat (apply_chat_template) y soporte de modo thinking desactivable mediante enable_thinking=False.
- Cobertura de lenguajes en los datos de entrenamiento: Python, Node.js, HTML, Rust y shell.
- Tareas de seguridad en terminal (contenido defensivo) y tareas tipo SWE de problema a solución.
- Explicaciones en inglés; las líneas de refuerzo bilingües se incluyeron como objetivos de entrenamiento.
- No se documenta soporte de tool calling, function calling ni razonamiento multi-paso más allá de la tarea de revisión.
- No se documentan capacidades de visión, audio ni matemáticas avanzadas.

## Casos de uso

- Revisión automática de pull requests en Python y Node.js: el adaptador detecta defectos concretos y propone código corregido, integrándose en un pipeline de CI que comenta en el PR con explicación y parche sugerido.
- Detección de errores de seguridad en scripts de shell: las tareas de seguridad en terminal del dataset permiten señalar comandos peligrosos y proponer alternativas más seguras antes de ejecutarlos.
- Corrección de código Rust con manejo de errores: el adaptador identifica patrones como unwrap() que provocan pánicos y sugiere alternativas con manejo explícito de errores.
- Formación de desarrolladores junior: el formato de salida (defecto, explicación, corrección y nota de refuerzo) encaja en herramientas de mentoría que explican por qué un fragmento es incorrecto.
- Análisis de tareas tipo SWE de issue a fix: dado un problema descrito y un fragmento de código, el adaptador propone el cambio mínimo para resolverlo, útil en triaje de incidencias.
- Revisión de fragmentos HTML y JavaScript en aplicaciones web: detección de errores comunes como iteración sobre claves de array con for...in en Node.js.
- Prototipado de asistentes de revisión de bajo coste: al ser un adaptador sobre un modelo de 3B cuantizable a 4 bits, puede desplegarse en una GPU de consumo para revisiones locales sin enviar código a servicios externos.

## Benchmarks y rendimiento

El autor publica resultados de lm-evaluation-harness (0.4.14.dev0) en una NVIDIA T4. No se ejecutaron TerminalBench ni DeepSWE, y no se reclama mejora en benchmarks de código. Las tablas comparan modelos de la familia zet y redmask, no el adaptador frente al base en tareas de código.

Tareas core (n=100 por tarea, acc_norm):

| Modelo | ARC-e | HellaSwag | PIQA |
|---|---:|---:|---:|
| zet-1 | 0,61 | 0,50 | 0,68 |
| zet-1-granite-v4 | 0,77 | 0,58 | 0,73 |
| zet-1.1-flash | 0,78 | 0,65 | 0,73 |
| zet-1.3-flash | 0,47 | 0,57 | 0,73 |
| redmask-1.0 | 0,29 | 0,28 | 0,50 |
| redmask-1.0-chat | 0,29 | 0,25 | 0,46 |
| redmask-1-flash | 0,80 | 0,68 | 0,84 |
| redmask-coder-superflash | 0,65 | 0,52 | 0,65 |

Tareas expandidas (n=50 por tarea):

| Modelo | WinoGrande | OBQA | TruthfulQA | LAMBADA acc | LAMBADA ppl (menor mejor) |
|---|---:|---:|---:|---:|---:|
| zet-1 | 0,48 | 0,30 | 0,51 | 0,24 | 78,73 |
| zet-1-granite-v4 | 0,74 | 0,38 | 0,62 | 0,44 | 10,10 |
| zet-1.1-flash | 0,72 | 0,50 | 0,56 | 0,44 | 11,66 |
| zet-1.3-flash | 0,66 | 0,32 | 0,38 | 0,34 | 25,43 |
| redmask-1.0 | 0,50 | 0,26 | 0,46 | 0,00 | 4,41e6 |
| redmask-1.0-chat | 0,52 | 0,28 | 0,43 | 0,00 | 5,59e7 |
| redmask-1-flash | 0,72 | 0,38 | 0,60 | 0,62 | 4,87 |
| redmask-coder-superflash | 0,64 | no disponible | no disponible | no disponible | no disponible |

La evaluación cualitativa del autor frente al base (con disable_adapter()) indica que el adaptador produce revisiones más cortas y precisas, mientras el base es verboso y ocasionalmente afirma hechos incorrectos. En tres bugs fuera de distribución (pérdida de orden por list(set(...)), iteración for...in sobre claves de array en Node.js y pánico por unwrap() en Rust), el adaptador identificó correctamente los defectos, con un aparte menor impreciso en una explicación de Node.js.

## Requisitos de hardware

- VRAM estimada para inferencia: el base de 3B en bf16 requiere aproximadamente 6-7 GB; en 4-bit NF4 (configuración usada en el ejemplo de uso) baja a unos 2-3 GB, más overhead de activaciones y KV cache.
- GPU recomendadas: el entrenamiento se realizó en una NVIDIA T4 de 16 GB; para inferencia basta una GPU con 6-8 GB (RTX 3060, RTX 4060, T4) en 4 bits, o 8-12 GB en fp16.
- Cabe en GPU de consumo: sí, en tarjetas con 8 GB o más en cuantización 4 bits; en fp16 se recomienda 12 GB o más.
- Opciones de despliegue: el ejemplo oficial usa transformers con peft y BitsAndBytes (load_in_4bit con NF4 y doble cuantización). No se documentan recetas para vLLM, llama.cpp, Ollama ni TGI con este adaptador.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| zet-1-granite (este) | 3B base + adaptador LoRA de 31,1M | No disponible | Revision de codigo (Python, Node.js, HTML, Rust, shell) | Apache-2.0 | Hugging Face, requiere base Granite 4.2 3B |
| ibm-granite/granite-4.2-3b | 3B | No disponible | Modelo generalista de texto | Apache-2.0 | Hugging Face |
| zet-1-granite-v4 | No disponible | No disponible | Variante de la familia zet (segun benchmarks del autor) | No disponible | Hugging Face (dataset dryson/model-benchmarks) |
| redmask-coder-superflash | No disponible | No disponible | Enfoque de codigo de la familia redmask | No disponible | Hugging Face (dataset dryson/model-benchmarks) |

Los datos de contexto y rendimiento de los modelos comparables no están disponibles en la información proporcionada; las comparativas de benchmarks se limitan a las tablas de la sección anterior.

## Limitaciones y advertencias

- Es un adaptador LoRA: no puede usarse sin el modelo base ibm-granite/granite-4.2-3b.
- Diversidad semántica limitada: los 2.700 ejemplos de entrenamiento derivan de 18 patrones curados expandidos en variantes.
- Sobreajuste al estilo: la pérdida final de 0,0025 sugiere sobreajuste al estilo de las respuestas de entrenamiento.
- No se ejecutaron TerminalBench ni DeepSWE; no se reclama ninguna mejora en benchmarks estándar de código.
- Riesgo de alucinación: el autor documenta que incluso el adaptador produjo un aparte menor impreciso en una explicación de Node.js fuera de distribución.
- Idioma: las explicaciones de entrenamiento son en inglés; no se documenta soporte multilingüe más allá de las líneas bilingües del coach.
- Contenido de ciberseguridad: únicamente defensivo.
- Longitud de secuencia de entrenamiento de 512 tokens: las revisiones de código muy extensas pueden exceder el régimen para el que se ajustó el adaptador.
- Licencia Apache-2.0 heredada del base; el dataset de entrenamiento es MIT. Verificar las condiciones del base Granite para uso comercial en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dryson/zet-1-granite
- Modelo base: https://huggingface.co/ibm-granite/granite-4.2-3b
- Dataset de entrenamiento: https://huggingface.co/datasets/dryson/zet-1-data-v2
- Resultados crudos de benchmarks: https://huggingface.co/datasets/dryson/model-benchmarks
- lm-evaluation-harness: https://github.com/EleutherAI/lm-evaluation-harness
