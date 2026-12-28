# Helsinki-NLP/opus-mt-tc-bible-big-trk-deu_eng_fra_por_spa

## Resumen

El modelo `opus-mt-tc-bible-big-trk-deu_eng_fra_por_spa` es un sistema de traducción automática neuronal multilingüe desarrollado por el grupo de investigación en tecnología del lenguaje de la Universidad de Helsinki, dentro del proyecto OPUS-MT. Resuelve la traducción desde 22 lenguas túrquicas (entre ellas turco, azerí, kazajo, uzbeko, kirguís, tártaro, bashkir, chuvasio, gagauzo, carelio, kumyk, nogayo, salar, tuvano, uigur, turcomano y variantes históricas como otomano) hacia cinco lenguas de destino: alemán, inglés, francés, portugués y español.

Está construido sobre la arquitectura transformer-big de Marian NMT, un framework de traducción escrito en C++ y convertido posteriormente a PyTorch mediante la librería transformers de Hugging Face. Con 238.822.926 parámetros y un tamaño de repositorio de 1,9 GB, es un modelo compacto pensado para inferencia eficiente en entornos de producción, no para generación abierta.

Su relevancia actual radica en cubrir combinaciones lingüísticas poco representadas en los grandes modelos generativos, especialmente lenguas túrquicas con recursos limitados, con una licencia Apache-2.0 permisiva y una integración directa en el ecosistema transformers.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer-big (Marian NMT), encoder-decoder |
| Parametros totales | 238.822.926 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors, sin variantes GGUF publicadas) |
| Idiomas soportados | 22 lenguas túrquicas de origen (alt, az, ba, crh, cv, gag, kaa, kjh, kk, krc, kum, ky, nog, ota, otk, sah, tk, tr, tt, tyv, ug, uz) y 5 de destino (de, en, es, fr, pt) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (PyTorch) |

## Arquitectura y entrenamiento

El modelo emplea la arquitectura transformer-big de Marian NMT, un encoder-decoder estándar con mecanismos de atención completos, sin innovaciones como atención lineal o decodificación especulativa. La tokenización se realiza con SentencePiece con vocabulario de 32.000 tokens (spm32k) tanto en origen como en destino. La selección de la lengua de destino se controla mediante un token inicial con formato `>>id<<`, por ejemplo `>>spa<<` o `>>eng<<`.

El entrenamiento se realizó sobre el corpus `opusTCv20230926max50+bt+jhubc`, procedente del OPUS corpus y de la Tatoeba Translation Challenge, con datos bilingües de HPLT v1 y el corpus bíblico masivamente paralelo. El sufijo `bt` indica back-translation y `jhubc` hace referencia a datos de la Universidad de Johns Hopkins. No se dispone de información sobre el número exacto de tokens de entrenamiento ni sobre el uso de RLHF o DPO, que en un modelo de traducción supervisada no son habituales.

## Capacidades

- Traducción automática desde 22 lenguas túrquicas hacia alemán, inglés, francés, portugués y español.
- Selección de lengua de destino mediante token inicial `>>id<<`.
- Generación texto-a-texto en el sentido amplio de la tarea translation.
- Procesamiento por lotes con padding mediante MarianTokenizer y MarianMTModel.
- No dispone de tool calling, function calling, modo de razonamiento, capacidades de agente ni multimodalidad.
- Capacidad multilingüe limitada a las combinaciones origen-destino indicadas; no traduce entre las cinco lenguas de destino ni desde ellas hacia las túrquicas.

## Casos de uso

- Traducción de documentación técnica y manuales de producto desde turco o azerí hacia inglés o español: el modelo permite procesar lotes de frases con padding y seleccionar el destino con `>>eng<<` o `>>spa<<`, integrándose en pipelines de localización.
- Atención al cliente en mercados túrquicos: traducción de tickets y conversaciones desde kazajo, uzbeko o turco hacia inglés para su clasificación posterior por un sistema de soporte.
- Traducción de contenido editorial y noticias desde lenguas túrquicas de recursos limitados (kirguís, tuvano, uigur) hacia español o francés, donde los modelos generativos grandes suelen tener cobertura escasa.
- Procesamiento de corpus históricos en turco otomano (`ota`) hacia inglés o alemán para proyectos de humanidades digitales.
- Traducción de subtítulos y transcripciones en flujos de medios hacia portugués o español, aprovechando la inferencia rápida de un modelo de 239 millones de parámetros.
- Normalización y traducción de consultas de búsqueda multilingües en motores de comercio electrónico que operan en Asia Central y Turquía.
- Generación de datos paralelos sintéticos para entrenar o evaluar otros sistemas de traducción en combinaciones túrquicas poco cubiertas.

## Benchmarks y rendimiento

Resultados declarados por el autor en el model-index de la model card, sobre el conjunto `tatoeba-test-v2020-07-28-v2023-09-26` (tarea translation multi-multi):

| Metrica | Valor | Verificado |
|---|---|---|
| BLEU | 43,6 | no |
| chr-F | 0,60721 | no |

No se han publicado en la información disponible resultados desglosados por par de lenguas ni comparaciones con otros modelos.

## Requisitos de hardware

- VRAM estimada para inferencia en precisión completa (fp32): aproximadamente 1 GB para los 239 millones de parámetros, más overhead de activaciones; en fp16 o bf16, alrededor de 0,5 GB.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; modelos como NVIDIA T4, RTX 3060, RTX 4090, A100 o H100 son suficientes y sobradas para este tamaño.
- Cabe en GPU de consumo: sí, en tarjetas como GTX 1650, RTX 3050, RTX 3060 y superiores.
- Opciones de despliegue: transformers con MarianMTModel, servidores de inferencia compatibles con PyTorch, y conversión a otros formatos mediante herramientas estándar; no se documentan recetas específicas para vLLM, llama.cpp u Ollama en la información disponible.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Cobertura | Disponibilidad |
|---|---|---|---|---|---|
| opus-mt-tc-bible-big-trk-deu_eng_fra_por_spa | 238,8 M | no disponible | Apache-2.0 | 22 lenguas túrquicas a 5 destinos | Hugging Face, transformers |
| Modelos OPUS-MT bilingües (p. ej. tr-en) | decenas de millones | no disponible | Apache-2.0 o CC-BY | un único par de lenguas | Hugging Face, transformers |
| NLLB-200 (Meta) | hasta 54,5 B | no disponible | CC-BY-NC 4.0 | 200 lenguas | Hugging Face |
| M2M-100 (Meta) | hasta 12,3 B | no disponible | MIT | 100 lenguas | Hugging Face |

El modelo de Helsinki ofrece cobertura multilingüe túrquica con licencia permisiva y un tamaño muy reducido frente a NLLB-200 o M2M-100, a costa de un alcance lingüístico mucho más restringido y sin datos comparativos de rendimiento frente a ellos en la información disponible.

## Limitaciones y advertencias

- El modelo se entrenó con datos públicos que pueden contener contenido perturbador, ofensivo y estereotipos históricos y actuales, según advierte la propia model card.
- Riesgo de alucinación y de traducciones incorrectas en frases largas o dominios especializados; es un modelo de traducción supervisada, no un generador con verificación factual.
- La longitud de contexto no está documentada; Marian suele limitar las secuencias de entrada, por lo que textos largos deben segmentarse.
- Solo traduce en la dirección túrquico a destino; no cubre la dirección inversa ni la traducción entre las cinco lenguas de destino.
- Requiere el token inicial `>>id<<` para seleccionar la lengua de destino; omitirlo produce resultados incorrectos.
- La pipeline `translation` fue eliminada en transformers 5; es necesario usar MarianMTModel directamente o instalar transformers<5.
- Licencia Apache-2.0: permite uso comercial con atribución y sin garantías; no hay restricciones adicionales documentadas.
- Los resultados de benchmarks están marcados como no verificados por el autor.

## Enlaces

- Hugging Face: https://huggingface.co/Helsinki-NLP/opus-mt-tc-bible-big-trk-deu_eng_fra_por_spa
- Proyecto OPUS-MT: https://github.com/Helsinki-NLP/Opus-MT
- Marian NMT: https://marian-nmt.github.io/
- OPUS-MT-train: https://github.com/Helsinki-NLP/OPUS-MT-train
- Documentación de Marian en transformers: https://huggingface.co/docs/transformers/model_doc/marian
- Tatoeba Translation Challenge: https://github.com/Helsinki-NLP/Tatoeba-Challenge/
- HPLT bilingual data v1: https://hplt-project.org/datasets/v1
- Corpus bíblico masivamente paralelo: https://aclanthology.org/L14-1215/
- OPUS-MT dashboard: https://opus.nlpl.eu/dashboard/index.php?pkg=opusmt&test=all&scoreslang=all&chart=standard&model=Tatoeba-MT-models/trk-deu%2Beng%2Bfra%2Bpor%2Bspa/opusTCv20230926max50%2Bbt%2Bjhubc_transformer-big_2024-05-30
- Modelo original MarianNMT: https://object.pouta.csc.fi/Tatoeba-MT-models/trk-deu+eng+fra+por+spa/opusTCv20230926max50+bt+jhubc_transformer-big_2024-05-30.zip
- OPUS: https://opus.nlpl.eu/
