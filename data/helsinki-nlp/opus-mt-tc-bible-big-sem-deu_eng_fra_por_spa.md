# Helsinki-NLP/opus-mt-tc-bible-big-sem-deu_eng_fra_por_spa

## Resumen

`opus-mt-tc-bible-big-sem-deu_eng_fra_por_spa` es un modelo de traducción automática neuronal multilingüe desarrollado por el Language Technology Research Group de la Universidad de Helsinki dentro del proyecto OPUS-MT. Traduce desde lenguas semíticas (amhárico, árabe, arameo, hebreo, maltés, siríaco, tigriña, entre otras) hacia cinco lenguas de destino: alemán, inglés, francés, portugués y español. Forma parte del Tatoeba Translation Challenge (variante `tc-bible-big`) y se entrenó con el framework Marian NMT antes de convertirse a PyTorch para su uso con `transformers`.

El modelo emplea una arquitectura transformer-big de tipo encoder-decoder con aproximadamente 239 millones de parámetros y tokenización SentencePiece de 32 000 unidades. Su relevancia radica en cubrir combinaciones de lenguas semíticas poco representadas (incluidas lenguas antiguas como el arameo y el siríaco) hacia idiomas europeos de gran difusión, con licencia Apache-2.0 y pesos en formato safetensors, lo que facilita su integración en pipelines de traducción sin restricciones comerciales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (Marian NMT, variante transformer-big) |
| Parametros totales | 239 057 651 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; cuantización no documentada por el autor) |
| Idiomas soportados | Origen: am, ar, arc, hbo, he, jpa, mt, oar, phn, sgw, syc, syr, ti, tig, tmr (y variantes acm, afb, apc, arq, arz). Destino: de, en, es, fr, pt |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (PyTorch, librería `transformers`) |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura transformer-big de Marian NMT, un encoder-decoder con atención completa estándar. Se entrenó sobre el corpus `opusTCv20230926max50+bt+jhubc`, construido a partir de datos paralelos de OPUS, el HPLT bilingual data v1 y el corpus bíblico masivamente paralelo, con preprocesado mediante SentencePiece (`spm32k` en origen y destino). El sufijo `bt` indica el uso de back-translation y `jhubc` hace referencia al filtrado de datos de la Johns Hopkins University.

Se trata de un modelo multilingüe con múltiples lenguas de destino: requiere un token inicial de idioma destino con el formato `>>id<<` (por ejemplo `>>deu<<`, `>>eng<<`, `>>fra<<`, `>>por<<`, `>>spa<<` o `>>xxx<<`). No se documenta en la información disponible el uso de RLHF, DPO ni técnicas de decodificación especulativa.

## Capacidades

- Traducción automática multilingüe desde lenguas semíticas hacia alemán, inglés, francés, portugués y español.
- Generación de texto a texto (text2text) orientada a tareas de traducción.
- Selección explícita de la lengua de destino mediante tokens `>>id<<`.
- Cobertura de lenguas históricas y de bajos recursos (arameo, siríaco, fenicio, hebreo bíblico).
- No dispone de tool calling, function calling, modo de razonamiento ni capacidades de visión o audio.
- No es un modelo conversacional ni de agentes: no soporta razonamiento multi-paso.

## Casos de uso

- Traducción de documentación histórica y religiosa: el modelo cubre lenguas como arameo, siríaco y hebreo bíblico hacia inglés o español, útil para digitalizar y traducir textos antiguos con un único modelo multilingüe.
- Localización de contenidos hacia cinco lenguas europeas: una misma instancia traduce una fuente semítica a alemán, inglés, francés, portugués o español seleccionando el token de destino, lo que simplifica pipelines de publicación multilingüe.
- Traducción de noticias y contenidos árabes: el árabe está entre las lenguas de origen, por lo que el modelo sirve para traducir prensa y contenidos web árabes a inglés o español en flujos de monitorización de medios.
- Procesamiento de corpus paralelos para investigación lingüística: su entrenamiento sobre el corpus bíblico masivamente paralelo lo hace adecuado para alinear y traducir textos comparados entre lenguas semíticas y europeas.
- Atención al cliente en mercados multilingües: para usuarios que escriben en árabe o amhárico y necesitan respuesta en español, inglés o francés, el modelo puede integrarse en un pipeline de traducción previa a un sistema de respuesta.
- Traducción por lotes en entornos con recursos limitados: con 239 millones de parámetros cabe en una GPU de consumo, lo que permite desplegar traducción semítica-europea en infraestructura modesta sin depender de APIs externas.

## Benchmarks y rendimiento

Resultados declarados por el autor en el model-index (no verificados):

| Tarea | Dataset | Metrica | Valor |
|---|---|---|---|
| Translation multi-multi | tatoeba-test-v2020-07-28-v2023-09-26 | BLEU | 47.2 |
| Translation multi-multi | tatoeba-test-v2020-07-28-v2023-09-26 | chr-F | 0.64169 |

No se han publicado en la información disponible resultados desglosados por par de lenguas ni comparativas con otros modelos.

## Requisitos de hardware

- VRAM estimada para inferencia en FP32: aproximadamente 1 GB para los pesos (239 M de parámetros) más memoria para activaciones; en FP16/BF16 se reduce a unos 0,5 GB de pesos.
- Cabe holgadamente en GPU de consumo: RTX 3060, RTX 4090 o incluso GPUs con 4-8 GB de VRAM.
- GPU de centro de datos (A100, H100) innecesarias para inferencia; solo relevantes para traducción masiva por lotes.
- Opciones de despliegue: `transformers` con `MarianMTModel` y `MarianTokenizer` (recomendado en la model card; el pipeline `translation` se eliminó en transformers 5), servidores de inferencia compatibles con modelos Marian, y exportación a otros runtimes no documentada por el autor.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Cobertura |
|---|---|---|---|---|
| opus-mt-tc-bible-big-sem-deu_eng_fra_por_spa | 239 M | no disponible | Apache-2.0 | Semítico a de/en/es/fr/pt |
| Otros modelos OPUS-MT-tc-bible (misma familia) | variable | no disponible | Apache-2.0 | Otras familias de lenguas |
| Modelos NLLB de Meta | no disponible en esta ficha | no disponible | CC-BY-NC (no comercial) | Multilingüe amplio |
| Modelos de traducción comerciales (API) | no disponible | no disponible | propietaria | Multilingüe |

No se dispone en la información proporcionada de comparativas numéricas con alternativas concretas; la tabla refleja únicamente diferencias de licencia y cobertura conocidas.

## Limitaciones y advertencias

- El modelo se entrenó con datos públicos que pueden contener contenido ofensivo, perturbador y estereotipos históricos y actuales, según advierte la propia model card.
- Riesgo de alucinación y de traducciones inexactas en pares de lenguas con pocos datos paralelos.
- Requiere el token `>>id<<` de lengua destino; sin él, el comportamiento no está garantizado.
- La longitud de contexto no está documentada; no debe asumirse una ventana amplia.
- La model card advierte de que el pipeline `translation` se eliminó en `transformers` 5; es necesario usar `MarianMTModel` directamente o instalar `transformers<5`.
- Licencia Apache-2.0: permite uso comercial con atribución y sin restricciones copyleft, pero no exime de la responsabilidad sobre los datos de entrenamiento.
- No es un modelo de propósito general: no soporta instrucciones, tool calling ni conversación.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Helsinki-NLP/opus-mt-tc-bible-big-sem-deu_eng_fra_por_spa
- Proyecto OPUS-MT: https://github.com/Helsinki-NLP/Opus-MT
- Marian NMT: https://marian-nmt.github.io/
- Repositorio OPUS-MT-train: https://github.com/Helsinki-NLP/OPUS-MT-train
- Documentación de Marian en transformers: https://huggingface.co/docs/transformers/model_doc/marian
- Tatoeba Translation Challenge: https://github.com/Helsinki-NLP/Tatoeba-Challenge/
- OPUS-MT dashboard: https://opus.nlpl.eu/dashboard/index.php?pkg=opusmt&test=all&scoreslang=all&chart=standard&model=Tatoeba-MT-models/sem-deu%2Beng%2Bfra%2Bpor%2Bspa/opusTCv20230926max50%2Bbt%2Bjhubc_transformer-big_2024-05-30
- HPLT bilingual data v1: https://hplt-project.org/datasets/v1
- Corpus bíblico masivamente paralelo: https://aclanthology.org/L14-1215/
- Modelo original MarianNMT: https://object.pouta.csc.fi/Tatoeba-MT-models/sem-deu+eng+fra+por+spa/opusTCv20230926max50+bt+jhubc_transformer-big_2024-05-30.zip
