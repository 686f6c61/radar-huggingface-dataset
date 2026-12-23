# alphaedge-ai/mbart-large-50-lit-32768

## Resumen

mbart-large-50-lit-32768 es una version podada (trimmed) del modelo multilingue facebook/mbart-large-50, desarrollada por alphaedge-ai y optimizada especificamente para lituano mediante reduccion del vocabulario. El modelo reduce el vocabulario original de 250.054 a 32.768 tokens (una reduccion del 86,90%), lo que se traduce en un modelo un 36,44% mas pequeno: pasa de 611.129.542 a 388.411.392 parametros.

La poda se realizo con el metodo de trimming descrito en el blog de Hugging Face, usando 200.000 textos del dataset lbourdois/fineweb-2-trimming para identificar los tokens relevantes para lituano. Se conservan los 52 codigos de idioma de mBART-50 y el token `<mask>`, manteniendo el formato original del tokenizer (`[lang_code] X [eos]`).

Es relevante porque permite desplegar un modelo de traduccion y generacion texto-a-texto para lituano con una huella de memoria notablemente menor, manteniendo la arquitectura y el comportamiento esperado del modelo base, a costa de un rendimiento degradado en otros idiomas cuyos tokens fueron eliminados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (mBART-50) |
| Parametros totales | 388.411.392 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | lituano (lt); se conservan los 52 codigos de idioma de mBART-50, pero el rendimiento en otros idiomas puede degradarse |
| Licencia | MIT |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura encoder-decoder de mBART-50 (Tang et al., 2020), un transformer multilingue preentrenado con denoising autoencoding sobre texto multilingue y afinado para traduccion extensible entre idiomas. No se ha realizado un reentrenamiento desde cero: el proceso consiste en una poda del vocabulario del modelo base facebook/mbart-large-50.

La poda se llevo a cabo mediante la tecnica de trimming: se analizaron 200.000 textos del dataset lbourdois/fineweb-2-trimming para determinar que tokens del vocabulario original son relevantes para lituano, y se eliminaron los restantes. El vocabulario resultante tiene 32.768 tokens (frente a 250.054 originales), lo que reduce el tamano del modelo en un 36,44% en parametros. Se preservan los 52 codigos de idioma y el token `<mask>`, y se mantiene el formato de tokenizer original. No se dispone de informacion sobre datos de entrenamiento adicionales, RLHF/DPO ni innovaciones tecnicas adicionales mas alla de la propia poda.

## Capacidades

- Generacion de texto texto-a-texto (pipeline text2text-generation).
- Traduccion automatica hacia y desde lituano (y potencialmente otros idiomas, con rendimiento degradado).
- Conserva los 52 codigos de idioma de mBART-50 en el tokenizer, aunque el modelo esta optimizado para lituano.
- Soporte de token de mascara (`<mask>`) para tareas de denoising.
- No se ha documentado soporte de tool calling, function calling, agentes, vision, audio ni modo de razonamiento extendido.
- Capacidades multilingues limitadas en la practica: los tokens no frecuentes en lituano fueron eliminados del vocabulario.

## Casos de uso

- Traduccion lituano-espanol o lituano-ingles en pipelines de procesamiento documental: el modelo puede traducir lotes de textos con un coste de memoria inferior al del mBART-50 completo, adecuado para entornos con GPU de gama media.
- Localizacion de contenido web y aplicaciones al lituano: integrado en un pipeline text2text-generation de transformers, permite traducir cadenas y parrafos manteniendo el codigo de idioma destino en el formato `[lang_code] X [eos]`.
- Normalizacion y limpieza de corpus lituanos: el token `<mask>` y la arquitectura denoising permiten tareas de reconstruccion de texto con ruido o tokens enmascarados.
- Generacion de resumenes o parafraseo en lituano: al ser un modelo texto-a-texto, puede afinarse con datos especificos para tareas generativas en lituano con menor requisito de VRAM.
- Despliegue en entornos con recursos limitados: con 388M de parametros y pesos safetensors, cabe en GPUs consumer de gama media-alta y en CPU para inferencia por lotes no critica en latencia.
- Investigacion sobre poda de vocabulario: sirve como referencia reproducible para estudiar el impacto del trimming en el rendimiento multilingue, comparando con el modelo base.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 1,5 GB para los pesos (388M parametros x 4 bytes), mas overhead de activaciones y tokenizer; en fp16/bf16, alrededor de 0,8 GB.
- GPU recomendadas: cualquier GPU con al menos 2-4 GB de VRAM libre para fp16; RTX 3060, RTX 4090, A100 o H100 son suficientes y sobradas para este tamano.
- Cabe en GPU consumer: si, en practicamente cualquier GPU consumer moderna con 4 GB o mas de VRAM.
- Opciones de despliegue: transformers (libreria indicada en la model card), y en principio cualquier runtime compatible con modelos encoder-decoder de transformers; no se documentan integraciones especificas con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| alphaedge-ai/mbart-large-50-lit-32768 | 388.411.392 | no disponible | lituano (52 codigos conservados) | MIT | Hugging Face |
| facebook/mbart-large-50 | 611.129.542 | no disponible | 50 idiomas | MIT | Hugging Face |
| facebook/mbart-large-50-many-to-many-mmt | no disponible | no disponible | 50 idiomas | MIT | Hugging Face |

El modelo podado ofrece un 36,44% menos de parametros que el mBART-50 original, a cambio de un vocabulario mucho mas reducido y un rendimiento esperado inferior fuera del lituano.

## Limitaciones y advertencias

- Rendimiento degradado en idiomas distintos del lituano: los tokens poco frecuentes en lituano fueron eliminados del vocabulario, por lo que la calidad en otros idiomas puede caer de forma significativa.
- Riesgo de alucinacion y errores de traduccion inherente a los modelos encoder-decoder de traduccion, no cuantificado en la informacion disponible.
- No se han publicado benchmarks que validen la calidad de traduccion frente al modelo base; la afirmacion de rendimiento "similar" en lituano proviene de la model card y no esta respaldada por metricas publicadas.
- Longitud de contexto no documentada; conviene verificar el limite efectivo del modelo base (mBART-50) antes de usarlo en produccion con textos largos.
- Licencia MIT: permite uso comercial, pero se recomienda revisar las obligaciones de atribucion del modelo base facebook/mbart-large-50.
- El modelo tiene muy poca traccion en el Hub (23 descargas, 0 likes) y fue creado en 2026; no hay evidencia de uso en produccion ni soporte activo.
- No se documentan cuantizaciones oficiales ni formatos GGUF; el despliegue en CPU o runtimes ligeros requerira conversion manual.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/alphaedge-ai/mbart-large-50-lit-32768
- Modelo base: https://huggingface.co/facebook/mbart-large-50
- Dataset de minado: https://huggingface.co/datasets/lbourdois/fineweb-2-trimming
- Blog sobre trimming: https://huggingface.co/blog/lbourdois/introduction-to-trimming
- Paper mBART: https://arxiv.org/abs/2008.00401
