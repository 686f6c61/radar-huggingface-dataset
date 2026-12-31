# Helsinki-NLP/opus-mt-tc-big-itc-eu

## Resumen

opus-mt-tc-big-itc-eu es un modelo de traducción automática neuronal desarrollado por el Grupo de Tecnología del Lenguaje de la Universidad de Helsinki, dentro del proyecto OPUS-MT. Traduce desde lenguas itálicas (francés, italiano y español) hacia euskera, con el par español-euskera (spa-eus) como combinación principal documentada. El modelo pertenece a la familia transformer-big de MarianNMT, una implementación eficiente de traducción neuronal escrita en C++ puro y posteriormente convertida a PyTorch mediante la librería transformers.

El modelo cuenta con aproximadamente 234,7 millones de parámetros y se publicó el 23 de julio de 2022 como parte de la campaña Tatoeba-Challenge (versión de datos opusTCv20210807). En el conjunto de pruebas tatoeba-test-v2021-08-07 obtiene un BLEU de 32,4 y un chr-F de 0,607 en la dirección español-euskera, sobre 1.850 frases y 10.945 palabras. Es relevante porque cubre un par de lenguas de recursos limitados —el euskera— con una licencia permisiva (Apache 2.0 o CC-BY 4.0) que facilita su uso comercial y su integración en pipelines de traducción de producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (Marian NMT, variante transformer-big) |
| Parametros totales | 234.678.851 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No especificados por el autor; los pesos se distribuyen en safetensors, PyTorch y TensorFlow, por lo que son cuantizables con herramientas estándar (int8, fp16, etc.) |
| Idiomas soportados | Origen: francés (fra), italiano (ita), español (spa); destino: euskera (eus). Par principal: spa-eus |
| Licencia | Apache 2.0 o CC-BY 4.0 |
| Formato de pesos | Safetensors, PyTorch, TensorFlow |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura transformer-big de MarianNMT, un encoder-decoder con atención estándar y preprocesado SentencePiece con vocabularios de 32.000 tokens (spm32k, spm32k). Los datos de entrenamiento provienen de opusTCv20210807, un corpus compilado a partir del proyecto OPUS (https://opus.nlpl.eu/) que reúne datos paralelos de múltiples fuentes públicas. Las tuberías de entrenamiento se basan en OPUS-MT-train y el modelo original se distribuye como opusTCv20210807_transformer-big_2022-07-23.zip.

No se documenta en la información disponible el uso de RLHF, DPO u otras técnicas de alineación posteriores al entrenamiento supervisado. Tampoco se especifica el número total de tokens de entrenamiento ni la composición detallada del dataset más allá de su origen en OPUS y opusTCv20210807.

## Capacidades

- Traducción automática de texto desde francés, italiano y español hacia euskera, con especialización en el par spa-eus.
- Generación de texto texto-a-texto en el marco de la tarea de traducción (pipeline text2text-generation).
- Manejo de múltiples idiomas de origen etiquetados en el propio modelo (itc incluye fra, ita, spa), lo que permite un modelo único para varios idiomas fuente hacia el euskera.
- Compatible con el ecosistema transformers de Hugging Face mediante MarianMTModel y MarianTokenizer.
- No se documentan capacidades de tool calling, agentes, razonamiento multimodal, visión, audio ni modo de pensamiento (thinking mode).

## Casos de uso

- Traducción de contenidos web al euskera: el modelo permite traducir páginas y documentación desde español, francés o italiano al euskera de forma automática, aprovechando su licencia permisiva para integrarlo en CMS o pipelines editoriales.
- Localización de interfaces y software: puede incorporarse a flujos de localización continua para generar borradores en euskera de cadenas de texto, mensajes de error y documentación de usuario.
- Atención ciudadana y administración pública: útil para traducir comunicaciones institucionales y formularios desde el español al euskera, dada su cobertura del par de lenguas oficiales en comunidades bilingües.
- Traducción de documentación técnica y académica: permite generar versiones preliminares en euskera de manuales y artículos, que después se revisan por traductores humanos.
- Subtitulado y doblaje: puede emplearse para la primera pasada de traducción de guiones y subtítulos desde español, francés o italiano hacia el euskera.
- Investigación en traducción automática de lenguas de recursos limitados: sirve como referencia y punto de partida para experimentos sobre el euskera, con resultados de evaluación públicos en tatoeba-test-v2021-08-07.
- Integración en pipelines de procesamiento de texto: su compatibilidad con transformers y su tamaño moderado permiten desplegarlo en servicios de traducción por lotes dentro de sistemas más amplios.

## Benchmarks y rendimiento

| Langpair | Testset | chr-F | BLEU | #sent | #words |
|---|---|---|---|---|---|
| spa-eus | tatoeba-test-v2021-08-07 | 0.60699 | 32.4 | 1850 | 10945 |

No se han publicado otros resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: con 234,7 millones de parámetros, en fp16 el modelo ocupa aproximadamente 0,5 GB de pesos; en fp32 alrededor de 0,9 GB. El tamaño del repositorio (2,5 GB) incluye pesos en varios formatos.
- GPU recomendadas: puede ejecutarse con fluidez en GPUs consumer modernas como RTX 3060, RTX 4070 o RTX 4090; en entornos de servidor, A100, H100 o L4 ofrecen margen sobrado y alta concurrencia.
- Cabe en GPU consumer: sí, en cualquier GPU con al menos 2-4 GB de VRAM libre, e incluso en CPU para uso por lotes moderado.
- Opciones de despliegue: transformers (MarianMTModel), originalmente MarianNMT en C++, y exportación a formatos compatibles con llama.cpp/Ollama no aplica directamente al ser un modelo encoder-decoder de traducción; el despliegue típico es mediante la API de transformers o servidores de inferencia que soporten MarianMT. La pipeline `translation` fue eliminada en transformers 5, por lo que se recomienda usar MarianMTModel directamente o instalar transformers<5.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Helsinki-NLP/opus-mt-tc-big-itc-eu | 234,7 M | No disponible | BLEU 32,4 / chr-F 0,607 en spa-eus (tatoeba-test-v2021-08-07) | Apache 2.0 o CC-BY 4.0 | Hugging Face, MarianNMT |
| Otros modelos opus-mt-tc-big para pares con eus | No disponible | No disponible | No disponible | Apache 2.0 o CC-BY 4.0 | Hugging Face |
| Modelos de traducción multilingües genéricos (p. ej. NLLB) | No disponible | No disponible | No disponible en la información proporcionada | No disponible | No disponible |

No se dispone de datos comparativos detallados de alternativas en la información proporcionada.

## Limitaciones y advertencias

- El modelo se entrenó con datos públicos de OPUS que pueden contener contenido perturbador, ofensivo o estereotipos históricos y actuales; el propio autor lo advierte en la model card.
- Riesgo de alucinación y errores de traducción: como todo modelo NMT, puede producir traducciones incorrectas, omitir matices o inventar contenido en frases ambiguas o poco frecuentes.
- Limitaciones de contexto: no se documenta la longitud máxima de secuencia; conviene validar el comportamiento con entradas largas antes de usarlo en producción.
- Cobertura lingüística restringida: el modelo traduce hacia euskera desde francés, italiano o español; no está diseñado para otros idiomas de origen ni para traducción inversa.
- Restricciones de licencia: la licencia es Apache 2.0 o CC-BY 4.0; en caso de usar la vía CC-BY 4.0 debe incluirse la atribución correspondiente.
- Caveat técnico: la pipeline `translation` fue eliminada en transformers 5; si se depende de ella, debe instalarse transformers<5 o adaptar el código a MarianMTModel y MarianTokenizer.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Helsinki-NLP/opus-mt-tc-big-itc-eu
- Proyecto OPUS-MT: https://github.com/Helsinki-NLP/Opus-MT
- MarianNMT: https://marian-nmt.github.io/
- OPUS: https://opus.nlpl.eu/
- Repositorio OPUS-MT-train: https://github.com/Helsinki-NLP/OPUS-MT-train
- README de OPUS-MT itc-eus: https://github.com/Helsinki-NLP/Tatoeba-Challenge/tree/master/models/itc-eus/README.md
- Documentación de Marian en transformers: https://huggingface.co/docs/transformers/model_doc/marian
- Tatoeba Translation Challenge: https://github.com/Helsinki-NLP/Tatoeba-Challenge/
- Modelo original (zip): https://object.pouta.csc.fi/Tatoeba-MT-models/itc-eus/opusTCv20210807_transformer-big_2022-07-23.zip
- Traducciones del test set: https://object.pouta.csc.fi/Tatoeba-MT-models/itc-eus/opusTCv20210807_transformer-big_2022-07-23.test.txt
- Evaluación del test set: https://object.pouta.csc.fi/Tatoeba-MT-models/itc-eus/opusTCv20210807_transformer-big_2022-07-23.eval.txt
- Artículo Democratizing neural machine translation with OPUS-MT: https://doi.org/10.1007/s10579-023-09704-w
- Artículo The Tatoeba Translation Challenge: https://aclanthology.org/2020.wmt-1.139/
- Referencia sobre sesgos (Sheng et al., 2021): https://aclanthology.org/2021.acl-long.330.pdf
- Referencia sobre sesgos (Bender et al., 2021): https://dl.acm.org/doi/pdf/10.1145/3442188.3445922
