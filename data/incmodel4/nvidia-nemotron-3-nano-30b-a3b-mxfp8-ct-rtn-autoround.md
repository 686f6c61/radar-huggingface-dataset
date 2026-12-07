# INCModel4/NVIDIA-Nemotron-3-Nano-30B-A3B-MXFP8-CT-RTN-AutoRound

## Resumen

NVIDIA-Nemotron-3-Nano-30B-A3B-MXFP8-CT-RTN-AutoRound es una versión cuantizada del modelo nvidia/NVIDIA-Nemotron-3-Nano-30B-A3B-BF16, publicada por el usuario INCModel4 y generada con la herramienta intel/auto-round mediante cuantización MXFP8 (W8A8, group_size 32) con el algoritmo RTN (round-to-nearest). El modelo base es un transformer híbrido de NVIDIA (arquitectura nemotron_h) de 31.577.940.288 parámetros totales, con un diseño tipo MoE (30B-A3B sugiere 30 mil millones de parámetros totales y aproximadamente 3 mil millones activos por token), orientado a generación de texto conversacional.

El objetivo de esta publicación es ofrecer una variante de pesos reducidos (33,6 GB en el repositorio) que mantenga prácticamente intacta la calidad del modelo original, algo que la model card respalda con una recuperación media del 100,07 % en la batería de benchmarks evaluada. Está pensada para despliegues con vLLM 0.31.0 y backend MoE "humming" en dtype bfloat16, y resulta relevante para equipos que quieran servir el modelo con menor huella de memoria sin reentrenar ni recalibrar.

La ficha se centra en los datos verificables de la model card y de los metadatos de Hugging Face. Cualquier especificación no documentada (número de tokens de entrenamiento, composición del dataset, ventana de contexto exacta) se marca explícitamente como no disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido (nemotron_h) con componentes MoE y proyecciones Mamba |
| Parametros totales | 31.577.940.288 |
| Parametros activos | no disponible (la nomenclatura 30B-A3B sugiere ~3B activos, no confirmado en la model card) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | MXFP8 (W8A8, group_size 32) con RTN; capas seleccionadas en BF16 |
| Idiomas soportados | en, es, fr, de, ja, it |
| Licencia | nvidia-nemotron-open-model-license (other) |
| Formato de pesos | safetensors con compressed-tensors; librería transformers |

## Arquitectura y entrenamiento

El modelo base emplea la arquitectura nemotron_h, un diseño híbrido que combina atención con proyecciones de tipo Mamba (mezcladores con conv1d e in_proj/out_proj en capas concretas) y capas de mezcla de expertos (MoE). La cuantización de esta variante afecta a los expertos enrutados, los expertos compartidos y proyecciones Mamba seleccionadas, mientras que se mantienen en BF16 la atención, el router/gate, los embeddings, el lm_head y determinadas proyecciones Mamba (capas 4, 11, 18, 25, 32 y 41). Esta decisión de ignorar capas sensibles busca preservar la calidad en los puntos críticos del modelo.

El proceso de cuantización se realizó con auto-round en modo RTN (iters 0, sin optimización por descenso de gradiente), con seqlen 2048, batch_size 1 y 128 muestras de calibración, en formato llm_compressor. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si el modelo base recibió RLHF/DPO; la model card no detalla estos aspectos. La innovación técnica destacable es la preservación selectiva de capas en BF16 y la compatibilidad con el backend MoE "humming" de vLLM.

## Capacidades

- Generación de texto conversacional multi-turno (pipeline text-generation).
- Razonamiento y respuesta a preguntas de conocimiento general (evaluado en MMLU).
- Razonamiento matemático y resolución de problemas aritméticos (evaluado en GSM8K).
- Comprensión de sentido común y completado de frases (PIQA, HellaSwag).
- Soporte multilingüe en inglés, español, francés, alemán, japonés e italiano.
- Compatibilidad con endpoints (tag endpoints_compatible) para despliegue como servicio.
- No se documenta soporte de tool calling, function calling, agentes, visión ni audio en la información disponible.

## Casos de uso

- Asistente conversacional multilingüe: el modelo cubre seis idiomas (en, es, fr, de, ja, it) y puede gestionar diálogos multi-turno en atención al cliente o soporte interno, con la ventaja de una huella de memoria reducida frente al BF16.
- Servicio de generación de texto en producción con vLLM: al desplegarse con vLLM 0.31.0 y el backend MoE "humming", permite servir el modelo en infraestructura con menos VRAM que la versión BF16, manteniendo una recuperación de calidad superior al 99 % en MMLU y GSM8K.
- Razonamiento matemático asistido: con un 94,62 en GSM8K, es adecuado para tutores o asistentes que resuelvan problemas aritméticos paso a paso en entornos educativos.
- Clasificación y respuesta a preguntas de conocimiento general: su rendimiento en MMLU (71,00) lo hace útil para sistemas de FAQ, extracción de respuestas y resúmenes en dominios generales.
- Evaluación comparativa de técnicas de cuantización: investigadores pueden usar esta variante MXFP8 como referencia para medir la degradación de calidad frente al BF16 en sus propios pipelines.
- Despliegue en entornos con restricciones de memoria: al reducir el repositorio a 33,6 GB y cuantizar los expertos, encaja en nodos con GPUs de menor capacidad que las necesarias para el modelo original, siempre que se respete la configuración de vLLM indicada.

## Benchmarks y rendimiento

| Benchmark | BF16 | MXFP8 | Recuperación |
|---|---:|---:|---:|
| PIQA | 80,52 | 81,18 | 100,81 % |
| HellaSwag | 59,82 | 59,83 | 100,02 % |
| MMLU | 71,21 | 71,00 | 99,70 % |
| GSM8K | 94,84 | 94,62 | 99,76 % |
| Media | 76,60 | 76,66 | 100,07 % |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el repositorio ocupa 33,6 GB, por lo que se requiere al menos esa cantidad de memoria para cargar los pesos, más overhead de activaciones y caché KV.
- GPU recomendadas: no especificadas en la model card; por tamaño, se orienta a GPUs de数据中心 como A100 o H100, aunque no se confirma.
- ¿Cabe en GPU consumer? No confirmado; con 33,6 GB de pesos, quedaría fuera de GPUs de 24 GB (RTX 4090) salvo técnicas adicionales no documentadas.
- Opciones de despliegue: vLLM 0.31.0 con `--moe-backend humming --dtype bfloat16`; no se documentan llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| NVIDIA-Nemotron-3-Nano-30B-A3B-MXFP8 (este) | 31,58B | no disponible | nvidia-nemotron-open-model-license | Hugging Face |
| nvidia/NVIDIA-Nemotron-3-Nano-30B-A3B-BF16 | 31,58B | no disponible | nvidia-nemotron-open-model-license | Hugging Face |
| Otras variantes cuantizadas del mismo base | no disponible | no disponible | según autor | no disponible |

No se dispone de datos de benchmarks de modelos alternativos en la información proporcionada para una comparación cuantitativa adicional.

## Limitaciones y advertencias

- El modelo puede producir salidas factualmente incorrectas; no debe usarse como fuente de verdad sin verificación.
- Riesgo de generar contenido obsceno, sesgado u ofensivo debido a los datos de preentrenamiento y fine-tuning; se recomienda realizar pruebas de seguridad antes de desplegar.
- La licencia nvidia-nemotron-open-model-license no constituye asesoramiento legal; es necesario consultar a un abogado antes de un uso comercial.
- La cuantización MXFP8 puede introducir degradaciones no capturadas por los benchmarks reportados (PIQA, HellaSwag, MMLU, GSM8K); conviene evaluar en el dominio concreto de uso.
- No se documentan la longitud de contexto, el soporte de tool calling ni capacidades multimodales, lo que limita su uso en escenarios que requieran estas funciones.
- El repositorio tiene pocas descargas (53) y ningún like, lo que sugiere una validación comunitaria limitada.

## Enlaces

- Hugging Face: https://huggingface.co/INCModel4/NVIDIA-Nemotron-3-Nano-30B-A3B-MXFP8-CT-RTN-AutoRound
- Modelo base: https://huggingface.co/nvidia/NVIDIA-Nemotron-3-Nano-30B-A3B-BF16
- AutoRound (GitHub): https://github.com/intel/auto-round
- Intel Neural Compressor: https://github.com/intel/neural-compressor
- Paper AutoRound: https://arxiv.org/abs/2309.05516
- Licencia: https://www.nvidia.com/en-us/agreements/enterprise-software/nvidia-nemotron-open-model-license/
