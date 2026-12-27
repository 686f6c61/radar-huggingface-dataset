# extraplus/myna-ocr

## Resumen

Myna OCR 1.1.0 es un parser de documentos desarrollado por extraplus (repositorio GitHub de BevinV) que convierte PDF e imagenes en HTML en orden de lectura, con etiquetas de layout, tablas y formulas matematicas en LaTeX. Su rasgo diferenciador es que toda la inferencia se ejecuta en CPU: el sistema se compone de 21 redes ONNX pequenas, cada una con menos de un millon de pesos y un total de 11,1 millones de parametros, sin necesidad de GPU.

El modelo aborda el problema del document parsing de extremo a extremo: deteccion de lineas de texto, refinado de geometria, orientacion de pagina, enrutado por escritura (script routing), reconocimiento de texto con lectores especializados, analisis de layout y orden de lectura, reconocimiento de estructura de tablas, extraccion de matematicas desde glifos PDF y lectura de formulas en escaneos, ademas de un lector dedicado de escritura manuscrita. Soporta 29 idiomas y escrituras (latin, cirilico, griego, chino, japones, coreano, arabe, hebreo, escrituras indicas, thai, lao, khmer, myanmar, etiopico, armenio, georgiano y cingales).

Su relevancia actual radica en que demuestra que es posible obtener calidad competitiva en benchmarks de document parsing (84,0 en OmniParseBench, 69,6 en olmOCR-Bench) con un paquete de 0,1 GB desplegable en CPU y en entornos edge, lo que lo hace suitable para procesado por lotes en servidores sin GPU o para ejecucion local en el navegador.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Conjunto de 21 redes ONNX pequenas (detectores, clasificadores, lectores y decodificadores de secuencia); arquitectura base no detallada en la informacion disponible |
| Parametros totales | 11.117.015 pesos en total; cada red individual tiene menos de 1 millon de pesos |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No disponible (nivel de linea/bloque de pagina; no se especifica ventana de tokens) |
| Tipos de cuantizacion | No disponible (los pesos se distribuyen en formato ONNX; no se documentan variantes cuantizadas) |
| Idiomas soportados | 29: multilingue; ingles, chino, japones, coreano, ruso, griego, arabe, hebreo, hindi, bengali, tamil, telugu, kannada, malayalam, guyarati, punyabi, marathi, nepali, oriya, thai, lao, khmer, myanmar, amharico, armenio, georgiano, cingales, persa y urdu |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (libreria `onnx`; repo de 0,1 GB) |

## Arquitectura y entrenamiento

Myna OCR no es una unica red neuronal grande, sino un pipeline de 21 modelos ONNX especializados que colaboran por etapas. La tabla de la model card desglosa los pesos por componente: `det.onnx` (67.752), `refine.onnx` (60.598), `orient.onnx` (16.165), `router.onnx` y `router6.onnx` (31.237 y 16.936) para enrutado de escritura, `rec_topk.onnx` (938.392) como lector principal para latin/cirilico/griego y otros, `rec_topk_C.onnx` y `rec_topk_C_k.onnx` (934.634 y 943.373) para chino/japones y coreano, cuatro modelos `rec_topk_W_*.onnx` (entre 762.526 y 947.644 cada uno) para el resto de escrituras, `rec_topk_H.onnx` (812.762) para manuscrito, `wordgraph_mt.onnx` (588.632) para layout y orden de lectura, `order.onnx` (122.340) para ordenacion de bloques, `wordgraph_tab.onnx` y `tab.onnx` (516.452 y 359.026) para estructura de tablas, `glyphtree_mt.onnx` (595.420) para matematicas desde glifos PDF, `formdet.onnx` (554.760) para deteccion de formulas en escaneos, y `mathenc.onnx`/`mathdec.onnx` (431.708 y 537.743) como lector de formulas para escaneos. Ademas, se incluye una compuerta logistica de 25 pesos para matematicas en linea y un pequeno arbol de decision para tachados y subrayados.

No se documentan en la informacion disponible los detalles de composicion del dataset de entrenamiento, el numero de tokens vistos, ni si se emplearon tecnicas de RLHF o DPO. La model card menciona que se uso un conjunto de benchmarks (OmniParseBench y olmOCR-Bench) para elegir entre builds y que existe un solapamiento conocido de 7 lineas de entrenamiento descrito en `DATA.md`, lo que implica que el autor documenta parcialmente la procedencia de datos en el repositorio.

## Capacidades

- Parsing de PDF nativo y de imagenes: las paginas con capa de texto se leen de la capa; los escaneos, imagenes y capas corruptas se procesan por OCR; las paginas mixtas combinan ambos.
- Analisis de layout: etiquetado de bloques como texto, encabezado, lista, pie de pagina, nota al pie, elemento de pagina, figura, tabla o ecuacion, con orden de lectura.
- Reconocimiento de tablas: generacion de tablas HTML con spans de fila y columna y filas de cabecera.
- Reconocimiento de matematicas: extraccion de formulas como LaTeX tanto desde la capa de texto PDF (via glifos) como desde escaneos (incluyendo formulas display y en linea).
- Reconocimiento de escritura manuscrita mediante un lector dedicado que reprocesa lineas de baja confianza.
- Reconocimiento de graficos: los graficos vectoriales (y las imagenes de grafico de color plano en paginas con capa de texto) se devuelven como tablas de datos.
- Soporte multilingue con enrutado por escritura: 29 idiomas/escrituras incluyendo latin, cirilico, griego, CJK, arabe, hebreo, indicas, thai, lao, khmer, myanmar, etiopico, armenio, georgiano y cingales.
- Formatos de salida: HTML, Markdown y JSON con cajas delimitadoras.
- Control por llamada o por caja: pistas de escritura y tipo de texto, y capacidad de ignorar o anadir regiones mediante el parametro `regions=`.
- Ejecucion en CPU sin GPU; entrega en 0,1 GB de pesos.

## Casos de uso

- Digitalizacion masiva de archivos historicos: el modelo lee escaneos antiguos (la model card muestra un ejemplo de tabla escaneada de 1844 y un affidavit manuscrito de 1832) y devuelve HTML con orden de lectura, etiquetas de layout y tablas, lo que permite ingestar corpus de archivos nacionales en servidores CPU sin provisionar GPU.
- Conversion de PDF academicos a Markdown con formulas: extrae formulas LaTeX (desde capa de texto y desde escaneos) y estructura de secciones, adecuado para construir corpus de investigacion y alimentar buscadores o bases de conocimiento citables.
- Extraccion de tablas de documentos financieros y administrativos: genera tablas HTML con spans de fila y columna y filas de cabecera, util para balance, facturas o informes que luego se convierten a CSV/JSON.
- Procesado en edge o en dispositivo sin conexion: al ejecutarse en ONNX Runtime sobre CPU y pesar 0,1 GB, se puede embeber en herramientas de escritorio, intranets sin GPU o entornos air-gapped para digitalizacion local.
- Pipeline de OCR de escritura manuscrita en formularios: el lector `rec_topk_H.onnx` reprocesa lineas de baja confianza, util para digitalizar formularios manuscritos donde el texto impreso y la letra conviven.
- Aplicaciones en navegador con privacidad: la demo oficial en navegador ejecuta el modelo localmente sin subida de archivos, lo que facilita herramientas de conversion PDF-a-Markdown para usuarios finales con requisitos de confidencialidad.
- Extraccion de datos de graficos tecnicos: los graficos vectoriales y algunos graficos de color plano se devuelven como tablas de datos, lo que permite reutilizar figuras de papers e informes sin transcripcion manual.
- Procesamiento de documentos multilingues o multiscript: el enrutado de escritura cubre 29 idiomas y escrituras, util para archivos con mezcla de latin, cirilico, arabe, indicas o CJK.

## Benchmarks y rendimiento

La model card reporta resultados medidos por el autor con un mismo scorer y las mismas paginas para todos los sistemas. Las filas de otros parsers reutilizan salidas almacenadas de las versiones indicadas. Los intervalos de confianza son bootstraps pareados por pagina o documento.

### OmniParseBench (scorer v1.10.11, 2.937 paginas, 16.288 pruebas; mayor es mejor)

| Metrica | Myna 1.1.0 | Indra OCR 1.2.0 | OCRia-nano 1.5.0 |
|---|---:|---:|---:|
| Headline | **84,0** | 78,2 | 78,3 |
| Text | **75,7** | 66,4 | 65,2 |
| Tables | **84,9** | 75,6 | 76,7 |
| Layout | 91,5 | 92,6 | **92,9** |

Myna pasa 1.265 pruebas mas que Indra OCR (IC 95 % +1.067 a +1.453) y 1.299 mas que OCRia-nano (+1.084 a +1.514).

### olmOCR-Bench (scorer oficial; media de 7 splits, split baseline excluido; mayor es mejor)

| Metrica | Myna 1.1.0 | Indra OCR 1.2.0 | OCRia-nano 1.5.0 |
|---|---:|---:|---:|
| Headline (7 splits) | **69,6** | 62,8 | 58,9 |
| arXiv math | **84,7** | 62,4 | 61,1 |
| Old scans, math | **45,6** | 29,5 | 0,0 |
| Tables | 75,3 | **76,8** | 75,8 |
| Old scans | **29,5** | 28,3 | 28,1 |
| Headers and footers | 89,3 | **89,5** | 88,4 |
| Multi-column | no disponible (dato cortado en la model card) | no disponible | no disponible |

Nota: la model card indica que en las primeras cuatro tablas cada parser puede usar la capa de texto propia del PDF, y que la tabla posterior lee cada pagina como imagen; no se dispone del contenido completo de esa ultima tabla en la informacion proporcionada. No se publican resultados de benchmarks clasicos tipo MMLU, HumanEval o GSM8K por no ser un modelo de lenguaje generativo general.

## Requisitos de hardware

- VRAM estimada: 0 GB (ejecucion en CPU); el paquete de pesos ocupa 0,1 GB en disco, por lo que cabe en memoria RAM de cualquier portatil.
- GPU: no requerida ni mencionada; el modelo esta disenado para inferencia en CPU con ONNX Runtime.
- Consumo en consumer: cabe en cualquier equipo, incluidos dispositivos edge y navegador. La model card mide tiempos en un hilo de CPU de un Intel Core Ultra 7 265K, sin datos agregados de throughput global.
- Opciones de despliegue: ONNX Runtime como runtime principal; la distribucion es via ONNX, por lo que se integra con TensorFlow/PyTorch no aplica. No se documentan integraciones especificas con vLLM, llama.cpp, Ollama o TGI (no procede para este tipo de pipeline).
- Latencia y throughput: no se proporcionan cifras agregadas; la model card solo referencia los tiempos de la demo sobre una CPU Intel Core Ultra 7 265K a un hilo.

## Comparativa con modelos similares

| Modelo | Parametros / tamano | Contexto | OmniParseBench Headline | olmOCR-Bench Headline | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Myna OCR 1.1.0 | 11,1 M (21 redes ONNX), repo 0,1 GB | no disponible (nivel de bloque) | 84,0 | 69,6 | Apache-2.0 | Hugging Face, demo web y HF Spaces |
| Indra OCR 1.2.0 | no disponible | no disponible | 78,2 | 62,8 | no disponible | comparado en la model card |
| OCRia-nano 1.5.0 | no disponible | no disponible | 78,3 | 58,9 | no disponible | comparado en la model card |

Myna supera a ambos alternativas en headline de OmniParseBench (84,0 frente a 78,2 y 78,3) y en olmOCR-Bench (69,6 frente a 62,8 y 58,9), con ventaja especialmente marcada en arXiv math (84,7 frente a 62,4 y 61,1) y en old scans con matematicas (45,6 frente a 29,5 y 0,0). En layout dentro de OmniParseBench, OCRia-nano obteniene 92,9 y Indra 92,6, ligeramente por encima de Myna (91,5); en tablas de olmOCR-Bench, Indra obtiene 76,8 frente a 75,3 de Myna.

## Limitaciones y advertencias

- Riesgo de alucinacion en OCR: en escaneos muy degradados, manuscritos complicados o escrituras poco representadas, el pipeline puede producir transcripciones incorrectas, especialmente en formulas y tablas.
- Ruido de medicion en los benchmarks: la model card advierte que los benchmarks se usaron para elegir builds y que existen diferencias pequenas que deben leerse con cautela; hay un solapamiento conocido de 7 lineas de entrenamiento descrito en `DATA.md`.
- Contexto limitado: el parser trabaja a nivel de linea y bloque, no mantiene un contexto conversacional largo; no se dispone de longitud de contexto documentada.
- Cobertura linguistica: aunque cubre 29 escrituras, no se detallan metricas por idioma; las escrituras menos frecuentes podrian tener peor rendimiento.
- Licencia: Apache-2.0 permite uso comercial con atribucion y sin restricciones copyleft, pero conviene revisar las condiciones del resto de componentes descargados (ONNX Runtime, dependencias).
- Despliegue: no hay datos publicados de latencia o throughput agregados, por lo que los tiempos de produccion deben medirse en el hardware objetivo; la ejecucion es por lotes en CPU, lo que puede ser un cuello de botella en volumenes muy altos.
- Los resultados reportados son mediciones del autor con su propio scorer y paginas seleccionadas; no hay una evaluacion independiente publicada en la informacion disponible.
- El repo tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica que la version 1.1.0 es muy reciente y su adopcion en produccion aun no esta contrastada.

## Enlaces

- Hugging Face: https://huggingface.co/extraplus/myna-ocr
- Demo en navegador: https://bevinv.github.io/myna-ocr/browser/
- Sitio de demo, resultados y write-up: https://bevinv.github.io/myna-ocr/
- Myna OCR en Hugging Face Spaces: https://huggingface.co/spaces/hugging-apps/myna-ocr
- Repositorio y release (GitHub): https://github.com/BevinV/myna-ocr/releases/download/v1.1.0/myna_hero.mp4
- Referencia arXiv citada en la model card: arXiv:2612.29204
- Documentacion de datos (mencionada en la model card): `DATA.md` (en el repositorio del proyecto)
