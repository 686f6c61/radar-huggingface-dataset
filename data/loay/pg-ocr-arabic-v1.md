# loay/pg-ocr-arabic-v1

## Resumen

PG-OCR Arabic v1 es un modelo de OCR para documentos en árabe desarrollado por el usuario loay dentro de la familia Pretty Good OCR (PG-OCR). Está diseñado para digitalización de libros impresos, escaneos de archivo y documentos estructurados, y su rasgo diferencial es que se ejecuta íntegramente en CPU mediante ONNX Runtime, sin necesidad de PyTorch, CUDA ni GPU.

El modelo tiene aproximadamente 18 millones de parámetros y se distribuye en dos variantes (INT8 de 21,54 MB y FP16 de 34,25 MB), junto con un modelo de lenguaje de caracteres de 6-gramas y un léxico de palabras superficiales para remuestrear la decodificación CTC. Trabaja con un vocabulario de 338 clases y anchura dinámica de hasta 2048 píxeles con altura fija de 80 píxeles.

Se complementa con `loay/pg-ocr-shared-v1` (v2.0.0), un runtime compartido que aporta detección de líneas, segmentación de layout, reconstrucción de orden de lectura RTL, extracción de tablas HTML y fórmulas LaTeX. La relevancia actual radica en que ofrece OCR árabe de precisión competitiva (1,52 % de CER mediano en Eval50) sin infraestructura GPU, lo que facilita proyectos de archivo y digitalización a gran escala.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Red neuronal de reconocimiento de texto con decodificación CTC (detalles internos no disponibles) |
| Parámetros totales | ~18 M (modelo de reconocimiento); el runtime compartido y los ficheros auxiliares añaden ~3,8 MB de LM y léxico |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible; procesa página completa con anchura dinámica de hasta 2048 px y altura fija de 80 px |
| Tipos de cuantización | INT8 (`model_int8.onnx`, 21,54 MB) y FP16 (`model_fp16.onnx`, 34,25 MB) |
| Idiomas soportados | Árabe (código `ar`), con soporte RTL |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (ejecutable con `onnxruntime`); ficheros auxiliares `vocab.json`, `charlm6.npz`, `surface_freq.tsv.gz` y `config.json` |

## Arquitectura y entrenamiento

El modelo es un reconocedor de líneas de texto entrenado con pérdida CTC y un vocabulario de 338 clases de caracteres árabes. Se ejecuta sobre ONNX Runtime en CPU, sin dependencias de PyTorch ni CUDA. La decodificación puede ser voraz (`--decode greedy`) o con haz CTC margin-gated (`--decode auto` / `beam_morph`), que usa un modelo de lenguaje de caracteres de 6-gramas (`charlm6.npz`, 2,97 MB) y un léxico de frecuencias de palabras (`surface_freq.tsv.gz`, 0,83 MB) para corregir errores de espaciado, puntos diacríticos y hamza sin dependencias adicionales.

El sistema completo se apoya en `loay/pg-ocr-shared-v1` v2.0.0 para detección de líneas, segmentación de layout, reconstrucción del orden de lectura árabe lógico (RTL), extracción de tablas HTML y fórmulas matemáticas en LaTeX. Incluye además un enrutador CPU-a-VLM denominado `page_flags` que emite indicadores de calidad de página (`no_text`, `is_handwritten`, `hard_page_recommend_vlm`) en aproximadamente 7 ms por página, permitiendo saltar páginas vacías o redirigir páginas manuscritas o complejas a un VLM. No se dispone de información sobre el número de tokens de entrenamiento ni sobre la composición del dataset utilizado, salvo que la evaluación se realizó sobre `Misraj/Misraj-DocOCR`.

## Capacidades

- Reconocimiento óptico de caracteres árabes impresos y de archivo, con soporte completo de RTL.
- Salida estructurada de página completa cuando se combina con el runtime compartido: detección de líneas, segmentación de layout y reconstrucción del orden de lectura lógico.
- Extracción de tablas HTML y fórmulas matemáticas en LaTeX mediante el runtime compartido.
- Manejo de prosa multicolumna, pareados de poesía, notas al pie y tablas RTL complejas.
- Decodificación CTC con haz margin-gated asistida por LM de caracteres de 6-gramas y léxico de palabras.
- Enrutador de calidad de página (`page_flags`) para clasificar páginas como sin texto, manuscritas o candidatas a VLM.
- Ejecución íntegra en CPU con ONNX Runtime, sin GPU, sin PyTorch y con latencia reducida por página.

## Casos de uso

- Digitalización de archivos históricos y fondos bibliográficos: el modelo procesa escaneos de libros impresos en árabe a ~2,8 s por página en 4 hilos de CPU, sin requerir infraestructura GPU, lo que permite proyectos de digitalización masiva en equipos modestos.
- Reconocimiento de libros impresos en árabe con layout complejo: el runtime compartido reconstruye el orden de lectura RTL en prosa multicolumna, pareados de poesía y notas al pie, manteniendo la estructura lógica del documento.
- Extracción de tablas de documentos árabes: mediante la segmentación de layout y la extracción de tablas HTML del runtime compartido, se pueden convertir tablas RTL complejas en datos estructurados para análisis posterior.
- Clasificación previa de páginas en pipelines de OCR: `page_flags` permite saltar páginas en blanco y derivar páginas manuscritas o de alta complejidad a un VLM en ~7 ms por página, ahorrando coste en pipelines heterogéneos.
- OCR de bajo coste en entornos sin GPU: en servidores CPU o incluso portátiles, el modelo INT8 de 21,54 MB cabe en memoria y procesa volúmenes moderados con la decodificación CTC voraz o con haz asistido por LM.
- Procesado de documentos en producción con latencia controlada: la combinación de decodificación `beam_morph` y el enrutador de páginas permite construir pipelines reproducibles con trazas de calidad y pocas dependencias.

## Benchmarks y rendimiento

Resultados declarados por el autor (model-index y model card; varias métricas están marcadas como no verificadas).

| Benchmark | Modelo / Motor | Mediana CER rel. ↓ | CER rel. micro/media ↓ | CER estricto ↓ | Notas |
|---|---|---:|---:|---:|---|
| Arabic Eval50 (`n=50`) | PG-OCR Arabic v1.1.0 (INT8 + `beam_morph`, CPU) | 1,52 % | 9,52 % media (10,67 % micro) | 3,35 % mediana | TEDS 73,9 % / 86,1 % dir-inv · 2,82 s/página |
| Arabic Eval50 (`n=50`) | PG-OCR Multilingual v1 (INT8, CPU) | 2,99 % | 10,91 % media | 4,46 % mediana | TEDS 64,2 % · 0,0 % bucles |
| Arabic Eval50 (`n=50`) | LightOnOCR-3-0.8B (VLM 0,85B) | 5,33 % | 20,01 % media | 7,98 % mediana | TEDS 80,3 % · 2,0 % bucles · 19,8 s/página |
| Arabic Eval50 (`n=50`) | kraken-ppocrv6-medium (CPU) | 17,35 % | 27,58 % media | — | 48,1 s/página CPU |
| Arabic Eval462 (`n=462`) | PG-OCR Arabic v1.1.0 (INT8 + `beam_morph`, CPU) | 2,92 % | 9,86 % media (8,54 % micro) | 4,98 % mediana | TEDS 63,2 % / 82,9 % dir-inv · 14,00 % WER micro · 0,0 % bucles |

Comparativa en CPU frente a VLM en GPU sobre árabe (declarada por el autor):

| Modelo | Tipo y hardware | Parámetros / tamaño | Eval50 med. CER rel. ↓ | Eval50 media CER rel. ↓ | Tasa de bucles ↓ | Latencia mediana |
|---|---|---:|---:|---:|---:|---:|
| PG-OCR Arabic v1.1.0 | CPU ONNX puro | ~18 M (21,5 MB + 3,8 MB LM) | 1,52 % | 9,52 % | 0,0 % | 2,82 s/página |
| PG-OCR Multilingual v1 | CPU ONNX puro | ~47 M (51,5 MB) | 2,99 % | 10,91 % | 0,0 % | 8,7 s/página |
| LightOnOCR-3-0.8B (zero-shot) | VLM en GPU | 0,85 B | 5,33 % | 20,01 % | 2,0 % | 19,8 s/página |
| kraken-ppocrv6-medium | CPU puro | 15,9 M | 17,35 % | 27,58 % | 0,0 % | 48,1 s/página |

Resultados declarados sobre Misraj/Misraj-DocOCR (400 páginas): Baseer CER 0,159; Plain Exact-Letter CER 0,135; Plain Median CER 0,052; chrF 86,18; TEDS (tablas) 43,1; MARS 64,64; Token-Multiset F1 86,95. El autor también reporta 2,82 % de CER medio en escaneos de archivo árabes independientes (`ocr-tests`) con 0,0 % de bucles.

## Requisitos de hardware

- Inferencia en CPU pura: el modelo INT8 ocupa 21,54 MB y el FP16 34,25 MB; los ficheros auxiliares del LM suman ~3,8 MB. No requiere GPU ni VRAM.
- GPU recomendadas: no disponibles; no es necesario GPU, el modelo está diseñado para ejecutarse en CPU.
- Cabe en cualquier equipo con CPU moderna; no se especifica RAM mínima, pero el tamaño de pesos permite ejecución en portátiles convencionales.
- Opciones de despliegue: `onnxruntime` en Python; combinado con `loay/pg-ocr-shared-v1` v2.0.0 para detección de líneas, layout, tablas y orden de lectura. No se indican integraciones con vLLM, llama.cpp, Ollama o TGI (no aplican a un modelo ONNX de OCR de este tipo).
- Latencia y throughput reportados por el autor: ~2,82 s por página en 4 hilos de CPU (Eval50); ~14 s/página en Eval462. El enrutador `page_flags` tarda ~7 ms por página.
- Requisito de anchura: el modelo procesa líneas con altura fija de 80 px y anchura dinámica de hasta 2048 px.

## Comparativa con modelos similares

| Modelo | Parámetros | Hardware | Eval50 med. CER rel. ↓ | Loops | Latencia | Licencia |
|---|---:|---|---:|---:|---:|---|
| PG-OCR Arabic v1.1.0 | ~18 M | CPU ONNX | 1,52 % | 0,0 % | 2,82 s/página | Apache 2.0 |
| PG-OCR Multilingual v1 | ~47 M | CPU ONNX | 2,99 % | 0,0 % | 8,7 s/página | No disponible en la información proporcionada |
| LightOnOCR-3-0.8B | 0,85 B | GPU VLM | 5,33 % | 2,0 % | 19,8 s/página | No disponible en la información proporcionada |
| kraken-ppocrv6-medium | 15,9 M | CPU | 17,35 % | 0,0 % | 48,1 s/página | No disponible en la información proporcionada |

## Limitaciones y advertencias

- Modelo específico de árabe: no cubre otros idiomas (la alternativa multilingüe de la misma familia es `loay/pg-ocr-multilingual-v1`).
- No está pensado para páginas manuscritas ni de alta complejidad; el propio enrutador `page_flags` recomienda derivarlas a un VLM.
- Las métricas del model-index están marcadas como no verificadas; los resultados de benchmarks provienen del propio autor.
- La precisión depende del uso de `beam_morph`; el modo `--decode greedy` puede degradar la corrección de espaciado, puntos diacríticos y hamza.
- En Eval462 el CER medio (9,86 %) es mucho mayor que el mediano (2,92 %), lo que indica colas de páginas difíciles y riesgo de errores elevados en casos atípicos.
- El TEDS en tablas declarado en el model-index es 43,1, sensiblemente inferior a los TEDS reportados en Eval50 (73,9 %) y Eval462 (63,2 %); conviene validar la extracción de tablas en el corpus propio.
- La licencia Apache 2.0 permite uso comercial, pero el autor no documenta sesgos conocidos ni proporciona garantías de precisión en dominios específicos.
- El runtime compartido `pg-ocr-shared-v1` es necesario para el flujo de página completa; el modelo por sí solo realiza reconocimiento de líneas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/loay/pg-ocr-arabic-v1
- Runtime compartido: https://huggingface.co/loay/pg-ocr-shared-v1
- Modelo multilingüe: https://huggingface.co/loay/pg-ocr-multilingual-v1
- Colección PG-OCR v1: https://huggingface.co/collections/loay/pretty-good-ocr-pg-ocr-v1
- Dataset de evaluación: https://huggingface.co/datasets/Misraj/Misraj-DocOCR
