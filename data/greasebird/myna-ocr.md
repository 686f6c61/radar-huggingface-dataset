# greasebird/myna-ocr

## Resumen

Myna OCR 1.0.0 es un parser de documentos desarrollado por greasebird (repositorio GitHub BevinV/myna-ocr) que se ejecuta íntegramente en CPU y devuelve HTML en orden de lectura con etiquetas de layout, tablas y fórmulas matemáticas en LaTeX. No es un modelo monolítico de lenguaje: está construido como un pipeline de 21 redes ONNX pequeñas, cada una con menos de 1 millón de pesos y un total de 11.014.887 parámetros, lo que explica que el repositorio ocupe aproximadamente 0,1 GB.

El modelo resuelve el problema del parseo documental de extremo a extremo: lee PDFs (aprovechando la capa de texto cuando existe y aplicando OCR cuando no), imágenes y escaneos, detecta líneas de texto, refina su geometría, enruta por escritura, reconoce texto en más de 30 sistemas de escritura, reconstruye el orden de lectura y extrae tablas y matemáticas. Su relevancia actual radica en que ofrece calidad competitiva frente a sistemas OCR de mayor tamaño sin requerir GPU, lo que lo hace adecuado para despliegues en servidor sin acelerador, entornos con restricciones de memoria y procesamiento por lotes de grandes volúmenes documentales.

La licencia es Apache 2.0, el pipeline declarado es image-to-text y la librería es ONNX. El modelo fue creado el 18 de diciembre de 2026 y cuenta con 595 descargas y 25 likes en Hugging Face en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Pipeline de 21 redes neuronales ONNX pequeñas (detector de líneas, refinado geométrico, orientación, enrutado por escritura, lectores de reconocimiento, layout/orden de lectura, estructura de tablas, detección y reconocimiento de fórmulas) |
| Parametros totales | 11.014.887 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo de visión/OCR, no de contexto textual) |
| Tipos de cuantizacion | No disponible (los pesos se distribuyen en formato ONNX; no se especifican variantes cuantizadas) |
| Idiomas soportados | Multilingüe: en, zh, ja, ko, ru, el, ar, he, hi, bn, ta, te, kn, ml, gu, pa, mr, ne, or, th, lo, km, my, am, hy, ka, si, fa, ur |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (21 ficheros .onnx, más una puerta logística de 25 pesos y un pequeño modelo de árbol para marcas de tachado y subrayado) |

## Arquitectura y entrenamiento

Myna no es un transformer de lenguaje único, sino un conjunto orquestado de redes ONNX especializadas. El desglose publicado en la model card es el siguiente: `det.onnx` (67.752 pesos, detector de líneas de texto), `refine.onnx` (60.598, refinado de geometría de línea), `orient.onnx` (16.165, orientación de página), `router.onnx` y `router6.onnx` (31.237 y 16.936, enrutado por escritura), `rec_topk.onnx` (938.392, lector principal para latino, cirílico, griego y otros), `rec_topk_C.onnx` y `rec_topk_C_k.onnx` (990.763 y 943.373, lectores de chino/japonés y coreano), cuatro `rec_topk_W_*.onnx` (entre 938.261 y 947.644 cada uno, para el resto de escrituras), `rec_topk_H.onnx` (812.762, lector de manuscrito), `wordgraph_mt.onnx` (588.632, layout y orden de lectura), `order.onnx` (122.340, ordenación de bloques), `wordgraph_tab.onnx` y `tab.onnx` (516.452 y 359.026, estructura de tablas), `glyphtree_mt.onnx` (595.420, matemáticas a partir de glifos de PDF), `formdet.onnx` (220.422, detección de fórmulas en escaneos) y `mathenc.onnx` / `mathdec.onnx` (431.708 y 537.743, lectura de fórmulas en escaneos).

La innovación técnica destacable es el diseño de enrutado por escritura: en lugar de un único modelo grande multilingüe, un router decide qué lector especializado procesa cada línea, lo que permite mantener cada red por debajo del millón de pesos y ejecutar todo en CPU. Además, hay un lector de manuscrito dedicado que vuelve a leer las líneas con baja confianza, y una puerta logística de 25 pesos para matemáticas en línea. No se han publicado en la información disponible detalles sobre el número de tokens de entrenamiento, la composición del dataset ni si se empleó RLHF o DPO.

## Capacidades

- Parseo de PDFs y escaneos: las páginas con capa de texto utilizable se leen de la capa; las escaneadas, imágenes y capas corruptas pasan por OCR; las páginas mixtas combinan ambos.
- Análisis de layout: etiquetado de bloques como texto, encabezado, lista, pie de figura, nota al pie, elementos de página (page furniture), figura, tabla o ecuación, con orden de lectura.
- Reconocimiento de tablas: salida en HTML con celdas combinadas por fila y columna y filas de cabecera.
- Matemáticas: fórmulas procedentes de la capa de texto y de escaneos convertidas a LaTeX.
- Cobertura de escrituras: latino, cirílico, griego, chino, japonés, coreano, árabe, hebreo, escrituras índicas, tailandés, lao, jemer, birmano, etíope, armenio, georgiano y cingalés, mediante lectores enrutados por escritura.
- Manuscrito: lector específico que reprocesa líneas de baja confianza.
- Ejecución en CPU sin GPU.
- No se menciona soporte de tool calling, function calling, agentes ni modo de razonamiento; el modelo es de imagen a texto, no un LLM conversacional.

## Casos de uso

- Digitalización masiva de archivos históricos: el modelo procesa escaneos antiguos (la model card muestra ejemplos de una tabla escaneada de 1844 y una declaración manuscrita de 1832) y devuelve HTML en orden de lectura, lo que permite indexar fondos documentales sin GPU y a coste bajo por página.
- Extracción de tablas de informes financieros: la salida HTML con celdas combinadas y cabeceras permite alimentar pipelines de ETL que convierten tablas de PDF a estructuras tabulares, con TEDS de 0,517 en OmniDocBench v1.5.
- Conversión de artículos científicos a LaTeX: las fórmulas de la capa de texto y de escaneos se emiten como LaTeX (error de edición de fórmula de 0,283 en OmniDocBench v1.5), útil para reconstruir preprints y documentación técnica.
- Procesamiento de documentos multilingües: con más de 30 escrituras soportadas y enrutado por escritura, es adecuado para organismos que manejan documentación en árabe, hindi, tailandés, georgiano o amárico en un mismo flujo.
- OCR de manuscritos en entornos de archivo: el lector dedicado de manuscrito reprocesa líneas de baja confianza, lo que reduce la necesidad de revisión manual en actas y registros.
- Despliegue en servidores sin acelerador: al ejecutarse en CPU con 11 millones de parámetros totales, encaja en contenedores con pocos recursos, entornos edge y procesamiento por lotes nocturno.
- Extracción de estructura para RAG documental: el etiquetado de layout y el orden de lectura permiten trocear documentos respetando secciones, listas y notas al pie antes de indexarlos.

## Benchmarks y rendimiento

Resultados publicados por el autor (todos los sistemas puntuados con el mismo scorer y las mismas páginas; intervalos de confianza por bootstrap pareado):

OmniParseBench (scorer v1.10.11, 2.937 páginas, 16.288 tests; mayor es mejor):

| Metrica | Myna 1.0.0 | Indra OCR 1.2.0 | OCRia-nano 1.5.0 |
|---|---:|---:|---:|
| Headline | 83.0 | 78.2 | 78.3 |
| Text | 73.8 | 66.4 | 65.2 |
| Tables | 83.4 | 75.6 | 76.7 |
| Layout | 91.8 | 92.6 | 92.9 |

olmOCR-Bench (scorer oficial; media de 7 splits, split baseline excluido; mayor es mejor):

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

OmniDocBench v1.5 (extremo a extremo; distancia de edición, menor es mejor; TEDS, mayor es mejor):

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
| Tables | 68 (dato truncado en la model card) | no disponible | no disponible |

Diferencias pareadas publicadas: en OmniParseBench, Myna supera a Indra OCR en 1.028 tests (IC 95% +830 a +1.231) y a OCRia-nano en 1.062 (+857 a +1.275); las diferencias de layout no son significativas. En olmOCR-Bench, +4,3 puntos sobre Indra OCR (IC 95% +2,7 a +6,0) y +8,3 sobre OCRia-nano (+6,4 a +10,3). En OmniDocBench v1.5, frente a Indra OCR mejora de forma significativa en texto inglés, fórmulas y orden de lectura, sin ninguna fila significativamente peor; frente a OCRia-nano todas las filas mejoran salvo texto mixto (0,420 frente a 0,370).

## Requisitos de hardware

- VRAM estimada: no aplica; el modelo está diseñado para ejecutarse en CPU sin GPU. El repositorio completo ocupa aproximadamente 0,1 GB, por lo que cabe holgadamente en memoria RAM de cualquier equipo moderno.
- GPU recomendadas: no son necesarias. No se han publicado requisitos de GPU en la información disponible.
- Cabe en GPU de consumo: el modelo no requiere GPU; funcionaría en cualquier GPU si se ejecutase en ONNX Runtime con backend GPU, aunque el diseño declarado es de CPU.
- Opciones de despliegue: los pesos están en formato ONNX, por lo que el despliegue natural es ONNX Runtime. No se mencionan integraciones con vLLM, llama.cpp, Ollama o TGI (no aplicables a un pipeline OCR de este tipo). Existen una demo web en el sitio del proyecto y un Space de Hugging Face.
- Latencia y throughput: la model card indica que los tiempos mostrados en el vídeo de demostración son de CPU monohilo, pero no publica cifras concretas de latencia o throughput en la información disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Enfoque | OmniParseBench (headline) | olmOCR-Bench (headline) | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Myna 1.0.0 | 11,0 M (21 redes ONNX) | Pipeline OCR/parseo en CPU | 83.0 | 67.1 | Apache 2.0 | Hugging Face y GitHub |
| Indra OCR 1.2.0 | No disponible | Parser documental | 78.2 | 62.8 | No disponible | No disponible en la información |
| OCRia-nano 1.5.0 | No disponible | Parser documental | 78.3 | 58.9 | No disponible | No disponible en la información |

Myna destaca por ser el único de los tres del que se publica un tamaño explícito (11 millones de pesos) y por ejecutarse en CPU. Frente a Indra OCR gana en texto, tablas, matemáticas y lectura de escaneos antiguos; frente a OCRia-nano gana en prácticamente todas las métricas salvo texto mixto y layout, donde las diferencias no son significativas o favorecen ligeramente a la competencia.

## Limitaciones y advertencias

- Los datos de entrenamiento (número de tokens, composición del dataset, uso de RLHF o DPO) no están disponibles, lo que dificulta evaluar sesgos y cobertura real.
- El rendimiento en escaneos antiguos es bajo en términos absolutos: 29,7 en olmOCR-Bench para "Old scans" y 39,5 en "Old scans, math", por lo que documentos históricos degradados seguirán requiriendo revisión humana.
- El texto en chino obtiene peor resultado que Indra OCR (0,206 frente a 0,193 en distancia de edición) y el texto mixto es peor que OCRia-nano (0,420 frente a 0,370).
- El layout no supera significativamente a los competidores (91,8 frente a 92,6 y 92,9 en OmniParseBench), por lo que no debe asumirse mejora en ordenación de bloques.
- La licencia Apache 2.0 permite uso comercial, pero conviene verificar las licencias de los datasets de evaluación y de los modelos de los que deriven los datos de entrenamiento, no detallados.
- Al ser un pipeline de 21 redes orquestadas, la integración requiere ejecutar la cadena completa y gestionar el enrutado por escritura y los umbrales de confianza; no es un único fichero de pesos.
- No se especifican tipos de cuantización ni variantes optimizadas; el despliegue se limita al formato ONNX publicado.
- El dato de ParseBench-2 para tablas aparece truncado en la model card ("68."), por lo que no puede citarse con precisión.

## Enlaces

- Hugging Face: https://huggingface.co/greasebird/myna-ocr
- Repositorio GitHub: https://github.com/BevinV/myna-ocr
- Demo web: https://bevinv.github.io/myna-ocr/
- Hugging Face Space: https://huggingface.co/spaces/hugging-apps/myna-ocr
- Vídeo de demostración: https://github.com/BevinV/myna-ocr/releases/download/v1.0.0/myna_hero.mp4
- Artículo referenciado en la model card: arXiv:2612.29204
