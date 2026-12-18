# greasebird/myna-ocr

## Resumen

Myna OCR 1.0.0 es un sistema de parseo de documentos desarrollado por greasebird que convierte PDFs e imagenes en HTML estructurado, respetando el orden de lectura y etiquetando bloques de layout, tablas y formulas matematicas como LaTeX. Su rasgo diferencial es que no depende de una unica red neuronal grande, sino de un conjunto de 21 redes ONNX pequenas (menos de 1 millon de pesos cada una, 11,0 millones en total) que se ejecutan integramente en CPU, sin necesidad de GPU.

El modelo aborda un problema clasico en pipelines documentales: extraer estructura fiable de paginas escaneadas, PDFs con capa de texto rota o mixta, tablas complejas y formulas matematicas, manteniendo el orden de lectura. Al ser un ensemble de redes especializadas con enrutado por script, cubre un rango amplio de sistemas de escritura (latin, cirilico, griego, CJK, arabe, hebreo, indicas, tailandes, lao, jemer, birmano, etiope, armenio, georgiano y cingales) y dispone de un lector dedicado para manuscrito.

Su relevancia actual reside en la eficiencia: ofrece resultados competitivos frente a sistemas basados en modelos de lenguaje de gran tamano en benchmarks como OmniParseBench, olmOCR-Bench, OmniDocBench v1.5 y ParseBench-2, pero con un peso total de 11 millones de parametros y licencia Apache 2.0, lo que facilita su despliegue en entornos sin acelerador.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Ensemble de 21 redes ONNX pequenas (detector de lineas, refinado de geometria, orientacion, enrutado por script, lectores por script, layout, tablas y matematicas) |
| Parametros totales | 11.014.887 pesos |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (procesamiento por pagina/imagen) |
| Tipos de cuantizacion | no disponible (pesos ONNX; el modelo card no detalla cuantizaciones) |
| Idiomas soportados | Multilingue: en, zh, ja, ko, ru, el, ar, he, hi, bn, ta, te, kn, ml, gu, pa, mr, ne, or, th, lo, km, my, am, hy, ka, si, fa, ur |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX |

## Arquitectura y entrenamiento

Myna se compone de 21 redes ONNX especializadas que suman 11.014.887 pesos. Entre ellas destacan: `det.onnx` (67.752 pesos) para deteccion de lineas de texto, `refine.onnx` (60.598) para refinado de geometria, `orient.onnx` (16.165) para orientacion de pagina, `router.onnx` y `router6.onnx` (31.237 y 16.936) para enrutado por script, `rec_topk.onnx` (938.392) como lector principal, `rec_topk_C.onnx` y `rec_topk_C_k.onnx` (990.763 y 943.373) para chino/japones y coreano, cuatro lectores `rec_topk_W_*.onnx` (entre 938.261 y 947.644 cada uno) para otros scripts, `rec_topk_H.onnx` (812.762) para manuscrito, `wordgraph_mt.onnx` (588.632) para layout y orden de lectura, `order.onnx` (122.340) para ordenacion de bloques, `wordgraph_tab.onnx` y `tab.onnx` (516.452 y 359.026) para estructura de tablas, `glyphtree_mt.onnx` (595.420) para matematicas desde glifos de PDF, `formdet.onnx` (220.422) para deteccion de formulas en escaneos y `mathenc.onnx`/`mathdec.onnx` (431.708 y 537.743) para lectura de formulas en escaneos.

Ademas, incluye una compuerta logistica de 25 pesos para matematicas en linea y un pequeno modelo de arbol para marcas de tachado y subrayado. El pipeline combina lectura de la capa de texto cuando esta disponible con OCR sobre las zonas escaneadas o con capa rota, y usa un lector de manuscrito dedicado para releer lineas con baja confianza. No se han publicado en la informacion disponible detalles sobre el volumen de datos de entrenamiento, la composicion del dataset ni el uso de RLHF/DPO.

## Capacidades

- Procesamiento de PDFs y escaneos: usa la capa de texto cuando es utilizable y OCR cuando la pagina es escaneada, es una imagen o la capa esta rota; las paginas mixtas combinan ambos.
- Analisis de layout: etiqueta bloques como texto, encabezado, lista, leyenda, nota al pie, elementos de pagina, figura, tabla o ecuacion, y los ordena en orden de lectura.
- Reconocimiento de tablas: genera tablas HTML con spans de fila y columna y filas de cabecera.
- OCR matematico: devuelve formulas como LaTeX, tanto desde la capa de texto como desde escaneos.
- Multilingue por enrutado de script: cubre latin, cirilico, griego, chino, japones, coreano, arabe, hebreo, scripts indicas, tailandes, lao, jemer, birmano, etiope, armenio, georgiano y cingales.
- Manuscrito: lector dedicado que vuelve a procesar lineas de baja confianza.
- Ejecucion en CPU sin GPU, con modelo exportado a ONNX.
- Deteccion de formulas en escaneos y manejo de matematicas en linea.
- Deteccion de marcas de tachado y subrayado mediante un pequeno modelo de arbol.
- No se menciona soporte de tool calling, function calling ni agentes multi-paso en la informacion disponible.

## Casos de uso

- Digitalizacion masiva de archivos historicos: el modelo puede procesar escaneos antiguos (el propio autor muestra ejemplos de 1844 y 1832) y devolver HTML con orden de lectura, lo que lo hace adecuado para proyectos de preservacion documental en los que no se dispone de GPU.
- Extraccion estructurada de tablas en informes financieros o cientificos: genera tablas HTML con spans y cabeceras, util para pipelines que necesitan datos tabulares a partir de PDFs escaneados sin infraestructura de aceleradores.
- Parsing de articulos cientificos con formulas: convierte formulas a LaTeX tanto desde la capa de texto como desde escaneos, lo que facilita la indexacion y busqueda de contenido matematico en repositorios como arXiv.
- Procesamiento de documentos multilingues en entornos corporativos: el enrutado por script permite atender documentos en chino, japones, coreano, arabe, indicas o cirilico con un unico modelo, simplificando el despliegue en organizaciones con corpus diversos.
- Digitalizacion de formularios y documentos administrativos: la etiqueta de formulario y la deteccion de layout permiten extraer campos y estructura de declaraciones, actas o expedientes escaneados.
- Transcripcion de manuscritos: el lector dedicado de manuscrito permite recuperar texto de documentos escritos a mano, como actas o cartas, con relectura de lineas de baja confianza.
- Despliegue en entornos edge o servidores sin GPU: al ejecutarse en CPU con 11 millones de parametros en ONNX, es viable en contenedores ligeros o equipos de sobremesa para tareas de OCR en tiempo casi real.

## Benchmarks y rendimiento

Los resultados publicados por el autor comparan Myna 1.0.0 con Indra OCR 1.2.0 y OCRia-nano 1.5.0 en cuatro benchmarks:

OmniParseBench (v1.10.11, 2.937 paginas, 16.288 tests; mayor es mejor):

| Metrica | Myna 1.0.0 | Indra OCR 1.2.0 | OCRia-nano 1.5.0 |
|---|---:|---:|---:|
| Headline | 83.0 | 78.2 | 78.3 |
| Text | 73.8 | 66.4 | 65.2 |
| Tables | 83.4 | 75.6 | 76.7 |
| Layout | 91.8 | 92.6 | 92.9 |

olmOCR-Bench (media de 7 splits; mayor es mejor):

| Metrica | Myna 1.0.0 | Indra OCR 1.2.0 | OCRia-nano 1.5.0 |
|---|---:|---:|---:|
| Headline (7 splits) | 67.1 | 62.8 | 58.9 |
| arXiv math | 72.3 | 62.4 | 61.1 |
| Old scans, math | 39.5 | 29.5 | 0.0 |
| Tables | 76.1 | 76.8 | 75.8 |
| Old scans | 29.7 | 28.3 | 28.1 |
| Headers and footers | 89.7 | 89.5 | 88.4 |
| Multi-column | 78.4 | 76.2 | 76.8 |
| Long tiny text | 84.2 | 77.2 | 81.7 |

OmniDocBench v1.5 (end-to-end; edit distance menor es mejor, TEDS mayor es mejor):

| Metrica | Myna 1.0.0 | Indra OCR 1.2.0 | OCRia-nano 1.5.0 |
|---|---:|---:|---:|
| Text edit | 0.1608 | 0.1612 | 0.2013 |
| Text edit, English | 0.077 | 0.095 | 0.142 |
| Text edit, Chinese | 0.206 | 0.193 | 0.236 |
| Formula edit | 0.283 | 0.500 | 0.994 |
| Table TEDS | 0.517 | 0.531 | 0.254 |
| Table TEDS (structure) | 0.647 | 0.629 | 0.285 |
| Reading order edit | 0.112 | 0.154 | 0.144 |

ParseBench-2 (mayor es mejor):

| Metrica | Myna 1.0.0 | Indra OCR 1.2.0 | OCRia-nano 1.5.0 |
|---|---:|---:|---:|
| Overall | 63.7 | 59.1 | 63.1 |
| Text | 69.2 | 71.3 | 74.7 |
| Formatting | 86.6 | 77.1 | 84.6 |
| Tables | 68.7 | 63.1 | 67.7 |
| Charts | 4.7 | 3.1 | 3.5 |
| Layout | 75.0 | 66.0 | 74.2 |
| Forms | 77.8 | 73.7 | 74.0 |

## Requisitos de hardware

- VRAM estimada para inferencia: 0 GB; el modelo esta disenado para ejecutarse en CPU. El tamano del repositorio es de 0,1 GB, lo que da una idea del espacio en disco necesario.
- GPU recomendadas: no se requiere GPU. No se han publicado recomendaciones de GPU en la informacion disponible.
- Cabe en consumer GPU: si, aunque no es necesario; al ser ONNX puede ejecutarse tambien en GPU, pero no se detallan requisitos.
- Opciones de despliegue: el formato es ONNX, por lo que puede ejecutarse con ONNX Runtime en CPU. No se mencionan integraciones con vLLM, llama.cpp, Ollama o TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: el autor indica que las mediciones de la demo son con CPU de un solo hilo, pero no se proporcionan cifras concretas de latencia o throughput en la informacion disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | OmniParseBench Headline | olmOCR-Bench Headline | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Myna 1.0.0 | 11,0 M (ensemble ONNX) | no disponible | 83.0 | 67.1 | Apache 2.0 | Hugging Face (greasebird/myna-ocr) |
| Indra OCR 1.2.0 | no disponible | no disponible | 78.2 | 62.8 | no disponible | no disponible |
| OCRia-nano 1.5.0 | no disponible | no disponible | 78.3 | 58.9 | no disponible | no disponible |

## Limitaciones y advertencias

- Los resultados de benchmarks son autoinformados por el autor; las diferencias en layout frente a los competidores no son estadisticamente significativas segun el propio analisis.
- En OmniDocBench, el text edit en chino es ligeramente peor que en Indra OCR (0.206 frente a 0.193), y en texto mixto frente a OCRia-nano el resultado es peor (0.420 frente a 0.370).
- En ParseBench-2, la puntuacion en charts es muy baja (4.7), lo que sugiere poca capacidad para interpretar graficos.
- No se han publicado detalles sobre sesgos, datos de entrenamiento ni riesgos de alucinacion en la informacion disponible; al ser un modelo OCR, el riesgo principal es la transcripcion erronea de texto, especialmente en manuscritos y escaneos antiguos.
- La licencia Apache 2.0 permite uso comercial, pero se recomienda revisar los terminos completos del repositorio.
- El modelo no es un LLM generativo, por lo que no soporta razonamiento conversacional ni tool calling; su ambito es el parseo de documentos.
- No se especifican limitaciones de longitud de contexto porque el procesamiento es por pagina/imagen.

## Enlaces

- Hugging Face: https://huggingface.co/greasebird/myna-ocr
- Repositorio GitHub: https://github.com/BevinV/myna-ocr
- Video demo: https://github.com/BevinV/myna-ocr/releases/download/v1.0.0/myna_hero.mp4
- arXiv referenciado en la model card: arXiv:2612.29204
