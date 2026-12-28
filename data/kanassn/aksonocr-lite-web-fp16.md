# KanaSSN/AksonOCR-Lite-web-fp16

## Resumen

AksonOCR-Lite-web-fp16 es una conversión a 16 bits en punto flotante (fp16) de los modelos ONNX del sistema OCR AksonOCR-Lite, desarrollado originalmente por Teetouch Jaknamon (Remtir). El repositorio lo publica KanaSSN y su propósito es permitir que la pipeline completa de OCR se ejecute dentro de un navegador web mediante ONNX Runtime Web, sin enviar los documentos a ningún servidor. Es la base técnica de FreeThaiOCR, una aplicación web gratuita de OCR que procesa archivos íntegramente en el dispositivo del visitante.

El paquete incluye seis modelos especializados: detección de texto (PP-OCRv6_medium_det), reconocimiento de grupos de grafemas tailandeses, orientación de página y de línea de texto (PP-LCNet), análisis de maquetación y orden de lectura (PP-DocLayoutV4) y estructura de tablas (Table Transformer v1.1-all). Todos los pesos se han convertido de 32 a 16 bits, reduciendo el tamaño total del repositorio a 0,2 GB, con entradas y salidas en 32 bits para que los archivos sean intercambiables con los originales.

Su relevancia radica en dos factores: permite despliegue de OCR tailandés e inglés en cliente (navegador) con una pérdida de precisión medida de solo el 0,07 % de caracteres sobre 18 páginas de prueba, y demuestra un flujo reproducible de cuantización fp16 selectiva (manteniendo operadores sensibles como `TopK`, `NonMaxSuppression` o `Resize` en 32 bits) que evita las roturas observadas con cuantización dinámica de 8 bits.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Pipeline ONNX multi-modelo: detector PP-OCRv6_medium_det, reconocedor de grupos de grafemas, clasificadores de orientación PP-LCNet, layout PP-DocLayoutV4 y Table Transformer v1.1-all |
| Parámetros totales | no disponible |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible (modelo de imagen a texto, sin ventana de contexto textual) |
| Tipos de cuantización | fp16 (pesos) con entradas/salidas fp32; cuantización dinámica int8 probada y descartada |
| Idiomas soportados | tailandés (th) e inglés (en) |
| Licencia | Apache 2.0 (Table Transformer derivado bajo licencia MIT) |
| Formato de pesos | ONNX (fp16) |
| Tamaño del repositorio | 0,2 GB |
| Modelo base | Remtir/AksonOCR-Lite (revisión eb3c0b5390e43378b7b9d5145f7dc65d6d834bfa) |

Desglose de los archivos ONNX incluidos:

| Archivo | Original (fp32) | fp16 | Función |
|---|---:|---:|---|
| `det.onnx` | 62,0 MB | 31,1 MB | Detección de texto (PP-OCRv6_medium_det) |
| `rec.onnx` | 4,5 MB | 2,3 MB | Reconocedor de grupos de grafemas tailandeses |
| `doc_ori.onnx` | 6,8 MB | 3,4 MB | Orientación de página (PP-LCNet) |
| `textline_ori.onnx` | 6,8 MB | 3,4 MB | Orientación de línea de texto (PP-LCNet) |
| `layout_v4.onnx` | 136,8 MB | 67,5 MB | Maquetación y orden de lectura (PP-DocLayoutV4) |
| `tatr.onnx` | 115,8 MB | 58,3 MB | Estructura de tablas (Table Transformer v1.1-all) |

## Arquitectura y entrenamiento

Este repositorio no entrena ningún modelo: es una conversión de formato y precisión. La pipeline subyacente combina un detector de texto basado en PP-OCRv6_medium_det, un reconocedor especializado en grupos de grafemas del tailandés (unidad ortográfica mínima con marcas diacríticas), dos clasificadores PP-LCNet para corregir rotaciones de página y de línea, un modelo PP-DocLayoutV4 para segmentar bloques y determinar el orden de lectura, y Table Transformer v1.1-all para reconstruir la estructura de tablas. Los modelos de dewarping no están incluidos en este repositorio.

La conversión se realizó con `onnxconverter_common.float16` para `det.onnx`, `rec.onnx`, `doc_ori.onnx` y `textline_ori.onnx`. Para `layout_v4.onnx` y `tatr.onnx` se empleó el convertidor de transformers de ONNX Runtime, que mantiene en 32 bits los operadores `Cast`, `Resize`, `TopK`, `NonMaxSuppression`, `Range`, `Gather`, `GatherElements` y `ArgMax`. El archivo `rec_charset.json` no se modificó. Los scripts exactos y versiones de paquetes están en `scripts/akson-fp16/` del repositorio FreeThaiOCR. No se dispone de información sobre datos de entrenamiento, número de tokens, composición del dataset ni técnicas de ajuste como RLHF o DPO.

## Capacidades

- Detección de regiones de texto en imágenes de documentos.
- Reconocimiento óptico de caracteres en tailandés e inglés, con tratamiento específico de grupos de grafemas tailandeses.
- Corrección automática de orientación de página y de línea de texto.
- Análisis de maquetación: bloques de contenido, columnas y orden de lectura.
- Extracción de estructura de tablas, incluidas celdas combinadas.
- Salida en formato Markdown en el modo documento de la pipeline Python de AksonOCR-Lite 1.1.0.
- Ejecución en navegador mediante ONNX Runtime Web, sin envío de datos a servidores.
- No se documentan capacidades de tool calling, razonamiento multi-paso, agentes, visión general, audio ni modo de pensamiento.

## Casos de uso

- Digitalización de documentos tailandeses en el navegador: la pipeline completa corre en ONNX Runtime Web, de modo que el usuario sube un PDF o imagen y obtiene texto editable sin que el archivo salga de su dispositivo.
- Aplicaciones de privacidad regulada: al no requerir backend, encaja en escenarios donde los documentos no pueden enviarse a servidores externos (expedientes médicos, contratos, documentos de identidad).
- Extracción de tablas de informes y facturas: `tatr.onnx` reconstruye tablas con celdas combinadas, y la conversión mantiene la estructura idéntica a la del modelo original salvo en celdas cortas de tablas pequeñas.
- Procesamiento de documentos escaneados con rotaciones: los clasificadores `doc_ori.onnx` y `textline_ori.onnx` corrigen páginas giradas o inclinadas antes del reconocimiento.
- OCR de documentos bilingües tailandés-inglés: el reconocedor de grupos de grafemas y el detector PP-OCRv6 cubren ambos idiomas en un único pipeline.
- Aplicación educativa o de accesibilidad: procesamiento local de apuntes y libros escaneados en tailandés para generar texto Markdown en el navegador.
- Integración en PWA sin coste de infraestructura: al ejecutarse en cliente, el coste de cómputo recae en el dispositivo del usuario, lo que permite ofrecer OCR gratuito sin servidores.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible. El autor sí documenta una verificación de precisión de la conversión fp16 frente a los pesos originales:

| Prueba | Configuración | Resultado |
|---|---|---|
| Páginas procesadas | 18 páginas en modo documento (th/en, dos columnas, recibo, tablas con celdas combinadas, páginas rotadas e inclinadas) | Salida Markdown idéntica en 16 de 18 páginas |
| Diferencia global de caracteres | 18 páginas, ONNX Runtime 1.31 CPU | 0,07 % |
| Peor caso | Recibo | 1,1 % (dos celdas cortas leídas invertidas: "120,00" como "00'0ZT", "6" como "9") |
| Maquetación, orden de lectura y rotaciones | 18 páginas | Idénticos en todas |
| Tablas | Todas menos dos celdas | Idénticas |
| Cuantización dinámica int8 | Probada y descartada | Rompe detector y modelo de layout; pierde celdas combinadas |

## Requisitos de hardware

- Tamaño total de pesos en fp16: aproximadamente 166 MB (31,1 + 2,3 + 3,4 + 3,4 + 67,5 + 58,3 MB); el repositorio completo ocupa 0,2 GB.
- Al ejecutarse con ONNX Runtime Web, el objetivo es el navegador del usuario, por lo que no requiere GPU dedicada; el rendimiento depende del dispositivo.
- En inferencia local con ONNX Runtime, los modelos caben en cualquier GPU de consumo (por ejemplo, RTX 3060 o superior) incluso manteniendo todos los modelos cargados simultáneamente; no se han publicado cifras de VRAM medidas.
- Opciones de despliegue: ONNX Runtime Web (navegador, objetivo principal), ONNX Runtime en CPU (empleado en la verificación de precisión con la versión 1.31). No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, dado que no es un modelo generativo de texto.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Idiomas | Licencia | Ejecución en navegador | Tamaño |
|---|---|---|---|---|---|
| AksonOCR-Lite-web-fp16 (esta ficha) | Pipeline OCR ONNX fp16 | th, en | Apache 2.0 | Sí (ONNX Runtime Web) | 166 MB aprox. |
| Remtir/AksonOCR-Lite (original) | Pipeline OCR ONNX fp32 | th, en | Apache 2.0 | No documentado con pesos fp32 | ~330 MB aprox. |
| Otros pipelines OCR tailandeses | no disponible | th | no disponible | no disponible | no disponible |

El único comparable directo documentado es el modelo original en fp32, del que esta ficha es conversión directa: mismo comportamiento funcional con la mitad de tamaño de pesos y una diferencia medida del 0,07 % de caracteres. No se dispone de datos de otras alternativas de OCR tailandés.

## Limitaciones y advertencias

- La conversión fp16 introduce lecturas erróneas de celdas cortas en tablas pequeñas: en el recibo de prueba, dos celdas se leyeron invertidas. Conviene verificar números cortos en tablas.
- Los modelos de dewarping no están incluidos, por lo que páginas con curvatura fuerte pueden degradar la calidad del resultado.
- Solo cubre tailandés e inglés; no se documenta soporte para otros idiomas.
- La cuantización dinámica int8 no es viable: rompe el detector y el layout y pierde celdas combinadas. No sustituir por int8 sin verificación.
- La ejecución en navegador depende del soporte de ONNX Runtime Web y de los recursos del dispositivo del usuario; en equipos modestos o móviles la latencia puede ser alta (no se publican cifras).
- Licencia Apache 2.0 permite uso comercial; `tatr.onnx` deriva de Table Transformer de Microsoft bajo licencia MIT, cuyas atribuciones deben conservarse según el archivo `NOTICE`.
- El crédito de los modelos corresponde a sus autores originales (Remtir / Teetouch Jaknamon); este repositorio solo modifica el formato numérico de los pesos.
- Repositorio con 0 descargas y 0 likes en el momento de la ficha: no hay evidencia comunitaria de producción ni incidencias reportadas.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/KanaSSN/AksonOCR-Lite-web-fp16
- Modelo base: https://huggingface.co/Remtir/AksonOCR-Lite
- Repositorio GitHub del modelo base: https://github.com/Remtir/AksonOCR-Lite
- Aplicación FreeThaiOCR: https://github.com/KananatSSN/FreeThaiOCR
- ONNX Runtime Web: https://onnxruntime.ai
