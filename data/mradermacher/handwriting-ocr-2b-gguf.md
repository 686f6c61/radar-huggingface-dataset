# mradermacher/handwriting-ocr-2b-GGUF

## Resumen

`handwriting-ocr-2b-GGUF` es una coleccion de cuantizaciones en formato GGUF del modelo `TechDCrypt/handwriting-ocr-2b`, publicada por el usuario mradermacher. El modelo base es un sistema multimodal especializado en reconocimiento optico de caracteres (OCR) sobre texto manuscrito, orientado a tareas de document AI. Con aproximadamente 1.720 millones de parametros, esta disenado para ejecutarse en hardware modesto mediante llama.cpp y otras herramientas compatibles con GGUF.

La relevancia de esta publicacion radica en que facilita el despliegue local del modelo en entornos sin GPU de gran capacidad, ofreciendo cuantizaciones desde Q2_K (0,9 GB) hasta f16 (3,5 GB), ademas de los ficheros mmproj necesarios para el procesamiento multimodal de imagenes. El modelo esta etiquetado como conversacional y compatible con endpoints, lo que sugiere su uso en pipelines de extraccion de texto de documentos escaneados o fotografias de manuscritos.

La informacion disponible sobre el modelo base es limitada: no se detallan la arquitectura interna, el dataset de entrenamiento ni los resultados de benchmarks. Esta ficha recoge exclusivamente los datos verificables presentes en la model card y los metadatos del Hub.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (multimodal, segun los ficheros mmproj incluidos) |
| Parametros totales | 1.720.574.976 (~1,72 B) |
| Parametros activos | no disponible (no es MoE segun los datos disponibles) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16; mmproj en Q8_0 y f16 |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (llama.cpp); modelo base en transformers |
| Tamano del repo | 17,2 GB |
| Modelo base | TechDCrypt/handwriting-ocr-2b |
| Cuantizado por | mradermacher |

## Arquitectura y entrenamiento

No se dispone de informacion detallada sobre la arquitectura del modelo base `TechDCrypt/handwriting-ocr-2b`. Los metadatos del Hub indican que es un modelo multimodal (los ficheros `mmproj` son suplementos multimodales necesarios para procesar imagenes en llama.cpp), con aproximadamente 1.720 millones de parametros y libreria `transformers`. La presencia de un proyector multimodal sugiere un diseno tipo vision-language model con un encoder de vision acoplado a un modelo de lenguaje, pero no se especifican detalles como el tipo de encoder visual, la longitud de contexto ni la composicion del dataset de entrenamiento.

Tampoco se documenta si el entrenamiento incluyo tecnicas de RLHF, DPO u otras fases de alineacion, ni el numero de tokens utilizados. La model card de la cuantizacion no aporta informacion adicional sobre el proceso de entrenamiento del modelo original. Las cuantizaciones publicadas son estaticas (sin imatrix), y el autor indica que las cuantizaciones ponderadas con imatrix no estan disponibles en el momento de la publicacion.

## Capacidades

- Reconocimiento de texto manuscrito (handwritten text recognition) en imagenes y documentos escaneados.
- OCR general orientado a document AI.
- Procesamiento multimodal de imagenes mediante los ficheros `mmproj` (Q8_0 y f16).
- Generacion de texto conversacional (etiqueta `conversational` en el Hub).
- Compatibilidad con endpoints (etiqueta `endpoints_compatible`).
- Soporte de inferencia local via llama.cpp y herramientas derivadas.
- Capacidades multilingues: limitadas al ingles segun la etiqueta `language: en`.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso ni modos de pensamiento extendido.

## Casos de uso

- Digitalizacion de archivos historicos manuscritos: el modelo puede procesar imagenes de documentos escaneados y extraer el texto en ingles, integrándose en pipelines de digitalizacion masiva que corren en servidores sin GPU dedicada gracias a las cuantizaciones Q4_K_S o Q4_K_M (1,2 GB).
- Extraccion de formularios manuscritos en entornos sanitarios o administrativos: con la cuantizacion Q8_0 (1,9 GB) se puede desplegar en equipos de oficina para convertir formularios rellenados a mano en texto estructurado, manteniendo los datos en local por requisitos de privacidad.
- Automatizacion de transcripcion de notas de campo: investigadores o tecnicos que toman notas manuscritas pueden usar el modelo en un portatil con llama.cpp para transcribir fotografias de cuadernos sin conexion a servicios en la nube.
- Procesamiento por lotes de correspondencia manuscrita: el modelo puede integrarse en un pipeline que recorra un directorio de imagenes y genere transcripciones, usando la cuantizacion f16 (3,5 GB) si se dispone de GPU con suficiente VRAM para maximizar la calidad.
- Aplicaciones de accesibilidad: conversion de texto manuscrito en imagenes a texto digital legible por lectores de pantalla, ejecutandose localmente en dispositivos con recursos limitados mediante Q3_K_M o Q4_K_S.
- Prototipado rapido de sistemas de document AI: desarrolladores que evaluan modelos OCR pueden descargar las cuantizaciones ligeras (Q2_K de 0,9 GB) para pruebas iniciales antes de decidir si adoptan el modelo base completo en transformers.
- Integracion en aplicaciones de escritorio con llama.cpp: al ser GGUF, el modelo puede embeberse en aplicaciones nativas que necesiten OCR manuscrito sin dependencias de red.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: entre 1 GB (Q2_K) y 4 GB (f16) para los pesos del modelo, mas el proyector multimodal (0,5 GB en Q8_0 o 0,9 GB en f16) y el espacio para el contexto KV.
- GPU recomendadas: cualquier GPU consumer con 4-6 GB de VRAM es suficiente para las cuantizaciones Q4_K_M o Q5_K_M; para f16 se recomienda al menos 6-8 GB. GPUs de datacenter como A100 o H100 no son necesarias y estarian sobredimensionadas.
- Cabe en GPU consumer: si, en tarjetas como RTX 3060 (12 GB), RTX 4060 (8 GB), RTX 4090 (24 GB) o incluso GPUs integradas con suficiente memoria compartida para cuantizaciones bajas.
- Opciones de despliegue: llama.cpp (formato nativo GGUF), Ollama (si se importa el GGUF), y cualquier runtime compatible con GGUF como llama-cpp-python. El modelo base puede usarse con transformers.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

No se dispone de datos de rendimiento del modelo que permitan una comparativa cuantitativa fiable. A continuacion se comparan caracteristicas estructurales con alternativas conocidas de OCR manuscrito de tamano similar:

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| handwriting-ocr-2b-GGUF | ~1,72 B | no disponible | Apache 2.0 | GGUF | Especializado en OCR manuscrito en ingles |
| TrOCR (Microsoft) | ~334 M (base) / ~558 M (large) | no disponible | MIT | PyTorch / ONNX | OCR manuscrito e impreso, sin cuantizaciones GGUF oficiales |
| Florence-2 (Microsoft) | ~232 M / ~771 M | no disponible | MIT | safetensors | Vision-language general con tareas OCR, no especifico de manuscrito |
| GOT-OCR2.0 | ~580 M | no disponible | Apache 2.0 | safetensors | OCR general multimodal, no especifico de manuscrito |

La comparativa es estructural: no se dispone de metricas de precision (CER/WER) para el modelo evaluado que permitan comparar su calidad frente a estas alternativas.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la informacion proporcionada; al estar entrenado solo en ingles, el rendimiento en otros idiomas sera previsiblemente pobre o nulo.
- Riesgo de alucinacion: los modelos OCR multimodales pueden generar texto plausible que no aparece en la imagen; no se han publicado evaluaciones de fidelidad de transcripcion.
- Limitaciones de contexto o idioma: solo ingles (`language: en`); no se documenta la longitud de contexto maxima.
- Restricciones de licencia: Apache 2.0 permite uso comercial, modificacion y redistribucion con atribucion; sin embargo, debe verificarse la licencia del modelo base `TechDCrypt/handwriting-ocr-2b` antes de uso en produccion.
- Caveats para produccion: las cuantizaciones por debajo de Q4 pueden degradar notablemente la precision del OCR; se recomienda Q4_K_M o superior para tareas reales. Las cuantizaciones imatrix no estan disponibles, lo que puede afectar a la calidad de las cuantizaciones bajas. El modelo tiene 0 descargas y 0 likes en el momento de la consulta, por lo que carece de validacion comunitaria. La model card no documenta la arquitectura ni el dataset, lo que dificulta evaluar su robustez.
- Los ficheros `mmproj` son imprescindibles para el procesamiento de imagenes; sin ellos, el modelo no puede realizar OCR.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/handwriting-ocr-2b-GGUF
- Modelo base: https://huggingface.co/TechDCrypt/handwriting-ocr-2b
- Pagina de descargas del autor: https://hf.tst.eu/model#handwriting-ocr-2b-GGUF
- FAQ y solicitudes de cuantizacion: https://huggingface.co/mradermacher/model_requests
- Grafica comparativa de cuantizaciones (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizaciones (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Ejemplo de uso de GGUF (README de TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
