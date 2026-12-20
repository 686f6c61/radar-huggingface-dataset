# CTranslate2HQ/madlad400-10b-mt-ct2

## Resumen

MADLAD-400 10B MT (CTranslate2) es la conversión al formato de CTranslate2 del modelo de traducción automática multilingüe google/madlad400-10b-mt, desarrollado originalmente por Google. Se trata de un modelo T5 de 10.000 millones de parámetros entrenado para traducción entre cientos de idiomas, y esta versión lo empaqueta en el formato optimizado de CTranslate2 con cuantización bfloat16 para su despliegue en producción con menor consumo de memoria y mayor rendimiento en inferencia.

El modelo base pertenece a la familia MADLAD-400, una colección de modelos de traducción y modelado de lenguaje multilingüe entrenada sobre un corpus masivo de datos web filtrados. Su relevancia radica en que cubre un número muy amplio de idiomas, incluidos muchos de bajos recursos, y su licencia Apache 2.0 permite uso comercial sin restricciones significativas. Esta conversión concreta está pensada para equipos que quieran servir traducción multilingüe con CTranslate2 en lugar de PyTorch, reduciendo requisitos de memoria y latencia.

La ficha se basa en la información disponible en Hugging Face; aquellos datos no publicados en la model card o en los metadatos se indican como "no disponible".

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder tipo T5 (familia MADLAD-400) |
| Parametros totales | 10.000 millones (10B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | bfloat16 (conversion CTranslate2); otras cuantizaciones de CTranslate2 (int8, int8_float16, int16) no confirmadas en la model card |
| Idiomas soportados | Multilingue (el modelo base MADLAD-400 cubre cientos de idiomas; la model card no enumera el listado completo) |
| Licencia | Apache 2.0 |
| Formato de pesos | CTranslate2 (directorio de modelo CTranslate2); el modelo base original usa safetensors |

## Arquitectura y entrenamiento

El modelo base google/madlad400-10b-mt es un T5 de tipo encoder-decoder con 10.000 millones de parámetros, entrenado por Google dentro de la familia MADLAD-400 para tareas de traducción automática multilingüe. La model card de esta conversión no detalla el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO; esos datos corresponden a la documentación del modelo base original y no están disponibles en la información proporcionada.

La conversión a CTranslate2 se realizó con `ct2-transformers-converter` usando cuantización bfloat16, con CTranslate2 4.9.4 y transformers 5.27.1, copiando los ficheros de tokenizador y configuración necesarios (`added_tokens.json`, `generation_config.json`, `special_tokens_map.json`, `spiece.model`, `tokenizer.json`, `tokenizer_config.json`). El uso se realiza mediante la API `ctranslate2.Translator` con decodificación por haz (beam search) y prefijo de idioma destino en el texto de entrada, por ejemplo `<2uk>` para ucraniano.

## Capacidades

- Traducción automática multilingüe entre un amplio conjunto de idiomas, con el idioma destino especificado mediante un token de prefijo (por ejemplo `<2uk>`).
- Generación de texto condicionada a la tarea de traducción (encoder-decoder T5).
- Decodificación por haz configurable (`beam_size`) y control de longitud máxima (`max_decoding_length`).
- Inferencia optimizada mediante CTranslate2 con cuantización bfloat16.
- No se documentan en la información disponible capacidades de tool calling, agentes, visión, audio ni modo de razonamiento extendido.

## Casos de uso

- Traducción de documentación técnica y contenidos web a múltiples idiomas: el modelo puede recibir texto con el prefijo del idioma destino y devolver la traducción, integrándose en pipelines de publicación multilingüe.
- Localización de productos y sitios web: al cubrir cientos de idiomas, permite generar versiones localizadas de textos de interfaz y marketing en una sola pasada sin depender de un proveedor externo.
- Traducción en tiempo real de mensajes de atención al cliente: la conversión CTranslate2 reduce la latencia y el consumo de memoria, lo que facilita el despliegue en servidores con GPU moderadas.
- Procesamiento por lotes de corpus multilingües para investigación: la API `translate_batch` permite traducir grandes volúmenes de frases de forma eficiente en CPU o GPU.
- Traducción de contenido de usuarios en plataformas sociales o foros: el modelo base está entrenado sobre datos web masivos, lo que lo hace adecuado para texto informal y de dominio general.
- Generación de subtítulos y transcripciones traducidas: combinado con un sistema de reconocimiento de voz, puede traducir segmentos de texto hacia el idioma objetivo con el prefijo correspondiente.
- Evaluación comparativa de sistemas de traducción: al ser una conversión reproducible con parámetros de conversión documentados, sirve como referencia en experimentos de traducción automática.

## Benchmarks y rendimiento

La model card reporta una única evaluación:

| Benchmark | Configuracion | Resultado |
|---|---|---|
| FLORES-200 devtest, en-uk | Primeras 400 frases, greedy decoding, CPU (auto) | BLEU 28.6, chrF 56.75 |

No se han publicado en la información disponible resultados adicionales de benchmarks (MMLU, HumanEval, GSM8K u otros) ni comparativas con modelos similares.

## Requisitos de hardware

- VRAM estimada para inferencia: el repositorio ocupa 21,4 GB en bfloat16; en GPU se requiere aproximadamente esa cantidad de VRAM más overhead, por lo que se recomienda al menos 24 GB para cargar el modelo completo en bfloat16.
- GPU recomendadas: A100 40/80 GB, H100, L40S o GPUs con 24 GB o más (RTX 3090, RTX 4090) para bfloat16; con cuantizaciones int8 de CTranslate2 (no confirmadas en la model card) podría reducirse el requisito.
- Cabe en GPU de consumo: sí, en RTX 3090/4090 con 24 GB en bfloat16, aunque con margen ajustado; en GPUs de 16 GB sería necesario recurrir a cuantización int8.
- Opciones de despliegue: CTranslate2 (`ctranslate2.Translator`), con soporte de CPU y GPU; también puede integrarse en servidores compatibles con CTranslate2. No se documenta soporte directo en vLLM, llama.cpp, Ollama o TGI para este formato.
- Latencia y throughput estimados: no disponible; la model card solo indica que la evaluación se realizó en CPU con decodificación greedy sobre 400 frases.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MADLAD-400 10B MT (CTranslate2) | 10B | no disponible | BLEU 28.6 / chrF 56.75 en FLORES-200 en-uk (400 frases) | Apache 2.0 | Hugging Face (CTranslate2) |
| google/madlad400-10b-mt (original) | 10B | no disponible | no disponible en esta ficha | Apache 2.0 | Hugging Face (transformers) |
| NLLB-200 (Meta) | 600M a 54B | no disponible | no disponible en esta ficha | CC-BY-NC 4.0 (uso no comercial) | Hugging Face |
| M2M-100 (Meta) | 418M a 12B | no disponible | no disponible en esta ficha | MIT | Hugging Face |

La comparativa se limita a datos estructurales; no se dispone de resultados de benchmarks de los modelos alternativos en la información proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan en la información disponible; al entrenarse sobre datos web, es esperable que herede sesgos presentes en el corpus original.
- Riesgo de alucinación: en tareas de traducción, el modelo puede producir traducciones fluidas pero incorrectas en idiomas de bajos recursos o dominios especializados; no se han publicado tasas de error específicas.
- Limitaciones de contexto o idioma: la longitud máxima de contexto no está documentada; el listado completo de idiomas soportados no aparece en la model card de esta conversión.
- Restricciones de licencia: Apache 2.0 permite uso comercial, modificación y redistribución con atribución y aviso de licencia; las condiciones del modelo base original aplican a esta conversión.
- Caveats para producción: esta conversión solo ha sido evaluada en un par de idiomas (en-uk) y con 400 frases; no hay datos de rendimiento en otros pares ni de throughput en GPU. La cuantización bfloat16 requiere hardware con soporte bfloat16 para aprovecharse plenamente.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica que es una conversión reciente y poco validada por la comunidad.

## Enlaces

- Hugging Face (conversión CTranslate2): https://huggingface.co/CTranslate2HQ/madlad400-10b-mt-ct2
- Modelo base original: https://huggingface.co/google/madlad400-10b-mt
- Repositorio CTranslate2: https://github.com/OpenNMT/CTranslate2
