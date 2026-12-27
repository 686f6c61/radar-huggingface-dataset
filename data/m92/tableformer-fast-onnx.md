# m92/tableformer-fast-onnx

## Resumen

TableFormer Fast ONNX es una conversión a ONNX Runtime del modelo TableFormer en su variante FAST, desarrollada originalmente por IBM dentro del proyecto Docling (`docling-project/docling-models`, revisión `fc0f2d4`) y exportada por el usuario m92. El modelo resuelve el reconocimiento de estructura de tablas en documentos: recibe una imagen recortada de una tabla de 448 × 448 píxeles y produce la secuencia de tokens OTSL que describe la estructura de celdas, junto con las cajas delimitadoras normalizadas y su clase.

La relevancia de esta ficha radica en que elimina por completo la dependencia de PyTorch y de la librería `docling` para la inferencia: los grafos ONNX son FP32 sin cuantizar, con un decodificador de solo 2 capas (22,1 MB por grafo) y un total de unos 161 MB en disco. Según la verificación del autor, reproduce el 100 % de los resultados del predictor PyTorch original (36/36 tablas con coincidencia exacta de secuencia OTSL y diferencia máxima de bbox de 8e-6) y lo hace 2,53 veces más rápido en CPU.

El paquete está pensado para servicios de extracción de tablas con recursos limitados o de alto rendimiento, y puede consumirse desde Python, Rust, C#, Go o Node.js mediante cualquier enlace de ONNX Runtime.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder con backbone visual, imágenes de 448 × 448 (enc_image_size = 28, 784 parches) |
| Parametros totales | No disponible en la información proporcionada; el safetensors upstream ocupa 145.453.276 bytes |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible; `max_steps = 1024` para la decodificación autorregresiva |
| Tipos de cuantizacion | FP32 sin cuantizar, exportado a ONNX Opset 17 |
| Idiomas soportados | No disponible (modelo de visión, sin componente textual multilingüe) |
| Licencia | Apache 2.0 para los pesos subyacentes (IBM/Docling); MIT para los scripts de conversión, wrapper y verificación de este repositorio |
| Formato de pesos | ONNX (`encoder.onnx`, `decoder_init.onnx`, `decoder_step.onnx`, `bbox_decoder.onnx`) |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura TableFormer en modo FAST: un backbone visual de visión que procesa la imagen a 448 × 448 y genera 784 parches, seguido de un encoder Transformer con `hidden_dim = 512`, 8 cabezas de atención y `head_dim = 64`. El decodificador es autorregresivo y cuenta con solo 2 capas (`dec_layers = 2`), lo que supone 22,1 MB por grafo frente a los 62,3 MB de la variante ACCURATE. El vocabulario de etiquetas OTSL tiene 13 tokens (`<pad>`, `<unk>`, `<start>`, `<end>`, `ecel`, `fcel`, `lcel`, `ucel`, `xcel`, `nl`, `ched`, `rhed`, `srow`) y el decodificador de cajas produce 3 clases de logits (las 2 clases de `bbox_classes` más la clase de fondo).

La exportación se realizó con `torch.onnx.export(..., opset_version=17, dynamo=False)` sobre entradas dummy sintéticas, sin cuantización, calibración ni reentrenamiento. La innovación técnica principal es la precomputación de las claves y valores de la atención cruzada (`mem_k` / `mem_v`), calculados una sola vez por imagen de tabla en lugar de recalcularse en cada paso de decodificación. No hay información sobre los datos de entrenamiento originales (número de tokens, composición del dataset, uso de RLHF o DPO) en la documentación proporcionada.

## Capacidades

- Reconocimiento de estructura de tablas: genera la secuencia de tokens OTSL que describe celdas, cabeceras de fila y columna, y fusiones.
- Decodificación de cajas: devuelve cajas delimitadoras normalizadas en formato xyxy para cada celda detectada.
- Clasificación de celdas: asigna una clase a cada caja según los 3 logits del decodificador de bbox.
- Inferencia sobre CPU sin dependencias de PyTorch ni de `docling`.
- Decodificación autorregresiva con caché de autoatención por capa entre pasos.
- Soporte multimodal en el sentido estricto de imagen a texto estructurado (pipeline `image-to-text`).
- Integración vía ONNX Runtime desde Python, Rust, C#, Go y Node.js.
- No dispone de tool calling, agentes, razonamiento multi-paso ni capacidades de audio.

## Casos de uso

- Digitalización de facturas y albaranes: procesar tablas recortadas de PDF escaneados para extraer filas, columnas y cabeceras en formato OTSL, con un coste de 1,18 s por tabla en CPU de 4 hilos.
- Enriquecimiento de pipelines RAG documental: usar las cajas y la estructura devueltas para trocear tablas complejas en unidades semánticas antes de la indexación vectorial.
- Servicios de extracción de alto rendimiento en contenedores sin GPU: la ausencia de PyTorch y el tamaño de 161 MB permiten desplegar en entornos con memoria muy ajustada y arranques rápidos.
- Procesamiento por lotes de documentos en Windows x86_64: el paquete está verificado en ese entorno con `num_threads=4`, lo que lo hace adecuado para pipelines de escritorio o servidores Windows.
- Sistemas de microservicios en Rust o Go: al ser ONNX estándar con Opset 17, puede integrarse mediante bindings de ONNX Runtime sin reinterpretar pesos ni configuraciones.
- Validación de calidad de tablas: comparar las secuencias OTSL generadas entre dos modos (FAST y ACCURATE) o entre versiones para detectar regresiones estructurales, dado el 100 % de paridad medida frente a PyTorch.
- Aplicaciones de captura de datos de bajo presupuesto: al ser Apache 2.0 (y MIT los scripts del wrapper), puede embeberse en productos comerciales de extracción documental.

## Benchmarks y rendimiento

Resultados de paridad y latencia medidos por el autor con `verify_parity.py` frente a `TFPredictor` de `docling-ibm-models`, sobre los 29 PDFs de `docling/tests/data/pdf` (11 con tablas, 36 tablas totales), CPU con `num_threads=4` en Windows x86_64:

| Dataset | Modo | Tablas | Coincidencia exacta OTSL | Coincidencia de número de bbox | Diferencia máxima de bbox | PyTorch (ms/tabla) | ONNX (ms/tabla) | Aceleración |
|---|---|---:|---:|---:|---:|---:|---:|---:|
| `docling/tests/data/pdf` (29 PDFs) | FAST | 36 | 100,0 % (36/36) | 100,0 % (36/36) | 0,000008 | 2.999,7 ms | 1.184,9 ms | 2,53× |

No se han publicado resultados de benchmarks de precisión (mAP, F1, exact match en conjuntos como PubTabNet) en la información disponible.

## Requisitos de hardware

- VRAM/CPU: solo inferencia en CPU en los benchmarks; no se indica requisito de GPU. El paquete total pesa unos 161 MB (encoder 110,8 MB, decoder_init 22,1 MB, decoder_step 22,1 MB, bbox_decoder 5,8 MB).
- GPU recomendadas: no disponible.
- Cabe en GPU de consumo: no aplica; el diseño apunta a inferencia CPU.
- Despliegue: ONNX Runtime con `CPUExecutionProvider`; se mencionan Python, Rust, C#, Go y Node.js como lenguajes soportados. No se proporcionan instrucciones para vLLM, llama.cpp, Ollama o TGI porque no son aplicables a este modelo.
- Latencia: 1.184,9 ms por tabla en CPU de 4 hilos en Windows x86_64; throughput no publicado.
- Hilos: configurable con `num_threads`, probado con 4.

## Comparativa con modelos similares

| Modelo | Modo | Tamaño | Backend | Licencia | Aceleración vs PyTorch | Precisión de paridad |
|---|---|---|---|---|---|---|
| `m92/tableformer-fast-onnx` (este modelo) | FAST | ~161 MB | ONNX Runtime | Apache 2.0 (pesos) / MIT (scripts) | 2,53× | 100,0 % (36/36 tablas) |
| `m92/tableformer-accurate-onnx` | ACCURATE | No disponible | ONNX Runtime | Apache 2.0 / MIT | No disponible | No disponible; el autor indica mayor precisión en tablas complejas o anidadas |
| `docling-project/docling-models` (TableFormer original) | FAST / ACCURATE | 145,5 MB (safetensors FAST) | PyTorch + `docling-ibm-models` | Apache 2.0 | 1,0× (referencia) | Referencia |

La comparativa con otros modelos de reconocimiento de estructura de tablas (como PubTabNet con arquitecturas basadas en Detectron2 o Models With Attention) no está disponible en la información proporcionada.

## Limitaciones y advertencias

- Es una conversión de terceros, no oficial de IBM o Docling. Los pesos subyacentes pertenecen a `docling-project/docling-models`; ante dudas sobre integridad es recomendable verificar `checksums.sha256`.
- El modo FAST prioriza velocidad frente a precisión: el propio autor recomienda usar `tableformer-accurate-onnx` para tablas complejas o anidadas.
- La entrada está restringida a imágenes de 448 × 448 (784 parches); no se documenta cómo se redimensionan tablas muy grandes o con relaciones de aspecto extremas.
- Idiomas no disponibles: al ser un modelo de visión-estructura, no hay componente de lenguaje que permita validar capacidades multilingües de texto dentro de la tabla.
- Riesgo de alucinación estructural: los tokens OTSL son generados; pueden aparecer celdas espurias o fusiones incorrectas en tablas con bordes ausentes o manuscritos. No se proporcionan métricas de precisión estructural más allá de la paridad con PyTorch.
- La verificación de paridad se realizó sobre 36 tablas de un conjunto interno de tests (docling/tests/data/pdf), lo que limita la extrapolación a dominios distintos.
- Compatibilidad con Opset 17: requiere un runtime de ONNX Runtime actualizado; versiones muy antiguas pueden no soportar algún operador.
- Licencias: los pesos subyacentes son Apache 2.0 y los scripts de conversión MIT, pero el modelo upstream mantiene sus propios términos (`license_link` apunta a `docling-project/docling-models`); revisar antes de uso comercial en productos cerrados.
- Repositorio con solo 18 descargas y creado el 24 de diciembre de 2026: el soporte de mantenimiento no está garantizado pese a incluir scripts de reproducibilidad.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/m92/tableformer-fast-onnx
- Modelo base upstream: https://huggingface.co/docling-project/docling-models
- Variante ACCURATE ONNX: https://huggingface.co/m92/tableformer-accurate-onnx
- Repositorio de Docling (IBM): https://github.com/docling-project/docling
- Librería de modelos ONNX de Docling: `docling-ibm-models`
- Licencia de los pesos: https://huggingface.co/docling-project/docling-models
- Archivos de reproducibilidad en el repositorio: `manifest.json`, `checksums.sha256`, `export_tableformer_onnx.py`, `verify_parity.py`, `parity_report_fast.json`
- Script de ejemplo de inferencia: `inference_example.py`
