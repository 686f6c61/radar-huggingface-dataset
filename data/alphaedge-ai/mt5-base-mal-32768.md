# alphaedge-ai/mt5-base-mal-32768

## Resumen

`alphaedge-ai/mt5-base-mal-32768` es una version reducida de `google/mt5-base` optimizada para malayalam mediante reduccion de vocabulario (tecnica de trimming). El modelo conserva la arquitectura mT5 original (transformer encoder-decoder preentrenado con objetivo span-corruption) pero recorta el vocabulario de 250.112 a 32.768 tokens, lo que reduce el numero de parametros un 57,32 % (de 582,4 M a 248,6 M) y el tamano en disco a unos 2,0 GB en safetensors.

Lo publica el usuario `alphaedge-ai` como modelo derivado cuantizado de `google/mt5-base`, orientado exclusivamente al idioma malayalam (`ml`). Es relevante para despliegues con recursos limitados que necesiten un modelo multilingue mT5 reducido para tareas de generacion texto-a-texto y fill-mask en malayalam, aunque su rendimiento fuera de ese idioma se degrada al haberse eliminado los tokens poco frecuentes en otros idiomas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (mT5) |
| Parametros totales | 248.560.896 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (el modelo se distribuye en safetensors; el tag `quantized` se refiere a la reduccion de vocabulario, no a cuantizacion numerica) |
| Idiomas soportados | Malayalam (`ml`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura mT5 de `google/mt5-base`: un transformer encoder-decoder preentrenado con la tarea de span-corruption sobre texto multilingue (paper arXiv:2010.11934). No se ha realizado un reentrenamiento completo, sino una poda del vocabulario: se conservan 32.768 tokens seleccionados para malayalam, manteniendo los 256 tokens de byte fallback y los 100 tokens centinela `<extra_id_N>` del vocabulario original.

La seleccion del vocabulario se hizo con la tecnica de trimming descrita en el blog de Hugging Face, usando 200.000 textos del dataset `lbourdois/fineweb-2-trimming` para minar la frecuencia de tokens en malayalam. No se dispone de informacion sobre el numero total de tokens de entrenamiento, la composicion del dataset original de mT5 ni sobre fases de RLHF o DPO.

## Capacidades

- Generacion de texto texto-a-texto (pipeline `text2text-generation`).
- Relleno de mascaras (pipeline `fill-mask`).
- Procesamiento de malayalam como idioma principal.
- Capacidad multilingue residual muy limitada: los tokens de otros idiomas fueron eliminados del vocabulario, por lo que el rendimiento fuera del malayalam sera pobre.
- No se documenta soporte de tool calling, function calling, agentes, razonamiento multi-paso, vision, audio ni modo de pensamiento.

## Casos de uso

- Rellenado de texto en malayalam: el modelo puede utilizarse como `fill-mask` para completar huecos en frases malayalam, por ejemplo en tareas de asistencia a la redaccion o correccion.
- Traduccion y reescritura dentro del malayalam: al ser un encoder-decoder texto-a-texto, puede ajustarse con fine-tuning para tareas de parafraseo o normalizacion de texto malayalam.
- Clasificacion y etiquetado de texto malayalam: usando el encoder como extractor de caracteristicas para tareas de analisis de sentimiento o clasificacion de documentos en malayalam.
- Generacion de resumenes de documentos en malayalam: con fine-tuning sobre corpus del idioma, el modelo reducido cabe en GPUs de consumo.
- Despliegue en entornos con poca memoria: al ocupar unos 2,0 GB en safetensors y 248,6 M de parametros, es adecuado para inferencia en GPUs consumer o incluso CPU para tareas de baja latencia.
- Prototipado de pipelines NLP en malayalam: su reduccion de vocabulario acelera la tokenizacion y reduce el coste de memoria frente al mT5-base original en experimentos academicos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 248,6 M de parametros en float32 se situaria en torno a 1 GB de pesos, y en float16 en torno a 0,5 GB, mas el overhead de activaciones y KV cache.
- GPU recomendadas: no especificadas por el autor; por tamano, cabe en GPUs consumer como RTX 3060, RTX 4060 o RTX 4090.
- Cabe en GPU consumer: si, dado el reducido numero de parametros (248,6 M).
- Opciones de despliegue: transformers (libreria declarada), y potencialmente vLLM, TGI o llama.cpp si se convierte a los formatos soportados, aunque no se documenta compatibilidad explicita.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| alphaedge-ai/mt5-base-mal-32768 | 248,6 M | No disponible | Malayalam | Apache 2.0 | Hugging Face |
| google/mt5-base | 582,4 M | No disponible | Multilingue (101 idiomas) | Apache 2.0 | Hugging Face |
| google/mt5-small | 300 M aprox. | No disponible | Multilingue | Apache 2.0 | Hugging Face |

El modelo trimmed reduce un 57,32 % los parametros respecto a `google/mt5-base` a costa de perder cobertura multilingue. Frente a `google/mt5-small`, tiene menos parametros pero esta especializado en malayalam.

## Limitaciones y advertencias

- Rendimiento degradado fuera del malayalam: los tokens de otros idiomas se eliminaron del vocabulario.
- Riesgo de alucinacion inherente a modelos generativos de este tamano; no hay evaluaciones publicadas que lo cuantifiquen.
- Sesgos conocidos: no documentados por el autor; hereda los sesgos del corpus de minado (`lbourdois/fineweb-2-trimming`) y de mT5.
- Longitud de contexto no especificada en la model card.
- Licencia Apache 2.0: permite uso comercial con atribucion, pero el modelo base `google/mt5-base` tambien es Apache 2.0, por lo que no hay restricciones adicionales conocidas.
- El tag `quantized` en los metadatos del Hub se refiere a la reduccion de vocabulario, no a cuantizacion numerica de pesos; no asumir precision reducida en los safetensors.
- Solo 12 descargas y 0 likes en el momento de la consulta: modelo poco validado por la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/alphaedge-ai/mt5-base-mal-32768
- Modelo base: https://huggingface.co/google/mt5-base
- Dataset de minado: https://huggingface.co/datasets/lbourdois/fineweb-2-trimming
- Blog de trimming: https://huggingface.co/blog/lbourdois/introduction-to-trimming
- Paper mT5: https://arxiv.org/abs/2010.11934
