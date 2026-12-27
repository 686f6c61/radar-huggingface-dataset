# m92/tableformer-v2-onnx

## Resumen
TableFormerV2 es un modelo de reconocimiento de estructura de tablas desarrollado por IBM para el proyecto Docling, orientado a tareas de parsing de documentos. Recibe una imagen RGB de una tabla recortada y devuelve una secuencia de etiquetas OTSL (que codifican celdas, cabeceras de fila/columna, fusiones y saltos de línea) junto con las cajas delimitadoras normalizadas de cada celda. Se trata, por tanto, de un modelo de vision-especifico (image-to-text) centrado en reconstruir la topologia de tablas complejas.

Este repositorio concreto (`m92/tableformer-v2-onnx`) es una conversion no oficial a ONNX Runtime en precision FP32 realizada por un tercero (usuario m92) a partir de los pesos upstream `docling-project/TableFormerV2` (revision `e41ba5d`, release en preview). Su interes radica en eliminar por completo las dependencias de PyTorch, `transformers` y `docling`, permitiendo inferencia en CPU con ONNX Runtime y portabilidad a Python, Rust, C#, Go y Node.js. Segun la model card, mantiene una paridad exacta del 100 % en la secuencia OTSL respecto al modelo PyTorch original y acelera la inferencia en CPU entre 3,13x y hasta 8,5x en tablas densas.

El backbone es EfficientNetV2-S con SE y un conv mixer, con una configuracion de transformer de `embed_dim = 512`, 4 capas de decoder, 8 cabezas y longitud maxima de 512 tokens. El modelo base ocupa unos 209,7 MB en safetensors y la conversion ONNX completa ronda los 251,6 MB repartidos en cuatro grafos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | EfficientNetV2-S + SE + Depthwise Separable Conv Mixer como vision backbone; decoder transformer autorregresivo (encoder-decoder) |
| Parametros totales | no disponible (pesos upstream: `model.safetensors` de 209.735.468 bytes) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible como contexto textual; `max_length = 512` tokens de salida OTSL |
| Tipos de cuantizacion | FP32 (sin cuantizacion); Opset ONNX 17 |
| Idiomas soportados | no disponible (modelo de vision, sin idioma textual; las etiquetas OTSL son simbolicas) |
| Licencia | Apache 2.0 (pesos upstream); scripts de conversion y wrapper bajo MIT |
| Formato de pesos | ONNX (`encoder.onnx`, `decoder_init.onnx`, `decoder_step.onnx`, `bbox_decoder.onnx`) |

Configuracion adicional relevante del transformer:

| Parametro | Valor |
|---|---|
| Resolucion de entrada | 448 x 448 RGB NCHW (196 tokens espaciales) |
| `embed_dim` | 512 |
| `num_decoder_layers` | 4 |
| `num_heads` | 8 |
| `head_dim` | 64 |
| `ff_dim` | 2048 |
| Vocabulario de etiquetas (V) | 13 tokens (`<pad>`, `[UNK]`, `<start>`, `<end>`, `<ecel>`, `<fcel>`, `<lcel>`, `<ucel>`, `<xcel>`, `<nl>`, `<ched>`, `<rhed>`, `<srow>`) |
| Tamano total ONNX | ~251,6 MB |

## Arquitectura y entrenamiento
El modelo sigue un esquema encoder-decoder clasico para estructura de documentos. Un backbone convolutional EfficientNetV2-S con bloques SE (Squeeze-and-Excitation) y un conv mixer depthwise separable extrae 196 tokens espaciales de la imagen de 448 x 448. Sobre esa representacion, un decoder transformer autorregresivo de 4 capas y 8 cabezas genera la secuencia de etiquetas OTSL que describe la estructura de la tabla. Un decoder de bounding boxes independiente (`bbox_decoder.onnx`) produce, de forma vectorizada, las coordenadas normalizadas `xyxy` de cada celda.

La conversion ONNX de este repositorio introduce dos optimizaciones clave respecto a la ejecucion PyTorch: (1) precalculo de las claves/valores de cross-attention (`mem_k`/`mem_v`) una vez por tabla dentro de `encoder.onnx`, y (2) cache de los K/V proyectados de self-attention entre pasos en `decoder_step.onnx`, eliminando la segunda pasada completa sobre toda la secuencia que hace `generate()` de PyTorch. No hay cuantizacion, calibracion ni fine-tuning: la exportacion se hace via `torch.onnx.export(..., opset_version=17, dynamo=False)` con entradas dummy sinteticas.

No hay informacion en la model card sobre el procedimiento de entrenamiento del modelo base (numero de tokens, composicion del dataset, uso de RLHF/DPO u otras tecnicas). Los pesos provienen directamente de `docling-project/TableFormerV2`, revision `e41ba5d`.

## Capacidades
- Reconocimiento de estructura de tablas a partir de imagenes RGB: emite secuencias de etiquetas OTSL que codifican celdas (`<fcel>`), celdas vacias (`<ecel>`), fusiones horizontales y verticales (`<lcel>`, `<ucel>`, `<xcel>`), cabeceras de fila y columna (`<rhed>`, `<ched>`), fin de linea (`<nl>`) y filas (`<srow>`).
- Deteccion de bounding boxes de celdas: devuelve coordenadas normalizadas `xyxy` en `[0, 1]` para cada celda detectada.
- Manejo de tablas densas: soporta secuencias de hasta 512 tokens OTSL, validado en una tabla de 256 celdas con resultado exacto.
- Inferencia en CPU sin dependencias de PyTorch, `transformers` ni `docling`: solo requiere `onnxruntime`, `numpy`, `Pillow` y `huggingface-hub`.
- Portabilidad multilingue de despliegue: al ser ONNX, puede consumirse desde Python, Rust, C#, Go y Node.js.
- Verificabilidad: incluye `manifest.json`, `checksums.sha256`, `export_tableformer_v2_onnx.py`, `verify_parity.py` y `parity_report_v2.json` para reproducir y validar la paridad.
- No es un modelo generativo de texto ni un LLM: no hace tool calling, agentes, razonamiento multi-paso, vision general ni generacion de codigo.

## Casos de uso
- Parsing de documentos en pipelines de ingestion: integracion en un flujo de procesamiento de PDF (por ejemplo, documentos financieros, facturas, informes tecnicos) donde se recorta la region de cada tabla y se invoca al modelo para obtener la estructura OTSL y las cajas de celdas, que luego se combinan con el texto OCR para reconstruir la tabla en HTML, Markdown o JSON.
- Extraccion de tablas en entornos sin GPU: ejecucion en servidores CPU o contenedores ligeros gracias a la eliminacion de PyTorch y de dependencias pesadas, con la promesa de 3,13x de aceleracion frente a la version PyTorch.
- Procesamiento masivo de informes regulatorios o financieros: el precalculo de K/V y el cache entre pasos permiten procesar lotes de tablas largas (hasta 256 celdas) donde el modelo rinde especialmente (hasta 8,5x sobre PyTorch en tablas densas).
- Integracion en servicios escritos en Rust, Go, C# o Node.js: al exponerse como grafo ONNX, la misma logica de inferencia se puede embeber en backend de distintos lenguajes sin reescribir el modelo.
- Aplicaciones de edicion o anotacion de documentos: deteccion de regiones de tabla y reconstruccion de estructura para visores o herramientas de anotacion que necesitan overlays de celdas con coordenadas.
- Validacion reproducible en investigacion: el repositorio incluye scripts de exportacion y verificacion de paridad, utiles para estudios que comparan inferencia ONNX frente a PyTorch con un dataset propio.

## Benchmarks y rendimiento

La model card publica mediciones de paridad y velocidad sobre las 29 PDFs de `docling/tests/data/pdf` (11 con tablas, 36 tablas totales), ejecutadas en CPU con 4 hilos en Windows x86_64:

| Metrica | Resultado |
|---|---|
| Tablas probadas | 36 |
| Coincidencia exacta en secuencia OTSL | 100,0 % (36/36) |
| Coincidencia en numero de bounding boxes | 100,0 % (36/36) |
| Diferencia maxima absoluta en bbox | 0,000009 |
| Diferencia media absoluta en bbox | 0,0 |
| Latencia media PyTorch | 6.016,4 ms/tabla |
| Latencia media ONNX | 1.923,6 ms/tabla |
| Aceleracion media | 3,13x |

Caso destacado en secuencia larga: en la tabla densa de 512 tokens (`redp5110_sampled.pdf p2 tbl#0`, 256 celdas), PyTorch tardo 35.867,9 ms frente a 4.221,9 ms de ONNX, es decir, 8,50x de aceleracion, con coincidencia exacta de tokens y diferencia maxima en bbox de 0,000001.

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la informacion disponible, y no aplican a un modelo de reconocimiento de estructura de tablas.

## Requisitos de hardware
- VRAM estimada: no disponible de forma explicita. El modelo es ONNX FP32 de ~251,6 MB en disco; en inferencia CPU apenas consume memoria del sistema adicional. En GPU, la carga de los cuatro grafos requiere en torno a 1 GB o menos, aunque no hay cifras oficiales en la model card.
- GPUs recomendadas: no disponibles. La model card solo reporta ejecucion con `CPUExecutionProvider`; ONNX Runtime soporta `CUDAExecutionProvider`, `TensorRTExecutionProvider`, `DirectMLExecutionProvider`, etc., sin que haya mediciones publicadas para este repositorio.
- Consumer GPU: no hay datos publicados; por tamano (~252 MB) es plausible que quepa en cualquier GPU moderna, pero no esta verificado en la informacion disponible.
- Opciones de despliegue: ONNX Runtime (Python, Rust, C#, Go, Node.js). No requiere `transformers`, `docling` ni PyTorch. Compatible con las interfaces estandar de ONNX Runtime para los distintos lenguajes.
- Latencia y throughput estimados: en CPU con 4 hilos y Windows x86_64, ~1.924 ms por tabla de media (frente a 6.016 ms en PyTorch); en la tabla densa de 256 celdas, 4.222 ms. No hay cifras de GPU ni de otros entornos publicadas.

## Comparativa con modelos similares

| Modelo | Backbone / enfoque | Parametros | Contexto / tokens salida | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `m92/tableformer-v2-onnx` (este) | EfficientNetV2-S + decoder transformer, exportado a ONNX FP32 | no disponible (~209,7 MB de pesos upstream) | max 512 tokens OTSL | Apache 2.0 (pesos) / MIT (scripts) | Hugging Face, tercero no oficial |
| `docling-project/TableFormerV2` | EfficientNetV2-S + decoder transformer, PyTorch/safetensors | ~209,7 MB | max 512 tokens OTSL | Apache 2.0 | Hugging Face, release preview oficial de Docling |
| `m92/tableformer-accurate-onnx` | Conversion ONNX de TableFormer V1 | no disponible | no disponible | no disponible | Hugging Face, tercero |
| `m92/tableformer-fast-onnx` | Conversion ONNX de TableFormer V1 | no disponible | no disponible | no disponible | Hugging Face, tercero |

Notas: la comparacion se centra en variantes de la misma familia TableFormer, ya que son las alternativas directamente referenciadas en la model card. No se proporcionan datos de benchmarks cruzados con otros modelos de reconocimiento de estructura de tablas (por ejemplo, variantes especializadas de PubTables-1M u otros parsers); "no disponible".

## Limitaciones y advertencias
- Conversion de terceros no oficial: la model card indica explicitamente que la exportacion no es oficial de IBM/Docling. Los pesos subyacentes pertenecen a IBM/Docling, mientras que los scripts de conversion, wrapper y verificacion son del autor m92.
- Modelo base en release preview: la revision upstream (`e41ba5d`) corresponde a una release preview de `docling-project/TableFormerV2`; la informacion disponible no garantiza estabilidad a largo plazo de pesos o configuracion.
- Sin cuantizacion: solo se ofrece FP32, lo que limita el ahorro de memoria y la aceleracion en GPU frente a variantes int8 o fp16.
- Ambito restringido a tablas: el modelo no realiza OCR ni reconstruccion del contenido textual; solo emite estructura OTSL y cajas. Requiere emparejarlo con un motor OCR o con la salida de un parser de documentos.
- Entrada acotada: la resolucion fija de 448 x 448 puede perder informacion en tablas muy densas o con texto pequeno; el limite de 512 tokens OTSL restringe el numero de celdas que se pueden modelar en una sola pasada.
- Sin datos de sesgos ni de robustez fuera de dominio: no hay evaluacion publicada sobre idiomas, dominios distintos a documentos tecnicos/financieros ni sobre imagenes degradadas.
- Riesgo de alucinacion estructural: por la naturaleza generativa del decoder, puede producir secuencias OTSL sintacticamente validas pero estructuralmente incorrectas en tablas atipicas; se recomienda validar con las cajas devueltas antes de usar en produccion.
- Idiomas no disponibles: la model card no declara idiomas soportados; el modelo es de vision y no genera texto linguistico, pero no se documenta su robustez transcultural.
- Sin metricas oficiales de throughput en GPU ni de consumo de memoria: las cifras de la model card corresponden a un entorno fijado (Windows x86_64, CPU, 4 hilos).

## Enlaces
- Hugging Face (repositorio ONNX): https://huggingface.co/m92/tableformer-v2-onnx
- Modelo base oficial (Docling): https://huggingface.co/docling-project/TableFormerV2
- TableFormer V1 ONNX (variante accurate): https://huggingface.co/m92/tableformer-accurate-onnx
- TableFormer V1 ONNX (variante fast): https://huggingface.co/m92/tableformer-fast-onnx
- Revision upstream citada: `e41ba5da7ef69004f4b329168791c2987abf917c` (revision de `docling-project/TableFormerV2`)
- Scripts y artefactos incluidos en el repo: `export_tableformer_v2_onnx.py`, `verify_parity.py`, `parity_report_v2.json`, `manifest.json`, `checksums.sha256`, `inference_example.py`, `config.json`, `generation_config.json`
- No se han encontrado en la model card enlaces a paper, blog o demo adicionales.
