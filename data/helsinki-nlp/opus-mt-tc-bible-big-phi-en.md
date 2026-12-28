# Helsinki-NLP/opus-mt-tc-bible-big-phi-en

## Resumen
opus-mt-tc-bible-big-phi-en es un modelo de traduccion automatica neuronal desarrollado por el grupo de investigacion en tecnologia del lenguaje de la Universidad de Helsinki, dentro del proyecto OPUS-MT. Traduce hacia el ingles (en) desde veinticuatro idiomas de Filipinas, entre ellos tagalo/filipino (fil), cebuano (ceb), ilocano (ilo), hiligaynon (hil), waray (war), bikol (bik), ilonggo, aklanon (akl), bicol y otras lenguas minoritarias del archipielago.

El modelo es un transformer-big de Marian NMT con 235.372.776 parametros, convertido a PyTorch mediante la libreria transformers. Forma parte de la familia opus-mt-tc-bible, entrenada con datos paralelos de la Tatoeba Translation Challenge, HPLT y el corpus biblico masivamente paralelo, lo que permite cubrir lenguas con recursos escasos que apenas tienen modelos de traduccion publicos.

Su relevancia radica en la cobertura de idiomas filipinos poco representados y en su licencia Apache-2.0, sin restricciones de uso comercial. El repositorio ocupa 1,9 GB y el modelo declara un BLEU de 20,5 y un chr-F de 0,40265 en el conjunto de test multilingue de Tatoeba.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer seq2seq (Marian NMT, configuracion transformer-big) |
| Parametros totales | 235.372.776 |
| Longitud de contexto | no disponible (tokenizacion SentencePiece spm32k) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | 24 idiomas de origen (akl, bcl, bik, bto, ceb, cgc, fil, gor, hil, ify, ilo, krj, mbb, mbt, mog, mrw, msm, mta, obo, pag, pam, sxn, tbl, war) hacia ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors y PyTorch (transformers); modelo original Marian en ZIP |

## Arquitectura y entrenamiento
El modelo sigue una arquitectura transformer encoder-decoder de tipo seq2seq implementada originalmente en Marian NMT y exportada a PyTorch. La configuracion transformer-big implica un mayor numero de capas y dimensiones ocultas respecto a la variante base, con aproximadamente 235 millones de parametros. El preprocesado emplea SentencePiece con vocabularios de 32.000 tokens para origen y destino (spm32k, spm32k).

Los datos de entrenamiento proceden del conjunto opusTCv20230926max50+bt+jhubc, que combina el corpus de la Tatoeba Translation Challenge, datos del proyecto HPLT y el corpus biblico masivamente paralelo. El sufijo bt indica uso de backtranslation y jhubc hace referencia a datos paralelos de la Universidad Johns Hopkins. No se dispone de informacion sobre el numero exacto de tokens de entrenamiento ni sobre tecnicas de RLHF o DPO (en un modelo de traduccion puro no son habituales). El modelo original de Marian fue publicado el 17 de agosto de 2024.

## Capacidades
- Traduccion automatica de veinticuatro idiomas de Filipinas hacia el ingles.
- Generacion de texto condicionada a la tarea (text-to-text) en el contexto de traduccion.
- Manejo de lenguas con recursos escasos cubiertas mediante datos biblicos y paralelos de Tatoeba y HPLT.
- No se documenta soporte de tool calling ni de function calling.
- No se documenta soporte de agentes ni de razonamiento multi-paso.
- No se documenta modo de pensamiento (thinking), vision ni audio.
- La model card no declara capacidades multilingues adicionales mas alla del par origen-destino indicado.

## Casos de uso
- Traduccion de documentacion publica a ingles: el modelo permite llevar contenido administrativo o comunitario escrito en lenguas filipinas (cebuano, waray, ilocano, etc.) a ingles para su difusion internacional, gracias a la cobertura de 24 idiomas de origin.
- Localizacion inversa de contenidos: convertir textos en filipino o cebuano a ingles antes de su traduccion a otros idiomas, usando el ingles como lengua puente en un pipeline multi-salto.
- Procesamiento de contenido religioso y biblico: dado que el entrenamiento incluye el corpus biblico masivamente paralelo, es adecuado para traducir material de comunidades religiosas con terminologia coherente.
- Enriquecimiento de corpus de investigacion: generar traducciones de referencia en lenguas filipinas para construir o validar datasets paralelos en estudios de lingustica computacional.
- Atencion al ciudadano en Filipinas: traducir consultas o formularios enviados en lenguas regionales a ingles para que un sistema centralizado o un operador angloparlante pueda procesarlos.
- Analisis de redes sociales o prensa regional: normalizar al ingles publicaciones en waray, hiligaynon o bikol para aplicar tecnicas de analisis de texto entrenadas en ingles.
- Pipelines de moderacion de contenido: convertir textos en lenguas filipinas a ingles para pasarlos por clasificadores entrenados en esa lengua.

## Benchmarks y rendimiento

| Tarea | Dataset | Metrica | Valor |
|---|---|---|---|
| Translation multi-eng | tatoeba-test-v2020-07-28-v2023-09-26 | BLEU | 20,5 |
| Translation multi-eng | tatoeba-test-v2020-07-28-v2023-09-26 | chr-F | 0,40265 |

El conjunto de evaluacion consta de 4.100 frases y 28.584 palabras segun la tabla de la model card. Los resultados no estan verificados (verified: false) en el model-index. No se han publicado otros resultados de benchmarks en la informacion disponible.

## Requisitos de hardware
- VRAM estimada en fp32: aproximadamente 1,9 GB para pesos (235 M de parametros); en fp16 o bf16 alrededor de 1 GB.
- GPU recomendadas: modelos de gama alta (A100, H100) no son necesarios; una GPU de gama media con 4-8 GB de VRAM es suficiente.
- Cabe en GPU de consumo: si, en cualquier GPU moderna con al menos 2-4 GB de VRAM (por ejemplo GTX 1650, RTX 3060, RTX 4090); tambien es viable en CPU para uso por lotes.
- Opciones de despliegue: libreria transformers con MarianMTModel/MarianTokenizer, servidores Hugging Face Inference Endpoints (endpoint compatible), y despliegue con frameworks de inferencia estandar de transformers; no se documenta soporte especifico para vLLM, llama.cpp u Ollama.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Helsinki-NLP/opus-mt-tc-bible-big-phi-en | 235,4 M | no disponible | BLEU 20,5 / chr-F 0,4027 en Tatoeba multi-eng | Apache-2.0 | Hugging Face |
| Modelos individuales de pares como opus-mt-fil-en | no disponible | no disponible | no disponible | Apache-2.0 (segun catalogo OPUS-MT) | Hugging Face |
| Modelos NLLB de Meta para filipino-ingles | no disponible | no disponible | no disponible | CC-BY-NC-4.0 (no comercial) | Hugging Face |

No se dispone de datos detallados de parametros ni rendimiento de los modelos comparables en la informacion proporcionada. La principal ventaja de opus-mt-tc-bible-big-phi-en es la cobertura de 24 lenguas filipinas en un solo modelo y la licencia Apache-2.0, frente a la restriccion no comercial de NLLB.

## Limitaciones y advertencias
- El modelo se entrena con datos publicos que pueden contener contenido ofensivo, sesgos historicos y estereotipos; la model card advierte explicitamente de este riesgo.
- Como modelo de traduccion, puede producir alucinaciones o traducciones incorrectas en frases ambiguas, especialmente en lenguas con pocos datos paralelos.
- La cobertura de lenguas filipinas es desigual: los idiomas con mas datos (fil, ceb) suelen rendir mejor que las lenguas minoritarias (por ejemplo krj, mbb, sxn).
- El modelo solo traduce hacia ingles; no soporta traduccion inversa (ingles a lenguas filipinas) ni otros pares.
- La licencia Apache-2.0 permite uso comercial sin restricciones, aunque conviene revisar la procedencia de los datos de entrenamiento.
- La API de la pipeline de traduccion fue eliminada en transformers 5; debe usarse MarianMTModel y MarianTokenizer directamente o instalar transformers<5.
- No hay datos publicados sobre latencia, throughput ni cuantizaciones soportadas.
- El modelo es de 2024 y no incluye mejoras de decodificacion especulativa u otras optimizaciones modernas.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/Helsinki-NLP/opus-mt-tc-bible-big-phi-en
- Proyecto OPUS-MT: https://github.com/Helsinki-NLP/Opus-MT
- Repositorio de entrenamiento OPUS-MT-train: https://github.com/Helsinki-NLP/OPUS-MT-train
- Documentacion de Marian en transformers: https://huggingface.co/docs/transformers/model_doc/marian
- Tatoeba Translation Challenge: https://github.com/Helsinki-NLP/Tatoeba-Challenge/
- HPLT bilingual data v1: https://hplt-project.org/datasets/v1
- Corpus biblico masivamente paralelo: https://aclanthology.org/L14-1215/
- Modelo original Marian: https://object.pouta.csc.fi/Tatoeba-MT-models/phi-eng/opusTCv20230926max50+bt+jhubc_transformer-big_2024-08-17.zip
- Dashboard OPUS-MT: https://opus.nlpl.eu/dashboard/index.php?pkg=opusmt&test=all&scoreslang=all&chart=standard&model=Tatoeba-MT-models/phi-eng/opusTCv20230926max50%2Bbt%2Bjhubc_transformer-big_2024-08-17
- Conjunto de test: https://object.pouta.csc.fi/Tatoeba-MT-models/phi-eng/opusTCv20230926max50+bt+jhubc_transformer-big_2024-08-17.test.txt
- Resultados de evaluacion: https://object.pouta.csc.fi/Tatoeba-MT-models/phi-eng/opusTCv20230926max50+bt+jhubc_transformer-big_2024-08-17.eval.txt
