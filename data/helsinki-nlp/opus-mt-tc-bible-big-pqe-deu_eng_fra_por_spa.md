# Helsinki-NLP/opus-mt-tc-bible-big-pqe-deu_eng_fra_por_spa

## Resumen

El modelo `opus-mt-tc-bible-big-pqe-deu_eng_fra_por_spa` es un sistema de traduccion automatica neuronal (NMT) desarrollado por el Language Technology Research Group de la Universidad de Helsinki dentro del proyecto OPUS-MT. Traduce desde lenguas malayo-polinesias orientales (codigo `pqe`, que agrupa decenas de idiomas del Pacifico como maori, tongano, samoano, tahitiano, fiyiano, hawaiiano y muchos otros) hacia cinco idiomas de destino: aleman, ingles, frances, portugues y espanol.

Se trata de un modelo transformer-big entrenado con el framework Marian NMT y convertido a PyTorch para su uso con la libreria `transformers`. Con 239,6 millones de parametros, forma parte de la familia de modelos multilingues OPUS-MT-tc-bible, orientada a cubrir pares de lenguas con pocos recursos mediante entrenamiento sobre corpus paralelos de OPUS, el corpus biblico masivo y datos de Tatoeba.

Su relevancia radica en que ofrece traduccion de alta cobertura para un conjunto muy amplio de lenguas de baja o muy baja disponibilidad de recursos, algo que los modelos multilingues generalistas de gran tamano suelen cubrir de forma deficitaria. La licencia Apache-2.0 permite uso comercial sin restricciones significativas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (Marian NMT, variante transformer-big) |
| Parametros totales | 239.610.126 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo de traduccion por frases; sin ventana de contexto documentada) |
| Tipos de cuantizacion | no disponible (pesos en safetensors y pytorch; no se documentan cuantizaciones oficiales) |
| Idiomas soportados | 92 lenguas de origen (malayo-polinesias orientales) y 5 de destino: deu, eng, fra, por, spa |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors, pytorch (transformers) |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura transformer-big de Marian NMT, un encoder-decoder clasico de traduccion automatica con atencion. Se entreno sobre el dataset `opusTCv20230926max50+bt+jhubc`, que combina datos paralelos de OPUS, el corpus biblico masivamente paralelo, datos de Tatoeba y tecnicas de back-translation y jhubc (data cleaning). El preprocesado utiliza SentencePiece con vocabulario de 32.000 tokens (`spm32k,spm32k`).

Como modelo multilingue con multiples idiomas de destino, requiere un token de idioma al inicio de la frase en la forma `>>id<<` (por ejemplo `>>deu<<`, `>>eng<<`, `>>fra<<`, `>>por<<`, `>>spa<<`, o `>>xxx<<`). El modelo original en formato Marian esta disponible como archivo ZIP en el servidor de CSC y fue convertido a PyTorch para su uso con `transformers`. No se documenta en la informacion disponible el numero exacto de tokens de entrenamiento ni si se aplico RLHF o DPO (no aplica en un modelo NMT clasico).

## Capacidades

- Traduccion automatica multilingue desde 92 lenguas malayo-polinesias orientales hacia aleman, ingles, frances, portugues y espanol.
- Generacion de texto a texto (text2text) orientada a traduccion.
- Seleccion explicita de idioma de destino mediante tokens de prefijo `>>id<<`.
- Cobertura de lenguas de muy baja disponibilidad de recursos (maori, tongano, samoano, tahitiano, fiyiano, hawaiiano, entre muchas otras).
- No soporta tool calling, function calling, razonamiento multi-paso, vision, audio ni modo de pensamiento (es un modelo NMT puro).
- Capacidades multilingues limitadas a los pares origen-destino indicados; no es un modelo generativo de proposito general.

## Casos de uso

- Traduccion de contenido religioso y biblico: el modelo se entreno parcialmente sobre el corpus biblico masivamente paralelo, por lo que es especialmente adecuado para traducir textos de este dominio desde lenguas del Pacifico hacia los cinco idiomas de destino.
- Localizacion de interfaces y documentacion para comunidades del Pacifico: permite traducir cadenas de texto desde lenguas como maori o tongano hacia ingles o espanol en pipelines de localizacion.
- Traduccion de contenido turistico y cultural: util para digitalizar y traducir material sobre culturas polinesias y melanesias hacia idiomas europeos.
- Procesamiento de corpus academicos y antropologicos: investigacion en linguistica comparada que requiera traducir muestras de lenguas malayo-polinesias orientales a ingles o espanol.
- Traduccion de noticias y comunicados oficiales de paises del Pacifico: el modelo puede integrarse en flujos de traduccion automatica para medios que publiquen en lenguas locales.
- Generacion de datos paralelos sinteticos: util para aumentar corpus de entrenamiento en proyectos de investigacion en NMT de bajos recursos, traduciendo hacia ingles o espanol para crear pares adicionales.
- Traduccion de subtitulos y transcripciones: para contenido audiovisual en lenguas del Pacifico hacia los cinco idiomas de destino, aunque con las limitaciones propias de un modelo de frases.

## Benchmarks y rendimiento

Resultados declarados por el autor en el model-index (no verificados):

| Tarea | Dataset | Metrica | Valor |
|---|---|---|---|
| Translation multi-multi | tatoeba-test-v2020-07-28-v2023-09-26 | BLEU | 22.2 |
| Translation multi-multi | tatoeba-test-v2020-07-28-v2023-09-26 | chr-F | 0.36673 |

No se han publicado resultados de benchmarks adicionales en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1-2 GB en precision fp32 para los 239,6 millones de parametros (unos 960 MB solo de pesos), mas overhead de activaciones y tokenizador; en fp16 rondaria 0,5-1 GB.
- GPU recomendadas: cualquier GPU con al menos 2-4 GB de VRAM es suficiente; funciona en GPUs consumer como RTX 3060, RTX 4060, RTX 4090, y tambien en GPUs de datacenter como A100 o H100 (aunque estas ultimas estan sobredimensionadas para este modelo).
- Cabe en GPU consumer: si, en practicamente cualquier GPU consumer moderna e incluso en CPU para inferencia por lotes pequenos.
- Opciones de despliegue: `transformers` con `MarianMTModel` y `MarianTokenizer` (recomendado), servidores de inferencia compatibles con transformers (TGI, vLLM con soporte encoder-decoder), y el modelo original Marian NMT en C++ para maximo rendimiento. El pipeline `translation` de transformers fue eliminado en transformers 5, por lo que se debe usar el codigo de ejemplo de la model card o instalar `transformers<5`.
- Latencia y throughput estimados: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| opus-mt-tc-bible-big-pqe-deu_eng_fra_por_spa | 239,6 M | no disponible | 92 origen / 5 destino | Apache-2.0 | Hugging Face |
| Otros modelos OPUS-MT-tc-bible (misma familia) | ~200-300 M | no disponible | variable segun par | Apache-2.0 | Hugging Face |
| Modelos NMT multilingues genericos (p. ej. NLLB-200) | 600 M - 54 B | hasta 512 tokens | hasta 200 idiomas | CC-BY-NC o similar | Hugging Face |
| Marian NMT transformer-big base | ~200-300 M | no disponible | segun entrenamiento | Apache-2.0 | GitHub / Hugging Face |

Nota: los datos de modelos comparables no estan disponibles en la informacion proporcionada; la tabla refleja solo lo documentado para este modelo y categorias generales conocidas. No se dispone de comparativas de rendimiento directas en la informacion disponible.

## Limitaciones y advertencias

- Sesgos conocidos: el modelo se entreno sobre datasets publicos que pueden contener contenido perturbador, ofensivo y estereotipos historicos y actuales; la model card incluye un aviso explicito al respecto.
- Riesgo de alucinacion: al ser un modelo NMT puro, no genera contenido libre, pero puede producir traducciones incorrectas o inventadas en frases fuera de dominio o en lenguas con muy pocos datos.
- Limitaciones de contexto o idioma: es un modelo de traduccion por frases; no se documenta una ventana de contexto larga, por lo que textos largos deben segmentarse en frases. La cobertura de las 92 lenguas de origen es desigual y depende de la disponibilidad de datos paralelos.
- Restricciones de licencia: Apache-2.0 permite uso comercial, modificacion y redistribucion con atribucion y aviso de cambios; no hay restricciones de uso comercial significativas.
- Caveats para produccion: el pipeline `translation` de transformers fue eliminado en transformers 5; es necesario usar el codigo con `MarianMTModel` y `MarianTokenizer` o fijar `transformers<5`. El modelo requiere el token de idioma de destino `>>id<<` al inicio de cada frase. Los resultados de BLEU (22.2) y chr-F (0.36673) son globales para multi-multi y no estan verificados, por lo que el rendimiento puede variar mucho segun el par concreto.

## Enlaces

- Hugging Face: https://huggingface.co/Helsinki-NLP/opus-mt-tc-bible-big-pqe-deu_eng_fra_por_spa
- Proyecto OPUS-MT: https://github.com/Helsinki-NLP/Opus-MT
- Marian NMT: https://marian-nmt.github.io/
- OPUS: https://opus.nlpl.eu/
- OPUS-MT-train: https://github.com/Helsinki-NLP/Opus-MT-train
- Modelo original Marian: https://object.pouta.csc.fi/Tatoeba-MT-models/pqe-deu+eng+fra+por+spa/opusTCv20230926max50+bt+jhubc_transformer-big_2024-05-30.zip
- OPUS-MT dashboard: https://opus.nlpl.eu/dashboard/index.php?pkg=opusmt&test=all&scoreslang=all&chart=standard&model=Tatoeba-MT-models/pqe-deu%2Beng%2Bfra%2Bpor%2Bspa/opusTCv20230926max50%2Bbt%2Bjhubc_transformer-big_2024-05-30
- Documentacion Marian en transformers: https://huggingface.co/docs/transformers/model_doc/marian
- Tatoeba Translation Challenge: https://github.com/Helsinki-NLP/Tatoeba-Challenge/
- HPLT bilingual data v1: https://hplt-project.org/datasets/v1
- Corpus biblico masivamente paralelo: https://aclanthology.org/L14-1215/
