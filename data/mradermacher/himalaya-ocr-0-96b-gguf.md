# mradermacher/himalaya-ocr-0.96b-GGUF

## Resumen

Himalaya OCR 0.96b es un modelo vision-language especializado en reconocimiento optico de caracteres (OCR) para nepalí y escritura devanagari, desarrollado por himalaya-ai. Resuelve un problema concreto y poco cubierto por los modelos generalistas: la digitalizacion fiable de documentos en nepalí, un idioma con escasa representacion en los pipelines OCR comerciales. El modelo combina un codificador visual con un decodificador de lenguaje para transcribir texto directamente desde imagenes de documentos.

Esta ficha corresponde a la version cuantizada en GGUF publicada por mradermacher, que permite ejecutar el modelo en hardware modesto. El modelo base tiene 466.654.208 parametros (aproximadamente 0,47B, pese al "0.96b" del nombre comercial) y se distribuye bajo licencia Apache 2.0, lo que facilita su uso comercial. El repositorio GGUF ocupa 4,4 GB e incluye cuantizaciones desde Q2_K hasta f16.

La relevancia actual del modelo radica en su tamano reducido (cabe en GPU de consumo) y su enfoque en un nicho linguistico desatendido. No es un modelo de proposito general: es una herramienta de OCR bilingue nepalí-ingles pensada para integrarse en pipelines de digitalizacion documental.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | vision-language (transformers); detalles internos no disponibles |
| Parametros totales | 466.654.208 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16 |
| Idiomas soportados | nepalí (ne), ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (version cuantizada); safetensors en el modelo base |

## Arquitectura y entrenamiento

El modelo es de tipo vision-language segun los tags del repositorio, orientado a tareas de OCR y procesamiento de documentos. No se dispone de informacion detallada sobre la arquitectura interna (numero de capas, dimension del codificador visual, mecanismo de atencion) ni sobre el proceso de entrenamiento: numero de tokens, composicion del dataset, uso de RLHF o DPO, o innovaciones tecnicas especificas. La model card del repositorio GGUF es una plantilla generica de cuantizacion de mradermacher y no aporta detalles del entrenamiento original.

La informacion disponible se limita a los metadatos: modelo base himalaya-ai/himalaya-ocr-0.96b, libreria transformers, y conversion a GGUF mediante cuantizacion estatica (quantize_version 2, output_tensor_quantised 1, convert_type hf). No se han publicado cuantizaciones ponderadas/imatrix para este modelo segun la model card.

## Capacidades

- Reconocimiento optico de caracteres (OCR) sobre imagenes de documentos.
- Transcripcion de texto en nepalí y escritura devanagari.
- Procesamiento bilingue nepalí-ingles.
- Modalidad conversacional (tag conversational en el repositorio).
- Compatibilidad con endpoints (tag endpoints_compatible).
- Capacidades de generacion de texto derivadas del decodificador de lenguaje del modelo vision-language.
- No hay evidencia de soporte de tool calling, function calling, agentes multi-paso, vision general (mas alla de OCR), audio ni modo thinking.

## Casos de uso

- Digitalizacion de documentos en nepalí: el modelo transcribe imagenes de documentos escaneados o fotografias a texto editable, cubriendo un idioma con poca representacion en herramientas OCR comerciales.
- Archivo y preservacion digital: conversion de fondos documentales en devanagari a texto indexable, con la ventaja de ejecutarse en hardware local sin enviar documentos sensibles a servicios en la nube.
- Procesamiento de formularios y tramites administrativos nepaleses: extraccion de texto de documentos oficiales para su posterior validacion o volcado a bases de datos.
- Digitalizacion de prensa y publicaciones: transcripcion de periodicos o revistas en nepalí para construir corpus textuales o archivos consultables.
- Investigacion linguistica y NLP de bajos recursos: generacion de corpus en nepalí a partir de material impreso para entrenar o evaluar otros modelos.
- Digitalizacion bilingue de documentacion tecnica o academica: manejo de documentos que mezclan nepalí e ingles, habitual en contextos educativos y administrativos nepaleses.
- Despliegue en entornos con recursos limitados: al ocupar entre 0,3 y 0,6 GB en cuantizaciones habituales, puede ejecutarse en portatiles o servidores modestos mediante llama.cpp u Ollama.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: entre 0,3 y 0,6 GB para cuantizaciones Q2_K a Q8_0; aproximadamente 1,0 GB para f16. El codificador visual anade overhead adicional no cuantificado en el mismo rango.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM es suficiente; RTX 3060, RTX 4090, A100 o H100 funcionan sin problema, aunque el modelo esta sobredimensionado para GPUs de gama alta.
- Cabe holgadamente en GPU de consumo: si, en practicamente cualquier GPU moderna e incluso en CPU.
- Opciones de despliegue: llama.cpp y Ollama para los GGUF; vLLM o TGI requeririan los pesos safetensors del modelo base. La model card menciona compatibilidad con endpoints.
- Latencia y throughput: no disponibles en la informacion proporcionada. Por el tamano (0,47B parametros) se espera una latencia baja, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas OCR | Licencia | Formato |
|---|---|---|---|---|---|
| Himalaya OCR 0.96b (esta ficha) | 466,7M | no disponible | nepalí, ingles | Apache 2.0 | GGUF, safetensors |
| Modelos OCR generalistas tipo Tesseract | no disponible | no disponible | multilingue | Apache 2.0 | binario |
| Modelos vision-language generalistas (p. ej. familia Qwen-VL) | varios miles de millones | no disponible | multilingue | variable | safetensors, GGUF |

No se dispone de datos de rendimiento comparativo publicado para este modelo frente a alternativas. La comparativa se limita a caracteristicas estructurales; no se deben extraer conclusiones de calidad sin benchmarks.

## Limitaciones y advertencias

- Modelo de nicho: solo cubre nepalí e ingles; no es adecuado para OCR en castellano ni en otros idiomas.
- Sin datos de benchmarks publicados: no hay evidencia cuantitativa de su precision frente a alternativas, por lo que conviene evaluarlo en el dominio concreto antes de produccion.
- Riesgo de alucinacion inherente a los modelos generativos: puede producir texto plausible que no aparece en la imagen, especialmente en documentos degradados o con cuantizaciones agresivas (Q2_K, Q3_K_S).
- Las cuantizaciones bajas (Q2_K, Q3_K_S, Q3_K_M) pueden degradar la calidad del OCR; se recomienda Q4_K_M o superior para produccion.
- No hay informacion sobre sesgos, limites de contexto ni robustez ante distintos tipos de documento (manuscrito, tablas, formulas).
- Licencia Apache 2.0: permite uso comercial, pero conviene revisar los terminos del modelo base himalaya-ai/himalaya-ocr-0.96b por si anaden condiciones adicionales.
- El repositorio GGUF no incluye cuantizaciones ponderadas/imatrix, lo que puede afectar ligeramente a la calidad frente a versiones optimizadas.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/himalaya-ocr-0.96b-GGUF
- Modelo base: https://huggingface.co/himalaya-ai/himalaya-ocr-0.96b
- Pagina de descargas del cuantizador: https://hf.tst.eu/model#himalaya-ocr-0.96b-GGUF
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Solicitudes de cuantizacion: https://huggingface.co/mradermacher/model_requests
- Grafica comparativa de cuantizaciones (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizaciones (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
