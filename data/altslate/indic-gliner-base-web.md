# altslate/indic-gliner-base-web

## Resumen

indic-gliner-base-web es una distribucion ONNX del modelo de extraccion de entidades nombradas zero-shot altslate/indic-gliner-base, empaquetada para su ejecucion en JavaScript, tanto en navegador como en Node.js. El modelo resuelve el problema de la NER zero-shot multilingue en el ecosistema Indico: permite definir etiquetas de entidad arbitrarias en tiempo de inferencia (por ejemplo, "nombre de persona" o "ciudad") sin reentrenamiento, sobre texto en 11 idiomas indios, hinglish e ingles. Su relevancia actual radica en que lleva esta capacidad al navegador mediante ONNX Runtime Web y transformers.js, sin depender de un backend Python.

El modelo base es altslate/indic-gliner-base, construido sobre el encoder jhu-clsp/mmBERT-base (licencia MIT). Esta variante web incluye los pesos en ONNX fp16 (638 MB) y gliner.js, un port en JavaScript de la logica de inferencia de gliner 0.2.30 adaptada a este modelo, incluyendo el segmentador de palabras indico, la construccion de entradas y la decodificacion de spans. El repositorio ocupa 0,7 GB y se distribuye bajo licencia Apache-2.0.

Se trata de un modelo de clasificacion de tokens (token-classification) orientado a produccion ligera en cliente: la model card reporta unos 65 ms por texto con WebGPU y 455 ms con WebAssembly en un Apple M1 Pro, con una equivalencia de predicciones del 99% respecto al modelo PyTorch original sobre 589 textos de desarrollo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | GLiNER (encoder transformer bi-direccional con decodificacion de spans zero-shot); base jhu-clsp/mmBERT-base |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (la model card menciona pruebas con textos de mas de 384 palabras) |
| Tipos de cuantizacion | fp16 (ONNX); el modelo base PyTorch esta disponible por separado |
| Idiomas soportados | hi, bn, ta, te, kn, ml, mr, gu, pa, or, as, ur, en (mas hinglish) |
| Licencia | Apache-2.0 (modelo base jhu-clsp/mmBERT-base: MIT) |
| Formato de pesos | ONNX (model_fp16.onnx, 638 MB) + tokenizer.json y tokenizer_config.json |

## Arquitectura y entrenamiento

La arquitectura sigue el paradigma GLiNER: un encoder transformer (en este caso mmBERT-base) que procesa conjuntamente el texto y las etiquetas de entidad como entradas, y una cabeza de decodificacion que puntua spans candidatos para cada etiqueta. Esto permite NER zero-shot con etiquetas definidas en inferencia, sin fine-tuning por dominio. La variante web reimplementa en JavaScript la logica de gliner 0.2.30: segmentacion de palabras para escrituras indicas, construccion de entradas del modelo y decodificacion de spans, apoyandose en onnxruntime-web u onnxruntime-node y en el tokenizer de @huggingface/tokenizers.

No se detallan en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO; esos datos se remiten a la model card del modelo base. La innovacion tecnica destacable es la portabilidad: inferencia identica al modelo Python en el 99% de 589 textos de desarrollo (F1 dentro de 0,003 en cada conjunto dev) y coincidencia de entidades y puntuaciones con gliner Python en 164 textos de desarrollo y casos limite (hinglish, 9 escrituras indicas, urdu, emoji, saltos de linea, etiquetas repetidas y textos de mas de 384 palabras).

## Capacidades

- Extraccion de entidades nombradas zero-shot con etiquetas arbitrarias definidas en tiempo de inferencia.
- Soporte de 11 idiomas indios (hindi, bengali, tamil, telugu, kannada, malayu, marati, guyarati, punyabi, oriya, asames, urdu) mas ingles.
- Manejo de hinglish (mezcla hindi-ingles) y de texto con emoji y saltos de linea.
- Ejecucion en navegador con WebGPU o WebAssembly, y en Node.js con onnxruntime-node.
- Salida con offsets en indices de cadena JavaScript, texto de la entidad, etiqueta y puntuacion de confianza.
- Umbral de confianza configurable (por ejemplo, 0,5) para filtrar entidades.
- No soporta tool calling, agentes ni generacion de texto: es exclusivamente un modelo de clasificacion de tokens.

## Casos de uso

- Extraccion de nombres, lugares y organizaciones en aplicaciones web de noticias en idiomas indios: el modelo se ejecuta en el navegador con WebGPU y devuelve entidades con offsets listos para resaltar en el DOM, sin enviar el texto a un servidor.
- Anonimizacion de datos personales en formularios y chats en cliente: al correr localmente en el navegador, permite detectar nombres y ciudades antes de enviar la informacion a un backend, reduciendo exposicion de datos.
- Procesamiento de currículos y documentos en hinglish: las etiquetas se definen en inferencia (por ejemplo, "habilidad", "empresa", "titulacion"), lo que evita reentrenar para cada tipo de documento.
- Enriquecimiento de pipelines de busqueda y analitica en Node.js: gliner.js se integra en servicios Node para etiquetar entidades en lotes de texto en varios idiomas indicos con un unico modelo.
- Moderacion y clasificacion de contenido multilingue en el cliente: deteccion de nombres de personas u organizaciones mencionadas en comentarios para flujos de revision.
- Prototipado rapido de NER en demos y notebooks web: el ejemplo de la model card permite probar etiquetas nuevas en minutos sin infraestructura Python, util para validar esquemas de entidades antes de pasar a produccion.
- Aplicaciones offline o de baja conectividad: tras cachear los 638 MB del ONNX, la inferencia con WebAssembly funciona sin llamadas de red, adecuada para escenarios con conectividad limitada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible (MMLU, HumanEval, GSM8K u otros). La model card unicamente reporta comprobaciones de equivalencia y velocidad:

| Comprobacion | Resultado |
|---|---|
| fp16 ONNX vs PyTorch (589 textos dev) | mismas predicciones en el 99% de textos; F1 dentro de 0,003 en cada dev set |
| gliner.js vs gliner Python (164 textos dev y casos limite) | mismas palabras y mismas entradas de modelo en todos los textos |
| onnxruntime Node vs Python (misma maquina) | mismas entidades y puntuaciones |
| Chrome WebGPU (164 textos) | 162 de 164 con las mismas entidades; las 2 restantes difieren en entidades con puntuacion cercana a 0,5 |
| WebAssembly (30 textos) | 30 de 30 con las mismas entidades |
| Velocidad en Apple M1 Pro, Chrome | ~65 ms/texto con WebGPU; ~455 ms/texto con WebAssembly |

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; los pesos ONNX fp16 ocupan 638 MB, por lo que la memoria necesaria en GPU es del orden de ese tamano mas el overhead de activaciones y del runtime.
- GPU recomendadas: cualquier GPU con soporte WebGPU en navegador (se reporta funcionamiento en Apple M1 Pro); en servidor, GPUs con CUDA para onnxruntime-node, aunque no se especifican modelos concretos.
- Cabe en GPU de consumo: si, al tratarse de un modelo base de 638 MB en fp16; tambien funciona en CPU via WebAssembly.
- Opciones de despliegue: onnxruntime-web (WebGPU o WASM) en navegador, onnxruntime-node en Node.js; el modelo base PyTorch puede desplegarse con el stack Python de gliner.
- Latencia y throughput: ~65 ms por texto con WebGPU y ~455 ms con WebAssembly en Apple M1 Pro en Chrome; no se reportan cifras de throughput por segundo ni de otras plataformas.

## Comparativa con modelos similares

| Modelo | Tipo | Idiomas | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| altslate/indic-gliner-base-web | GLiNER ONNX para JS | 11 indicos + hinglish + ingles | no disponible | Apache-2.0 | Hugging Face (ONNX) |
| altslate/indic-gliner-base | GLiNER PyTorch | 11 indicos + hinglish + ingles | no disponible | Apache-2.0 | Hugging Face |
| gliner (urchade) | GLiNER generico | principalmente ingles | no disponible | Apache-2.0 | GitHub / Hugging Face |

No se dispone de datos de rendimiento comparativos entre estos modelos en la informacion proporcionada; la comparativa se limita a formato, idiomas y licencia.

## Limitaciones y advertencias

- Es un modelo de NER zero-shot, no un modelo generativo: no realiza razonamiento, codigo, matematicas ni tool calling.
- Riesgo de alucinacion de entidades: como todo modelo de extraccion, puede asignar etiquetas a spans incorrectos, especialmente con puntuaciones cercanas al umbral; se recomienda calibrar el umbral de confianza.
- Diferencias menores entre runtimes: en WebGPU, 2 de 164 textos difirieron del modelo Python en entidades con puntuacion cercana a 0,5; conviene validar en el runtime objetivo.
- Requiere declarar el charset UTF-8 en la pagina HTML; sin ello, el texto indico puede leerse mal y el modelo no encuentra entidades.
- El repositorio sirve los ficheros .js como text/plain desde el Hub, por lo que gliner.js debe importarse mediante un Blob URL, tal como indica la model card.
- No se detallan sesgos conocidos, numero de tokens de entrenamiento ni composicion del dataset en la informacion disponible; se remite a la model card del modelo base.
- Licencia Apache-2.0 permite uso comercial; el encoder base mmBERT-base es MIT, y gliner.js sigue la logica de gliner (Apache-2.0) e indic-nlp-library (MIT).
- El modelo base es de 2026 y el repositorio no registra descargas ni likes en el momento de la consulta, por lo que su validacion en produccion es limitada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/altslate/indic-gliner-base-web
- Modelo base: https://huggingface.co/altslate/indic-gliner-base
- Demo (Space): https://huggingface.co/spaces/altslate/indic-gliner
- GLiNER (repositorio original): https://github.com/urchade/GLiNER
- indic-nlp-library: https://github.com/anoopkunchukuttan/indic_nlp_library
- ONNX Runtime Web: https://cdn.jsdelivr.net/npm/onnxruntime-web@1.31.1/dist/ort.webgpu.min.mjs
- Tokenizers para JS: https://cdn.jsdelivr.net/npm/@huggingface/tokenizers@0.2.0
