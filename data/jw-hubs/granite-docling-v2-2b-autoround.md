# JW-Hubs/granite-docling-v2-2b-AutoRound

## Resumen

Granite Docling V2 2B AutoRound es una version cuantizada a 4 bits del modelo vision-lenguaje `ibm-granite/granite-docling-v2-2b` de IBM, publicada por el usuario JW-Hubs. El modelo original esta disenado especificamente para conversion de documentos: analiza imagenes de paginas e genera una representacion estructurada en DocLang (un dialecto XML propio de Docling) que incluye layout, tablas, formulas y texto OCR. Esta variante reduce el peso del decodificador de lenguaje a INT4 manteniendo en BF16 la torre de vision, el conector, los embeddings y las cabezas de decodificacion especulativa MTP.

La cuantizacion se ha realizado con Intel AutoRound (algoritmo SignRound, W4A16, group_size=32, simetrica) sobre las 24 capas del transformer de lenguaje, dejando intactos los 27 bloques del encoder visual y el `GraniteDoclingConnector` para preservar la fidelidad espacial y las coordenadas de bounding-box de 512x512. El resultado ocupa aproximadamente 2,67 GiB en vLLM, lo que permite desplegarlo en GPUs de consumo con amplio margen.

Es relevante porque combina un modelo de parsing documental de proposito especifico con una cuantizacion agresiva pero selectiva, manteniendo las cabezas MTP en BF16 para que la decodificacion especulativa de 3 tokens funcione sin perdida. Esto lo hace atractivo para pipelines de digitalizacion de documentos a gran escala donde el coste por pagina y la latencia importan.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-lenguaje transformer (encoder visual de 27 capas + decodificador de lenguaje de 24 capas + conector + cabezas MTP) |
| Parametros totales | 976.000.496 segun safetensors del repo cuantizado; la model card cita 2,68B para el modelo base completo (incluyendo vision y MTP) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 16.384 tokens (configurado en el ejemplo de vLLM con `--max-model-len 16384`) |
| Tipos de cuantizacion | W4A16 INT4 pesos / BF16 activaciones, group_size=32, simetrica; export en auto-round/auto-gptq y compressed-tensors (wint-a16) |
| Idiomas soportados | en, zh, ja, ko, ar, de, es, fr, it, nl, pl, pt |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (auto-round / auto-gptq en este repo; compressed-tensors en el repo hermano) |

## Arquitectura y entrenamiento

El modelo base es un VLM compuesto por un encoder visual de 27 capas que procesa la imagen de la pagina, un conector `GraniteDoclingConnector` que proyecta las features visuales al espacio del lenguaje, y un decodificador de lenguaje de 24 capas con embeddings atados de vocabulario 133.800. Adicionalmente incorpora tres capas MTP (Multi-Token Prediction) de 208M parametros en total que actuan como draft model para decodificacion especulativa. El modelo genera DocLang, un formato estructurado que codifica layout, tablas, formulas y bounding-boxes de 512x512 mediante tokens especiales.

La cuantizacion AutoRound aplica SignRound con 1.200 iteraciones, 512 muestras de calibracion y secuencia de 4.096 tokens, cuantizando unicamente las 96 capas lineales del decodificador de texto (`model.text_model.layers.[0-23]`). Se mantienen en BF16 la torre de vision, el conector, `embed_tokens`, `lm_head` y las tres capas MTP (39 tensores en `model_extra_tensors.safetensors`), de modo que la decodificacion especulativa MTP con 3 tokens funciona directamente en vLLM. El proceso se ejecuto en una NVIDIA RTX PRO 6000 Blackwell con CUDA 13.2 y PyTorch 2.14.

No se detallan en la informacion disponible los datos de entrenamiento del modelo base (composicion del dataset, numero de tokens, si hubo RLHF/DPO).

## Capacidades

- Conversion de documentos a DocLang: transforma imagenes de paginas en XML estructurado con layout, tablas, formulas y texto.
- OCR multilingue en 12 idiomas: en, zh, ja, ko, ar, de, es, fr, it, nl, pl, pt.
- Reconocimiento de layout con bounding-boxes de 512x512 codificados como tokens especiales.
- Reconocimiento de estructura de tablas.
- Reconocimiento de formulas matematicas.
- Generacion de texto conversacional (pipeline image-text-to-text).
- Decodificacion especulativa MTP con 3 tokens draft en vLLM para acelerar la inferencia.
- Compatible con endpoints OpenAI a traves de vLLM (`endpoints_compatible`).
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y multi-step reasoning: no disponible en la informacion proporcionada.
- Modo thinking explicito: no disponible (no se menciona en la model card).

## Casos de uso

- Digitalizacion masiva de archivos PDF escaneados: el modelo procesa cada pagina como imagen y devuelve DocLang que se deserializa a Markdown con `DocLangDocDeserializer`, permitiendo convertir lotes de documentos a texto estructurado con tablas y formulas preservadas.
- Extraccion de tablas financieras o cientificas: el reconocimiento de estructura de tablas y bounding-boxes permite reconstruir tablas complejas en formatos estructurados para su posterior analisis o carga en bases de datos.
- Conversion de papers academicos: la deteccion de formulas y layout facilita la extraccion de articulos cientificos a formatos legibles (Markdown, HTML) conservando la estructura de secciones y ecuaciones.
- Procesamiento de documentos multilingues: con soporte para 12 idiomas, es adecuado para pipelines de OCR en entornos corporativos con documentacion en espanol, aleman, frances, arabe, japones, etc.
- Despliegue en GPU de consumo: con un footprint de aproximadamente 2,67 GiB en vLLM, se puede servir en una RTX 4090 o similar para prototipos y entornos de desarrollo sin necesidad de hardware de datacenter.
- Servicio de parsing documental como API: gracias a la compatibilidad con endpoints OpenAI y a la configuracion de vLLM con `--api-server-count 8`, se puede exponer como servicio HTTP para integrarlo en aplicaciones de gestion documental.
- Preprocesado para RAG: la conversion de documentos a Markdown estructurado alimenta pipelines de retrieval-augmented generation con contenido limpio y con estructura preservada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card enlaza a un explorador de benchmarks externo (`https://docling.ai/benchmarks`) pero no incluye cifras concretas en el texto proporcionado.

## Requisitos de hardware

- VRAM estimada: aproximadamente 2,67 GiB para el modelo en vLLM; alrededor de 3,04 GiB en total incluyendo CUDA graphs.
- GPU recomendadas: NVIDIA RTX PRO 6000 Blackwell (hardware usado para la cuantizacion); cualquier GPU con al menos 4-6 GiB de VRAM libre deberia poder servirlo.
- Cabe en GPU de consumo: si, en RTX 3060 12 GB, RTX 4060 Ti, RTX 4070, RTX 4090 y similares.
- Opciones de despliegue: vLLM (recomendado, con MTP especulativo), Transformers (`AutoModelForImageTextToText`), kernels INC/GPTQ/Marlin para la variante auto-round y runtime compressed-tensors para la variante LLM-Compressor.
- Latencia y throughput: no disponibles en la informacion proporcionada; la decodificacion especulativa MTP con 3 tokens esta pensada para reducir la latencia en generacion de documentos largos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| JW-Hubs/granite-docling-v2-2b-AutoRound | 976M (repo cuantizado); 2,68B base | 16.384 | apache-2.0 | safetensors (auto-round/gptq) | Variante 4-bit con MTP en BF16 |
| ibm-granite/granite-docling-v2-2b | 2,68B | no disponible | apache-2.0 | safetensors BF16 | Modelo base sin cuantizar |
| JW-Hubs/granite-docling-v2-2b-LLM-Compressor | no disponible | no disponible | apache-2.0 | compressed-tensors (wint-a16) | Misma receta, export alternativo para vLLM |
| Otros VLM de parsing documental | no disponible | no disponible | no disponible | no disponible | No se dispone de datos de comparacion en la informacion proporcionada |

## Limitaciones y advertencias

- La cuantizacion INT4 puede degradar ligeramente la precision en OCR, bounding-boxes y estructura de tablas respecto al modelo base BF16, aunque la receta preserva vision, conector y MTP en BF16 para mitigarlo.
- Es imprescindible pasar `skip_special_tokens: False` en las llamadas: los tokens de estructura DocLang y de coordenadas son tokens especiales y su eliminacion deja texto plano sin estructura.
- El modelo esta especializado en documentos; su uso como chatbot general o para razonamiento abstracto no esta validado.
- Riesgo de alucinacion en la transcripcion de texto pequeno, tablas densas o formulas complejas, comun en modelos OCR/VLM.
- La longitud de contexto practica esta limitada a 16.384 tokens; documentos con muchas paginas deben procesarse pagina a pagina.
- El modelo tiene solo 25 descargas y 0 likes en el momento de la ficha, por lo que su validacion comunitaria es practicamente nula; conviene evaluar contra el modelo base antes de usarlo en produccion.
- La licencia apache-2.0 permite uso comercial, pero se recomienda verificar la licencia del modelo base y de los datos de entrenamiento originales.
- La model card cita versiones muy recientes de dependencias (`transformers>=5.23.0`, vLLM nightly, CUDA 13.2, PyTorch 2.14) que pueden no estar disponibles en todos los entornos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/JW-Hubs/granite-docling-v2-2b-AutoRound
- Modelo base: https://huggingface.co/ibm-granite/granite-docling-v2-2b
- Variante compressed-tensors: https://huggingface.co/JW-Hubs/granite-docling-v2-2b-LLM-Compressor
- Informe tecnico: https://arxiv.org/abs/2611.37727
- Explorador de benchmarks: https://docling.ai/benchmarks
- Repositorio Docling: https://github.com/docling-project/docling
- Repositorio Intel AutoRound: https://github.com/intel/auto-round
