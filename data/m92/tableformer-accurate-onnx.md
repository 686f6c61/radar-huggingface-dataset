# m92/tableformer-accurate-onnx

## Resumen
`m92/tableformer-accurate-onnx` es una exportación no oficial a ONNX Runtime en FP32 del modelo TableFormer en modo `ACCURATE` de IBM Docling (`TableModel04_rs`), orientada al reconocimiento de estructura de tablas en documentos. Lo publica el usuario `m92` como alternativa portable para hacer inferencia en CPU sin dependencias de PyTorch ni del paquete `docling`, con soporte para Python, Rust, C#, Go, Node.js y C++.

El modelo resuelve un subproblema concreto del parsing de documentos: localizar celdas y reconstruir la estructura lógica de una tabla a partir de una imagen recortada de la misma, emitiendo una secuencia en formato OTSL (Open Table Structure Language) junto con cajas delimitadoras y clases de celda. Los pesos subyacentes pertenecen a IBM/Docling (revisión `fc0f2d4`); la conversión, el wrapper y los scripts de verificación son autoría de `m92`.

Su relevancia práctica es inmediata: el export mantiene una paridad exacta declarada del 100 % en secuencia OTSL (36/36 tablas) frente al predictor PyTorch de `docling-ibm-models`, con una mejora medida de 2,53× en CPU (1.962,1 ms/tabla frente a 4.968,4 ms/tabla), lo que lo convierte en una opción viable para pipelines de extracción de tablas en entornos sin GPU.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder con backbone de visión (config: `hidden_dim=512`, `dec_layers=6`, `nheads=8`, `head_dim=64`, `max_steps=1024`) |
| Parámetros totales | No disponible de forma explícita; el safetensors upstream `tableformer_accurate.safetensors` ocupa 212.758.388 bytes |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica como contexto de texto; `max_steps=1024` pasos de decodificación autorregresiva; imagen de entrada fija de 448×448 (`enc_image_size=28`, `P=784` patches) |
| Tipos de cuantización | FP32 (export directo sin cuantización; opset ONNX 17) |
| Idiomas soportados | No disponible (modelo de visión; no procesa texto libre) |
| Licencia | Apache-2.0 para los pesos upstream; scripts y wrappers de este repo bajo MIT |
| Formato de pesos | ONNX (`encoder.onnx`, `decoder_init.onnx`, `decoder_step.onnx`, `bbox_decoder.onnx`; ~265 MB totales) |

## Arquitectura y entrenamiento
TableFormer combina un backbone de visión que procesa la imagen de la tabla (reescalada a 448×448, 784 patches) con un decoder autorregresivo de 6 capas que genera la secuencia de tokens OTSL del vocabulario de etiquetas (13 tokens: `ecel`, `fcel`, `lcel`, `ucel`, `xcel`, `nl`, `ched`, `rhed`, `srow`, además de especiales como `pad`, `unk`, `start` y `end`). Un decodificador vectorizado independiente (`bbox_decoder.onnx`) predice las cajas delimitadoras normalizadas y las clases de cada celda (3 logits, correspondientes a 2 clases de `bbox_classes` más la clase de fondo).

La innovación del export es técnica, no de entrenamiento: se precomputan las proyecciones K/V de la atención cruzada del decoder una sola vez por imagen (`mem_k` y `mem_v`), eliminando el cálculo redundante en cada paso autorregresivo. La exportación se realizó con `torch.onnx.export` (opset 17, `dynamo=False`) sobre entradas sintéticas, sin cuantización, calibración ni ajuste fino, y el repositorio incluye `manifest.json`, `checksums.sha256`, `export_tableformer_onnx.py` y `verify_parity.py` para reproducibilidad total. No se documenta información sobre datos de entrenamiento, número de tokens, composición del dataset ni técnicas de alineamiento tipo RLHF/DPO.

## Capacidades
- Reconocimiento de estructura de tablas: genera secuencias OTSL que describen filas, columnas, cabeceras y celdas fusionadas.
- Detección y localización de celdas: predice cajas delimitadoras normalizadas (formato xyxy) y clase de cada celda.
- Procesamiento de imagen de tabla recortada como entrada única (448×448, normalización y redimensionado incluidos en `tm_config.json`).
- Inferencia en CPU mediante ONNX Runtime con `CPUExecutionProvider` y control de hilos (`num_threads`).
- Portabilidad multi-lenguaje: el repositorio incluye guía de implementación para Rust, C#, Go, Node.js y C++.
- Verificación de integridad de los artefactos mediante `checksums.sha256` y comparación de paridad con PyTorch mediante `parity_report_accurate.json`.
- No dispone de tool calling, capacidades de agente, razonamiento multi-paso ni procesamiento multilingüe de texto.

## Casos de uso
- Digitalización de tablas en documentos financieros: empresas que procesan informes trimestrales en PDF pueden recortar tablas y obtener su estructura OTSL para reconstruir tablas HTML o CSV sin GPU.
- Pipelines ETL de facturas y albaranes: el modo `ACCURATE` con paridad exacta frente a PyTorch permite sustituir el stack de Docling por ONNX Runtime en servidores CPU, reduciendo la dependencia de PyTorch.
- Extracción de tablas en entorno de borde (edge computing): al ejecutarse solo con `onnxruntime`, `numpy` y `opencv-python-headless`, puede desplegarse en contenedores ligeros o dispositivos sin acelerador.
- Integración en servicios escritos en Rust, C# o Go: el repositorio documenta cómo consumir los cuatro grafos ONNX desde lenguajes sin ecosistema PyTorch, útil para aplicaciones de gestión documental corporativa.
- Auditoría y verificación reproducible: al incluir `parity_report_accurate.json` y `checksums.sha256`, un equipo de calidad puede validar que la salida ONNX coincide con la referencia PyTorch antes de desplegar en producción.
- Procesamiento por lotes de archivos escaneados: la mejora declarada de 2,53× en CPU reduce el tiempo total en tareas de digitalización masiva donde el coste computacional y la ausencia de GPU son limitantes.

## Benchmarks y rendimiento

| Dataset | Modo | Tablas probadas | Coincidencia exacta `rs_seq` | Coincidencia de número de bboxes | Diferencia máxima de bbox (abs) | Media PyTorch (ms/tabla) | Media ONNX (ms/tabla) | Aceleración |
|---|---|---:|---:|---:|---:|---:|---:|---:|
| `docling/tests/data/pdf` (29 PDFs; 11 con tablas) | `ACCURATE` | 36 | 100,0 % (36/36) | 100,0 % (36/36) | 0,000009 | 4.968,4 ms | 1.962,1 ms | 2,53× |

Medición realizada en CPU, `num_threads=4`, Windows x86_64, con `verify_parity.py` frente a `TFPredictor` de `docling-ibm-models`. No se han publicado resultados de benchmarks en la información disponible más allá de esta comparación de paridad y tiempos.

## Requisitos de hardware
- VRAM estimada para inferencia: no disponible explícitamente; el conjunto de pesos ocupa ~265 MB en FP32 (el modelo está optimizado para ejecución en CPU).
- GPU recomendadas: no disponibles ni necesarias para el caso de uso declarado; el repositorio configura `CPUExecutionProvider`.
- Cabe en CPU de consumo general: diseñado específicamente para inferencia en CPU sin PyTorch.
- Opciones de despliegue: ONNX Runtime (Python, Rust, C#, Go, Node.js, C++), con scripts de ejemplo incluidos (`inference_example.py`).
- Latencia y throughput estimados: 1.962,1 ms por tabla de media en el hardware de prueba (CPU, 4 hilos, Windows x86_64); el throughput exacto en otros hardware no está publicado.

## Comparativa con modelos similares

| Modelo | Tipo | Entrada | Precisión | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|---|
| `m92/tableformer-accurate-onnx` | TableFormer ACCURATE exportado a ONNX | Imagen 448×448 | FP32 | Apache-2.0 (pesos), MIT (scripts) | Hugging Face, repo propio | 2,53× más rápido en CPU que PyTorch, paridad 100 % declarada |
| `m92/tableformer-fast-onnx` | TableFormer FAST exportado a ONNX | Imagen 448×448 | No disponible | No disponible | Hugging Face | Variante más pequeña y rápida según la model card |
| `docling-project/docling-models` (referencia) | TableFormer ACCURATE original en safetensors | Imagen 448×448 | FP32 | Apache-2.0 | Hugging Face / IBM Docling | Requiere PyTorch y `docling-ibm-models`; base de la comparación de paridad |

No se dispone de otros modelos comparables en la información proporcionada.

## Limitaciones y advertencias
- Es una conversión de terceros, no el modelo oficial de IBM/Docling; los pesos subyacentes pertenecen a `docling-project/docling-models` (revisión `fc0f2d4`).
- La licencia Apache-2.0 cubre los pesos; los scripts, wrapper y guía de verificación de este repositorio están bajo MIT. Para uso comercial debe comprobarse la licencia del modelo upstream.
- El registro solo tiene 0 descargas y 0 likes en el momento de la consulta; no hay evidencia pública de adopción ni validación independiente.
- La paridad se verificó únicamente sobre 36 tablas de 11 PDFs de prueba, en Windows x86_64; no hay garantía de comportamiento idéntico en otros dominios documentales o plataformas.
- Al ser un modelo de visión para tablas, no soporta texto libre, razonamiento, tool calling ni generación multimodal general.
- El modelo requiere tablas previamente recortadas como imagen de entrada; el recorte y el preprocesado corren a cargo del integrador.
- Riesgo de alucinación estructural en tablas con layout inusual (celdas anidadas, tablas sin bordes claros) no está evaluado en la información disponible.
- El tamaño del repositorio (0,3 GB) y el total de grafo ONNX (~265 MB) obligan a planificar almacenamiento y ancho de banda de distribución en despliegues a gran escala.

## Enlaces
- Hugging Face: https://huggingface.co/m92/tableformer-accurate-onnx
- Variante FAST: https://huggingface.co/m92/tableformer-fast-onnx
- Modelo base: https://huggingface.co/docling-project/docling-models
- Licencia upstream: https://huggingface.co/docling-project/docling-models (sección de licencia)
- Repositorio Docling (referenciado en la model card): https://github.com/docling-project/docling
