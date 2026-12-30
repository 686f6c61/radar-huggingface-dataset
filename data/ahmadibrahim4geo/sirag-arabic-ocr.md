# ahmadibrahim4geo/SIRAG-Arabic-OCR

## Resumen

SIRAG Arabic OCR v2.0 es un sistema de reconocimiento optico de caracteres (OCR) para arabe desarrollado por Ahmad Ibrahim dentro del ecosistema SIRAG. Combina un lector neural de lineas de texto con un motor de reconstruccion espacial de documentos 1 a 1, todo ejecutable 100 % en local sobre ONNX Runtime en CPU. Resuelve un problema concreto: la digitalizacion fiable de documentos arabes clasicos (turath), academicos y bilingues arabe-ingles, preservando el tashkeel (diacriticos), la puntuacion coranica, los numerales arabe-indicos y occidentales, y la estructura de pagina (columnas, listas, tablas con celdas combinadas).

El nucleo del modelo es un lector de lineas compacto con backbone visual estilo ConvNeXt (altura normalizada H=64) seguido de un encoder Transformer de 6 capas (d=384, 6 cabezas) y una cabeza CTC con el alfabeto arabe completo, diacriticos, numeros y caracteres latinos. La distribucion incluye pesos en FP16 (23,1 MB), INT8 dinamico (13,8 MB) y un checkpoint PyTorch FP32 en safetensors (44,9 MB), ademas de detectores auxiliares de lineas, layout de 20 clases, tablas, ingles y pareado de hemistiquios poeticos.

Su relevancia actual radica en que ofrece una alternativa offline, ligera y con licencia Apache-2.0 a los pipelines OCR convencionales que apenas soportan tashkeel o layout arabe complejo. El repositorio ocupa 0,4 GB y esta publicado desde el 27 de diciembre de 2026, con 127 descargas y 6 me gusta en el momento de redactar esta ficha.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Backbone visual tipo ConvNeXt + encoder Transformer de 6 capas (d=384, 6 cabezas) + cabeza CTC |
| Parametros totales | No disponible (pesos FP16 de 23,1 MB y FP32 de 44,9 MB) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (OCR por linea de imagen, altura normalizada H=64) |
| Tipos de cuantizacion | FP16 (computo FP32), INT8 dinamico |
| Idiomas soportados | Arabe (con tashkeel, puntuacion coranica y numerales) e ingles |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (v2.onnx, v2-int8.onnx) y safetensors (pytorch/v2.safetensors) |

## Arquitectura y entrenamiento

El lector `v2` procesa lineas de texto normalizadas a altura 64 con un backbone visual compacto de estilo ConvNeXt, seguido de un encoder Transformer de 6 capas con dimension 384 y 6 cabezas de atencion. La salida pasa por una cabeza CTC que cubre el alfabeto arabe completo, diacriticos tashkeel, puntuacion coranica, digitos arabe-indicos y occidentales, y caracteres latinos. Ademas del lector principal, la distribucion incluye modulos especializados en ONNX: detector de lineas (PP-OCRv5 DBNet, 4,6 MB), detector de layout de 20 clases para paginas academicas y de patrimonio (163,8 MB), reconocedor de estructura de tablas SLANet+ (7,4 MB), reconocedor auxiliar de lineas en ingles (7,5 MB) y un modelo de emparejamiento de hemistiquios de poesia arabe (7,3 MB).

El checkpoint publicado es un "weight soup" que mezcla 75 % de `v2_final` y 25 % de `v3_stage1` (los checkpoints FP32 originales estan en `runs/v2_final/` y `runs/v3_clean_long/` del repositorio fuente). Segun la model card, este blend supera tanto a `v1` como a `v2_final` en los cinco splits locales. Los detalles de numero de tokens de entrenamiento, composicion del dataset y si hubo RLHF o DPO no se especifican en la informacion disponible.

## Capacidades

- Reconocimiento OCR de lineas y paginas en arabe con tashkeel completo, puntuacion coranica y numerales arabe-indicos y occidentales.
- Reconocimiento bilingue mixto RTL/LTR con terminos tecnicos, acronimos, citas y texto en ingles.
- Deteccion de lineas de texto mediante PP-OCRv5 DBNet.
- Deteccion de layout documental con 20 clases orientadas a documentos academicos y de patrimonio.
- Reconocimiento de estructura de tablas, incluidas celdas combinadas (`w:gridSpan` / `w:vMerge` en DOCX nativo).
- Emparejamiento de hemistiquios de poesia arabe.
- Reconstruccion espacial 1 a 1 de la pagina a DOCX, PDF con capa de texto, HTML, EPUB, Markdown y texto plano.
- Pipeline hibrido que combina extraccion de PDF digital con OCR neural.
- Ejecucion 100 % offline en CPU mediante ONNX Runtime.
- Aplicacion de escritorio independiente incluida en el proyecto.

## Casos de uso

- Digitalizacion de fondo bibliotecario clasico (turath): el lector preserva tashkeel y puntuacion coranica, algo critico en ediciones religiosas y filologicas donde un OCR sin diacriticos pierde el valor del texto; la reconstruccion a DOCX y PDF con capa de texto facilita la catalogacion y busqueda.
- Produccion editorial de libros academicos: con el detector de layout de 20 clases y la reconstruccion 1 a 1 se pueden generar EPUB y PDF con texto seleccionable que respeten portadas, listas numeradas y bandas multicolumna sin imponer numeracion sintetica.
- Conversion de articulos tecnicos bilingues arabe-ingles: el reconocimiento mixto RTL/LTR y el lector auxiliar de ingles permiten extraer citas, siglas y terminos latinizados correctamente, reduciendo errores tipicos de motores solo arabes.
- Extraccion de tablas financieras y administrativas a Word: SLANet+ reconoce celdas combinadas y exporta `w:gridSpan` y `w:vMerge` nativos, util para reconstruir informes con tablas complejas sin retoques manuales.
- Digitalizacion de poesia araba con estructura de estrofas: el modelo de pareado de hemistiquios permite recuperar la disposicion correcta de versos en antologias y diwanes.
- Pipeline de archivo masivo offline: al correr en ONNX Runtime CPU con un worker por nucleo (el ejemplo oficial usa `workers=4`), se puede desplegar en servidores sin GPU para procesar lotes de PDFs en una red aislada.
- App de escritorio para gestion documental: la aplicacion GUI incluida permite a usuarios no tecnicos escanear y convertir documentos arabe manteniendo la estructura visual.

## Benchmarks y rendimiento

Metricas publicadas por el autor en su hold-out local (192 lineas arabes de «الصناعات الحرفية في العراق.pdf», auditado visualmente por un agente de IA; no verificado por humanos de forma independiente). Se incluye tambien el split de desarrollo de 73 lineas:

| Metrica | Baseline (`v1.onnx`) | SIRAG `v2.onnx` |
|---|---|---|
| CER estricto con tashkeel y puntuacion (holdout test) | 1,104 % | 0,800 % |
| CER sin tashkeel (holdout test) | 1,104 % | 0,800 % |
| CER de caracteres base (holdout test) | 0,190 % | 0,176 % |
| CER estricto, dev (73 lineas) | 1,494 % | 0,912 % |
| CER estricto, synth_val clean (538 lineas) | 8,047 % | 0,741 % |
| CER estricto, polish_val clean (348 lineas) | 5,729 % | 0,234 % |
| CER estricto, stress_holdout (316 lineas) | — | 5,549 % |

Referencia adicional en la model card para `v2_final` (sin blend): 0,855 % test, 0,931 % dev, 0,809 % synth_val, 0,284 % polish_val y 6,126 % stress_holdout, por lo que el blend publicado mejora todos los splits. No se han publicado resultados comparativos con otros sistemas OCR externos (por ejemplo, PP-OCR o Tesseract) en la informacion disponible.

## Requisitos de hardware

- Inferencia en CPU: el repositorio se distribuye explicitamente para ONNX Runtime CPU; no requiere GPU.
- Memoria en disco: 23,1 MB para `v2.onnx` FP16 y 13,8 MB para `v2-int8.onnx`; el paquete completo con detectores auxiliares ocupa 0,4 GB.
- Memoria en RAM durante inferencia: no disponible en la informacion proporcionada, aunque los tamanos de peso indican varios cientos de MB como tope practico.
- GPU recomendadas: no disponibles; el modelo esta disenado para CPU 100 % offline.
- Compatibilidad con GPU de consumo: si, no requiere GPU; puede ejecutarse en cualquier maquina con ONNX Runtime.
- Opciones de despliegue: ONNX Runtime (libreria `sirag_ocr` documentada), aplicacion de escritorio independiente. Compatibilidad con vLLM, llama.cpp, Ollama o TGI: no disponible (no es un LLM).
- Latencia y throughput: no disponibles; el ejemplo oficial paraleliza el procesamiento con `workers=4`.

## Comparativa con modelos similares

No se han publicado comparativas numericas en la informacion disponible. Como referencia de categoria, los sistemas OCR arabes mas conocidos son Tesseract (con modelo `ara`), PaddleOCR (que incluye modelos arabes basados en PP-OCR) y servicios en la nube como Google Cloud Vision o Azure Document Intelligence. No hay datos en la model card que permitan comparar directamente CER, contextos o licencias con estos sistemas, por lo que la comparativa numerica se considera no disponible.

## Limitaciones y advertencias

- Los benchmarks son de un unico hold-out (192 lineas de un libro concreto) auditado por un agente de IA y no por humanos independientes; la model card reconoce explicitamente esta limitacion.
- El rendimiento en `stress_holdout` sube a 5,549 % de CER, lo que indica degradacion notable en condiciones dificiles (posible ruido, tipografias inusuales o layout complejo).
- Riesgo de alucinacion en OCR: en lineas con bajo contraste, degradacion o tipografias no vistas, el CTC puede sustituir caracteres y propagar errores al documento reconstruido; conviene revisar el `stress_holdout` antes de confiar en produccion.
- Sesgos: al entrenar sobre un conjunto especifico (turath y documentos academicos), puede fallar en estilo caligrafico moderno, manuscrito o arabe masreli poco representado; los datos de composicion del dataset no estan disponibles.
- Cobertura de idiomas: limitada a arabe e ingles; otros idiomas requeririan modelos auxiliares no incluidos.
- Longitud: el lector trabaja por linea con altura normalizada 64; lineas muy largas o muy pequenas pueden requerir deteccion y troceado previo.
- Licencia Apache-2.0: permite uso comercial y modificacion, pero obliga a conservar avisos de copyright y a distribuir el NOTICE con los avisos de terceros.
- La model card no detalla el proceso de entrenamiento ni tokens consumidos, por lo que no es posible auditar sobreajuste o memorizacion a partir de la informacion disponible.
- Versionado: el checkpoint publicado es un blend 75/25 entre `v2_final` y `v3_stage1`; los hashes SHA-256 parciales se proporcionan en la model card (`08FBD82A25781789` para `v2.onnx`, `3288D7E485749310` para `v2-int8.onnx`, `6E269FAAA28EE867` para `pytorch/v2.safetensors`).

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/ahmadibrahim4geo/SIRAG-Arabic-OCR
- Repositorio fuente (mencionado en la model card, con `BENCHMARKS.md` y `docs/V3_IMPROVEMENT_REPORT.md`): no disponible el enlace concreto.
- Documentacion de SLANet+ y PP-OCRv5 DBNet (componentes de terceros citados): no disponible en la informacion proporcionada.
- Demo o espacio interactivo: no disponible.
