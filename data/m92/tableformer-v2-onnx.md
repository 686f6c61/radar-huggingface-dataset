# m92/tableformer-v2-onnx

## Resumen

TableFormerV2 es un modelo de visión por computador para el reconocimiento de la estructura de tablas en documentos, desarrollado originalmente por IBM para la librería Docling (`docling-project/TableFormerV2`). Dada una imagen recortada de una tabla, devuelve su estructura en formato OTSL (Open Table Structure Language, un lenguaje de etiquetas que codifica celdas `fcel`/`ecel`, encabezados `ched`/`rhed`, saltos de fila `srow` y saltos de línea `nl`) junto con las cajas delimitadoras normalizadas de cada celda.

Este repositorio es una conversión no oficial a ONNX en FP32 realizada por el usuario `m92`, orientada a inferencia en CPU sin dependencias de PyTorch, `transformers` ni `docling`. La conversión expone cuatro grafos (`encoder.onnx`, `decoder_init.onnx`, `decoder_step.onnx` y `bbox_decoder.onnx`), con una arquitectura total de unos 209,7 MB en safetensors y aproximadamente 251,6 MB en ONNX.

La relevancia práctica estriba en dos factores: la reducción de tiempo de inferencia medido (3,13× de media en CPU frente a PyTorch, hasta 8,50× en tablas densas de 512 tokens) y la equivalencia funcional verificada (coincidencia exacta de la secuencia OTSL en 36 de 36 tablas, con una diferencia máxima de bbox de `9e-6`), lo que permite desplegar el parser de tablas en entornos ligeros, contenedores mínimos o lenguajes como Rust, C#, Go o Node.js.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder-decoder de transformers: backbone EfficientNetV2-S con SE y Depthwise Separable Conv Mixer (`use_fpn = false`) + decoder autoregresivo de 4 capas. `embed_dim = 512`, `num_heads = 8`, `head_dim = 64`, `ff_dim = 2048` |
| Parametros totales | No disponible de forma explícita; el checkpoint original `model.safetensors` ocupa 209.735.468 bytes |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | `max_length = 512` tokens de secuencia de salida |
| Tipos de cuantizacion | Solo FP32 (exportación sin cuantización ni calibración) |
| Idiomas soportados | No disponible (modelo de imagen a estructura de tabla, sin componente lingüístico) |
| Licencia | Apache 2.0 (pesos upstream de IBM/Docling); scripts de conversión y verificación bajo MIT |
| Formato de pesos | ONNX (opset 17): `encoder.onnx` 101,5 MB, `decoder_init.onnx` 57,2 MB, `decoder_step.onnx` 57,2 MB, `bbox_decoder.onnx` 35,6 MB |

Datos adicionales: imagen de entrada `448 × 448` RGB NCHW (196 tokens espaciales de 14 × 14), vocabulario de etiquetas de 13 tokens (con IDs de celda `[5, 4, 10, 11, 12]` para `fcel`, `ecel`, `ched`, `rhed` y `srow`), `eos_token_id = 3`, `pad_token_id = 0`.

## Arquitectura y entrenamiento

El modelo sigue un esquema encoder-decoder tipo DETR/modernizado. El encoder usa EfficientNetV2-S como backbone visual, con bloques Squeeze-and-Excitation y un Depthwise Separable Conv Mixer, y produce las representaciones espaciales de la tabla a partir de la imagen de 448 × 448 píxeles. El decoder es un transformer de 4 capas, 8 cabezas y dimensión 512 que genera de forma autorregresiva la secuencia OTSL de estructura de tabla. Un último módulo `bbox_decoder` vectorizado decodifica las cajas delimitadoras normalizadas (`xyxy` en `[0, 1]`) de todas las celdas recolleccionadas.

La conversión a ONNX introduce varias optimizaciones de grafos, sin reentrenar ni calibrar los pesos: se precalcula la k/v de atención cruzada (`mem_k` / `mem_v`) una vez por tabla en `encoder.onnx`; se cachean las proyecciones (K, V) de autoatención por paso en `decoder_step.onnx`; y se elimina la segunda pasada completa del decoder que realiza `generate()` de PyTorch. La exportación se hizo con `torch.onnx.export(..., opset_version=17, dynamo=False)` usando entradas dummy sintéticas. Sobre el entrenamiento original (número de tokens, composición del dataset, uso de RLHF o DPO) no hay información disponible en la model card.

## Capacidades

- Reconocimiento de estructura de tablas: genera la secuencia OTSL con roles de celda (data, encabezado de columna, encabezado de fila, celdas extendidas, saltos de fila y línea).
- Decodificación de cajas delimitadoras normalizadas por celda (`xyxy` en `[0, 1]`).
- Inferencia exclusivamente en CPU con ONNX Runtime, con rendimiento escalable mediante `num_threads`.
- Integración en pipelines de parseo documental, en particular sustituyendo el módulo de tablas de Docling sin dependencia de `docling`.
- Ejecución en múltiples lenguajes: la model card indica disponibilidad para Python, Rust, C#, Go y Node.js.
- Verificación de integridad y de paridad incluida en el repositorio (`manifest.json`, `checksums.sha256`, `verify_parity.py`, `parity_report_v2.json`).
- No soporta tool calling, agentes, razonamiento multimodal general fuera del parseo de tablas ni generación de texto libre.

## Casos de uso

- Extracción de tablas en facturas y albaranes: recortar la región de tabla de un PDF escaneado, pasar la imagen al modelo y reconstruir la cuadrícula a partir de la secuencia OTSL y las cajas; la ventana de 512 tokens cubre tablas densas de hasta 256 celdas según la verificación aportada.
- Digitalización masiva de informes financieros y estados contables: el modelo procesa cada página con tabla en CPU, lo que permite paralelizar en granjas de servidores sin GPU y encajar en entornos con restricciones presupuestarias.
- Sustitución del módulo de tablas de Docling en pipelines existentes: la equivalencia funcional del 100 % en secuencias OTSL y de conteo de cajas permite cambiar el backend a ONNX Runtime sin alterar el resto del pipeline documental.
- Servicios de extracción en contenedores mínimos y edge: al eliminar PyTorch, `transformers` y `docling`, la imagen del contenedor se reduce y el despliegue no requiere GPU, lo cual es útil en entornos hospitalarios, despachos o administraciones con hardware limitado.
- Integración en aplicaciones escritas en lenguajes no Python: la disponibilidad de grafos ONNX estándar permite consumir el modelo desde Rust, C#, Go o Node.js con los bindings de ONNX Runtime.
- Extracción acelerada de tablas muy densas: con un speedup observado de 8,50× en la tabla de 512 tokens (4.221,9 ms frente a 35.867,9 ms en PyTorch), es adecuado para lotes grandes de formularios densos.
- Auditable y reproducible: el repositorio incluye `export_tableformer_v2_onnx.py`, checksums SHA-256 y el informe de paridad, por lo que un equipo de seguridad puede verificar la procedencia y la fidelidad de cada byte antes de desplegarlo.

## Benchmarks y rendimiento

| Dataset | Tablas evaluadas | Coincidencia OTSL exacta | Coincidencia de conteo de cajas | Diferencia máxima de bbox | Diferencia media de bbox | PyTorch medio (ms/tabla) | ONNX medio (ms/tabla) | Aceleración |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| `docling/tests/data/pdf` (29 PDFs; 11 con tablas) | 36 | 100,0 % (36/36) | 100,0 % (36/36) | 0,000009 | 0,0 | 6.016,4 | 1.923,6 | 3,13× |

Resultado destacado por el autor: en la tabla densa de 512 tokens `redp5110_sampled.pdf p2 tbl#0` (256 celdas), PyTorch tardó 35.867,9 ms y ONNX 4.221,9 ms (8,50× más rápido), con coincidencia exacta de tokens y diferencia máxima de bbox de 0,000001. Medición realizada en CPU, `num_threads=4`, Windows x86_64. No hay benchmarks estándar (MMLU, HumanEval, etc.) aplicables a esta tarea ni publicados en la información disponible.

## Requisitos de hardware

- Inferencia exclusiva en CPU con ONNX Runtime; no requiere GPU.
- Tamaño de pesos en FP32 de ~251,6 MB, lo que cabe cómodamente en memoria RAM convencional.
- Número de hilos configurable (`num_threads`); la referencia usa 4 hilos.
- Despliegue mediante ONNX Runtime en Python (`onnxruntime`, `numpy`, `Pillow`, `huggingface-hub`) y mediante bindings de ONNX Runtime en Rust, C#, Go o Node.js.
- No hay integración documentada con vLLM, TGI, llama.cpp ni Ollama, dado que el modelo no es un LLM sino un decoder de estructura que opera sobre imágenes.
- Latencia medida: 1.923,6 ms por tabla de media en el conjunto de prueba con 4 hilos en CPU x86_64; 4.221,9 ms en el caso más denso.

## Comparativa con modelos similares

| Aspecto | m92/tableformer-v2-onnx | docling-project/TableFormerV2 (original PyTorch) | m92/tableformer-accurate-onnx (V1) |
|---|---|---|---|
| Formato | ONNX (opset 17), FP32 | Safetensors, FP32 | ONNX |
| Dependencias | ONNX Runtime, numpy, Pillow | PyTorch, transformers, docling | ONNX Runtime |
| Coincidencia OTSL | 100 % (36/36) | Referencia | No disponible |
| Velocidad media (ms/tabla, CPU) | 1.923,6 | 6.016,4 | No disponible |
| Longitud máxima de salida | 512 tokens | 512 tokens | No disponible |
| Licencia | Apache 2.0 (pesos) / MIT (scripts) | Apache 2.0 | No disponible |
| Disponibilidad | Conversion no oficial en Hugging Face | Referencia oficial en Hugging Face | Conversion no oficial en Hugging Face |

No se dispone de datos comparativos con otros parsers de tablas (por ejemplo, modelos basados en OCR o en LLM multimodal) en la información proporcionada.

## Limitaciones y advertencias

- Es una conversión no oficial de terceros: los pesos pertenecen a IBM/Docling y este repositorio solo redistribuye la exportación ONNX.
- Se etiqueta como versión preview del modelo base, por lo que pueden producirse cambios en el comportamiento esperado en futuras revisiones.
- Solo cubre la estructura de tabla y las cajas; no extrae texto ni contenido de las celdas. Hace falta combinar con un OCR o un extractor textual independiente.
- La ventana de salida es de 512 tokens, por lo que tablas con más de ese número de celdas o elementos estructurales quedan fuera de alcance.
- No admite cuantización documentada; solo se publica FP32, lo que limita la reducción de huella en memoria si fuese necesaria.
- No hay información sobre sesgos del modelo base ni sobre su comportamiento en dominios ajenos al conjunto de prueba (29 PDFs de Docling).
- Riesgo de alucinación estructural inherente a los modelos generativos: una imagen recortada con baja resolución o bordes parciales puede producir celdas inexistentes o mal alineadas.
- La conversión no ha sido validada por IBM/Docling, por lo que no hay garantía de soporte oficial.
- La licencia Apache 2.0 aplica a los pesos originales; los scripts de conversión del repositorio se publican bajo MIT, y el usuario debe respetar ambas condiciones en producción.
- No dispone de benchmarks estándar ni de evaluaciones fuera del conjunto interno; el rendimiento en producción puede variar según el tipo de documento y la CPU.

## Enlaces

- Repositorio ONNX: https://huggingface.co/m92/tableformer-v2-onnx
- Modelo base oficial: https://huggingface.co/docling-project/TableFormerV2
- Modelo V1 (accurate): https://huggingface.co/m92/tableformer-accurate-onnx
- Modelo V1 (fast): https://huggingface.co/m92/tableformer-fast-onnx
