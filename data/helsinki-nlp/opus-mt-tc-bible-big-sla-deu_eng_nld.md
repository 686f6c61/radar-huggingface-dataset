# Helsinki-NLP/opus-mt-tc-bible-big-sla-deu_eng_nld

## Resumen

`opus-mt-tc-bible-big-sla-deu_eng_nld` es un modelo de traduccion automatica neuronal (NMT) desarrollado por el grupo de investigacion en tecnologia del lenguaje de la Universidad de Helsinki dentro del proyecto OPUS-MT. Traduce desde 20 lenguas eslavas (entre ellas checo, polaco, ruso, ucraniano, croata, serbio, bulgaro, esloveno, eslovaco, bielorruso, macedonio, bosnio y variantes como el sorbio o el casubio) hacia tres lenguas destino: aleman, ingles y neerlandes.

El modelo pertenece a la familia `opus-mt-tc-bible`, entrenada con datos del corpus OPUS combinados con el corpus biblico masivamente paralelo, lo que permite cubrir lenguas con recursos escasos. La arquitectura es un transformer-big de Marian NMT con aproximadamente 237,7 millones de parametros, tokenizacion SentencePiece de 32.000 unidades y licencia Apache-2.0, lo que facilita su uso comercial y su integracion en pipelines de traduccion.

Su relevancia actual radica en que ofrece traduccion multilingue de alta cobertura para lenguas eslavas de bajos recursos con un modelo unico y ligero (1,9 GB en el repositorio), sin necesidad de desplegar un modelo distinto por cada par de lenguas. En el conjunto de evaluacion Tatoeba multi-multi obtiene un BLEU de 53,8 y un chr-F de 0,69446.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (Marian NMT, variante transformer-big) |
| Parametros totales | 237.727.201 |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos originales en safetensors; cuantizacion no documentada por el autor) |
| Idiomas soportados | Origen: be, bg, bs, cs, csb, cu, de (como origen no listado), dsb, en, hr, hsb, mk, orv, pl, ru, rue, sh, sk, sl, sr, szl, uk. Destino: deu, eng, nld |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (convertidos desde el modelo original MarianNMT) |

## Arquitectura y entrenamiento

El modelo es un transformer encoder-decoder de tipo transformer-big implementado originalmente en Marian NMT (C++ puro) y convertido a PyTorch para su uso con la libreria `transformers` de Hugging Face. Utiliza tokenizacion SentencePiece con vocabulario de 32.000 unidades tanto en origen como en destino (`spm32k,spm32k`). Al tratarse de un modelo multilingue con multiples lenguas destino, requiere un token inicial de identificacion de lengua destino con el formato `>>id<<` (por ejemplo, `>>deu<<`, `>>eng<<` o `>>nld<<`).

Los datos de entrenamiento provienen del corpus `opusTCv20230926max50+bt+jhubc`, que combina datos paralelos de OPUS, el corpus biblico masivamente paralelo y datos de retro-traduccion (back-translation, indicado por `bt`). El sufijo `jhubc` hace referencia a datos bilingues de HPLT. El modelo se publico el 18 de agosto de 2024 y se actualizo en el Hub en diciembre de 2026. No se documenta en la informacion disponible el numero exacto de tokens de entrenamiento ni el uso de tecnicas de RLHF o DPO, que no son habituales en modelos NMT de este tipo.

## Capacidades

- Traduccion automatica multilingue de 20 lenguas eslavas hacia aleman, ingles y neerlandes.
- Generacion de texto a texto (text2text-generation) en el pipeline de `transformers`.
- Seleccion explicita de la lengua destino mediante el token `>>id<<` al inicio de la frase.
- Cobertura de lenguas de bajos recursos y variantes historicas o regionales (por ejemplo, eslavo eclesiastico antiguo `cu`, ruso antiguo `orv`, rusino `rue`, casubio `csb`, sorbio alto y bajo `hsb`/`dsb`, silesiano `szl`).
- Traduccion de frases individuales y lotes de frases con padding.
- No dispone de soporte documentado de tool calling, agentes, razonamiento multi-paso, vision, audio ni modo de pensamiento.

## Casos de uso

- Traduccion de documentacion tecnica multilingue: el modelo puede traducir simultaneamente documentacion escrita en checo, polaco o ruso hacia ingles o aleman, usando el token de lengua destino adecuado en cada llamada, lo que simplifica el mantenimiento de un unico servicio de traduccion.
- Localizacion de contenido web para mercados de Europa central y oriental: permite convertir catalogos o paginas de producto desde lenguas eslavas hacia aleman y neerlandes, dos mercados clave en comercio electronico europeo.
- Procesamiento de corpus historicos y religiosos: gracias a su entrenamiento con el corpus biblico y su cobertura de lenguas como el eslavo eclesiastico o el ruso antiguo, es adecuado para digitalizar y traducir textos historicos.
- Atencion al cliente en centros de soporte multilingues: puede traducir tickets o mensajes de usuarios en lenguas eslavas hacia ingles para su enrutamiento interno, con un modelo unico de 237 millones de parametros facil de desplegar.
- Traduccion de subtitulos y contenido audiovisual: la arquitectura transformer-big ofrece calidad suficiente para frases cortas y medias, y su licencia Apache-2.0 permite uso comercial sin restricciones.
- Integracion en pipelines de analisis de datos: permite normalizar textos multilingues de fuentes eslavas hacia ingles antes de alimentar modelos de clasificacion, analisis de sentimiento o busqueda semantica.
- Traduccion de documentacion legal o administrativa entre lenguas eslavas y aleman/neerlandes, aprovechando la cobertura de variantes regionales que otros modelos no incluyen.

## Benchmarks y rendimiento

Resultados declarados por el autor en el model-index (no verificados):

| Tarea | Dataset | Metrica | Valor |
|---|---|---|---|
| Translation multi-multi | tatoeba-test-v2020-07-28-v2023-09-26 (multi-multi) | BLEU | 53,8 |
| Translation multi-multi | tatoeba-test-v2020-07-28-v2023-09-26 (multi-multi) | chr-F | 0,69446 |

No se han publicado en la informacion disponible resultados desglosados por par de lenguas ni comparaciones con otros modelos en el model-index.

## Requisitos de hardware

- VRAM estimada para inferencia en precision completa (fp32): aproximadamente 1 GB para los pesos (237,7 M de parametros) mas memoria para activaciones y tokenizador; en la practica suele requerir entre 1,5 y 2 GB.
- En fp16/bf16: aproximadamente 0,5 GB de pesos, con un consumo total tipico inferior a 1,5 GB.
- Cabe holgadamente en GPU de consumo como RTX 3060, RTX 4060, RTX 4090 o incluso en CPU para cargas moderadas.
- GPU recomendadas para produccion de alto rendimiento: A100, H100 o L4 para servir muchos usuarios en paralelo; para uso individual, cualquier GPU con al menos 2 GB de VRAM es suficiente.
- Opciones de despliegue: `transformers` (MarianMTModel), servidores de inferencia compatibles con el pipeline de `transformers` (por ejemplo, TGI o endpoints de Hugging Face), y exportacion a ONNX o conversion a otros formatos no documentada por el autor. No se documenta soporte nativo en llama.cpp u Ollama por tratarse de un modelo encoder-decoder Marian.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada. Por el tamano del modelo (237 M de parametros), se espera una latencia baja por frase en GPU, pero no hay cifras oficiales.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| opus-mt-tc-bible-big-sla-deu_eng_nld | 237,7 M | No disponible | 20 origen eslavas, 3 destino | Apache-2.0 | Hugging Face (Helsinki-NLP) |
| Modelos OPUS-MT individuales por par (p. ej. opus-mt-cs-en) | Variable, tipicamente menor | No disponible | 2 idiomas por modelo | Apache-2.0 | Hugging Face (Helsinki-NLP) |
| NLLB-200 (Meta) | Hasta 54,5 B (variante 600 M disponible) | No disponible | 200 idiomas | CC-BY-NC 4.0 (no comercial en algunas variantes) | Hugging Face |
| M2M-100 (Meta) | 418 M / 1,2 B / 10 B | No disponible | 100 idiomas | MIT (segun variante) | Hugging Face |

La ventaja principal de este modelo frente a los OPUS-MT por par es la cobertura de 20 lenguas origen en un unico checkpoint, lo que reduce el coste operativo. Frente a NLLB-200 o M2M-100, es mucho mas ligero y tiene licencia Apache-2.0 permisiva para uso comercial, aunque su cobertura linguistica es menor y no se dispone de comparativas directas de calidad en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo se entrena con datos publicos que pueden contener contenido perturbador, ofensivo o estereotipos historicos y actuales; el autor lo advierte explicitamente.
- Riesgo de alucinacion y de traducciones incorrectas en frases ambiguas, dominios muy especializados o lenguas con pocos datos.
- La cobertura de lenguas es limitada a las 20 lenguas eslavas de origen y a tres lenguas destino; no traduce hacia lenguas eslavas ni entre lenguas no listadas.
- Requiere el token de lengua destino `>>id<<` al inicio de cada frase; omitirlo o usar un identificador no valido puede degradar la calidad de la traduccion.
- La longitud de contexto no esta documentada; los modelos Marian suelen tener limites de 512 tokens, por lo que frases o documentos muy largos deben dividirse.
- La licencia Apache-2.0 permite uso comercial, pero el usuario debe asumir la responsabilidad sobre los sesgos y la calidad de las traducciones en produccion.
- La evaluacion publicada es agregada (multi-multi) y no verificada; no hay garantias de rendimiento homogeneo entre todos los pares de lenguas.
- En `transformers` 5 el pipeline `translation` fue eliminado; es necesario usar `MarianMTModel` y `MarianTokenizer` directamente o instalar `transformers<5`.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Helsinki-NLP/opus-mt-tc-bible-big-sla-deu_eng_nld
- Proyecto OPUS-MT: https://github.com/Helsinki-NLP/Opus-MT
- Marian NMT: https://marian-nmt.github.io/
- OPUS-MT-train: https://github.com/Helsinki-NLP/OPUS-MT-train
- Dashboard OPUS-MT: https://opus.nlpl.eu/dashboard/index.php?pkg=opusmt&test=all&scoreslang=all&chart=standard&model=Tatoeba-MT-models/sla-deu%2Beng%2Bnld/opusTCv20230926max50%2Bbt%2Bjhubc_transformer-big_2024-08-18
- Documentacion de Marian en transformers: https://huggingface.co/docs/transformers/model_doc/marian
- Tatoeba Translation Challenge: https://github.com/Helsinki-NLP/Tatoeba-Challenge/
- HPLT bilingual data v1: https://hplt-project.org/datasets/v1
- Corpus biblico masivamente paralelo: https://aclanthology.org/L14-1215/
- Modelo original MarianNMT: https://object.pouta.csc.fi/Tatoeba-MT-models/sla-deu+eng+nld/opusTCv20230926max50+bt+jhubc_transformer-big_2024-08-18.zip
- Traducciones del conjunto de test: https://object.pouta.csc.fi/Tatoeba-MT-models/sla-deu+eng+nld/opusTCv20230926max50+bt+jhubc_transformer-big_2024-08-18.test.txt
- Puntuaciones del conjunto de test: https://object.pouta.csc.fi/Tatoeba-MT-models/sla-deu+eng+nld/opusTCv20230926max50+bt+jhubc_transformer-big_2024-08-18.eval.txt
