# alphaedge-ai/mt5-base-slv-16384

## Resumen

`alphaedge-ai/mt5-base-slv-16384` es una versión recortada (trimmed) de `google/mt5-base`, optimizada específicamente para esloveno (código de idioma `sl`) mediante reducción del vocabulario. El proceso de trimming reduce el vocabulario original de 250.112 tokens a 16.384 tokens, lo que se traduce en una reducción del 93,45% en el tamaño del vocabulario y del 61,64% en el número total de parámetros: de 582.401.280 a 223.395.072.

El modelo conserva la arquitectura encoder-decoder de tipo transformer propia de mT5 y mantiene los 256 tokens de byte fallback y los 100 tokens centinela `<extra_id_N>` del vocabulario original. Está pensado para tareas de generación texto-a-texto y fill-mask en esloveno, con una huella de memoria mucho menor que el modelo base.

Su relevancia radica en que permite desplegar un modelo multilingüe preentrenado en entornos con recursos limitados cuando solo se necesita un idioma concreto, a costa de perder capacidad en el resto de idiomas del vocabulario original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (mT5) |
| Parametros totales | 223.395.072 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; el modelo base se etiqueta como quantized en el Hub) |
| Idiomas soportados | esloveno (`sl`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura mT5 descrita en el paper arXiv:2010.11934 (Xue et al., 2021): un transformer encoder-decoder preentrenado de forma masiva y multilingüe con objetivo de denoising span-corruption. No se ha realizado un reentrenamiento completo del modelo; la adaptación consiste en un recorte del vocabulario (trimming) guiado por frecuencia de uso en esloveno.

El vocabulario se seleccionó a partir de 200.000 textos del dataset `lbourdois/fineweb-2-trimming`. Se eliminaron los tokens poco frecuentes en esloveno, manteniendo los 256 tokens de byte fallback y los 100 tokens centinela `<extra_id_N>`. No se dispone de información sobre datos de entrenamiento adicionales, RLHF, DPO ni innovaciones técnicas más allá del propio método de trimming.

## Capacidades

- Generación de texto texto-a-texto (pipeline `text2text-generation`) en esloveno.
- Relleno de máscaras (pipeline `fill-mask`).
- Tareas derivadas de mT5 como resumen, traducción o respuesta a preguntas, siempre que se formulen en esloveno.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: limitadas al esloveno; el resto de idiomas del vocabulario original se ha eliminado en gran parte.
- Capacidades especiales (modo thinking, visión, audio): no disponibles.

## Casos de uso

- Relleno de máscaras en esloveno: el pipeline `fill-mask` permite completar palabras o fragmentos en textos eslovenos, útil para corrección ortográfica o autocompletado en editores.
- Generación de texto en esloveno: tareas de resumen o paráfrasis de documentos en esloveno con un modelo de 223 millones de parámetros.
- Traducción esloveno a otros idiomas: aunque el vocabulario se ha recortado, el modelo conserva los tokens de byte fallback, por lo que puede emitir texto en otros idiomas con calidad degradada.
- Clasificación y etiquetado de texto esloveno: fine-tuning sobre la cabeza encoder para tareas de clasificación con un coste de memoria reducido.
- Despliegue en entornos con recursos limitados: al ocupar 0,9 GB en el repositorio, cabe en GPUs de consumo y en CPUs para inferencia por lotes.
- Prototipado rápido de aplicaciones NLP en esloveno: permite iterar sobre pipelines sin cargar el modelo mT5-base completo de 582 millones de parámetros.
- Investigación sobre trimming de vocabularios: sirve como referencia reproducible del método aplicado a un idioma concreto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 0,9 GB de pesos más overhead de activaciones; en fp16/bf16 alrededor de 0,45 GB.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; funciona en RTX 3060, RTX 4090, A100 o H100 sin problemas.
- Cabe en GPU de consumo: sí, en prácticamente cualquier GPU moderna e incluso en CPU para inferencia por lotes.
- Opciones de despliegue: `transformers` (librería indicada en la model card), y en general cualquier runtime compatible con safetensors como vLLM o TGI; no se menciona soporte GGUF ni Ollama.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| alphaedge-ai/mt5-base-slv-16384 | 223.395.072 | no disponible | esloveno | Apache 2.0 | Hugging Face |
| google/mt5-base | 582.401.280 | no disponible | multilingüe (101 idiomas) | Apache 2.0 | Hugging Face |
| google/mt5-small | 300.176.640 | no disponible | multilingüe (101 idiomas) | Apache 2.0 | Hugging Face |

El modelo recortado ocupa menos parámetros que mt5-small pero está especializado en un único idioma; frente a mt5-base reduce el tamaño un 61,64% a cambio de perder cobertura multilingüe.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles; al derivar de mT5-base, hereda los sesgos del corpus original de mT5.
- Riesgo de alucinación: presente como en cualquier modelo generativo; no se han publicado evaluaciones específicas.
- Limitaciones de contexto o idioma: el vocabulario recortado elimina tokens poco frecuentes en esloveno, por lo que el rendimiento en otros idiomas puede degradarse notablemente.
- Restricciones de licencia: Apache 2.0 permite uso comercial con atribución y sin restricciones adicionales.
- Caveats para producción: el modelo tiene solo 14 descargas y 0 likes en el Hub, sin evaluaciones publicadas; conviene validar su calidad en la tarea concreta antes de desplegarlo. No se especifica la longitud de contexto máxima.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/alphaedge-ai/mt5-base-slv-16384
- Modelo base: https://huggingface.co/google/mt5-base
- Dataset de trimming: https://huggingface.co/datasets/lbourdois/fineweb-2-trimming
- Blog sobre trimming: https://huggingface.co/blog/lbourdois/introduction-to-trimming
- Paper mT5: https://arxiv.org/abs/2010.11934
