# mradermacher/Nanonets-OCR2-1.5B-exp-GGUF

## Resumen

Nanonets-OCR2-1.5B-exp-GGUF es la version cuantizada en formato GGUF del modelo Nanonets-OCR2-1.5B-exp, un modelo multimodal de tipo image-to-text especializado en OCR, conversion de PDF a Markdown y respuesta visual a preguntas (VQA). El modelo original lo desarrolla Nanonets y esta version ha sido generada por mradermacher, un conocido proveedor de cuantizaciones GGUF para modelos open source.

El modelo cuenta con aproximadamente 982 millones de parametros de pesos completos en los metadatos del Hub (la denominacion "1.5B" corresponde al modelo base original) y esta disenado para tareas de extraccion de texto e interpretacion de documentos, con soporte multilingue. Su relevancia actual radica en que permite desplegar un sistema OCR multimodal en hardware modesto gracias a las cuantizaciones GGUF (desde 0,6 GB en Q2_K hasta 2,1 GB en f16), lo que facilita su integracion en pipelines locales sin depender de APIs en la nube.

La licencia Apache 2.0 permite uso comercial sin restricciones significativas, lo que lo convierte en una opcion atractiva para empresas que necesitan procesar documentos de forma privada y a bajo coste.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-to-text), no disponible el detalle exacto de la arquitectura interna |
| Parametros totales | 982.140.416 (segun metadatos del Hub; el modelo base se denomina 1.5B) |
| Parametros activos | no disponible (no es MoE segun la informacion disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16, mmproj-Q8_0, mmproj-f16 |
| Idiomas soportados | multilingue |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (safetensors en el modelo base) |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna del modelo base Nanonets-OCR2-1.5B-exp mas alla de su naturaleza multimodal de tipo image-to-text, orientada a tareas de OCR, conversion de PDF a Markdown y VQA. El pipeline declarado es image-to-text, lo que implica un codificador visual acoplado a un modelo de lenguaje que genera texto a partir de imagenes de documentos.

No se dispone de datos sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de RLHF o DPO. La unica innovacion tecnica documentada en esta ficha es la disponibilidad de cuantizaciones GGUF estaticas (generadas por mradermacher) y cuantizaciones con imatrix (weighted/imatrix quants) en un repositorio separado, lo que permite reducir el peso del modelo hasta 0,6 GB manteniendo un compromiso calidad/tamano ajustable. Tambien se incluyen ficheros mmproj (multi-modal supplement) necesarios para el procesamiento de imagenes en llama.cpp.

## Capacidades

- Reconocimiento optico de caracteres (OCR) sobre imagenes de documentos.
- Conversion de PDF a Markdown (pdf2markdown).
- Respuesta visual a preguntas (VQA) sobre imagenes y documentos.
- Generacion de texto a partir de imagenes (image-to-text).
- Soporte multilingue.
- Capacidad conversacional (tag conversational en el Hub).
- Compatible con endpoints (tag endpoints_compatible).
- No se documenta soporte explicito de tool calling, function calling ni modo thinking en la informacion disponible.
- No se documenta soporte de audio ni de video.

## Casos de uso

- Digitalizacion de facturas y recibos: el modelo puede extraer texto estructurado de imagenes de facturas y convertirlo a Markdown, facilitando la contabilidad automatizada en pequenas y medianas empresas que necesitan procesar documentos localmente sin enviar datos sensibles a la nube.
- Conversion de PDF escaneados a Markdown: util para equipos de documentacion que quieren migrar archivos PDF antiguos a formatos editables y versionables en Git, aprovechando la capacidad pdf2markdown del modelo.
- Extraccion de datos de formularios: en flujos de onboarding o tramitacion administrativa, el modelo puede leer formularios escaneados y devolver su contenido en texto estructurado para su posterior validacion.
- VQA sobre documentos tecnicos: investigadores y tecnicos pueden hacer preguntas sobre diagramas, graficos o tablas contenidos en imagenes, obteniendo respuestas en lenguaje natural sin necesidad de transcribir manualmente el contenido.
- Accesibilidad documental: conversion de documentos escaneados a texto legible por lectores de pantalla, mejorando la accesibilidad para personas con discapacidad visual.
- Procesamiento por lotes en hardware consumer: gracias a las cuantizaciones Q4_K_M (0,7 GB) y Q5_K_M (0,8 GB), el modelo puede ejecutarse en portatiles o estaciones de trabajo sin GPU dedicada mediante llama.cpp u Ollama, permitiendo automatizar la digitalizacion de archivos personales o de pequenos negocios.
- Preprocesado para pipelines RAG: extraer texto de documentos escaneados para alimentar bases de conocimiento vectoriales en sistemas de recuperacion aumentada, manteniendo la privacidad al ejecutarse en local.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia segun cuantizacion: aproximadamente 0,6 GB para Q2_K y Q3_K_S; 0,7 GB para Q4_K_S, Q4_K_M e IQ4_XS; 0,8 GB para Q5_K_S y Q5_K_M; 0,9 GB para Q6_K; 1,1 GB para Q8_0; 2,1 GB para f16. A estos valores hay que sumar el fichero mmproj (0,8 GB en Q8_0 o 1,4 GB en f16) para el procesamiento de imagenes.
- GPU recomendadas: no se especifican en la informacion disponible, pero por el tamano del modelo cabe en cualquier GPU consumer moderna (RTX 3060, RTX 4060, RTX 4090) e incluso en CPU con suficiente RAM.
- Cabe en GPU consumer: si, en practicamente cualquier GPU consumer actual gracias a las cuantizaciones de menos de 1 GB.
- Opciones de despliegue: llama.cpp y Ollama son los entornos naturales para GGUF; tambien es compatible con endpoints (tag endpoints_compatible) y con transformers para el modelo base.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| Nanonets-OCR2-1.5B-exp-GGUF (este) | 982M (metadatos) | no disponible | Apache 2.0 | GGUF | Hugging Face |
| Nanonets-OCR2-1.5B-exp (base) | 1.5B (denominacion) | no disponible | Apache 2.0 | safetensors | Hugging Face |
| Nanonets-OCR2-1.5B-exp-i1-GGUF | 982M (metadatos) | no disponible | Apache 2.0 | GGUF con imatrix | Hugging Face |

No se dispone de datos de benchmarks ni de otros modelos OCR comparables en la informacion proporcionada, por lo que no es posible establecer una comparativa de rendimiento con alternativas como Donut, Florence-2 o similares.

## Limitaciones y advertencias

- No se documentan sesgos conocidos en la informacion disponible, pero al ser un modelo multilingue entrenado con datos no especificados, pueden existir sesgos linguisticos o culturales no declarados.
- Riesgo de alucinacion: como todo modelo generativo, puede producir texto que no aparece realmente en la imagen, especialmente en documentos de baja calidad o con tipografias poco legibles.
- Limitaciones de contexto e idioma: la longitud de contexto no esta documentada y el soporte multilingue no detalla que idiomas concretos estan cubiertos ni con que calidad.
- Restricciones de licencia: Apache 2.0 permite uso comercial, modificacion y redistribucion sin obligacion de compartir mejoras, pero conviene revisar las condiciones del modelo base original por si anade restricciones adicionales.
- Caveat para produccion: las cuantizaciones de baja precision (Q2_K, Q3_K_S, Q3_K_M) pueden degradar notablemente la calidad del OCR; para produccion se recomienda Q4_K_M o superior. Ademas, es necesario descargar el fichero mmproj correspondiente para que el procesamiento de imagenes funcione en llama.cpp.
- El modelo esta marcado como "exp" (experimental) en su denominacion, lo que sugiere que puede no ser una version final estable.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/Nanonets-OCR2-1.5B-exp-GGUF
- Modelo base: https://huggingface.co/nanonets/Nanonets-OCR2-1.5B-exp
- Cuantizaciones con imatrix: https://huggingface.co/mradermacher/Nanonets-OCR2-1.5B-exp-i1-GGUF
- Pagina de resumen del modelo: https://hf.tst.eu/model#Nanonets-OCR2-1.5B-exp-GGUF
- FAQ y solicitudes de modelos: https://huggingface.co/mradermacher/model_requests
- Grafica de comparacion de cuantizaciones: https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizaciones de Artefact2: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Ejemplo de README de TheBloke para uso de GGUF: https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
