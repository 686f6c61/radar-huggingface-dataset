# mowly-ai/mowly-veil

## Resumen
Mowly Veil (portugués) v1.1 es un clasificador de tokens de 27 MB desarrollado por Mowly (mowly.ai) que detecta datos personales en documentos jurídicos en portugués, como sentencias, contratos, correos electrónicos, poderes notariales y escritos procesales, incluidos PDF escaneados y texto mal formateado. Su objetivo es permitir la seudonimización de documentos en el propio dispositivo del usuario, sin enviar el contenido a servicios externos. Se distribuye en formato ONNX compatible con transformers.js, lo que permite ejecutarlo en navegador (WASM o WebGPU) o en Node.js.

El modelo se basa en `nreimers/mMiniLMv2-L6-H384-distilled-from-XLMR-Large` y se ha entrenado exclusivamente con documentos sintéticos, sin etiquetado manual de documentos reales ni uso de datos personales reales en el entrenamiento. La versión 1.1 amplía la cobertura de tipos documentales (contratos, correos, poderes y escritos) y de texto degradado por OCR, y sustituye el archivo de 4 bits de la primera versión por un archivo de 8 bits de 27 MB que funciona en navegadores con backend WASM.

La relevancia actual radica en su orientación a cumplimiento del RGPD en el ámbito jurídico portugués: con un modelo pequeño ejecutable localmente, reduce la exposición de datos personales antes de compartir o enviar documentos a terceros. En el conjunto de prueba con 150 sentencias reales de Portugal y Macao deja sin enmascarar el 0,56 % de los datos personales; en un conjunto sintético de 158 documentos de otros tipos, el 1,95 %.

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (basado en `nreimers/mMiniLMv2-L6-H384-distilled-from-XLMR-Large`, destilado de XLM-R Large; clasificacion de tokens) |
| Parametros totales | no disponible (tamano del archivo cuantizado: 27 MB) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 8 bits (archivo publicado `onnx/model_quantized.onnx`, 27 MB); la version 1 publico un archivo de 4 bits de 14,5 MB con menor precision y problemas de carga en WASM |
| Idiomas soportados | portugues (pt) |
| Licencia | apache-2.0 |
| Formato de pesos | ONNX (compatible con transformers.js); repo de 0,2 GB |

## Arquitectura y entrenamiento
El modelo es un clasificador de tokens basado en un transformer destilado de XLM-R Large mediante MiniLMv2, con 6 capas y dimension oculta de 384 segun la nomenclatura del modelo base (`mMiniLMv2-L6-H384-distilled-from-XLMR-Large`). Emite etiquetas BIOES sobre 14 tipos de entidad: `PERSON`, `ORGANIZATION`, `ADDRESS`, `EMAIL`, `PHONE`, `DATE` (nacimiento, fallecimiento, matrimonio), `ID_NUMBER`, `FISCAL_NUMBER`, `FINANCIAL`, `CREDIT_CARD_NUMBER`, `LEGAL_ID` (numeros de caso y registro), `LICENCE_PLATE`, `PROFESSIONAL_LICENCE` y `URL`. No se consideran datos personales bajo este esquema los tribunales, organismos publicos, leyes ni fechas de actos procesales.

El entrenamiento se realizo unicamente con documentos sinteticos: ningun documento real fue etiquetado manualmente y no se usaron datos personales reales. La version 1.1 incorpora contratos, correos electronicos, poderes notariales y escritos procesales, ademas de texto "sucio" con errores de OCR procedentes de PDF escaneados, mayusculas, saltos de linea forzados, cabeceras de pagina y tablas. La etiqueta `MEDICAL` existe en el mapa de etiquetas por compatibilidad, pero no se entreno en esta version y debe ignorarse. No se dispone de informacion sobre volumen de tokens, composicion detallada del dataset ni uso de RLHF o DPO.

## Capacidades
- Deteccion y clasificacion de entidades personales en texto juridico en portugues con etiquetas BIOES sobre 14 tipos.
- Seudonimizacion y anonimizacion local de documentos antes de compartirlos o enviarlos a servicios externos.
- Robustez frente a texto degradado por OCR, mayusculas, saltos de linea, cabeceras de pagina y tablas.
- Ejecucion en navegador (WASM o WebGPU) y en Node.js mediante transformers.js.
- Procesamiento de sentencias, contratos, correos electronicos, poderes notariales y escritos procesales.
- Sin soporte de tool calling ni de agentes: es un pipeline de `token-classification`.
- Sin capacidades de generacion de texto, razonamiento, codigo, matematicas, vision ni audio.
- Sin soporte de datos de salud ni de idiomas distintos del portugues en esta version.

## Casos de uso
- Seudonimizacion en navegador antes de compartir un documento: el modelo se carga con `dtype: "q8"` y sustituye nombres, NIF, direcciones y numeros de caso en el propio equipo del usuario, evitando el envio del texto a servidores externos.
- Revision de contratos en un despacho: con un archivo de 27 MB y ejecucion local, se marcan partes, direcciones, correos y datos fiscales antes de enviar el contrato a clientes o a plataformas de firma.
- Preprocesado de sentencias para publicacion o analisis: permite enmascarar datos de las partes en decisiones judiciales antes de incorporarlas a un corpus de investigacion o a un sistema de busqueda documental.
- Cumplimiento del RGPD en flujos de correo juridico: el modelo detecta correos, telefonos, direcciones y numeros de identificacion en mensajes antes de reenviarlos a terceros o de almacenarlos en sistemas externos.
- Tramitacion de poderes notariales y escritos procesales: al cubrir formatos degradados por OCR y tablas, resulta adecuado para documentos escaneados que llegan con maquetacion irregular.
- Integracion en un pipeline de CI o backend Node.js: mediante transformers.js se puede automatizar la deteccion de datos personales en documentos generados o recibidos, con revision humana posterior en documentos sensibles.
- Filtrado previo de documentacion para entornos de desarrollo o pruebas: permite sustituir datos personales antes de usar documentos juridicos como material de ejemplo en sistemas o demos.

## Benchmarks y rendimiento
Las metricas publicadas son tasas a nivel de caracter sobre datos de las partes, con intervalos bootstrap del 95 % sobre documentos. Se miden sobre el archivo publicado de 8 bits (`onnx/model_quantized.onnx`).

Sentencias judiciales (`court_pt_test_v5`, 150 decisiones recientes: 100 de Portugal, DGSI; 50 de Macao en portugues):

| Sistema | Datos personales sin enmascarar | Otro texto enmascarado |
|---|---|---|
| Mowly Veil v1.1 (archivo publicado, 8 bits) | 0,56 % [0,15–1,12] | 0,93 % [0,71–1,16] |
| Mowly Veil v1 (archivo publicado, 4 bits) | 2,32 % [0,55–4,96] | 0,84 % [0,65–1,03] |
| Microsoft Presidio (spaCy pt_core_news_lg) | 10,65 % | 8,83 % |
| spaCy pt_core_news_lg | 11,06 % | 7,53 % |
| GLiNER multi PII v1 | 11,83 % | 4,50 % |
| newmean | 13,14 % | 3,49 % |

Otros documentos juridicos (`v10_test`, 158 contratos, correos, poderes y escritos sinteticos en portugues europeo; 130 degradados con OCR de Apple Vision y Tesseract, mayusculas y lineas cortadas; 83 con tablas):

| Sistema | Datos personales sin enmascarar | Otro texto enmascarado |
|---|---|---|
| Mowly Veil v1.1 (archivo publicado, 8 bits) | 1,95 % [1,61–2,33] | 0,22 % [0,16–0,29] |
| Mowly Veil v1 (archivo publicado, 4 bits) | 2,93 % [2,47–3,44] | 0,50 % [0,39–0,63] |
| GLiNER multi PII v1 | 26,75 % | 2,77 % |
| newmean | 18,16 % | 1,76 % |
| Microsoft Presidio (spaCy pt_core_news_lg) | 41,25 % | 10,55 % |
| spaCy pt_core_news_lg | 58,32 % | 10,29 % |

Pruebas secundarias de sentencias (falsos negativos / enmascarado excesivo): `test_v4` (150 decisiones) 2,99 % / 0,89 %; `test_v3` (148) 1,91 % / 0,87 %. En `test_v4` la diferencia de tasa de omision frente a GLiNER y Presidio no es estadisticamente significativa; el enmascarado excesivo de estos si lo es. Recuperacion de entidades: 99,6 % en la prueba de sentencias (1.029 de 1.033) y 98,6 % en `v10_test` (4.112 de 4.169); el tipo mas debil son los nombres de organizacion (92,3 % en `v10_test`).

## Requisitos de hardware
- VRAM estimada para inferencia: el archivo publicado ocupa 27 MB en 8 bits; el modelo base destilado de 6 capas y 384 de dimension oculta puede ejecutarse en CPU, WebAssembly y WebGPU.
- GPU recomendadas: no se especifican; al ser un modelo de 27 MB, cualquier GPU consumer moderna sirve para acelerar la inferencia, y tambien es viable en CPU.
- Cabe en GPU consumer: si, practicamente en cualquier GPU moderna o integrada, y en el propio navegador con WASM o WebGPU.
- Opciones de despliegue: transformers.js (navegador y Node.js) con ONNX Runtime Web; el repositorio incluye pesos ONNX. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.
- Nota de compatibilidad: el archivo de 4 bits de la primera version no cargaba en navegadores con backend WASM porque usaba un operador no implementado en onnxruntime-web; el archivo publicado de 8 bits si carga.

## Comparativa con modelos similares
| Modelo | Tipo | Idiomas | Licencia | Resultado en sentencias (datos sin enmascarar) | Resultado en v10_test (datos sin enmascarar) |
|---|---|---|---|---|---|
| Mowly Veil v1.1 (8 bits) | Clasificador de tokens | Portugues | Apache 2.0 | 0,56 % | 1,95 % |
| Microsoft Presidio (spaCy pt_core_news_lg) | Pipeline de deteccion PII | Multi/portugues | Segun componentes (no disponible en la informacion) | 10,65 % | 41,25 % |
| spaCy pt_core_news_lg | NER | Portugues | No disponible en la informacion | 11,06 % | 58,32 % |
| GLiNER multi PII v1 | NER de proposito general | Multiple | No disponible en la informacion | 11,83 % | 26,75 % |
| newmean | No disponible | No disponible | No disponible | 13,14 % | 18,16 % |

## Limitaciones y advertencias
- Cobertura limitada al portugues: no soporta otros idiomas en esta version.
- No detecta datos de salud ni lesiones, enfermedades o tratamientos; la etiqueta `MEDICAL` esta en el mapa pero no se entreno y debe ignorarse.
- Los documentos sensibles requieren revision humana de la salida antes de compartirlos.
- El tipo de entidad con peor recuperacion son los nombres de organizacion (92,3 % en `v10_test`).
- El conjunto de pruebas `v10_test` es sintetico y elaborado por el mismo equipo, por lo que mide robustez de formato, no rendimiento real.
- El conjunto `court_pt_test_v5` ya se uso para medir la primera version, por lo que no es un conjunto intacto.
- Las tasas de fuga de datos personales no son cero (0,56 % en sentencias, 1,95 % en otros documentos): existe riesgo de dejar datos sin enmascarar.
- Riesgo de enmascarado excesivo de texto que no es dato personal (0,93 % en sentencias, 0,22 % en otros documentos).
- Los numeros publicados corresponden al archivo de 8 bits; el archivo de 4 bits de la primera version perdia precision (2,32 % en sentencias) y no cargaba en WASM.
- Restricciones de licencia: Apache 2.0 permite uso comercial con las obligaciones de la licencia; no se indican restricciones adicionales.
- No se dispone de datos sobre sesgos, volumen de entrenamiento ni evaluacion en dominios distintos del juridico portugues.

## Enlaces
- Hugging Face: https://huggingface.co/mowly-ai/mowly-veil
- White paper (portugues, PDF): https://huggingface.co/mowly-ai/mowly-veil/resolve/main/mowly-veil-white-paper-pt.pdf
- White paper (ingles, PDF): https://huggingface.co/mowly-ai/mowly-veil/resolve/main/mowly-veil-white-paper-en.pdf
- Pagina de investigacion: https://www.mowly.ai/research/mowly-veil
- Documentacion de transformers.js: https://huggingface.co/docs/transformers.js
- Modelo base: https://huggingface.co/nreimers/mMiniLMv2-L6-H384-distilled-from-XLMR-Large
