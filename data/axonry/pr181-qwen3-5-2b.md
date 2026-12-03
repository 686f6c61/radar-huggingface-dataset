# Axonry/pr181-qwen3.5-2b

## Resumen

Axonry/pr181-qwen3.5-2b es un checkpoint derivado de Qwen/Qwen3.5-2B, publicado por el equipo Axonry como ganador de la categoría de 2B parámetros de la subred 99 de su competición de weight-space programming (PR #181, submission 0009601111-0009). No se trata de un modelo entrenado desde cero, sino de una edición directa de pesos: se aplican 1.168 operaciones de modificación sobre la revisión fijada del modelo base (15852e8c), sin añadir parámetros, sin detectores en tiempo de inferencia y sin herramientas externas. El resultado es un modelo de 2.274.069.824 parámetros en BF16 que conserva la arquitectura y el tokenizador del base.

La relevancia del checkpoint está en que demuestra que una edición quirúrgica de pesos puede producir mejoras sustanciales en tareas de formato estructurado y razonamiento de opción múltiple sin reentrenamiento completo. Según la model card, el modelo sube de 2,40% a 61,95% en IFStruct y de 39,39% a 58,59% en GPQA Diamond respecto al base, con un coste de almacenamiento de 4,6 GB y licencia Apache-2.0 heredada.

El pipeline declarado es image-text-to-text, lo que sugiere que el modelo base Qwen3.5-2B incorpora capacidad multimodal, aunque la model card no detalla el módulo de visión ni proporciona evaluaciones específicas de imagen. La información disponible se centra en el rendimiento textual y en el proceso de edición de pesos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer derivado de Qwen3.5-2B (detalles internos no disponibles) |
| Parametros totales | 2.274.069.824 |
| Parametros activos | no disponible (no es MoE según los datos disponibles) |
| Longitud de contexto | 73.728 tokens en la evaluación; el base se evaluó con tope de 32.768 en MMLU-Pro |
| Tipos de cuantizacion | no disponible (pesos publicados en BF16) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 (heredada de Qwen/Qwen3.5-2B) |
| Formato de pesos | safetensors (BF16) |

## Arquitectura y entrenamiento

El checkpoint no se entrena: se edita. La cadena de edición tiene dos eslabones aplicados sobre la revisión fijada del base Qwen/Qwen3.5-2B (commit 15852e8c16360a2fea060d615a32b45270f8a8fc). El primer eslabón (submission 0009598520-0002) aplica 1.156 operaciones; el segundo (0009601111-0009, este repositorio) aplica 12 operaciones adicionales. En total, 1.168 operaciones de modificación de pesos realizadas con el toolkit de la competición (wsp.edits.build, commit 5ce81e10). No hay datos de preentrenamiento, RLHF ni DPO asociados a este checkpoint, porque no se ha reentrenado.

La innovación técnica es precisamente el método: weight-space programming, es decir, la modificación directa de tensores del modelo base para inducir comportamientos específicos sin pasar por fine-tuning supervisado. La model card reporta el digest oficial del modelo (b02156c4...) y el SHA-256 de los safetensors publicados (48f6a0bf...), lo que permite verificar la integridad de los pesos. La precisión de almacenamiento es BF16 y no se documentan técnicas de decodificación especulativa, atención lineal ni otros mecanismos de inferencia.

## Capacidades

- Generación de texto y razonamiento de opción múltiple: evaluado en GPQA Diamond (58,59%), MMLU-Pro (66,75%) y LEXam (42,60%).
- Razonamiento matemático: GSM8K (92,42% con juez, 93,84% con verificación simbólica) y AIME 2026 (42,71% con avg@16).
- Salida estructurada: IFStruct v1.0 alcanza 61,95% en JSON/YAML sin restricciones, frente al 2,40% del base.
- Seguimiento de instrucciones: IFBench 27,33%, una mejora modesta de +2,67 puntos sobre el base.
- Capacidad multimodal declarada por el pipeline image-text-to-text, aunque sin evaluaciones específicas en la información disponible.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no documentado explícitamente; el modelo se describe como "conversational" y "reasoning" en los tags.
- Capacidades multilingües: no disponibles; los idiomas no están listados.
- Modo thinking: la model card no menciona etiquetas think ni modo de razonamiento extendido explícito.

## Casos de uso

- Extracción de datos estructurados en pipelines ETL: el salto de IFStruct (2,40% a 61,95%) hace que el modelo sea viable para generar JSON o YAML conformes a esquema a partir de texto libre, integrándose en flujos de ingestión donde el base fallaba sistemáticamente.
- Evaluación automatizada de opción múltiple: con 66,75% en MMLU-Pro y 58,59% en GPQA Diamond, puede usarse como clasificador de respuestas en bancos de preguntas o como componente de sistemas de tutoría que necesitan seleccionar entre alternativas.
- Resolución de problemas matemáticos de nivel escolar y competición moderada: GSM8K por encima del 92% lo hace adecuado para asistentes educativos de aritmética y álgebra, con la advertencia de que AIME y HMMT quedan por debajo del 43% y 20% respectivamente.
- Prototipado rápido en entornos con recursos limitados: al ocupar 4,6 GB en BF16 y 2.274 millones de parámetros, cabe en una sola GPU de consumo para experimentación, lo que permite iterar sobre prompts y esquemas sin infraestructura dedicada.
- Generación de respuestas con formato controlado en asistentes conversacionales: la mejora en IFStruct sugiere que el modelo puede mantener contratos de salida (campos obligatorios, tipos) en diálogos multi-turno, útil para backends de chatbots que consumen APIs internas.
- Investigación en edición de pesos: el checkpoint sirve como caso de estudio reproducible (digests y SHA-256 publicados) para comparar técnicas de weight-space programming frente a fine-tuning tradicional en modelos de 2B.
- Clasificación y etiquetado de textos jurídicos o académicos: el 42,60% en LEXam (cuatro opciones) lo sitúa como base para tareas de selección de respuestas en dominios especializados, aunque sin garantías de precisión alta.

## Benchmarks y rendimiento

Resultados reportados en la model card, medidos el 2026-11-28 en 4× RTX 5090 con vLLM 0.34.0, data-parallel 4 y contexto de 73.728 tokens:

| Benchmark | Puntuacion | Muestras | Protocolo |
|---|---:|---|---|
| GPQA Diamond | 58,59% | 198 × 4 | Gated, epochs 4, pass@1, shuffle_choices |
| MMLU-Pro | 66,75% | 12.032 × 1 | Test completo, zero-shot, Inspect multiple_choice |
| GSM8K | 92,42% | 1.319 × 4 | model_graded_fact, juez DeepSeek Chat |
| GSM8K (verificación determinista) | 93,84% | 1.319 × 4 | math-verify simbólico/numérico, sin juez |
| AIME 2026 | 42,71% | 30 × 16 | MathArena, avg@16, T=1.0, 65.500 tokens |
| HMMT February 2026 | 19,89% | 33 × 16 | MathArena, avg@16 |
| IFBench | 27,33% | 300 × 1 | Validador loose oficial, T=0 |
| IFStruct v1.0 | 61,95% | 2.000 × 1 | JSON/YAML sin restricciones, T=0, 16.000 tokens |
| LEXam (cuatro opciones) | 42,60% | 1.655 × 1 | mcq_4_choices/test, Inspect choice |
| HLE (solo texto) | 6,30% | 2.158 × 1 | Rúbrica oficial, juez DeepSeek Chat |

Comparación con el modelo base sin editar, mismo suite, muestreo y juez (2026-11-29):

| Benchmark | Qwen3.5-2B (base) | Este modelo | Delta |
|---|---:|---:|---:|
| GPQA Diamond | 39,39% | 58,59% | +19,19 |
| MMLU-Pro | 59,24% | 66,75% | +7,50 |
| GSM8K | 89,73% | 92,42% | +2,69 |
| AIME 2026 | 32,92% | 42,71% | +9,79 |
| IFBench | 24,67% | 27,33% | +2,67 |
| IFStruct | 2,40% | 61,95% | +59,55 |
| LEXam | 42,24% | 42,60% | +0,36 |

Los resultados de HMMT y HLE del base no se completaron, por lo que no hay delta para esas filas. La model card advierte que los números del base se midieron con su propio protocolo, no con el harness del proveedor (Qwen reporta GPQA 51,6 / MMLU-Pro 66,5 / IFBench 41,3 para el base con otro setup de prompt y extracción), por lo que solo el delta intra-tabla es comparable.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 4,5 GB solo para pesos (2.274 millones de parámetros × 2 bytes), más overhead de activaciones y caché KV; con contexto de 73.728 tokens el consumo de caché KV puede ser significativo y no está cuantificado en la información disponible.
- GPU recomendadas: la evaluación se realizó en 4× RTX 5090 con vLLM 0.34.0 en data-parallel 4; una sola RTX 5090 o RTX 4090 debería bastar para inferencia en BF16 con contexto moderado.
- Cabe en GPU de consumo: sí, en tarjetas con 8 GB o más de VRAM en BF16; con cuantización a 8 bits o 4 bits (no publicada en el repo) cabría en GPUs de 4-6 GB.
- Opciones de despliegue: transformers (librería declarada), vLLM (usado en la evaluación); no se confirma soporte de llama.cpp, Ollama ni TGI en la información disponible.
- Latencia y throughput: no disponibles; la model card no reporta métricas de velocidad.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | GPQA Diamond | MMLU-Pro | IFStruct | Licencia | Disponibilidad |
|---|---|---:|---:|---:|---:|---|---|
| Axonry/pr181-qwen3.5-2b | 2.274 M | 73.728 (evaluación) | 58,59% | 66,75% | 61,95% | Apache-2.0 | Hugging Face |
| Qwen/Qwen3.5-2B (base) | 2.274 M | 32.768 (tope en MMLU-Pro) | 39,39% (protocolo propio) | 59,24% (protocolo propio) | 2,40% | Apache-2.0 | Hugging Face |
| Axonry/pr171-qwen3.5-0.8b | no disponible | no disponible | no disponible | no disponible | no disponible | Apache-2.0 (presumible) | Hugging Face |
| Axonry/pr81-qwen3.5-0.8b | no disponible | no disponible | no disponible | no disponible | no disponible | Apache-2.0 (presumible) | Hugging Face |

La comparativa con modelos de otros proveedores del mismo tamaño no está disponible en la información proporcionada. Los dos checkpoints de 0,8B de Axonry se incluyen como alternativas de la misma familia, pero sus métricas no se detallan en la documentación consultada.

## Limitaciones y advertencias

- Con 2B parámetros, el conocimiento de nivel graduado es débil: HLE se queda en 6,30% y HMMT February 2026 en 19,89%.
- La edición especializa el modelo hacia formatos estructurados y opción múltiple; el seguimiento de instrucciones abierto apenas mejora (IFBench +2,67 puntos).
- Las puntuaciones son autoinformadas en una sola ejecución por benchmark y sin verifyToken, por lo que aparecen como resultados de comunidad en el Hub y no están verificadas de forma independiente.
- GPQA y HLE son datasets con acceso restringido; las ejecuciones requirieron aceptar sus términos.
- El juez utilizado en HLE y GSM8K fue DeepSeek Chat en lugar del o3-mini que especifica el protocolo oficial de HLE, porque los modelos de OpenAI, Anthropic y Google estaban bloqueados por región desde el host de evaluación. La verificación determinista de GSM8K concuerda con el juez dentro de 1,4 puntos porcentuales.
- No se reportan sesgos conocidos, riesgos de alucinación específicos ni evaluaciones de seguridad en la información disponible.
- Los idiomas soportados no están documentados; no hay garantía de rendimiento multilingüe.
- La licencia Apache-2.0 permite uso comercial, pero se hereda del modelo base y conviene verificar los términos de Qwen/Qwen3.5-2B.
- El pipeline image-text-to-text sugiere capacidades multimodales no evaluadas; no se debe asumir rendimiento en visión sin validación propia.
- Al ser un checkpoint de competición, su mantenimiento y soporte a largo plazo no están garantizados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Axonry/pr181-qwen3.5-2b
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Licencia del base: https://huggingface.co/Qwen/Qwen3.5-2B/blob/main/LICENSE
- Pull request #181: https://github.com/AxOrganization/WeightSpaceProgramming/pull/181
- Registro de la submission: https://storage.axonry.ai/submissions/0009601111-0009/submission.json
- Tabla de pesos firmados: https://storage.axonry.ai/weights.json
- Campeón de 0,8B (PR #171): https://huggingface.co/Axonry/pr171-qwen3.5-0.8b
- Primer campeón de 0,8B (PR #81): https://huggingface.co/Axonry/pr81-qwen3.5-0.8b
