# m92/pp-doclayout-s-onnx

## Resumen

`m92/pp-doclayout-s-onnx` es una conversión no oficial a ONNX FP32 del modelo de detección de layout de documentos `PaddlePaddle/PP-DocLayout-S`, publicado por el usuario m92. Se distribuye como un grafo ONNX de 4,69 MB ejecutable con ONNX Runtime sin dependencia alguna de PaddlePaddle, lo que permite realizar análisis de layout en CPU con una latencia reportada de aproximadamente 47,6 ms por página en un Intel Core i3-1215U. El modelo detecta 23 clases de elementos de página (títulos, párrafos, tablas, figuras, fórmulas, encabezados, pies, sellos, etc.) en documentos e imágenes.

La relevancia principal reside en su tamaño reducido y su orientación a inferencia en CPU, lo que lo hace apto para pipelines de extracción documental y parseo de PDF en entornos sin GPU, como el motor ParseExtract o PaddleOCR/PaddleX. Al ser una conversión de terceros, no constituye una publicación oficial de PaddlePaddle, aunque hereda la licencia Apache 2.0 del modelo base.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | PicoDet-S / GFL (detección de objetos, 23 clases de layout) |
| Parámetros totales | no disponible (tamaño del archivo ONNX: 4,69 MB / 4 917 852 bytes) |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión, entrada fija de 480x480 píxeles) |
| Tipos de cuantización | FP32 (precisión completa); no se distribuyen variantes cuantizadas en este repositorio |
| Idiomas soportados | en, zh |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (FP32, opset 14, IR version 7) |

## Arquitectura y entrenamiento

El modelo base es `PaddlePaddle/PP-DocLayout-S`, un detector de objetos de la familia PicoDet-S con cabeza/anotación Generalizado Focal Loss (GFL), especializado en detección de regiones de layout documental. La conversión a ONNX se realizó con `paddle2onnx==2.1.0` sobre `paddlepaddle==3.1.0` y `onnx==1.17.0`, generando un grafo con dos entradas (`image` de forma `[1, 3, 480, 480]` en RGB normalizado ImageNet y `scale_factor` de forma `[1, 2]` para reescalar las cajas a la imagen original) y salidas con cajas, puntuaciones y clase. Por el operador `multiclass_nms3`, se recomienda usar `batch_size=1`.

El autor reporta un mAP(0.5) de 70,9 % en el benchmark upstream de PaddlePaddle de 500 imágenes. No se dispone de información sobre el número de tokens, composición del dataset de entrenamiento, ni si hubo ajuste por RLHF/DPO (no aplica al tratarse de un detector de visión). Tampoco se detalla el esquema de augmentación ni el procedimiento de destilación del modelo original.

## Capacidades

- Detección de layout documental en 23 clases: `paragraph_title`, `image`, `text`, `number`, `abstract`, `content`, `figure_title`, `formula`, `table`, `table_title`, `reference`, `doc_title`, `footnote`, `header`, `algorithm`, `footer`, `seal`, `chart_title`, `chart`, `formula_number`, `header_image`, `footer_image`, `aside_text`.
- Salida de cajas delimitadoras con clase y puntuación de confianza.
- Inferencia en CPU mediante ONNX Runtime (`CPUExecutionProvider`) sin dependencia de PaddlePaddle.
- Integración con PaddleOCR/PaddleX (`LayoutDetection` con `engine="onnxruntime"`) y con el motor ParseExtract (Python + Rust).
- Consumible desde Python, Rust, C#, Go y Node.js a través de ONNX Runtime.
- No dispone de generación de texto, razonamiento, tool calling ni capacidades de chat; es exclusivamente un detector de objetos.

## Casos de uso

- Parseo de PDF nativos y escaneados en CPU: el modelo detecta encabezados, párrafos, tablas y figuras y permite a ParseExtract reconstruir un documento en Markdown o JSON sin GPU, con ~48 ms/página.
- Extracción estructurada de tablas y figuras en informes financieros o científicos: las clases `table`, `table_title`, `figure_title`, `chart` y `chart_title` permiten recortar regiones para OCR o reconocimiento específico posterior.
- Digitalización de documentos administrativos (facturas, formularios, expedientes): la identificación de `header`, `footer`, `seal`, `reference` y `footnote` facilita la separación fiable de zonas antes de aplicar OCR o extracción de campos.
- Indexación de corpus documental para búsqueda semántica y RAG: se obtienen regiones limpias por tipo de contenido, lo que mejora la calidad de los fragmentos indexados sin exigir hardware acelerado.
- Preprocesado en pipelines de OCR con PaddleOCR/PaddleX: la integración directa mediante `LayoutDetection` permite sustituir el motor de inferencia por ONNX Runtime en entornos restringidos.
- Procesado embebido en entornos Edge y servidores sin GPU: el tamaño de 4,69 MB y la latencia sub-100 ms en un portátil permiten ejecutar el detector en microservicios de bajo coste o en contenedores pequeños.
--Arranque y pruebas rápidas de prototipos de análisis documental: el repositorio incluye `inference.yml`, `config.json` y sumas SHA-256 para verificar integridad (`sha256sum -c checksums.sha256`).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible salvo el mAP(0.5) reportado por el modelo upstream y la medición de latencia en CPU:

| Benchmark | Modelo | Tamaño | Latencia media / página |
|---|---|---:|---:|
| Página PDF de póliza única (16 cajas detectadas) | `m92/pp-doclayout-s-onnx` | 4,69 MB | 47,6 ms |
| mAP(0.5) benchmark PaddlePaddle (500 imágenes) | `PP-DocLayout-S` (upstream) | n/a | 70,9 % |

Condiciones de la medición de latencia: Intel Core i3-1215U (12ª generación), Windows, `onnxruntime 1.32.0`, `intra_op_num_threads=4`, `batch_size=1`, `layout_nms=True`, media de 3 ejecuciones tras warmup.

## Requisitos de hardware

- VRAM: no requiere GPU; el modelo se ejecuta en CPU con ONNX Runtime (`CPUExecutionProvider`). En caso de usarse aceleración, el grafo ONNX puede ejecutarse en proveedores CUDA, DirectML o TensorRT, aunque no se reportan mediciones.
- GPU recomendadas: no aplica por diseño; el foco es inferencia en CPU. Un portátil con Intel Core i3-1215U y 4 hilos es suficiente para ~48 ms/página.
- Consumo: archivo de 4,69 MB; huella de memoria en inferencia no reportada.
- Despliegue: ONNX Runtime (Python, Rust, C#, Go, Node.js), PaddleOCR/PaddleX con `engine="onnxruntime"`, y ParseExtract (Python + Rust, con opciones de CLI, Docker, FastAPI y servidor MCP).
- Latencia y throughput: ~47,6 ms por página en CPU; throughput no reportado de forma explícita, pero coherente con ~20 páginas/segundo teóricas en un solo hilo de proceso continuo con esas condiciones.

## Comparativa con modelos similares

| Modelo | Repositorio | Tamaño | Arquitectura | Contexto | Licencia | Notas |
|---|---|---:|---|---|---|---|
| `m92/pp-doclayout-s-onnx` | Hugging Face | 4,69 MB | PicoDet-S / GFL ONNX | Entrada 480x480 | Apache 2.0 | Conversión ONNX FP32 no oficial; ~48 ms/página en CPU |
| `m92/pp-doclayout-m-onnx` | Hugging Face | 22,41 MB | PicoDet-S/M ONNX (ONNX Runtime) | Entrada no disponible | Apache 2.0 | Recomendado por el autor como opción equilibrada de mayor precisión |
| `PaddlePaddle/PP-DocLayout-S` | Hugging Face | no disponible | PicoDet-S / GFL | Entrada 480x480 | Apache 2.0 | Modelo upstream oficial, requiere PaddlePaddle/PaddleX |

No se han encontrado en la información proporcionada otros detectores directamente comparables con métricas en esta ficha.

## Limitaciones y advertencias

- Es una conversión de terceros, no oficial de PaddlePaddle; el autor no garantiza paridad numérica exacta con el modelo upstream.
- El uso de `multiclass_nms3` obliga a `batch_size=1`; no se garantiza funcionamiento estable con lotes mayores.
- La entrada es fija a 480x480 píxeles; cajas en documentos muy grandes o con texto muy pequeño pueden perder precisión tras el reescalado.
- El modelo no adaúnde texto; cualquier extracción textual requiere OCR posterior proveyendo regiones al motor correspondiente.
- La lista de idiomas declarada es `en` y `zh`; el rendimiento en otros idiomas (como castellano) no está documentado en la información proporcionada.
- Riesgo de falsos positivos/negativos en layouts no estándar (revistas, formularios manuscritos, documentos históricos); el umbral por defecto es 0,5 y puede requerir ajuste.
- No dispone de benchmark público de uso comercial; la licencia Apache 2.0 del modelo base se cumple, pero conviene revisar las dependencias (ONNX Runtime, OpenCV, PaddleOCR/PaddleX) y sus respectivas licencias si se redistribuye.
- No hay evidencias de auditoría de sesgos documentada; al ser un detector visual, los sesgos provienen del dataset de entrenamiento del modelo upstream, cuya composición no se detalla.

## Enlaces

- Repositorio Hugging Face (esta conversión): https://huggingface.co/m92/pp-doclayout-s-onnx
- Modelo upstream oficial: https://huggingface.co/PaddlePaddle/PP-DocLayout-S
- Modelo hermano de mayor tamaño: https://huggingface.co/m92/pp-doclayout-m-onnx
- Repositorio ParseExtract: https://github.com/parseextract/parseextract
- Documentación ParseExtract: https://parseextract.com/docs
- Ejemplos ParseExtract: https://parseextract.com/examples
- Licencia del modelo base: https://huggingface.co/PaddlePaddle/PP-DocLayout-S
