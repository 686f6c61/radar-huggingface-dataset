# Helsinki-NLP/opus-mt-tc-bible-big-pqw-fra_ita_por_spa

## Resumen

`opus-mt-tc-bible-big-pqw-fra_ita_por_spa` es un modelo de traducción automática neuronal desarrollado por el grupo de investigación en tecnología del lenguaje de la Universidad de Helsinki, dentro del proyecto OPUS-MT. Traduce desde un conjunto de lenguas malayo-polinesias occidentales (código colectivo `pqw`: ace, ban, bcl, ceb, fil, ilo, jv, mg, ms, su, war, entre otras) hacia cuatro lenguas de destino: francés, italiano, portugués y español.

Se trata de un transformer-big entrenado originalmente con Marian NMT y convertido a PyTorch para la librería `transformers`. Cuenta con 238.604.601 parámetros y un tamaño de repositorio de 1,9 GB, y forma parte de la serie `opus-mt-tc-bible` de la Tatoeba Translation Challenge, que incorpora datos bíblicos paralelos y datos de HPLT para cubrir lenguas con pocos recursos.

Su relevancia radica en que ofrece una única arquitectura multi-destino que cubre más de 50 lenguas de origen, algo poco frecuente para idiomas de Indonesia y Filipinas con escasa presencia en sistemas comerciales de traducción. La licencia Apache 2.0 y el formato safetensors facilitan su uso tanto en investigación como en producción.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer-big (seq2seq, Marian NMT) |
| Parámetros totales | 238.604.601 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible (pesos en fp32/fp16 compatibles con cuantización estándar de PyTorch) |
| Idiomas soportados | Origen (pqw): ace, ban, bcl, btd, bth, bto, bts, btx, bug, ceb, cgc, ch, dtp, fil, gor, hil, iba, id, ify, ilo, it, jv, krj, ljp, mad, mak, mbb, mbt, mg, mhy, mog, mrw, ms, msm, mta, mwv, nia, nij, obo, pag, pam, pau, rej, sas, sda, sml, su, sxn, tbl, war. Destino: fra, ita, por, spa |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (también disponible en PyTorch) |

## Arquitectura y entrenamiento

El modelo es un transformer encoder-decoder de configuración "big" de Marian NMT, implementado en C++ y posteriormente convertido a PyTorch. Emplea tokenización SentencePiece con vocabulario de 32.000 tokens para origen y destino (`spm32k,spm32k`). El destino se selecciona mediante un token inicial especial (`>>fra<<`, `>>ita<<`, `>>por<<`, `>>spa<<` o `>>xxx<<`), lo que permite reutilizar un mismo checkpoint para cuatro lenguas de salida.

Los datos de entrenamiento provienen del paquete `opusTCv20230926max50+bt+jhubc`, parte de la Tatoeba Translation Challenge, e incluyen corpus de OPUS, el corpus bíblico paralelo masivo y datos bilingües de HPLT. El sufijo `bt` indica back-translation y `jhubc` hace referencia al uso de datos de JHUC. La model card no detalla el número total de tokens de entrenamiento ni si se aplicaron etapas de RLHF o DPO; en este tipo de modelos NMT supervisados no suele emplearse ajuste por preferencias.

## Capacidades

- Traducción de texto de más de 50 lenguas malayo-polinesias hacia francés, italiano, portugués y español.
- Selección de lengua de destino mediante token inicial (`>>fra<<`, `>>ita<<`, `>>por<<`, `>>spa<<`).
- Generación texto-a-texto genérica derivada de la tarea de traducción.
- Procesamiento por lotes con padding mediante `MarianTokenizer` y `MarianMTModel`.
- No soporta tool calling, agentes, razonamiento multi-paso, visión ni audio.
- Capacidad multilingüe limitada a las direcciones indicadas; no se documenta traducción inversa (de fra/ita/por/spa hacia pqw).

## Casos de uso

- Traducción de contenidos bíblicos y religiosos: el modelo se entrenó en parte con el corpus bíblico paralelo masivo, por lo que es adecuado para digitalizar y traducir materiales eclesiásticos en lenguas filipinas e indonesias hacia español, francés, italiano o portugués.
- Localización de documentación para comunidades lingüísticas de Indonesia y Filipinas: permite llevar avisos, guías y materiales educativos en cebuano, javanés, tagalo, ilocano o malayo a las cuatro lenguas europeas de destino con un único checkpoint.
- Traducción de corpus académicos o de archivo: investigadores que trabajan con textos históricos o antropológicos en lenguas malayo-polinesias pueden generar traducciones aproximadas a español para análisis comparativo.
- Integración en pipelines de procesamiento por lotes: al ser compatible con `transformers` (clase `MarianMTModel`), se puede desplegar en servidores con GPU modesta para traducir grandes volúmenes de frases sin depender de API externas.
- Preservación lingüística y catalogación: bibliotecas y archivos pueden traducir metadatos y descripciones en lenguas minoritarias a español para facilitar su indexación y búsqueda.
- Sistemas de subtitulado o transcripción multilingüe: en combinación con un ASR que detecte lenguas del archipiélago, el modelo puede producir subtítulos en las lenguas de destino soportadas.
- Evaluación comparativa de NMT de bajos recursos: sirve como referencia frente a modelos comerciales o multilingües más grandes para medir la calidad en pares de baja disponibilidad.

## Benchmarks y rendimiento

| Tarea | Dataset | Métrica | Valor | Verificado |
|---|---|---|---|---|
| Translation multi-multi | tatoeba-test-v2020-07-28-v2023-09-26 | BLEU | 35.3 | No |
| Translation multi-multi | tatoeba-test-v2020-07-28-v2023-09-26 | chr-F | 0.57349 | No |

Los valores provienen del `model-index` declarado por el autor y no están verificados por terceros.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1 GB en fp32 (238,6 M de parámetros) más memoria para activaciones y lotes; en fp16 o bfloat16 se reduce a unos 0,5 GB de pesos.
- GPU recomendadas: cualquier GPU con 4 GB o más de VRAM es suficiente; funcionan sin problema RTX 3060, RTX 4070, RTX 4090, A100 o H100, aunque estas dos últimas quedan sobredimensionadas.
- Cabe holgadamente en GPU de consumo (GTX 1650, RTX 3050, etc.) e incluso en CPU para volúmenes moderados.
- Opciones de despliegue: `transformers` con `MarianMTModel` (recomendado, ya que la pipeline `translation` se eliminó en transformers 5), exportación a ONNX, y despliegue en servidores de inferencia que soporten modelos Marian. No hay GGUF nativo publicado.
- Latencia y throughput: no disponibles en la información proporcionada; por el tamaño del modelo, se espera un throughput alto en GPU y uso viable en CPU para lotes pequeños.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Cobertura | Rendimiento |
|---|---|---|---|---|---|
| opus-mt-tc-bible-big-pqw-fra_ita_por_spa | 238,6 M | no disponible | Apache 2.0 | pqw -> fra/ita/por/spa | BLEU 35.3 (Tatoeba multi-multi) |
| Otros modelos OPUS-MT de la serie tc-bible | no disponible | no disponible | Apache 2.0 | pares específicos de bajos recursos | no disponible en esta ficha |
| Modelos NMT comerciales (Google Translate, DeepL) | no disponible | no disponible | propietaria | decenas de lenguas, incluida parte de pqw | no disponible |
| NLLB-200 (Meta) | hasta 54.500 M | 512 tokens (aprox.) | CC-BY-NC 4.0 | 200 lenguas | no disponible en esta ficha |

No se dispone de cifras comparativas verificadas para los modelos alternativos en la información proporcionada.

## Limitaciones y advertencias

- El modelo está entrenado sobre datos públicos que pueden contener contenido ofensivo o estereotipos históricos y actuales; la model card incluye un aviso explícito al respecto.
- Solo traduce en la dirección pqw -> fra/ita/por/spa; no hay soporte documentado para la dirección inversa.
- La calidad puede degradarse en lenguas de origen con muy pocos datos, como las de las Islas Menores de la Sonda o variedades regionales filipinas.
- No se han publicado métricas desglosadas por par de lenguas ni por lengua de destino, por lo que el BLEU global de 35,3 puede no reflejar el rendimiento en todos los pares.
- Es un modelo de traducción puro: no tiene capacidad de razonamiento, tool calling ni generación libre fiable fuera del ámbito de traducción.
- Aunque la licencia Apache 2.0 permite uso comercial, conviene revisar los derechos de los corpus de entrenamiento subyacentes (OPUS, datos bíblicos, HPLT) si el uso comercial es sensible.
- En transformers 5 la pipeline `translation` ya no está disponible; debe usarse directamente `MarianMTModel` o fijar `transformers<5`.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Helsinki-NLP/opus-mt-tc-bible-big-pqw-fra_ita_por_spa
- Repositorio OPUS-MT: https://github.com/Helsinki-NLP/Opus-MT
- Repositorio OPUS-MT-train: https://github.com/Helsinki-NLP/OPUS-MT-train
- Marian NMT: https://marian-nmt.github.io/
- Documentación de Marian en transformers: https://huggingface.co/docs/transformers/model_doc/marian
- Tatoeba Translation Challenge: https://github.com/Helsinki-NLP/Tatoeba-Challenge/
- Dashboard OPUS-MT: https://opus.nlpl.eu/dashboard/index.php?pkg=opusmt&test=all&scoreslang=all&chart=standard&model=Tatoeba-MT-models/pqw-fra%2Bita%2Bpor%2Bspa/opusTCv20230926max50%2Bbt%2Bjhubc_transformer-big_2024-08-17
- Corpus OPUS: https://opus.nlpl.eu/
- HPLT bilingual data v1: https://hplt-project.org/datasets/v1
- Corpus bíblico paralelo masivo: https://aclanthology.org/L14-1215/
- Modelo original Marian: https://object.pouta.csc.fi/Tatoeba-MT-models/pqw-fra+ita+por+spa/opusTCv20230926max50+bt+jhubc_transformer-big_2024-08-17.zip
