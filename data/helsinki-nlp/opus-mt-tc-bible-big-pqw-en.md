# Helsinki-NLP/opus-mt-tc-bible-big-pqw-en

## Resumen

`opus-mt-tc-bible-big-pqw-en` es un modelo de traducción automática neuronal (NMT) desarrollado por el Language Technology Research Group de la Universidad de Helsinki dentro del proyecto OPUS-MT. Traduce desde un conjunto de lenguas malayo-polinesias occidentales (código colectivo `pqw`, que agrupa idiomas como javanés, indonesio, cebuano, tagalo/filipino, malgache, ilocano, hiligaynon, waray, sundanés, entre otros) hacia inglés.

Se trata de un transformer de tipo "big" (arquitectura Marian NMT) con 236 millones de parámetros, entrenado sobre el corpus `opusTCv20230926max50+bt+jhubc` y pensado para cubrir una familia lingüística con muy pocos recursos individuales agrupándolos en un único modelo multilingüe. Su relevancia actual radica en que ofrece acceso abierto (licencia Apache-2.0) a traducción de alta calidad para más de 40 lenguas austronesias que rara vez tienen cobertura en modelos comerciales.

El modelo se publica en formato compatible con `transformers` (PyTorch y safetensors), lo que facilita su integración en pipelines existentes mediante `MarianMTModel`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (Marian NMT, variante "big") |
| Parametros totales | 236.126.151 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (no se declara en la model card) |
| Tipos de cuantizacion | no disponible (no se publican versiones cuantizadas oficiales; el modelo es fp32 en safetensors) |
| Idiomas soportados | ace, akl, ban, bcl, bik, btd, bth, bto, bts, btx, bug, ceb, cgc, ch, dtp, en, fil, gor, hil, iba, id, ify, ilo, jv, krj, ljp, mad, mak, mbb, mbt, mg, mhy, mog, mrw, ms, msm, mta, mwv, nia, nij, obo, pag, pam, pau, rej, sas, sda, sml, su, sxn, tbl, war (origen pqw → destino inglés) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors y PyTorch (bin) |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura transformer encoder-decoder de Marian NMT, implementada originalmente en C++ por el equipo de Marian y convertida a PyTorch para su uso con `transformers`. La variante "big" implica un tamaño de embedding y número de capas superior a la configuración base de Marian, lo que explica los 236 millones de parámetros. La tokenización emplea SentencePiece con vocabularios de 32.000 tokens (`spm32k,spm32k`), uno para el lado fuente multilingüe y otro para el destino inglés.

El entrenamiento se realizó sobre el dataset `opusTCv20230926max50+bt+jhubc`, que combina datos paralelos de OPUS, datos bilingües de HPLT v1 y el corpus bíblico masivamente paralelo, además de técnicas de backtranslation (`bt`) y datos de jhu (Johns Hopkins). El modelo se liberó el 17 de agosto de 2024 y se actualizó en el Hub en octubre de 2024. No se documenta en la model card el uso de RLHF, DPO ni técnicas de alineación adicionales, algo esperable en un modelo NMT puro.

## Capacidades

- Traducción automática multilingüe desde más de 40 lenguas malayo-polinesias occidentales hacia inglés.
- Generación de texto secuencia-a-secuencia (text-to-text) en el sentido fuente→inglés.
- Manejo de entradas por lotes con padding, tal como muestra el ejemplo oficial con `MarianTokenizer` y `MarianMTModel`.
- Capacidad de traducción de frases cortas y párrafos; no se documenta explícitamente el soporte de documentos largos.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni modos "thinking".
- No dispone de capacidades de visión, audio ni multimodalidad.

## Casos de uso

- Traducción de contenido web y documentación para comunidades de Indonesia, Filipinas, Malasia y Madagascar: el modelo cubre simultáneamente javanés, indonesio, cebuano, tagalo, malgache y más de 30 lenguas regionales, lo que permite localizar contenidos con un único punto de integración.
- Atención al cliente en mercados del sudeste asiático: se puede integrar en un backend que reciba mensajes en lengua local (por ejemplo, cebuano o ilocano) y los traduzca a inglés para que un agente o un sistema posterior los procese.
- Traducción de corpus bíblicos y materiales religiosos: dado que el modelo se entrenó con el corpus bíblico masivamente paralelo, es especialmente adecuado para digitalizar y traducir textos de este dominio.
- Investigación lingüística y estudios de bajo recurso: sirve como línea base reproducible para comparar técnicas de NMT en lenguas austronesias con pocos hablantes.
- Localización de interfaces de usuario y aplicaciones móviles: al ser un modelo pequeño (236 M de parámetros) y con licencia Apache-2.0, se puede desplegar en servidores modestos para traducir cadenas de UI en tiempo real.
- Enriquecimiento de datasets multilingües: se puede usar para generar traducciones sintéticas al inglés de textos en lenguas pqw y así ampliar corpus paralelos para otras tareas (clasificación, búsqueda, etc.).
- Traducción de reseñas y opiniones de usuarios: útil para plataformas de comercio electrónico que operan en Indonesia, Filipinas o Malasia y necesitan monitorizar feedback en lengua local.

## Benchmarks y rendimiento

Resultados declarados por el autor en el `model-index` de la model card (no verificados):

| Tarea | Dataset | Metrica | Valor |
|---|---|---|---|
| Translation multi-eng (pqw→en) | tatoeba-test-v2020-07-28-v2023-09-26 | BLEU | 27.5 |
| Translation multi-eng (pqw→en) | tatoeba-test-v2020-07-28-v2023-09-26 | chr-F | 0.46571 |

No se han publicado en la información disponible resultados desglosados por par de lenguas individual ni comparaciones con otros sistemas en la model card.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 1 GB para los pesos (236 M × 4 bytes) más overhead de activaciones; en la práctica, entre 1,5 y 2 GB según el tamaño de lote y la longitud de las secuencias.
- VRAM estimada si se convierte a fp16/bf16: alrededor de 0,6-0,8 GB para pesos, con overhead adicional.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4060, RTX 4090) es más que suficiente; también funciona en CPU para volúmenes moderados. GPU de datacenter (A100, H100) solo tienen sentido para despliegues de alto throughput con batching masivo.
- Cabe sin problemas en GPU consumer, incluso en tarjetas con 4 GB de VRAM.
- Opciones de despliegue: `transformers` con `MarianMTModel` (recomendado por el autor; el pipeline `translation` se eliminó en transformers 5), exportación a ONNX, o conversión a CTranslate2 para inferencia optimizada en CPU/GPU. No se publican versiones GGUF oficiales, aunque es posible convertir el modelo a GGUF para llama.cpp si se necesita despliegue en CPU.
- Latencia y throughput estimados: no disponibles en la información proporcionada. Al ser un modelo de 236 M de parámetros, se espera una latencia baja (decenas de milisegundos por frase en GPU consumer) y throughput alto con batching, pero no hay cifras oficiales.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Helsinki-NLP/opus-mt-tc-bible-big-pqw-en | 236 M | no disponible | BLEU 27,5 / chr-F 0,466 en Tatoeba multi-eng | Apache-2.0 | Hugging Face |
| Otros modelos OPUS-MT "big" del proyecto (p. ej. variantes por familia lingüística) | ~200-300 M típicamente | no disponible | Depende del par; consultar dashboard OPUS-MT | Apache-2.0 | Hugging Face |
| Modelos NMT comerciales (Google Translate, DeepL) | no disponibles | no disponibles | No comparables directamente por falta de datos públicos por par | Propietaria | API |
| NLLB-200 (Meta) | 600 M a 54 B | no disponible | Cobertura de 200 lenguas; no se dispone de BLEU específico para pqw→en en la información | CC-BY-NC 4.0 (uso no comercial en la variante distilled) | Hugging Face |

No se dispone en la información proporcionada de una comparativa numérica directa con alternativas concretas para el mismo par de lenguas.

## Limitaciones y advertencias

- Sesgos: el modelo se entrenó con datasets públicos que pueden contener contenido ofensivo, estereotipos históricos y sesgos; la model card incluye una advertencia explícita al respecto.
- Riesgo de alucinación: como todo modelo NMT, puede producir traducciones fluidas pero incorrectas en frases ambiguas o en lenguas con pocos datos. No hay verificación de fidelidad semántica.
- Limitaciones de contexto: la longitud máxima de contexto no se declara en la model card; en modelos Marian típicos suele estar en torno a 512 tokens, pero debe verificarse antes de usarlo con documentos largos.
- Cobertura desigual: al agrupar más de 40 lenguas en un único modelo, el rendimiento puede variar significativamente entre pares; lenguas con menos datos (p. ej. akl, btd, mta) probablemente rindan peor que indonesio o javanés.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero el usuario debe evaluar el cumplimiento de las licencias de los datos de entrenamiento subyacentes (OPUS, HPLT, corpus bíblico) para su caso concreto.
- Caveat de producción: la model card advierte que el pipeline `translation` de `transformers` se eliminó en la versión 5; en producción conviene usar directamente `MarianMTModel` y `MarianTokenizer` o fijar `transformers<5`.
- No es un modelo conversacional: no mantiene contexto de diálogo, no soporta instrucciones ni herramientas; solo traduce texto.

## Enlaces

- Hugging Face: https://huggingface.co/Helsinki-NLP/opus-mt-tc-bible-big-pqw-en
- Repositorio OPUS-MT: https://github.com/Helsinki-NLP/Opus-MT
- Repositorio OPUS-MT-train: https://github.com/Helsinki-NLP/OPUS-MT-train
- Marian NMT: https://marian-nmt.github.io/
- Documentación de Marian en transformers: https://huggingface.co/docs/transformers/model_doc/marian
- Tatoeba Translation Challenge: https://github.com/Helsinki-NLP/Tatoeba-Challenge/
- OPUS-MT dashboard (puntuaciones): https://opus.nlpl.eu/dashboard/index.php?pkg=opusmt&test=all&scoreslang=all&chart=standard&model=Tatoeba-MT-models/pqw-eng/opusTCv20230926max50%2Bbt%2Bjhubc_transformer-big_2024-08-17
- Modelo original Marian: https://object.pouta.csc.fi/Tatoeba-MT-models/pqw-eng/opusTCv20230926max50+bt+jhubc_transformer-big_2024-08-17.zip
- Traducciones del test set: https://object.pouta.csc.fi/Tatoeba-MT-models/pqw-eng/opusTCv20230926max50+bt+jhubc_transformer-big_2024-08-17.test.txt
- Puntuaciones del test set: https://object.pouta.csc.fi/Tatoeba-MT-models/pqw-eng/opusTCv20230926max50+bt+jhubc_transformer-big_2024-08-17.eval.txt
- HPLT bilingual data v1: https://hplt-project.org/datasets/v1
- Corpus bíblico masivamente paralelo: https://aclanthology.org/L14-1215/
- OPUS: https://opus.nlpl.eu/
