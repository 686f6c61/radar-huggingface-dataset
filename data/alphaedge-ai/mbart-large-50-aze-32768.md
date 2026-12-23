# alphaedge-ai/mbart-large-50-aze-32768

## Resumen

`alphaedge-ai/mbart-large-50-aze-32768` es una version podada (trimmed) de `facebook/mbart-large-50`, el modelo multilingue seq2seq de Facebook AI basado en la arquitectura mBART. El autor, alphaedge-ai, ha reducido el vocabulario original de 250.054 tokens a 32.768 tokens mediante la tecnica de trimming descrita por Hugging Face, seleccionando los tokens mas relevantes para el azerbaiyano a partir de 200.000 textos del dataset `lbourdois/fineweb-2-trimming`.

El resultado es un modelo un 36,44 % mas pequeno en parametros (388,4 M frente a 611,1 M) y con una huella de memoria notablemente inferior, manteniendo los 52 codigos de idioma de mBART-50 y el token `<mask>` con el formato de tokenizer original `[lang_code] X [eos]`. Su relevancia radica en que permite desplegar un modelo de traduccion y generacion seq2seq para azerbaiyano en entornos con recursos limitados, aunque a costa de un rendimiento degradado en otros idiomas.

La ficha se basa exclusivamente en los metadatos del Hub y en la model card del autor; no se han publicado resultados de benchmarks ni detalles adicionales de entrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (mBART, seq2seq) |
| Parametros totales | 388.411.392 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (el modelo base mBART-50 usa 1024 tokens, dato no confirmado en la ficha) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; compatible con cuantizacion posterior via librerias externas) |
| Idiomas soportados | azerbaiyano (`az`) como idioma objetivo; se conservan los 52 codigos de idioma de mBART-50, pero el rendimiento en otros idiomas puede degradarse |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura mBART-large-50: un transformer encoder-decoder de tipo seq2seq preentrenado de forma multilingue y disenado para traduccion y generacion condicionada por codigo de idioma. El modelo base fue presentado en el paper *Multilingual Translation with Extensible Multilingual Pretraining and Finetuning* (arXiv:2008.00401, Tang et al., 2020).

La innovacion de esta variante es el trimming del vocabulario: se minaron 200.000 textos del dataset `lbourdois/fineweb-2-trimming` para seleccionar los 32.768 tokens mas relevantes para el azerbaiyano, reduciendo el vocabulario un 86,90 % (de 250.054 a 32.768 tokens) y el numero de parametros un 36,44 %. Se conservan los 52 codigos de idioma originales y el token `<mask>`, asi como el formato de tokenizer `[lang_code] X [eos]`. No se indica si hubo fine-tuning adicional tras el trimming ni detalles sobre datos de entrenamiento o tecnicas de alineacion (RLHF/DPO).

## Capacidades

- Generacion de texto seq2seq condicionada por codigo de idioma (formato `[lang_code] X [eos]`).
- Traduccion automatica y tareas de generacion texto-a-texto, especialmente orientadas al azerbaiyano.
- Soporte de los 52 codigos de idioma de mBART-50 a nivel de tokenizer, aunque el rendimiento fuera del azerbaiyano puede verse afectado por la poda del vocabulario.
- No se documenta soporte de tool calling, function calling, agentes ni razonamiento multi-paso.
- No se documenta modo de pensamiento (etiquetas think), vision ni audio.
- Capacidades multilingues limitadas en la practica al idioma objetivo del trimming.

## Casos de uso

- Traduccion automatica azerbaiyano-espanol o azerbaiyano-ingles: el modelo puede usarse como sistema de traduccion seq2seq invocando el codigo de idioma correspondiente en el tokenizer; su tamano reducido facilita el despliegue en infraestructura modesta.
- Localizacion de contenidos web y documentacion para el mercado azerbaiyano: integrado en pipelines de procesamiento por lotes, permite traducir volumenes grandes de texto con menor coste de memoria que el modelo original.
- Generacion de resumenes o parafrasis en azerbaiyano: al ser un modelo texto-a-texto, puede adaptarse con fine-tuning ligero a tareas de resumen o reformulacion en ese idioma.
- Prototipado rapido de sistemas NLP para azerbaiyano: su huella de 3,5 GB en el repo y 388 M de parametros permiten experimentar en una sola GPU consumer.
- Servicio de traduccion en entornos con recursos limitados (edge, contenedores pequenos): la reduccion del 36,44 % en parametros y del 86,90 % en vocabulario disminuye los requisitos de VRAM y RAM frente a mBART-large-50.
- Base para fine-tuning especifico de dominio en azerbaiyano (legal, medico, e-commerce): el vocabulario podado reduce el coste de adaptacion y el tamano de las matrices de embedding.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 1,6 GB solo para pesos (388 M parametros); en fp16/bf16, alrededor de 0,8 GB; en int8, unos 0,4 GB. A esto hay que sumar la memoria de activaciones y del vocabulario reducido (32.768 tokens).
- GPU recomendadas: cualquier GPU con al menos 2-4 GB de VRAM es suficiente para inferencia en fp16; no requiere A100 ni H100.
- Cabe en GPU consumer: si, incluidas GTX 1650, RTX 3060, RTX 4090 y GPUs integradas con suficiente memoria compartida.
- Opciones de despliegue: `transformers` (libreria indicada en el Hub), servidores de inferencia compatibles con modelos seq2seq de transformers (por ejemplo TGI o vLLM si soportan la arquitectura mBART), y exportacion a ONNX u otros formatos mediante herramientas externas.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Vocabulario | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `alphaedge-ai/mbart-large-50-aze-32768` | 388,4 M | 32.768 | no disponible | MIT | Hugging Face (36 descargas) |
| `facebook/mbart-large-50` | 611,1 M | 250.054 | 1024 tokens (segun documentacion del modelo base) | MIT | Hugging Face |
| `facebook/mbart-large-50-many-to-many-mmt` | ~611 M | 250.054 | 1024 tokens (segun documentacion del modelo base) | MIT | Hugging Face |

El modelo podado ofrece un 36,44 % menos de parametros y un vocabulario un 86,90 % menor que el original, a cambio de un posible deterioro en idiomas distintos del azerbaiyano. No se dispone de comparativas con otros modelos especificos para azerbaiyano en la informacion proporcionada.

## Limitaciones y advertencias

- La poda del vocabulario puede degradar el rendimiento en idiomas distintos del azerbaiyano, ya que se eliminaron tokens poco frecuentes para el idioma objetivo.
- Riesgo de alucinacion inherente a los modelos generativos seq2seq; no se han publicado evaluaciones de fidelidad.
- No hay datos publicados de benchmarks que permitan verificar la calidad de traduccion frente al modelo original.
- La longitud de contexto no esta documentada en la ficha; conviene verificar la configuracion del modelo base antes de usarlo con entradas largas.
- La licencia MIT permite uso comercial, pero se recomienda revisar las condiciones del modelo base `facebook/mbart-large-50` y del dataset de minado.
- El modelo tiene muy poca traccion en el Hub (36 descargas, 0 likes) y fue creado en 2026; no hay evidencia de mantenimiento activo ni de validacion por la comunidad.
- No se documenta soporte para tool calling, agentes ni modos de razonamiento, por lo que no es adecuado para flujos agenticos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/alphaedge-ai/mbart-large-50-aze-32768
- Modelo base: https://huggingface.co/facebook/mbart-large-50
- Dataset de minado: https://huggingface.co/datasets/lbourdois/fineweb-2-trimming
- Blog sobre trimming: https://huggingface.co/blog/lbourdois/introduction-to-trimming
- Paper mBART: https://arxiv.org/abs/2008.00401
