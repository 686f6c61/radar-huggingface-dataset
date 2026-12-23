# HLDKNotFound/SMART-Med-Qwen3VL4B-TokAlign-10GB-V2-Full-initialized

## Resumen

SMART-Med-Qwen3VL4B-TokAlign-10GB-V2-Full-initialized es un checkpoint de investigación publicado por el usuario HLDKNotFound en Hugging Face, derivado mediante ajuste fino de Qwen/Qwen3-VL-4B-Instruct. Se trata de un experimento de tokenizador orientado al dominio médico: el autor reemplaza el vocabulario original por uno más compacto con embeddings y cabeza de salida atados y mapeados, y aplica una fase posterior de recuperación progresiva con LoRA. El pipeline declarado es image-text-to-text, por lo que el modelo mantiene la capacidad multimodal de su base (comprensión de imagen y texto combinados).

El modelo tiene 4.171.816.448 parámetros según los metadatos del Hub y un tamaño de repositorio de 8,3 GB, coherente con pesos en safetensors en precisión de 16 bits. No se trata de un modelo validado clínicamente: el propio autor lo etiqueta como checkpoint de investigación. Su interés actual reside en documentar un método de adaptación de vocabulario para modelos médicos multimodales y en servir como referencia reproducible para experimentos de compresión de tokenizador en el ámbito sanitario.

La licencia declarada es Apache 2.0, heredada del modelo base, y el formato de pesos es safetensors con librería transformers. No se han publicado resultados de evaluación en la información disponible, y el autor remite a los manifiestos de ejecución para la procedencia de datos y las métricas medidas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (familia Qwen3-VL, vision-language) |
| Parametros totales | 4.171.816.448 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors, presumiblemente bf16/fp16) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |
| Modelo base | Qwen/Qwen3-VL-4B-Instruct |
| Pipeline | image-text-to-text |
| Libreria | transformers |
| Tamano del repositorio | 8,3 GB |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3-VL-4B-Instruct, un transformer multimodal de la familia Qwen3-VL con capacidad de procesar entradas de imagen y texto y generar texto. Sobre esa base, el experimento aplica una sustitución de vocabulario por uno más compacto, con embeddings de entrada y cabeza de salida atados y mapeados al nuevo vocabulario. El autor indica que el checkpoint se encuentra en el estado "before recovery", es decir, antes de la fase de recuperación completa.

El método de referencia citado es el trabajo publicado en ACL 2025 (aclanthology.org/2025.acl-long.207/), que emplea anclas relativas basadas en GloVe y recuperación progresiva mediante LoRA. El autor aclara que no se trata de una reproducción exacta del método. En cuanto a datos, el ajuste sobre PMC-VQA utiliza únicamente train_2.csv; el ajuste fino sobre PathVQA, VQA-RAD y SLAKE queda para una fase posterior. Los manifiestos de ejecución del dataset asociado contienen la procedencia de datos, exclusiones y resultados de evaluación medidos. No se dispone de información sobre el número de tokens de entrenamiento, la composición completa del dataset ni si se aplicó RLHF o DPO.

## Capacidades

- Generación de texto condicionada por imagen (image-text-to-text) y por texto.
- Comprensión de imágenes médicas en el dominio de los datasets utilizados (PMC-VQA en esta fase).
- Respuestas conversacionales, según la etiqueta "conversational" del modelo.
- Capacidad de seguir el chat template incluido en el repositorio.
- Uso con AutoProcessor y Qwen3VLForConditionalGeneration.
- Capacidades de tool calling, agentes, razonamiento multi-paso o modo de pensamiento: no disponibles en la información proporcionada.
- Capacidades multilingües: no disponibles.

## Casos de uso

- Investigación sobre compresión de tokenizadores: el checkpoint permite reproducir y analizar el efecto de sustituir el vocabulario de un modelo multimodal de 4B por uno más compacto, comparando el comportamiento antes y después de la recuperación con LoRA.
- Experimentos de adaptación al dominio médico con PMC-VQA: sirve como punto de partida para ajustar un modelo visión-lenguaje sobre preguntas y respuestas de artículos científicos biomédicos, usando el split train_2.csv documentado por el autor.
- Evaluación de métodos de alineación de embeddings: al incluir embeddings y cabeza atados y mapeados, es útil para estudiar técnicas de anclaje tipo GloVe y su impacto en la calidad del modelo resultante.
- Base para fases posteriores de ajuste en PathVQA, VQA-RAD y SLAKE: el autor indica que estos datasets se abordarán en una fase posterior, por lo que el checkpoint actúa como punto intermedio documentado.
- Reproducibilidad de pipelines de entrenamiento: los manifiestos de ejecución asociados permiten auditar procedencia de datos y exclusiones, útil en proyectos de investigación que requieren trazabilidad.
- Prototipado de asistentes clínicos experimentales: únicamente en entornos de investigación y sin uso clínico, para explorar interacciones imagen-texto en dominios biomédicos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El autor remite a los manifiestos de ejecución del dataset asociado para consultar las métricas medidas.

## Requisitos de hardware

- VRAM estimada para inferencia: con 4.171.816.448 parámetros, en bf16/fp16 se requieren aproximadamente 8,3 GB solo para pesos, más overhead de activaciones y procesador de imagen; en cuantización de 8 bits rondaría 4,2 GB y en 4 bits unos 2,1 GB (estimaciones basadas en el número de parámetros, no en mediciones publicadas).
- GPU recomendadas: no disponibles en la información proporcionada; por tamaño, cabría en GPUs de 24 GB como RTX 4090 en bf16 con margen ajustado, y en GPUs de datacenter como A100 o H100 sin problema.
- Cabe en consumer GPU: sí, previsiblemente en RTX 4090 (24 GB) en bf16 y en GPUs de 16 GB con cuantización; no se han publicado mediciones concretas.
- Opciones de despliegue: transformers con AutoProcessor y Qwen3VLForConditionalGeneration; el tag endpoints_compatible sugiere compatibilidad con Inference Endpoints. No se documentan soportes para vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| SMART-Med-Qwen3VL4B-TokAlign-10GB-V2-Full-initialized | 4,17B | no disponible | Apache 2.0 | Checkpoint de investigación con tokenizador compacto, sin benchmarks publicados |
| Qwen/Qwen3-VL-4B-Instruct | 4B (aprox.) | no disponible | Apache 2.0 | Modelo base original, con vocabulario estándar y capacidades instruccionales |
| Otros modelos médicos multimodales de ~4B | no disponible | no disponible | no disponible | No se dispone de datos comparables en la información proporcionada |

## Limitaciones y advertencias

- Checkpoint de investigación: el autor lo declara explícitamente como no validado clínicamente; no debe usarse en entornos clínicos ni en decisiones sanitarias.
- Estado "before recovery": el modelo se publica antes de la fase completa de recuperación, por lo que su rendimiento puede ser inferior al de un ajuste terminado.
- Sin benchmarks publicados: no hay métricas verificables de precisión, lo que impide evaluar su calidad frente al modelo base.
- Sesgos conocidos: no disponibles; al derivar de Qwen3-VL-4B-Instruct hereda los sesgos del modelo base, no documentados aquí.
- Riesgo de alucinación: no evaluado en la información disponible; en dominio médico el riesgo es especialmente relevante.
- Limitaciones de contexto e idioma: no disponibles.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el propio autor restringe el uso a investigación y desaconseja aplicaciones clínicas.
- Procedencia de datos: el ajuste sobre PMC-VQA usa solo train_2.csv y los demás datasets quedan para fases posteriores; conviene consultar los manifiestos para conocer exclusiones.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/HLDKNotFound/SMART-Med-Qwen3VL4B-TokAlign-10GB-V2-Full-initialized
- Dataset de artefactos de ejecución: https://huggingface.co/datasets/HLDKNotFound/smart-med-base-model-tokalign-10gb-balanced-v2-full
- Modelo base: https://huggingface.co/Qwen/Qwen3-VL-4B-Instruct
- Referencia del método (ACL 2025): https://aclanthology.org/2025.acl-long.207/
