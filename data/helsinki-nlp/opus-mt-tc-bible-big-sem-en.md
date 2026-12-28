# Helsinki-NLP/opus-mt-tc-bible-big-sem-en

## Resumen

`opus-mt-tc-bible-big-sem-en` es un modelo de traduccion automatica neuronal (NMT) desarrollado por el Language Technology Research Group de la Universidad de Helsinki dentro del proyecto OPUS-MT. Traduce desde un conjunto de lenguas semiticas (amharico, arabe, arameo, hebreo, maltes, tigrina, tigre, siríaco, entre otras variantes) hacia ingles.

Se trata de un transformer de tipo "big" entrenado originalmente con Marian NMT y convertido a PyTorch mediante la libreria transformers. El modelo forma parte de la familia OPUS-MT-tc-bible, un esfuerzo por ofrecer traduccion neuronal abierta para lenguas con pocos recursos, y su relevancia radica en cubrir combinaciones linguisticas poco atendidas por los modelos comerciales, con licencia Apache-2.0 y un rendimiento declarado de 48,5 BLEU en el conjunto de evaluacion Tatoeba.

Con aproximadamente 239 millones de parametros y un tamano de repositorio de 1,9 GB, es un modelo de traduccion dedicado, no un modelo generativo de proposito general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (Marian NMT, variante transformer-big) |
| Parametros totales | 238.905.951 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | Origen: am, ar, arc, hbo, he, jpa, mt, oar, phn, sgw, syc, syr, ti, tig, tmr (y variantes acm, afb, amh, apc, ara, arq, arz, heb, mlt, tig, tir). Destino: en |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors y PyTorch (libreria transformers) |

## Arquitectura y entrenamiento

El modelo emplea una arquitectura transformer encoder-decoder de tipo "big" implementada en Marian NMT (C++) y posteriormente convertida a PyTorch para su uso con transformers. La tokenizacion se realiza con SentencePiece con vocabularios de 32k tokens (`spm32k,spm32k`).

Los datos de entrenamiento provienen del corpus `opusTCv20230926max50+bt+jhubc`, construido a partir del proyecto Tatoeba Translation Challenge e incluyendo datos bilingues de HPLT v1 y del corpus biblico masivamente paralelo. El sufijo "bt" indica el uso de back-translation y "jhubc" hace referencia a datos de la Universidad Johns Hopkins. No se especifica en la informacion disponible el numero total de tokens de entrenamiento ni si se aplicaron tecnicas de RLHF o DPO (poco habituales en modelos NMT dedicados).

## Capacidades

- Traduccion automatica de lenguas semiticas hacia ingles (texto a texto).
- Cobertura de un amplio conjunto de variantes linguisticas semiticas, incluyendo lenguas historicas como arameo, siríaco y fenicio.
- Generacion de texto condicionada a la tarea de traduccion.
- No dispone de soporte documentado de tool calling, function calling, agentes, razonamiento multi-paso, vision ni audio.
- No dispone de modo de razonamiento ni etiquetas think.

## Casos de uso

- Traduccion de documentacion historica y religiosa: el modelo cubre arameo, siríaco y hebreo biblico, lo que permite traducir textos academicos o religiosos al ingles de forma automatizada.
- Localizacion de contenidos para comunidades linguisticas minoritarias: util para ONG y medios que publican contenido en amharico, tigrina o maltes y necesitan versiones en ingles.
- Procesamiento de corpus multilingues en investigacion linguistica: integrable en pipelines de analisis de corpus paralelos para alinear y traducir oraciones de lenguas semiticas.
- Atencion al ciudadano en contextos multilingues: traduccion de consultas en arabe o amharico a ingles para su posterior tramitacion en servicios publicos.
- Traduccion de redes sociales y contenido generado por usuarios: el modelo puede procesar frases cortas de arabe dialectal (acm, afb, apc, arq, arz) hacia ingles.
- Sistemas de traduccion asistida por ordenador (CAT): como motor de traduccion automatica integrado en herramientas de traduccion profesional para pares de lenguas poco cubiertos.
- Enriquecimiento de datasets: generacion de traducciones de referencia para construir corpus paralelos adicionales en lenguas semiticas.

## Benchmarks y rendimiento

Resultados declarados por el autor en el model-index (no verificados):

| Tarea | Dataset | Metrica | Valor |
|---|---|---|---|
| Translation multi-eng | tatoeba-test-v2020-07-28-v2023-09-26 | BLEU | 48,5 |
| Translation multi-eng | tatoeba-test-v2020-07-28-v2023-09-26 | chr-F | 0,64511 |

El conjunto de evaluacion contiene 10.000 oraciones y 71.553 palabras. No se han publicado resultados comparativos con otros modelos en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en precision completa (fp32): aproximadamente 1 GB para los pesos, mas overhead de activaciones; en la practica, 2-3 GB suelen ser suficientes para lotes pequenos.
- VRAM estimada en fp16/bf16: alrededor de 500 MB para los pesos, con overhead adicional.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM es suficiente; funciona en CPU para cargas ligeras.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU moderna (RTX 3060, RTX 4090, etc.) e incluso en equipos sin GPU dedicada.
- Opciones de despliegue: transformers (MarianMTModel), servidores de inferencia compatibles con transformers; no se documenta soporte nativo en vLLM, llama.cpp ni Ollama (formatos no GGUF).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | BLEU (Tatoeba multi-eng) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| opus-mt-tc-bible-big-sem-en | 238,9 M | no disponible | 48,5 | Apache-2.0 | Hugging Face |
| Otros modelos OPUS-MT sem-en (variantes no "big") | no disponible | no disponible | no disponible | Apache-2.0 | Hugging Face |
| Modelos NLLB-200 (Meta) | hasta 54,5 B | no disponible | no disponible | CC-BY-NC 4.0 | Hugging Face |
| Modelos M2M-100 (Meta) | hasta 12 B | no disponible | no disponible | MIT | Hugging Face |

No se dispone de datos de benchmarks comparativos directos en la informacion proporcionada; la comparativa se limita a caracteristicas estructurales y de licencia.

## Limitaciones y advertencias

- El modelo se entrena con datos publicos que pueden contener contenido ofensivo, perturbador o estereotipos historicos y actuales.
- Riesgo de alucinacion y errores de traduccion, especialmente en lenguas con pocos recursos o variantes dialectales poco representadas.
- La direccion de traduccion es unicamente hacia ingles; no soporta traduccion inversa ni entre lenguas semiticas.
- La longitud de contexto no esta documentada; como modelo NMT por oraciones, no esta disenado para documentos largos sin segmentacion previa.
- La licencia Apache-2.0 permite uso comercial, pero el autor advierte sobre sesgos en los datos de entrenamiento.
- El pipeline `translation` de transformers fue eliminado en transformers 5; es necesario usar `MarianMTModel` directamente o instalar `transformers<5`.
- No se documenta soporte para cuantizacion ni formatos optimizados para inferencia en CPU/edge.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Helsinki-NLP/opus-mt-tc-bible-big-sem-en
- Proyecto OPUS-MT: https://github.com/Helsinki-NLP/Opus-MT
- Marian NMT: https://marian-nmt.github.io/
- OPUS-MT-train: https://github.com/Helsinki-NLP/OPUS-MT-train
- Dashboard OPUS-MT: https://opus.nlpl.eu/dashboard/index.php?pkg=opusmt&test=all&scoreslang=all&chart=standard&model=Tatoeba-MT-models/sem-eng/opusTCv20230926max50%2Bbt%2Bjhubc_transformer-big_2024-08-17
- Tatoeba Translation Challenge: https://github.com/Helsinki-NLP/Tatoeba-Challenge/
- HPLT bilingual data v1: https://hplt-project.org/datasets/v1
- Corpus biblico paralelo: https://aclanthology.org/L14-1215/
- Documentacion de Marian en transformers: https://huggingface.co/docs/transformers/model_doc/marian
- Modelo original MarianNMT: https://object.pouta.csc.fi/Tatoeba-MT-models/sem-eng/opusTCv20230926max50+bt+jhubc_transformer-big_2024-08-17.zip
- Publicacion OPUS-MT: https://doi.org/10.1 (referencia incompleta en la model card)
