# loay/pg-ocr-cyrillic-v1

## Resumen

PG-OCR Cyrillic v1 es un modelo de OCR (reconocimiento óptico de caracteres) desarrollado por el usuario de Hugging Face loay dentro de su proyecto PG-OCR (Pretty Good OCR). Es un modelo de conversión imagen-a-texto orientado exclusivamente a alfabeto cirílico, que cubre ruso, ucraniano, búlgaro, bielorruso, serbio, macedonio y ortografía histórica pre-1918, con un vocabulario de 220 clases. Su principal propuesta de valor es que se ejecuta íntegramente en CPU con ONNX Runtime, sin necesidad de GPU ni de PyTorch.

El modelo es muy compacto: aproximadamente 18 millones de parámetros y archivos de pesos de entre 21 y 34 MB según la cuantización. Se complementa con el runtime compartido `loay/pg-ocr-shared-v1` (versión 2.0.0), que aporta detección de líneas, segmentación de layout, reconstrucción del orden de lectura, extracción de tablas en HTML y fórmulas matemáticas en LaTeX. El decodificador usa CTC con un léxico opcional de frecuencias de superficie para el reajuste de haces (beam rescoring).

Es relevante ahora porque demuestra que un modelo de OCR dedicado, minúsculo y ejecutable localmente puede superar en precisión a Tesseract-5.5.0 y a soluciones basadas en PP-OCR en documentos cirílicos, incluyendo material de archivo y prensa antigua, un segmento habitualmente mal cubierto por los OCR generalistas.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | CNN + CTC (reconocimiento de líneas en ONNX; el pipeline completo se apoya en `pg-ocr-shared-v1` para layout y detección de líneas) |
| Parámetros totales | ~18 millones |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo de imagen a texto, no de lenguaje) |
| Tipos de cuantización | INT8 (`model_int8.onnx`) y FP16 (`model_fp16.onnx`) |
| Idiomas soportados | Ruso (ru), ucraniano (uk), búlgaro (bg), bielorruso (be), serbio (sr), macedonio (mk) y ortografía cirílica pre-1918 |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (INT8 y FP16), más `vocab.json`, `config.json` y `surface_freq.tsv.gz` |

## Arquitectura y entrenamiento

El modelo es un reconocedor de texto basado en CTC con un vocabulario de 220 clases que incluye caracteres cirílicos modernos y símbolos de la ortografía prerrevolucionaria (`ѣ`, `і`, `ѳ`, `ѵ`). La entrada tiene una altura fija de 80 píxeles (`H=80`) y anchura dinámica de hasta 2048 píxeles, lo que permite procesar líneas de texto largas en una sola pasada. La inferencia se realiza con ONNX Runtime en CPU, sin dependencias de PyTorch ni CUDA, y el decodificador puede operar en modo greedy o con beam search asistido por el léxico `surface_freq.tsv.gz`.

El modelo forma parte de un pipeline más amplio: el runtime compartido `loay/pg-ocr-shared-v1` v2.0.0 se encarga de la detección de líneas, la segmentación de layout, la reconstrucción del orden de lectura, la extracción de tablas a HTML y el reconocimiento de fórmulas LaTeX. Este runtime incorpora además un router CPU-a-VLM que emite banderas de calidad de página (`no_text`, `is_handwritten`, `hard_page_recommend_vlm`) en aproximadamente 7 ms por página, permitiendo saltar páginas en blanco o derivar páginas manuscritas y complejas a un modelo de visión-lenguaje. No se dispone en la información proporcionada de detalles sobre el corpus de entrenamiento, el número de tokens de imagen procesados ni el uso de técnicas de alineación como RLHF o DPO, que no son habituales en modelos OCR dedicados.

## Capacidades

- Reconocimiento de texto impreso en cirílico moderno (ru, uk, bg, be, sr, mk) y en ortografía histórica pre-1918.
- Procesamiento de páginas completas con detección de líneas, segmentación de layout y reconstrucción del orden de lectura mediante el runtime compartido.
- Extracción de tablas a formato HTML y reconocimiento de fórmulas matemáticas en LaTeX (a través de `pg-ocr-shared-v1`).
- Inferencia exclusivamente en CPU con ONNX Runtime, sin GPU, CUDA ni PyTorch.
- Reajuste del haz CTC mediante un léxico de frecuencias de superficie.
- Detección automática de calidad de página mediante banderas (`no_text`, `is_handwritten`, `hard_page_recommend_vlm`) en aproximadamente 7 ms por página.
- Entrada de imagen con anchura dinámica de hasta 2048 píxeles y altura fija de 80 píxeles.
- No dispone de tool calling, razonamiento de múltiples pasos ni capacidades de agente, por tratarse de un modelo puramente perceptual.

## Casos de uso

- Digitalización de archivos y prensa histórica: el vocabulario de 220 clases que incluye `ѣ`, `і`, `ѳ` y `ѵ` permite transcribir documentos rusos anteriores a 1918 sin necesidad de modelos o vocabularios específicos para ortografía obsoleta.
- OCR de documentos administrativos en varios idiomas cirílicos: un único modelo cubre ruso, ucraniano, búlgaro, bielorruso, serbio y macedonio, evitando despliegue de pipelines separados por idioma.
- Procesamiento local sin GPU en entornos con recursos limitados: con 18M de parámetros en INT8 (21,49 MB) y solo ONNX Runtime, puede desplegarse en servidores sin tarjeta gráfica, portátiles o dispositivos de borde.
- Extracción de tablas en informes y formularios: el pipeline con `pg-ocr-shared-v1` produce tablas HTML con un TEDS de 27,99 en DocAtlas-Bench, útil para digitalizar inventarios o extractos contables impresos.
- Filtrado previo en pipelines de digitalización masiva: las banderas de calidad emitidas en unos 7 ms por página permiten descartar páginas en blanco o derivar manuscritos a un VLM antes de invocar el OCR completo.
- Extracción de fórmulas y texto técnico en publicaciones en cirílico: la salida LaTeX del runtime compartido permite integrar las fórmulas en repositorios de documentación o bases de datos científicas.
- Digitalización de fondos bibliotecarios con requisitos de soberanía de datos: al ejecutarse localmente con licencia Apache 2.0 y sin dependencias externas, el modelo es adecuado para instituciones que no pueden enviar imágenes a servicios en la nube.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados de forma independiente) en documentos cirílicos con INT8 y léxico, ejecutados en CPU:

| Benchmark | Modelo / Motor | CER mediana relativa | CER micro/media relativa | CER estricta | Notas |
|---|---|---:|---:|---:|---|
| Cyrillic (n=120 páginas) | PG-OCR Cyrillic v1 (INT8 + léxico, CPU) | 1,23 % | 7,14 % | 7,98 % | 11,16 % WER |
| Cyrillic (n=120 páginas) | PG-OCR Multilingual v1 (INT8, CPU) | 1,20 % | 6,28 % | 7,02 % | Opción universal |
| Cyrillic (n=120 páginas) | Tesseract-5.5.0 (CPU) | 2,86 % | 10,16 % | 11,10 % | 16,95 % WER |
| Cyrillic (n=120 páginas) | kraken-ppocrv6-medium (CPU) | 4,20 % | 9,50 % | — | 210 s/página |
| Cyrillic (n=120 páginas) | OCRia-nano-1.5.2 (CPU) | 9,64 % | 11,82 % | 12,54 % | 21,58 % WER |
| Cyrillic (n=120 páginas) | PaddleOCR PP-OCRv5 (ONNX CPU) | 11,09 % | 43,59 % | 45,26 % | 58,45 % WER |

Resultados en benchmarks públicos de parsing de documentos, con `pg-ocr-shared-v1` v2.0.0:

| Benchmark | Split / páginas | Métricas oficiales | PG-OCR Cyrillic v1 (CPU) | Líneas base publicadas |
|---|---|---|---:|---|
| Delores-Lin/MDPBench | Ruso (160 páginas: 40 digitales + 120 fotografiadas) | Total / Digital / Foto | 50,2 / 79,2 / 40,3 | LightOnOCR-2-1B: 54,3 · MonkeyOCR-pro-3B: 42,6 · DeepSeek-OCR: 36,2 · PP-StructureV3: 7,5 |
| ahmedheakl/DocAtlas-Bench | 12 idiomas cirílicos | Text Edit / RO / TEDS / Overall | Text 0,142 · RO 0,024 · TEDS 27,99 · 56,90 | `run_eval.py` oficial sin modificar |

## Requisitos de hardware

- Inferencia íntegramente en CPU con ONNX Runtime; no requiere GPU ni CUDA.
- Los pesos INT8 ocupan 21,49 MB y los FP16, 34,16 MB; el repositorio completo ocupa 0,1 GB. La memoria RAM necesaria es muy reducida (unos cientos de MB incluyendo runtime y buffers), aunque el dato exacto de pico de memoria no está publicado.
- Cualquier CPU x86 o ARM moderna sirve; para procesamiento por lotes se recomienda un procesador multinúcleo para paralelizar páginas.
- No aplica el criterio de "cabe en GPU de consumo": el modelo está diseñado para ejecutarse sin GPU, aunque puede correr sobre CPU de cualquier máquina. En GPU el ahorro sería marginal y no es el objetivo de diseño.
- Opciones de despliegue: ONNX Runtime con el script `infer.py` proporcionado, con modos de línea y página completa, usando `--shared-dir`, la variable `PG_OCR_SHARED_DIR` o la descarga automática vía `huggingface_hub`.
- Rendimiento: el router de banderas de página tarda aproximadamente 7 ms por página; el resto del throughput no está publicado en la información disponible, salvo el dato comparativo de kraken-ppocrv6-medium a 210 s por página.

## Comparativa con modelos similares

| Modelo | Parámetros | Enfoque | CER mediana (cirílico) | Licencia | Disponibilidad |
|---|---|---|---:|---|---|
| PG-OCR Cyrillic v1 | ~18 M | OCR ONNX CPU, CTC | 1,23 % | Apache 2.0 | Hugging Face, ONNX |
| Tesseract-5.5.0 | No disponible | OCR clásico basado en LSTM | 2,86 % | Apache 2.0 | Ampliamente distribuido |
| PaddleOCR PP-OCRv5 (ONNX CPU) | No disponible | OCR CNN + atención | 11,09 % | Apache 2.0 | ONNX, PaddlePaddle |
| kraken-ppocrv6-medium | No disponible | OCR especializado (documentos históricos) | 4,20 % | No disponible | PyTorch |
| LightOnOCR-2-1B | ~1 B (según nombre) | VLM de documentos | No disponible (MDPBench ruso: 54,3) | No disponible | Hugging Face |

En MDPBench en ruso, PG-OCR Cyrillic v1 con el runtime compartido obtiene 50,2 en el conjunto total, por encima de MonkeyOCR-pro-3B (42,6) y DeepSeek-OCR (36,2), aunque por debajo de LightOnOCR-2-1B (54,3) y muy por debajo de PP-StructureV3 (7,5). En páginas digitales alcanza 79,2, mientras que en páginas fotografiadas cae a 40,3.

## Limitaciones y advertencias

- La cobertura lingüística se limita al alfabeto cirílico; no reconoce texto en latín, griego u otros alfabetos.
- Los resultados de benchmarks proceden del autor y figuran como no verificados de forma independiente; conviene validarlos sobre el corpus propio antes de adoptar decisiones de producción.
- En del texto manuscrito o de composición muy compleja el modelo no está diseñado para resolverlo: las banderas `is_handwritten` y `hard_page_recommend_vlm` recomiendan derivar esas páginas a un VLM, con el coste adicional que ello implica.
- El rendimiento cae notablemente en páginas fotografiadas en condiciones irregulares (40,3 frente a 79,2 en páginas digitales según MDPBench en ruso).
- El TEDS de tablas de 27,99 en DocAtlas-Bench indica una extracción de tablas todavía imperfecta; conviene revisar la salida HTML en formularios complejos.
- Al ser un modelo perceptual de imagen a texto no ofrece razonamiento ni control de alucinación tipo LLM, pero la decodificación CTC puede insertar o perder caracteres en regiones de baja calidad de imagen.
- En inferencia con INT8, la precisión puede ser inferior a FP16 en documentos con tipografía inusual; para flujos sensibles a calidad se recomienda FP16.
- No se han documentado sesgos específicos en la información disponible, pero el corpus de entrenamiento y su composición no están publicados.
- La licencia Apache 2.0 permite uso comercial y modificación con atribución; el léxico `surface_freq.tsv.gz` y el runtime `pg-ocr-shared-v1` están sujetos a su propia licencia, que debe verificarse antes del despliegue.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/loay/pg-ocr-cyrillic-v1
- Runtime compartido `pg-ocr-shared-v1`: https://huggingface.co/loay/pg-ocr-shared-v1
- Modelo multilingüe `pg-ocr-multilingual-v1`: https://huggingface.co/loay/pg-ocr-multilingual-v1
- Colección PG-OCR v1: https://huggingface.co/collections/loay/pretty-good-ocr-pg-ocr-v1
- Dataset DocAtlas-Bench: https://huggingface.co/datasets/ahmedheakl/DocAtlas-Bench
- Dataset MDPBench: https://huggingface.co/datasets/Delores-Lin/MDPBench
- LightOnOCR-2-1B: https://huggingface.co/lightonai/LightOnOCR-2-1B
- MonkeyOCR-pro-3B: https://huggingface.co/echo840/MonkeyOCR-pro-3B
- DeepSeek-OCR: https://huggingface.co/deepseek-ai/DeepSeek-OCR
- PaddleOCR (PP-StructureV3): https://github.com/PaddlePaddle/PaddleOCR
