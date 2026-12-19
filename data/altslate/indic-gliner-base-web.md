# altslate/indic-gliner-base-web

## Resumen

`altslate/indic-gliner-base-web` es la distribucion en ONNX de `altslate/indic-gliner-base`, un modelo de extraccion de entidades nombradas (NER) zero-shot basado en la arquitectura GLiNER y orientado a 11 idiomas indicos, Hinglish e ingles. Lo publica el usuario altslate y esta pensado para ejecutarse en JavaScript, tanto en navegador (via `onnxruntime-web` con WebGPU o WebAssembly) como en Node (`onnxruntime-node`), sin necesidad de Python.

El repositorio incluye dos variantes ONNX del modelo (`model_q8_emb4.onnx` de 290 MB y `model_fp16.onnx` de 638 MB) y `gliner.js`, un port a JavaScript de la inferencia de gliner 0.2.30 adaptado al modelo (splitter de palabras indicas, construccion de entradas y decodificacion de spans). Su relevancia radica en que permite NER zero-shot multilingue con etiquetas arbitrarias definidas en tiempo de inferencia, directamente en el cliente, sin servidor.

El modelo base subyacente es `jhu-clsp/mmBERT-base` (MIT) y la licencia del conjunto es Apache-2.0. El pipeline declarado en Hugging Face es `token-classification`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | GLiNER sobre encoder transformer (base model `jhu-clsp/mmBERT-base`) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (la model card menciona pruebas con textos de mas de 384 palabras) |
| Tipos de cuantizacion | fp16 (`model_fp16.onnx`, 638 MB); weight-only q8 con embeddings de palabra en 4 bits (`model_q8_emb4.onnx`, 290 MB, bloques de 32 y 16 respectivamente, activaciones fp32) |
| Idiomas soportados | hi, bn, ta, te, kn, ml, mr, gu, pa, or, as, ur, en (mas Hinglish) |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (dos ficheros: `model_q8_emb4.onnx` y `model_fp16.onnx`), mas `tokenizer.json`, `tokenizer_config.json` y `gliner.js` |

## Arquitectura y entrenamiento

El modelo sigue el esquema GLiNER: un encoder transformer (en este caso mmBERT-base) que recibe el texto junto con las etiquetas de entidad deseadas como prompts, y produce puntuaciones por span para decidir que fragmentos del texto corresponden a cada etiqueta. Esto permite NER zero-shot: las categorias no estan fijadas en el entrenamiento y se proporcionan en inferencia (por ejemplo `["person name", "city"]`).

La distribucion `-web` no reentrena el modelo: parte del ONNX fp32 derivado de `altslate/indic-gliner-base` y aplica cuantizacion weight-only con el cuantizador `MatMulNBits` de onnxruntime (bloque 32 para los pesos generales, bloque 16 para la tabla de embeddings de palabra en 4 bits), reescribiendo despues la busqueda de embeddings con operadores ONNX estandar sin alterar las puntuaciones. La model card indica que una cuantizacion mas agresiva (todo 4 bits, 205 MB) perdia hasta 0,05 de F1 y por eso no se publico. Los datos de entrenamiento, composicion del dataset y si hubo RLHF/DPO no se detallan en la informacion disponible de esta ficha; la model card remite a la del modelo principal.

`gliner.js` es un port propio (Apache-2.0) de la logica de inferencia de gliner 0.2.30, que sigue el codigo de `urchade/GLiNER` (Apache-2.0) y `indic-nlp-library` (MIT), e incluye el splitter de palabras indicas.

## Capacidades

- Extraccion de entidades nombradas zero-shot con etiquetas arbitrarias definidas en tiempo de inferencia.
- Soporte de 11 idiomas indicos (hindi, bengali, tamil, telugu, kannada, malayo, marati, guyarati, punyabi, oriya, asamés), urdu, ingles y Hinglish (hindi en alfabeto latino).
- Ejecucion en navegador con `onnxruntime-web` (backends WebGPU y WebAssembly) y en Node con `onnxruntime-node`.
- Integracion con `@huggingface/tokenizers` para la tokenizacion en JavaScript.
- Devuelve entidades con `start`, `end`, `text`, `label` y `score`, con offsets en indices de cadena de JavaScript.
- Umbral de confianza configurable (ejemplo de la model card con umbral 0.5).
- No dispone de generacion de texto, razonamiento, codigo, vision, audio, tool calling ni modo thinking: es exclusivamente un modelo de clasificacion de tokens / extraccion de spans.

## Casos de uso

- Extraccion de entidades en el cliente web: procesar formularios, chats o documentos directamente en el navegador con WebGPU, sin enviar texto a un servidor, usando `model_q8_emb4.onnx` (290 MB, apto para cache del navegador segun sus limites de almacenamiento).
- Anonimizacion o pseudonimizacion de PII en aplicaciones front-end: detectar nombres de persona, ciudades, organizaciones o identificadores con etiquetas definidas por la aplicacion antes de enviar el texto a un backend.
- Procesamiento de texto en idiomas indicos en pipelines Node.js: extraer entidades de contenidos en hindi, bengali, tamil, etc. con `onnxruntime-node`, sin dependencias de Python.
- Analisis de conversaciones Hinglish: el modelo cubre hindi en alfabeto latino (conjunto call-hi-Latn con F1 ~0,89 en la comparativa de la model card), util en soporte al cliente y redes sociales en India.
- Etiquetado rapido de corpus para prototipado: definir un conjunto de etiquetas y extraer menciones sobre lotes de documentos para revision humana posterior, aprovechando el caracter zero-shot.
- Busqueda y resaltado de entidades en visores de documentos: marcar en la interfaz las entidades detectadas con sus offsets de cadena, utiles para resaltado directo en el DOM.
- Filtrado o enrutado de contenido: detectar entidades de tipo producto, ubicacion o institucion para clasificar o enrutar tickets y mensajes.

## Benchmarks y rendimiento

La model card proporciona comparativas de F1 entre las variantes ONNX y el modelo PyTorch original sobre conjuntos de desarrollo (100 textos por conjunto para `model_q8_emb4.onnx`):

| Conjunto | PyTorch | `model_q8_emb4.onnx` |
|---|---|---|
| multiconer-hi | 0,466 | 0,471 |
| multiconer-bn | 0,326 | 0,338 |
| naamapadam-hi | 0,723 | 0,731 |
| naamapadam-ta | 0,677 | 0,684 |
| call-hi-Latn | 0,894 | 0,892 |
| call-hi | 0,943 | 0,943 |
| call-en | 0,902 | 0,902 |

Ademas, la model card indica que el 94,7 % de los textos producen exactamente las mismas entidades con `model_q8_emb4.onnx`, y que `model_fp16.onnx` mantiene el F1 dentro de 0,003 en todos los conjuntos de desarrollo (589 textos), con predicciones identicas en el 99 % de los textos.

Rendimiento medido en un Apple M1 Pro con Chrome, por texto:

| Fichero | WebGPU | WebAssembly |
|---|---|---|
| `model_q8_emb4.onnx` | ~118 ms | ~569 ms |
| `model_fp16.onnx` | ~65 ms | ~455 ms |

No se han publicado resultados de benchmarks del modelo base frente a otros modelos NER en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM para inferencia: el fichero recomendado `model_q8_emb4.onnx` ocupa 290 MB en disco y el `model_fp16.onnx` 638 MB; el repositorio completo ocupa 1,0 GB. No se detalla el consumo de memoria en ejecucion.
- Cabe en hardware consumer: la model card reporta medidas en un Apple M1 Pro (portatil), tanto con WebGPU como con WebAssembly.
- GPU recomendadas: no se especifican modelos concretos; se menciona soporte de WebGPU en navegador (medido en Chrome sobre Apple M1 Pro) y de WebAssembly como alternativa.
- Opciones de despliegue: `onnxruntime-web` (WebGPU y WebAssembly) en navegador, `onnxruntime-node` en Node.js, con `@huggingface/tokenizers` para tokenizar y `gliner.js` para la inferencia. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este formato/pipeline.
- Latencia estimada: ~118 ms (WebGPU) y ~569 ms (WebAssembly) por texto con `model_q8_emb4.onnx`; ~65 ms y ~455 ms con `model_fp16.onnx`, en Apple M1 Pro con Chrome.
- Nota practica de la model card: el Hub sirve los `.js` como `text/plain`, por lo que `gliner.js` debe importarse mediante un Blob URL; y la pagina debe declarar `` para que el texto indico no se malinterprete.

## Comparativa con modelos similares

No se dispone en la informacion proporcionada de comparativas frente a otros modelos NER zero-shot o multilingues (por ejemplo, variantes de GLiNER en PyTorch u otros modelos de token-classification). La unica comparativa disponible es interna, entre las dos variantes ONNX y el modelo PyTorch original:

| Variante | Tamano | F1 vs PyTorch | Textos identicos |
|---|---|---|---|
| `model_q8_emb4.onnx` | 290 MB | -0,002 a +0,012 por conjunto | 94,7 % |
| `model_fp16.onnx` | 638 MB | dentro de 0,003 | 99 % |
| Cuantizacion todo 4 bits (no publicada) | 205 MB | perdida de hasta 0,05 F1 | no disponible |

## Limitaciones y advertencias

- Rendimiento desigual por idioma: los F1 de multiconer-bn (0,326-0,338) y multiconer-hi (0,466-0,471) son notablemente bajos en comparacion con los conjuntos call (0,89-0,94); conviene validar por idioma antes de produccion.
- Riesgo de falsos positivos y negativos cerca del umbral: la model card indica que las diferencias entre variantes ONNX y PyTorch se concentran en entidades con puntuacion cercana al umbral (0,5); el umbral debe calibrarse por caso de uso.
- Dependencia del charset: si la pagina no declara UTF-8, el texto indico puede malinterpretarse y el modelo no encontrara entidades.
- Cobertura limitada a NER zero-shot: no genera texto, no razona, no soporta tool calling ni vision; no debe usarse para tareas fuera de extraccion de entidades.
- Longitud de contexto no documentada: se han probado textos de mas de 384 palabras, pero no se especifica el limite maximo ni el comportamiento en documentos muy largos.
- Sesgos: no se documentan sesgos especificos en la informacion disponible; al ser un modelo entrenado sobre datos de idiomas indicos e ingles, su cobertura fuera de esos idiomas es nula.
- Licencia Apache-2.0 permisiva para uso comercial; el modelo base `jhu-clsp/mmBERT-base` es MIT y `gliner.js` es Apache-2.0, con logica derivada de GLiNER (Apache-2.0) e indic-nlp-library (MIT). No se indican restricciones adicionales.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta y fue creado el 2026-12-10; es un artefacto reciente sin adopcion publica documentada.

## Enlaces

- Hugging Face (este repositorio): https://huggingface.co/altslate/indic-gliner-base-web
- Modelo base: https://huggingface.co/altslate/indic-gliner-base
- Demo (Space): https://huggingface.co/spaces/altslate/indic-gliner
- Repositorio GLiNER: https://github.com/urchade/GLiNER
- Libreria indic-nlp-library: https://github.com/anoopkunchukuttan/indic_nlp_library
- Modelo base del encoder: `jhu-clsp/mmBERT-base` (referenciado en la model card; sin URL explicita en la informacion disponible)
