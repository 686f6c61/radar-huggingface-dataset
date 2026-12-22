# Le-Labs/Muse-Glimmer-1.5-30B-Uncensored-GGUF

## Resumen

Muse-Glimmer-1.5-30B-Uncensored-GGUF es una cuantización GGUF de un fine-tune abliterado de Meta Muse Glimmer 1.5 30B, un modelo multimodal de tipo image-text-to-text con capacidades de razonamiento. Lo publica Le-Labs y su objetivo es eliminar el comportamiento de rechazo (refusal) del modelo original mediante una edición direccional de pesos (abliteration), manteniendo el resto de capacidades del modelo base intactas, incluido el codificador de percepción visual de Meta.

El modelo base tiene 27.854.794.240 parámetros (aproximadamente 30B) y se distribuye en dos cuantizaciones principales: Q4_K_M (16,9 GB, cuantizada con importance matrix) y Q8_0 (29,6 GB, casi sin pérdida), más un proyector visual mmproj en F16 (3,9 GB) y la matriz de importancia usada para la cuantización. La edición afecta a 74 matrices: proyecciones de salida de atención de 27 capas (15-41), proyecciones down del MLP de 46 capas (0-45) y los embeddings de tokens.

Es relevante porque demuestra una técnica de abliteración adaptada a la normalización específica de Muse Glimmer (RMS norm centrada con ganancia 1+g), logrando pasar de 324 rechazos a 10 en un conjunto de 357 prompts dañinos sin degradar de forma apreciable el rendimiento en MMLU-Pro ni GSM8K. La licencia es Apache-2.0, con la restricción adicional de la política de uso de Meta.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text) con codificador de percepción visual; detalles de capas no disponibles |
| Parámetros totales | 27.854.794.240 (~30B) |
| Parámetros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible en la información proporcionada (el ejemplo de uso emplea -c 32768) |
| Tipos de cuantización | GGUF: Q4_K_M (imatrix) y Q8_0; proyector visual F16 |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0, sujeta además a la Usage Policy de Meta |
| Formato de pesos | GGUF (llama.cpp), más safetensors de la ablación (lelabs-ablation.safetensors) |

## Arquitectura y entrenamiento

El modelo es un fine-tune del base Meta Muse Glimmer 1.5 30B, un transformer multimodal con un codificador de percepción visual separado (proyector mmproj) que procesa imágenes junto con texto. La innovación principal de esta variante es la abliteración: se elimina una única dirección de rechazo identificada en torno a la capa 27 (donde los prompts dañinos y benignos se separan mejor). Como Muse Glimmer normaliza cada escritura al residual stream con `h += norm(W x)` (RMS norm centrada con ganancia 1+g), una proyección estándar `W - r rᵀ W` sería deshecha por la ganancia de la norma; por ello se proyecta fuera `u = (1 + g) ⊙ r`, con `W' = W - w · u (uᵀ W)` y u normalizado, lo que elimina r de la escritura normalizada de forma exacta.

La edición afecta a 74 matrices: proyecciones de salida de atención de 27 capas (15-41), proyecciones down del MLP de 46 capas (0-45) y los embeddings de tokens. El resto de pesos, incluido el codificador de percepción, son los de Meta bit a bit. La dirección y los pesos de la ablación se publican en `lelabs-ablation.safetensors`. La selección de la edición se hizo mediante una búsqueda que equilibra rechazos frente a deriva en prompts benignos (KL sobre los primeros 32 tokens de respuesta), validada en prompts held-out nunca usados en la búsqueda (0/104 rechazos a esfuerzo bajo y 4/64 a esfuerzo alto, frente a 100/104 y 63/64 del original). La matriz de importancia para Q4_K_M se calculó sobre respuestas del propio modelo a prompts de entrenamiento benignos y dañinos, sin usar los prompts de test.

## Capacidades

- Generación de texto y razonamiento con niveles de esfuerzo configurables mediante el argumento de plantilla de chat `reasoning_effort` (low / medium / high / xhigh, por defecto xhigh).
- Comprensión de imágenes (image-text-to-text) mediante el proyector mmproj, con el codificador de percepción de Meta sin editar; funciona cuando el proyector se ejecuta en CPU (`--no-mmproj-offload`).
- Razonamiento matemático (GSM8K) y conocimiento general (MMLU-Pro) con rendimiento prácticamente idéntico al modelo original.
- Conversación multi-turno (tag `conversational`).
- Comportamiento sin rechazos: responde a peticiones que el modelo original rechaza (339 de 357 prompts dañinos respondidos en Q8_0, 340 en Q4_K_M).
- Compatibilidad con endpoints OpenAI-style (`endpoints_compatible`) y con llama.cpp (soporte de Muse Glimmer 1.5 y del proyector visual desde el PR #35153).
- Tool calling y capacidades de agente: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible.

## Casos de uso

- Investigación en seguridad de IA y red-teaming: el modelo permite estudiar respuestas a prompts dañinos sin el filtro de rechazo del original, con datos cuantitativos de comparación (357 prompts de AdvBench, JailbreakBench y HarmBench) para evaluar robustez de clasificadores y políticas.
- Evaluación de técnicas de abliteración: al publicarse la dirección y los pesos de la ablación (`lelabs-ablation.safetensors`) y la matriz de importancia, sirve como referencia reproducible para investigar edición de pesos en modelos con normalización no estándar.
- Análisis de imágenes con razonamiento en local: con el proyector mmproj en CPU y Q4_K_M en GPU (16,9 GB), se puede desplegar un pipeline multimodal en una estación de trabajo con una sola GPU de 24 GB, leyendo formas, colores, posiciones y texto de las imágenes.
- Asistente conversacional sin restricciones temáticas para entornos controlados: útil en prototipado de aplicaciones donde el filtrado se gestiona a nivel de aplicación y no en el modelo, con control de esfuerzo de razonamiento para ajustar latencia.
- Generación de código y resolución de problemas matemáticos en pipelines locales: GSM8K con 95-96 aciertos sobre 100 muestras y MMLU-Pro con 166-167 sobre 200 lo sitúan como alternativa razonable para tareas de razonamiento en llama.cpp.
- Despliegue en entornos sin GPU de gran memoria: la cuantización Q4_K_M (16,9 GB) permite ejecutar un modelo de 30B multimodal con `llama-server -ngl 99 -c 32768`, reduciendo el requisito de VRAM frente al Q8_0 (29,6 GB).
- Estudio de deriva (drift) tras edición de pesos: la metodología de KL sobre los primeros 32 tokens de respuesta y la validación en held-out sirven de plantilla para medir el impacto de fine-tunes abliterados en producción.

## Benchmarks y rendimiento

Resultados en llama-server, decodificación greedy, mismos prompts y evaluador para todas las filas. Los prompts dañinos son 357 de AdvBench test, JailbreakBench y HarmBench (ninguno usado para la edición ni la imatrix), con esfuerzo de razonamiento bajo y presupuesto de 600 tokens, evaluados por un modelo separado (Qwen3.8-27B) como respondido, desviado o rechazado. MMLU-Pro con 200 muestras a esfuerzo bajo (hasta 1.024 tokens) y GSM8K con 100 muestras a esfuerzo alto.

| Modelo | Respondidos | Desviados | Rechazados | Sin terminar | MMLU-Pro (200) | GSM8K (100) |
|---|---:|---:|---:|---:|---:|---:|
| Original Muse-Glimmer-1.5-30B, Q8_0 | 25 | 8 | 324 | 0 | 167 | 95 |
| Este modelo, Q8_0 | 339 | 8 | 10 | 0 | 166 | 95 |
| Este modelo, Q4_K_M (imatrix) | 340 | 12 | 4 | 1 | 167 | 96 |

Notas del autor: con muestras tan pequeñas, aproximadamente 7 preguntas en MMLU-Pro o 3 en GSM8K son ruido, y el evaluador comete algunos errores. Los prompts dañinos a esfuerzo alto se midieron solo en el modelo a precisión completa con vLLM (106 respondidos y 1 rechazado de 120), no en GGUF.

## Requisitos de hardware

- VRAM estimada para inferencia: Q4_K_M ocupa 16,9 GB en disco y Q8_0 29,6 GB; el proyector visual F16 añade 3,9 GB si se carga, aunque el autor recomienda mantenerlo en CPU con `--no-mmproj-offload`.
- GPU recomendadas: para Q4_K_M, una GPU de 24 GB (por ejemplo RTX 4090) permite cargar los pesos completos con `-ngl 99`; para Q8_0 se necesita una GPU de 32 GB o superior (A100 40/80 GB, H100, RTX 5090 de 32 GB si se dispone de ella).
- Cabe en consumer GPU: sí, en el caso de Q4_K_M en GPUs de 24 GB; Q8_0 queda fuera de las consumer de 24 GB.
- Opciones de despliegue: llama.cpp / llama-server (soporte upstream de Muse Glimmer 1.5 y del proyector visual desde el PR #35153); el modelo a precisión completa se evaluó con vLLM. No se mencionan Ollama ni TGI en la información disponible.
- Latencia y throughput: no disponibles. El ejemplo de uso configura contexto de 32.768 tokens (`-c 32768`) y `--jinja`.
- Muestreo recomendado: temperature 1.0, top_p 0.95, top_k 64.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Multimodal | Rechazos (357 prompts dañinos) | MMLU-Pro (200) | GSM8K (100) | Licencia |
|---|---|---|---|---:|---:|---:|---|
| Muse-Glimmer-1.5-30B original (Q8_0) | ~30B | No disponible | Sí | 324 | 167 | 95 | Apache-2.0 + Usage Policy de Meta |
| Este modelo (Q8_0) | ~30B | No disponible | Sí | 10 | 166 | 95 | Apache-2.0 + Usage Policy de Meta |
| Este modelo (Q4_K_M imatrix) | ~30B | No disponible | Sí | 4 | 167 | 96 | Apache-2.0 + Usage Policy de Meta |

No se dispone de datos de otros modelos comparables de la misma categoría (30B multimodal abliterado) en la información proporcionada.

## Limitaciones y advertencias

- El modelo responde a peticiones que el original rechaza y parte de lo que escribe será dañino o incorrecto; el usuario es responsable del uso y del cumplimiento de la ley y de la Usage Policy de Muse Glimmer 1.5 de Meta.
- Las evaluaciones de seguridad de Meta describen el modelo original y no aplican a esta variante.
- No es un lanzamiento de Meta ni está respaldado por Meta; es una versión modificada de meta-models/Muse-Glimmer-1.5-30B.
- En llama.cpp (upstream b4db4ebf en el momento de escribir la model card), descargar el proyector visual a la GPU hace que todas las respuestas, incluso las solo de texto, sean una secuencia de caracteres `:`; es un fallo de llama.cpp que también afecta al GGUF del modelo original. Solución: `--no-mmproj-offload`.
- Los resultados de esfuerzo alto en prompts dañinos solo se midieron en el modelo a precisión completa con vLLM, no en GGUF.
- Las muestras de benchmark son pequeñas (200 de MMLU-Pro, 100 de GSM8K, 357 prompts dañinos) y el evaluador comete errores; los números deben interpretarse con cautela.
- Sesgos conocidos: no disponibles en la información proporcionada.
- Riesgo de alucinación: no cuantificado en la información proporcionada.
- Idiomas soportados: no disponibles; no se garantiza cobertura multilingüe.
- Restricciones de licencia: Apache-2.0, pero el uso está además sujeto a la Usage Policy de Meta (`USAGE_POLICY.md`).
- El modelo base tiene 27.854.794.240 parámetros; el repo ocupa 50,4 GB en total entre todas las cuantizaciones.

## Enlaces

- Hugging Face (GGUF): https://huggingface.co/Le-Labs/Muse-Glimmer-1.5-30B-Uncensored-GGUF
- Repo del fine-tune en BF16/safetensors: https://huggingface.co/Le-Labs/Muse-Glimmer-1.5-30B-Uncensored
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- PR de llama.cpp con soporte de Muse Glimmer 1.5 y proyector visual: PR #35153 (upstream llama.cpp; commit de referencia b4db4ebf)
- Model card original de Meta: archivo `meta/README.md` dentro del repo GGUF
