# m92/tableformer-accurate-onnx

## Resumen

TableFormer Accurate ONNX es una exportación no oficial a formato ONNX del modelo TableFormer en su variante ACCURATE, originalmente publicado por IBM dentro del proyecto Docling (`docling-project/docling-models`, revisión `fc0f2d4`). El modelo resuelve el problema del reconocimiento de estructura de tablas en documentos: dado un recorte de imagen de una tabla, predice la secuencia de etiquetas OTSL (Open Table Structure Language) que describe su estructura lógica, junto con las cajas delimitadoras y la clase de cada celda. La conversión la firma el usuario `m92` y su interés radica en que permite ejecutar el modelo sin PyTorch y sin dependencias del paquete `docling`, usando únicamente ONNX Runtime, lo que simplifica el despliegue en entornos de CPU y en múltiples lenguajes.

Arquitectónicamente es un transformer encoder-decoder específico para tablas, con un codificador visual sobre imágenes de 448×448 (28×28 parches), dimensión oculta de 512, 6 capas en el decodificador, 8 cabezas y hasta 1024 pasos autorregresivos. El repositorio ocupa aproximadamente 0,3 GB y se distribuye en FP32 con opset 17 de ONNX. Su relevancia actual es práctica: el autor reporta una paridad del 100 % en la secuencia OTSL (36/36 tablas) frente al predictor original de PyTorch y una aceleración de 2,53× en CPU, con una diferencia máxima de caja delimitadora de 9e-6.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder visual para estructura de tablas (TableFormer, variante ACCURATE) |
| Parametros totales | no disponible (peso original `tableformer_accurate.safetensors` de 212.758.388 bytes; configuracion: hidden_dim 512, 6 capas de decodificador, 8 cabezas, head_dim 64) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica en el sentido de texto; max_steps autorregresivos = 1024 sobre vocabulario de 13 tokens OTSL |
| Tipos de cuantizacion | FP32 unicamente (sin cuantizacion; exportacion directa con `torch.onnx.export`, opset 17) |
| Idiomas soportados | no disponible (el modelo opera sobre estructura visual de tablas, no sobre texto) |
| Licencia | Apache 2.0 (pesos subyacentes de IBM/Docling); scripts de conversion, wrapper y verificacion bajo MIT |
| Formato de pesos | ONNX (`encoder.onnx`, `decoder_init.onnx`, `decoder_step.onnx`, `bbox_decoder.onnx`) |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura TableFormer de IBM: un backbone visual que procesa la imagen de la tabla redimensionada a 448×448 (enc_image_size = 28, P = 784 parches) y un transformer con dimensión oculta 512, 6 capas de decodificador y 8 cabezas de atención de 64 dimensiones por cabeza. La salida se genera de forma autorregresiva como una secuencia de etiquetas OTSL con un vocabulario de 13 tokens (`<pad>`, `<unk>`, `<start>`, `<end>`, `ecel`, `fcel`, `lcel`, `ucel`, `xcel`, `nl`, `ched`, `rhed`, `srow`), acompañada de un decodificador de cajas delimitadoras con 3 clases de salida (fondo más las clases listadas en `tm_config.json`, que declara `bbox_classes: 2`).

La innovación de esta exportación concreta es técnica y de empaquetado, no de entrenamiento: se precalcula la división K/V de la atención cruzada (`mem_k` / `mem_v`) una sola vez por imagen de tabla, eliminando la proyección redundante en cada paso de decodificación autorregresiva. La exportación se realizó sin cuantización ni calibración, con entradas dummy sintéticas y `opset_version=17`, `dynamo=False`. No se dispone de información sobre el dataset de entrenamiento original, el número de tokens vistos, la composición de los datos ni si hubo etapas de RLHF o DPO; esos datos corresponden al modelo upstream de Docling y no se detallan en la información disponible.

## Capacidades

- Reconocimiento de estructura de tablas a partir de imagen: genera secuencias OTSL que codifican celdas, encabezados de fila y columna, expansiones de fila y columna y saltos de línea.
- Detección de cajas delimitadoras normalizadas (formato xyxy) para cada celda identificada.
- Clasificación de celdas en las clases definidas por la configuración del modelo.
- Inferencia exclusivamente en CPU mediante ONNX Runtime, con soporte declarado para Python, Rust, C#, Go y Node.js.
- Ejecución sin PyTorch y sin dependencia del paquete `docling`, lo que reduce el peso del entorno de despliegue.
- Integración con pipelines de parseo de documentos tipo Docling para extraer tablas de PDF.
- No soporta generación de texto libre, razonamiento, código, matemáticas, visión general, tool calling, agentes ni capacidades multilingües: su alcance es el análisis estructural de tablas.

## Casos de uso

- Extracción de tablas en pipelines de digitalización documental: el modelo recibe el recorte de cada tabla detectada en una página de PDF y devuelve la estructura OTSL y las cajas, que después se convierten en HTML o CSV; su ejecución en CPU sin PyTorch simplifica el despliegue en servidores sin GPU.
- Procesamiento masivo de informes financieros y memorias anuales: al no requerir GPU y ofrecer unos 1,96 s por tabla en CPU con 4 hilos (según la medición del autor), resulta viable procesar lotes grandes de documentos en infraestructura commodity.
- Servicios de extracción documental como API en microservicios ligeros: la exportación en cuatro grafos ONNX independientes (encoder, decoder_init, decoder_step y bbox_decoder) permite cargar solo las piezas necesarias y ejecutar en contenedores pequeños.
- Integración en aplicaciones escritas en Rust, C#, Go o Node.js: al no depender de PyTorch, el modelo puede embeberse en backends nativos mediante bindings de ONNX Runtime, algo poco habitual en modelos de documento.
- Validación de calidad de digitalización: comparar la estructura OTSL predicha con la estructura esperada de plantillas conocidas para detectar tablas mal escaneadas o rotadas antes de la extracción de datos.
- Reproducción y auditoría de resultados: el repositorio incluye `manifest.json`, `checksums.sha256`, `parity_report_accurate.json` y scripts de exportación y verificación, lo que permite a un equipo de investigación reproducir la conversión y comprobar la paridad frente al modelo original.
- Entornos con restricciones de licencia de software: el uso de ONNX Runtime evita arrastrar el ecosistema de PyTorch en productos donde el tamaño de la imagen de contenedor es crítico.

## Benchmarks y rendimiento

Los únicos datos publicados en la información disponible son la verificación de paridad y el benchmark de CPU del autor frente al predictor de PyTorch (`TFPredictor` de `docling-ibm-models`), sobre las 29 páginas PDF de `docling/tests/data/pdf` (11 con tablas, 36 tablas en total), en CPU con `num_threads=4` y Windows x86_64:

| Dataset | Modo | Tablas probadas | Coincidencia exacta de `rs_seq` | Coincidencia de numero de cajas | Diferencia maxima de bbox (abs) | Media PyTorch (ms/tabla) | Media ONNX (ms/tabla) | Aceleracion |
|---|---|---:|---:|---:|---:|---:|---:|---:|
| `docling/tests/data/pdf` (29 PDF, 11 con tablas) | ACCURATE | 36 | 100,0 % (36/36) | 100,0 % (36/36) | 0,000009 | 4.968,4 ms | 1.962,1 ms | 2,53× |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la información disponible, ya que no son aplicables a una tarea de reconocimiento de estructura de tablas.

## Requisitos de hardware

- VRAM: no aplica en el escenario principal; el modelo está pensado para inferencia en CPU con ONNX Runtime. El tamaño total de los grafos ONNX ronda los 265 MB (encoder 135,0 MB, decoder_init 62,3 MB, decoder_step 62,3 MB, bbox_decoder 5,8 MB).
- Memoria RAM estimada: no disponible de forma explícita; por el tamaño de los pesos en FP32 cabe en varios cientos de megabytes de RAM durante la carga.
- GPU recomendadas: no disponibles ni necesarias según la documentación del autor; el benchmark reportado se realizó en CPU.
- Cabe en cualquier equipo consumer: la inferencia en CPU con 4 hilos promedia 1.962,1 ms por tabla según el propio autor.
- Opciones de despliegue: ONNX Runtime con `CPUExecutionProvider` (documentado); otros ejecutores compatibles con ONNX como TensorRT o DirectML no se mencionan en la información disponible. No hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI, que no son adecuados para este tipo de modelo.
- Latencia y throughput: 1.962,1 ms por tabla en CPU con 4 hilos (Windows x86_64, 36 tablas), frente a 4.968,4 ms del original en PyTorch.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / pasos | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| TableFormer Accurate ONNX (`m92/tableformer-accurate-onnx`) | 212.758.388 bytes en safetensors original; 4 grafos ONNX de ~265 MB | max_steps 1024, vocab OTSL de 13 tokens | 100 % paridad OTSL, 2,53× mas rapido en CPU que PyTorch | Apache 2.0 (pesos) / MIT (scripts) | Hugging Face, ONNX Runtime |
| TableFormer original (`docling-project/docling-models`) | equivalente (mismo modelo base) | max_steps 1024 | referencia de paridad; 4.968,4 ms/tabla en CPU | Apache 2.0 | Hugging Face, requiere PyTorch y docling-ibm-models |
| TableFormer Fast ONNX (`m92/tableformer-fast-onnx`) | no disponible | no disponible | variante mas pequena y rapida segun el autor; sin datos numericos en la informacion disponible | no disponible | Hugging Face |

No se dispone de datos de otros modelos comparables de reconocimiento de estructura de tablas en la información proporcionada.

## Limitaciones y advertencias

- Es una conversion de terceros, no pesos oficiales de IBM ni de Docling; el autor lo advierte explicitamente. La procedencia y la verificacion se apoyan en `manifest.json` y `checksums.sha256`.
- Solo se ofrece FP32; no hay versiones cuantizadas (int8, fp16) en este repositorio, lo que limita la reduccion de huella y latencia.
- La medicion de rendimiento se hizo en un unico entorno (Windows x86_64, CPU, 4 hilos) y sobre 36 tablas; la cifra de 2,53× no debe generalizarse sin medir en el hardware objetivo.
- El alcance es exclusivamente estructural: no extrae el texto de las celdas, solo su organizacion y geometria; el OCR debe realizarse con otro componente del pipeline.
- No hay informacion sobre sesgos, dominios de entrenamiento ni comportamiento con tablas manuscritas, rotadas o de baja resolucion; la evaluacion se limita a los PDF de prueba de Docling.
- Riesgo de alucinacion estructural: como modelo autorregresivo de hasta 1024 pasos, puede generar secuencias OTSL inconsistentes en tablas muy complejas o mal recortadas; no se documentan tasas de error fuera del conjunto de prueba.
- La licencia Apache 2.0 de los pesos subyacentes y la MIT de los scripts de conversion conviven en el repositorio; conviene revisar ambas antes de un uso comercial.
- El modelo tiene muy poca traccion en Hugging Face (17 descargas, 0 likes en el momento de la consulta), por lo que el soporte de la comunidad es minimo.
- No se declaran idiomas soportados, lo que es coherente con una tarea visual, pero implica que no hay garantias sobre tablas con convenciones tipograficas o de escritura no latinas.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/m92/tableformer-accurate-onnx
- Modelo base (Docling): https://huggingface.co/docling-project/docling-models
- Variante fast del mismo autor: https://huggingface.co/m92/tableformer-fast-onnx
- Licencia de los pesos: https://huggingface.co/docling-project/docling-models
