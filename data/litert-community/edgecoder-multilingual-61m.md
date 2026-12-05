# litert-community/EdgeCoder-Multilingual-61M

## Resumen

EdgeCoder-Multilingual-61M es un codificador de texto multilingue de 61 millones de parametros desarrollado por Knowledgator Engineering, orientado a tareas de extraccion de caracteristicas (feature extraction) y como backbone para ajuste fino en clasificacion, etiquetado de tokens, recuperacion (retrieval) y generacion de embeddings. El repositorio analizado, publicado por la comunidad litert-community, contiene una conversion del checkpoint original a un grafo LiteRT (formato TFLite) en float32 para ejecucion en CPU, pensado para inferencia on-device en dispositivos moviles y entornos embebidos.

La relevancia de esta publicacion reside en el formato: no se trata del modelo original en PyTorch, sino de una exportacion a LiteRT que permite ejecutar el codificador en Android y en hardware de bajas prestaciones sin dependencias de frameworks de deep learning pesados. El grafo acepta entradas de exactamente 128 tokens y devuelve un vector de 384 dimensiones por token, con un rendimiento medido de 193,4 ms de mediana en la CPU de un Pixel 8a con LiteRT 2.2.0 y 4 hilos.

El modelo cubre 46 idiomas, incluidos espanol, ingles, ruso, chino, aleman, frances, japones, arabe, hindi y coreano, entre otros. La licencia es Apache 2.0 tanto para el modelo original como para la conversion. Es importante subrayar que el modelo no es generativo: es un encoder que produce representaciones vectoriales y requiere ajuste fino o una cabeza de tarea para aplicaciones practicas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (backbone de extraccion de caracteristicas) |
| Parametros totales | 61 millones (aproximado, segun nombre del modelo) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 128 tokens en el grafo LiteRT; hasta 8192 tokens en el modelo original del autor |
| Tipos de cuantizacion | float32 (sin cuantizacion en esta conversion); no se documentan otras variantes |
| Idiomas soportados | 46 idiomas: multilingual, en, ru, zh, es, de, fr, ja, it, pt, pl, nl, vi, id, ar, cs, tr, hu, sv, ro, uk, ko, el, no, da, fi, sk, bg, hi, hr, bs, lt, sl, he, bn, sr, lv, et, ms, ur, mk, la, be, mt, sw, ga, yi |
| Licencia | Apache 2.0 |
| Formato de pesos | TFLite (LiteRT), grafo `edgecoder_encode_128_fp32.tflite` de 264.419.180 bytes |
| Dimension del embedding | 384 por token |
| Entradas del grafo | `input_ids` (int32, [1,128]), `attention_mask` (int32, [1,128]) |
| Salida del grafo | `last_hidden_state` (float32, [1,128,384]) |
| Firma del grafo | `encode_128` |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna del modelo original mas alla de su naturaleza de encoder transformer para extraccion de caracteristicas. El modelo base es `knowledgator/EdgeCoder-Multilingual-61M`, un codificador multilingue de 61M de parametros entrenado por Knowledgator Engineering; la model card del autor referencia un paper con la cita correspondiente, pero los detalles de composicion del dataset, numero de tokens de entrenamiento y si hubo RLHF o DPO no se especifican en la informacion proporcionada.

La conversion a LiteRT se realizo con litert-torch 0.9.4, PyTorch 2.13.0 y transformers 5.14.1, a partir del checkpoint en la revision `d2b4066c768e16b763c0693f6ad474c520ce64e3`. El grafo resultante es float32 sin cuantizacion y fija la secuencia a 128 tokens: los textos mas cortos se rellenan con padding y los mas largos se truncan. La validacion de precision comparo las features del grafo con las del modelo original en PyTorch float32: para los 217 tokens reales de ocho entradas de prueba (texto en cirilico, japones, arabe, mezcla de escrituras con codigo, texto vacio, cadenas de tokens especiales, par espanol-coreano y texto largo truncado), todos los valores cumplieron la tolerancia `|LiteRT - referencia| <= 2e-4 + 1e-4 x |referencia|`, tanto en CPU arm64 de Mac como en la CPU de un Pixel 8a.

## Capacidades

- Generacion de embeddings de texto multilingues: produce un vector de 384 dimensiones por token, agregable mediante mean pooling para obtener una representacion a nivel de frase o documento.
- Extraccion de caracteristicas para tareas downstream: sirve como backbone para clasificacion de texto, etiquetado de tokens (NER, POS), retrieval y similitud semantica, previo ajuste fino o con una cabeza de tarea.
- Cobertura multilingue amplia: 46 idiomas, incluidos alfabetos latino, cirilico, arabe, CJK, devanagari, hebreo y griego.
- Procesamiento de texto mixto: la validacion incluye entradas que combinan escrituras, espacios y fragmentos de codigo.
- Inferencia on-device: ejecucion en CPU de dispositivos Android mediante LiteRT, sin GPU.
- No soporta generacion de texto, tool calling, razonamiento multi-paso ni modos de pensamiento: es exclusivamente un encoder.

## Casos de uso

- Busqueda semantica on-device: el codificador genera embeddings de 384 dimensiones para indexar y recuperar documentos localmente en una aplicacion Android, sin enviar texto a un servidor. La ventana de 128 tokens es adecuada para fragmentos cortos (titulos, parrafos, consultas).
- Clasificacion de texto en el dispositivo: tras un ajuste fino ligero, se puede usar para filtrar spam, clasificar correos o etiquetar tickets de soporte directamente en el telefono, con latencia de unos 200 ms por inferencia en un Pixel 8a.
- Deteccion de entidades nombradas (NER) multilingue: el modelo produce caracteristicas por token que alimentan una cabeza de clasificacion de secuencias para extraer nombres, organizaciones y lugares en 46 idiomas.
- Deduplicacion y agrupamiento de contenido: calcular similitud coseno entre embeddings de titulares o resumenes para agrupar noticias o detectar duplicados en un pipeline de ingestion de datos.
- Moderacion de contenido multilingue: clasificar comentarios o mensajes en varios idiomas con un modelo pequeno que cabe en el dispositivo, reduciendo costes de servidor y preservando la privacidad del usuario.
- Enriquecimiento de bases de datos locales: generar embeddings de campos de texto (nombres de productos, descripciones) en una aplicacion de escritorio o movil para habilitar busqueda por similitud sin conexion.
- Preprocesamiento para RAG en el borde: usar los embeddings del encoder para seleccionar fragmentos relevantes antes de enviar solo el contexto necesario a un modelo generativo remoto, reduciendo tokens y coste de API.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de tareas downstream (MMLU, GLUE, retrieval, NER) en la informacion disponible. Los unicos datos de rendimiento publicados son de velocidad y fidelidad de la conversion:

| Metrica | Valor | Entorno |
|---|---|---|
| Latencia mediana (20 ejecuciones) | 193,4 ms | Pixel 8a CPU, LiteRT 2.2.0, 4 hilos, 5 warm-ups |
| Rango de latencia | 165,3 - 278,4 ms | mismas condiciones |
| Fidelidad de features | todos los valores dentro de tolerancia 2e-4 + 1e-4 x abs(ref) | 217 tokens reales, 8 entradas de prueba |
| Tamano del grafo | 264.419.180 bytes (aprox. 252 MiB) | float32, sin cuantizar |

## Requisitos de hardware

- VRAM/RAM: el grafo ocupa aproximadamente 252 MiB en disco; en ejecucion en CPU el consumo de memoria es del orden de cientos de MiB, aunque no se publica una cifra exacta de RAM en uso.
- GPU: la conversion no funciona en GPU con LiteRT 2.2.0 en un Pixel 8a; el log del delegado GPU lista `GATHER_ND` entre las operaciones no soportadas. La ejecucion debe hacerse en CPU.
- CPU: validado en CPU arm64 de Mac y en CPU de Pixel 8a. Cualquier CPU moderna de movil o de escritorio deberia poder ejecutar el grafo, dado su tamano reducido.
- Cabe en GPU de consumo y en dispositivos moviles: el modelo de 61M de parametros en float32 ocupa alrededor de 244 MB de pesos, por lo que es viable en telefonos de gama media y en cualquier GPU de consumo si se usa el checkpoint original en PyTorch en lugar del grafo LiteRT.
- Despliegue: LiteRT (ai-edge-litert 2.2.0) para Android y Python; el modelo original puede ejecutarse con transformers y PyTorch. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, y al no ser un modelo generativo no aplican los mismos pipelines.
- Latencia: 193,4 ms por inferencia de 128 tokens en Pixel 8a con 4 hilos; el throughput no se publica.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Formato on-device | Licencia |
|---|---|---|---|---|---|
| EdgeCoder-Multilingual-61M (LiteRT) | 61M | 128 tokens (grafo); 8192 en original | 46 | TFLite / LiteRT | Apache 2.0 |
| Modelos de embeddings multilingues tipo MiniLM (p. ej. paraphrase-multilingual-MiniLM-L12-v2) | aprox. 118M | 128-512 tokens | decenas | PyTorch, ONNX | Apache 2.0 |
| Encoders multilingues tipo XLM-R base | aprox. 278M | 512 tokens | 100 | PyTorch, ONNX | MIT |
| Encoders ligeros tipo DistilmBERT | aprox. 66M | 512 tokens | 104 | PyTorch, ONNX | Apache 2.0 |

La comparativa se basa en categorias generales de modelos publicos; no se dispone de resultados de benchmarks del modelo analizado que permitan una comparacion cuantitativa de calidad. La ventaja principal de EdgeCoder-Multilingual-61M en este repositorio es su empaquetado nativo LiteRT para Android, que no suele estar disponible en los modelos comparables sin conversion manual.

## Limitaciones y advertencias

- No es un modelo generativo: no produce texto, no soporta tool calling ni razonamiento multi-paso. Usarlo para esas tareas es un error de planteamiento.
- Ventana fija de 128 tokens en el grafo LiteRT: los textos mas largos se truncan y los mas cortos se rellenan, lo que puede degradar la representacion de documentos largos. El modelo original admite hasta 8192 tokens.
- Requiere ajuste fino o una cabeza de tarea para clasificacion, etiquetado de tokens, retrieval o embeddings; no es un modelo listo para produccion sin adaptacion.
- La GPU no esta soportada en LiteRT 2.2.0 para este grafo (operacion `GATHER_ND` no soportada por el delegado GPU); la inferencia debe hacerse en CPU.
- No se publican resultados de benchmarks downstream, por lo que no hay evidencia cuantitativa de calidad mas alla de la fidelidad de la conversion.
- Riesgo de sesgos y alucinacion: como encoder, el riesgo de alucinacion se traslada a la tarea downstream; los sesgos de los datos de entrenamiento del modelo original no se documentan en la informacion disponible.
- La tokenizer no esta incluida en el repositorio de LiteRT: debe cargarse desde el repositorio del autor (`knowledgator/EdgeCoder-Multilingual-61M`), lo que anade una dependencia externa en el despliegue.
- Licencia Apache 2.0 permite uso comercial, pero el credito del modelo corresponde a Knowledgator Engineering y la cita del paper debe consultarse en la model card del autor.

## Enlaces

- Repositorio LiteRT en Hugging Face: https://huggingface.co/litert-community/EdgeCoder-Multilingual-61M
- Modelo original del autor: https://huggingface.co/knowledgator/EdgeCoder-Multilingual-61M
- Licencia Apache 2.0 en el repositorio: https://huggingface.co/litert-community/EdgeCoder-Multilingual-61M/blob/main/LICENSE
- Revision del checkpoint original: `d2b4066c768e16b763c0693f6ad474c520ce64e3`
- Paper del autor: cita referenciada en la model card del autor (no se incluye URL directa en la informacion disponible)
