# Helsinki-NLP/opus-mt-tc-bible-big-urj-deu_eng_nld

## Resumen

`opus-mt-tc-bible-big-urj-deu_eng_nld` es un modelo de traducción automática neuronal desarrollado por el grupo de investigación de tecnología del lenguaje de la Universidad de Helsinki dentro del proyecto OPUS-MT. Traduce desde lenguas urálicas (estonio, finés, húngaro, komi, mordvino, sami, udmurto, entre otras) hacia tres idiomas de destino: alemán, inglés y neerlandés. El modelo se entrenó con Marian NMT y se ha convertido a PyTorch para su uso con la librería transformers.

Se trata de un modelo transformer-big multilingüe con 237.019.951 parámetros y pesos en formato safetensors. Forma parte del corpus OPUS-TC (Tatoeba Translation Challenge) y emplea datos bíblicos paralelos, lo que le permite cubrir un número elevado de lenguas urálicas de recursos limitados que rara vez aparecen en sistemas de traducción comerciales. Su relevancia actual radica en que ofrece una única arquitectura ligera y de licencia Apache-2.0 para traducir decenas de combinaciones de lenguas urálicas a tres idiomas europeos mayoritarios.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer-big (Marian NMT) |
| Parametros totales | 237.019.951 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de traducción por frases) |
| Tipos de cuantizacion | no disponible (pesos safetensors en punto flotante) |
| Idiomas soportados | Origen: chm, et, fi, fkv, hu, izh, koi, kom, kpv, krl, liv, mdf, mrj, myv, se, sma, smn, udm, vot, vro; destino: de, en, nl |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (PyTorch) |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura transformer-big de Marian NMT, una implementación en C++ optimizada para traducción automática. Se entrenó sobre el conjunto de datos `opusTCv20230926max50+bt+jhubc`, procedente del Tatoeba Translation Challenge y del corpus bíblico paralelo, con preprocesado mediante SentencePiece (vocabulario de 32.000 tokens en origen y destino). El sufijo `bt` indica el uso de back-translation y `jhubc` hace referencia a datos bilingües de HPLT.

El modelo es multilingüe en ambos extremos: acepta múltiples lenguas urálicas como origen y requiere un token inicial de idioma destino (`>>deu<<`, `>>eng<<` o `>>nld<<`) para seleccionar la salida. No se documenta el uso de RLHF ni DPO; el entrenamiento es supervisado sobre pares paralelos. La fecha de publicación original es el 18 de agosto de 2024.

## Capacidades

- Traducción automática neuronal de lenguas urálicas a alemán, inglés y neerlandés.
- Selección explícita del idioma destino mediante tokens `>>deu<<`, `>>eng<<` y `>>nld<<`.
- Cobertura de lenguas de bajos recursos como komi, mordvino, sami, udmurto, livonio y votio.
- Generación texto a texto (text2text-generation) en el pipeline de transformers.
- Compatible con la clase `MarianMTModel` y `MarianTokenizer` de transformers.
- No soporta tool calling, agentes, visión ni modo de razonamiento.

## Casos de uso

- Traducción de documentación técnica de lenguas urálicas al inglés: útil para digitalizar manuales y guías escritas en finés, estonio o húngaro hacia inglés con un único modelo.
- Localización de contenidos web a alemán y neerlandés: permite traducir textos de origen urálico a los dos idiomas germánicos con la misma arquitectura y sin cambiar de modelo.
- Procesamiento de corpus bíblicos y textos históricos: el entrenamiento con el corpus bíblico paralelo lo hace adecuado para traducción de textos religiosos o literarios de lenguas urálicas minoritarias.
- Investigación en traducción de lenguas de bajos recursos: sirve como línea base reproducible para experimentos sobre komi, mordvino, sami o udmurto.
- Traducción de contenido multilingüe en pipelines de datos: al cargarse con `MarianMTModel`, se integra en flujos de procesamiento por lotes con SentencePiece y PyTorch.
- Normalización de datos para entrenamiento de modelos mayores: puede generar traducciones al inglés de textos urálicos para enriquecer datasets de preentrenamiento.

## Benchmarks y rendimiento

Resultados declarados por el autor en el model-index (no verificados):

| Tarea | Dataset | Metrica | Valor |
|---|---|---|---|
| Translation multi-multi | tatoeba-test-v2020-07-28-v2023-09-26 | BLEU | 46.1 |
| Translation multi-multi | tatoeba-test-v2020-07-28-v2023-09-26 | chr-F | 0.65088 |

No se han publicado en la información disponible resultados desglosados por par de idiomas ni comparativas con otros sistemas.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 1 GB para los 237 millones de parámetros, más overhead de activaciones; en fp16 o bf16, alrededor de 0,5 GB.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; funciona en CPU para traducción por frases con latencia aceptable.
- Cabe en GPU de consumo: sí, en tarjetas como GTX 1650, RTX 3060, RTX 4090 o superiores, y también en CPU.
- Opciones de despliegue: transformers con `MarianMTModel`, conversión a ONNX Runtime, o exportación a CTranslate2 para inferencia optimizada. No se documenta soporte nativo en llama.cpp ni Ollama.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Idiomas origen | Idiomas destino | Licencia | Contexto |
|---|---|---|---|---|---|
| opus-mt-tc-bible-big-urj-deu_eng_nld | 237 M | Lenguas urálicas | de, en, nl | Apache-2.0 | no disponible |
| opus-mt-tc-bible-big-urj-deu_eng | no disponible | Lenguas urálicas | de, en | Apache-2.0 | no disponible |
| Helsinki-NLP/opus-mt-fi-en | no disponible | Finés | Inglés | Apache-2.0 | no disponible |

No se dispone en la información proporcionada de datos comparativos de rendimiento entre estos modelos.

## Limitaciones y advertencias

- El modelo se entrenó con datos públicos que pueden contener contenido ofensivo, sesgado o estereotipos históricos y actuales.
- Riesgo de alucinación y de traducciones incorrectas en lenguas urálicas de muy bajos recursos, donde los datos paralelos son escasos.
- Requiere el token de idioma destino al inicio de la frase; sin él, la salida puede ser incorrecta.
- La model card advierte de que el pipeline `translation` fue eliminado en transformers 5; es necesario usar `MarianMTModel` directamente o instalar `transformers<5`.
- Licencia Apache-2.0: permite uso comercial con atribución y sin restricciones copyleft, pero no incluye garantías.
- No es un modelo conversacional ni de razonamiento; está especializado exclusivamente en traducción por frases.

## Enlaces

- Hugging Face: https://huggingface.co/Helsinki-NLP/opus-mt-tc-bible-big-urj-deu_eng_nld
- Proyecto OPUS-MT: https://github.com/Helsinki-NLP/Opus-MT
- Marian NMT: https://marian-nmt.github.io/
- OPUS-MT-train: https://github.com/Helsinki-NLP/OPUS-MT-train
- Documentación de Marian en transformers: https://huggingface.co/docs/transformers/model_doc/marian
- Tatoeba Translation Challenge: https://github.com/Helsinki-NLP/Tatoeba-Challenge/
- HPLT bilingual data v1: https://hplt-project.org/datasets/v1
- Corpus bíblico paralelo: https://aclanthology.org/L14-1215/
- Modelo original MarianNMT: https://object.pouta.csc.fi/Tatoeba-MT-models/urj-deu+eng+nld/opusTCv20230926max50+bt+jhubc_transformer-big_2024-08-18.zip
- Dashboard OPUS-MT: https://opus.nlpl.eu/dashboard/index.php?pkg=opusmt&test=all&scoreslang=all&chart=standard&model=Tatoeba-MT-models/urj-deu%2Beng%2Bnld/opusTCv20230926max50%2Bbt%2Bjhubc_transformer-big_2024-08-18
