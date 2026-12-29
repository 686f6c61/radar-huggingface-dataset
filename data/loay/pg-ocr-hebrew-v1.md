# loay/pg-ocr-hebrew-v1

## Resumen

PG-OCR Hebrew v1 es un modelo de OCR para hebreo impreso y escaneos de archivo desarrollado por el usuario loay como parte de la colección Pretty Good OCR (PG-OCR) v1. Se trata de un modelo de reconocimiento de linea basado en CTC que se ejecuta en ONNX Runtime sobre CPU, sin depender de PyTorch, CUDA ni GPU alguna. Su objetivo es cubrir documentos impresos modernos, escaneos historicos y tablas estadisticas densas en direccion RTL, en un paquete de apenas 21,5 MB en cuantizacion INT8.

El modelo no funciona de forma aislada para paginas completas: se apoya en el runtime compartido `loay/pg-ocr-shared-v1` para deteccion de lineas, segmentacion de layout, reconstruccion del orden de lectura, extraccion de tablas HTML y formulas LaTeX. Ademas, emite indicadores de calidad de pagina (`page_flags`) en unos 7 ms por pagina para enrutar automaticamente paginas en blanco, manuscritas o especialmente complejas hacia un VLM.

Su relevancia actual radica en la digitalizacion de archivos hebreos con recursos limitados: segun los datos publicados por el autor, reduce el CER mediano en mas de 2x frente a `OCRia-nano-1.5.2` y `Tesseract-5.5.0` sobre un conjunto de 115 paginas, manteniendo un tiempo de 6,79 s por pagina en CPU.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal con decodificacion CTC (detalles de capas no disponibles) |
| Parametros totales | ~18M |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica; ancho dinamico de imagen hasta 2048 px con H=80 |
| Tipos de cuantizacion | INT8 (`model_int8.onnx`) y FP16 (`model_fp16.onnx`) |
| Idiomas soportados | Hebreo (he) |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (`model_int8.onnx`, `model_fp16.onnx`), con `vocab.json` (167 clases) y `config.json` |

## Arquitectura y entrenamiento

PG-OCR Hebrew v1 es un reconocedor de lineas de texto que usa decodificacion CTC sobre un vocabulario de 167 clases y procesa imagenes de 80 px de altura con ancho dinamico de hasta 2048 px. El modelo se distribuye exclusivamente como grafo ONNX para ejecucion con `onnxruntime` en CPU, lo que elimina la necesidad de PyTorch y de aceleracion hardware. El pipeline completo de pagina se completa con el runtime `loay/pg-ocr-shared-v1`, que aporta deteccion de lineas, segmentacion de layout, reconstruccion del orden de lectura en direccion RTL, extraccion de tablas a HTML y reconocimiento de formulas LaTeX.

No se han publicado en la informacion disponible datos sobre el numero de tokens o imagenes de entrenamiento, la composicion del dataset, el uso de tecnicas de ajuste como RLHF o DPO, ni innovaciones de entrenamiento especificas. El autor indica que el modelo esta orientado a libros impresos, escaneos de archivo y documentos de oficina estructurados, con soporte explicito para hebreo RTL y tablas estadisticas densas.

## Capacidades

- Reconocimiento de texto impreso en hebreo, incluyendo documentos modernos, escaneos moviles, impresion historica y tablas RTL densas.
- Salida estructurada a nivel de pagina en combinacion con `pg-ocr-shared-v1`: Markdown, tablas HTML y formulas LaTeX.
- Reconstruccion del orden de lectura para texto en direccion derecha-a-izquierda.
- Indicadores de calidad de pagina (`page_flags`: `no_text`, `is_handwritten`, `hard_page_recommend_vlm`) generados en aproximadamente 7 ms por pagina.
- Enrutamiento CPU-a-VLM integrado: permite derivar solo las paginas mas dificiles (segun el autor, el 5-10% mas complejo) a un modelo de vision-lenguaje mayor.
- Ejecucion en modo linea individual (`--mode line`) o pagina completa (`--mode page`) con salida JSON opcional que incluye `page_flags` y latencias.
- Soporte de API Python mediante `OnnxLineReader` para lectura de lineas desde imagenes PIL.
- No dispone de capacidades de generacion de texto libre, razonamiento, codigo, tool calling ni agentes: es un modelo exclusivamente de OCR.

## Casos de uso

- Digitalizacion de archivos historicos en hebreo: el modelo procesa escaneos de libros y documentos de archivo en CPU, con reconstruccion del orden de lectura RTL, lo que permite alimentar buscadores y repositorios documentales sin infraestructura GPU.
- Extraccion de tablas estadisticas: combinado con `pg-ocr-shared-v1`, convierte tablas RTL densas en tablas HTML, util para digitalizar publicaciones estadisticas y censos historicos.
- Digitalizacion de documentos de oficina en entornos sin GPU: al ejecutarse solo con `onnxruntime` y ocupar 21,5 MB en INT8, puede desplegarse en servidores modestos o equipos de escritorio para digitalizar formularios y correspondencia.
- Enrutamiento hibrido CPU-VLM a gran escala: usando `page_flags`, se procesan localmente las paginas impresas y se envian unicamente las manuscritas o muy degradadas a un VLM, reduciendo el coste de inferencia en proyectos de digitalizacion masiva.
- Integracion en pipelines de gestion documental: la salida JSON con latencias y flags permite automatizar el control de calidad (por ejemplo, descartar paginas en blanco con `no_text` antes de pasar al OCR siguiente).
- Digitalizacion de publicaciones periodicas historicas: el soporte de impresion historica y direccion RTL cubre la conversion de periodicos y revistas en hebreo a texto buscable.
- Reconocimiento de formulas matematicas en documentos academicos hebreos: el pipeline de pagina incluye extraccion de formulas en LaTeX.
- Prototipado e investigacion en OCR de bajo coste: el tamano reducido y la licencia Apache-2.0 permiten usarlo como linea base reproducible en CPU para comparativas academicas.

## Benchmarks y rendimiento

Resultados publicados por el autor sobre un conjunto de 115 paginas en hebreo, ejecutados en CPU con ONNX Runtime:

| Benchmark | Modelo / Motor | CER relativo mediano ↓ | CER relativo micro/media ↓ | CER estricto ↓ | Notas / velocidad |
|---|---|---:|---:|---:|---|
| Hebreo (n=115p) | PG-OCR Hebrew v1 (INT8, CPU) | 10,10% | 21,44% | 22,87% | 6,79 s/pagina |
| Hebreo (n=115p) | PG-OCR Multilingual v1 (INT8, CPU) | 8,82% | 18,07% | 19,17% | Opcion universal |
| Hebreo (n=115p) | OCRia-nano-1.5.2 (CPU) | 22,23% | 29,27% | 30,60% | 4,94 s/pagina |
| Hebreo (n=115p) | Tesseract-5.5.0 (CPU) | 20,99% | 32,42% | 33,95% | 1,33 s/pagina |
| Hebreo (n=115p) | kraken-ppocrv6-medium (CPU) | 29,92% | 36,07% | no disponible | 96,5 s/pagina |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- Inferencia exclusivamente en CPU mediante `onnxruntime`; no requiere GPU ni CUDA.
- Tamano del modelo: 21,47 MB en INT8 (recomendado por defecto) y 34,12 MB en FP16; el repositorio completo ocupa 0,1 GB.
- No cabe en el concepto de VRAM de GPU porque el modelo esta disenado para CPU; en cualquier GPU moderna podria ejecutarse via ONNX Runtime, aunque no es el escenario previsto.
- Latencia publicada: 6,79 s por pagina en el benchmark de 115 paginas; los indicadores `page_flags` tardan aproximadamente 7 ms por pagina.
- Despliegue: `onnxruntime` como unica dependencia de inferencia (sin PyTorch), invocable mediante el script `infer.py` o la API Python `OnnxLineReader`; el runtime auxiliar `pg-ocr-shared-v1` se localiza por `--shared-dir`, variable de entorno `PG_OCR_SHARED_DIR`, directorio hermano o descarga automatica con `huggingface_hub`.
- Threads configurables via `num_threads` en `OnnxLineReader`.
- No se dispone de datos publicados sobre throughput agregado para lotes ni sobre opciones de despliegue con servidores tipo vLLM, TGI o llama.cpp (no aplicables a este formato ONNX de OCR).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | CER relativo mediano (hebreo) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| PG-OCR Hebrew v1 (INT8) | ~18M | Linea, H=80, ancho hasta 2048 px | 10,10% | Apache-2.0 | Hugging Face (ONNX, CPU) |
| PG-OCR Multilingual v1 (INT8) | No disponible | No disponible | 8,82% | No disponible en la informacion | Hugging Face |
| OCRia-nano-1.5.2 | No disponible | No disponible | 22,23% | No disponible en la informacion | No disponible en la informacion |
| Tesseract-5.5.0 | No disponible (no neuronal, motor clasico) | Imagen de pagina | 20,99% | No disponible en la informacion | Open source ampliamente distribuido |
| kraken-ppocrv6-medium | No disponible | No disponible | 29,92% | No disponible en la informacion | No disponible en la informacion |

Nota: PG-OCR Hebrew v1 es superado en precision por la variante multilingue del mismo autor (8,82% frente a 10,10% de CER mediano), que se presenta como opcion universal.

## Limitaciones y advertencias

- Orientado a texto impreso y escaneos de archivo; no esta disenado para escritura manuscrita libre.
- Para paginas manuscritas, revistas ornamentadas o texto muy danado, el autor recomienda usar el enrutador `page_flags` y escalar solo las paginas dificiles a un VLM.
- Los VLM de GPU de 1B-5B parametros pueden superar a los modelos CTC solo-CPU en paginas severamente degradadas donde el contexto semantico ayuda a resolver tinta faltante.
- Soporte de un unico idioma (hebreo); no hay datos de rendimiento en otros idiomas.
- El reconocimiento a nivel de pagina depende del runtime auxiliar `pg-ocr-shared-v1`; sin el, solo ofrece lectura de lineas.
- Riesgo de alucinacion: no aplica como tal al ser un modelo CTC de reconocimiento, pero si puede producir errores de sustitucion de caracteres en texto degradado, con CER estricto del 22,87% en el benchmark del autor.
- Licencia Apache-2.0: permite uso comercial con las condiciones estandar de la licencia; se recomienda conservar avisos de copyright y licencia.
- El proyecto es un trabajo personal independiente del autor, con 53 descargas y 0 likes en el momento de la consulta; la comunidad y el soporte son limitados.
- No se dispone de informacion sobre sesgos, composicion del dataset de entrenamiento ni evaluaciones independientes del modelo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/loay/pg-ocr-hebrew-v1
- Runtime compartido: https://huggingface.co/loay/pg-ocr-shared-v1
- Modelo multilingue: https://huggingface.co/loay/pg-ocr-multilingual-v1
- Coleccion PG-OCR v1: https://huggingface.co/collections/loay/pretty-good-ocr-pg-ocr-v1
- Perfil del autor: https://huggingface.co/loay
