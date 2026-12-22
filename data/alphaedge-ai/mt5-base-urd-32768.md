# alphaedge-ai/mt5-base-urd-32768

## Resumen

`alphaedge-ai/mt5-base-urd-32768` es una version recortada (trimmed) de `google/mt5-base` optimizada para el idioma urdu mediante la reduccion del vocabulario del tokenizador. El modelo conserva la arquitectura original mT5 (transformer encoder-decoder text-to-text) pero reduce el vocabulario de 250.112 a 32.768 tokens, lo que se traduce en un 86,90% menos de entradas en el vocabulario y un 57,32% menos de parametros totales (de 582.401.280 a 248.560.896).

La reduccion se realizo con el metodo de trimming documentado por Hugging Face, usando 119.354 textos del dataset `lbourdois/fineweb-2-trimming` para identificar los tokens relevantes en urdu. Se mantienen los 256 tokens de byte fallback y los 100 tokens sentinel `<extra_id_N>` del vocabulario original. El resultado es un modelo con una huella de memoria mucho menor (repo de 2,0 GB) pensado para tareas de generacion de texto y fill-mask en urdu, con licencia Apache 2.0.

Su relevancia radica en que permite desplegar un modelo multilingue preentrenado de la familia mT5 en entornos con recursos limitados para un unico idioma, sacrificando cobertura multilingue a cambio de eficiencia. El modelo tiene un uso muy bajo en el Hub (15 descargas, 0 likes) y fue creado en marzo de 2026.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (mT5, text-to-text) |
| Parametros totales | 248.560.896 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; el tag `base_model:quantized` se refiere a la reduccion de vocabulario, no a cuantizacion numerica) |
| Idiomas soportados | urdu (ur) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura mT5 de `google/mt5-base`: un transformer encoder-decoder con atencion completa y preentrenamiento text-to-text sobre datos multilingues masivos (paper arXiv:2010.11934). No se ha realizado un reentrenamiento desde cero; la unica modificacion es el recorte del vocabulario del tokenizador a 32.768 tokens seleccionados a partir de 119.354 textos en urdu del dataset `lbourdois/fineweb-2-trimming`.

El proceso de trimming elimina del vocabulario los tokens poco frecuentes en urdu y ajusta en consecuencia las matrices de embeddings y la capa de salida, reduciendo el numero de parametros de 582.401.280 a 248.560.896. Se conservan los 256 tokens de byte fallback y los 100 tokens sentinel `<extra_id_N>`, lo que mantiene la compatibilidad con el esquema de preentrenamiento span-corruption de mT5. No se documenta en la informacion disponible si hubo fine-tuning posterior, RLHF, DPO ni ajuste especifico de la capa de embeddings tras el recorte.

## Capacidades

- Generacion de texto en urdu en formato text-to-text (encoder-decoder).
- Relleno de mascaras (fill-mask) con tokens sentinel `<extra_id_N>`, segun el pipeline declarado.
- Capacidad de reconstruccion de spans corruptos heredada del preentrenamiento de mT5.
- Soporte de tokenizacion con byte fallback para caracteres fuera del vocabulario recortado.
- No se documenta soporte de tool calling, function calling, agentes, razonamiento multi-paso ni modo thinking.
- No se documenta soporte de vision, audio ni multimodalidad.
- Capacidad multilingue limitada: el vocabulario recortado esta optimizado para urdu y el propio autor advierte que el rendimiento en otros idiomas puede degradarse.

## Casos de uso

- Relleno de texto en urdu (fill-mask): el modelo puede completar tokens o spans enmascarados en frases en urdu, util para tareas de correccion, autocompletado o generacion asistida en aplicaciones de edicion de texto en ese idioma.
- Generacion de texto en urdu con recursos limitados: al tener 248,5 millones de parametros y un repo de 2,0 GB, es adecuado para desplegar generacion de texto en urdu en entornos con GPU de gama media o incluso CPU, donde `google/mt5-base` completo resultaria demasiado pesado.
- Preentrenamiento base para fine-tuning en tareas de urdu: sirve como punto de partida para ajustar clasificacion, resumen o traduccion en urdu con un coste de memoria menor que el modelo original.
- Procesamiento de texto en pipelines de bajo presupuesto: para aplicaciones que solo necesitan urdu, el recorte de vocabulario reduce el coste de embeddings y la memoria de inferencia sin cambiar la arquitectura.
- Experimentacion academica sobre trimming de vocabularios: el modelo es un caso reproducible del metodo de trimming aplicado a un idioma concreto, util para estudiar el impacto del recorte en el rendimiento.
- Prototipado de sistemas text-to-text en urdu: permite validar rapidamente pipelines de generacion o fill-mask en urdu antes de invertir en modelos mayores o fine-tuning especifico.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo reporta estadisticas de tamano (vocabulario y parametros) y del dataset de mineria (119.354 textos), sin metricas de evaluacion como MMLU, HumanEval, GSM8K ni evaluaciones especificas en urdu.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 248,5 millones de parametros en fp32 se situaria en torno a 1 GB de pesos, y en fp16/bf16 en torno a 0,5 GB, mas el overhead de activaciones y KV cache (estimacion orientativa, no confirmada en la informacion).
- GPU recomendadas: no disponibles en la informacion; por tamano, cabe en GPUs consumer como RTX 3060, RTX 4060 o RTX 4090, y en GPUs de datacenter como A100 o H100 sin problema.
- Cabe en GPU consumer: si, por el tamano reducido del modelo (248,5 millones de parametros).
- Opciones de despliegue: transformers (libreria declarada); no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| alphaedge-ai/mt5-base-urd-32768 | 248.560.896 | no disponible | urdu | Apache 2.0 | Hugging Face (15 descargas) |
| google/mt5-base | 582.401.280 | no disponible | multilingue (101 idiomas) | Apache 2.0 | Hugging Face |
| google/mt5-small | no disponible en la informacion | no disponible | multilingue | Apache 2.0 | Hugging Face |

El modelo recortado reduce un 57,32% los parametros respecto a `google/mt5-base` y un 86,90% el vocabulario, a cambio de perder cobertura multilingue. Frente a `google/mt5-small`, la comparativa no puede detallarse porque no se dispone de sus especificaciones en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos especificos; al derivar de mT5 y de datos de FineWeb-2, puede heredar sesgos de esos corpus.
- Riesgo de alucinacion: no se documenta; como modelo generativo text-to-text, existe riesgo inherente de generar contenido incorrecto.
- Limitaciones de contexto o idioma: el vocabulario recortado esta optimizado para urdu; el autor advierte explicitamente de que el rendimiento en otros idiomas puede ser pobre porque se eliminaron tokens poco usados en urdu. La longitud de contexto no esta disponible.
- Restricciones de licencia: Apache 2.0 permite uso comercial, modificacion y redistribucion con atribucion; no se documentan restricciones adicionales.
- Caveats para produccion: el modelo tiene un uso muy bajo en el Hub (15 descargas, 0 likes) y no se han publicado benchmarks que validen su rendimiento frente al original; el tag `base_model:quantized` se refiere al recorte de vocabulario, no a una cuantizacion numerica, por lo que no debe asumirse una precision reducida de pesos. No se documenta si se reajustaron los embeddings tras el recorte.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/alphaedge-ai/mt5-base-urd-32768
- Modelo base: https://huggingface.co/google/mt5-base
- Dataset de mineria: https://huggingface.co/datasets/lbourdois/fineweb-2-trimming
- Blog sobre trimming: https://huggingface.co/blog/lbourdois/introduction-to-trimming
- Paper de mT5: https://arxiv.org/abs/2010.11934
