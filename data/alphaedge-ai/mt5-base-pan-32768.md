# alphaedge-ai/mt5-base-pan-32768

## Resumen

`mt5-base-pan-32768` es una versión recortada (trimmed) del modelo multilingüe `google/mt5-base`, publicada por el usuario `alphaedge-ai` y optimizada para el idioma punyabí (código `pa`). El recorte se ha realizado mediante reducción del vocabulario: se ha pasado de 250.112 tokens a 32.768, lo que reduce el número de parámetros de 582.401.280 a 248.560.896 (un 57,32 % menos) y el tamaño del repositorio a unos 2,0 GB en formato safetensors.

El modelo mantiene la arquitectura original mT5 (transformer encoder-decoder text-to-text) y conserva los 256 tokens de byte fallback y los 100 tokens centinela `<extra_id_N>` del vocabulario original. Está pensado para tareas de generación texto-a-texto y fill-mask en punyabí, con una huella de memoria mucho menor que el modelo base. Su relevancia práctica es la de permitir desplegar un modelo mT5 en entornos con recursos limitados para un único idioma, a costa de perder cobertura en el resto de idiomas del vocabulario original.

La ficha se basa únicamente en los metadatos del Hub y en la model card del autor; no hay información publicada sobre benchmarks, datos de entrenamiento adicionales ni resultados de evaluación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (mT5, text-to-text) |
| Parametros totales | 248.560.896 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (mT5 base original: 512 tokens de entrada/salida; no confirmado en la model card) |
| Tipos de cuantizacion | No disponible (pesos en safetensors; el tag `base_model:quantized` indica que es una versión recortada/derivada del base, no una cuantización numérica) |
| Idiomas soportados | Punyabí (`pa`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (librería transformers) |
| Vocabulario | 32.768 tokens (original: 250.112; reducción del 86,90 %) |
| Tamaño del repositorio | 2,0 GB |
| Modelo base | google/mt5-base |
| Pipeline declarado | fill-mask (tags también incluyen text2text-generation) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura mT5 de Google: un transformer encoder-decoder con mecanismo de atención completo, preentrenado originalmente sobre el corpus mC4 en más de 100 idiomas (paper arXiv:2010.11934). El recorte se ha aplicado exclusivamente sobre la matriz de embeddings y la capa de salida del vocabulario, eliminando los tokens poco frecuentes en punyabí y conservando los 256 tokens de byte fallback y los 100 tokens centinela `<extra_id_N>`.

El proceso de selección de tokens se realizó con 26.653 textos del conjunto `lbourdois/fineweb-2-trimming`, siguiendo el método de trimming documentado en el blog de Hugging Face. No se ha realizado un reentrenamiento completo ni fine-tuning adicional documentado: el modelo resultante es una versión derivada del mT5 base con el vocabulario reducido. No hay información sobre RLHF, DPO ni datos de entrenamiento posteriores.

## Capacidades

- Generación de texto texto-a-texto (pipeline `text2text-generation`), incluyendo resumen, traducción y reescritura en punyabí.
- Relleno de máscaras (fill-mask) mediante los tokens centinela `<extra_id_N>`.
- Procesamiento de texto en punyabí con un vocabulario especializado que reduce la fragmentación de tokens en ese idioma.
- Capacidad multilingüe muy limitada: al eliminar tokens de otros idiomas, el rendimiento fuera del punyabí se degrada sustancialmente.
- No se documenta soporte de tool calling, function calling, agentes ni razonamiento multi-paso.
- No se documenta soporte de visión, audio ni modo de razonamiento explícito.
- No se documenta capacidad de contexto largo más allá del límite estándar de mT5.

## Casos de uso

- Relleno de huecos en textos en punyabí: uso directo del pipeline `fill-mask` con los tokens `<extra_id_N>` para autocompletar frases, corregir texto o generar variantes léxicas en aplicaciones de edición.
- Generación de resúmenes en punyabí: el modelo puede recibir un documento y devolver un resumen texto-a-texto, aprovechando su vocabulario reducido para menor coste de memoria en despliegues locales.
- Traducción automática desde o hacia punyabí: aunque el vocabulario está optimizado para punyabí, el modelo conserva la arquitectura mT5 y puede usarse en pares de idiomas si se acepta la pérdida de cobertura en el idioma destino.
- Prototipado de aplicaciones NLP en punyabí con recursos limitados: al ocupar 2,0 GB en safetensors y 248,5 M de parámetros, es viable en una GPU consumer o incluso en CPU para inferencia por lotes.
- Generación aumentada de datos en punyabí: el modelo puede producir variantes de texto para aumentar conjuntos de entrenamiento en tareas posteriores de clasificación o NER.
- Despliegue en entornos con restricciones de memoria: sustituye a `google/mt5-base` en pipelines donde el modelo original (582,4 M de parámetros) no cabe o resulta demasiado lento, siempre que el dominio sea punyabí.
- Investigación sobre trimming de vocabularios: sirve como referencia reproducible para estudiar el impacto de reducir el vocabulario de mT5 en un idioma concreto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 1,0 GB de pesos (248,5 M × 4 bytes) más overhead de activaciones; en fp16/bf16, unos 0,5 GB de pesos.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM para fp16, incluidas RTX 3060, RTX 4090, A100 o H100; el modelo es lo suficientemente pequeño para ejecutarse en GPU consumer de gama media.
- Cabe en GPU consumer: sí, en cualquier GPU con 2 GB o más de VRAM en fp16; también es viable en CPU para inferencia por lotes.
- Opciones de despliegue: transformers (librería declarada), vLLM, TGI y llama.cpp no están confirmados en la información disponible; al ser un modelo encoder-decoder de transformers, el despliegue estándar es mediante `AutoModel` y `AutoTokenizer` de transformers.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| alphaedge-ai/mt5-base-pan-32768 | 248,5 M | No disponible (mT5 base: 512) | Punyabí | Apache 2.0 | Hugging Face |
| google/mt5-base | 582,4 M | 512 (original) | Más de 100 | Apache 2.0 | Hugging Face |
| google/mt5-small | 300 M (aprox.) | 512 (original) | Más de 100 | Apache 2.0 | Hugging Face |

El modelo recortado reduce parámetros y vocabulario respecto a `google/mt5-base`, a cambio de perder cobertura multilingüe. Frente a `google/mt5-small`, el recortado tiene menos parámetros (248,5 M frente a unos 300 M) pero está especializado en punyabí. No hay benchmarks publicados que permitan comparar rendimiento real entre ellos.

## Limitaciones y advertencias

- El vocabulario reducido elimina tokens de otros idiomas, por lo que el rendimiento fuera del punyabí se degrada de forma significativa.
- No se han publicado evaluaciones de sesgo, toxicidad ni alucinación para este modelo.
- El pipeline declarado es `fill-mask`, aunque los tags incluyen `text2text-generation`; conviene verificar el comportamiento real en tareas generativas.
- La longitud de contexto no está confirmada en la model card; se asume el límite estándar de mT5 base (512 tokens), pero no está verificado.
- Licencia Apache 2.0: permite uso comercial con atribución y sin restricciones copyleft, pero el modelo base `google/mt5-base` también es Apache 2.0, por lo que no hay conflicto de licencias.
- El modelo tiene solo 21 descargas y 0 likes en el Hub; no hay evidencia comunitaria de uso en producción.
- Al ser una versión derivada sin reentrenamiento documentado, el comportamiento en tareas específicas puede diferir del mT5 base de forma no medida.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/alphaedge-ai/mt5-base-pan-32768
- Modelo base: https://huggingface.co/google/mt5-base
- Dataset de trimming: https://huggingface.co/datasets/lbourdois/fineweb-2-trimming
- Blog de introducción al trimming: https://huggingface.co/blog/lbourdois/introduction-to-trimming
- Paper mT5: https://arxiv.org/abs/2010.11934
