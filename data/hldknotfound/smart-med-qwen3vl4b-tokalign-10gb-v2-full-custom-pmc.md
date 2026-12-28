# HLDKNotFound/SMART-Med-Qwen3VL4B-TokAlign-10GB-V2-Full-custom-pmc

## Resumen

SMART-Med-Qwen3VL4B-TokAlign-10GB-V2-Full-custom-pmc es un checkpoint de investigación derivado de Qwen/Qwen3-VL-4B-Instruct, publicado por el usuario HLDKNotFound en Hugging Face. Se trata de un ajuste fino orientado a la alineación de tokenizer (TokAlign) sobre un modelo multimodal de tipo image-text-to-text, con aproximadamente 4.170 millones de parámetros y pesos completos fusionados (full merged weights) en formato safetensors de 8,3 GB.

El modelo forma parte de una experimentación denominada SMART-Med en su etapa 8 (training), con pesos completos destinados a ajuste fino posterior. El autor lo describe explícitamente como un checkpoint de investigación, no como un sistema clínico validado. La metodología de referencia es un artículo de ACL 2025 sobre alineación de tokenizers, aplicando anclas relativas GloVe y recuperación progresiva con LoRA, aunque no como reproducción exacta.

Su relevancia es limitada y acotada al ámbito de investigación: se publica con 0 descargas y 0 likes, sin resultados de benchmarks reportados, y su interés principal reside en servir como base para experimentos de alineación de tokenizer y ajuste fino posterior en el dominio médico-visual (PMC-VQA, PathVQA, VQA-RAD, SLAKE).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | qwen3_vl (modelo multimodal image-text-to-text) |
| Parametros totales | 4.171.816.448 (~4,17 mil millones) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; el repo ocupa 8,3 GB) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

Datos adicionales del Hub: librería transformers, pipeline image-text-to-text, base model Qwen/Qwen3-VL-4B-Instruct, tags de fine-tune sobre el base model, endpoints_compatible y región us.

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3-VL-4B-Instruct, un modelo multimodal de tipo vision-language con arquitectura qwen3_vl, y le aplica un proceso de alineación de tokenizer (TokAlign) seguido de ajuste. La referencia metodológica indicada es el artículo de ACL 2025 (aclanthology.org/2025.acl-long.207/), que emplea anclas relativas GloVe junto con recuperación progresiva mediante LoRA, aunque el autor aclara que no se trata de una reproducción exacta del método.

En cuanto a datos de entrenamiento, la model card indica que el ajuste en PMC-VQA utiliza únicamente train_2.csv, y que el ajuste posterior en PathVQA, VQA-RAD y SLAKE queda para una fase posterior. No se especifican el número total de tokens de entrenamiento, la composición completa del dataset, ni si hubo etapas de RLHF o DPO. Los artefactos del run (manifiestos de datos, exclusiones y resultados de evaluación medidos) se enlazan en el dataset HLDKNotFound/smart-med-base-model-tokalign-10gb-balanced-v2-full. Esta es la etapa 8 (training) y se publican los pesos completos fusionados para ajuste fino posterior.

## Capacidades

- Generación de texto y respuesta visual condicionada a imagen (pipeline image-text-to-text), heredada del modelo base Qwen3-VL-4B-Instruct.
- Procesamiento de entradas imagen + texto, con soporte de chat template e image processor incluidos en el repositorio.
- Carga mediante AutoProcessor y Qwen3VLForConditionalGeneration.
- Capacidades de razonamiento y codificación heredadas del base model, aunque no verificadas en esta card.
- Dominio de ajuste orientado a pregunta-respuesta visual médica (PMC-VQA en esta fase).
- No se documentan en la información disponible capacidades de tool calling, agentes, thinking mode, audio ni multilingüismo específico para este checkpoint.

## Casos de uso

- Investigación en alineación de tokenizers: el modelo sirve como caso de estudio para reproducir o comparar variantes de TokAlign con anclas GloVe y recuperación LoRA sobre un modelo multimodal base.
- Experimentación en VQA médica: permite evaluar el efecto del ajuste sobre PMC-VQA usando train_2.csv, antes de extenderlo a PathVQA, VQA-RAD y SLAKE (fases posteriores previstas).
- Base para ajuste fino posterior: los pesos fusionados permiten partir de un checkpoint ya alineado para nuevas tareas de razonamiento visual.
- Benchmarking de pipelines de imagen+texto: útil para comparar el comportamiento de AutoProcessor/Qwen3VLForConditionalGeneration frente al modelo base en tareas de pregunta-respuesta sobre imágenes.
- Estudio de degradación por ajuste: permite analizar si el proceso TokAlign degrada capacidades generales del base model al especializarlo.
- Reproducción de experimentos: los manifiestos del dataset de run permiten auditar procedencia de datos, exclusiones y métricas registradas por el autor.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El autor remite a los manifiestos del run para consultar los resultados de evaluación medidos, pero no se incluyen cifras en la model card ni en los metadatos del Hub.

## Requisitos de hardware

- VRAM estimada para inferencia en precisión de los pesos publicados (repo de 8,3 GB): alrededor de 9-10 GB para cargar los pesos completos, más memoria adicional para el processor de imagen y buffers de activación.
- Cuantización: no se ofrecen versiones cuantizadas en el repositorio; habría que generarlas a partir de los safetensors.
- GPU recomendadas: una GPU consumer con 16 GB o más (por ejemplo RTX 4080/4090) puede ser suficiente en precisión reducida; GPUs de datacenter tipo A100/H100 para ajuste fino y mayor throughput.
- No se proporcionan datos de latencia ni throughput.
- Opciones de despliegue: la librería soportada es transformers; no se detalla compatibilidad con vLLM, llama.cpp, Ollama ni TGI.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SMART-Med-Qwen3VL4B-TokAlign-10GB-V2-Full-custom-pmc | ~4,17 B | no disponible | no disponible | apache-2.0 | Hugging Face (0 descargas) |
| Qwen/Qwen3-VL-4B-Instruct (base) | no disponible en esta ficha | no disponible | no disponible en esta ficha | no disponible en esta ficha | Hugging Face |
| Alternativas de la misma categoría (VLM ~4B) | no disponible | no disponible | no disponible | no disponible | no disponible |

El único comparable directo identificado en la información disponible es el modelo base Qwen/Qwen3-VL-4B-Instruct; no hay datos de benchmarks ni de contexto que permitan una comparación cuantitativa.

## Limitaciones y advertencias

- Checkpoint de investigación: el propio autor advierte que no es un sistema clínico validado y no debe usarse en entornos clínicos reales.
- Riesgo de alucinación: inherente a los modelos de lenguaje y multimodal; no se reporta mitigación específica.
- Cobertura de datos limitada: el ajuste PMC-VQA usa solo train_2.csv, por lo que la generalización a otras distribuciones no está establecida.
- Sin evaluación publicada: no hay métricas de benchmarks en la información disponible; cualquier uso en producción carece de validación reproducible.
- Idiomas no declarados: los metadatos no indican idiomas soportados.
- Contexto no disponible: se desconoce la longitud máxima de contexto efectiva tras el ajuste.
- Reproducibilidad: no se detalla el número de tokens ni la composición completa del dataset de entrenamiento; los detalles quedan en los manifiestos externos del dataset.
- Licencia: aunque es apache-2.0, las condiciones aplicables al modelo base deben verificarse por separado.
- Actividad nula en el Hub (0 descargas, 0 likes): no hay evidencia de uso ni de revisión por terceros.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/HLDKNotFound/SMART-Med-Qwen3VL4B-TokAlign-10GB-V2-Full-custom-pmc
- Dataset de artefactos del run: https://huggingface.co/datasets/HLDKNotFound/smart-med-base-model-tokalign-10gb-balanced-v2-full
- Modelo base: https://huggingface.co/Qwen/Qwen3-VL-4B-Instruct
- Referencia metodológica (ACL 2025): https://aclanthology.org/2025.acl-long.207/
