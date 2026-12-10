# arthrod/gliner-ettin-68m-ptbr-pii-full-3x-v1

## Resumen

`gliner-ettin-68m-ptbr-pii-full-3x-v1` es un modelo de reconocimiento de entidades nombradas (NER) especializado en detección de información personal identificable (PII) en portugués de Brasil, desarrollado por el usuario arthrod y publicado en Hugging Face. Se trata de un fine-tune del encoder `jhu-clsp/ettin-encoder-68m` (aproximadamente 68 millones de parámetros) bajo el framework GLiNER, que permite detectar entidades definidas en tiempo de inferencia mediante etiquetas en lenguaje natural, sin necesidad de reentrenar el modelo para cada esquema de etiquetas.

El modelo aborda un problema concreto: la detección de datos sensibles según la LGPD (Lei Geral de Proteção de Dados brasileña), incluyendo CPF, RG, PIS, nombres, direcciones y descripciones sensibles. Forma parte de un barrido de modelos GLiNER entrenados con la misma receta de pérdida en una GPU MI300X, variando el encoder, el subconjunto de entrenamiento y el presupuesto de pasos. Según la model card, este es el mejor modelo de la familia ettin, con un F1 estricto de 0,7076 y F1 parcial de 0,7979 sobre la fuente de holdout PT-BR en el paso 41.400.

La relevancia actual radica en la creciente necesidad de herramientas de anonimización y cumplimiento normativo en portugués brasileño, un idioma con menos recursos que el inglés en el ecosistema NER. El modelo se distribuye con licencia Apache 2.0, lo que facilita su uso comercial, y su tamaño reducido (68M parámetros) lo hace desplegable en hardware modesto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | GLiNER sobre encoder transformer Ettin (jhu-clsp/ettin-encoder-68m) |
| Parametros totales | ~68M (encoder base) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos en pytorch_model.bin; no se mencionan GGUF ni otras) |
| Idiomas soportados | Portugues (Brasil) e ingles |
| Licencia | Apache 2.0 |
| Formato de pesos | PyTorch (pytorch_model.bin), tokenizer.json, tokenizer_config.json, gliner_config.json |

## Arquitectura y entrenamiento

El modelo se basa en GLiNER (Generalist Language Model for Named Entity Recognition), una arquitectura que combina un encoder transformer con un mecanismo de emparejamiento de etiquetas a nivel de token. A diferencia del NER clásico con clases fijas, GLiNER permite especificar las etiquetas de entidad en el momento de la inferencia como texto libre, lo que lo convierte en un detector zero-shot flexible. El encoder subyacente es `jhu-clsp/ettin-encoder-68m`, un transformer de ~68M parámetros.

El entrenamiento se realizó sobre un conjunto de aproximadamente 984.000 muestras (`data/splits/train.jsonl`), ensamblado a partir de fuentes de PII y spam, con un holdout separado antes de construir el split de entrenamiento para evitar fuga de datos. Se usaron 5.000 filas para validación (eval loss) y 5.000 para selección de modelo (holdout proporcional entre 11 fuentes). El run alcanzó 69.000 pasos, aunque solo se subieron checkpoints hasta el paso 58.650; el checkpoint liberado y recomendado es el 41.400. La receta de pérdida es la misma que en el resto de la familia, entrenada en una GPU MI300X. No se menciona en la información disponible el uso de RLHF o DPO.

## Capacidades

- Detección de PII en portugués brasileño: CPF, RG, PIS, nombres, apellidos, direcciones (calle, número, barrio, ciudad, estado, código postal), fecha de nacimiento, teléfono, correo electrónico y tarjeta de crédito.
- NER zero-shot mediante etiquetas en lenguaje natural especificadas en inferencia (framework GLiNER).
- Clasificación a nivel de token (token-classification) con puntuaciones de confianza por entidad.
- Soporte de etiquetas sensibles según LGPD (descripciones de datos personales).
- Generalización cross-source: evaluado en corpus de PII en inglés/multilingüe y spam.
- Capacidad multilingüe limitada a portugués e inglés según la model card.
- No se mencionan capacidades de tool calling, agentes, visión, audio ni modo de razonamiento explícito.

## Casos de uso

- Anonimización de documentos para cumplimiento de la LGPD: el modelo detecta CPF, RG, PIS y direcciones en textos brasileños, permitiendo enmascarar datos personales antes de almacenarlos o compartirlos.
- Redacción automática de PII en logs y bases de datos: integrado en pipelines de ingesta, puede etiquetar y sustituir entidades sensibles en tiempo real gracias a su tamaño reducido.
- Moderación y filtrado de spam/phishing: la model card indica evaluación sobre corpus de spam y texto sin PII, lo que permite usarlo para distinguir comunicaciones legítimas de intentos de recolección de datos.
- Preprocesamiento para entrenamiento de modelos: limpieza de datasets que contienen datos personales antes de usarlos en fine-tuning, reduciendo riesgo legal.
- Enriquecimiento de sistemas de atención al cliente: extracción de nombres, teléfonos y direcciones de conversaciones multi-turno para enrutamiento o CRM.
- Auditoría de privacidad en corpus: análisis por lotes de grandes volúmenes de texto en portugués para identificar exposición de PII y generar informes de cumplimiento.
- Detección de entidades configurables en dominios específicos: al permitir etiquetas en lenguaje natural, se puede adaptar a esquemas propios (por ejemplo, "número de contrato" o "identificador fiscal") sin reentrenar.

## Benchmarks y rendimiento

Según la model card, en el holdout PT-BR en el paso 41.400:

| Metrica | Valor |
|---|---|
| F1 estricto (strict) | 0,7076 |
| F1 parcial (partial) | 0,7979 |

La model card indica que el modelo `gliner-mmbert-small-ptbr-pii-full-3x-v1` es más fuerte en todas las fuentes de holdout bajo el mismo protocolo. No se proporcionan en la información disponible resultados de MMLU, HumanEval, GSM8K ni comparativas numéricas detalladas frente a otros modelos en esta ficha.

## Requisitos de hardware

- VRAM estimada para inferencia: al tratarse de un modelo de ~68M parámetros, los pesos en FP32 ocupan aproximadamente 270 MB; en FP16, unos 136 MB. La VRAM total dependerá del framework GLiNER y del tamaño de lote.
- GPU recomendadas: cualquier GPU consumer moderna es suficiente; no se requiere A100 ni H100. Una RTX 3060, RTX 4090 o incluso CPU son viables.
- Cabe en GPU consumer: sí, en prácticamente cualquier GPU con al menos 1-2 GB de VRAM libre.
- Opciones de despliegue: la librería oficial es `gliner==0.2.25` (versión con la que fue entrenado). No se mencionan integraciones con vLLM, llama.cpp, Ollama ni TGI en la información disponible.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | F1 PT-BR (estricto) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| gliner-ettin-68m-ptbr-pii-full-3x-v1 (este) | ~68M | No disponible | 0,7076 | Apache 2.0 | Hugging Face |
| gliner-ettin-32m-ptbr-pii-full-3x-v1 | ~32M | No disponible | No disponible | Apache 2.0 | Hugging Face |
| gliner-mmbert-small-ptbr-pii-full-3x-v1 | No disponible | No disponible | Superior a este según model card | Apache 2.0 | Hugging Face |
| gliner-opf-ptbr-pii-v1 (Privacy Filter) | No disponible | No disponible | Mejor F1 parcial en val in-distribution y menos falsos positivos en texto sin PII | Apache 2.0 | Hugging Face |

La model card indica que el modelo mmBERT-small es el más fuerte de la familia GLiNER, mientras que el fine-tune del OpenAI Privacy Filter obtiene el mejor F1 parcial en validación in-distribution y el menor número de falsos positivos en texto sin PII.

## Limitaciones y advertencias

- El modelo está especializado en portugués brasileño; su rendimiento en otras variantes del portugués o en textos multilingües puede degradarse.
- La model card reconoce que el modelo mmBERT-small de la misma familia es superior en todas las fuentes de holdout, por lo que este ettin-68m no es la opción óptima si el rendimiento es prioritario.
- El checkpoint liberado es el 41.400, no el último paso del entrenamiento (69.000); los checkpoints 62.100, 65.550 y 69.000 no se subieron.
- El conjunto de entrenamiento (`train.jsonl`) no está publicado, lo que limita la reproducibilidad completa.
- Riesgo de alucinación y falsos positivos en texto sin PII: la model card menciona que el modelo Privacy Filter tiene "por mucho" menos falsos positivos en texto sin PII, lo que sugiere que este modelo puede generar detecciones espurias.
- No se documentan sesgos específicos ni evaluaciones de equidad en la información disponible.
- Aunque la licencia es Apache 2.0 (permite uso comercial), el uso para cumplimiento normativo debe validarse con auditorías propias, ya que un F1 estricto de ~0,71 implica errores de detección.
- El repositorio ocupa 15,1 GB debido a los checkpoints del trainer (optimizer, scheduler, rng_state), lo que puede complicar la descarga completa; se recomienda descargar solo el checkpoint deseado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/arthrod/gliner-ettin-68m-ptbr-pii-full-3x-v1
- Modelo base: https://huggingface.co/jhu-clsp/ettin-encoder-68m
- Modelo hermano ettin-32m: https://huggingface.co/arthrod/gliner-ettin-32m-ptbr-pii-full-3x-v1
- Checkpoints del modelo: https://huggingface.co/arthrod/gliner-ettin-68m-ptbr-pii-full-3x-v1-checkpoints/tree/main/gliner-ettin-68m-ptbr-pii-top50k-v1
- Modelo mmBERT-small: https://huggingface.co/arthrod/gliner-mmbert-small-ptbr-pii-full-3x-v1
- Fine-tune de Privacy Filter: https://huggingface.co/arthrod/gliner-opf-ptbr-pii-v1
- Dataset de benchmark: https://huggingface.co/datasets/arthrod/gliner-opf-ptbr-pii-bench-v1
- Demo Gradio: https://huggingface.co/spaces/arthrod/gliner-opf-ptbr-pii-demo
- Dataset de comparación: https://huggingface.co/datasets/arthrod/gliner_review_comparison
- DOI: https://doi.org/10.57967/hf/8520
