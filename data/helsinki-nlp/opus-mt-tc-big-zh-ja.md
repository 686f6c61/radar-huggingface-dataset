# Helsinki-NLP/opus-mt-tc-big-zh-ja

## Resumen

`opus-mt-tc-big-zh-ja` es un modelo de traduccion automatica neuronal (NMT) chino-japones desarrollado por el Language Technology Research Group de la Universidad de Helsinki dentro del proyecto OPUS-MT. Concretamente traduce de chino (zho) a japones (jpn) y forma parte de la coleccion de modelos publicados para el Tatoeba Translation Challenge.

Se trata de un transformer-big entrenado con el framework Marian NMT y posteriormente convertido a PyTorch para su uso con la libreria `transformers`. Cuenta con 209.158.401 parametros y un vocabulario SentencePiece de 32.000 unidades por lado, un tamano que lo situa en la gama "big" de la familia OPUS-MT (frente a las variantes base de menor capacidad).

Su relevancia actual reside en que ofrece una alternativa ligera, de pesos abiertos y con licencia permisiva (Apache 2.0 o CC-BY 4.0) para un par de idiomas con poca cobertura en modelos especializados. La model card declara un BLEU de 24.6 y un chr-F de 0.2779 sobre el conjunto `tatoeba-test-v2021-08-07`, lo que permite evaluar rapidamente si encaja en pipelines de traduccion existentes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (Marian NMT, variante transformer-big) |
| Parametros totales | 209.158.401 |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible en la informacion proporcionada |
| Idiomas soportados | Chino (zho, origen) y japones (jpn, destino) |
| Licencia | Apache 2.0 o CC-BY 4.0 |
| Formato de pesos | Safetensors, PyTorch, TensorFlow (repo de 3.1 GB) |

## Arquitectura y entrenamiento

El modelo emplea la arquitectura transformer encoder-decoder implementada en Marian NMT, una libreria escrita en C++ orientada a entrenamiento e inferencia de traduccion automatica. La variante `transformer-big` implica una configuracion ampliada respecto a las variantes base del proyecto. La tokenizacion se realiza con SentencePiece con vocabulario de 32.000 unidades en origen y destino (`spm32k,spm32k`), y el modelo publicado corresponde al artefacto original `opusTCv20210807-sepvoc_transformer-big_2022-07-28.zip`.

El entrenamiento se realizo sobre el corpus OPUS (version `opusTCv20210807`), recopilado a traves de los pipelines de OPUS-MT-train. La model card no detalla el numero de tokens de entrenamiento, la composicion exacta del dataset ni la aplicacion de tecnicas de optimizacion como RLHF o DPO; en un modelo de traduccion supervisado como este tal etapa de alineacion no esta documentada. Tampoco detalla innovaciones tecnicas adicionales como decodificacion especulativa o atencion lineal.

## Capacidades

- Traduccion de texto chino a japones en un unico par de idiomas.
- Generacion text2text de secuencia a secuencia dentro del par zho-jpn.
- Aplicable a frases independientes y parrafos cortos en la direccion documentada.
- Compatible con la API de `MarianMTModel` y `MarianTokenizer` de `transformers`.
- Exportacion en PyTorch, TensorFlow y safetensors para distintos entornos de despliegue.
- No soporta tool calling, agentes, razonamiento multi-paso ni modo thinking.
- No tiene capacidades de vision ni audio.

## Casos de uso

- Localizacion de documentacion tecnica de proyectos de software con original chino y destino japones: el modelo se invoca frase a frase o por parrafos desde un pipeline de `transformers`, y su licencia permisiva permite redistribuir los pesos en un producto interno.
- Traduccion automatica en aplicaciones moviles o de escritorio que operan offline: al ser un modelo de 209 millones de parametros se puede empaquetar en el cliente sin depender de una API de terceros.
- Preprocesado en proyectos de NLP multimodales: cuando se dispone de material chino y se quiere disponer de una version japonesa para indexar, catalogar o entrenar modelos posteriores.
- Atencion al cliente en comercio electronico hacia el mercado japones: se traducen mensajes cortos y plantillas de respuesta, siempre con una fase de revision humana dada la falta de robustez documentada.
- Generacion de subtitulos o descripciones cortas: el modelo esta entrenado sobre pares de frases y es adecuado para unidades cortas, con control de longitud por linea.
- Investigacion en traduccion automatica de bajos recursos: disponible como checkpoint de referencia para comparar contra modelos neuronales actuales en el par zho-jpn.
- Construccion de conjuntos paralelos automaticos para alimentar otros modelos: se puede aplicar en lote a corpus de chino para producir corpus sinteticos en japones con marca de baja confianza.

## Benchmarks y rendimiento

Resultados declarados por el autor en el model-index de la model card (no verificados por un tercero):

| Par de idiomas | Conjunto de test | BLEU | chr-F | Sentences | Words |
|---|---|---|---|---|---|
| zho-jpn | tatoeba-test-v2021-08-07 | 24.6 | 0.27790 | 2497 | 21956 |

No se han publicado mas resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Modelo de 209 millones de parametros; en inferencia en precision completa (fp32) ocupa aproximadamente 0,8 GB solo en pesos, mas memoria para el estado del decoder y los activaciones. El repo de 3.1 GB incluye varios formatos de pesos.
- Cabe con holgura en GPU de consumo (RTX 4090, RTX 3090, RTX 4080) incluso con batch grandes; tambien en GPUs de menor capacidad como RTX 3060 en modo FP32 o con cuantizacion si se convierte manualmente.
- En CPU es viable para throughput moderado, dado el tamano de 209 millones de parametros, aunque no se documentan valores concretos.
- Despliegue soportado: `transformers` (PyTorch y TensorFlow), y el formato `marian` original. Para servir a produccion, servicios de inferencia basados en `transformers` (por ejemplo, TGI con soporte de modelos seq2seq o un servidor propio). No hay una variante GGUF publicada por el autor.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

No se dispone de datos comparativos de otros modelos en la informacion proporcionada para este par zho-jpn. Los datos de las filas siguientes corresponden solo a este modelo; cualquier comparativa adicional requeriria datos de modelos como otros checkpoints de OPUS-MT, traductores de NVIDIA (NMT), M2M-100 o NLLB-200 para el mismo par. Datos no disponibles.

| Modelo | Parametros | Contexto | Licencia | Resultado publicado |
|---|---|---|---|---|
| Helsinki-NLP/opus-mt-tc-big-zh-ja | 209 M | No disponible | Apache 2.0 / CC-BY 4.0 | BLEU 24.6, chr-F 0.2779 (Tatoeba 2021-08-07) |
| Alternativas | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- La model card advierte de que el modelo se ha entrenado sobre datos publicos que pueden contener contenido perturbador, ofensivo y estereotipos historicos y actuales.
- Riesgo de alucinacion y errores de traduccion en frases largas o ambiguas; al ser un modelo NMT clasico no dispone de mecanismos de verificacion.
- Limitado a un par de idiomas y direccion (chino a japones). No traduce del japones al chino ni del castellano.
- No se documenta la longitud maxima de contexto aceptada, por lo que conviene partir frases largas y validar el comportamiento en produccion.
- La licencia es dual (Apache 2.0 o CC-BY 4.0). Las condiciones concretas de atribucion y de uso comercial deben verificarse segun la clausula escogida.
- En `transformers` 5 la pipeline `translation` recomendada previamente fue eliminada; la model card recomienda usar `MarianMTModel` directamente o instalar `transformers<5` si se quiere mantener la pipeline.
- Es recomendable una revision humana en entornos de produccion por la falta de validacion independiente de los resultados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Helsinki-NLP/opus-mt-tc-big-zh-ja
- Proyecto OPUS-MT: https://github.com/Helsinki-NLP/Opus-MT
- Marian NMT: https://marian-nmt.github.io/
- Repositorio OPUS-MT-train: https://github.com/Helsinki-NLP/OPUS-MT-train
- Tatoeba Translation Challenge: https://github.com/Helsinki-NLP/Tatoeba-Challenge
- README del par zho-jpn: https://github.com/Helsinki-NLP/Tatoeba-Challenge/tree/master/models/zho-jpn/README.md
- OPUS: https://opus.nlpl.eu/
- Documentacion de Marian en `transformers`: https://huggingface.co/docs/transformers/model_doc/marian
- Modelo original MarianNMT: https://object.pouta.csc.fi/Tatoeba-MT-models/zho-jpn/opusTCv20210807-sepvoc_transformer-big_2022-07-28.zip
- Traducciones del conjunto de test: https://object.pouta.csc.fi/Tatoeba-MT-models/zho-jpn/opusTCv20210807-sepvoc_transformer-big_2022-07-28.test.txt
- Puntuaciones del conjunto de test: https://object.pouta.csc.fi/Tatoeba-MT-models/zho-jpn/opusTCv20210807-sepvoc_transformer-big_2022-07-28.eval.txt
- Benchmark results: benchmark_results.txt
- Benchmark output: benchmark_translations.zip
- Paper OPUS-MT: https://doi.org/10.1007/s10579-023-09704-w
- Paper Tatoeba Translation Challenge: https://aclanthology.org/2020.wmt-1.139/
- Referencias sobre sesgos: https://aclanthology.org/2021.acl-long.330.pdf y https://dl.acm.org/doi/pdf/10.1145/3442188.3445922
