# BillIsMe211/algooly-ocr-models

## Resumen

Algooly Local OCR Models es un repositorio de distribucion en Hugging Face Hub que agrupa los pesos ONNX y ficheros de configuracion del pipeline de OCR offline de Algooly, una aplicacion que procesa enunciados de programacion competitiva. El repositorio lo mantiene el usuario BillIsMe211 y actua como canal independiente de las releases de la aplicacion (canal B), de modo que los modelos pueden actualizarse sin publicar una nueva version del IDE. No es un modelo unico, sino una coleccion de siete paquetes que cubren deteccion de texto, reconocimiento de texto, OCR en vietnamita, analisis de layout de documentos, reconocimiento de tablas y reconocimiento de formulas.

El conjunto ocupa 95,51 MB repartidos en 9 ficheros, todos en formato ONNX, lo que permite inferencia local sin GPU dedicada y con requisitos de memoria bajos. El pipeline declarado es la version 4.2.7. La relevancia principal estriba en el caso de uso: leer enunciados de problemas con formulas matematicas y tablas en un entorno sin conexion, combinando modelos ligeros (PP-OCRv5 mobile, PP-DocLayout-S, SLANet Plus) con un reconocedor especifico de formulas (FormulaNet).

La informacion disponible es exclusivamente la model card y los metadatos del repositorio: no hay datos de parametros, contexto, idiomas soportados ni resultados de benchmarks.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (pesos ONNX; el autor no describe la arquitectura interna de cada submodelo) |
| Parametros totales | No disponible |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible (los modelos son de vision y OCR, no de lenguaje) |
| Tipos de cuantizacion | No disponible (los ficheros se distribuyen ya en ONNX, presumiblemente comprimidos por el exportador, sin tabla de cuantizaciones publicada) |
| Idiomas soportados | No disponibles en metadatos; la model card indica un paquete especifico para vietnamita (`vietnamese-ocr`) y el resto usa diccionarios PP-OCRv5 |
| Licencia | MIT |
| Formato de pesos | ONNX (`.onnx`) acompanado de JSON de calibracion y configuracion, y diccionario de caracteres en texto plano |
| Version del pipeline OCR | 4.2.7 |
| Fecha de publicacion del repositorio | 2026-12-26 |
| Tamano del repositorio | 0,1 GB (95,51 MB de huella unica en 9 ficheros) |
| Descargas / likes | 0 / 0 |

## Arquitectura y entrenamiento

La model card no documenta arquitectura ni proceso de entrenamiento de los modelos. Lo que si describe es la composicion del paquete, que corresponde a un pipeline OCR clasico de dos etapas mas modulos auxiliares:

- `text-detection` (`PP-OCRv5_mobile_det_infer.onnx`, 4,60 MB): deteccion de cajas de texto.
- `text-recognition` (`PP-OCRv5_mobile_rec_infer.onnx`, 15,77 MB, mas `calibration.json` y `ppocrv5_dict.txt`): reconocimiento de caracteres.
- `vietnamese-ocr` (`viesvtr_v7.onnx`, 29,26 MB): reconocedor especifico para vietnamita.
- `document-layout` (`pp_doclayout_s.onnx`, 4,69 MB): clasificacion de regiones del documento.
- `table-recognition` (`slanet_plus.onnx`, 7,40 MB): extraccion de estructura de tablas.
- `formula-recognition` y `full-statement-ocr` (`formulanet.onnx`, 33,71 MB, mas `formulanet_config.json`): reconocimiento de formulas matematicas.

La innovacion operativa destacable no esta en el entrenamiento sino en el mecanismo de distribucion: la aplicacion descarga `ocr-models-manifest.json`, compara el SHA-256 local de cada fichero con el del manifiesto y baja solo los ficheros cambiados (actualizaciones delta) en un directorio de superposicion escribible (`<userData>/models`), con intercambio atomico y rollback si el hash no coincide. Los checksums SHA-256 de los nueve ficheros se publican en la propia model card.

## Capacidades

- Deteccion de texto en imagenes y escaneos.
- Reconocimiento de texto impreso mediante diccionario PP-OCRv5.
- OCR de documentos en vietnamita con un modelo dedicado.
- Segmentacion y clasificacion de layout de documentos (bloques de texto, titulos, etc.).
- Reconocimiento de la estructura de tablas.
- Reconocimiento de formulas matematicas (FormulaNet).
- Procesamiento completo de enunciados ("full-statement-ocr") combinando los modulos anteriores.
- Ejecucion 100 % local y offline en formato ONNX.
- Actualizacion incremental por hash SHA-256 con rollback.
- Soporte de tool calling, agentes o reasoning multi-paso: no disponible.
- Capacidades multimodales de lenguaje natural: no disponible.

## Casos de uso

- Ingesta de enunciados de programacion competitiva desde capturas o PDF: el pipeline encadena deteccion, reconocimiento, layout y reconocimiento de formulas para convertir el enunciado completo en texto estructurado, que es exactamente el proposito declarado por los tags `competitive-programming` y `algooly`.
- Extraccion de formulas matematicas en material docente: `formulanet.onnx` (33,71 MB) procesa expresiones que los reconocedores de texto generico degradan.
- Digitalizacion de tablas en informes tecnicos: `slanet_plus.onnx` recupera la rejilla fila-columna, util para volcar a CSV o JSON.
- OCR en vietnamita para documentacion administrativa o formularios: el paquete `vietnamese-ocr` cubre un idioma con diacriticos abundantes que el modelo base PP-OCRv5 mobile puede fallar.
- Preprocesado de documentos para busqueda local: combinando `document-layout` con reconocimiento se puede trocear un PDF escaneado en secciones indexables sin salir del equipo.
- Aplicaciones de escritorio con despliegue offline: el modelo completo pesa menos de 100 MB en ONNX, por lo que se puede empaquetar en un instalador o descargar en la primera ejecucion sin depender de la nube.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible; al tratarse de modelos ONNX de entre 4,6 y 33,7 MB, la inferencia es viable en CPU y en GPUs integradas. La suma de todos los pesos es inferior a 100 MB.
- GPU recomendadas: no hay requisitos publicados. Cualquier GPU consumer sirve como aceleracion opcional (el pull original de PP-OCRv5 mobile suele ejecutarse en CPU); no se mencionan A100, H100 ni RTX 4090.
- Cabe en GPU consumer: si, con amplio margen, dado el tamano total del pipeline.
- Opciones de despliegue: ONNX Runtime (el formato publicado); compatible con proveedores de ejecucion CPU y CUDA de ONNX Runtime. No se documentan exportaciones a GGUF, vLLM, TGI ni Ollama.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Tamano | Formato | Licencia | Notas |
|---|---|---|---|---|
| Algooly Local OCR Models | 95,51 MB (7 paquetes, 9 ficheros) | ONNX | MIT | Pipeline completo con formulas, tablas y vietnamita |
| PP-OCRv5 mobile (componentes) | ~20 MB entre det y rec | ONNX | Apache 2.0 | Modelo base del que derivan `PP-OCRv5_mobile_det/rec`; el repositorio de Algooly lo redistribuye |
| Tesseract OCR | Variable (~15-50 MB por idioma) | Múltiples | Apache 2.0 | OCR clasico sin modulo de formulas ni layout |
| Nougat / Donut | Cientos de MB a varios GB | Safetensors | MIT / Apache 2.0 | Transformers documento-a-markdown; mayor tamano y requisito de GPU |
| Textract / Document AI (servicios) | No aplica | API | Propietaria | Dependencia de red; no funciona offline |

En la informacion disponible no hay resultados de benchmarks que permitan comparar rendimiento numerico frente a estos alternativas.

## Limitaciones y advertencias

- La model card no especifica parametros, arquitectura ni datos de entrenamiento: cualquier evaluacion tecnica adicional exige inspeccionar los ficheros ONNX.
- Idiomas no documentados en los metadatos del repositorio; salvo el paquete de vietnamita, se desconoce la cobertura real del diccionario PP-OCRv5 incluido.
- Riesgo de alucinacion de texto en OCR con imagenes degradadas o baja resolucion; no hay metricas publicadas de precision ni de tasa de error por caracter.
- El repositorio es un canal de distribucion, no un artefacto autonomo: esta pensado para ser consumido por el cliente Algooly, con su manifiesto y politica de rollback. Un uso aislado requiere integrar manualmente los ficheros de calibracion y el diccionario.
- Se desconoce la procedencia y los terminos de los submodelos PP-OCRv5, PP-DocLayout-S, SLANet Plus y FormulaNet redistribuidos; aunque la licencia declarada del repositorio es MIT, las licencias upstream de los componentes podrian imponer condiciones adicionales.
- El autor es un perfil individual sin historial de descargas ni likes en el momento de la consulta; no hay garantia de mantenimiento ni de soporte.
- No se publican requisitos de hardware ni cotas de latencia, por lo que las cifras de despliegue deben medirse en cada entorno.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/BillIsMe211/algooly-ocr-models
