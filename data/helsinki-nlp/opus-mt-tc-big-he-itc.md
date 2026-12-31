# Helsinki-NLP/opus-mt-tc-big-he-itc

## Resumen

opus-mt-tc-big-he-itc es un modelo de traducción automática neuronal (NMT) desarrollado por el Grupo de Tecnología del Lenguaje de la Universidad de Helsinki dentro del proyecto OPUS-MT. Traduce desde hebreo (`he`) hacia lenguas itálicas: catalán, francés, gallego, italiano, portugués, rumano y español. Es la variante `big` de la familia `opus-mt-tc`, entrenada con la arquitectura transformer de Marian NMT y convertida a PyTorch para su uso con la librería `transformers`.

El modelo cuenta con 239.032.026 parámetros y un repositorio de 2,5 GB en el Hub. Se distribuye con doble licencia Apache 2.0 o CC-BY 4.0, lo que facilita su integración tanto en proyectos comerciales como de investigación. Su relevancia radica en cubrir un par de idiomas poco frecuente (hebreo a lenguas romances) con un modelo abierto, autocontenido y con resultados de BLEU publicados sobre los conjuntos de evaluación FLORES-101 y Tatoeba.

Al ser un modelo de tipo encoder-decoder especializado exclusivamente en traducción, no incorpora razonamiento general, generación creativa ni capacidades de tool calling; su propósito es la traducción de secuencias de texto entre los pares de idiomas indicados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (Marian NMT) |
| Parametros totales | 239.032.026 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | no disponible en la informacion proporcionada |
| Idiomas soportados | he (origen); cat, fra, glg, ita, por, ron, spa (destino) |
| Licencia | Apache 2.0 o CC-BY 4.0 |
| Formato de pesos | safetensors, PyTorch, TensorFlow |

## Arquitectura y entrenamiento

El modelo emplea la arquitectura transformer encoder-decoder de Marian NMT, implementada en C++ y posteriormente convertida a PyTorch mediante la librería `transformers`. La variante `big` de la familia `opus-mt-tc` implica una configuración de mayor dimensionamiento que las variantes estándar, aunque el detalle exacto de capas y dimensión de los estados ocultos no se detalla en la información proporcionada.

El entrenamiento se realizó con datos extraídos de OPUS (https://opus.nlpl.eu/) siguiendo los procedimientos de OPUS-MT-train. La model card indica que la versión original es `opusTCv20210807`, pero no se especifica el número de tokens de entrenamiento, la composición exacta del dataset ni si se aplicaron técnicas de RLHF o DPO. Tampoco se documentan innovaciones técnicas adicionales como decodificación especulativa o atención lineal.

## Capacidades

- Traducción automática de hebreo a catalán, francés, gallego, italiano, portugués, rumano y español.
- Selección explícita del idioma destino mediante etiquetas de destino (por ejemplo `>>spa<<`).
- Generación de texto de tipo `text2text-generation` mediante el pipeline `translation` de `transformers`.
- Soporte de etiquetas de destino adicionales para variantes y dialectos de las lenguas itálicas listadas en la model card.
- Compatibilidad con los endpoints de Hugging Face (`endpoints_compatible`).
- No soporta tool calling, agentes, razonamiento multi-paso, visión, audio ni modo de pensamiento.

## Casos de uso

- **Localización de contenidos en catalán, gallego y español**: el modelo permite traducir documentación o textos de origen hebreo a las lenguas cooficiales españolas usando la etiqueta de destino correspondiente (`>>cat<<`, `>>glg<<`, `>>spa<<`).
- **Atención al cliente en hebreo para mercados europeos**: integración en un pipeline de traducción de mensajes entrantes en hebreo hacia francés, italiano o español para su posterior gestión por agentes humanos.
- **Traducción de documentación técnica y jurídica**: modelos Marian de tamaño `big` ofrecen mayor calidad en textos formales; su licencia Apache 2.0 permite su despliegue en entornos empresariales.
- **Preprocesado para búsqueda multilingüe**: traducir consultas o documentos en hebreo a una lengua pivote (por ejemplo español o francés) antes de indexarlos en un motor de búsqueda o sistema RAG.
- **Generación de subtítulos o traducción de transcripciones**: pipelines de ASR en hebreo seguidos de traducción automática hacia idiomas romances para plataformas de vídeo.
- **Investigación en NMT de bajos recursos**: evaluación y comparación de modelos abiertos sobre pares hebreo-lenguas romances usando FLORES-101 y Tatoeba como referencias.
- **Traducción por lotes en entornos con recursos limitados**: su tamaño (239M de parámetros) permite ejecución en GPU de gama media o incluso CPU para volúmenes moderados.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados) sobre FLORES-101 devtest y Tatoeba test v2021-08-07:

| Par | Dataset | BLEU | chr-F |
|---|---|---|---|
| heb-cat | flores101-devtest | 30.4 | 0.56398 |
| heb-fra | flores101-devtest | 33.7 | 0.59254 |
| heb-glg | flores101-devtest | 24.5 | 0.51861 |
| heb-ita | flores101-devtest | 20.8 | 0.50540 |
| heb-por | flores101-devtest | 33.1 | 0.58818 |
| heb-ron | flores101-devtest | 22.3 | 0.51480 |
| heb-spa | flores101-devtest | 21.6 | 0.49786 |
| heb-fra | tatoeba-test-v2021-08-07 | 47.5 | 0.64713 |
| heb-ita | tatoeba-test-v2021-08-07 | 42.1 | 0.64836 |
| heb-por | tatoeba-test-v2021-08-07 | 41.2 | 0.61428 |
| heb-spa | tatoeba-test-v2021-08-07 | 51.3 | 0.69210 |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1,5-2 GB en punto flotante de 16 bits (FP16/BF16) para 239M de parámetros; en FP32 serían unos 3 GB.
- GPU recomendadas: NVIDIA RTX 3060/4060 o superiores para uso cómodo; A100, H100 y L4 son sobredimensionadas para este tamaño, pero válidas en despliegues de alto throughput.
- Cabe en cualquier GPU consumer moderna con 4 GB o más de VRAM; también es viable en CPU para volúmenes reducidos.
- Opciones de despliegue: `transformers` (pipeline `translation`), servidores de inferencia compatibles con modelos encoder-decoder, y conversión a otros formatos no documentada en la información disponible. vLLM, llama.cpp, Ollama o TGI no tienen soporte confirmado en la información proporcionada.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Cobertura |
|---|---|---|---|---|
| opus-mt-tc-big-he-itc | 239M | no disponible | Apache 2.0 / CC-BY 4.0 | he → 7 lenguas itálicas |
| Otros modelos opus-mt-tc-big-he-* | no disponible | no disponible | Apache 2.0 / CC-BY 4.0 | he → otras familias lingüísticas |
| Modelos Marian estándar opus-mt-he-* | no disponible | no disponible | Apache 2.0 | pares individuales he → X |
| Modelos NMT multilingües tipo NLLB | no disponible | no disponible | CC-BY-NC 4.0 (según versión) | cobertura multilingüe amplia |

La información disponible no permite una comparativa numérica detallada con alternativas; los modelos comparables más directos son otras variantes de la familia OPUS-MT con la misma arquitectura y licencia.

## Limitaciones y advertencias

- Es un modelo especializado exclusivamente en traducción; no debe usarse para generación de texto abierta, razonamiento, código o preguntas y respuestas.
- Solo cubre traducción desde hebreo hacia las lenguas itálicas indicadas; no soporta el sentido inverso ni otros pares de idiomas.
- Riesgo de alucinación y de traducciones incorrectas en textos técnicos, nombres propios o terminología especializada.
- No se documentan sesgos específicos, pero los modelos NMT entrenados con datos de OPUS pueden reflejar sesgos de género, culturales o de dominio presentes en los corpus.
- La licencia dual (Apache 2.0 o CC-BY 4.0) permite uso comercial, pero es necesario atribuir adecuadamente al proyecto OPUS-MT.
- Los resultados BLEU publicados no han sido verificados por terceros (`verified: false` en el model-index).
- No se dispone de información sobre longitud máxima de contexto, tokenizador ni recomendaciones de preprocesado específicas más allá de las etiquetas de destino.

## Enlaces

- Hugging Face: https://huggingface.co/Helsinki-NLP/opus-mt-tc-big-he-itc
- Proyecto OPUS-MT: https://github.com/Helsinki-NLP/Opus-MT
- Framework Marian NMT: https://marian-nmt.github.io/
- Corpus OPUS: https://opus.nlpl.eu/
- Pipeline de entrenamiento OPUS-MT-train: https://github.com/Helsinki-NLP/Opus-MT-train
