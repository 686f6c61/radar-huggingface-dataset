# m92/tableformer-fast-onnx

## Resumen

`m92/tableformer-fast-onnx` es una exportación a ONNX Runtime del modelo TableFormer en su variante `FAST` (identificador upstream `TableModel04_rs`), originalmente publicado por IBM/Docling dentro de `docling-project/docling-models`. El modelo realiza reconocimiento de estructura de tablas a partir de una imagen recortada de la tabla, devolviendo una secuencia de tokens OTSL (13 etiquetas) que codifica celdas, cabeceras de fila/columna, celdas combinadas y saltos de línea, junto con las cajas delimitadoras y clases de cada celda. Es una pieza clave en pipelines de parsing de documentos donde hace falta extraer tablas de PDFs sin depender de PyTorch en tiempo de inferencia.

La contribución de esta ficha no es un modelo nuevo, sino una conversión de terceros optimizada para CPU: FP32, opset 17, sin cuantización, con separación del decoder en dos grafos (`decoder_init` y `decoder_step`) y precomputación de las claves/valores de cross-attention en el encoder. El resultado son unos 161 MB totales repartidos en cuatro grafos ONNX y una mejora medida de 2,53× en CPU frente a la implementación PyTorch de referencia (1.184,9 ms frente a 2.999,7 ms por tabla), con paridad exacta del 100 % en secuencia OTSL sobre 36 tablas de 11 PDFs del conjunto de pruebas de Docling.

Es relevante ahora porque permite desplegar extracción de tablas en servicios con CPU únicamente, sin instalar `docling` ni PyTorch, y con bindings para Python, Rust, C#, Go y Node.js vía ONNX Runtime. El repo ocupa 0,2 GB, tiene licencia Apache-2.0 en los pesos subyacentes y scripts de conversión bajo MIT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder para reconocimiento de estructura de tablas (TableFormer, variante FAST); vision backbone con parches de 448×448 y decoder autorregresivo de 2 capas |
| Parametros totales | 145.453.276 bytes en el safetensors upstream (`tableformer_fast.safetensors`); el recuento exacto de parametros no esta disponible |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No disponible como ventana de texto; el decoder autorregresivo tiene `max_steps = 1024` tokens OTSL y el encoder procesa 784 parches (`enc_image_size = 28`) |
| Tipos de cuantizacion | Solo FP32 (exportacion sin cuantizacion); no se publican variantes INT8/INT4 en este repo |
| Idiomas soportados | No disponible (modelo de vision sobre imagen; el vocabulario es de 13 tokens OTSL independientes del idioma) |
| Licencia | Apache-2.0 en los pesos subyacentes (IBM/Docling); scripts de conversion y wrapper bajo MIT |
| Formato de pesos | ONNX (opset 17): `encoder.onnx`, `decoder_init.onnx`, `decoder_step.onnx`, `bbox_decoder.onnx`; configuracion en `tm_config.json` y `word_map.json` |

Otras especificaciones relevantes: `hidden_dim = 512`, `nheads = 8`, `head_dim = 64`, `dec_layers = 2`, vocabulario OTSL `V = 13`, 3 logits de clase de bbox (fondo + 2 clases segun `tm_config.json`), entrada de imagen 448×448.

## Arquitectura y entrenamiento

TableFormer es un transformer encoder-decoder especializado en estructura de tablas. El encoder procesa la imagen de la tabla a 448×448 (784 parches) con un backbone de vision y un transformer encoder que produce las características visuales; sobre ellas se precomputan las claves y valores de cross-attention (`mem_k` / `mem_v`), de modo que el decoder autorregresivo no repite esas proyecciones en cada paso. El decoder tiene 2 capas (`dec_layers = 2`), 8 cabezas y dimensión oculta 512, y genera la secuencia de tokens OTSL hasta un máximo de 1024 pasos. Un cuarto grafo (`bbox_decoder.onnx`, 5,8 MB) decodifica de forma vectorizada las cajas delimitadoras y clases de todas las celdas a partir de los estados ocultos recogidos durante la decodificación.

La exportación se hizo con `torch.onnx.export(..., opset_version=17, dynamo=False)` usando entradas dummy sintéticas, sin cuantización, calibración ni ajuste fino. La conversión separa explícitamente el paso 0 (`decoder_init.onnx`, token de inicio sin caché) de los pasos ≥ 1 (`decoder_step.onnx`, que consume y amplía la caché de self-attention). El repo incluye `manifest.json`, `checksums.sha256`, `export_tableformer_onnx.py` y `verify_parity.py` para reproducir y verificar la conversión bit a bit. No se detallan en la información disponible los datos de entrenamiento originales (número de tokens, composición del dataset, uso de RLHF/DPO), que corresponden al modelo upstream de IBM/Docling y no a esta conversión.

## Capacidades

- Reconocimiento de estructura de tablas a partir de imagen: genera secuencias OTSL con tokens `ecel`, `fcel`, `lcel`, `ucel`, `xcel`, `nl`, `ched`, `rhed` y `srow`, más tokens especiales `<pad>`, `<unk>`, `<start>`, `<end>`.
- Localización de celdas: devuelve cajas delimitadoras normalizadas en formato xyxy (`bboxes`) y clases (`classes`) para cada celda detectada.
- Manejo de celdas combinadas (rowspan/colspan), cabeceras de fila y columna, y tablas de varias secciones.
- Decodificación completamente autorregresiva con caché de self-attention por paso, hasta 1024 tokens OTSL.
- Inferencia en CPU sin PyTorch ni dependencia de `docling`, usando únicamente `onnxruntime`, `numpy` y OpenCV.
- Multiplataforma: ONNX Runtime ofrece bindings para Python, Rust, C#, Go y Node.js.
- No incluye capacidades de texto generativo, razonamiento, código, matemáticas, tool calling ni agentes; es un modelo puramente de visión-a-estructura.

## Casos de uso

- Digitalización de estados financieros y balances en PDF: se recorta la región de la tabla de cada página y el modelo devuelve la estructura OTSL que después se convierte en CSV/HTML o directamente en filas y columnas. Es adecuado porque el decoder de 2 capas y la exportación FP32 funcionan en CPU con latencias sub-segundo por tabla.
- Pipeline de ingestión de facturas y albaranes: extracción de la tabla de líneas en servicios backend que ya usan OCR para el texto pero necesitan reconstruir la rejilla de celdas; al no requerir PyTorch se reduce el tamaño de la imagen de contenedor y la superficie de dependencias.
- Indexación para RAG sobre documentos técnicos con tablas: convertir tablas a Markdown o HTML estructurado antes de chunkear, de modo que el retriever conserve relaciones fila/columna; el formato OTSL mapea directamente a Markdown.
- Servicios de extracción de tablas en Rust, Go o Node.js: reutilizar los mismos grafos ONNX desde backends no Python mediante ONNX Runtime, sin reimplementar el modelo, gracias a la separación en `encoder`, `decoder_init`, `decoder_step` y `bbox_decoder`.
- Procesamiento por lotes en máquinas sin GPU: con 2,53× de mejora respecto a la implementación PyTorch y 1,18 s por tabla con 4 hilos, un servidor CPU de gama media puede procesar miles de tablas al día sin acelerador.
- Validación y auditoría de extracciones: usar `verify_parity.py` y `checksums.sha256` para comprobar que los grafos ONNX reproducen exactamente la salida del predictor PyTorch (`rs_seq` idéntico en 36/36 tablas) antes de desplegar en producción.
- Integración en herramientas de document parsing (por ejemplo, pipelines compatibles con Docling) que quieran sustituir el backend PyTorch por un backend ONNX para inferencia en entornos restringidos.

## Benchmarks y rendimiento

Los únicos datos de rendimiento en la información disponible son los de paridad y velocidad frente a la implementación PyTorch de referencia (`TFPredictor` de `docling-ibm-models`), medidos en CPU Windows x86_64 con `num_threads=4` sobre 29 PDFs de `docling/tests/data/pdf` (11 con tablas, 36 tablas en total):

| Dataset | Modo | Tablas | Coincidencia exacta `rs_seq` | Coincidencia de número de bboxes | Diferencia máxima de bbox | PyTorch medio (ms/tabla) | ONNX medio (ms/tabla) | Aceleración |
|---|---|---:|---:|---:|---:|---:|---:|---:|
| `docling/tests/data/pdf` (29 PDFs; 11 con tablas) | FAST | 36 | 100,0 % (36/36) | 100,0 % (36/36) | 0,000008 | 2.999,7 | 1.184,9 | 2,53× |

No se han publicado resultados de benchmarks de calidad intrínseca (por ejemplo, TEDS, mAP de detección o precisión en PubTabNet) en la información disponible.

## Requisitos de hardware

- VRAM/RAM: al ejecutarse en CPU, no requiere VRAM; el peso total de los grafos ONNX es de unos 161 MB, y el consumo de RAM vendrá dominado por el grafo `encoder.onnx` (110,8 MB) y los tensores intermedios de 784 parches a 448×448.
- GPU: no se documenta uso en GPU en este repo. Al ser grafos ONNX opset 17 estándar, pueden ejecutarse sobre `CUDAExecutionProvider` o `TensorRTExecutionProvider` si el entorno los soporta, pero el autor solo aporta resultados con `CPUExecutionProvider`.
- Consumer GPU: no aplica para el caso de uso publicado; con 161 MB los grafos caben con holgura en cualquier GPU, aunque no hay números de latencia GPU.
- Despliegue: ONNX Runtime con `CPUExecutionProvider` (ejemplo incluido), y opcionalmente otros execution providers. No hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI (no son aplicables a un modelo de visión de este tipo).
- Latencia y throughput: 1.184,9 ms por tabla de media en CPU con `num_threads=4` (2.999,7 ms en PyTorch). No se publican cifras de throughput agregado ni de latencia por página completa.
- Dependencias mínimas del runtime: `onnxruntime`, `numpy`, `opencv-python-headless`, `huggingface-hub`.

## Comparativa con modelos similares

| Modelo | Tipo | Decoder | Tamaño | Paridad / rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| `m92/tableformer-fast-onnx` (este) | ONNX FP32, CPU | 2 capas | ~161 MB totales (encoder 110,8 MB + decoder init/step 22,1 MB cada uno + bbox 5,8 MB) | 100 % exact match OTSL, 2,53× más rápido que PyTorch en CPU | Apache-2.0 (pesos) / MIT (scripts) | Hugging Face, inferencia sin PyTorch |
| `m92/tableformer-accurate-onnx` | ONNX del modo ACCURATE | Decoder más grande (62,3 MB por grafo según la model card) | Mayor que FAST | Pensado para ataques más precisos en tablas complejas/anidadas; cifras de paridad y velocidad no disponibles en esta información | Apache-2.0 (pesos) / MIT (scripts) | Hugging Face |
| `docling-project/docling-models` (upstream, `TableModel04_rs`) | PyTorch + safetensors | Igual que TableFormer FAST/ACCURATE | `tableformer_fast.safetensors` 145,45 MB | Referencia de paridad; 2.999,7 ms/tabla en CPU con 4 hilos | Apache-2.0 | Hugging Face; usado por `docling-ibm-models` |
| Detectores de layout genéricos (por ejemplo, modelos de detección de tablas) | Detección de cajas | No aplica (no generan secuencia OTSL) | Variable | No extraen estructura de celdas ni tokens OTSL; no comparables en métricas | Variable | Variable |

No se dispone en la información proporcionada de comparativas frente a otros reconocedores de estructura de tablas (por ejemplo, PubTablesTransformer o Table-Transformer) con métricas comunes como TEDS.

## Limitaciones y advertencias

- Conversión de terceros: no son pesos oficiales de IBM/Docling, sino una exportación de `docling-project/docling-models` en su revisión `fc0f2d4`. Para producción conviene verificar los checksums y, si procede, reproducir la exportación con `export_tableformer_onnx.py`.
- Modo FAST: pensado para tablas más sencillas; el propio autor recomienda el modelo `m92/tableformer-accurate-onnx` para tablas complejas o anidadas. No se aportan métricas de calidad (TEDS, exact match con el ground truth) en la información disponible, solo paridad frente a PyTorch.
- El modelo espera una imagen ya recortada de la tabla a 448×448; la detección previa de la región de tabla y la normalización indicada en `tm_config.json` son responsabilidad del pipeline que lo integra.
- Formato de salida OTSL específico de Docling: hace falta un conversor a Markdown, HTML o CSV; el token `xcel` cubre celdas combinadas y la interpretación debe respetar esa semántica.
- No maneja contenido textual sustituido (OCR de texto dentro de celdas): solo estructura y cajas; el texto debe extraerse aparte.
- No se publican sesgos lingüísticos, riesgos de alucinación en texto ni evaluaciones multilingües; el vocabulario (13 tokens OTSL) es fijo.
- Repositorio con 0 descargas y 0 likes en el momento de la ficha, creado y actualizado el mismo día (2026-12-24): no hay evidencia de adopción en producción.
- Licencia: pesos Apache-2.0 según la model card; los scripts de conversión y wrapper MIT. Debe conservarse la atribución a IBM/Docling y a la revisión upstream.
- Tamaño de entrada fijo a 448×448 y `max_steps` de 1024 tokens OTSL: tablas muy largas o densas pueden truncarse.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/m92/tableformer-fast-onnx
- Modelo upstream de Docling/IBM: https://huggingface.co/docling-project/docling-models
- Alternativa en modo ACCURATE: https://huggingface.co/m92/tableformer-accurate-onnx
- Licencia upstream: https://huggingface.co/docling-project/docling-models (enlace de licencia en la model card)
- Scripts incluidos en el repo: `inference_example.py`, `export_tableformer_onnx.py`, `verify_parity.py`, `manifest.json`, `checksums.sha256`, `parity_report_fast.json`, `tm_config.json`, `word_map.json`
- No se han encontrado en la información disponible enlaces a artículo, paper, demo o repositorio independiente.
