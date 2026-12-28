# Helsinki-NLP/opus-mt-tc-bible-big-poz-en

## Resumen

opus-mt-tc-bible-big-poz-en es un modelo de traducción automática neuronal desarrollado por el grupo de investigación en tecnología del lenguaje de la Universidad de Helsinki (Helsinki-NLP). Traduce desde más de 180 lenguas malayo-polinesias (código de familia `poz`) hacia el inglés. Forma parte del proyecto OPUS-MT, que publica modelos de traducción abiertos para un gran número de lenguas, muchas de ellas con pocos recursos.

El modelo se entrenó con el framework Marian NMT y se distribuye en formato compatible con `transformers` (PyTorch y safetensors). Con 237.608.301 parámetros, pertenece a la categoría "big" de la familia OPUS-MT y se apoya en datos de OPUS, HPLT y en el corpus bíblico masivamente paralelo, lo que permite cubrir lenguas con muy pocos datos paralelos disponibles.

Es relevante porque cubre una familia lingüística de más de 180 idiomas en un único checkpoint, con licencia Apache 2.0 y despliegue sencillo mediante la librería `transformers`, lo que facilita su uso en pipelines de traducción hacia inglés para lenguas del Pacífico y del sudeste asiático.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (Marian NMT, variante "transformer-big") |
| Parametros totales | 237.608.301 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | 180+ lenguas malayo-polinesias como origen (p. ej. ind, msa, tgl, jav, ceb, ilo, haw, smo, ton, tah, mi, fil, mg, jv, id, ms, tl, to, ty, war) hacia inglés (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | PyTorch y safetensors (tamaño de repo 1,9 GB) |

## Arquitectura y entrenamiento

Se trata de un modelo de traducción neuronal basado en la arquitectura transformer encoder-decoder implementada en Marian NMT, en su variante "transformer-big". El entrenamiento sigue los procedimientos de OPUS-MT-train sobre datos paralelos de OPUS y de HPLT, incorporando el corpus bíblico masivamente paralelo e integrando datos de la Tatoeba Translation Challenge (versión TCv20230926). La nomenclatura `max50+bt+jhubc` indica el uso de datos extraídos de OPUS con límite de 50 líneas por documento, back-translation y la combinación de recursos de JParaCrawl/HPLT/back-translation según los procedimientos del proyecto.

El modelo agrupa como origen toda la familia malayo-polinesia en un único sistema multilingüe que produce salida en inglés. No se dispone en la información proporcionada de datos sobre número de tokens de entrenamiento, composición exacta del dataset ni técnicas de ajuste como RLHF o DPO.

## Capacidades

- Traducción de texto de más de 180 lenguas malayo-polinesias al inglés.
- Generación de texto tipo texto-a-texto (text2text-generation) en el marco de Marian.
- Cubre lenguas de Indonesia, Malasia, Filipinas, Polinesia, Micronesia y Melanesia, incluyendo variedades con pocos recursos.
- Manejo de entradas por lotes mediante el pipeline `translation` de `transformers` (con padding).
- No dispone de tool calling, capacidades de agente, visión ni audio según la información disponible.

## Casos de uso

- Traducción documental hacia inglés para ONG y organismos públicos que trabajan con comunidades del Pacífico: el modelo permite traducir textos sanitarios, administrativos o educativos desde telugu de las islas, filipino o malayo a inglés con un único checkpoint.
- Localización de sitios web multilingües: integrado en un pipeline de `transformers` con batching, puede procesar largos volúmenes de contenido de lenguas del sudeste asiático hacia inglés antes de pasar por revisión humana.
- Minería de datos y corpus para investigación lingüística: el modelo permite alinear y traducir textos de lenguas de la familia `poz` para construir corpus paralelos o estudios comparados.
- Atención al cliente con traducción asistida: los modelos Marian son ligeros (1,9 GB en disco) y permiten desplegar traducción rápida hacia inglés en servidores modestos para moderación o triaje de mensajes.
- Enriquecimiento de catálogos educativos: traducción automática de materiales de alfabetización o contenidos de Wikipedia/Wiktionary de lenguas malayo-polinesias al inglés para su difusión o análisis.
- Preprocesamiento para pipelines de análisis de sentimiento o clasificación: traducir reseñas y opiniones en lenguas minoritarias al inglés para aplicar modelos de NLP ya entrenados en inglés.
- Investigación en lenguas con pocos recursos: el modelo sirve de línea base y de herramienta de generación de datos paralelos (aunque requiere supervisión humana) en proyectos de documentación lingüística.

## Benchmarks y rendimiento

Resultados declarados por el autor en el `model-index` de la model card (no verificados):

| Benchmark | Tarea | Dataset | Metrica | Valor |
|---|---|---|---|---|
| tatoeba-test-v2020-07-28-v2023-09-26 | Translation multi-eng | tatoeba_mt | BLEU | 30,5 |
| tatoeba-test-v2020-07-28-v2023-09-26 | Translation multi-eng | tatoeba_mt | chr-F | 0,48821 |

No se han publicado en la información disponible otros resultados de benchmarks comparativos por idioma.

## Requisitos de hardware

- VRAM estimada: por el tamaño (237,6 M de parámetros), la inferencia en fp32 requiere del orden de 1 GB de VRAM; en fp16 aproximadamente 0,5 GB. Con cuantización (no documentada en la model card) podría ejecutarse en menos.
- GPUs recomendadas: cualquier GPU con >= 2 GB de VRAM (GTX 1050 Ti, RTX 3060, RTX 4090, A100, H100). También funciona en CPU.
- Cabe en GPUs de consumo y en CPU; es un modelo muy ligero para inferencia.
- Opciones de despliegue: librería `transformers` (clase `MarianMTModel` y pipeline `translation`), servidores de inferencia compatibles con `transformers`; no se documenta soporte de GGUF/llama.cpp ni Ollama en la información disponible.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Rendimiento |
|---|---|---|---|---|---|
| opus-mt-tc-bible-big-poz-en | 237,6 M | no disponible | 180+ lenguas `poz` a inglés | Apache-2.0 | BLEU 30,5 en Tatoeba multi-eng |
| Otros checkpoints OPUS-MT-tc-bible (pares por idioma) | variable | no disponible | 1 par de idiomas | Apache-2.0 | no disponible en esta informacion |
| Modelos de traducción tipo NLLB-200 | hasta 54,5 B (según variante) | no disponible | 200 lenguas | CC-BY-NC (para variantes grandes) | no disponible en esta informacion |

No se dispone de datos comparativos de benchmarks entre estos modelos en la información proporcionada.

## Limitaciones y advertencias

- Entrenado con datos públicos que pueden incluir contenido ofensivo o sesgos históricos y actuales; la propia model card advierte de este riesgo.
- Riesgo de alucinación y de traducciones erróneas en lenguas con pocos recursos o con datos paralelos escasos.
- El modelo solo traduce hacia inglés; no soporta la dirección inversa en este checkpoint.
- Longitud de contexto no especificada; las entradas largas deben dividirse en segmentos.
- Licencia Apache-2.0 permite uso comercial y modificación; no obstante, conviene revisar las condiciones de los datos de entrenamiento subyacentes (OPUS, HPLT, corpus bíblico).
- Calidad variable según el idioma de entrada: BLEU agregado de 30,5 en Tatoeba multi-eng no garantiza el mismo rendimiento en todas las lenguas.
- No dispone de mecanismos de detección de idioma; el usuario debe asegurar que la entrada sea de la familia `poz` esperada.

## Enlaces

- Hugging Face: https://huggingface.co/Helsinki-NLP/opus-mt-tc-bible-big-poz-en
- Modelo original (OPUS-MT): https://object.pouta.csc.fi/Tatoeba-MT-models/poz-eng/opusTCv20230926max50+bt+jhubc_transformer-big_2024-08-17.zip
- OPUS-MT dashboard: https://opus.nlpl.eu/dashboard/index.php?pkg=opusmt&test=all&scoreslang=all&chart=standard&model=Tatoeba-MT-models/poz-eng/opusTCv20230926max50%2Bbt%2Bjhubc_transformer-big_2024-08-17
- Repositorio OPUS-MT-train: https://github.com/Helsinki-NLP/OPUS-MT-train
- Documentación Marian en transformers: https://huggingface.co/docs/transformers/model_doc/marian
- Tatoeba Translation Challenge: https://github.com/Helsinki-NLP/Tatoeba-Challenge/
- Corpus HPLT: https://hplt-project.org/datasets/v1
- Corpus bíblico masivamente paralelo: https://aclanthology.org/L14-1215/
