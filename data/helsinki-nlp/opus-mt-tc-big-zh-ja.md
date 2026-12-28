# Helsinki-NLP/opus-mt-tc-big-zh-ja

## Resumen

opus-mt-tc-big-zh-ja es un modelo de traduccion automatica neuronal (NMT) para el par de idiomas chino (zho) a japones (jpn), desarrollado por el grupo de investigacion en tecnologia del lenguaje de la Universidad de Helsinki. Forma parte del proyecto OPUS-MT, una iniciativa que publica modelos de traduccion abiertos para un gran numero de combinaciones linguisticas.

El modelo emplea una arquitectura transformer-big de tipo seq2seq (Marian NMT) con 209.158.401 parametros totales, entrenada sobre el corpus opusTCv20210807 y convertida a PyTorch para su uso con la libreria transformers. Se distribuye bajo licencia dual Apache 2.0 o CC-BY 4.0, lo que facilita su uso comercial y su integracion en productos.

Su relevancia actual radica en que ofrece una alternativa abierta y ligera para traduccion zh-ja sin depender de APIs propietarias, con un rendimiento declarado de 24,6 BLEU y 0,2779 chr-F en el conjunto de test tatoeba-test-v2021-08-07 (2.497 frases, 21.956 palabras), y con despliegue compatible con endpoints de Hugging Face.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer seq2seq (Marian NMT, variante transformer-big) |
| Parametros totales | 209.158.401 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | chino (origen), japones (destino) |
| Licencia | Apache 2.0 o CC-BY 4.0 (dual) |
| Formato de pesos | safetensors, PyTorch y TensorFlow (repositorio de 3,1 GB) |

## Arquitectura y entrenamiento

Arquitectura de traduccion automatica neuronal seq2seq basada en transformer-big de Marian NMT, implementada originalmente en C++ y convertida a PyTorch para su uso con transformers (clases MarianMTModel y MarianTokenizer). El modelo es denso, sin mezcla de expertos, con 209 millones de parametros y tokenizacion SentencePiece de 32.000 tokens (spm32k,spm32k) para origen y destino.

El entrenamiento utiliza datos del corpus opusTCv20210807, recopilado a traves del proyecto OPUS y procesado con los pipelines de OPUS-MT-train. El modelo original fue publicado el 28 de julio de 2022 (nota de la model card: 2022-07-28) y el repositorio de Hugging Face se creo el 12 de agosto de 2022. No se especifican en la informacion disponible el numero exacto de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de alineacion como RLHF o DPO; se trata de un modelo supervisado de traduccion puro.

## Capacidades

- Traduccion de texto de chino a japones, incluyendo frases cortas y conversacionales.
- Generacion texto-a-texto dentro del par de idiomas configurado.
- Funcionamiento como pipeline de traduccion en transformers (`pipeline("translation")`) y mediante MarianMTModel.
- Compatible con inference endpoints de Hugging Face.
- Soporte de procesamiento por lotes con padding.
- No incluye tool calling, capacidades de agente, razonamiento multi-paso, vision, audio ni modo de razonamiento (etiquetas think).

## Casos de uso

- Traduccion de documentacion tecnica y fichas de producto de fabricantes chinos al japones: el modelo procesa frases y parrafos con la calidad suficiente para preedicion en catalogos y manuales, reduciendo el trabajo de revisores humanos.
- Localizacion de interfaz de usuario y microtextos: su entrenamiento con datos de OPUS incluye frases cortas, lo que lo hace adecuado para traducir cadenas de aplicaciones moviles y tiendas de aplicaciones del chino al japones.
- Atencion al cliente transfronteriza: integrado en un backend de soporte, permite traducir en tiempo real las consultas de usuarios de habla china a japones para agentes o bases de conocimiento, sin costes de API externa.
- Moderacion y analisis de contenidos: los equipos que monitorizan comentarios o resenas en chino pueden traducirlos al japones antes de pasarlos por clasificadores o modelos de analisis de sentimiento entrenados solo en japones.
- Sistemas de traduccion en el navegador o aplicaciones de escritorio: al ser un modelo de 209 millones de parametros, puede ejecutarse en infraestructura ligera o en local, lo que permite ofrecer traduccion de paginas web chinas a usuarios japoneses sin conexion a servicios en la nube.
- Preprocesamiento de corpus para investigacion: los investigadores pueden generar corpus paralelos zh-ja de forma masiva con un modelo abierto y de licencia permisiva, util como paso previo a entrenamientos adicionales o para estudios linguisticos contrastivos.

## Benchmarks y rendimiento

Resultados declarados por el autor en el modelo index (no verificados, `verified: false`):

| Par de idiomas | Conjunto de test | BLEU | chr-F | Frases | Palabras |
|---|---|---|---|---|---|
| zho-jpn | tatoeba-test-v2021-08-07 | 24,6 | 0,27790 | 2.497 | 21.956 |

No se han publicado resultados de benchmarks en la informacion disponible mas alla de los datos anteriores (MMLU, HumanEval, GSM8K u otros no aplican a un modelo de traduccion ni estan incluidos).

## Requisitos de hardware

- VRAM estimada para inferencia en precision completa (float32): aproximadamente 0,8-1 GB solo para pesos, mas el overhead de activaciones y batch, en torno a 2-4 GB en funcion del tamano del lote y la longitud de las frases.
- En cuantizacion de 8 bits (si se convierte manualmente, aunque el modelo no publica cuantizaciones oficiales), el consumo puede reducirse aproximadamente a la mitad; no hay cuantizaciones GGUF ni GPTQ publicadas en el repositorio.
- GPU recomendadas: cabe con holgura en cualquier GPU consumer moderna (RTX 3060, RTX 4070, RTX 4090) e incluso puede ejecutarse en CPU con tiempos de inferencia razonables por su tamano reducido.
- Opciones de despliegue: transformers (MarianMTModel), pipeline("translation"), inference endpoints de Hugging Face y servidores tipo TGI. No se garantiza compatibilidad nativa con llama.cpp, Ollama o vLLM para este formato Marian.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | BLEU zh-ja (Tatoeba) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Helsinki-NLP/opus-mt-tc-big-zh-ja | 209,2 M | no disponible | 24,6 | Apache 2.0 / CC-BY 4.0 | Hugging Face |
| Otros modelos opus-mt-tc-big para pares chinos (p. ej. zh-en) | no disponible | no disponible | no disponible | Apache 2.0 / CC-BY 4.0 | Hugging Face |
| Modelos NMT comerciales (API) | no disponible | no disponible | no disponible | propietaria | API de pago |

No se dispone en la informacion proporcionada de datos comparativos de otros modelos zh-ja concretos (parametros, contexto, BLEU o licencia). La comparativa mas directa dentro del proyecto OPUS-MT serian los modelos de diferentes variantes (transformer-base frente a transformer-big) y otros pares linguisticos, pero no se han aportado numeros.

## Limitaciones y advertencias

- Sesgos y contenidos: el modelo fue entrenado con datos publicos de OPUS que pueden contener contenido ofensivo, disturbios o estereotipos historicos y actuales; se recomienda revision humana en usos sensibles.
- Riesgo de alucinacion o traduccion inventada: como cualquier NMT, puede generar salidas plausibles pero incorrectas en frases ambiguas, dominio muy especializado o texto mal formado.
- Direccionalidad: el modelo solo traduce de chino a japones; no soporta ja-zh, cadenas con varios idiomas ni deteccion automatica de idioma.
- Limitaciones de contexto: la longitud de contexto no esta documentada; el modelo fue entrenado con frases, por lo que los parrafos muy largos deben segmentarse.
- Licencia dual: Apache 2.0 o CC-BY 4.0; en ambos casos el uso comercial esta permitido, pero CC-BY exige atribucion, y en Apache 2.0 se deben conservar avisos y licencia.
- Resultados de benchmark no verificados: los valores BLEU y chr-F del modelo index tienen `verified: false`, por lo que deben tratarse como declarados por el autor y no auditados de forma independiente.
- No es un modelo generativo general: no debe usarse como chatbot ni para tareas fuera de la traduccion.
- Caveat para produccion: la evaluacion se realizo sobre Tatoeba, un conjunto de frases cortas y relativamente sencillo; el rendimiento en dominios legales, medicos o tecnicos puede ser inferior al del benchmark.

## Enlaces

- Hugging Face: https://huggingface.co/Helsinki-NLP/opus-mt-tc-big-zh-ja
- Repositorio OPUS-MT: https://github.com/Helsinki-NLP/Opus-MT
- Repositorio OPUS-MT-train: https://github.com/Helsinki-NLP/OPUS-MT-train
- Tatoeba Translation Challenge: https://github.com/Helsinki-NLP/Tatoeba-Challenge/
- README del par zho-jpn en Tatoeba-Challenge: https://github.com/Helsinki-NLP/Tatoeba-Challenge/tree/master/models/zho-jpn/README.md
- Documentacion de MarianNMT en transformers: https://huggingface.co/docs/transformers/model_doc/marian
- Marco Marian NMT: https://marian-nmt.github.io/
- Corpus OPUS: https://opus.nlpl.eu/
- Modelo original (Marian): https://object.pouta.csc.fi/Tatoeba-MT-models/zho-jpn/opusTCv20210807-sepvoc_transformer-big_2022-07-28.zip
- Traducciones de test: https://object.pouta.csc.fi/Tatoeba-MT-models/zho-jpn/opusTCv20210807-sepvoc_transformer-big_2022-07-28.test.txt
- Puntuaciones de test: https://object.pouta.csc.fi/Tatoeba-MT-models/zho-jpn/opusTCv20210807-sepvoc_transformer-big_2022-07-28.eval.txt
- Publicacion OPUS-MT: https://aclanthology.org/2020.eamt-1.61/
- Publicacion Tatoeba Translation Challenge: https://aclanthology.org/2020.wmt-1.139/
