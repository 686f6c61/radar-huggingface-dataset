# jasonjimnz/BOE-SHEL-ministral-25-merged-v2

## Resumen
BOE-SHEL-ministral-25-merged-v2 es un modelo de generación de texto en español especializado en temática legal, publicado por el usuario jasonjimnz el 26 de diciembre de 2026. Se trata de un fine-tune de tipo instruct obtenido mediante LoRA sobre el checkpoint merged de la iteración anterior (jasonjimnz/BOE-SHEL-ministral-25-merged-v1), con los adaptadores fusionados en pesos completos safetensors.

Por la nomenclatura de la cadena BOE-SHEL y el tamaño de pesos (8.019.808.256 parámetros), el modelo parte de la familia Ministral de Mistral AI, aunque la model card no especifica el checkpoint exacto de origen ni la arquitectura detallada. El entrenamiento se realizó con datos privados en formato JSONL de mensajes, sin evals publicados y sin detalle sobre el número de ejemplos. Su relevancia es limitada: es una publicación experimental con 0 descargas y 0 likes, licencia MIT y sin documentación técnica exhaustiva.

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (familia Mistral/Ministral; no disponible el detalle exacto) |
| Parametros totales | 8.019.808.256 (~8,02 B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible en la model card |
| Tipos de cuantizacion | no disponible (pesos en safetensors; cuantizaciones GGUF/AWQ no publicadas) |
| Idiomas soportados | Español (tag `es`); soporte multilingüe no detallado |
| Licencia | MIT |
| Formato de pesos | safetensors (transformers) |

## Arquitectura y entrenamiento
El modelo es un fine-tune con LoRA sobre el merge de la iteración v1 de la cadena BOE-SHEL, con fusión posterior mediante `merge_and_unload` de PEFT en CPU para producir safetensors completos. La arquitectura subyacente es la de la familia Ministral de Mistral AI (transformer decoder-only), aunque la model card no documenta configuración de capas, cabezas ni ventana de contexto.

El dataset de entrenamiento es privado y no se publica; se menciona un "sub-dataset generado del tema" almacenado en RustFS. No se especifica el volumen de tokens, la composición del dataset ni si hubo fases de RLHF o DPO. Tampoco consta información sobre innovaciones técnicas adicionales (decodificación especulativa, atención lineal, etc.). El checkpoint LoRA interno se identifica como `ckpt-ministral-25-it2`.

## Capacidades
- Generación de texto conversacional en formato instruct.
- Especialización temática declarada en textos legales en español (tag `legal`), vinculada por nombre a la línea BOE-SHEL.
- Conversación multi-turno (tag `conversational`).
- Compatible con `text-generation-inference` y `endpoints_compatible` según las tags del Hub.
- No consta soporte documentado de tool calling, function calling ni uso como agente.
- No consta modo de razonamiento (thinking mode), visión, audio ni otras modalidades.

## Casos de uso
- Asistentes de consulta sobre normativa española: el modelo puede generar respuestas en español sobre cuestiones legales si el fine-tune se ha orientado correctamente al corpus BOE, aunque no hay evals que lo confirmen.
- Generación de borradores en leguaje administrativo: resúmenes o reescritura de textos de tipo normativo en español, aprovechando el tag `legal`.
- Búsqueda y respuesta aumentada (RAG): uso como generador de respuestas en pipelines que recuperan cláusulas del BOE y pasan el contexto al modelo.
- Prototipos de chat instruct en español: despliegue con la librería `transformers` o TGI dado el soporte declarado en tags.
- Experimentación con cadenas de fine-tuning LoRA: el modelo sirve como ejemplo público de pipeline PEFT + merge sobre modelos de ~8B.
- Evaluación de sesgos y calidad en dominio jurídico español: útil como caso de estudio para análisis comparativo frente a modelos generalistas.
- No se recomienda su uso en producción sin evals previas, dado que la model card no publica resultados.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible. La propia model card indica "sin eval registrado todavía".

## Requisitos de hardware
- VRAM estimada: ~16 GB en FP16/BF16 para los ~8,02 B parametros, sin margen adicional para KV cache. En 8 bits, ~8-9 GB; en 4 bits, ~4-5 GB (estimacion teorica; no publicada por el autor).
- GPU recomendadas: A100 40/80 GB, H100, L40S o RTX 4090 24 GB para BF16; consumer GPU de 12 GB o más con cuantizacion.
- Compatible con GPUs consumer: sí, en cuantizacion 4/8 bits (RTX 3090, 4090, 4080, etc.), aunque no hay cuantizaciones publicadas en el repo.
- Opciones de despliegue: `transformers` (documentado en la model card), `text-generation-inference` (tag `text-generation-inference`), vLLM (mencionado indirectamente en la model card al referirse a la VRAM de vLLM).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares
| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| BOE-SHEL-ministral-25-merged-v2 | ~8,02 B | no disponible | sin evals publicados | MIT | Hugging Face |
| Ministral 8B Instruct (Mistral AI) | ~8 B | 128 K (segun modelo base) | benchmarks publicados por Mistral | Apache 2.0 (para 8B) | Hugging Face |
| Llama 3.1 8B Instruct (Meta) | ~8 B | 128 K | benchmarks publicados | Llama 3.1 Community | Hugging Face |
| Qwen 2.5 7B Instruct | ~7,6 B | 128 K | benchmarks publicados | Apache 2.0 (excepto modelos >3B modificados) | Hugging Face |

Nota: los datos de los modelos alternativos corresponden a sus fichas públicas; el modelo BOE-SHEL no publica evals que permitan comparación cuantitativa, por lo que la comparativa se limita a parámetros, contexto y licencia.

## Limitaciones y advertencias
- Sesgos: no hay auditoría ni documentación de sesgos; el modelo hereda los sesgos del checkpoint base de Ministral y del corpus privado de fine-tune.
- Alucinación: riesgo alto en dominio legal, dado que no hay evals ni control de calidad documentado. Cualquier cita normativa debe verificarse contra el BOE real.
- Contexto: la model card no declara la ventana de contexto; no debe asumirse 128 K sin verificar el `config.json` del checkpoint base.
- Idiomas: especialización declarada en español; no hay evals en catalán, gallego, euskera ni otras lenguas cooficiales.
- Licencia MIT: permite uso comercial, pero el modelo base (Ministral de Mistral AI) tiene sus propias condiciones; el autor no documenta cómo se compatibiliza la cadena de licencias.
- Estado experimental: 0 descargas, 0 likes, sin evals, sin dataset público, sin documentación de hiperparámetros. No apto para producción sin validación propia.
- Tamaño del repo: 16,1 GB, lo que sugiere pesos en FP32 o FP16 sin cuantizaciones alternativas.
- No se han publicado instrucciones de inferencia ni plantilla de prompt; la plantilla del modelo base debe respetarse.

## Enlaces
- Hugging Face: https://huggingface.co/jasonjimnz/BOE-SHEL-ministral-25-merged-v2
- Modelo base (v1): https://huggingface.co/jasonjimnz/BOE-SHEL-ministral-25-merged-v1
- No se han encontrado papers, blogs, repositorios ni demos adicionales en la información proporcionada.
