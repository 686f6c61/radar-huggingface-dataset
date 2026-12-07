# alanfzc/gliner2.5-multi-v1-int8-ov

## Resumen

gliner2.5-multi-v1-int8-ov es una exportacion a OpenVINO con pesos comprimidos a INT8 del encoder mDeBERTa-v3 del modelo GLiNER2.5-multi-v1 de Fastino, publicada por el usuario alanfzc. GLiNER2 es una familia de modelos de reconocimiento de entidades nombradas (NER) y extraccion de informacion de tipo zero-shot: en lugar de entrenar un clasificador por etiqueta, se le pasan las etiquetas deseadas en el prompt y el modelo devuelve las entidades con sus spans y una puntuacion de confianza. Este repositorio no es un checkpoint completo de GLiNER2, sino un paquete que sustituye el encoder pesado por un IR de OpenVINO ejecutable en CPU, GPU o NPU de Intel, manteniendo las cabezas de tarea y el decodificador de spans originales en PyTorch.

El objetivo declarado por el autor es ejecutar la extraccion de entidades en el dispositivo (on-device), sin GPU y sin enviar texto a servicios externos, en particular sobre la NPU de Intel (por ejemplo, Intel Core Ultra). El encoder concentra 277,5 M de los 287 M de parametros totales, y su compresion INT8 reduce el peso de 575 MB (IR fp16) a 299 MB. El contexto de entrada esta fijado a 512 tokens por requisito de forma estatica de la NPU.

La relevancia practica es doble: por un lado, demuestra como portar un modelo de extraccion de informacion basado en transformers a aceleradores de bajo consumo; por otro, ofrece una alternativa ligera y multilingue (probado en ingles y espanol) para pipelines de ingestion de documentos y codigo donde la latencia y la privacidad importan mas que la calidad maxima de un modelo grande.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder transformer DebertaV2 (mDeBERTa-v3-base) exportado a OpenVINO IR, con cabezas de tarea GLiNER2 en PyTorch (boundary head, classifier, record decoder, relation scorer) |
| Parametros totales | 287 M (encoder: 277,5 M) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 512 tokens (forma estatica `[1, 512]`; entradas mas largas lanzan error) |
| Tipos de cuantizacion | Pesos INT8 asimetrico por canal (INT8_ASYM, `nncf.compress_weights`, 73 capas); activaciones en coma flotante; cabezas en fp16 |
| Idiomas soportados | Multilingue; probado en ingles y espanol |
| Licencia | Apache-2.0 (mDeBERTa subyacente: MIT) |
| Formato de pesos | OpenVINO IR (`openvino_model.xml` + `.bin`) para el encoder; `heads.safetensors` para las cabezas |

## Arquitectura y entrenamiento

El modelo base GLiNER2.5-multi-v1 emplea un encoder mDeBERTa-v3-base (DebertaV2) y una serie de cabezas especificas de la tarea: una boundary head para delimitar spans, un clasificador de etiquetas, un record decoder para extraccion estructurada y un relation scorer para relaciones entre entidades. El flujo de inferencia es: preprocesado en CPU (division en palabras y construccion del prompt con tokens de etiqueta `[E]`), paso por el encoder, y decodificacion de spans en CPU con las cabezas originales. Esta exportacion solo sustituye el encoder; el resto del codigo y los pesos son los del checkpoint original sin modificar.

La conversion se realizo con `openvino.convert_model` sobre el encoder PyTorch y posterior compresion con `nncf.compress_weights` en modo INT8 asimetrico por canal sobre las 73 capas de pesos, sin datos de calibracion (las activaciones permanecen en coma flotante). El IR se reconfigura a forma estatica `[1, 512]` al cargarse, con padding y mascara para entradas mas cortas, y se almacena en cache el blob compilado para la NPU de modo que solo la primera carga es lenta (aproximadamente un minuto). No se dispone de informacion sobre el volumen de tokens, la composicion del dataset ni el proceso de alineacion (RLHF/DPO) del modelo base en la informacion proporcionada.

## Capacidades

- Reconocimiento de entidades nombradas zero-shot: se especifican las etiquetas en tiempo de inferencia, sin reentrenamiento.
- Extraccion de informacion con spans y puntuaciones de confianza (`include_confidence`, `include_spans`).
- Extraccion estructurada mediante record decoder y puntuacion de relaciones entre entidades (relation scorer).
- Multilingue, con pruebas documentadas en ingles y espanol.
- Ejecucion en dispositivo: CPU, GPU y NPU de Intel a traves de OpenVINO.
- Aplicable a texto de documentos y a codigo (el autor menciona extraccion de personas, sistemas, tecnologias y clases).
- No soporta generacion de texto libre, razonamiento generativo, tool calling ni modo thinking: es un modelo discriminativo de etiquetado de tokens.

## Casos de uso

- Extraccion de entidades en ingestion de documentos: al procesar PDFs o articulos, se pasan etiquetas como "persona", "organizacion" o "producto" y el modelo devuelve los spans con confianza; el limite de 512 tokens obliga a trocear el texto en fragmentos.
- Anonimizacion y cumplimiento en local: deteccion de nombres de personas y organizaciones en texto sensible ejecutandose en la NPU del portatil, sin enviar datos a la nube, lo que facilita el cumplimiento de RGPD.
- Indexacion de codigo y documentacion tecnica: extraccion de tecnologias, sistemas y clases de repositorios o manuales para alimentar un buscador interno o un grafo de conocimiento.
- Enriquecimiento de bases de datos de clientes: deteccion de entidades en correos y tickets para poblar campos estructurados antes de un analisis posterior.
- Preetiquetado para anotacion humana: generacion automatica de candidatos de entidades que un anotador revisa, reduciendo el coste de construir datasets NER en espanol e ingles.
- Procesamiento por lotes en servidores sin GPU: el IR de OpenVINO en CPU permite desplegar el modelo en infraestructura convencional con un peso de 299 MB.
- Filtrado previo en pipelines RAG: identificar entidades en fragmentos de documentos para mejorar la recuperacion o la construccion de metadatos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo aporta datos de tamano (299 MB en INT8 frente a 575 MB en fp16 y 1,1 GB del checkpoint original) y tiempos de carga cualitativos en NPU (aproximadamente un minuto la primera compilacion, unos segundos con cache).

## Requisitos de hardware

- VRAM/RAM: el encoder INT8 ocupa 299 MB; el paquete completo del repositorio es de 0,4 GB. Las cabezas fp16 y el runtime de PyTorch anaden consumo adicional en CPU.
- GPU: no requiere GPU dedicada; puede ejecutarse en CPU, GPU integrada o NPU de Intel mediante OpenVINO.
- NPU: requiere un Intel NPU con driver instalado (por ejemplo, Intel Core Ultra); OpenVINO la expone como `NPU` en `Core().available_devices`.
- Cabe en hardware de consumo: si, en portatiles y mini-PC con CPU moderna o NPU Intel; no se especifican requisitos para GPU NVIDIA.
- Despliegue: OpenVINO (runtime principal), con `gliner2` 2.1.0, `transformers`, `torch` (build CPU suficiente) y `huggingface_hub`; no es compatible directamente con vLLM, llama.cpp, Ollama ni TGI al no ser un modelo generativo.
- Latencia y throughput: no disponibles; solo se indica que la primera carga en NPU tarda aproximadamente un minuto y las posteriores unos segundos con `cache_dir`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| gliner2.5-multi-v1-int8-ov (este) | 287 M (encoder 277,5 M) | 512 tokens | OpenVINO IR + safetensors | Apache-2.0 | Optimizado para NPU/CPU Intel, INT8 |
| fastino/gliner2.5-multi-v1 | 287 M | no disponible en la informacion | safetensors fp16 | Apache-2.0 | Modelo base en PyTorch, sin version OpenVINO |
| Modelos NER tipo GLiNER (generaciones previas) | no disponible | no disponible | no disponible | no disponible | No se dispone de datos verificados en la informacion proporcionada |

No se dispone de datos de benchmarks ni de especificaciones detalladas de alternativas en la informacion proporcionada para establecer una comparacion cuantitativa.

## Limitaciones y advertencias

- No es un checkpoint compatible con `AutoExtractor.from_pretrained`: requiere el loader `gliner2_ov.py` incluido en el repositorio.
- Limite estricto de 512 tokens por entrada; textos mas largos lanzan un error y deben trocearse, lo que puede partir entidades en los bordes de fragmento.
- Solo se han probado ingles y espanol; el rendimiento en otros idiomas del modelo base no esta verificado en esta exportacion.
- La cuantizacion INT8 sin calibracion puede introducir una degradacion de calidad respecto al checkpoint fp16; no se aportan metricas que la cuantifiquen.
- Riesgo de alucinacion de spans y de falsos positivos en etiquetas ambiguas, inherente a los modelos NER zero-shot; conviene validar con umbrales de confianza.
- Sesgos heredados del corpus de entrenamiento de mDeBERTa-v3 y del modelo base, no documentados en la informacion disponible.
- Dependencia de la NPU y su driver para el modo NPU; en otros aceleradores funciona en CPU o GPU via OpenVINO, con rendimiento no especificado.
- Licencia Apache-2.0 permite uso comercial, pero deben respetarse los avisos de terceros (mDeBERTa bajo MIT) recogidos en `NOTICE`.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/alanfzc/gliner2.5-multi-v1-int8-ov
- Modelo base: https://huggingface.co/fastino/gliner2.5-multi-v1
- Paper de referencia (arXiv:2507.18546): https://arxiv.org/abs/2507.18546
