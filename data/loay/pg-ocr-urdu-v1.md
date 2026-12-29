# loay/pg-ocr-urdu-v1

## Resumen

PG-OCR Urdu v1 es un modelo de reconocimiento óptico de caracteres (OCR) para urdu, enfocado en tipografías Nastaliq y Naskh, desarrollado por loay como parte de la colección Pretty Good OCR (PG-OCR) v1. Resuelve la digitalización de documentos impresos y escaneos de archivo en urdu mediante inferencia exclusivamente en CPU con ONNX Runtime, prescindiendo de PyTorch, GPU o CUDA.

El modelo está orientado a líneas de texto y páginas completas, y se complementa con el runtime compartido `loay/pg-ocr-shared-v1` para detección de líneas, segmentación de layout, reconstrucción del orden de lectura, extracción de tablas HTML y fórmulas LaTeX. Incluye un enrutador ligero de CPU a VLM (`page_flags`) que genera marcas de calidad de página en aproximadamente 7 ms por página.

Con 18 millones de parámetros y un tamaño de 21,59 MB en INT8, prioriza el despliegue local y el procesamiento por lotes en entornos con recursos limitados. Su relevancia radica en la combinación de precisión para Nastaliq con una huella mínima: obtiene un CER micro del 1,87 % y procesa unas 1,89 s por página en CPU.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CTC, line reader sobre ONNX Runtime (altura fija H=80, ancho dinámico hasta 2048 px) |
| Parametros totales | Aproximadamente 18 M |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo de imagen a texto, anchura de entrada hasta 2048 px) |
| Tipos de cuantizacion | INT8 y FP16 (archivos `model_int8.onnx` y `model_fp16.onnx`) |
| Idiomas soportados | Urdu (`ur`) |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX, más `vocab.json` (484 clases), `config.json` y `surface_freq.tsv.gz` |

## Arquitectura y entrenamiento

El modelo es un lector de líneas basado en CTC con 484 clases de salida, altura de entrada fija de 80 píxeles y anchura dinámica de hasta 2048 píxeles. Se distribuye como grafo ONNX puro para inferencia en CPU, con variantes INT8 y FP16, y una configuración de solo inferencia y decodificación en `config.json`. Admite una lista de frecuencias léxicas opcional (`surface_freq.tsv.gz`) para el rescoring de haces CTC.

El despliegue se realiza junto a `loay/pg-ocr-shared-v1`, que aporta detección de líneas, segmentación de layout, orden de lectura, extracción de tablas a HTML y fórmulas en LaTeX. La información disponible no detalla el volumen de tokens, la composición del dataset de entrenamiento ni si se emplearon técnicas de ajuste como RLHF o DPO. Tampoco se especifica el backbone concreto que envuelve a la cabeza CTC; solo se documentan las dimensiones de entrada, el número de clases y el tamaño de parámetros.

## Capacidades

- Reconocimiento de texto impreso en urdu, cubriendo tanto tipografía Naskh como Nastaliq densa.
- Preservación de la ortografía con ZWNJ.
- Procesamiento de líneas individuales (`--mode line`) y páginas completas (`--mode page`).
- Salida estructurada de página en Markdown, con tablas en HTML y fórmulas en LaTeX mediante el runtime compartido `pg-ocr-shared-v1`.
- Generación de marcas de calidad de página (`no_text`, `is_handwritten`, `hard_page_recommend_vlm`) en torno a 7 ms por página.
- Enrutamiento automático de páginas difíciles hacia un VLM en la nube o en GPU, dejando el resto en CPU local.
- Salida JSON estructurada con las marcas de página y la latencia (`--output-json`).
- Ejecución íntegra en CPU con `onnxruntime`, sin PyTorch ni CUDA.
- Sin soporte documentado de tool calling, agentes, entrada de audio o salida multimodal.

## Casos de uso

- Digitalización de archivos históricos en urdu: se procesan escaneos impresos página a página con el modelo INT8 en CPU y se obtiene Markdown estructurado; se elimina la dependencia de GPU en proyectos de preservación con presupuesto limitado.
- Reconocimiento de prensa y poesía en Nastaliq: el modelo está construido para tipografía Nastaliq densa y mantiene ZWNJ, por lo que es adecuado para diarios y libros de poesía que otros motores OCR confunden.
- Extracción de tablas de documentos de oficina: mediante `pg-ocr-shared-v1` se genera HTML de tablas junto al texto, útil para digitalizar formularios y contabilidad impresa.
- Filtrado automático de páginas en lotes masivos: las marcas `no_text`, `is_handwritten` y `hard_page_recommend_vlm` permiten descartar páginas en blanco y clasificar páginas problemáticas antes de decidir si van a un VLM.
- Enrutado híbrido CPU-VLM para manuscritos: el modelo procesa la mayoría de las páginas localmente y solo envía a un VLM el 5-10 % más difícil (manuscritos, escaneos muy degradados), reduciendo coste y latencia frente a procesar todo en GPU.
- Procesamiento en equipos sin GPU: al funcionar con `onnxruntime` y 21,59 MB en INT8, es viable en servidores pequeños, portátiles y entornos integrados donde no se puede instalar PyTorch.
- Recuperación de textos matemáticos: la salida LaTeX de fórmulas permite convertir páginas con contenido matemático a formato legible y editable.

## Benchmarks y rendimiento

Resultados publicados por el autor en la model card (conjunto de 160 páginas, inferencia en CPU):

| Benchmark | Modelo / motor | CER rel. mediana ↓ | CER rel. micro / media ↓ | CER estricto ↓ | WER / velocidad |
|---|---|---:|---:|---:|---|
| Urdu (n=160p) | PG-OCR Urdu v1 (INT8 + léxico, CPU) | 1,47 % | 1,87 % | 2,29 % | 5,90 % WER · 1,89 s/página |
| Urdu (n=160p) | PG-OCR Urdu Large v1 (H=96 INT8, CPU) | 1,21 % | 1,74 % | 2,20 % | 5,64 % WER · 3,81 s/página |
| Urdu (n=160p) | OCRia-nano-1.5.2 (CPU) | 16,55 % | 9,41 % | 9,91 % | 26,87 % WER · 2,05 s/página |
| Urdu (n=160p) | Tesseract 5.5.0 (CPU) | 39,67 % | 25,47 % | 26,08 % | 45,70 % WER · 2,40 s/página |
| Urdu (n=160p) | kraken-ppocrv6-medium (CPU) | 59,34 % | 42,69 % | — | 51,0 s/página |
| Urdu (n=160p) | PaddleOCR PP-OCRv5 (ONNX CPU) | 93,42 % | 83,23 % | 85,21 % | 95,46 % WER |

No se han publicado otros resultados de benchmarks (por ejemplo, de tareas ajenas a OCR) en la información disponible.

## Requisitos de hardware

- VRAM estimada: no aplica; la inferencia documentada es en CPU.
- GPU recomendadas: no disponibles; el modelo no requiere GPU y no se documenta inferencia en GPU.
- Consumo en GPU de consumo: no aplica (pensado para CPU). El tamaño de 21,59 MB en INT8 lo hace cómodo en cualquier equipo, aunque la ejecución publicada es en CPU.
- Opciones de despliegue: ONNX Runtime con `infer.py` y la API `pg_ocr.ctc_model.OnnxLineReader`; requiere el runtime compartido `loay/pg-ocr-shared-v1` para el modo página. No se documenta soporte en vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput publicados: 1,89 s por página en CPU (INT8 + léxico) para el conjunto de 160 páginas; el modelo Large tarda 3,81 s por página. La generación de `page_flags` se indica en unos 7 ms por página. Los tiempos de kraken (51,0 s/página), OCRia-nano (2,05 s/página), Tesseract (2,40 s/página) y PaddleOCR PP-OCRv5 sirven como referencia.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto / entrada | CER rel. micro (n=160p) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| PG-OCR Urdu v1 | Aprox. 18 M | Ancho de entrada hasta 2048 px, H=80 | 1,87 % | Apache-2.0 | Hugging Face, ONNX Runtime |
| PG-OCR Urdu Large v1 | No disponible | H=96 | 1,74 % | No disponible en la información | Hugging Face |
| OCRia-nano-1.5.2 | No disponible | No disponible | 9,41 % | No disponible | No disponible |
| Tesseract 5.5.0 | No disponible | Páginas completas | 25,47 % | No disponible | Software libre ampliamente disponible |
| PaddleOCR PP-OCRv5 (ONNX CPU) | No disponible | Páginas completas | 83,23 % | No disponible | No disponible |

La comparativa se limita a los datos publicados por el autor de la model card. Solo PG-OCR Urdu v1 tiene licencia y disponibilidad verificadas en la información proporcionada.

## Limitaciones y advertencias

- Orientación a impresión y archivo: no está diseñado para escritura manuscrita cursiva libre, y el autor lo advierte expresamente.
- Riesgo de degradación en páginas muy dañadas: los top 1B-5B de VLMs en GPU pueden superarlo en escaneos severamente degradados, donde el contexto semántico ayuda a resolver tinta faltante.
- Rutado a VLM necesario en casos complejos: manuscritos, revistas ornamentadas y texto con daños requieren usar las marcas `is_handwritten` y `hard_page_recommend_vlm` del runtime compartido para escalar a un VLM.
- Cobertura de idioma limitada al urdu; no se documentan otros idiomas, a diferencia del modelo hermano `loay/pg-ocr-multilingual-v1`.
- Sin información sobre sesgos de género, dialecto o variedades regionales del urdu ni sobre tasas de alucinación; al ser un modelo CTC determinista sobre vocabulario restringido, la generación libre no aplica, aunque sí existen errores ortográficos.
- Licencia Apache-2.0, con uso comercial permitido; no se documentan restricciones adicionales en la información proporcionada.
- Proyecto personal independiente de loay; sin documentación de mantenimiento a largo plazo, soporte empresarial ni garantías.
- La inferencia en GPU no está documentada; el modelo está empaquetado como ONNX de solo inferencia y requiere `onnxruntime`.
- El autor no publica detalles del dataset, por lo que no puede evaluarse el riesgo de sobreajuste al dominio de sus datos de entrenamiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/loay/pg-ocr-urdu-v1
- Runtime compartido: https://huggingface.co/loay/pg-ocr-shared-v1
- Modelo multilingüe: https://huggingface.co/loay/pg-ocr-multilingual-v1
- Modelo de mayor tamaño: https://huggingface.co/loay/pg-ocr-urdu-large-v1
- Colección PG-OCR v1: https://huggingface.co/collections/loay/pretty-good-ocr-pg-ocr-v1
- Perfil del autor: https://huggingface.co/loay
