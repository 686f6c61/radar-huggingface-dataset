# CTranslate2HQ/translategemma-12b-it-ct2

## Resumen

TranslateGemma 12B IT CT2 es la conversion a CTranslate2 del modelo de traduccion automatica google/translategemma-12b-it, publicada por la organizacion CTranslate2HQ. Se trata de un modelo especializado en traduccion multilingue derivado de la familia Gemma 3, con 12.000 millones de parametros, y esta pensado para ser desplegado con el motor de inferencia CTranslate2 en lugar de con frameworks de tipo PyTorch.

La relevancia de esta publicacion radica en que ofrece una version optimizada para produccion de un modelo de traduccion neuronal de gran tamano: CTranslate2 aplica optimizaciones de bajo nivel (fusion de operaciones, cuantizacion, gestion eficiente de memoria) que reducen la latencia y el consumo de VRAM respecto a la inferencia estandar. La conversion se ha realizado en precision bfloat16 y solo incluye los pesos del modelo de texto, excluyendo los pesos de vision del modelo base.

El modelo resuelve el problema de la traduccion automatica de alta calidad entre multiples idiomas mediante un unico modelo generativo, evitando la necesidad de mantener pares de modelos por direccion de traduccion. El repositorio ocupa 47,1 GB y cuenta con 62 descargas en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer generativo basado en Gemma 3 (no se detalla la variante exacta en la informacion disponible) |
| Parametros totales | 12.000 millones (segun el nombre del modelo) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | bfloat16 (unica cuantizacion publicada en este repositorio) |
| Idiomas soportados | multilingue (sin listado explicito de idiomas) |
| Licencia | Gemma |
| Formato de pesos | CTranslate2 (modelo convertido con ct2-transformers-converter) |
| Libreria | ctranslate2 |
| Tarea (pipeline) | translation |
| Tamano del repositorio | 47,1 GB |
| Modelo base | google/translategemma-12b-it |

## Arquitectura y entrenamiento

La arquitectura corresponde al modelo base google/translategemma-12b-it, un transformer generativo de la familia Gemma 3 con 12.000 millones de parametros. La model card de esta conversion no aporta detalles sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de RLHF o DPO; toda esa informacion remite a la model card del modelo original.

La innovacion tecnica de esta publicacion es la conversion a CTranslate2, realizada con ct2-transformers-converter en version 4.9.4 junto con transformers 5.27.1. La conversion emplea cuantizacion bfloat16 y copia los ficheros auxiliares necesarios (added_tokens.json, chat_template.jinja, generation_config.json, preprocessor_config.json, processor_config.json, special_tokens_map.json, tokenizer.json, tokenizer.model y tokenizer_config.json). Un detalle importante es que solo se convierten los pesos del modelo de texto: los pesos de vision del modelo base no estan incluidos en esta conversion.

## Capacidades

- Traduccion automatica multilingue: el modelo recibe un texto con codigos de idioma de origen y destino (source_lang_code y target_lang_code) y genera la traduccion.
- Generacion de texto autoregresiva con decodificacion greedy (sampling_topk=1 en el ejemplo de uso).
- Soporte de plantilla de chat mediante apply_chat_template del tokenizer, con mensajes estructurados que incluyen el contenido de texto y los codigos de idioma.
- Procesamiento por lotes (generate_batch) para traducir multiples segmentos en paralelo.
- Capacidad multilingue declarada en los metadatos, aunque sin listado explicito de idiomas soportados.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso, vision ni audio en la informacion disponible; la vision del modelo base queda excluida de esta conversion.

## Casos de uso

- Traduccion de documentacion tecnica: el modelo puede traducir articulos, manuales y guias entre idiomas usando los codigos de origen y destino en la plantilla de chat, con procesamiento por lotes para grandes volumenes de texto.
- Localizacion de interfaces y cadenas de software: integrado en un pipeline que envia cada cadena con su codigo de idioma destino, aprovechando la inferencia optimizada de CTranslate2 para reducir la latencia en entornos de servidor.
- Traduccion de atencion al cliente en tiempo real: el modelo puede traducir mensajes entrantes y salientes en conversaciones multilingues, con el motor CTranslate2 desplegado en GPU para mantener tiempos de respuesta bajos.
- Traduccion de contenidos editoriales y articulos web: el soporte multilingue permite cubrir varias direcciones de traduccion con un unico modelo, simplificando la infraestructura frente a soluciones por par de idiomas.
- Generacion de subtitulos y transcripciones traducidas: los segmentos de texto pueden enviarse en lotes con generate_batch para traducir transcripciones completas de forma eficiente.
- Evaluacion comparativa de traduccion automatica: el modelo sirve como referencia de alta calidad en experimentos con FLORES-200 u otros corpus, gracias a la reproducibilidad de la decodificacion greedy y a la disponibilidad de metricas publicadas (BLEU y chrF).

## Benchmarks y rendimiento

La model card de la conversion reporta una evaluacion sobre FLORES-200 devtest, direccion en-uk, primeras 400 frases, con decodificacion greedy:

| Benchmark | Metrica | Valor |
|---|---|---|
| FLORES-200 devtest (en-uk, 400 frases, greedy) | BLEU | 23,69 |
| FLORES-200 devtest (en-uk, 400 frases, greedy) | chrF | 55,31 |

No se han publicado otros resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: con 12.000 millones de parametros en bfloat16, el peso de los pesos ronda los 24 GB, por lo que se necesitan aproximadamente 24-28 GB de VRAM para cargar el modelo completo con margen para el contexto y los estados intermedios.
- GPU recomendadas: A100 (40 GB o 80 GB), H100, L40S o A6000 (48 GB). En GPUs de 24 GB el modelo completo en bfloat16 no cabe con holgura.
- GPU de consumo: no cabe en RTX 4090 (24 GB) en bfloat16 con margen suficiente; seria necesario recurrir a cuantizaciones adicionales no publicadas en este repositorio.
- Opciones de despliegue: CTranslate2 (libreria nativa del repositorio), con soporte de device="auto" y compute_type="auto"; tambien puede integrarse mediante la API Python de ctranslate2 o el servidor de CTranslate2. No se documentan otros formatos (GGUF, vLLM, TGI) en la informacion disponible.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| TranslateGemma 12B IT CT2 (este modelo) | 12.000 millones | no disponible | Gemma | CTranslate2 (bfloat16) | Hugging Face, 62 descargas |
| google/translategemma-12b-it | 12.000 millones | no disponible | Gemma | Transformers (incluye vision) | Hugging Face (modelo base) |
| Otros modelos de traduccion de la familia Gemma 3 | no disponible | no disponible | Gemma | no disponible | no disponible |

No se dispone de datos de benchmarks comparativos con modelos alternativos en la informacion proporcionada.

## Limitaciones y advertencias

- Esta conversion no incluye los pesos de vision del modelo base; cualquier caso de uso que requiera entrada de imagenes no es posible con este repositorio.
- Solo se publica cuantizacion bfloat16, lo que limita el despliegue en GPUs de consumo con menos de 24 GB de VRAM.
- La licencia Gemma impone condiciones de uso comercial que deben revisarse en los terminos oficiales de Google antes de desplegar en produccion.
- No se documentan sesgos conocidos, riesgo de alucinacion ni limitaciones de idioma especificas en la informacion disponible; se remite a la model card del modelo base.
- La evaluacion publicada se limita a 400 frases en la direccion en-uk, por lo que el rendimiento en otros pares de idiomas no esta verificado en esta ficha.
- El modelo tiene 62 descargas y 0 likes, lo que indica una adopcion muy limitada y poca validacion comunitaria hasta la fecha.
- La fecha de creacion del repositorio (2026-12-04) y la ultima actualizacion (2026-12-17) son las unicas referencias temporales disponibles.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/CTranslate2HQ/translategemma-12b-it-ct2
- Modelo base: https://huggingface.co/google/translategemma-12b-it
- Repositorio CTranslate2: https://github.com/OpenNMT/CTranslate2
