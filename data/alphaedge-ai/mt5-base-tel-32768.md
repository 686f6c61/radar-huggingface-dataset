# alphaedge-ai/mt5-base-tel-32768

## Resumen

`alphaedge-ai/mt5-base-tel-32768` es una version podada (trimming) de `google/mt5-base` optimizada para el idioma télugu (`te`). El autor, alphaedge-ai, reduce el vocabulario original de 250.112 tokens a 32.768 tokens mediante la técnica de trimming descrita en el blog de Hugging Face, lo que permite recortar el modelo de 582.401.280 a 248.560.896 parámetros (un 57,32 % menos) y reducir el tamaño del repositorio a 2,0 GB.

El modelo conserva la arquitectura encoder-decoder de mT5 (transformer text-to-text), los 256 tokens de byte fallback y los 100 tokens centinela `<extra_id_N>` del vocabulario original. La minería del vocabulario se realizó sobre 200.000 textos del dataset `lbourdois/fineweb-2-trimming` orientados a télugu.

Es relevante porque permite desplegar una variante de mT5 mucho más ligera en memoria para tareas de fill-mask y generación text-to-text en télugu, manteniendo supuestamente un rendimiento similar al modelo original en ese idioma, a costa de degradar el resto de idiomas.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (mT5) |
| Parámetros totales | 248.560.896 |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible (pesos en safetensors; la model card no detalla cuantizaciones) |
| Idiomas soportados | télugu (`te`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (librería `transformers`) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura mT5 de `google/mt5-base`, un transformer encoder-decoder preentrenado de forma masivamente multilingüe (paper arXiv:2010.11934). No se ha realizado un reentrenamiento completo: la adaptación consiste en una reducción del vocabulario (trimming) de 250.112 a 32.768 tokens, con una reducción del 86,90 % en el tamaño del vocabulario y del 57,32 % en el número de parámetros.

La selección de tokens se hizo minando 200.000 textos del dataset `lbourdois/fineweb-2-trimming` para el idioma télugu. Se mantienen los 256 tokens de byte fallback y los 100 tokens centinela `<extra_id_N>`. No se dispone de información sobre datos de entrenamiento adicionales, RLHF/DPO ni innovaciones técnicas más allá del propio proceso de trimming.

## Capacidades

- Generación de texto text-to-text (pipeline `text2text-generation`) en télugu.
- Relleno de máscaras (pipeline `fill-mask`), que es el pipeline declarado en el Hub.
- Capacidad multilingüe limitada: el vocabulario podado elimina tokens de otros idiomas, por lo que el rendimiento fuera del télugu se degrada.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades especiales (modo thinking, visión, audio): no disponibles.

## Casos de uso

- Rellenado de texto en télugu: usar el pipeline `fill-mask` para autocompletar o corregir fragmentos de texto en télugu en aplicaciones de edición o búsqueda.
- Generación de resúmenes o paráfrasis en télugu: al ser un modelo text-to-text, puede fine-tunearse para tareas seq2seq específicas del idioma.
- Normalización y limpieza de texto en télugu: el modelo puede emplearse como base para tareas de reescritura o corrección ortográfica en pipelines de preprocesado.
- Clasificación y etiquetado mediante fine-tuning: su tamaño reducido (248 M parámetros) facilita el ajuste fino en una sola GPU consumer para tareas downstream en télugu.
- Despliegue en entornos con recursos limitados: el recorte del 57,32 % en parámetros permite servir el modelo en infraestructura modesta para aplicaciones de NLP en télugu.
- Investigación sobre trimming de vocabulario: sirve como referencia reproducible para estudiar el impacto de la reducción de vocabulario en modelos multilingües.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 1 GB para los 248,5 M de parámetros (unos 994 MB solo en pesos, más overhead de activaciones).
- En fp16/bf16: aproximadamente 500 MB de pesos.
- GPU recomendadas: cualquier GPU consumer con al menos 2 GB de VRAM es suficiente para inferencia en fp16; para fine-tuning se recomienda una GPU con 8-16 GB (por ejemplo, RTX 3060/4070).
- Cabe en GPU consumer: sí, en prácticamente cualquier GPU moderna.
- Opciones de despliegue: `transformers` (librería declarada), y potencialmente exportación a ONNX o conversión a GGUF mediante herramientas externas (no documentado en la model card).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| alphaedge-ai/mt5-base-tel-32768 | 248,5 M | no disponible | télugu | Apache 2.0 | Hugging Face |
| google/mt5-base | 582,4 M | no disponible | multilingüe (101 idiomas) | Apache 2.0 | Hugging Face |
| google/mt5-small | 300 M (aprox.) | no disponible | multilingüe | Apache 2.0 | Hugging Face |

El modelo podado ofrece un tamaño cercano al de mT5-small pero con vocabulario especializado en télugu, frente al mT5-base original que cubre más idiomas con mayor huella de memoria.

## Limitaciones y advertencias

- El vocabulario reducido elimina tokens de otros idiomas, por lo que el rendimiento multilingüe se degrada severamente fuera del télugu.
- Riesgo de alucinación inherente a los modelos generativos; no hay evaluación publicada que lo cuantifique.
- No se han publicado benchmarks que confirmen el rendimiento en télugu frente al modelo original.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base mT5 también es Apache 2.0, por lo que no hay restricciones adicionales conocidas.
- El pipeline declarado es `fill-mask`, aunque la arquitectura mT5 es text-to-text; conviene verificar la configuración antes de usarlo en producción.
- El modelo tiene muy pocas descargas (14) y ningún like, lo que sugiere que no ha sido ampliamente validado por la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/alphaedge-ai/mt5-base-tel-32768
- Modelo base: https://huggingface.co/google/mt5-base
- Dataset de minería: https://huggingface.co/datasets/lbourdois/fineweb-2-trimming
- Blog sobre trimming: https://huggingface.co/blog/lbourdois/introduction-to-trimming
- Paper mT5: https://arxiv.org/abs/2010.11934
