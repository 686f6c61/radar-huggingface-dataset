# GeorgeCU/Giga-Embeddings-instruct-3B-0826-ft-2.0

## Resumen

Giga-Embeddings-instruct-3B-0826-ft-2.0 es un adaptador LoRA publicado por el usuario GeorgeCU (con correo de contacto del Banco de Rusia, TebelevGA@cbr.ru) sobre el modelo de embeddings ai-sage/Giga-Embeddings-instruct-3B-0826. El adaptador especializa el modelo base en documentos abiertos del Banco de Rusia distribuidos en 22 dominios temáticos (banca, política monetaria, seguridad de la información, prevención del blanqueo de capitales, mercado de valores, seguros, fintech, etc.). El objetivo es mejorar la recuperación semántica, la clasificación y la agrupación de textos regulatorios y financieros en ruso.

El modelo base es un transformer de 3B parámetros orientado a feature-extraction (generación de embeddings), y este adaptador se entrena con LoRA de rango 64 sobre las proyecciones de atención. Se publica como repositorio PEFT de aproximadamente 0,1 GB, con el adaptador en BF16 de 33 030 144 parámetros (66,1 MB). La relevancia actual radica en la existencia de pocos modelos de embeddings abiertos especializados en documentación regulatoria financiera en ruso, un nicho con demanda creciente en banca y cumplimiento normativo.

La ficha se basa únicamente en la información de la model card y los metadatos de Hugging Face; los datos no publicados se marcan como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (modelo base Giga-Embeddings-instruct-3B-0826) con adaptador LoRA sobre q_proj, k_proj, v_proj y o_proj |
| Parametros totales | Modelo base de 3B (no se desglosa en la informacion disponible); adaptador LoRA de 33 030 144 parametros |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (el adaptador se publica en BF16) |
| Idiomas soportados | Ruso (datos de entrenamiento y evaluacion en ruso); no se declaran otros idiomas |
| Licencia | No disponible |
| Formato de pesos | safetensors (adapter_model.safetensors, BF16, PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre el modelo de embeddings ai-sage/Giga-Embeddings-instruct-3B-0826, un transformer encoder de 3B parámetros para feature-extraction. La especialización se realiza mediante LoRA con r=64, alpha=128 y dropout 0,05 sobre las proyecciones q_proj, k_proj, v_proj y o_proj, entrenado en BF16 con la función de pérdida Cached Multiple Negatives Ranking Loss.

El entrenamiento consta de dos etapas. La primera usa una tasa de aprendizaje de 6e-5 con schedule coseno y warmup del 10%, batch por dispositivo 256 y mini-batch 64, durante 1 época y 3693 pasos; el checkpoint se selecciona en el paso 2772 según MRR@10 de validación. La segunda etapa parte de ese checkpoint, con tasa 3e-5, warmup de 20 pasos, batch 256 y mini-batch 32, durante 800 pasos (aproximadamente 0,166 épocas); el mejor checkpoint es el paso 300, con MRR@10 de validación de 91,85%. Los datos de entrenamiento para recuperación son pares pregunta-respuesta construidos a partir de documentos del Banco de Rusia en 22 dominios, y para clasificación y agrupación se usan 6112/774/695 muestras de train/validación/test con etiquetas temáticas. Se mezclaron datos de lenguaje general para preservar el rendimiento en tareas no financieras.

## Capacidades

- Generación de embeddings para recuperación semántica (retrieval) de documentos regulatorios y financieros en ruso.
- Clasificación de textos por temática financiera en 22 dominios (banca, política monetaria, seguros, fintech, AML, etc.).
- Agrupación (clustering) de documentos y respuestas por tema.
- Evaluación de similitud semántica de textos (STS).
- Búsqueda pregunta-respuesta sobre corpus documentales del Banco de Rusia.
- Capacidades de lenguaje general preservadas parcialmente mediante la mezcla de datos no financieros.
- No se declara soporte de tool calling, agentes, visión, audio ni modo de razonamiento explícito.

## Casos de uso

- Búsqueda interna en bases normativas: indexar documentos regulatorios del Banco de Rusia y recuperar los fragmentos relevantes ante consultas de empleados, usando los embeddings del adaptador para mejorar el recall en terminología financiera específica.
- Cumplimiento normativo (AML/CFT): clasificar comunicaciones y expedientes según los dominios de prevención de blanqueo y control de divisas, aprovechando las etiquetas temáticas usadas en el entrenamiento.
- Atención al cliente en banca: construir un sistema de preguntas frecuentes que recupere respuestas oficiales de documentación regulatoria mediante similitud semántica.
- Análisis de reputación empresarial y gobierno corporativo: agrupar y clasificar notas y expedientes de emisores según los dominios de gobierno corporativo e información de emisores.
- Investigación económica: agrupar publicaciones y documentos de política monetaria para exploración temática y detección de subtemas.
- Gestión documental de seguros y fondos de pensiones: clasificar contratos y comunicaciones en las categorías regulatorias correspondientes para su archivado y enrutamiento.
- Deduplicación y similitud de textos legales: detectar documentos o cláusulas duplicadas o muy similares en corpus jurídicos en ruso mediante embeddings.

## Benchmarks y rendimiento

La model card incluye gráficos comparativos (no tabulados) de la versión base frente al LoRA en MRR@10 por dominio, ARI y V-measure para agrupación, y weighted F1 para clasificación con regresión logística y kNN, además de la comparativa en el benchmark ruso MTEB v1.1. El único valor numérico explícito es el MRR@10 de validación de 91,85% en el mejor checkpoint (paso 300 de la segunda etapa). No se publican tablas con cifras de MMLU, HumanEval, GSM8K ni resultados desglosados de MTEB en el texto disponible.

| Metrica | Valor |
|---|---|
| MRR@10 validacion (mejor checkpoint, etapa II paso 300) | 91,85% |
| MRR@10 por dominio (22 dominios) | Solo disponible en grafico, sin cifras |
| ARI / V-measure (clustering) | Solo disponible en grafico, sin cifras |
| Weighted F1 (clasificacion, LR y kNN) | Solo disponible en grafico, sin cifras |
| MTEB ruso v1.1 | Solo disponible en grafico, sin cifras |

## Requisitos de hardware

- El adaptador LoRA ocupa 66,1 MB en BF16 y se carga junto al modelo base de 3B parámetros.
- VRAM estimada para inferencia del modelo base: aproximadamente 6-7 GB en BF16; alrededor de 3-4 GB en cuantización de 8 bits y 2-3 GB en 4 bits (estimaciones orientativas, no publicadas por el autor).
- GPU recomendadas: A100, H100 o L40S para despliegues de alto throughput; RTX 4090, RTX 3090 o RTX A6000 para entornos de desarrollo y producción de volumen moderado.
- Cabe en GPUs de consumo con al menos 8 GB de VRAM en BF16 y en GPUs con 4-6 GB usando cuantización.
- Opciones de despliegue: PEFT junto con transformers, vLLM (soporte de adaptadores LoRA), TGI, o exportación a GGUF para llama.cpp/Ollama (no confirmado por el autor).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Especializacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Giga-Embeddings-instruct-3B-0826-ft-2.0 | 3B + LoRA | No disponible | Documentos regulatorios del Banco de Rusia (22 dominios) | No disponible | Hugging Face (PEFT) |
| ai-sage/Giga-Embeddings-instruct-3B-0826 (base) | 3B | No disponible | Embeddings generales e instrucciones | No disponible | Hugging Face |
| Modelos de embeddings rusos de proposito general (p. ej. variantes de la familia ruMTEB) | Variable | Variable | Lenguaje general en ruso | Variable | Hugging Face |

No se dispone de datos de benchmarks comparativos con alternativas en la informacion proporcionada.

## Limitaciones y advertencias

- Especializacion muy centrada en documentacion del Banco de Rusia; el rendimiento fuera de ese dominio puede degradarse, aunque se mezclaron datos generales para mitigarlo.
- Entrenado principalmente en ruso; no se declara soporte de otros idiomas.
- Riesgo de alucinacion y de falsos positivos en recuperacion cuando las consultas se alejan de la terminologia regulatoria del corpus.
- Posibles sesgos derivados de la distribucion tematica de los documentos del Banco de Rusia (22 dominios con solapamiento desigual).
- Licencia no especificada: es necesario contactar con el autor antes de un uso comercial.
- El modelo es un adaptador LoRA; requiere cargar el modelo base ai-sage/Giga-Embeddings-instruct-3B-0826 y su licencia y condiciones.
- No se documentan la longitud de contexto ni los formatos de cuantizacion soportados.
- Los resultados de benchmarks se presentan solo como graficos, sin cifras verificables en el texto.

## Enlaces

- Hugging Face: https://huggingface.co/GeorgeCU/Giga-Embeddings-instruct-3B-0826-ft-2.0
- Modelo base: https://huggingface.co/ai-sage/Giga-Embeddings-instruct-3B-0826
- Banco de Rusia: https://www.cbr.ru/
- Contacto del autor: TebelevGA@cbr.ru
