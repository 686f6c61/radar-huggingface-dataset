# m92/rapidocr-pp-ocrv6-tiny-onnx

## Resumen

`m92/rapidocr-pp-ocrv6-tiny-onnx` es un espejo (mirror) en Hugging Face de los modelos ONNX de la gama tiny de PP-OCRv6 distribuidos por RapidOCR (RapidAI), pensados para OCR multilingual en CPU y dispositivos edge. No se trata de un modelo nuevo ni reentrenado: reproduce sin modificar los ficheros ONNX publicados en ModelScope, verificados con SHA-256, para que pipelines de CI, contenedores Docker y despliegues fuera de China puedan descargarlos de forma fiable desde Hugging Face.

El paquete contiene tres grafos: detección de texto (`PP-OCRv6_det_tiny.onnx`, 1,74 MB), reconocimiento CTC (`PP-OCRv6_rec_tiny.onnx`, 4,28 MB) y un clasificador opcional de orientación de línea (`ch_PP-LCNet_x0_25_textline_ori_cls_mobile.onnx`, 994,6 KB, procedente de PP-OCRv5). El reconocedor lleva el diccionario embebido en los metadatos ONNX (6.904 entradas, 13.807 caracteres), por lo que no requiere ficheros de vocabulario externos.

Su relevancia ahora es de empaquetado y trazabilidad: ofrece checksums reproducibles, un script de verificación (`verify_parity.py`) y un informe de paridad sobre 29 PDFs, con una latencia media reportada de 863,56 ms por página en 4 hilos de CPU y una confianza media de 0,9517.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DBNet para deteccion + CTC para reconocimiento; clasificador opcional LCNet para orientacion de linea |
| Parametros totales | No disponible en parametros; tamano en disco: 1,74 MB (det) + 4,28 MB (rec) + 994,6 KB (cls opcional) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo de vision, sin ventana de contexto textual) |
| Tipos de cuantizacion | Pesos ya exportados en ONNX; cuantizacion adicional no disponible |
| Idiomas soportados | Multilingue segun la model card; lista concreta de idiomas no disponible (diccionario embebido de 6.904 entradas) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (ejecucion via onnxruntime) |

## Arquitectura y entrenamiento

El componente de deteccion es un modelo DBNet de deteccion de regiones de texto en imagen; el de reconocimiento es un modelo CTC con salida de secuencia y diccionario embebido en `custom_metadata_map["character"]`. El clasificador opcional es un LCNet_x0_25 de orientacion de linea de texto con forma de entrada `[N, 3, 80, 160]`, tomado del directorio `PP-OCRv5/cls/` de RapidOCR v3.9.2.

No hay informacion sobre datos de entrenamiento, numero de tokens, composicion del dataset ni fases de RLHF/DPO, dado que este repositorio no entrena nada: solo replica los pesos ONNX de PaddleOCR/PP-OCRv6 segun los publica RapidOCR. La verificacion incluida comprueba integridad SHA-256, firmas del grafo, metadatos del diccionario y una prueba de humo en tiempo de ejecucion.

## Capacidades

- Deteccion de lineas/regiones de texto en imagenes (DBNet).
- Reconocimiento de texto (OCR) con salida de cadenas y puntuaciones de confianza (CTC).
- Clasificacion opcional de orientacion de linea de texto (`use_cls=True`), util para lineas rotadas 180 grados.
- Diccionario embebido de 6.904 entradas / 13.807 caracteres: uso autocontenido sin fichero de vocabulario.
- Ejecucion en CPU y entornos edge/mobile; tambien con otros lenguajes que carguen ONNX Runtime (Rust, C#, Go) si se implementa el pre/postprocesado de DBNet y CTC.
- Soporte en el pipeline `image-to-text` de Hugging Face.
- Integracion con la libreria `rapidocr` (opcional; los ficheros son ONNX estandar).
- No incluye tool calling, function calling, agentes ni modo de razonamiento: es un modelo de vision especializado en OCR.
- Capacidad multilingue declarada en la model card, sin desglose de idiomas disponible.

## Casos de uso

- Digitalizacion de PDFs escaneados en lotes: el paquete permite extraer texto y cajas de deteccion pagina a pagina con RapidOCR; el informe de paridad reporta 29/29 PDFs procesados correctamente y 1.367 cajas detectadas, lo que lo hace adecuado para pipelines de ingesta documental sin GPU.
- OCR en dispositivos edge o moviles: con un huella total inferior a 7 MB (det + rec), encaja en contenedores ligeros y equipos con CPU modestas donde no hay acelerador disponible.
- Extraccion de texto en CI/CD y Docker fuera de China: al ser un espejo en Hugging Face con SHA-256 verificables, evita dependencias de ModelScope en builds automaticos y entornos en la nube.
- Preprocesado para buscadores o indexacion documental: la salida con cajas y puntuaciones permite reconstruir el orden de lectura y filtrar por confianza antes de pasar el texto a un indice o a un LLM.
- Normalizacion de documentos escaneados con texto rotado: activando `use_cls=True` con `Cls.ocr_version=OCRVersion.PPOCRV5`, se corrige la orientacion de lineas antes del reconocimiento.
- Procesado de formularios y tickets en CPU: la latencia reportada de 863,56 ms por pagina con 4 hilos de CPU resulta viable para colas asincronas de digitalizacion.
- Verificacion de integridad en entornos regulados: `verify_parity.py` y `checksums.sha256` permiten auditar que los pesos no han sido alterados antes de desplegarlos en produccion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible (no hay MMLU, HumanEval, GSM8K ni metricas OCR comparativas tipo OmniBenchmark o ICDAR). Solo constan los datos de la propia verificacion del espejo:

| Prueba | Configuracion | Resultado |
|---|---|---|
| Conjunto Docling de 29 PDFs | `scale=2.0`, 4 hilos CPU, `use_cls=False` | 29/29 OK, 1.367 cajas, 46.249 caracteres, confianza media 0,9517, latencia media 863,56 ms/pagina |
| Prueba de humo con clasificador | `use_cls=True`, `Cls.ocr_version=PPOCRV5`, `fixtures/bookmark_sample.pdf` | OK, 10 cajas, 1.201,96 ms |
| Integridad | `sha256sum -c checksums.sha256` | Todos los `.onnx` coinciden |
| Diccionario embebido | Metadatos de `PP-OCRv6_rec_tiny.onnx` | 6.904 entradas / 13.807 caracteres |

## Requisitos de hardware

- Inferencia en CPU: es el escenario principal; la verificacion usa 4 hilos (`EngineConfig.onnxruntime.intra_op_num_threads: 4`) con 863,56 ms/pagina.
- VRAM: no se requiere GPU; el modelo no usa memoria de video. No hay cifras de VRAM publicadas.
- GPU recomendadas: no aplica; puede ejecutarse en GPU via ONNX Runtime, pero no hay datos de rendimiento en GPU disponibles.
- Cabe en GPU de consumo y en entornos sin GPU por su tamano (menos de 7 MB en disco entre det y rec).
- Despliegue: `rapidocr` + `onnxruntime` en Python; tambien ONNX Runtime en Rust, C#, Go, o cualquier runtime compatible con ONNX.
- Latencia/throughput: 863,56 ms/pagina en 4 hilos CPU (docling test set); 1.201,96 ms en el caso con clasificador habilitado. No hay datos de throughput por segundo publicados.
- Parametros recomendados en el quickstart: `Det.limit_side_len: 960`, `Det.limit_type: "max"`, `Rec.rec_batch_num: 1`.

## Comparativa con modelos similares

No hay datos de rendimiento comparativos en la informacion proporcionada, por lo que la comparativa se limita a caracteristicas de empaquetado.

| Modelo | Deteccion | Reconocimiento | Clasificador opcional | Licencia | Peso total |
|---|---|---|---|---|---|
| `m92/rapidocr-pp-ocrv6-tiny-onnx` | DBNet tiny | CTC con diccionario embebido | LCNet_x0_25 (PP-OCRv5) | Apache 2.0 | ~7 MB |
| RapidOCR (upstream) | DBNet PP-OCRv6 | CTC PP-OCRv6 | LCNet_x0_25 | Apache 2.0 | Similar |
| PaddleOCR (PP-OCRv6) | DBNet | PaddlePaddle | LCNet/PP-OCRv4 | Apache 2.0 | Requiere PaddlePaddle |
| Modelos de tiers mayores de PP-OCRv6 | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos de precision, velocidad o benchmarks comparativos entre estos modelos en la informacion suministrada.

## Limitaciones y advertencias

- Es un espejo, no un modelo reentrenado: cualquier cambio en los pesos proviene de RapidAI/RapidOCR y PaddlePaddle; el autor de este repositorio no mantiene mejoras.
- Licencia Apache 2.0: uso comercial permitido con atribucion a PaddlePaddle/PaddleOCR y RapidAI/RapidOCR; no es una licencia que restrinja el uso comercial.
- Idiomas concretos no documentados en el repositorio: la lista de idiomas soportados no esta disponible; el diccionario de 6.904 entradas cubre un multilingue amplio, pero conviene validar en el idioma objetivo.
- Sin benchmarks publicados: no hay forma de comparar la precision frente a otros modelos OCR con datos del repositorio.
- Restriccion conocida si se activa el clasificador: el clasificador incluido es de PP-OCRv5 y exige `Cls.ocr_version=OCRVersion.PPOCRV5`; con configuracion por defecto RapidOCR ignora `Cls.cls_image_shape` y elegiria la forma equivocada.
- El script de verificacion y el informe de paridad solo cubren el conjunto de pruebas Docling y una muestra de prueba de humo; no garantizan la calidad en documentos nuevos.
- Al ser un mirror de ModelScope, la trazabilidad depende de que `checksums.sha256` se verifique antes de desplegar.
- El pipeline `image-to-text` de Hugging Face puede no reflejar la salida real de RapidOCR (texto + cajas + puntuaciones); hay que consultar la API de RapidOCR.
- Riesgo de alucinacion nulo en el sentido de generadores LLM, pero si hay riesgo de reconocimiento erroneo en texto con baja nitidez; las puntuaciones de confianza permiten filtrar.
- No hay datos de sesgos publicados.
- El campo `Idiomas` en la ficha de Hugging Face aparece sin datos.

## Enlaces

- Hugging Face: https://huggingface.co/m92/rapidocr-pp-ocrv6-tiny-onnx
- Licencia (RapidOCR en GitHub): https://github.com/RapidAI/RapidOCR/blob/main/LICENSE
- Repositorio RapidOCR: https://github.com/RapidAI/RapidOCR
- PaddleOCR (modelos base PP-OCRv6): no se incluye enlace directo en la informacion proporcionada
- Source upstream en ModelScope (`RapidAI/RapidOCR`, v3.9.2): no se incluye URL directa en la informacion proporcionada
- No se enlazan papers, blogs ni demos en la informacion disponible.
