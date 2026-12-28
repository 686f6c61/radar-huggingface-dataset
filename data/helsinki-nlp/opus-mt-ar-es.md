# Helsinki-NLP/opus-mt-ar-es

## Resumen
opus-mt-ar-es es un modelo de traducción automática neuronal del proyecto OPUS-MT, desarrollado por el grupo de investigación Helsinki-NLP (Universidad de Helsinki). Convierte texto en árabe a español mediante una arquitectura transformer encoder-decoder entrenada con el marco Marian NMT, siguiendo el paradigma de la familia OPUS-MT de modelos especializados por par de idiomas.

El modelo resuelve la tarea de traducción directa árabe-español sin necesidad de pasar por el inglés, lo que reduce la pérdida de información en la cadena de traducción. Es relevante por su licencia Apache 2.0, su despliegue ligero con la librería transformers y su uso en entornos con requisitos de soberanía del dato, ya que puede ejecutarse en local sin depender de APIs externas.

No se dispone de datos sobre el número exacto de parámetros ni sobre la longitud de contexto máxima; el repositorio ocupa 1,2 GB y el entrenamiento original data de julio de 2020.

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (Marian NMT) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en precisión completa en formato PyTorch/TensorFlow) |
| Idiomas soportados | árabe (ar, con variantes apc, arq, arz) y español (es) |
| Licencia | Apache 2.0 |
| Formato de pesos | PyTorch y TensorFlow (librería transformers); pesos originales en zip |

## Arquitectura y entrenamiento
El modelo emplea una arquitectura transformer encoder-decoder estándar del marco Marian NMT, con preprocesamiento basado en normalización de texto y tokenización SentencePiece con vocabularios de 32.000 tokens tanto en origen como en destino (spm32k, spm32k). El par de idiomas es unidireccional: árabe como lengua fuente y español como lengua destino, sin multilingüismo en ninguno de los dos lados.

El entrenamiento se realizó en el marco del desafío Tatoeba-Challenge, con fecha de entrenamiento 2020-07-03. No se especifica en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO, algo esperable en un modelo de traducción especializado. Tampoco se documentan innovaciones técnicas adicionales como decodificación especulativa o atención lineal.

## Capacidades
- Traducción de texto árabe a español, incluyendo variantes dialectales árabes (apc, arq, arz) según los constituyentes declarados en la model card.
- Generación de texto seq2seq mediante la tarea text2text-generation de transformers.
- Procesamiento de frases y documentos cortos con normalización y tokenización SentencePiece integradas.
- No dispone de soporte documentado de tool calling, function calling, agentes ni razonamiento multi-paso.
- No dispone de capacidades de visión, audio ni modo de razonamiento explícito (etiquetas think).
- Capacidad multilingüe limitada exclusivamente al par árabe-español.

## Casos de uso
- Traducción de documentación técnica: el modelo puede traducir manuales y fichas técnicas del árabe al español en pipelines batch, aprovechando su licencia Apache 2.0 para uso comercial y su despliegue local.
- Localización de contenido web: integración en un pipeline de CMS para traducir artículos o reseñas en árabe a español antes de la publicación, con revisión humana posterior.
- Atención al cliente en sectores con clientela arabófona: traducción de mensajes entrantes en árabe a español para que un agente hispanohablante los procese, manteniendo la soberanía del dato al ejecutarse en infraestructura propia.
- Traducción de reseñas y opiniones: análisis de sentimiento sobre reseñas árabes traducidas al español mediante el modelo, con un paso posterior de clasificación.
- Investigación en traducción automática: uso como línea base en experimentos académicos sobre pares de idiomas de bajos recursos, con métricas reproducibles (BLEU 46,0 y chrF 0,641 en Tatoeba-test).
- Sub titulación y traducción de medios: generación de subtítulos en español a partir de transcripciones en árabe, con post-edición humana para corregir alucinaciones.
- Digitalización de archivos históricos: traducción de documentos árabes escaneados y transcritos previamente (OCR) al español para su consulta en archivos y bibliotecas.

## Benchmarks y rendimiento
| Testset | BLEU | chr-F |
|---|---|---|
| Tatoeba-test.ara.spa | 46,0 | 0,641 |

Datos adicionales de la evaluación publicada: penalización por brevedad de 0,962 y longitud de referencia de 9.708 tokens. No se han publicado en la información disponible resultados comparativos con otros modelos en este par de idiomas.

## Requisitos de hardware
- VRAM estimada: no disponible el número de parámetros, pero el repositorio de 1,2 GB (pesos en PyTorch y TensorFlow) sugiere que el modelo cabe holgadamente en GPUs de consumo con 4-8 GB de VRAM en precisión completa.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4090) es suficiente; también puede ejecutarse en CPU para cargas batch.
- Cabe en GPU consumer: sí, previsiblemente en GPUs con 4 GB o más de VRAM.
- Opciones de despliegue: transformers (PyTorch/TensorFlow) como vía principal; también es compatible con endpoints de Hugging Face y con servidores de inferencia que soporten modelos seq2seq de transformers. No hay confirmación de soporte en llama.cpp, Ollama o vLLM en la información disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares
| Modelo | Parámetros | Contexto | Rendimiento ar-es | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Helsinki-NLP/opus-mt-ar-es | no disponible | no disponible | BLEU 46,0 / chrF 0,641 (Tatoeba) | Apache 2.0 | Hugging Face |
| Helsinki-NLP/opus-mt-ar-en | no disponible | no disponible | no disponible | Apache 2.0 | Hugging Face (requiere pivotar por inglés) |
| Helsinki-NLP/opus-mt-es-ar | no disponible | no disponible | no disponible | Apache 2.0 | Hugging Face (dirección inversa) |
| NLLB-200 (Meta) | 600M-54B según variante | 512 tokens | no disponible en la información | CC-BY-NC 4.0 (no comercial en gran parte de variantes) | Hugging Face |

La ventaja principal de opus-mt-ar-es frente a un pipeline con pivote por inglés es la traducción directa, que evita la doble traducción y sus errores acumulados. Frente a NLLB-200, la licencia Apache 2.0 permite uso comercial sin restricciones adicionales.

## Limitaciones y advertencias
- El modelo fue entrenado en 2020 y no ha recibido actualizaciones documentadas desde entonces; puede presentar un rendimiento inferior en vocabulario y expresiones contemporáneas.
- Riesgo de alucinación en textos largos o ambiguos, habitual en modelos de traducción neuronal; se recomienda post-edición humana en contextos críticos.
- La longitud de contexto no está documentada; es previsible que el modelo tenga límites reducidos (típicos de modelos Marian, del orden de cientos de tokens), por lo que textos largos deben segmentarse.
- La model card declara constituyentes árabes como apc y arq, lo que implica que el modelo puede haber sido entrenado con datos de dialectos además del árabe estándar moderno; el rendimiento en cada variante no está desglosado.
- La evaluación se limita al conjunto Tatoeba-test, de dominio general y tamaño reducido (9.708 tokens de referencia), por lo que las métricas no garantizan el rendimiento en dominios especializados (legal, médico, técnico).
- No se documentan sesgos conocidos; no obstante, al ser un modelo entrenado con datos de OPUS, puede heredar sesgos de género y culturales de las corpus de origen.
- Licencia Apache 2.0: permite uso comercial, modificación y redistribución con atribución, sin restricciones de uso adicionales.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/Helsinki-NLP/opus-mt-ar-es
- README del par ara-spa en Tatoeba-Challenge: https://github.com/Helsinki-NLP/Tatoeba-Challenge/tree/master/models/ara-spa/README.md
- Pesos originales: https://object.pouta.csc.fi/Tatoeba-MT-models/ara-spa/opus-2020-07-03.zip
- Test set: https://object.pouta.csc.fi/Tatoeba-MT-models/ara-spa/opus-2020-07-03.test.txt
- Puntuaciones de evaluación: https://object.pouta.csc.fi/Tatoeba-MT-models/ara-spa/opus-2020-07-03.eval.txt
- Artículo de referencia: https://doi.org/10.1007/s10579-023-09704-w
- Repositorio Tatoeba-Challenge: https://github.com/Helsinki-NLP/Tatoeba-Challenge
