# Helsinki-NLP/opus-mt-tc-base-gmw-gmw

## Resumen

`opus-mt-tc-base-gmw-gmw` es un modelo de traducción automática neuronal desarrollado por el grupo Language Technology de la Universidad de Helsinki (Helsinki-NLP), dentro de la colección OPUS-MT tc (transformer-based translation con cobertura multilingüe). El modelo está especializado en el subgrupo lingüístico gmw (germánico occidental) y traduce directamente entre los idiomas de esa familia: afrikáans, alemán, inglés, frisón, neerlandés, luxemburgués, bajo sajón, yiddish y variedades dialectales como el gos (Goan Konkani romanizado), hrx (Hunsrik) o pdc (alemán de Pensilvania), entre otras lenguas del grupo.

Con 62.325.372 parámetros (aproximadamente 62,3 M), se trata de un modelo ligero de tipo encoder-decoder pensado para despliegue económico en pipelines de traducción de producción, servicios web y entornos con recursos limitados. Su relevancia actual radica en que cubre pares de lenguas de bajos recursos que modelos generalistas de gran tamaño suelen tratar de forma deficiente, y lo hace con una huella de memoria muy reducida y una licencia permisiva.

El repositorio ocupa 1,0 GB e incluye pesos en formato safetensors, PyTorch y TensorFlow, es compatible con la librería `transformers` y con endpoints de inferencia de Hugging Face.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (Marian) |
| Parametros totales | 62.325.372 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | no disponible en la informacion proporcionada (pesos fp32/fp16 según formato) |
| Idiomas soportados | af, de, en, fy, gmw, gos, hrx, lb, nds, nl, pdc, yi |
| Licencia | apache-2.0 (model card declara además cc-by-4.0) |
| Formato de pesos | safetensors, PyTorch y TensorFlow |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura Marian, un transformer encoder-decoder estándar con atención completa, entrenado específicamente para traducción automática multilingüe. Su tamaño de 62,3 millones de parámetros lo sitúa en la categoría "base" de la familia OPUS-MT tc, diseñada para servir como modelo generalista de traducción con cobertura de múltiples pares de lenguas mediante un solo conjunto de pesos en lugar de un modelo por par.

No se dispone de información sobre el número exacto de tokens de entrenamiento, la composición detallada del dataset ni si se aplicó RLHF o DPO; la model card disponible no detalla el procedimiento de entrenamiento. Por el contexto del proyecto OPUS-MT, este tipo de modelos se entrenan con corpus paralelos recopilados por el proyecto OPUS y datos adicionales, pero esos detalles no figuran en la información proporcionada.

## Capacidades

- Traducción automática entre las lenguas germánicas occidentales del grupo gmw: af, de, en, fy, gos, hrx, lb, nds, nl, pdc, yi y la categoría genérica gmw.
- Traducción multilingüe directa en ambos sentidos entre los pares cubiertos (por ejemplo afr-deu, afr-eng, eng-nld, deu-nld).
- Generación de texto de tipo text2text, orientada exclusivamente a la tarea de traducción.
- Soporte de la librería `transformers` con pipeline `translation`.
- Compatibilidad con endpoints de inferencia de Hugging Face (`endpoints_compatible`).
- No se documentan capacidades de tool calling, function calling, agentes, razonamiento multi-paso, visión, audio ni modos de pensamiento.

## Casos de uso

- Traducción de contenidos web y documentación técnica entre neerlandés, alemán, inglés y afrikáans: el modelo permite mantener versiones multilingües de una base de conocimiento sin depender de un proveedor externo y con una huella de memoria inferior a 1 GB.
- Localización de aplicaciones para la región neerlandófona y germánica: al cubrir de forma conjunta nl, de, af, fy y lb, un mismo modelo puede gestionar toda la cadena de localización de varios mercados europeos.
- Traducción de comentarios y reseñas de usuarios en plataformas sociales: el bajo coste de inferencia permite procesar grandes volúmenes de texto corto en streaming.
- Preprocesamiento multilingüe para sistemas de búsqueda o clasificación: normalizar documentos en distintas lenguas germánicas a una lengua pivote (inglés o alemán) antes de indexarlos.
- Atención al cliente en mercados con comunidades lingüísticas minoritarias: permite traducir consultas en frisón, bajo sajón o yiddish hacia alemán o inglés para que un operador humano o un sistema posterior las procese.
- Traducción de subtítulos y contenido audiovisual: los benchmarks en Multi30k (descripciones de imágenes) indican un comportamiento razonable en texto corto y conversacional.
- Investigación en traducción automática de bajos recursos: sirve como línea base reproducible para estudiar transferencia entre lenguas germánicas con un modelo pequeño y con licencia permisiva.

## Benchmarks y rendimiento

Resultados declarados por el autor en la model card (dataset Flores-101 devtest y otros corpus):

| Tarea | Dataset | Metrica | Valor |
|---|---|---|---|
| afr-deu | flores101-devtest | BLEU | 21,6 |
| afr-eng | flores101-devtest | BLEU | 46,8 |
| deu-afr | flores101-devtest | BLEU | 21,4 |
| deu-eng | flores101-devtest | BLEU | 33,8 |
| eng-afr | flores101-devtest | BLEU | 33,8 |
| eng-deu | flores101-devtest | BLEU | 29,1 |
| eng-nld | flores101-devtest | BLEU | 21,0 |
| nld-eng | flores101-devtest | BLEU | 25,6 |
| deu-eng | multi30k_test_2016_flickr | BLEU | 32,2 |
| eng-deu | multi30k_test_2016_flickr | BLEU | 28,8 |
| deu-eng | multi30k_test_2017_flickr | BLEU | 32,7 |
| eng-deu | multi30k_test_2017_flickr | BLEU | 27,6 |
| deu-eng | multi30k_test_2017_mscoco | BLEU | 25,5 |
| eng-deu | multi30k_test_2017_mscoco | BLEU | 22,0 |
| deu-eng | multi30k_test_2018_flickr | BLEU | 30,0 |
| eng-deu | multi30k_test_2018_flickr | BLEU | 25,3 |
| deu-eng | news-test2008 | BLEU | 23,8 |
| afr-deu | tatoeba-test-v2021-08-07 | BLEU | 48,1 |
| afr-eng | tatoeba-test-v2021-08-07 | BLEU | 58,8 |
| afr-nld | tatoeba-test-v2021-08-07 | BLEU | 54,5 |
| deu-afr | tatoeba-test-v2021-08-07 | BLEU | 52,4 |
| deu-eng | tatoeba-test-v2021-08-07 | BLEU | 42,1 |
| deu-nld | tatoeba-test-v2021-08-07 | BLEU | 48,7 |

No se han publicado en la información disponible resultados comparativos con otros modelos de la misma categoría.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: en torno a 250 MB de pesos (62,3 M × 4 bytes) más overhead de activaciones, del orden de 1-2 GB en el peor caso.
- VRAM estimada en fp16: unos 125 MB de pesos; cabe cómodamente en cualquier GPU con 2 GB o más.
- Cabe en GPU de consumo: sí, en modelos como GTX 1050 Ti, GTX 1650, RTX 3050, RTX 3060, RTX 4070 o superiores; también funciona en CPU.
- GPU recomendadas para mayor throughput: T4, L4, A10G, A100 o H100 para servir lotes grandes.
- Opciones de despliegue: `transformers` con pipeline `translation`, servidores compatibles con Marian/transformers (por ejemplo, servicios de inferencia de Hugging Face), conversión a ONNX para optimización, y motor Marian propio. `vLLM`, `llama.cpp` y `Ollama` no son formatos habituales para este tipo de modelo.
- Latencia y throughput: no disponibles en la información proporcionada; por el tamaño reducido, se espera una latencia baja en CPU y muy alta en GPU, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Helsinki-NLP/opus-mt-tc-base-gmw-gmw | 62,3 M | no disponible | Traducción multilingüe bajo gmw | apache-2.0 | Hugging Face |
| Modelos OPUS-MT por par (p. ej. deu-eng) | aprox. 74 M | no disponible | Traducción monolingüe por par | apache-2.0 | Hugging Face |
| NLLB-200 / M2M-100 (familias multilingües grandes) | cientos de millones a billones | no disponible | Traducción masivamente multilingüe | distintas (habitualmente CC-BY-NC en NLLB) | Hugging Face |

No se dispone en la información proporcionada de datos detallados de contexto o rendimiento de los modelos comparables, por lo que la comparación se limita a la categoría y la licencia. Alternativas más grandes como NLLB-200 cubren más lenguas con mayor rendimiento general, pero a costa de mucho mayor tamaño y, en algunos casos, licencias restrictivas para uso comercial.

## Limitaciones y advertencias

- Sesgos conocidos: al entrenarse con corpus paralelos de OPUS, puede heredar sesgos de dominios como noticias, legislación y textos religiosos, con menor cobertura en géneros informales.
- Riesgo de alucinación: como todo modelo de traducción neuronal, puede producir traducciones fluentes pero incorrectas, omitir contenido o inventar detalles en textos largos o ambiguos.
- Limitaciones de contexto: no se especifica longitud máxima de secuencia; es habitual que los modelos Marian procesen secuencias de hasta unas pocas centenas de tokens por segmento, por lo que conviene dividir textos largos.
- Idiomas cubiertos: el modelo está restringido al subgrupo germánico occidental; no traduce desde ni hacia español u otras familias.
- Licencia: la model card declara apache-2.0 y cc-by-4.0; conviene revisar la compatibilidad de ambas declaraciones antes de uso comercial, especialmente en la redistribución de pesos.
- No dispone de mecanismos de moderación de contenido ni de verificación de calidad; en producción es recomendable validar las traducciones con métricas automáticas o revisores humanos.
- Al ser un modelo de 62 M de parámetros, su calidad en frases largas y dominios especializados es inferior a la de modelos multilingües de gran tamaño; el BLEU en Flores-101 se sitúa en torno a 21-47 según la dirección.

## Enlaces

- Hugging Face: https://huggingface.co/Helsinki-NLP/opus-mt-tc-base-gmw-gmw
- Proyecto OPUS-MT (repositorio del grupo Helsinki-NLP): no disponible en la información proporcionada
- Paper de OPUS-MT / Marian: no disponible en la información proporcionada
