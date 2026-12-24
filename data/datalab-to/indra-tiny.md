# datalab-to/indra-tiny

## Resumen

Indra Tiny es el conjunto de modelos más pequeño de Indra OCR, desarrollado por Datalab (datalab-to). Se compone de 6 modelos ONNX que suman 975 KB de pesos en total y cubren el pipeline completo de análisis de documentos: detección de líneas de texto, reconocimiento de caracteres, corrección de rotación e inclinación de página, etiquetado de bloques de layout (10 tipos), ordenación de bloques en orden de lectura y reconstrucción de tablas a HTML con `rowspan` y `colspan`.

Su propuesta de valor es ejecutar parsing de documentos íntegramente en CPU con ONNX Runtime, sin PyTorch ni GPU, e incluso dentro de una página web. Está orientado a documentos impresos en alfabeto latino (escaneos, fotos de páginas y PDF) donde el tamaño importa: aplicaciones web, dispositivos en el borde o una primera pasada rápida en un pipeline de CPU.

La relevancia actual radica en que consigue 66,22 sobre 100 en OmniParseBench (donde PP-OCRv6 small obtiene 20,45 y Tesseract 13,41) con un tamaño de 0,98 MB frente a los 31,2 MB de PP-OCRv6 small y los 4,1 MB de Tesseract.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Conjunto de 6 modelos ONNX (deteccion, reconocimiento, orientacion, orden de layout y segmentacion de tablas); arquitectura interna no disponible |
| Parametros totales | No disponible (975 KB de pesos en total entre los 6 modelos) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Pesos INT4 en `orient`, `tsr_split` y `tsr_rel`; cuantizacion de `det`/`rec` no disponible |
| Idiomas soportados | Documentos impresos en alfabeto latino (ingles y otras lenguas latinas); capas de texto de PDF digital en cualquier alfabeto |
| Licencia | Apache 2.0 (pesos y codigo `indra-ocr`) |
| Formato de pesos | ONNX (6 ficheros: `det.onnx`, `rec.onnx`, `orient.onnx`, `order.onnx`, `tsr_split.onnx`, `tsr_rel.onnx`), mas `meta.json` y `table_verify.json` |

## Arquitectura y entrenamiento

Indra Tiny es un pipeline modular de 6 modelos ONNX, no un unico modelo end-to-end. Cada fichero cumple una funcion concreta: `det.onnx` localiza lineas de texto, `rec.onnx` lee cada linea en caracteres latinos, `orient.onnx` detecta la rotacion de pagina, `order.onnx` etiqueta bloques de layout (10 tipos) y los ordena en orden de lectura, y `tsr_split.onnx` junto con `tsr_rel.onnx` detectan filas, columnas y celdas con expansion en tablas. Los ficheros `meta.json` y `table_verify.json` contienen vocabulario, etiquetas y configuracion que lee el paquete `indra-ocr`.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni sobre el uso de RLHF o DPO. La model card indica que las 2.937 paginas de OmniParseBench 1.0.0rc1 no se usaron en entrenamiento. Se especifica que `orient`, `tsr_split` y `tsr_rel` almacenan pesos INT4, lo que explica parcialmente el tamano sub-1 MB del conjunto. El detalle de como los modelos caben en menos de 1 MB se documenta en el blog de lanzamiento de Datalab.

## Capacidades

- Deteccion de lineas de texto en imagenes de documentos (escaneos, fotos y PDF).
- Reconocimiento de texto impreso en alfabeto latino.
- Correccion de rotacion e inclinacion de pagina.
- Clasificacion de bloques de layout en 10 tipos y ordenacion en orden de lectura.
- Reconstruccion de tablas a HTML, incluyendo celdas con `rowspan` y `colspan`.
- Extraccion de capas de texto de PDF digital en cualquier alfabeto.
- Ejecucion en CPU con ONNX Runtime 1.19 o superior, sin PyTorch ni GPU.
- Ejecucion dentro de una pagina web (demo en navegador disponible).
- No soporta handwritting, matematicas ni escritura no latina en imagenes.

## Casos de uso

- OCR en navegador web: los 975 KB de pesos permiten cargar el conjunto en una pagina y procesar fotos o PDF escaneados en el cliente, sin enviar documentos a un servidor.
- Primera pasada en pipelines de CPU: en un flujo de digitalizacion de gran volumen, Indra Tiny actua como filtro rapido; las paginas con baja confianza o tablas anidadas se derivan a los modelos Indra OCR completos (unos 114 MB) o a la API de Datalab.
- Extraccion de tablas a HTML: `tsr_split.onnx` y `tsr_rel.onnx` reconstruyen tablas con celdas combinadas, util para convertir informes y facturas escaneadas en HTML estructurado.
- Dispositivos en el borde: el tamano sub-MB y la ausencia de GPU lo hacen apto para dispositivos con memoria y computo limitados que necesitan digitalizar documentos localmente.
- Alimentacion de pipelines RAG sobre PDF: la ordenacion de bloques en orden de lectura (`order.onnx`) produce texto secuencial coherente para indexar en un sistema de recuperacion.
- Procesamiento de PDF con capa de texto en cualquier alfabeto: para PDF digitales, el pipeline extrae la capa de texto y recurre a los modelos visuales solo cuando es necesario.
- Punto de partida para desarrolladores: el paquete `indra-ocr` integra los modelos y los descarga en la primera ejecucion, lo que simplifica prototipos de parsing de documentos con `pip install` y una llamada a `indra_ocr.load(variant="tiny")`.

## Benchmarks y rendimiento

OmniParseBench (omni-parse-bench 1.0.0rc1, 2.937 paginas, ninguna usada en entrenamiento, matematicas desactivadas), ejecutado en CPU:

| Motor | Tamano del modelo | Puntuacion en ingles (0 a 100) |
|---|---:|---:|
| Indra Tiny | 0,98 MB | 66,22 |
| PP-OCRv6 small | 31,2 MB | 20,45 |
| Tesseract (ingles) | 4,1 MB | 13,41 |

En texto solo (escala 0 a 1), Indra Tiny obtiene 0,398 y PP-OCRv6 small 0,352. Tesseract y PP-OCR solo emiten lineas de texto, por lo que puntuan 0 en tablas y no reciben credito por layout.

## Requisitos de hardware

- Inferencia en CPU con ONNX Runtime 1.19 o superior; no requiere GPU ni PyTorch.
- Huella de pesos de 975 KB en total, por lo que la VRAM/RAM necesaria para los pesos es despreciable y el consumo vendra del procesamiento de imagen y de las activaciones.
- Cabe en cualquier GPU de consumo e incluso se ejecuta sin GPU; no se especifican modelos de GPU concretos.
- Plataformas probadas: Linux (x86_64, aarch64) y macOS (Apple silicon); Python 3.10 a 3.13.
- Opciones de despliegue: paquete `indra-ocr` (CLI `indra-ocr page.png --variant tiny` y API Python `indra_ocr.load(variant="tiny")`), ONNX Runtime directamente y ejecucion en navegador via la demo de Datalab. No se mencionan vLLM, llama.cpp ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Tamano | Puntuacion OmniParseBench (ingles) | Licencia | Disponibilidad |
|---|---:|---:|---|---|
| Indra Tiny | 0,98 MB | 66,22 | Apache 2.0 | Hugging Face, paquete `indra-ocr`, navegador |
| PP-OCRv6 small | 31,2 MB | 20,45 | No disponible en la informacion | No disponible en la informacion |
| Tesseract (ingles) | 4,1 MB | 13,41 | No disponible en la informacion | No disponible en la informacion |
| Indra OCR (completo) | ~114 MB | No disponible | Licencia propia | Hugging Face `datalab-to/indra-ocr` |

## Limitaciones y advertencias

- No disenado para texto manuscrito, matematicas, escritura no latina en imagenes ni escaneos muy degradados.
- Tablas profundamente anidadas y sin bordes no se reconstruyen correctamente.
- El reconocimiento visual de caracteres se limita al alfabeto latino; solo las capas de texto de PDF digital admiten otros alfabetos.
- Riesgo de alucinacion del reconocedor en lineas poco legibles no cuantificado en la informacion disponible.
- Sesgos no documentados en la model card.
- `orient`, `tsr_split` y `tsr_rel` requieren ONNX Runtime 1.19 o superior por almacenar pesos INT4; versiones anteriores no son compatibles.
- La licencia Apache 2.0 cubre los pesos de Indra Tiny y el codigo `indra-ocr`, pero los modelos completos en `datalab-to/indra-ocr` tienen licencia propia.
- El modelo tiene 0 descargas registradas y fue creado el 15 de diciembre de 2026; el ecosistema y soporte pueden ser limitados.
- No se especifica la licencia ni el rendimiento de los motores comparados en la tabla de benchmarks mas alla de los datos citados.

## Enlaces

- Hugging Face: https://huggingface.co/datalab-to/indra-tiny
- Modelos Indra OCR completos: https://huggingface.co/datalab-to/indra-ocr
- Repositorio GitHub: https://github.com/datalab-to/indra
- Paquete PyPI: https://pypi.org/project/indra-ocr/
- Blog de lanzamiento: https://www.datalab.to/blog/indra-tiny-launch
- Demo en navegador: https://www.datalab.to/indra-tiny
- Licencia: https://opensource.org/licenses/Apache-2.0
- Comunidad Slack: https://www.datalab.to/community
- Changelog de la plataforma: https://docs.datalab.to/platform/changelog
- Incidencias: https://github.com/datalab-to/indra/issues
