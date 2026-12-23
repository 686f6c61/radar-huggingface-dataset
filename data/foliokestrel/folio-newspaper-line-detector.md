# foliokestrel/folio-newspaper-line-detector

## Resumen

Folio Newspaper Line Detector es un modelo de deteccion de objetos especializado en localizar lineas horizontales de texto en escaneos de periodicos historicos. Lo desarrolla el usuario foliokestrel y se distribuye bajo licencia CC-BY-4.0. Su proposito es sustituir o complementar la segmentacion automatica de layout de motores OCR como Tesseract, ofreciendo cajas delimitadoras precisas en coordenadas de la imagen original que pueden exportarse a PAGE XML para flujos de correccion o reconocimiento posterior.

El modelo es extremadamente ligero: los pesos ONNX ocupan 2,03 MB y el recuento de parametros de los metadatos del Hub es de 507,875. Se ejecuta en CPU, lo que lo hace adecuado para digitalizacion masiva de fondos documentales sin GPU. Acepta TIFF, PNG y JPEG, y dispone de un modo de anchura de trabajo automatica (`--width auto`) que elige entre 1.536 y 3.072 pixeles segun el tamano de impresion estimado de la pagina.

Su relevancia actual radica en que la segmentacion de lineas en prensa historica es un cuello de botella para proyectos de OCR a gran escala, y este detector ofrece una alternativa ligera y desplegable localmente, con resultados competitivos frente a Tesseract en varios paneles de validacion (por ejemplo, F1 de 83,78% frente a 71,40% en 13 paginas austriacas).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (detector de objetos; pesos en ONNX y safetensors) |
| Parametros totales | 507.875 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (no aplica; entrada de imagen) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (independiente del idioma del texto; evaluado en aleman, frances, fines y sueco) |
| Licencia | cc-by-4.0 |
| Formato de pesos | ONNX (2,03 MB) y safetensors |

## Arquitectura y entrenamiento

No se dispone de informacion detallada sobre la arquitectura interna del detector en la documentacion proporcionada. Los metadatos indican que es un modelo de deteccion de objetos con pesos en ONNX y safetensors, con 507.875 parametros totales. El pipeline declarado en el Hub es `object-detection`.

Tampoco se especifican el numero de tokens, la composicion del dataset de entrenamiento ni si se emplearon tecnicas de ajuste fino supervisado o refuerzo. La model card menciona que las paginas austriacas de validacion estan disjuntas del entrenamiento por checksum de la imagen fuente, y que doce de las trece provienen de numeros de periodico representados en el entrenamiento, lo que sugiere un conjunto de entrenamiento basado en escaneos de prensa historica de varias colecciones europeas. Como innovacion practica destaca el modo de anchura automatica, que estima la altura tipica de los componentes de tinta para seleccionar entre 1.536 y 3.072 pixeles de anchura de trabajo.

## Capacidades

- Deteccion de lineas horizontales de texto en escaneos de periodicos historicos (TIFF, PNG, JPEG).
- Devolucion de rectangulos `[left, top, right, bottom]` en coordenadas de la imagen original, con bordes derecho e inferior exclusivos.
- Exportacion a PAGE XML con identificadores de linea y poligonos en una region de pagina completa.
- Generacion de imagenes de previsualizacion con las cajas superpuestas a resolucion original.
- Procesamiento por lotes de numeros completos o rangos de paginas fisicas, con registro de archivo fuente y numero de pagina.
- Modo de anchura de trabajo automatica (`--width auto`) para colecciones con tamanos de impresion variables.
- Ejecucion en CPU y funcionamiento offline tras la descarga.
- Integracion con un modelo OCR complementario del mismo autor (`folio-newspaper-fraktur`) para transcripcion linea a linea.
- Priorizacion de recortes propuestos por Scan Tailor para revision manual.
- No resuelve fronteras de articulo ni orden de lectura entre columnas adyacentes.

## Casos de uso

- Digitalizacion masiva de hemerotecas: el detector procesa lotes de escaneos TIFF o PDF y genera PAGE XML con cajas de linea editables, lo que permite alimentar flujos de correccion o reconocimiento sin depender de la segmentacion de Tesseract, que obtuvo menor F1 en el panel austriaco (71,40% frente a 83,78%).
- Pipeline OCR en dos etapas: se detectan primero las lineas con este modelo y despues se transcribe cada linea con un reconocedor como `folio-newspaper-fraktur`; en el ejemplo incluido, las 278 cajas generadas pasaron integras al comando de OCR.
- Control de calidad de recortes de Scan Tailor: el detector puntua escaneos donde un recorte vertical de pagina unica podria cortar escritura; en 192 recortes archivisticos reservados, los primeros 48 ordenados por el detector incluyeron 35 de los 85 escaneos afectados conocidos.
- Revision de colecciones con tipografia heterogenea: con `--width auto` el modelo adapta la resolucion de trabajo a cada pagina, obteniendo 90,23% de recall y 74,48% de F1 en 118 escaneos franceses frente a 58,90% y 70,35% de F1 con anchuras fijas.
- Mejora de OCR en prensa de letra pequena: con `--width 3072` se detectaron 5.298 de 5.481 lineas de referencia en ocho paginas francesas, frente a 3.557 con la anchura por defecto de 1.536.
- Reduccion de errores de caracter en regiones multilinea: en 156 regiones de periodicos suecos, la anchura de 3.072 bajo el error de caracter de 20,65% a 6,72% usando el mismo reconocedor sueco.
- Despliegue en entornos sin GPU: al ejecutarse en CPU con pesos de 2,03 MB, es viable en servidores modestos o estaciones de digitalizacion locales, con un coste aproximado de tres veces mas tiempo al usar la anchura de 3.072 frente a 1.536.

## Benchmarks y rendimiento

Resultados de deteccion de lineas a anchura por defecto (1.536 px), con coincidencia definida como interseccion sobre union de al menos 50% entre prediccion y linea de referencia:

| Paginas de validacion | Paginas | Lineas de referencia | Precision Folio | Recall Folio | F1 Folio | F1 Tesseract |
|---|---:|---:|---:|---:|---:|---:|
| Austria | 13 | 4.810 | 83,21% | 84,37% | 83,78% | 71,40% |
| Francia | 8 | 5.481 | 56,38% | 64,90% | 60,34% | 80,62% |
| Finlandia, fines | 8 | 2.631 | 86,87% | 94,03% | 90,31% | 89,47% |
| Finlandia, sueco | 5 | 1.364 | 65,83% | 85,04% | 74,22% | 62,16% |

Resultados de anchura automatica en 118 escaneos franceses:

| Metodo | Recall | Precision | F1 |
|---|---:|---:|---:|
| Folio, anchura automatica | 90,23% | 63,42% | 74,48% |
| Folio, anchura fija | no disponible | no disponible | 58,90% y 70,35% |
| Tesseract, layout automatico | no disponible | no disponible | 75,63% |

Otros datos reportados: en 13 paginas austriacas el detector coincidio con 4.058 de 4.810 lineas anotadas, frente a 3.296 de Tesseract; en ocho paginas francesas con anchura 3.072 coincidio con 5.298 de 5.481 lineas frente a 3.557 a 1.536; en 156 regiones multilinea suecas el error de caracter bajo de 20,65% a 6,72%.

## Requisitos de hardware

- Inferencia en CPU: el modelo esta disenado para ejecutarse sin GPU; los pesos ONNX ocupan 2,03 MB.
- VRAM estimada: no aplica en el flujo documentado (ejecucion en CPU); no se proporcionan cifras de VRAM para GPU.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no documentada; el caso de uso previsto es CPU.
- Opciones de despliegue: script Python `detect_lines.py` con `huggingface_hub` y dependencias de `requirements.txt`; pesos en ONNX y safetensors; no se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a un detector de imagenes).
- Latencia y throughput: no se dan cifras absolutas; se indica que la anchura de 3.072 tarda aproximadamente tres veces mas que la de 1.536 en el benchmark de deteccion en CPU.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Rendimiento (F1 en Austria) | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Folio Newspaper Line Detector | Detector de lineas (ONNX/safetensors) | 507.875 | no aplica | 83,78% | CC-BY-4.0 | Hugging Face |
| Tesseract (layout automatico) | Motor OCR con segmentacion integrada | no disponible | no aplica | 71,40% | Apache 2.0 (no indicado en la informacion) | Codigo abierto |
| Folio Newspaper Fraktur | Reconocedor OCR de lineas | no disponible | no aplica | no disponible | no disponible | Hugging Face (mismo autor) |

Tesseract supera al detector Folio en el panel frances (80,62% frente a 60,34% de F1), mientras que Folio lo supera en Austria (83,78% frente a 71,40%) y en el panel sueco de Finlandia (74,22% frente a 62,16%); en el panel fines los resultados son cercanos (90,31% frente a 89,47%). No se dispone de datos de otros detectores de layout comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Rendimiento dependiente de la coleccion: en el panel frances el detector queda por debajo de Tesseract (60,34% frente a 80,62% de F1 a anchura por defecto).
- Algunas cajas caen sobre ilustraciones o fragmentos en el borde del escaneo, segun la propia model card.
- La anchura de 3.072 no mejora siempre: en los dos paneles de la biblioteca finesa redujo tanto la precision como el recall.
- No resuelve fronteras de articulo ni orden de lectura entre columnas adyacentes; el PAGE XML generado coloca todas las lineas en una unica region de pagina.
- La anchura automatica selecciono 1.536 pixeles en las 22 paginas suecas mas antiguas evaluadas, lo que sugiere menor adaptabilidad en ciertos tipos de impresion.
- Riesgo de sesgo hacia las colecciones de entrenamiento: doce de las trece paginas austriacas de validacion provienen de numeros representados en entrenamiento, aunque estan separadas por checksum.
- Licencia CC-BY-4.0: permite uso comercial con atribucion; no se indican restricciones adicionales.
- No se documentan sesgos demograficos ni linguisticos especificos, ni tasas de alucinacion (no aplica a un detector).
- El uso en produccion requiere validar la precision en la coleccion concreta antes de confiar en las cajas para OCR automatico.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/foliokestrel/folio-newspaper-line-detector
- Modelo OCR complementario: https://huggingface.co/foliokestrel/folio-newspaper-fraktur
- Dataset de benchmark de recortes: https://huggingface.co/datasets/foliokestrel/folio-spread-bench/blob/9d02f61d3b4e958c222d358f52d6b73a78c8cee4/page-layout/scantailor/queue/README.md
- Ejemplo de detecciones: examples/example-detections.jpg (en el repositorio del modelo)
- TIFF original de ejemplo: examples/newspaper.tif (en el repositorio del modelo)
- PAGE XML generado: examples/newspaper.xml (en el repositorio del modelo)
- Guia de exportacion por lotes y OCR-D: ./evaluation/page-batch/README.md (en el repositorio del modelo)
- Evaluacion de anchura automatica: ./evaluation/automatic-width/README.md (en el repositorio del modelo)
- Evaluacion de anchura de trabajo: ./evaluation/working-width/README.md (en el repositorio del modelo)
- Comprobacion del flujo de trabajo: evaluation/page-workflow.json (en el repositorio del modelo)
- Aviso de derechos: NOTICE.md (en el repositorio del modelo)
