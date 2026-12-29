# loay/pg-ocr-burmese-v1

## Resumen
PG-OCR Burmese (Myanmar) v1 es un modelo de OCR para birmano/myanmar desarrollado por el usuario loay como parte de su colección Pretty Good OCR (PG-OCR). Está diseñado para ejecutarse íntegramente en CPU mediante ONNX Runtime, sin dependencias de PyTorch ni GPU, con un tamaño inferior a 22 MB en su versión INT8. Resuelve la digitalización de libros impresos y documentos de archivo en escritura birmana, un idioma con glifos apilados, medias consonantes y formas circulares que complican el reconocimiento.

El modelo tiene unos 18 millones de parámetros, una arquitectura CTC de lectura de líneas con 302 clases y soporta anchuras dinámicas de hasta 2048 px con altura fija de 80 px. Se integra con el runtime compartido `loay/pg-ocr-shared-v1` para detección de líneas, segmentación de layout, reconstrucción de orden de lectura, extracción de tablas HTML y fórmulas LaTeX, además de emitir indicadores de calidad de página (`no_text`, `is_handwritten`, `hard_page_recommend_vlm`) en unos 7 ms por página.

Su relevancia actual radica en la combinación de precisión y coste: según los datos publicados por el autor, reduce el CER relativo a la mitad respecto a OCRia-nano-1.5.2 y a casi una quinta parte respecto a Tesseract-5.5.0 en un conjunto de 87 páginas, manteniendo un tiempo de 2,33 s por página en CPU pura.

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | OCR CTC de líneas sobre ONNX Runtime (con receptor CTC, decodificación por clases de carácter); arquitectura detallada no disponible |
| Parametros totales | ~18 millones (según model card) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo de visión; entrada de imagen H=80 px con anchura dinámica hasta 2048 px) |
| Tipos de cuantizacion | INT8 (`model_int8.onnx`, 21,52 MB) y FP16 (`model_fp16.onnx`, 34,22 MB) |
| Idiomas soportados | Birmano/myanmar (`my`) |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (`model_int8.onnx`, `model_fp16.onnx`) + `vocab.json` y `config.json` |

## Arquitectura y entrenamiento
Se trata de un modelo OCR basado en CTC (Connectionist Temporal Classification) para lectura de líneas, exportado a ONNX Runtime y pensado para inferencia en CPU. El vocabulario contiene 302 clases de carácter, orientadas a resolver correctamente medias consonantes apiladas, kinzi y glifos circulares del birmano. La entrada del lector de líneas trabaja a altura fija de 80 px con ancho dinámico hasta 2048 px, lo que permite procesar líneas y páginas completas sin reescalado rígido.

La model card no detalla la composición del dataset de entrenamiento, el número de tokens o muestras, ni si se aplicó RLHF/DPO o entrenamiento supervisado con datos sintéticos. El modelo forma parte de un ecosistema más amplio con un runtime compartido que añade detección de líneas, segmentación de layout, reconstrucción del orden de lectura, extracción de tablas en HTML y detección de fórmulas LaTeX, así como un router CPU-a-VLM mediante banderas de página. Como innovaciones técnicas destacables, la model card cita la salida Unicode limpia y la emisión de `page_flags` para enrutar páginas difíciles a un VLM en aproximadamente 7 ms por página.

## Capacidades
- Reconocimiento óptico de caracteres en birmano/myanmar impreso y documentos de archivo, con salida Unicode limpia de 302 clases.
- Lectura de líneas individuales (modo `line`) y de páginas completas (modo `page`) con salida en Markdown, tablas HTML y fórmulas LaTeX cuando se usa el runtime compartido.
- Salida estructurada en JSON con banderas de página (`no_text`, `is_handwritten`, `hard_page_recommend_vlm`) y métricas de latencia.
- Detección y enrutamiento de páginas: enruta páginas manuscritas o de alta complejidad a un VLM y procesa el resto localmente en CPU.
- Extracción de tablas en HTML y fórmulas matemáticas en LaTeX (a través de `loay/pg-ocr-shared-v1`).
- Ejecución pura en CPU con `onnxruntime`, sin PyTorch, CUDA ni GPU.
- Soporte de lectura de documentos con anchura dinámica hasta 2048 px y altura de línea fija de 80 px.
- No dispone de tool calling, agentes multi-paso, visión generalista, audio ni modo de razonamiento extendido (no es un VLM de propósito general).

## Casos de uso
- Digitalización de libros impresos en birmano: escaneo página a página con `mode page` para producir Markdown y texto Unicode limpio, aprovechando los 2,33 s/página en CPU y la baja tasa de error (4,08 % de CER mediano relativo).
- Archivo y preservación documental: procesamiento por lotes en servidores sin GPU de colecciones históricas birmanas, con la bandera `no_text` para omitir láminas en blanco.
- Extracción de datos de formularios y oficios administrativos: uso del runtime compartido para segmentar layout y extraer tablas HTML de documentos estructurados impresos.
- Pipeline mixto CPU/VLM con coste controlado: aplicar el router `page_flags` para escalar solo el 5-10 % de páginas más difíciles (manuscritas o dañadas) a un VLM, manteniendo el resto en CPU.
- Búsqueda y recuperación documental: indexar texto OCR limpio en motores de búsqueda o bases vectoriales para consultar corpus birmanos digitalizados.
- Digitalización de publicaciones periódicas y revistas: lectura de columnas estrechas con el detector de líneas y reconstrucción del orden de lectura del runtime compartido.
- Integración en aplicaciones de escritorio o móviles de bajo recurso: el modelo INT8 de 21,52 MB cabe en entornos sin GPU y puede distribuirse como parte de una aplicación local offline.

## Benchmarks y rendimiento
Los resultados publicados por el autor en la model card, sobre un conjunto de 87 páginas en birmano/myanmar ejecutado en CPU pura con ONNX Runtime, son los siguientes:

| Benchmark | Modelo / Motor | CER mediano rel. ↓ | CER micro/medio rel. ↓ | CER estricto ↓ | WER | Velocidad |
|---|---|---:|---:|---:|---:|---:|
| Birmano/myanmar (`n=87p`) | PG-OCR Burmese v1 (INT8, CPU) | 4,08 % | 6,95 % | 7,03 % | 34,7 % | 2,33 s/pg |
| Birmano/myanmar (`n=87p`) | OCRia-nano-1.5.2 (CPU) | 13,07 % | 13,85 % | 14,04 % | 75,1 % | 3,32 s/pg |
| Birmano/myanmar (`n=87p`) | Tesseract-5.5.0 (CPU) | 26,82 % | 30,88 % | 31,96 % | 129,7 % | 2,99 s/pg |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la información disponible, ya que se trata de un modelo de OCR y no de un LLM.

## Requisitos de hardware
- VRAM estimada: 0 GB; el modelo está diseñado para inferencia en CPU pura con `onnxruntime`.
- GPU recomendadas: no aplica; no requiere GPU ni CUDA.
- Memoria y tamaño en disco: `model_int8.onnx` de 21,52 MB (recomendado) o `model_fp16.onnx` de 34,22 MB; el repositorio completo ocupa 0,1 GB.
- CPU: funciona en CPUs estándar; el ejemplo de la model card usa `num_threads=4`.
- Opciones de despliegue: ONNX Runtime directamente, con el script `infer.py` y el runtime compartido `loay/pg-ocr-shared-v1` (descargable vía `huggingface_hub` o variable de entorno `PG_OCR_SHARED_DIR`). No se indican integraciones con vLLM, llama.cpp, Ollama ni TGI, al no ser un LLM.
- Latencia y throughput: 2,33 s por página en CPU (según la tabla de benchmarks); las banderas de página se emiten en aproximadamente 7 ms por página.

## Comparativa con modelos similares
| Modelo | Tipo | Tipo de ejecución | CER mediano rel. (birmano) | WER | Velocidad (CPU) | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|---|
| PG-OCR Burmese v1 (INT8) | OCR CTC ONNX (~18M params) | CPU pura | 4,08 % | 34,7 % | 2,33 s/pg | Apache-2.0 | Hugging Face (`loay/pg-ocr-burmese-v1`) |
| OCRia-nano-1.5.2 | OCR | CPU | 13,07 % | 75,1 % | 3,32 s/pg | No disponible | Usado como comparativa en la model card |
| Tesseract-5.5.0 | OCR clásico (LSTM) | CPU | 26,82 % | 129,7 % | 2,99 s/pg | Apache-2.0 (no confirmado en la información) | Ampliamente disponible |
| PG-OCR Multilingual v1 | OCR multiidioma | CPU | No disponible | No disponible | No disponible | Apache-2.0 (según la colección) | Hugging Face (`loay/pg-ocr-multilingual-v1`) |

## Limitaciones y advertencias
- Está orientado a texto impreso y documentos de archivo; la model card indica explícitamente que no está pensado para escritura cursiva libre.
- El birmano tiene glifos complejos y apilados; aunque el modelo declara 302 clases para resolverlos, la precisión puede degradarse en escaneos de baja calidad, manchas o tinta perdida.
- Riesgo de alucinación o lectura incorrecta en páginas severamente degradadas: la model card reconoce que los VLMs de 1B-5B parámetros en GPU pueden superar a los modelos CTC en CPU cuando se necesita contexto semántico profundo para reconstruir caracteres perdidos.
- Un idioma: solo birmano/myanmar (`my`); no cubre otros idiomas sin usar el modelo multilingüe de la colección.
- Dependencia de un runtime externo (`loay/pg-ocr-shared-v1`) para layout, tablas, fórmulas y banderas de página; sin él, solo ofrece lectura de líneas.
- Licencia Apache-2.0: permite uso comercial y modificación, pero conviene revisar las condiciones de los modelos compartidos de la colección si se integran en producción.
- Proyecto personal independiente del autor loay; el soporte y la actualización continua no están garantizados.
- En la información disponible no figuran detalles sobre el dataset de entrenamiento, posibles sesgos o evaluación con muestras representativas fuera del conjunto de 87 páginas.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/loay/pg-ocr-burmese-v1
- Runtime compartido: https://huggingface.co/loay/pg-ocr-shared-v1
- Modelo multilingüe: https://huggingface.co/loay/pg-ocr-multilingual-v1
- Colección PG-OCR v1: https://huggingface.co/collections/loay/pretty-good-ocr-pg-ocr-v1
- Perfil del autor: https://huggingface.co/loay
