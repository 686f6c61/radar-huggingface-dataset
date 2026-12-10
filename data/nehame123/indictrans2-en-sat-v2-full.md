# nehaMe123/indictrans2-en-sat-v2-full

## Resumen

`nehaMe123/indictrans2-en-sat-v2-full` es un checkpoint de traduccion automatica publicado en Hugging Face por el usuario nehaMe123, derivado de la familia IndicTrans2. Por el identificador del repositorio, el modelo esta orientado a la traduccion de ingles a santali (`en-sat`), una lengua austroasiatica hablada principalmente en el este de la India. El checkpoint contiene 211.776.512 parametros reales segun los tensores en safetensors y ocupa 2,5 GB en el repositorio.

El modelo se distribuye con la libreria transformers, etiqueta `text2text-generation` y `custom_code`, lo que indica que requiere cargar codigo personalizado del repositorio para instanciar la arquitectura. La model card es la plantilla autogenerada por Hugging Face y no contiene informacion sustantiva: ni datos de entrenamiento, ni metricas, ni licencia, ni idiomas declarados. La unica referencia bibliografica presente es el paper de Lacoste et al. (2019) sobre impacto ambiental, citado en la plantilla por defecto y no como paper del modelo.

Por su escaso numero de descargas (19) y la ausencia de documentacion, se trata de un checkpoint de investigacion o de uso interno, no de una release validada para produccion. Cualquier evaluacion seria del modelo exige inspeccion directa del codigo personalizado y una evaluacion propia sobre un corpus paralelo ingles-santali.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (familia IndicTrans2, segun tags); detalles no disponibles |
| Parametros totales | 211.776.512 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; cuantizacion a FP16/BF16/INT8 posible a nivel de herramienta, no documentada por el autor) |
| Idiomas soportados | ingles y santali (inferido del identificador `en-sat`); no declarados en la model card |
| Licencia | no disponible |
| Formato de pesos | safetensors (con `custom_code` en transformers) |

## Arquitectura y entrenamiento

Los tags indican `IndicTrans`, `text2text-generation` y `custom_code`. La familia IndicTrans2 emplea una arquitectura transformer encoder-decoder con tokenizacion multilingue unificada y se entrena en dos fases: preentrenamiento con datos paralelos multilingues y ajuste fino supervisado por par de idiomas. El tag `custom_code` implica que la implementacion no es la vanilla de transformers y que el repositorio incluye modulos Python propios que deben cargarse con `trust_remote_code=True`.

No hay informacion disponible sobre el numero de tokens de entrenamiento, la composicion del dataset, el uso de RLHF/DPO ni innovaciones tecnicas especificas de este checkpoint. El sufijo `v2-full` sugiere una segunda version con pesos completos (frente a posibles variantes destiladas o parciales), pero el autor no lo documenta. Tampoco se especifica si el checkpoint parte de un modelo base IndicTrans2 oficial o de un ajuste sobre el mismo.

## Capacidades

- Traduccion automatica de texto de ingles a santali, segun el identificador del repositorio.
- Generacion de texto seq2seq condicionada (pipeline `text2text-generation`).
- Carga mediante `transformers` con `trust_remote_code=True` por el uso de `custom_code`.
- Soporte de tool calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible; no es un modelo instructivo general.
- Capacidades multilingues mas alla de ingles-santali: no disponibles.
- Capacidades especiales (thinking mode, vision, audio): no disponibles.

## Casos de uso

- Traduccion de documentacion administrativa al santali: el modelo puede traducir avisos, formularios y guias oficiales del ingles al santali para comunidades hablantes de esta lengua en Jharkhand, Odisha y Bengala Occidental, siempre con revision humana por la falta de metricas publicadas.
- Localizacion de interfaces y contenidos web: integrado en un pipeline de pre-traduccion, permite generar borradores en santali que despues revisa un traductor nativo, reduciendo el coste frente a la traduccion manual desde cero.
- Subtitulado y transcripcion de material educativo: traduccion de subtitulos en ingles a santali para cursos y materiales de alfabetizacion, aprovechando que el modelo es ligero (211 M de parametros) y puede ejecutarse en CPU.
- Investigacion en traduccion de lenguas de bajos recursos: el checkpoint sirve como linea base para experimentos academicos sobre santali, un idioma con escasisimos recursos paralelos, y para comparar con otros sistemas NMT.
- Preservacion linguistica: generacion de corpus paralelos ingles-santali para diccionarios y archivos linguisticos, con curaduria posterior por parte de linguistas.
- Despliegue en entornos con recursos limitados: con 211 M de parametros, el modelo cabe en CPU o en GPUs de gama baja, lo que permite ofrecer traduccion en dispositivos sin infraestructura de datacenter.
- Prototipado de asistentes de traduccion bilingue: uso como backend de una API interna de traduccion para ONGs y administraciones que atienden a poblacion santali.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye metricas BLEU, chrF, COMET ni evaluaciones humanas, y no hay comparaciones con otros sistemas para el par ingles-santali.

## Requisitos de hardware

- VRAM estimada para inferencia en FP32: aproximadamente 0,85 GB para pesos (211 M x 4 bytes), mas overhead de activaciones y KV cache; en la practica, 1,5-2 GB.
- VRAM estimada en FP16/BF16: aproximadamente 0,45 GB para pesos; 1-1,5 GB con overhead.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM (GTX 1650, RTX 3050, T4). Para lotes grandes, A10G o L4.
- Cabe en GPU de consumo: si, en practicamente todas las GPU modernas, e incluso en CPU para inferencia por frases.
- Opciones de despliegue: `transformers` con `trust_remote_code=True`; exportacion a ONNX o CTranslate2 posible pero no documentada; vLLM, TGI y llama.cpp no estan soportados de forma nativa por el tipo de arquitectura y el codigo personalizado.
- Latencia y throughput estimados: no disponibles; al ser un modelo de 211 M de parametros, se espera un throughput alto en GPU (cientos de frases por segundo en lote), pero no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| nehaMe123/indictrans2-en-sat-v2-full | 211 M | no disponible | en-sat (inferido) | no disponible | Hugging Face, 19 descargas |
| ai4bharat/indictrans2-en-indic-dist-200M | ~200 M | no disponible | en a 11 lenguas indias (no santali) | MIT (familia IndicTrans2) | Hugging Face, ampliamente usado |
| ai4bharat/indictrans2-en-indic-1B | ~1 B | no disponible | en a 11 lenguas indias (no santali) | MIT (familia IndicTrans2) | Hugging Face, ampliamente usado |
| Helsinki-NLP/opus-mt-en-mul | ~77 M | no disponible | multilingue (sin santali garantizado) | CC-BY-4.0 | Hugging Face |

La comparativa es aproximada: los modelos oficiales de ai4bharat no cubren santali en sus variantes publicadas, por lo que este checkpoint cubre un par idiomatico que los modelos de referencia no ofrecen. La falta de licencia explicita es una desventaja clara frente a las alternativas oficiales.

## Limitaciones y advertencias

- La model card es una plantilla autogenerada sin informacion sobre sesgos, datos de entrenamiento ni evaluacion; no hay garantia de calidad de traduccion.
- Riesgo alto de alucinacion y de traducciones incorrectas en un par idiomatico con pocos recursos paralelos; se requiere revision humana en cualquier uso real.
- Licencia no disponible: no se puede asumir uso comercial permitido. Contactar con el autor antes de cualquier despliegue en produccion.
- Idiomas no declarados formalmente; el par en-sat se infiere del identificador y podria no coincidir con el comportamiento real del checkpoint.
- El uso de `custom_code` implica ejecutar codigo Python del repositorio con `trust_remote_code=True`, lo que supone un riesgo de seguridad si no se audita el codigo.
- Longitud de contexto desconocida; probablemente limitada (512 tokens en la familia IndicTrans2), inadecuada para documentos largos sin segmentacion previa.
- Sin soporte documentado de tool calling, agentes ni instrucciones; no debe usarse como modelo conversacional.
- Procedencia y linaje del checkpoint no verificados: no se confirma que derive del modelo oficial IndicTrans2 ni con que datos se ajusto.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/nehaMe123/indictrans2-en-sat-v2-full
- Paper de referencia de la familia IndicTrans2 (ai4bharat): https://arxiv.org/abs/2305.16307
- Repositorio IndicTrans2: https://github.com/AI4Bharat/IndicTrans2
- Paper citado en la plantilla (impacto ambiental, Lacoste et al. 2019): https://arxiv.org/abs/1910.09700
