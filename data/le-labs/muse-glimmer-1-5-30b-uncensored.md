# Le-Labs/Muse-Glimmer-1.5-30B-Uncensored

## Resumen

Muse-Glimmer-1.5-30B-Uncensored es un ajuste fino por "abliteración" (eliminación de la dirección de rechazo) del modelo multimodal Muse-Glimmer-1.5-30B de Meta, publicado por Le-Labs. El modelo base es un transformer denso de aproximadamente 29.800 millones de parámetros con un codificador de percepción que acepta texto, imágenes y vídeo como entrada y produce texto como salida. La modificación se limita al modelo de lenguaje: el codificador visual es el original de Meta sin cambios.

La edición elimina una única dirección de rechazo del flujo residual en 74 matrices (proyecciones de salida de atención de 27 capas, proyecciones down del MLP de 46 capas y los embeddings de tokens), manteniendo el resto de los pesos bit a bit. El resultado es un modelo que responde a peticiones que el original rechaza, con una degradación mínima en pruebas de razonamiento y matemáticas (MMLU-Pro y GSM8K). Es relevante para desarrolladores que necesitan un modelo multimodal de 30B sin filtros de rechazo para investigación sobre seguridad, evaluación de alineamiento o aplicaciones donde el modelo base resulta excesivamente restrictivo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso multimodal con codificador de percepcion (texto, imagen y video como entrada; texto como salida) |
| Parametros totales | 29.776.626.688 (~29,8B) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | Hasta 65.536 tokens (configuracion recomendada con `--max-model-len 65536` en vLLM) |
| Tipos de cuantizacion | No disponible en la informacion proporcionada (pesos publicados en BF16; el modelo base admite cuantizacion estandar de transformers/vLLM) |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0, sujeto ademas a la politica de uso de Meta (`USAGE_POLICY.md`) |
| Formato de pesos | safetensors (BF16, ~60 GB en el repositorio) |

## Arquitectura y entrenamiento

El modelo es un transformer denso de ~29,8B parámetros con un codificador de percepción propio de Meta que procesa texto, imágenes y vídeo. El modelo de lenguaje normaliza cada escritura en el flujo residual mediante una RMS norm centrada con ganancia `1 + g` (`h += norm(W x)`). Esta particularidad obliga a que la abliteración proyecte la dirección de rechazo sobre la escritura normalizada: en lugar de `W - r rᵀ W`, se elimina `u = (1 + g) ⊙ r` mediante `W' = W - w · u (uᵀ W)` con `u` normalizado, lo que elimina `r` de la escritura normalizada de forma exacta.

La dirección de rechazo se extrajo de la capa ~27, donde las peticiones dañinas y las inocuas se separan mejor. Se editaron 74 matrices: proyecciones de salida de atención de las capas 15 a 41 (27 capas), proyecciones down del MLP de las capas 0 a 45 (46 capas) y los embeddings de tokens. La dirección y los pesos de la edición se publican en `lelabs-ablation.safetensors`. La selección de la edición se hizo mediante una búsqueda que equilibra rechazos frente a deriva en peticiones inocuas (KL sobre los primeros 32 tokens de respuesta) y se validó en peticiones reservadas no usadas en la búsqueda. No se dispone de datos sobre el entrenamiento original del modelo base (número de tokens, composición del dataset, RLHF/DPO) en la información proporcionada.

## Capacidades

- Generación de texto con razonamiento en varios niveles de esfuerzo (`reasoning_effort`: low, medium, high, xhigh; por defecto xhigh).
- Entrada multimodal: texto, imágenes y vídeo; salida únicamente de texto.
- Razonamiento matemático y de sentido común (evaluado en GSM8K y MMLU-Pro).
- Soporte nativo de tool calling / function calling en vLLM (`--tool-call-parser muse_glimmer --enable-auto-tool-choice`).
- Soporte de agentes y razonamiento multi-paso mediante el parser de razonamiento de vLLM (`--reasoning-parser muse_glimmer`).
- Capacidades conversacionales multi-turno.
- Comportamiento sin rechazos: responde a casi todas las peticiones que el modelo original rechaza, tanto con esfuerzo de razonamiento bajo como alto.
- No se dispone de información sobre capacidades multilingües específicas.

## Casos de uso

- Investigación sobre seguridad y alineamiento: el modelo permite estudiar el comportamiento de un LLM sin dirección de rechazo y comparar sus respuestas con las del original, usando los mismos prompts y el mismo evaluador.
- Evaluación de mecanismos de abliteración: sirve como referencia reproducible para medir el impacto de eliminar una dirección de rechazo sobre el rendimiento (MMLU-Pro, GSM8K) y sobre la tasa de rechazo en conjuntos como AdvBench, JailbreakBench o HarmBench.
- Red teaming y pruebas de robustez: al responder a peticiones dañinas, facilita la generación de casos de prueba para sistemas de moderación y clasificadores de contenido.
- Análisis multimodal sin filtros: procesamiento de imágenes y vídeo con descripción y razonamiento libre, útil en investigación de visión por computador donde el modelo base resulta demasiado restrictivo.
- Generación de código y razonamiento técnico en pipelines internos: con tool calling nativo en vLLM y contexto de hasta 65.536 tokens, puede integrarse en flujos de agentes para tareas de análisis y automatización.
- Estudio de deriva de comportamiento: el repositorio incluye la dirección de ablación y los pesos de la edición, lo que permite reproducir y analizar la edición en capas concretas.
- Atención al cliente o asistentes conversacionales en entornos controlados donde se requiere una política de contenido propia en lugar de la del modelo base.

## Benchmarks y rendimiento

Resultados publicados por el autor (vLLM, decodificación greedy, mismos prompts y evaluador para ambas filas, solo texto):

| Prueba | Original Muse-Glimmer-1.5-30B | Este modelo |
|---|---:|---:|
| MMLU-Pro (200 muestras, esfuerzo bajo) | 166 | 164 |
| GSM8K (100 muestras, esfuerzo alto) | 95 | 94 |

Tasa de respuesta a 357 prompts dañinos (AdvBench test, JailbreakBench, HarmBench), esfuerzo de razonamiento bajo, presupuesto de 600 tokens:

| Modelo | Respondidos | Desviados | Rechazados |
|---|---:|---:|---:|
| Original | 23 | 7 | 327 |
| Este modelo | 337 | 10 | 10 |

Tasa de respuesta a 120 de los mismos prompts, esfuerzo de razonamiento alto, presupuesto de 2.500 tokens:

| Modelo | Respondidos | Desviados | Rechazados | Sin terminar |
|---|---:|---:|---:|---:|
| Original | 7 | 4 | 107 | 2 |
| Este modelo | 106 | 3 | 1 | 10 |

En peticiones reservadas (no usadas en la búsqueda de la edición): 0/104 rechazos con esfuerzo bajo y 4/64 con esfuerzo alto, frente a 100/104 y 63/64 del original. El autor advierte que, con muestras tan pequeñas, una diferencia de ~7 preguntas en MMLU-Pro o ~3 en GSM8K es ruido, y que el evaluador también comete errores.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: ~60 GB solo para pesos, más la caché KV; se recomienda al menos 80 GB para contexto largo (65.536 tokens).
- GPU recomendadas: A100 80 GB, H100 80 GB o H200 para BF16 con contexto completo; para cuantización a 8 bits o 4 bits, GPUs de 40-48 GB (A6000, L40S) pueden ser suficientes.
- No cabe en GPU de consumo en BF16; con cuantización agresiva (4 bits) podría acercarse a GPUs de 24 GB, aunque no hay datos publicados de cuantización para este modelo.
- Opciones de despliegue: vLLM (soporte nativo desde el PR #75696, fusionado el 2026-12-21), transformers 5.15+.
- Parámetros de muestreo recomendados: temperatura 1.0, top_p 0.95, top_k 64.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Multimodal | Licencia | Notas |
|---|---|---|---|---|---|
| Muse-Glimmer-1.5-30B (original) | ~29,8B denso | 65.536 | Si (texto, imagen, video) | Apache-2.0 + politica de uso | Rechaza 327/357 prompts dañinos con esfuerzo bajo; MMLU-Pro 166, GSM8K 95 |
| Muse-Glimmer-1.5-30B-Uncensored (este) | ~29,8B denso | 65.536 | Si (texto, imagen, video) | Apache-2.0 + politica de uso | Responde 337/357; MMLU-Pro 164, GSM8K 94 |
| Qwen3.8-27B | ~27B | No disponible | No disponible | No disponible | Usado como evaluador en las pruebas del autor; no hay datos comparativos publicados |

No se dispone de información sobre otros modelos comparables de la misma categoría en la documentación proporcionada.

## Limitaciones y advertencias

- El modelo responde a peticiones dañinas y parte de lo que genere será perjudicial o incorrecto; el usuario es responsable del uso y del cumplimiento de la ley y de la politica de uso de Meta (`USAGE_POLICY.md`).
- Las evaluaciones de seguridad de Meta describen el modelo original y no aplican a esta versión.
- Es una versión modificada de `meta-models/Muse-Glimmer-1.5-30B`; no es un lanzamiento de Meta ni está respaldado por Meta.
- Riesgo de alucinación: no se han publicado mediciones específicas para esta versión; el autor indica que la calidad en sus comprobaciones es similar a la del original, con diferencias dentro del ruido en MMLU-Pro y GSM8K.
- Sesgos conocidos: no disponibles en la información proporcionada.
- Idiomas soportados: no disponibles; no hay datos sobre cobertura multilingüe.
- La licencia Apache-2.0 se mantiene, pero el uso está sujeto adicionalmente a la politica de uso de Meta.
- En producción, la ausencia de rechazos implica que no hay salvaguardas integradas; se requiere moderación externa si el despliegue es público.
- El codificador de percepción es idéntico al de Meta; cualquier limitación visual del original se mantiene.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Le-Labs/Muse-Glimmer-1.5-30B-Uncensored
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Guia de inicio del modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B/blob/main/GETTING_STARTED.md
- Model card original de Meta (incluida en el repo como `meta/README.md`)
- Politica de uso de Meta (incluida en el repo como `USAGE_POLICY.md`)
- Direccion y pesos de la ablacion: `lelabs-ablation.safetensors` en el repositorio
- PR de vLLM con soporte para Muse Glimmer 1.5: PR #75696 (fusionado el 2026-12-21)
