# CTranslate2HQ/translategemma-4b-it-ct2

## Resumen

TranslateGemma 4B (CTranslate2) es la conversion al formato CTranslate2 del modelo google/translategemma-4b-it, un modelo especializado en traduccion automatica derivado de la familia Gemma 3 de Google. Lo publica la organizacion CTranslate2HQ, que mantiene conversiones optimizadas de modelos populares para el runtime CTranslate2 de OpenNMT. Resuelve el problema de desplegar un traductor neuronal de calidad en entornos de produccion con baja latencia y requisitos de memoria reducidos, sin depender de frameworks de inferencia mas pesados.

La relevancia de esta ficha radica en que ofrece una via practica para ejecutar un modelo de traduccion multilingue de 4.000 millones de parametros cuantizado en bfloat16, con un pipeline de traduccion directo y una API sencilla (generate_batch). Solo se ha convertido el modelo de texto: los pesos de vision del Gemma 3 original no estan incluidos en esta conversion. El repositorio ocupa 15,6 GB y esta pensado para ser consumido mediante la libreria ctranslate2 junto con el tokenizer de transformers.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer derivado de Gemma 3 (base google/translategemma-4b-it) |
| Parametros totales | 4B (aproximado, segun nombre del modelo base) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | bfloat16 (unica cuantizacion publicada en este repo) |
| Idiomas soportados | multilingue |
| Licencia | gemma |
| Formato de pesos | CTranslate2 (modelo convertido con ct2-transformers-converter) |

## Arquitectura y entrenamiento

El modelo base google/translategemma-4b-it es un modelo de traduccion construido sobre la arquitectura Gemma 3 de Google, con 4.000 millones de parametros y capacidad multilingue. Esta conversion a CTranslate2 conserva unicamente los pesos del modelo de texto y descarta los pesos de vision del Gemma 3 original, por lo que la inferencia se limita a entrada y salida textual. La conversion se realizo con CTranslate2 4.9.4 y transformers 5.27.1, aplicando cuantizacion bfloat16 y copiando los ficheros auxiliares (tokenizer, chat template, generation config, preprocessor config, etc.).

No se dispone en la informacion proporcionada de detalles sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de RLHF o DPO en el modelo base. Tampoco se documentan innovaciones tecnicas especificas de la conversion mas alla de la propia optimizacion de CTranslate2 para inferencia.

## Capacidades

- Traduccion automatica multilingue de texto entre pares de idiomas, con codigos de idioma de origen y destino en el prompt (por ejemplo, en a uk).
- Generacion de texto condicionada por chat template, con soporte de mensajes con rol de usuario y contenido textual.
- Inferencia por lotes mediante generate_batch, con control de max_length, sampling_topk y exclusion del prompt en el resultado.
- Decodificacion codiciosa (greedy) recomendada en el ejemplo de uso (sampling_topk=1).
- No incluye capacidades de vision, audio ni tool calling en esta conversion.
- No se documenta soporte de agentes ni razonamiento multi-paso.

## Casos de uso

- Traduccion de documentacion tecnica en pipelines de localizacion: el modelo puede traducir cadenas de texto entre pares de idiomas usando los codigos source_lang_code y target_lang_code, integrándose en scripts de CI/CD que procesen ficheros de recursos.
- Atencion al cliente multilingue: se puede desplegar como servicio de traduccion en tiempo real de mensajes de usuario, aprovechando la API de generate_batch para procesar lotes de conversaciones.
- Traduccion de contenido web a gran escala: con cuantizacion bfloat16 y CTranslate2, el modelo cabe en GPUs de gama media y permite procesar volumenes elevados de texto con baja latencia.
- Generacion de subtitulos y transcripciones traducidas: el modelo traduce segmentos de texto cortos de forma consistente, adecuado para pipelines de post-procesado de audio transcrito.
- Traduccion de correos y comunicaciones internas: integrable en herramientas de productividad que traduzcan mensajes entre idiomas del equipo sin salir de la infraestructura propia.
- Evaluacion comparativa de traductores neuronales: al estar en formato CTranslate2, facilita benchmarks reproducibles frente a otros modelos de traduccion en el mismo runtime.

## Benchmarks y rendimiento

Evaluacion publicada en la model card sobre FLORES-200 devtest, par en-uk, primeras 400 frases, decodificacion greedy:

| Metrica | Valor |
|---|---|
| BLEU (en-uk) | 22.47 |
| chrF (en-uk) | 52.98 |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el repositorio ocupa 15,6 GB en bfloat16; se requiere al menos esa cantidad de memoria para cargar los pesos completos, mas overhead de runtime.
- GPU recomendadas: A100, H100 o GPUs con 24 GB o mas (RTX 4090, RTX A6000) para cargar el modelo completo en bfloat16.
- Cabe en consumer GPU de gama alta (RTX 4090 con 24 GB) en bfloat16; en GPUs con menos VRAM seria necesario recurrir a cuantizaciones adicionales no publicadas en este repo.
- Opciones de despliegue: CTranslate2 (libreria nativa), con posibilidad de servidores compatibles con CTranslate2; no se documenta soporte de vLLM, llama.cpp, Ollama ni TGI en la informacion disponible.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| CTranslate2HQ/translategemma-4b-it-ct2 | 4B | no disponible | BLEU 22.47 / chrF 52.98 (en-uk, FLORES-200) | gemma | Hugging Face, formato CTranslate2 |
| google/translategemma-4b-it | 4B | no disponible | no disponible en la informacion | gemma | Hugging Face, formato transformers |
| Otros traductores multilingues de tamano similar | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparativa se limita al modelo base original, ya que no se dispone de datos de rendimiento de alternativas en la informacion proporcionada.

## Limitaciones y advertencias

- Solo se incluyen los pesos de texto: no hay soporte de vision ni de entrada multimodal en esta conversion.
- La licencia gemma impone terminos de uso especificos que deben revisarse antes de un despliegue comercial; la model card remite a los terminos del modelo original.
- Riesgo de alucinacion inherente a modelos generativos: en traduccion puede producir omisiones o invenciones en textos largos o ambiguos.
- La evaluacion publicada se limita a un unico par de idiomas (en-uk) y a 400 frases, por lo que el rendimiento en otros pares no esta verificado.
- No se documenta la longitud de contexto soportada, lo que limita el diseno de pipelines con documentos extensos.
- El modelo esta cuantizado en bfloat16; no se ofrecen variantes int8 o int4 en este repositorio, lo que puede ser una limitacion en entornos con VRAM reducida.
- La fecha de creacion del repositorio (2026-12-04) y el numero reducido de descargas (57) indican un uso poco extendido y poca validacion comunitaria.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/CTranslate2HQ/translategemma-4b-it-ct2
- Modelo base: https://huggingface.co/google/translategemma-4b-it
- CTranslate2 (GitHub): https://github.com/OpenNMT/CTranslate2
