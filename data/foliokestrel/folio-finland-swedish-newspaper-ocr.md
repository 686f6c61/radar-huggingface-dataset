# foliokestrel/folio-finland-swedish-newspaper-ocr

## Resumen

Folio Finland Swedish newspaper OCR es un modelo especializado en reconocimiento óptico de caracteres (OCR) de líneas de texto impreso en sueco histórico publicado en Finlandia. Lo desarrolla el usuario foliokestrel y se distribuye como un modelo derivado (fine-tuning) del modelo base foliokestrel/folio-swedish-newspaper-ocr, adaptado específicamente al sueco de Finlandia frente al sueco de Suecia. El modelo resuelve un problema muy concreto: la transcripción automática de líneas de periódicos históricos digitalizados, un dominio en el que los OCR genéricos como Tesseract rinden de forma notablemente peor por la tipografía fractura, la ortografía histórica y la calidad variable de los escaneos.

La relevancia del modelo está en su extrema ligereza: con 1.317.439 parámetros y un fichero ONNX de 1,33 MB, se ejecuta íntegramente en CPU sin necesidad de GPU. A pesar de ese tamaño, en la evaluación held-out sobre 898 líneas de nueve cabeceras distintas alcanza un CER del 1,06% (frente al 5,47% del modelo padre sueco de altura variable y al 9,10-14,24% de las variantes de Tesseract), lo que lo convierte en una herramienta práctica para proyectos de digitalización de patrimonio documental con recursos limitados.

El modelo trabaja sobre recortes de línea ya segmentados: no incluye detección de líneas ni reconstrucción del orden de lectura. Se integra con ficheros PAGE XML (versiones 2013 o 2019) para procesar páginas completas a partir de los polígonos de línea declarados en el XML.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo de reconocimiento de línea, image-to-text) |
| Parametros totales | 1.317.439 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (entrada de imagen de línea, no texto) |
| Tipos de cuantizacion | ONNX compacto (1,33 MB) y ONNX FP32; no se detallan otras |
| Idiomas soportados | sueco (sv), específicamente sueco histórico de Finlandia |
| Licencia | CC BY-SA 4.0 |
| Formato de pesos | ONNX (model.onnx) y safetensors |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna del modelo (tipo de red, capas, mecanismo de atención). Se sabe que es un modelo de imagen a texto que recibe recortes de línea y decodifica caracteres de forma greedy, incluyendo ortografía histórica y puntuación. Deriva del modelo foliokestrel/folio-swedish-newspaper-ocr mediante fine-tuning sobre material de periódicos finlandeses en sueco.

El entrenamiento se realizó sobre datos del corpus NewsEye (ZIP de entrenamiento) y el modelo se congeló en la época 7 (epoch 7) sobre datos de desarrollo antes de la inferencia de test. La evaluación held-out emplea 15 páginas de nueve cabeceras distintas. No se especifica el número total de tokens ni la composición exacta del dataset, ni si hubo RLHF o DPO; dado el tamaño y la tarea, es improbable que se aplicaran técnicas de alineación por preferencias. La innovación técnica principal es la compactación extrema del modelo: la variante ONNX compacta iguala prácticamente al modelo FP32 (CER 1,06% frente a 1,07% en held-out) con un fichero de 1,33 MB ejecutable en CPU.

## Capacidades

- Reconocimiento de texto impreso en líneas de periódicos históricos en sueco de Finlandia, incluyendo tipografía fractura y ortografía histórica.
- Decodificación greedy de caracteres con preservación de puntuación histórica.
- Procesamiento de páginas completas mediante ficheros PAGE XML (2013 o 2019) con polígonos de línea, a través del script read_page_lines.py.
- Opción de coordenadas nativas (--native-coordinates) para escaneos cuyas dimensiones declaradas en el PAGE no coinciden con las del TIFF.
- Salida estructurada en JSONL con IDs de región y línea, polígono, hashes de origen, alternativas de texto original y la lectura nueva.
- Ejecución en CPU sin GPU.
- No incluye detección de líneas, reconstrucción del orden de lectura, reconocimiento de escritura manuscrita ni normalización a sueco moderno.

## Casos de uso

- Digitalización de hemerotecas históricas: procesar lotes de escaneos TIFF junto con sus ficheros PAGE XML para obtener transcripciones en JSONL de miles de líneas, aprovechando que el modelo corre en CPU y puede paralelizarse en servidores sin GPU.
- Investigación en humanidades digitales: generar corpus textuales de prensa finlandesa en sueco del siglo XIX y principios del XX para análisis lingüístico, estudios de vocabulario histórico o minería de temas, con un CER cercano al 1% en cabeceras bien representadas.
- Búsqueda full-text sobre archivos escaneados: indexar las transcripciones generadas para habilitar búsqueda por palabras en colecciones que hasta ahora solo eran imágenes, aceptando la necesidad de revisión en páginas con puntuación problemática.
- Preservación patrimonial con presupuesto reducido: instituciones sin infraestructura GPU pueden desplegar el modelo de 1,33 MB en un portátil o en un contenedor ligero, frente a alternativas que exigen aceleradores.
- Verificación y control de calidad de OCR existente: comparar las lecturas del modelo con transcripciones previas de Tesseract para detectar líneas problemáticas y priorizar la revisión humana.
- Extracción de datos para proyectos de investigación con financiación limitada: el coste computacional casi nulo permite reprocesar colecciones completas varias veces con distintos parámetros de recorte.
- Docencia y formación en OCR histórico: el tamaño y la licencia CC BY-SA 4.0 facilitan su uso en cursos y talleres donde los estudiantes pueden inspeccionar y modificar el pipeline.

## Benchmarks y rendimiento

Resultados publicados en la model card. CER y WER se calculan dividiendo la distancia de edición total entre la longitud de referencia total; Macro CER da el mismo peso a cada publicación; Exact es el número de líneas idénticas.

| Lector | CER held-out | Macro CER | WER | Exact / 898 | CER oficial | Macro CER | WER | Exact / 1.410 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Finland Swedish compact | 1,06% | 0,85% | 5,09% | 725 | 8,61% | 7,47% | 24,55% | 655 |
| Finland Swedish FP32 | 1,07% | 0,86% | 5,13% | 721 | 8,61% | 7,46% | 24,69% | 651 |
| Swedish variable-height | 5,47% | 5,29% | 27,88% | 138 | 9,41% | 8,49% | 32,58% | 364 |
| Swedish page crops | 5,42% | 5,25% | 27,68% | 139 | 9,69% | 8,58% | 33,04% | 360 |
| Folio Finnish | 3,32% | 3,01% | 16,73% | 364 | 11,75% | 9,17% | 36,21% | 386 |
| Tesseract Swedish, single line | 14,24% | 13,53% | 49,52% | 35 | 12,75% | 17,81% | 40,80% | 338 |
| Tesseract Swedish, raw line | 13,78% | 13,31% | 49,87% | 37 | 15,72% | 22,68% | 46,03% | 294 |
| Tesseract frak2021, single line | 10,01% | 9,55% | 37,50% | 85 | 11,06% | 13,02% | 37,56% | 274 |
| Tesseract frak2021, raw line | 9,10% | 8,88% | 37,01% | 85 | 15,83% | 15,22% | 47,00% | 185 |

Desglose por cabecera en el panel held-out:

| Cabecera held-out | Líneas | CER Finland Swedish | CER padre sueco | CER finlandés |
|---|---:|---:|---:|---:|
| 1238-5743 | 192 | 0,67% | 5,20% | 1,85% |
| 1457-4276 | 96 | 0,90% | 5,08% | 2,25% |
| 1457-4799 | 90 | 4,05% | 8,10% | 9,50% |
| fk00207 | 69 | 0,48% | 5,66% | 2,28% |
| fk00989 | 70 | 0,19% | 4,50% | 2,29% |
| fk00996 | 25 | 0,24% | 5,02% | 2,27% |
| fk01147 | 120 | 0,17% | 4,61% | 1,89% |
| fk09600 | 96 | 0,30% | 4,07% | 2,02% |
| fk14864 | 140 | 0,68% | 5,40% | 2,75% |

Desglose del panel oficial de validación:

| Escaneo oficial | Líneas | CER Finland Swedish | CER padre sueco | CER finlandés |
|---|---:|---:|---:|---:|
| 0356-0694_1899-03-16_6_11-gt2 | 73 | 0,04% | 5,24% | 1,10% |
| 0356-0724_1876_11_22_pr-00003 | 435 | 4,59% | 6,15% | 6,61% |
| 0356-0724_1909_01_22_pr-00001 | 654 | 14,48% | 13,57% | 19,95% |
| 0785-398X_1842-10-19_82_1-gt2 | 77 | 1,13% | 5,81% | 2,82% |
| 1458-0683_1886-12-24_299_7-gt2 | 126 | 0,57% | 5,50% | 1,66% |
| fk01706_1847-01-02_1_8-gt2 | 45 | 25,53% | 15,63% | 26,24% |

## Requisitos de hardware

- VRAM: no requiere GPU. El modelo compacto ONNX ocupa 1,33 MB y se ejecuta en CPU.
- GPU recomendadas: no aplica; cualquier CPU moderna es suficiente. No se han publicado cifras de throughput ni latencia.
- Cabe en cualquier equipo: portátil, contenedor ligero o servidor sin acelerador.
- Despliegue: el autor proporciona el runtime folio_fraktur.py para líneas sueltas y read_page_lines.py para páginas con PAGE XML, más requirements.txt para instalar dependencias con Python 3.10 o 3.11. No se documentan integraciones con vLLM, llama.cpp, Ollama o TGI, que no son aplicables a un modelo ONNX de este tipo.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | CER held-out | Licencia | Disponibilidad |
|---|---|---:|---:|---|---|
| Folio Finland Swedish compact | 1,32 M | no aplica | 1,06% | CC BY-SA 4.0 | Hugging Face, ONNX |
| Folio Swedish variable-height (padre) | no disponible | no aplica | 5,47% | no disponible | Hugging Face |
| Folio Finnish | no disponible | no aplica | 3,32% | no disponible | Hugging Face |
| Tesseract Swedish (single line) | no disponible | no aplica | 14,24% | Apache 2.0 (Tesseract) | Software libre |

La comparación se limita al panel held-out de 898 líneas y a las alternativas evaluadas por el propio autor. El modelo compacto supera al padre sueco en las nueve cabeceras del panel held-out y a las variantes de Tesseract por un margen amplio, aunque en el panel oficial de validación las diferencias se reducen y en dos escaneos (1909 y 1847) el modelo empeora respecto a su padre.

## Limitaciones y advertencias

- No realiza detección de líneas ni reconstrucción del orden de lectura: requiere recortes de línea o polígonos PAGE XML ya verificados.
- No reconoce escritura manuscrita ni normaliza a sueco moderno; la salida conserva ortografía y puntuación históricas.
- Decodificación greedy: puede fallar en estructuras repetitivas. En la página de 1847 retuvo cero series de tres o más puntos (puntos de relleno en índices) frente a 34 del modelo padre, lo que disparó el CER al 25,53%; conviene revisar manualmente los índices y tablas de contenidos.
- El CER empeora en escaneos concretos: 14,48% en el de 1909 y 25,53% en el de 1847, frente a valores por debajo del 1% en la mayoría de cabeceras held-out.
- El panel oficial de validación está dominado por una sola cabecera (1.089 de 1.410 líneas), por lo que su CER agrupado sobrepondera ese título.
- Cada puntuación es condicional a los polígonos de línea suministrados; polígonos imprecisos degradan el resultado.
- Riesgo de alucinación en el sentido de lecturas plausibles pero incorrectas: el autor recomienda revisar antes de citar.
- Licencia CC BY-SA 4.0: permite uso comercial pero exige atribución y compartir las obras derivadas bajo la misma licencia, lo que puede ser restrictivo para productos propietarios.
- No se documentan sesgos específicos más allá de los derivados de la composición del corpus NewsEye.
- El modelo solo cubre sueco de Finlandia; su uso con sueco de Suecia u otros idiomas no está evaluado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/foliokestrel/folio-finland-swedish-newspaper-ocr
- Modelo base: https://huggingface.co/foliokestrel/folio-swedish-newspaper-ocr
- Puntuaciones held-out: evaluation/held-out/scores.json (en el repositorio)
- Puntuaciones de validación oficial: evaluation/official/scores.json (en el repositorio)
- Script de reevaluación: evaluation/score.py (en el repositorio)
- Runtime de línea: folio_fraktur.py (en el repositorio)
- Lector de páginas PAGE: read_page_lines.py (en el repositorio)
- Metadatos del ejemplo: examples/source.json (en el repositorio)
- Corpus NewsEye: no se proporciona enlace directo en la información disponible.
