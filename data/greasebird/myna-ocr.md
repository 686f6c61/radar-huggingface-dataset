# greasebird/myna-ocr

## Resumen

Myna OCR 1.1.0 es un sistema de analisis y extraccion de documentos desarrollado por el usuario greasebird, pensado para ejecutarse integramente en CPU. Lee PDF e imagenes y devuelve HTML (o Markdown y JSON con cajas) en orden de lectura, con etiquetas de layout, tablas en HTML y formulas matematicas en LaTeX. La implementacion combina 21 redes ONNX pequenas: ninguna supera el millon de parametros y el conjunto suma 11,1 millones de pesos.

La relevancia del proyecto esta en su enfoque de eficiencia: no requiere GPU ni modelos de lenguaje de gran tamano, por lo que encaja en entornos de borde, servidores sin acelerador y pipelines de procesamiento masivo de documentos. Cubre deteccion de lineas de texto, refinado de geometria, orientacion de pagina, enrutado por escritura, reconocimiento de texto manuscrito, estructura de tablas, analisis de layout y OCR matematico a partir de glifos del PDF o de escaneos.

La version 1.1.0 se distribuye bajo licencia Apache 2.0 y esta orientada a tareas de image-to-text. La model card publica resultados propios frente a Indra OCR 1.2.0 y OCRia-nano 1.5.0 en OmniParseBench y olmOCR-Bench, con ventajas en texto, tablas y matematicas sobre escaneos antiguos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Conjunto de 21 redes ONNX pequenas (deteccion, layout, enrutado por escritura, reconocimiento, tablas, matematicas); pesos por red < 1 millon |
| Parametros totales | 11.117.015 pesos en el conjunto de redes ONNX |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo de vision/imagen a texto, no basado en ventana de contexto textual) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Multilingue: en, zh, ja, ko, ru, el, ar, he, hi, bn, ta, te, kn, ml, gu, pa, mr, ne, or, th, lo, km, my, am, hy, ka, si, fa, ur |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX |
| Libreria / runtime | onnx |
| Tamano del repositorio | 0,1 GB |
| Pipeline | image-to-text |

## Arquitectura y entrenamiento

Myna OCR 1.1.0 no emplea un transformer de gran tamano, sino un ensamblaje de 21 redes ONNX especializadas. Entre ellas: `det.onnx` (67.752 pesos, detector de lineas de texto), `refine.onnx` (60.598, refinado de geometria), `orient.onnx` (16.165, orientacion de pagina), enrutadores de escritura `router.onnx` y `router6.onnx`, lectores de reconocimiento `rec_topk.onnx` (938.392), `rec_topk_C.onnx` y `rec_topk_C_k.onnx` (chino/japones y coreano), cuatro lectores `rec_topk_W_*.onnx` para el resto de escrituras, `rec_topk_H.onnx` (812.762, lectura de texto manuscrito), `wordgraph_mt.onnx` (588.632, layout y orden de lectura), `order.onnx` (122.340), `wordgraph_tab.onnx` y `tab.onnx` (estructura de tablas), `glyphtree_mt.onnx` (595.420, matematicas a partir de glifos del PDF), `formdet.onnx` (554.760, deteccion de formulas en escaneos), y `mathenc.onnx` y `mathdec.onnx` (lectura de formulas en escaneos). Se anaden una compuerta logistica de 25 pesos para matematicas en linea y un pequeno modelo de arbol para marcas de tachado y subrayado.

El flujo de trabajo aprovecha la capa de texto del PDF cuando existe y recurre a OCR para paginas escaneadas, imagenes o capas corruptas, combinando ambos en paginas mixtas. Un lector dedicado de escritura a mano vuelve a procesar las lineas de baja confianza. La model card no detalla el corpus de entrenamiento, el numero de tokens ni si hubo RLHF o DPO; si documenta un solapamiento conocido de 7 lineas de entrenamiento en un archivo `DATA.md` referenciado. No se mencionan tecnicas como decodificacion especulativa o atencion lineal.

## Capacidades

- Extraccion de texto de PDF nativos, escaneos e imagenes, con soporte para paginas mixtas.
- Analisis de layout: clasificacion de bloques en texto, encabezado, lista, pie de foto, nota al pie, elementos de pagina, figura, tabla o ecuacion, con orden de lectura.
- Reconocimiento de tablas en HTML con filas, columnas, celdas combinadas y filas de cabecera.
- Conversion de formulas matematicas a LaTeX, tanto desde la capa de texto del PDF como desde escaneos.
- Lectura de multiples sistemas de escritura: latin, cirilico, griego, chino, japones, coreano, arabe, hebreo, escrituras indicas, thai, lao, jemer, birmano, etiopico, armenio, georgiano y cingales.
- Reconocimiento de escritura manual mediante un lector dedicado para lineas de baja confianza.
- Extraccion de graficos vectoriales como tablas de datos (tambien graficos de color plano en paginas con capa de texto).
- Salida en HTML, Markdown y JSON con cajas delimitadoras.
- Control fino por llamada o por caja: pistas de escritura y tipo de texto, y cajas a ignorar o anadir mediante `regions=`.
- Ejecucion en CPU sin GPU y con uso de memoria reducido (repositorio de 0,1 GB).

## Casos de uso

- Digitalizacion masiva de archivos historicos: escaneos de siglos pasados y documentos de archivo se procesan en CPU con OCR y reconocimiento de manuscrito, sin depender de GPU, lo que permite paralelizar en granjas de servidores convencionales.
- Conversion de PDF a Markdown para RAG y bases de conocimiento: la salida en Markdown y HTML con orden de lectura permite alimentar pipelines de recuperacion con estructura preservada, incluidas tablas y formulas.
- Extraccion de tablas en informes financieros y tecnicos: la deteccion de estructura de tablas con celdas combinadas y cabeceras devuelve tablas HTML listas para convertir a CSV o bases de datos.
- Procesamiento de articulos cientificos: la conversion de formulas a LaTeX y la preservacion de layout facilitan la indexacion y reedicion de papers con matematicas.
- Lectura de formularios y documentos manuscritos: el lector de escritura a mano reanaliza lineas de baja confianza, util en actas, declaraciones o registros historicos.
- Despliegue en dispositivos de borde o entornos sin acelerador: al ejecutarse en CPU con ONNX Runtime, encaja en servidores modestos, portatiles o entornos aislados con requisitos de privacidad (procesamiento local sin subida de datos).
- Extraccion de datos de graficos: graficos vectoriales convertidos a tablas de datos permiten recuperar series numericas de informes sin acceso a la fuente original.
- Pipelines multilingues de documentos: el enrutado por escritura cubre mas de veinte idiomas y sistemas, util en organismos con fondos documentales heterogeneos.

## Benchmarks y rendimiento

Resultados publicados en la model card (puntuaciones propias con el mismo evaluador y las mismas paginas para todos los sistemas; mayor es mejor).

OmniParseBench (scorer v1.10.11, 2.937 paginas, 16.288 tests):

| Metrica | Myna 1.1.0 | Indra OCR 1.2.0 | OCRia-nano 1.5.0 |
|---|---:|---:|---:|
| Headline | 84,0 | 78,2 | 78,3 |
| Texto | 75,7 | 66,4 | 65,2 |
| Tablas | 84,9 | 75,6 | 76,7 |
| Layout | 91,5 | 92,6 | 92,9 |

olmOCR-Bench (scorer oficial, media de 7 splits, sin el split de baseline):

| Metrica | Myna 1.1.0 | Indra OCR 1.2.0 | OCRia-nano 1.5.0 |
|---|---:|---:|---:|
| Headline (7 splits) | 69,6 | 62,8 | 58,9 |
| arXiv math | 84,7 | 62,4 | 61,1 |
| Escaneos antiguos, matematicas | 45,6 | 29,5 | 0,0 |
| Tablas | 75,3 | 76,8 | 75,8 |
| Escaneos antiguos | 29,5 | 28,3 | 28,1 |
| Cabeceras y pies | 89,3 | 89,5 | 88,4 |

La model card indica que Myna supera a Indra OCR en 1.265 tests (IC 95% +1.067 a +1.453) y a OCRia-nano en 1.299 (+1.084 a +1.514). No se han publicado en la informacion disponible resultados de MMLU, HumanEval ni GSM8K, que no aplican a un modelo de OCR.

## Requisitos de hardware

- VRAM: no requiere GPU; el conjunto de pesos ONNX ocupa 11,1 millones de parametros y el repositorio completo 0,1 GB, por lo que cabe en memoria RAM de cualquier equipo moderno.
- GPU recomendadas: no aplica; el diseno es de inferencia en CPU con ONNX Runtime.
- Compatibilidad con GPU de consumo: no necesaria. Puede ejecutarse en CPU de portatiles y equipos de escritorio; la model card cita mediciones con un hilo de CPU de un Intel Core Ultra 7 265K.
- Opciones de despliegue: ONNX Runtime; la model card ofrece ejecucion en navegador (via WebAssembly/ONNX en el cliente) y una demo en Hugging Face Spaces. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no se publican cifras agregadas; la model card indica que los tiempos del video de ejemplo corresponden a un hilo de CPU de un Intel Core Ultra 7 265K.

## Comparativa con modelos similares

| Modelo | Parametros / tamano | Enfoque | OmniParseBench | olmOCR-Bench | Licencia | Disponibilidad |
|---|---|---:|---:|---:|---|---|
| Myna OCR 1.1.0 | 11,1 M (21 redes ONNX) | OCR y parseo de documentos en CPU | 84,0 | 69,6 | Apache 2.0 | Hugging Face, repo GitHub, demo web |
| Indra OCR 1.2.0 | No disponible | Parser de documentos | 78,2 | 62,8 | No disponible | Comparado en la model card |
| OCRia-nano 1.5.0 | No disponible | Parser de documentos | 78,3 | 58,9 | No disponible | Comparado en la model card |

## Limitaciones y advertencias

- Los benchmarks son mediciones propias del autor con su propio evaluador y paginas; la model card advierte que se usaron para elegir entre builds y que las diferencias pequenas deben interpretarse con cautela.
- Existe un solapamiento conocido de 7 lineas de entrenamiento con los benchmarks, documentado en `DATA.md`.
- En layout, Myna queda ligeramente por detras de Indra OCR y OCRia-nano (91,5 frente a 92,6 y 92,9), y en tablas de olmOCR-Bench tambien (75,3 frente a 76,8).
- El rendimiento en escaneos antiguos es bajo en terminos absolutos (29,5 en olmOCR-Bench), aunque superior a los comparados.
- No se detallan sesgos conocidos ni tasas de alucinacion en la informacion disponible; al ser un sistema de OCR, los errores se manifiestan como transcripciones incorrectas mas que como contenido inventado.
- La model card no especifica la composicion del dataset de entrenamiento ni el proceso de validacion.
- Licencia Apache 2.0: permite uso comercial con atribucion y sin restricciones copyleft, pero conviene revisar los terminos de las dependencias de ONNX Runtime.
- El soporte de escritura a mano se limita a un lector dedicado para lineas de baja confianza; no se detallan tasas de acierto especificas por escritura.
- El soporte de extraccion de graficos se limita a graficos vectoriales y de color plano en paginas con capa de texto.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/greasebird/myna-ocr
- Repositorio GitHub: https://github.com/BevinV/myna-ocr
- Demo en navegador: https://bevinv.github.io/myna-ocr/browser/
- Sitio de demostracion y resultados: https://bevinv.github.io/myna-ocr/
- Hugging Face Spaces: https://huggingface.co/spaces/hugging-apps/myna-ocr
- Video de ejemplo (release v1.1.0): https://github.com/BevinV/myna-ocr/releases/download/v1.1.0/myna_hero.mp4
- Referencia arXiv citada en la model card: arXiv:2612.29204
