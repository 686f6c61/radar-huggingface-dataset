# mthrlp/opus-mt-tc-big-en-ko-ONNX

## Resumen

`mthrlp/opus-mt-tc-big-en-ko-ONNX` es una conversion al formato ONNX del modelo de traduccion automatica neuronal `Helsinki-NLP/opus-mt-tc-big-en-ko`, desarrollado originalmente por el Language Technology Research Group de la Universidad de Helsinki dentro del proyecto OPUS-MT. El modelo traduce de ingles (en) a coreano (ko) y esta pensado para ejecutarse en el navegador o en Node.js mediante Transformers.js, lo que elimina la necesidad de un backend Python para tareas de traduccion.

La arquitectura subyacente es un transformer de tipo "big" de Marian NMT, entrenado sobre el corpus opusTCv20210807 con tokenizacion SentencePiece de 32k vocabulario compartido. La version ONNX conserva los pesos del modelo original y anade los grafos exportados necesarios para inferencia en entornos JavaScript, con un repositorio de 7,3 GB que incluye las distintas precisiones de cuantizacion.

Su relevancia actual radica en que permite desplegar traduccion en ingles-coreano directamente en el cliente, sin infraestructura de servidor, algo util para aplicaciones web multilingues, extensiones de navegador o entornos con requisitos de privacidad donde el texto no debe salir del dispositivo. La licencia CC-BY-4.0 facilita su uso comercial con atribucion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (Marian NMT, variante "big") |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | ONNX con precisiones cuantizadas (el repo incluye variantes ONNX; el detalle exacto por fichero no esta documentado en la model card) |
| Idiomas soportados | Ingles (en) como origen, coreano (ko) como destino |
| Licencia | CC-BY-4.0 |
| Formato de pesos | ONNX (exportado desde safetensors/PyTorch de Helsinki-NLP) |

## Arquitectura y entrenamiento

El modelo es un transformer encoder-decoder completo, no un decoder-only. Marian NMT implementa una arquitectura seq2seq clasica con atencion multi-cabeza, entrenada en C++ puro y posteriormente convertida a PyTorch para su uso con la libreria `transformers`. La variante "big" implica un numero de capas y dimensiones ocultas superior a la "base", aunque la model card no detalla los valores exactos de `d_model`, numero de capas ni cabezas de atencion.

Los datos de entrenamiento proceden del corpus opusTCv20210807, compilado a partir de OPUS, con preprocesamiento SentencePiece (spm32k, spm32k). El modelo original se publico el 28 de julio de 2022 y forma parte del Tatoeba Translation Challenge. No se documenta en la informacion disponible el uso de RLHF, DPO ni tecnicas de alineacion adicionales; es un modelo de traduccion supervisada puro. La version ONNX fue generada automaticamente mediante el Space `onnx-community/convert-to-onnx` y subida por el usuario `mthrlp`, sin cambios en los pesos mas alla de la exportacion y cuantizacion.

## Capacidades

- Traduccion de texto de ingles a coreano, unica direccion soportada.
- Generacion text2text dentro del pipeline `translation` de Transformers.js.
- Ejecucion en navegador y en Node.js sin backend Python, gracias al runtime ONNX.
- Procesamiento por lotes de frases (el ejemplo de la model card pasa una lista de dos frases).
- No soporta tool calling, function calling ni razonamiento multi-paso.
- No dispone de modo thinking, vision, audio ni capacidades multimodales.
- Capacidad multilingue limitada a la pareja en-ko; no traduce desde o hacia otros idiomas.
- No es un modelo conversacional: no mantiene contexto de dialogo ni instrucciones de sistema.

## Casos de uso

- Traduccion en el navegador para aplicaciones web: integrado via Transformers.js, permite traducir contenido en ingles a coreano en el cliente, sin enviar texto a un servidor y con la privacidad que ello implica.
- Extensiones de navegador para lectura bilingue: el modelo puede traducir parrafos seleccionados de paginas en ingles a coreano bajo demanda, aprovechando la inferencia ONNX local.
- Localizacion de interfaces y documentacion: traduccion por lotes de cadenas de UI o fragmentos de documentacion tecnica del ingles al coreano en pipelines de build, con la licencia CC-BY-4.0 permitiendo uso comercial con atribucion.
- Atencion al cliente en entornos offline: aplicaciones de escritorio o moviles que necesitan traducir mensajes de soporte sin conectividad, usando el modelo ONNX empaquetado con la aplicacion.
- Procesamiento de datos en entornos con restricciones de privacidad: traduccion de registros o comunicaciones internas en ingles a coreano dentro de infraestructura controlada, sin dependencia de APIs externas.
- Prototipado rapido de funcionalidades de traduccion: gracias a la integracion directa con Transformers.js y al pipeline `translation`, un equipo frontend puede validar una funcionalidad de traduccion en-ko en horas sin montar un servicio de inferencia.
- Investigacion en traduccion automatica de bajo recursos: el modelo sirve como linea base reproducible para la pareja en-ko dentro del ecosistema OPUS-MT, con resultados publicados en FLORES-101.

## Benchmarks y rendimiento

Resultados declarados por el autor del modelo en la model card (no verificados):

| Tarea | Dataset | Metrica | Valor |
|---|---|---|---|
| Translation eng-kor | flores101-devtest | BLEU | 13,7 |
| Translation eng-kor | flores101-devtest | chr-F | 0,36399 |

No se han publicado en la informacion disponible resultados adicionales de benchmarks (MMLU, HumanEval, GSM8K u otros), ni mediciones de latencia o throughput para la version ONNX.

## Requisitos de hardware

- VRAM estimada: no disponible de forma oficial. El repositorio completo ocupa 7,3 GB e incluye varias precisiones ONNX; una variante cuantizada int8 puede reducir el peso a una fraccion de esa cifra, pero no se documenta el tamano por fichero.
- GPU recomendadas: al ser un modelo de traduccion de tamano moderado (transformer-big), cabe en GPUs de consumo como RTX 3060, RTX 4070 o RTX 4090 en precisiones cuantizadas; para fp32 completo se recomienda al menos 16 GB de VRAM.
- Cabe en GPU de consumo: si, especialmente en variantes ONNX cuantizadas; en CPU tambien es viable para traduccion por frases.
- Opciones de despliegue: Transformers.js (navegador y Node.js) es el objetivo principal; tambien puede ejecutarse con ONNX Runtime directamente, y los pesos originales de Helsinki-NLP con `transformers` (PyTorch), vLLM no aplica a Marian, y llama.cpp/Ollama no soportan este formato de forma nativa.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | BLEU en-ko (FLORES-101) | Licencia | Formato |
|---|---|---|---|---|---|
| mthrlp/opus-mt-tc-big-en-ko-ONNX | no disponible (transformer-big) | no disponible | 13,7 | CC-BY-4.0 | ONNX |
| Helsinki-NLP/opus-mt-tc-big-en-ko | no disponible (transformer-big) | no disponible | 13,7 | CC-BY-4.0 | safetensors / PyTorch |
| Helsinki-NLP/opus-mt-en-ko | no disponible (transformer base) | no disponible | no disponible | CC-BY-4.0 | safetensors / PyTorch |

La alternativa mas directa es el modelo original de Helsinki-NLP, identico en pesos pero en formato PyTorch, adecuado para servidores; la version ONNX anade portabilidad a JavaScript a costa de un repositorio mas pesado. El modelo `opus-mt-en-ko` de la misma familia es una variante anterior y de menor tamano, sin resultados de benchmark publicados en la informacion disponible para esta comparativa.

## Limitaciones y advertencias

- Sesgos: el modelo se entrena con corpus publicos de OPUS que pueden contener contenido estereotipado, ofensivo o historicamente sesgado; la model card lo advierte explicitamente.
- Alucinacion: como todo modelo de traduccion neuronal, puede generar traducciones fluidas pero incorrectas, especialmente en frases largas, terminologia especializada o estructuras gramaticales alejadas del dominio de entrenamiento.
- Limitaciones de contexto: no se documenta la longitud maxima de secuencia; los modelos Marian suelen truncar entradas largas, por lo que conviene segmentar textos extensos.
- Limitaciones de idioma: solo traduce de ingles a coreano; no soporta otras parejas ni deteccion automatica de idioma.
- Restricciones de licencia: CC-BY-4.0 permite uso comercial siempre que se atribuya la autoria (Universidad de Helsinki / proyecto OPUS-MT) y se indique si se han hecho modificaciones.
- Caveat de produccion: la conversion ONNX fue automatica y no verificada por el equipo original; conviene validar la calidad de las variantes cuantizadas frente al modelo PyTorch antes de desplegar.
- El repositorio no documenta el contenido exacto de cada fichero ONNX ni las precisiones disponibles, lo que complica la seleccion de la variante adecuada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mthrlp/opus-mt-tc-big-en-ko-ONNX
- Modelo base: https://huggingface.co/Helsinki-NLP/opus-mt-tc-big-en-ko
- Space de conversion a ONNX: https://huggingface.co/spaces/onnx-community/convert-to-onnx
- Documentacion del pipeline de traduccion en Transformers.js: https://huggingface.co/docs/transformers.js/api/pipelines#module_pipelines.TranslationPipeline
- Proyecto OPUS-MT: https://github.com/Helsinki-NLP/Opus-MT
- Marian NMT: https://marian-nmt.github.io/
- Repositorio OPUS-MT-train: https://github.com/Helsinki-NLP/OPUS-MT-train
- Corpus OPUS: https://opus.nlpl.eu/
- Tatoeba Translation Challenge: https://github.com/Helsinki-NLP/Tatoeba-Challenge/
- README de la pareja eng-kor: https://github.com/Helsinki-NLP/Tatoeba-Challenge/tree/master/models/eng-kor/README.md
- Documentacion de Marian en transformers: https://huggingface.co/docs/transformers/model_doc/marian
- Modelo original MarianNMT: https://object.pouta.csc.fi/Tatoeba-MT-models/eng-kor/opusTCv20210807-sepvoc_transformer-big_2022-07-28.zip
- Traducciones de test: https://object.pouta.csc.fi/Tatoeba-MT-models/eng-kor/opusTCv20210807-sepvoc_transformer-big_2022-07-28.test.txt
- Puntuaciones de test: https://object.pouta.csc.fi/Tatoeba-MT-models/eng-kor/opusTCv20210807-sepvoc_transformer-big_2022-07-28.eval.txt
