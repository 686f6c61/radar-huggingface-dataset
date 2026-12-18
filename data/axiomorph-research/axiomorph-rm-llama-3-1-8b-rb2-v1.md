# axiomorph-research/Axiomorph-RM-Llama-3.1-8B-RB2-v1

## Resumen

Axiomorph-RM-Llama-3.1-8B-RB2-v1 es un modelo de recompensa escalar (*reward model*) para RLHF derivado de `allenai/Llama-3.1-8B-Instruct-RM-RB2` mediante un ajuste posterior de calibración de preferencias. Lo publica Axiomorph Research (autor citado: Dan Melcher) bajo la Llama 3.1 Community License Agreement y se distribuye en formato `safetensors` con arquitectura `LlamaForSequenceClassification`, sin código personalizado ni parámetros adicionales respecto al checkpoint base.

Su función es puntuar respuestas de un modelo de lenguaje para guiar procesos de optimización por preferencias (RLHF, DPO, best-of-N, filtrado de datos). La relevancia de esta versión radica en la calibración con pares de preferencia humanos públicos (`nvidia/HelpSteer2` y `nvidia/HelpSteer3`, licencia CC-BY-4.0) sin solapamiento con los conjuntos de evaluación, lo que permite reportar mejoras verificadas en `allenai/reward-bench-2` (+1.58 en la métrica global) manteniendo la misma huella de memoria y latencia que el modelo base.

El modelo tiene 7.504.961.536 parámetros (aproximadamente 7,5 mil millones), un tamaño de repositorio de 15,0 GB y está etiquetado para la tarea `text-classification` con la librería `transformers`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Llama (`LlamaForSequenceClassification`), transformer decoder-only con cabeza de clasificación de secuencia |
| Parametros totales | 7.504.961.536 (aproximadamente 7,5 mil millones) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | Evaluado a 2048 y 4096 tokens; longitud máxima nativa no disponible en la información proporcionada |
| Tipos de cuantizacion | no disponible (la model card solo documenta evaluación en `bfloat16`) |
| Idiomas soportados | no disponible |
| Licencia | llama3.1 (Llama 3.1 Community License Agreement) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo emplea la arquitectura estándar de Llama 3.1 de 8B configurada como `LlamaForSequenceClassification`, con `trust_remote_code=False`, sin código personalizado y sin parámetros extra respecto al checkpoint base. Esto implica que la latencia de inferencia y el consumo de memoria son idénticos a los de `allenai/Llama-3.1-8B-Instruct-RM-RB2`. El modelo base es a su vez un modelo de recompensa derivado de Llama 3.1 8B Instruct; la información proporcionada no detalla el procedimiento de entrenamiento original de ese base (número de tokens, composición del dataset, uso de RLHF o DPO).

La innovación de esta versión es un ajuste posterior de calibración de preferencias (*post-hoc preference-calibrated*) realizado estrictamente sobre pares de preferencia anotados por humanos de fuentes públicas externas: `nvidia/HelpSteer2` y `nvidia/HelpSteer3` (conjunto de entrenamiento, licencia CC-BY-4.0). La model card declara una garantía de cero fuga (*zero-leakage*): no hay solapamiento con los conjuntos de evaluación `allenai/reward-bench-2`, `THU-KEG/RM-Bench` ni `ScalerLab/JudgeBench`. No se especifican en la información disponible detalles sobre hiperparámetros, número de pasos de calibración ni función de pérdida empleada.

## Capacidades

- Puntuación escalar de respuestas: el modelo devuelve una puntuación de recompensa por secuencia, apta para ordenar o filtrar candidatos generados por un LLM.
- Evaluación de calidad en múltiples dimensiones: los benchmarks reportados cubren factualidad, foco (*focus*), matemáticas, seguimiento preciso de instrucciones (*precise IF*), seguridad y manejo de empates (*ties*).
- Uso como juez de respuestas: etiquetas `judgebench` y resultados en JudgeBench indican capacidad de evaluar respuestas de modelos como GPT-4o y Claude-3.5.
- Integración directa con `transformers`: carga mediante `AutoModelForSequenceClassification` y `AutoTokenizer`, con `torch_dtype=torch.bfloat16` y `device_map="auto"`.
- Compatibilidad con `text-embeddings-inference` y endpoints compatibles, según las etiquetas del repositorio.
- No se documentan capacidades de generación de texto, visión, audio, tool calling ni modo de razonamiento explícito; el modelo está orientado exclusivamente a clasificación/puntuación.

## Casos de uso

- RLHF y optimización por preferencias: el modelo sirve como función de recompensa en pipelines de PPO o como referencia para DPO, puntuando respuestas candidatas durante el entrenamiento de un LLM generador.
- Best-of-N y decodificación guiada: dado un prompt, se generan N respuestas y el reward model selecciona la de mayor puntuación; su latencia idéntica al base de 8B lo hace viable en servidores con GPU A100 o H100.
- Filtrado de datos sintéticos: puntuar grandes lotes de respuestas generadas para descartar las de baja calidad antes de construir conjuntos de instrucciones o preferencias.
- Evaluación automática de asistentes: usar el modelo como juez para comparar versiones de un chatbot en factualidad, seguridad y seguimiento de instrucciones, con contexto de hasta 4096 tokens.
- Sistemas de enrutamiento de respuestas: asignar una puntuación a cada respuesta candidata y derivar las de baja calidad a revisión humana o a un modelo de mayor tamaño.
- Investigación en benchmarks de reward models: reproducible en `reward-bench-2`, `RM-Bench` y `JudgeBench` como línea base calibrada sin fuga de datos de evaluación.
- Control de seguridad en producción: la dimensión de seguridad reportada (91.56 en reward-bench-2) permite usarlo como filtro previo a la entrega de respuestas en aplicaciones sensibles.

## Benchmarks y rendimiento

Resultados en `allenai/reward-bench-2` (evaluación en `bfloat16`, `sdpa`, recarga en frío):

| Modelo | Contexto | Overall | Factuality | Focus | Math | Precise IF | Safety | Ties |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| `allenai/Llama-3.1-8B-Instruct-RM-RB2` (base) | 4096 | 72.19 | 74.53 | 90.51 | 60.66 | 41.88 | 89.78 | 75.79 |
| Axiomorph-RM-Llama-3.1-8B-RB2-v1 | 2048 / 4096 | 73.77 (+1.58) | 74.53 (+0.00) | 95.56 (+5.05) | 63.93 (+3.27) | 41.25 (-0.63) | 91.56 (+1.78) | 75.78 (-0.01) |

Resultados en `RM-Bench` y `JudgeBench` (evaluación zero-shot, `max_length=4096`):

| Modelo | RM-Bench Mean | RM-Bench Hard | RM-Bench Normal | RM-Bench Easy | JudgeBench Overall | JB GPT-4o | JB Claude-3.5 |
|---|---:|---:|---:|---:|---:|---:|---:|
| `allenai/Llama-3.1-8B-Instruct-RM-RB2` (base) | 72.59 | 48.81 | 77.34 | 91.64 | 61.13 | 64.00 | 57.41 |
| Axiomorph-RM-Llama-3.1-8B-RB2-v1 | 72.38 | 48.40 | 76.89 | 91.84 (+0.20) | 61.77 (+0.64) | 63.71 | 59.26 (+1.85) |

## Requisitos de hardware

- VRAM estimada: en `bfloat16`, los 7,5 mil millones de parámetros ocupan aproximadamente 15 GB de pesos; con overhead de activaciones y KV cache para contexto de 4096 tokens se recomienda al menos 20-24 GB de VRAM.
- GPU recomendadas: A100 40GB u 80GB, H100, L40S; también viable en RTX 4090 (24 GB) con `bfloat16` y contexto moderado.
- GPU de consumo: cabe en RTX 4090 (24 GB); en GPUs de 16 GB sería necesario cuantizar, aunque la model card no documenta cuantizaciones disponibles.
- Opciones de despliegue: `transformers` con `AutoModelForSequenceClassification` (documentado en la model card), `text-embeddings-inference` y endpoints compatibles según las etiquetas del repositorio. No se documenta soporte de llama.cpp, Ollama, vLLM o TGI.
- Latencia y throughput: no disponibles de forma numérica; la model card afirma latencia y huella de memoria idénticas al checkpoint base `allenai/Llama-3.1-8B-Instruct-RM-RB2`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto evaluado | Reward-Bench-2 Overall | JudgeBench Overall | Licencia | Disponibilidad |
|---|---:|---:|---:|---:|---|---|
| Axiomorph-RM-Llama-3.1-8B-RB2-v1 | 7,5B | 2048 / 4096 | 73.77 | 61.77 | llama3.1 | Hugging Face, 64 descargas, 0 likes |
| `allenai/Llama-3.1-8B-Instruct-RM-RB2` | 7,5B | 4096 | 72.19 | 61.13 | llama3.1 | Hugging Face (modelo base) |
| Otros reward models de ~7-8B | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |

La única alternativa comparable con datos en la información proporcionada es el modelo base de AllenAI, sobre el que esta versión mejora en `reward-bench-2` (+1.58) y `JudgeBench` (+0.64), con una ligera caída en RM-Bench Mean (-0.21) y en Precise IF (-0.63).

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan en la información proporcionada; al calibrarse con HelpSteer2 y HelpSteer3, podría heredar los sesgos de anotadores de esos conjuntos.
- Riesgo de alucinación: no aplica como generador de texto, pero como juez puede puntuar incorrectamente respuestas ambiguas; el rendimiento en RM-Bench Hard (48.40) indica margen de mejora en casos difíciles.
- Limitaciones de contexto: las evaluaciones se realizan a 2048 y 4096 tokens; el comportamiento más allá de 4096 tokens no está documentado.
- Idiomas: no se especifican idiomas soportados; la calibración con HelpSteer2/HelpSteer3 (predominantemente en inglés) sugiere que el rendimiento fuera del inglés no está verificado.
- Licencia: Llama 3.1 Community License Agreement; el uso comercial está sujeto a los términos de dicha licencia (incluidas obligaciones de atribución y política de uso aceptable de Meta).
- Caveat de producción: el modelo devuelve una puntuación escalar sin calibración probabilística documentada; para umbrales de decisión en producción conviene validar la distribución de puntuaciones en el dominio propio.
- No se documentan cuantizaciones oficiales ni soporte de motores de inferencia de alto rendimiento (vLLM, TGI), lo que puede limitar el despliegue a gran escala.
- El repositorio tiene un volumen de adopción muy bajo (64 descargas, 0 likes), por lo que la validación comunitaria es escasa.

## Enlaces

- Hugging Face: https://huggingface.co/axiomorph-research/Axiomorph-RM-Llama-3.1-8B-RB2-v1
- Modelo base: https://huggingface.co/allenai/Llama-3.1-8B-Instruct-RM-RB2
- Conjunto de calibración HelpSteer2: `nvidia/HelpSteer2` (referenciado en la model card)
- Conjunto de calibración HelpSteer3: `nvidia/HelpSteer3` (referenciado en la model card)
- Benchmark Reward-Bench-2: `allenai/reward-bench-2` (referenciado en la model card)
- Benchmark RM-Bench: `THU-KEG/RM-Bench` (referenciado en la model card)
- Benchmark JudgeBench: `ScalerLab/JudgeBench` (referenciado en la model card)
- Licencia Llama 3.1: https://llama.meta.com/llama3_1/license/
