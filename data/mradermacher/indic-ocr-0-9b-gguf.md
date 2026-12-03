# mradermacher/indic-ocr-0.9b-GGUF

## Resumen

indic-ocr-0.9b es un modelo especializado en reconocimiento óptico de caracteres (OCR) para textos impresos en lenguas de la India, desarrollado originalmente por altslate y distribuido en formato GGUF por mradermacher. El modelo está construido sobre la base de PaddleOCR-VL y está orientado a la extracción de texto de documentos, incluyendo escrituras complejas como meetei-mayek y ol-chiki. Cubre 23 lenguas, entre ellas asamés, bengalí, hindi, tamil, telugu, urdu y sánscrito, además del inglés.

El repositorio cuantizado que nos ocupa ofrece 12 variantes GGUF de entre 0,3 GB y 1,0 GB, lo que permite ejecutar el modelo en hardware de consumo con un coste de almacenamiento muy reducido. Aunque la etiqueta del modelo indica "0.9b", los pesos reales en safetensors suman 466.654.208 parámetros, un dato relevante para dimensionar los recursos de inferencia.

Su relevancia actual radica en la escasez de modelos OCR abiertos con cobertura amplia de lenguas indias y en la disponibilidad de cuantizaciones ligeras que facilitan el despliegue local en pipelines de digitalización documental sin depender de servicios en la nube.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (basado en PaddleOCR-VL) |
| Parametros totales | 466.654.208 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16 |
| Idiomas soportados | as, bn, brx, doi, en, gu, hi, kn, ks, kok, mai, ml, mni, mr, ne, or, pa, sa, sat, sd, ta, te, ur |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (repositorio cuantizado); safetensors en el modelo base |

## Arquitectura y entrenamiento

No se dispone de informacion detallada sobre la arquitectura interna en la informacion proporcionada. El modelo base es altslate/indic-ocr-0.9b, etiquetado con PaddleOCR-VL, lo que sugiere una arquitectura de tipo vision-language orientada a OCR. No se especifican el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO.

El repositorio cuantizado de mradermacher contiene exclusivamente cuantizaciones estaticas generadas con llama.cpp a partir del modelo base en formato Hugging Face. No se han publicado cuantizaciones ponderadas o con imatrix en el momento de la consulta.

## Capacidades

- Reconocimiento de texto impreso en documentos para 23 lenguas indias e ingles.
- Cobertura de escrituras complejas como meetei-mayek y ol-chiki, poco frecuentes en modelos OCR generales.
- Extraccion de texto de imagenes de documentos (OCR de texto impreso).
- Soporte multilingue amplio dentro del subcontinente indio: asamés, bengalí, bodo, dogri, guyaratí, hindi, kannada, cachemir, konkani, maithili, malabar, manipuri, marathi, nepalí, oriya, punyabí, sánscrito, santali, sindhi, tamil, telugu y urdu.
- Etiquetado como modelo conversacional en Hugging Face, lo que sugiere interfaz de tipo chat.
- No se documentan capacidades de tool calling, agentes, vision general, audio ni modo de razonamiento extendido.

## Casos de uso

- Digitalizacion de archivos administrativos indios: el modelo puede procesar documentos escaneados en hindi, bengalí o tamil y extraer el texto para su indexacion en sistemas de gestion documental, gracias a su cobertura de 23 lenguas.
- Procesamiento de formularios y facturas multilingues: en entornos con documentacion en varias lenguas indias, el modelo permite un unico pipeline OCR en lugar de multiples motores por idioma.
- Digitalizacion de prensa historica regional: periodicos y revistas en escrituras como ol-chiki o meetei-mayek pueden convertirse a texto plano para archivos digitales y busqueda full-text.
- Extraccion de texto en aplicaciones de accesibilidad: conversion de imagenes de documentos a texto legible por lectores de pantalla en lenguas indias minoritarias.
- Pipelines de investigacion linguistica: generacion de corpus textuales a partir de material impreso en lenguas con pocos recursos digitales, como santali o konkani.
- Despliegue en entornos con hardware limitado: las cuantizaciones Q4_K_S y Q4_K_M (0,4 GB) permiten ejecutar OCR local en portatiles o dispositivos edge sin GPU dedicada, util para oficinas sin infraestructura cloud.
- Preprocesamiento para sistemas RAG: extraccion de texto de PDFs e imagenes escaneadas antes de la vectorizacion en bases de conocimiento multilingues.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: entre 0,3 GB (Q2_K) y 1,0 GB (f16) solo para los pesos; el consumo real dependera del contexto y del backend.
- Las cuantizaciones Q4_K_S y Q4_K_M (0,4 GB) son las recomendadas por el autor por su equilibrio entre velocidad y calidad.
- Cabe holgadamente en GPUs de consumo: RTX 3060, RTX 4060, RTX 4090, e incluso en GPUs integradas con suficiente memoria compartida.
- Despliegue via llama.cpp u Ollama para los ficheros GGUF; el modelo base en safetensors requiere transformers.
- No se dispone de datos de latencia ni throughput en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| indic-ocr-0.9b (este) | 466.654.208 | no disponible | 23 lenguas indias + en | Apache 2.0 | GGUF, safetensors |
| PaddleOCR (general) | no disponible | no disponible | multilingue general | Apache 2.0 | varios |
| Tesseract OCR | no disponible | no disponible | amplio, con paquetes por idioma | Apache 2.0 | binario |

No se dispone de datos de rendimiento comparativo entre estos modelos en la informacion proporcionada. La ventaja diferencial de indic-ocr-0.9b frente a Tesseract es la cobertura integrada de escrituras indias complejas en un unico modelo, mientras que Tesseract requiere paquetes de idioma independientes y tiene soporte limitado para algunas de estas escrituras.

## Limitaciones y advertencias

- El modelo esta especializado en OCR de texto impreso; no se documentan capacidades para texto manuscrito.
- No se han publicado datos sobre sesgos, tasas de alucinacion ni evaluacion de calidad por idioma.
- La cobertura de lenguas es amplia pero desigual; lenguas con pocos recursos como santali o bodo pueden tener un rendimiento inferior.
- Aunque la licencia es Apache 2.0 y permite uso comercial, conviene verificar las condiciones del modelo base altslate/indic-ocr-0.9b y de PaddleOCR-VL.
- Las cuantizaciones de menor tamano (Q2_K, Q3_K_S) pueden degradar la calidad del OCR; el autor recomienda Q4_K_S o superiores.
- No se dispone de informacion sobre la longitud de contexto, lo que limita la planificacion de documentos de gran tamano.
- El repositorio cuantizado no incluye cuantizaciones ponderadas con imatrix, que suelen ofrecer mejor calidad por bit.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/indic-ocr-0.9b-GGUF
- Modelo base: https://huggingface.co/altslate/indic-ocr-0.9b
- Pagina de descargas del autor: https://hf.tst.eu/model#indic-ocr-0.9b-GGUF
- Solicitudes de cuantizacion: https://huggingface.co/mradermacher/model_requests
- Referencia de uso de GGUF: https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Analisis de tipos de cuantizacion: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
