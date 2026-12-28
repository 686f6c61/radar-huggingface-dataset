# Helsinki-NLP/opus-mt-tc-bible-big-sem-deu_eng_nld

## Resumen

El modelo `opus-mt-tc-bible-big-sem-deu_eng_nld` es un sistema de traducción automática neuronal (NMT) desarrollado por el Language Technology Research Group de la Universidad de Helsinki dentro del proyecto OPUS-MT. Traduce desde un conjunto de lenguas semíticas (amárico, árabe, arameo, hebreo, maltés, tigriña, entre otras) hacia tres lenguas de destino: alemán, inglés y neerlandés.

Se trata de un transformer de tipo "big" entrenado con Marian NMT y convertido a PyTorch para su uso con la librería `transformers`. Cuenta con aproximadamente 239 millones de parámetros y un tamaño de repositorio de 1,9 GB en formato safetensors. Su relevancia radica en cubrir combinaciones de traducción poco representadas en los sistemas comerciales, especialmente desde lenguas semíticas minoritarias o históricas hacia lenguas europeas de gran difusión.

La selección de la lengua de destino se controla mediante un token inicial especial (`>>deu<<`, `>>eng<<`, `>>nld<<`), lo que permite reutilizar un único modelo para tres pares de destino distintos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Marian NMT, variante "big") |
| Parametros totales | 239.199.101 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos en safetensors; cuantizacion no documentada por el autor) |
| Idiomas soportados | Origen: am, ar, arc, hbo, he, jpa, mt, oar, phn, sgw, syc, syr, ti, tig, tmr (y variantes: acm, afb, amh, apc, ara, arq, arz, heb, mlt, tig, tir). Destino: de, en, nl |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (PyTorch), modelo original en MarianNMT |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura transformer-big de Marian NMT, una implementación de traducción automática neuronal escrita en C++ y optimizada para entrenamiento e inferencia eficientes. La tokenización utiliza SentencePiece con vocabularios de 32.000 tokens (`spm32k,spm32k`).

Los datos de entrenamiento provienen del corpus `opusTCv20230926max50+bt+jhubc`, construido a partir de OPUS y del Tatoeba Translation Challenge, con datos bilingües de HPLT v1 y del corpus bíblico masivamente paralelo. El sufijo `bt` indica el uso de back-translation y `jhubc` hace referencia a datos de la Universidad Johns Hopkins. El entrenamiento se realizó con los scripts de OPUS-MT-train y la fecha de publicación original del modelo es el 18 de agosto de 2024.

## Capacidades

- Traducción automática multilingüe desde lenguas semíticas hacia alemán, inglés y neerlandés.
- Selección explícita de la lengua de destino mediante tokens especiales (`>>deu<<`, `>>eng<<`, `>>nld<<`).
- Generación de texto a texto en el contexto de la tarea de traducción.
- Manejo de múltiples lenguas de origen dentro de un mismo modelo (multilingüe en la entrada).
- Integración con la librería `transformers` mediante `MarianMTModel` y `MarianTokenizer`.
- Compatible con endpoints de Hugging Face (`endpoints_compatible`).
- No dispone de tool calling, modo de razonamiento, visión ni capacidades de agente.

## Casos de uso

- Traducción de documentación histórica o religiosa: el modelo está entrenado con corpus bíblicos paralelos, por lo que resulta adecuado para traducir textos de arameo, hebreo antiguo o siríaco hacia inglés o alemán.
- Localización de contenidos hacia neerlandés: permite traducir desde árabe o hebreo a neerlandés usando el token `>>nld<<`, cubriendo un par poco frecuente en sistemas comerciales.
- Traducción de atención al ciudadano en contextos multilingües: útil para administraciones que reciben textos en árabe, amárico o tigriña y necesitan versiones en inglés o alemán.
- Procesamiento de corpus académicos: investigadores que trabajan con lenguas semíticas pueden usar el modelo para generar traducciones de referencia o preprocesar datasets.
- Integración en pipelines de traducción por lotes: al ser un modelo Marian de 239 millones de parámetros, puede desplegarse en CPU o GPU modesta para traducir grandes volúmenes sin depender de APIs externas.
- Traducción de subtítulos o contenido audiovisual desde árabe hacia inglés o alemán en flujos automatizados.
- Prototipado de sistemas de traducción para lenguas minoritarias semíticas donde no existen modelos dedicados.

## Benchmarks y rendimiento

Resultados declarados por el autor en el model-index (no verificados):

| Tarea | Dataset | Metrica | Valor |
|---|---|---|---|
| Translation multi-multi | tatoeba-test-v2020-07-28-v2023-09-26 | BLEU | 47,0 |
| Translation multi-multi | tatoeba-test-v2020-07-28-v2023-09-26 | chr-F | 0,63867 |

No se han publicado resultados de benchmarks adicionales en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en precisión completa (fp32): aproximadamente 1 GB para los pesos (239 M de parámetros), más overhead de activaciones; en la práctica, entre 2 y 3 GB.
- En fp16: aproximadamente 500 MB de pesos, con un total estimado de 1,5 a 2 GB de VRAM.
- GPU recomendadas: cualquier GPU consumer moderna es suficiente (RTX 3060, RTX 4090); también funciona en CPU para volúmenes moderados.
- Cabe en GPU consumer sin problema, incluidas GPUs de gama media y laptops con 4 GB de VRAM.
- Opciones de despliegue: `transformers` (MarianMTModel), servidores de inferencia compatibles con transformers (TGI, endpoints de Hugging Face); no se documenta soporte GGUF ni llama.cpp en la información disponible.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Enfoque |
|---|---|---|---|---|
| opus-mt-tc-bible-big-sem-deu_eng_nld | 239 M | No disponible | Apache-2.0 | Semítico → de/en/nl |
| OPUS-MT modelos "base" del proyecto | Menores (no disponible) | No disponible | Apache-2.0 | Pares individuales |
| NLLB-200 (Meta) | Hasta 54 B (versión 600M disponible) | No disponible | CC-BY-NC 4.0 | 200 lenguas, multilingüe |
| M2M-100 (Meta) | Hasta 12 B | No disponible | MIT (código) / licencia de pesos | 100 lenguas |

El modelo de Helsinki se distingue por su licencia Apache-2.0 permisiva para uso comercial, frente a la licencia no comercial de NLLB-200. Su tamaño (239 M) lo hace mucho más ligero que las alternativas multilingües de Meta, a costa de cubrir un conjunto más reducido de lenguas.

## Limitaciones y advertencias

- El modelo se entrenó con datos públicos que pueden contener contenido ofensivo, sesgos históricos y estereotipos; el autor lo advierte explícitamente.
- Riesgo de alucinación y traducciones incorrectas en lenguas de origen con pocos datos, especialmente las históricas o minoritarias (arc, hbo, oar, phn, syc, syr).
- La longitud de contexto no está documentada; los modelos Marian suelen estar limitados a nivel de frase u oración, por lo que no es adecuado para documentos largos sin segmentación previa.
- Requiere el token de lengua de destino al inicio de cada segmento; omitirlo produce resultados impredecibles.
- La pipeline `translation` de `transformers` fue eliminada en la versión 5; es necesario usar `MarianMTModel` directamente o instalar `transformers<5`.
- Solo traduce hacia tres lenguas de destino; no soporta traducción inversa (de de/en/nl hacia semítico) ni otros destinos.
- Licencia Apache-2.0 permite uso comercial, pero el usuario debe asumir la responsabilidad sobre los datos de entrenamiento subyacentes.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Helsinki-NLP/opus-mt-tc-bible-big-sem-deu_eng_nld
- Proyecto OPUS-MT: https://github.com/Helsinki-NLP/Opus-MT
- Marian NMT: https://marian-nmt.github.io/
- Repositorio OPUS-MT-train: https://github.com/Helsinki-NLP/OPUS-MT-train
- Documentación de Marian en transformers: https://huggingface.co/docs/transformers/model_doc/marian
- Tatoeba Translation Challenge: https://github.com/Helsinki-NLP/Tatoeba-Challenge/
- OPUS: https://opus.nlpl.eu/
- HPLT bilingual data v1: https://hplt-project.org/datasets/v1
- Corpus bíblico masivamente paralelo: https://aclanthology.org/L14-1215/
- Dashboard OPUS-MT: https://opus.nlpl.eu/dashboard/index.php?pkg=opusmt&test=all&scoreslang=all&chart=standard&model=Tatoeba-MT-models/sem-deu%2Beng%2Bnld/opusTCv20230926max50%2Bbt%2Bjhubc_transformer-big_2024-08-18
- Modelo original MarianNMT: https://object.pouta.csc.fi/Tatoeba-MT-models/sem-deu+eng+nld/opusTCv20230926max50+bt+jhubc_transformer-big_2024-08-18.zip
