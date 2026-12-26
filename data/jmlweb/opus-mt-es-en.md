# jmlweb/opus-mt-es-en

## Resumen

`jmlweb/opus-mt-es-en` es una distribucion para Transformers.js del modelo de traduccion automatica neuronal Helsinki-NLP/opus-mt-es-en, desarrollado por el grupo de investigacion en tecnologias del lenguaje de la Universidad de Helsinki dentro del proyecto OPUS-MT. El modelo traduce texto de espanol a ingles con la arquitectura Marian, heredada de la familia de modelos `marian-mt`, y se distribuye en formato ONNX cuantizado a 8 bits para ejecutarse en el navegador mediante WebAssembly.

El cambio principal respecto al original es el archivo `tokenizer.json`: el autor corrige dos defectos de la conversion publicada (los scores de los fragmentos, que mezclaban piezas de ingles y espanol, y el identificador de token desconocido, fijado en 2 cuando deberia ser 1). Segun el autor, esto reduce las segmentaciones incorrectas de 97-135 a 0-4 frases sobre 500 oraciones del test de noticias de WMT 2013.

Es relevante para desarrolladores que necesitan traduccion espanol-ingles en cliente sin servidor, con un modelo pequeno (el repositorio ocupa aproximadamente 0,1 GB) y licencia CC BY 4.0. No se proporcionan datos del numero exacto de parametros en la informacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (Marian) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | ONNX de 8 bits (unica build incluida) |
| Idiomas soportados | es, en |
| Licencia | CC BY 4.0 |
| Formato de pesos | ONNX (`encoder_model_quantized.onnx`, `decoder_model_merged_quantized.onnx`) |

## Arquitectura y entrenamiento

El modelo base es Finnish-NLP/opus-mt-es-en, un transformer encoder-decoder de tipo Marian con tokenizacion SentencePiece, entrenado para traduccion sentencia a sentencia de espanol a ingles. Se distribuye con `decoder_model_merged_quantized.onnx`, indicativo de que el decodificador combina las pasadas de la generacion autoregresiva en un unico grafo. No hay informacion disponible en la documentacion sobre el volumen de datos de entrenamiento, la composicion del dataset ni si se aplico RLHF o DPO.

La innovacion de esta copia no esta en los pesos sino en el preprocesado. El archivo `tokenizer.json` original unia las listas de piezas de ambos idiomas conservando el score mas alto, de modo que las frases en espanol se segmentaban con fragmentos propios del ingles. `fix_tokenizer.py` reconstruye el tokenizer a partir de `source.spm` del modelo original (revision `c96e2c5399ebfae4fc43d9669556b9afa74bb69d`), asigna -1000 a las piezas ausentes en el idioma origen y corrige `unk_id` a 1, sin alterar el orden de las piezas ni, por tanto, los ids del modelo. Los pesos ONNX proceden de Xenova/opus-mt-es-en en la revision `eadfd7c658a9d8929ac3b8e996b68a68e2c7d480` y no se han modificado.

## Capacidades

- Traduccion de texto de espanol a ingles oracion a oracion.
- Ejecucion en entorno cliente con ONNX Runtime Web (WASM) mediante Transformers.js.
- Tokenizacion Marian compatible con `MarianTokenizer` de `@huggingface/transformers`.
- Decodificacion por haz configurable (`num_beams`), con recomendacion del autor de usar un haz unico para maximizar la fidelidad respecto al modelo original en fp32.
- No se dispone de informacion sobre soporte de tool calling, agentes, razonamiento multi-paso ni capacidades multimodales en la documentacion disponible.
- Capacidades multilingues limitadas a la direccion espanol-ingles.

## Casos de uso

- Traduccion de formularios y contenidos de interfaz en el navegador: el modelo corre en WASM con un repositorio de aproximadamente 0,1 GB, por lo que puede cargarse en una aplicacion web para traducir mensajes de usuario, etiquetas o notificaciones sin enviar datos a un servidor.
- Soporte a usuarios hispanohablantes en aplicaciones angloparlantes: traduccion en tiempo real de entradas de chat o comentarios de una linea, sin coste de infraestructura de backend.
- Normalizacion de contenido editorial: conversion de resenas, titulares o metadatos escritos en espanol a ingles para unificarlos en un corpus o indice de busqueda.
- Investigacion y evaluacion de tokenizadores: el repositorio incluye `fix_tokenizer.py` y los datos de comparacion sobre el test WMT 2013, lo que lo hace util como caso de estudio reproducible de errores de conversion de tokenizer SentencePiece.
- Prototipos de traduccion fuera de linea: integracion en extensiones de navegador o aplicaciones Electron donde no se desea depender de APIs en la nube ni de permisos de red.
- Generacion de datos sinteticos paralelos: produccion masiva de pares es-en para entrenar o evaluar modelos de menor coste o clasificadores multilingues.
- Educacion y demos interactivas: el modelo puede ejecutarse integramente en el cliente, lo que permite demostraciones publicas sin cuotas ni claves de API.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor reporta unicamente metricas de acuerdo de tokenizacion y de salida: sobre 500 frases del test de noticias de WMT 2013 por direccion, el tokenizer publicado segmenta de forma distinta al original entre 97 y 135 frases, y el corregido entre 0 y 4; con la build fp32, el texto generado coincide con el del modelo original con un haz en al menos el 99 % de las frases.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; el repositorio completo ocupa aproximadamente 0,1 GB en disco y la build cuantizada ONNX int8 ocupa una fraccion de esa cifra.
- El modelo esta pensado para ejecucion en CPU o navegador mediante WebAssembly (`device: 'wasm'`, `dtype: 'q8'`), no necesita GPU.
- Cabe en cualquier hardware consumer, incluido hardware movil con soporte WASM; no se requieren tarjetas dedicadas.
- Opciones de despliegue documentadas: Transformers.js con `MarianMTModel` y `MarianTokenizer` sobre ONNX Runtime Web. No hay informacion sobre otros backends (vLLM, llama.cpp, Ollama, TGI) para este repositorio.
- Latencia y throughput: no disponible. El autor recomienda `num_beams: 1` y `max_new_tokens: 256` como valores de referencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| jmlweb/opus-mt-es-en | no disponible | no disponible | es, en | ONNX int8 | CC BY 4.0 | Hugging Face |
| Helsinki-NLP/opus-mt-es-en | no disponible | no disponible | es, en | PyTorch/safetensors (segun el repositorio base) | CC BY 4.0 | Hugging Face |
| Xenova/opus-mt-es-en | no disponible | no disponible | es, en | ONNX (fp32 e int8) | CC BY 4.0 | Hugging Face |
| NLLB-200 (variantes destiladas) | no disponible | no disponible | mas de 200 | PyTorch/CTranslate2/ONNX | CC BY-NC 4.0 en varias variantes | Hugging Face |

La diferencia frente a Helsinki-NLP/opus-mt-es-en y Xenova/opus-mt-es-en esta en el tokenizer corregido; la diferencia frente a modelos multilingues como NLLB radica en el ambito (un unico par de idiomas) y en la licencia, sin restriccion no comercial en este caso.

## Limitaciones y advertencias

- Traduccion oracion a oracion: el genero gramatical y las formas de tratamiento pueden traducirse de forma incorrecta por falta de contexto entre frases.
- Riesgo de omision: el modelo puede dejar de traducir parte de una oracion.
- Riesgo de eleccion lexica: puede seleccionar una palabra erronea u ofensiva.
- En traduccion por lotes con Transformers.js 4.3.2, la comprobacion de fin de secuencia solo mira el ultimo token de cada frase, de modo que una frase terminada puede reanudarse; el autor recomienda un criterio de parada que recuerde que frases han terminado y cortar cada texto en su primer token de fin.
- Solamente se distribuye la build de 8 bits, pensada para WASM; no se incluyen pesos fp32 ni otras cuantizaciones.
- La licencia CC BY 4.0 permite uso comercial pero exige atribucion; el autor indica que debe citarse a Jörg Tiedemann y Santhosh Thottingal (EAMT 2020).
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no existe validacion comunitaria independiente de la calidad de la correccion.

## Enlaces

- Hugging Face: https://huggingface.co/jmlweb/opus-mt-es-en
- Modelo base: https://huggingface.co/Helsinki-NLP/opus-mt-es-en
- Conversion ONNX original: https://huggingface.co/Xenova/opus-mt-es-en
- Repositorio OPUS-MT: https://github.com/Helsinki-NLP/Opus-MT
- Tatoeba-Challenge: https://github.com/Helsinki-NLP/Tatoeba-Challenge
- Documentacion de Transformers.js: https://huggingface.co/docs/transformers.js
- Licencia CC BY 4.0: https://creativecommons.org/licenses/by/4.0/
- Referencia a citar: Tiedemann, J. y Thottingal, S. (2020). OPUS-MT – Building open translation services for the World. EAMT 2020.
