# Helsinki-NLP/opus-mt-tc-base-en-sh

## Resumen

opus-mt-tc-base-en-sh es un modelo de traduccion automatica neuronal del proyecto OPUS-MT, desarrollado por el grupo de investigacion en tecnologia del lenguaje de la Universidad de Helsinki. Su tarea es traducir de ingles a serbocroata, entendido como el conjunto de variantes bosnio, croata y serbio en alfabeto latino y cirilico. El modelo pertenece a la generacion "tc-base" del proyecto, con arquitectura Marian transformer-align y aproximadamente 74,2 millones de parametros.

El modelo se distribuye a traves de Hugging Face en formato compatible con la libreria transformers (safetensors y PyTorch), con un tamano de repositorio de unos 0,9 GB. La relevancia actual radica en que ofrece traduccion de calidad razonable para un grupo de lenguas de bajos recursos, con licencia Apache 2.0 o CC-BY 4.0, y puede desplegarse en infraestructura muy modesta sin necesidad de GPU dedicada.

La model card indica que la traduccion se realiza desde ingles hacia las variantes bos_Latn, hbs, hrv, srp_Cyrl y srp_Latn, con etiquetas de idioma objetivo validas que permiten seleccionar la variante concreta. El modelo se publico en 2021 y fue subido al Hub en octubre de 2022.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Marian transformer-align (seq2seq) |
| Parametros totales | 74.220.303 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en (origen); bs, hr, sh, sr (destino: bos_Latn, hbs, hrv, srp_Cyrl, srp_Latn) |
| Licencia | Apache 2.0 o CC-BY 4.0 |
| Formato de pesos | safetensors, PyTorch (transformers); compatible con Marian NMT |

## Arquitectura y entrenamiento

El modelo emplea una arquitectura transformer-align de tipo encoder-decoder, implementada originalmente en Marian NMT, un framework de traduccion automatica escrito en C++, y convertida posteriormente a PyTorch para su uso con transformers. Con 74,2 millones de parametros, es un modelo base de tamano reducido orientado a inferencia eficiente.

Segun la model card, los datos de entrenamiento proceden del corpus OPUS y las tuberias de entrenamiento siguen los procedimientos de OPUS-MT-train. El identificador del modelo original es opus+bt-2021-04-20, lo que indica uso de back-translation en la generacion del modelo. No se detalla en la informacion disponible el numero exacto de tokens, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO; en un modelo NMT de este tipo lo habitual es el entrenamiento supervisado, pero no se confirma.

## Capacidades

- Traduccion automatica de ingles a serbocroata en sus variantes bosnio (latino), croata, serbio (cirilico y latino) y hbs.
- Seleccion de variante objetivo mediante etiquetas de idioma (por ejemplo, >>hrv<<, >>srp_Cyrl<<, >>bos_Latn<<).
- Generacion de texto secuencial (text2text-generation) orientada exclusivamente a traduccion.
- No dispone de tool calling, razonamiento multi-paso, capacidades de agente ni modo de pensamiento.
- No soporta vision, audio ni otras modalidades.
- Capacidad multilingue limitada al par origen-destino indicado; no es un modelo multilingue general.

## Casos de uso

- Traduccion de documentacion tecnica de productos dirigidos al mercado de los Balcanes: el modelo traduce textos de ingles a croata, serbio o bosnio con un modelo de 74 millones de parametros, ejecutable en CPU, lo que reduce costes en volumenes moderados de documentacion.
- Localizacion de interfaz de usuario y cadenas de aplicacion: integrado en un pipeline de localizacion que envia segmentos en ingles y selecciona la etiqueta de variante adecuada para cada mercado (hrv, srp_Cyrl, bos_Latn).
- Subtitulado y traduccion de contenidos de soporte: la naturaleza seq2seq permite traducir frases cortas de atencion al cliente con latencia baja en hardware modesto.
- Traduccion de articulos de noticias y contenidos web en lote: al ser un modelo pequeno, se puede servir en paralelo con vLLM u otras herramientas y procesar lotes grandes en pocas horas en un solo servidor.
- Preprocesamiento de corpus para investigacion en PLN: traducir datasets en ingles a las variantes objetivo para estudios comparativos o para crear datos de entrenamiento en lenguas de bajos recursos.
- Traduccion en entornos con recursos limitados (edge o contenedores pequenos): su tamano de 0,9 GB en disco y 74 millones de parametros permiten desplegarlo en dispositivos sin GPU, como Raspberry Pi o contenedores en cloud de gama baja.

## Benchmarks y rendimiento

Los datos siguientes corresponden al model-index declarado por el autor y no estan verificados externamente.

| Tarea | Dataset | BLEU | chr-F |
|---|---|---|---|
| eng-hrv | flores200-dev | 28,1 | 0,57963 |
| eng-srp_Cyrl | flores200-dev | 32,2 | 0,60096 |
| eng-hrv | flores200-devtest | 28,9 | 0,58652 |
| eng-srp_Cyrl | flores200-devtest | 31,7 | 0,59874 |
| eng-hrv | flores101-devtest | 28,7 | 0,586 |
| eng-srp_Cyrl | flores101-devtest | 31,7 | 0,59874 |
| eng-bos_Latn | tatoeba-test-v2021-08-07 | 46,3 | 0,666 |
| eng-hbs | tatoeba-test-v2021-08-07 | 42,1 | 0,631 |
| eng-hrv | tatoeba-test-v2021-08-07 | 49,7 | 0,691 |
| eng-srp_Cyrl | tatoeba-test-v2021-08-07 | 45,1 | 0,645 |
| eng-srp_Latn | tatoeba-test-v2021-08-07 | 39,8 | 0,613 |

No se dispone de comparaciones con otros modelos en la informacion proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia: al tratarse de un modelo de 74 millones de parametros, la inferencia en precision completa ocupa aproximadamente 0,3 GB, por lo que cabe holgadamente en cualquier GPU consumer e incluso en CPU.
- GPU recomendadas: no requiere GPU dedicada; funciona en CPU. Cualquier GPU consumer reciente (por ejemplo, RTX 3060 o superior) es mas que suficiente. No se recomienda asignar A100 o H100 salvo por volumen extremo de solicitudes.
- Cabe en GPU consumer: si, en practicamente cualquier GPU consumer y tambien en CPU.
- Opciones de despliegue: transformers (PyTorch), Marian NMT nativo y potencialmente servidores de inferencia compatibles con seq2seq; el tag endpoints_compatible indica compatibilidad con los Inference Endpoints de Hugging Face.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento (eng-hrv BLEU) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Helsinki-NLP/opus-mt-tc-base-en-sh | 74,2 M | no disponible | 28,9 (flores200-devtest) | Apache 2.0 / CC-BY 4.0 | Hugging Face |
| Helsinki-NLP/opus-mt-tc-big-en-sh | no disponible | no disponible | no disponible | no disponible | no disponible |
| Alternativas multilingues genericas (por ejemplo, NLLB-200) | no disponible | no disponible | no disponible | no disponible | no disponible |

Los datos de modelos comparables no estaban disponibles en la informacion proporcionada, por lo que no es posible ofrecer una comparativa cuantitativa fiable.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan en la informacion disponible; los modelos NMT entrenados con OPUS pueden heredar sesgos de los corpus web utilizados.
- Riesgo de alucinacion: al ser un modelo seq2seq de traduccion pura, el riesgo principal es la traduccion incorrecta o la omision de contenido en segmentos largos o ambiguos, mas que la generacion inventada.
- Limitaciones de contexto o idioma: el modelo solo traduce de ingles a serbocroata; no soporta direccion inversa ni otros pares idiomaticos. La longitud de contexto no se especifica; los modelos Marian suelen verse limitados a segmentos de una o pocas frases.
- Restricciones de licencia: la model card indica doble licencia Apache 2.0 o CC-BY 4.0; para uso comercial es recomendable revisar los terminos aplicables.
- Caveats para produccion: los resultados de benchmarks no estan verificados externamente; la calidad puede degradarse en dominios muy especializados (medicina, juridico) o en textos muy largos; la variante de destino debe seleccionarse explicitamente mediante etiquetas cuando el texto no es univoco.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Helsinki-NLP/opus-mt-tc-base-en-sh
- Repositorio OPUS-MT: https://github.com/Helsinki-NLP/Opus-MT
- Repositorio OPUS-MT-train: https://github.com/Helsinki-NLP/OPUS-MT-train
- Proyecto Marian NMT: https://marian-nmt.github.io/
- Corpus OPUS: https://opus.nlpl.eu/
- Modelo original (opus+bt-2021-04-20): https://object.pouta.csc.fi/Tatoeba-MT-models/eng-hbs/opus+bt-2021-04-20.zip
- README de modelos eng-hbs del Tatoeba Challenge: https://github.com/Helsinki-NLP/Tatoeba-Challenge/tree/master/models/eng-hbs/README.md
- Documentacion de Marian en transformers: https://huggingface.co/docs/transformers/model_doc/marian
