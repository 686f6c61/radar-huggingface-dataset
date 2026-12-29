# loay/pg-ocr-latin-v1

## Resumen

PG-OCR Latin v1 es un modelo especializado de OCR para escritura latina desarrollado por el usuario loay dentro del proyecto Pretty Good OCR (PG-OCR). Se distribuye como grafo ONNX de ~21,6 MB (INT8) o ~34,4 MB (FP16) y está pensado para ejecutarse íntegramente en CPU con `onnxruntime`, sin PyTorch, CUDA ni GPU. Cubre tanto documentos estructurados modernos como libros de archivo europeos de los siglos XVII a XIX, con un vocabulario de 472 clases que incluye tipografía histórica (`ſ`, `æ/œ`, ligaduras, diacríticos).

El modelo actúa como el componente de reconocimiento de texto del conjunto PG-OCR: se combina con `loay/pg-ocr-shared-v1` para detección de líneas, segmentación de layout, reconstrucción del orden de lectura, extracción de tablas en HTML y fórmulas en LaTeX. Además emite indicadores de calidad de página (`page_flags`) en torno a 7 ms/página para enrutar páginas manuscritas o complejas hacia un VLM. Su interés actual radica en que ofrece OCR multilingüe (11 idiomas declarados y cobertura ampliada a 47 lenguas latinas en DocAtlas-Bench) con un coste de cómputo mínimo, apto para digitalización masiva en infraestructura sin aceleradores.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal de reconocimiento de texto con decodificación CTC (familia no detallada por el autor) |
| Parametros totales | ~18M |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica; anchura dinámica de imagen hasta 2048 px, altura fija H=80 |
| Tipos de cuantizacion | INT8 (`model_int8.onnx`), FP16 (`model_fp16.onnx`) |
| Idiomas soportados | en, fr, de, es, it, pt, nl, pl, tr, vi, la (11 declarados); evaluación adicional sobre 47 lenguas latinas |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (`model_int8.onnx`, `model_fp16.onnx`), más `vocab.json`, `config.json` y léxico `surface_freq.tsv.gz` |

## Arquitectura y entrenamiento

El autor describe un modelo de reconocimiento de texto con decodificación CTC y 472 clases de vocabulario, con altura de entrada fija de 80 px y anchura dinámica hasta 2048 px. El objetivo declarado es un especialista en escritura latina, moderna e histórica, ejecutable en CPU puro mediante `onnxruntime`. No se detallan en la información disponible la arquitectura interna concreta (número de capas, tipo de backbone), el volumen de tokens o imágenes de entrenamiento, la composición del dataset ni si se empleó RLHF o DPO; estos datos deben considerarse no disponibles.

Sí se documentan dos componentes auxiliares relevantes. Por un lado, un léxico opcional de frecuencias de superficie (`surface_freq.tsv.gz`, 1,5 MB) para reescorado con búsqueda por haz CTC en impresión de archivo ruidosa. Por otro, la emisión de `page_flags` (`no_text`, `is_handwritten`, `hard_page_recommend_vlm`) en aproximadamente 7 ms por página, que permite descartar páginas en blanco o derivar manuscritos y páginas muy complejas a un modelo de visión-lenguaje. El reconocimiento se integra con `pg-ocr-shared-v1` (v2.0.0) para layout, orden de lectura, tablas y fórmulas.

## Capacidades

- Reconocimiento de texto impreso en escritura latina moderna e histórica (siglos XVII-XIX).
- Cobertura de 472 clases de caracteres: ligaduras, `ſ`, `æ/œ`, diacríticos, `€` y `№`.
- Soporte multilingüe declarado para 11 idiomas y evaluado en 47 lenguas latinas en DocAtlas-Bench.
- Extracción de tablas en HTML y conservación de estructura (TEDS y TEDS-S reportados).
- Reconstrucción del orden de lectura y segmentación de layout cuando se combina con `pg-ocr-shared-v1`.
- Conversión de fórmulas matemáticas a LaTeX (métrica CDM reportada).
- Señalización de calidad de página (`page_flags`) para enrutado automático a VLM.
- Ejecución en CPU sin PyTorch, CUDA ni GPU, con anchura de página dinámica.
- No se documentan capacidades de generación libre, razonamiento, tool calling, agentes ni audio/visión general más allá del OCR.

## Casos de uso

- Digitalización masiva de archivos históricos: el modelo reconoce tipografía de los siglos XVII-XIX y reporta 3,82% de CER relativo medio en BHL Historical Books con INT8 más léxico, lo que permite procesar lotes grandes en CPU.
- Procesado de libros de la Biodiversity Heritage Library (BHL): el autor reporta 95,9% de recall y 100% de coincidencia de script en el conjunto `strat300`, adecuado para corpus científicos históricos.
- Extracción de tablas en PDFs administrativos: la combinación con `pg-ocr-shared-v1` produce HTML de tabla con 69,14 de TEDS y 80,26 de TEDS-S en OmniDocBench (inglés, 755 páginas).
- Filtrado previo en pipelines de OCR: los `page_flags` en ~7 ms/página permiten descartar páginas sin texto o derivar páginas manuscritas a un VLM antes de invocar el reconocedor completo.
- Digitalización de PDFs neerlandeses con diacríticos y símbolo del euro: el autor reporta B3W 0,062-0,066 y SK 0,101-0,109 con preservación del 100% de diacríticos y del `€` en el conjunto `cast42`.
- OCR de bajo coste en entornos sin GPU: al no depender de CUDA ni de PyTorch, puede integrarse en contenedores pequeños para servidores de archivo o dispositivos de borde.
- Mejora de OCR ruidoso mediante léxico: el archivo `surface_freq.tsv.gz` permite reescorado por búsqueda por haz CTC para reducir errores en impresión degradada.

## Benchmarks y rendimiento

Resultados declarados por el autor en la model card (no verificados de forma independiente).

**OmniDocBench (inglés, 755 páginas, split `v1.6_full_en`) — Document Parsing**

| Métrica | Valor |
|---|---|
| Overall (EN) | 79,15 |
| Text Edit Distance | 0,08 |
| Formula CDM | 76,3 |
| Table TEDS | 69,14 |
| Table TEDS-S | 80,26 |
| Reading Order Edit | 0,1662 |

**DocAtlas-Bench (47 lenguas latinas, split `test_latin`) — Multilingual Document Parsing**

| Métrica | Valor |
|---|---|
| Overall (47 lenguas latinas) | 56,1 |
| Text Edit Distance | 0,116 |
| Reading Order Edit | 0,048 |
| Table TEDS | 23,76 |

**Latin Multi-Domain (`n=179p`), comparativa en CPU**

| Modelo / motor | CER rel. mediana ↓ | CER rel. micro/media ↓ | CER estricto ↓ | TEDS |
|---|---:|---:|---:|---|
| PG-OCR Latin v1 (INT8 + léxico, CPU) | 9,98% | 15,42% | 19,12% | 73,9% media / 85,5% mediana (97,7% rec.) |
| Indra OCR 1.3.1 (OpenRAIL-M, CPU) | 6,51% | 16,29% | 19,95% | 71,3% media / 80,1% mediana (0,45 s med.) |
| Myna OCR 1.1.1 (Apache-2.0, CPU) | 13,26% | 18,57% | 21,97% | 70,2% media / 84,8% mediana (0,76 s med.) |
| OCRia-nano-1.5.2 (CPU) | 13,87% | 18,62% | 22,11% | 66,7% |
| Tesseract 5.5.0 (CPU) | 20,82% | 22,08% | 25,94% | 0,0% |
| kraken-ppocrv6-medium (CPU) | 36,41% | 33,01% | no disponible | 94,7 s/página CPU |
| PaddleOCR PP-OCRv5 (ONNX CPU) | 29,55% | 46,13% | 49,26% | 0,0% |

**Otros conjuntos declarados**

| Benchmark | CER rel. mediana ↓ | CER rel. medio ↓ | Otros datos |
|---|---:|---:|---|
| BHL Historical Books (`strat300`) | 1,86% | 3,82% | 7,74% dipl., 95,9% rec., 100% script match |
| Dutch PDFs (`cast42`, raster/nativo) | no disponible | B3W 0,066 / 0,062; SK 0,101 / 0,109 | 100% diacríticos, `€` preservado |

El autor menciona además una sección comparativa frente a VLMs de 0,3B-9,6B en GPU, pero los datos concretos de esa comparación no aparecen en la información proporcionada.

## Requisitos de hardware

- No requiere GPU: ejecución en CPU con `onnxruntime`.
- Huella de pesos: 21,59 MB (INT8, recomendado por defecto) o 34,35 MB (FP16); el repositorio completo ocupa 0,1 GB.
- Consumo de memoria RAM para inferencia: no disponible de forma explícita; debe estimarse a partir del tamaño del grafo más los búferes de imagen (altura 80 px, anchura hasta 2048 px).
- GPU recomendadas: no aplica; el autor no publica requisitos de GPU.
- Cabe en cualquier equipo de consumo con CPU x86/ARM por el tamaño del grafo, aunque no hay cifras de latencia publicadas por núcleo.
- Opciones de despliegue: `onnxruntime` (biblioteca declarada como `onnxruntime`), con el runtime compartido `loay/pg-ocr-shared-v1` para layout y lectura de página.
- Latencia declarada: ~7 ms/página para la emisión de `page_flags`; el autor menciona cifras de otros sistemas en la comparativa (Indra OCR 0,45 s mediana, Myna OCR 0,76 s mediana, kraken 94,7 s/página CPU), pero no publica la latencia completa de PG-OCR Latin v1 en esta información.
- Throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto / entrada | CER rel. mediana (Latin Multi-Domain) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| PG-OCR Latin v1 | ~18M | Anchura dinámica hasta 2048 px, H=80 | 9,98% | Apache-2.0 | Hugging Face, ONNX |
| Indra OCR 1.3.1 | no disponible | no disponible | 6,51% | OpenRAIL-M | Hugging Face (`datalab-to/indra-ocr`) |
| Myna OCR 1.1.1 | no disponible | no disponible | 13,26% | Apache-2.0 | Hugging Face (`greasebird/myna-ocr`) |
| Tesseract 5.5.0 | no disponible | no disponible | 20,82% | no disponible en esta ficha | distribución estándar |
| PaddleOCR PP-OCRv5 (ONNX) | no disponible | no disponible | 29,55% | no disponible en esta ficha | distribución estándar |

En la comparativa declarada por el autor, PG-OCR Latin v1 supera a Indra, Myna, Tesseract y PaddleOCR en CER medio y en TEDS, aunque Indra obtiene mejor CER mediano. La diferencia de licencia es relevante: Indra usa OpenRAIL-M con restricciones de uso, mientras que PG-OCR y Myna son Apache-2.0.

## Limitaciones y advertencias

- Todos los benchmarks de la model card están marcados como no verificados (`verified: false`): conviene reproducirlos antes de tomar decisiones de producción.
- El alcance es exclusivamente escritura latina; no cubre alfabetos cirílico, árabe, CJK ni otros no latinos.
- El rendimiento en conjuntos multilingües baja notablemente frente al caso inglés: Overall 56,1 y Table TEDS 23,76 en DocAtlas-Bench frente a 79,15 y 69,14 en OmniDocBench.
- TEDS de tabla alto pero no perfecto: 69,14 en OmniDocBench y 23,76 en DocAtlas; no es apto para tablas críticas sin validación.
- El orden de lectura tiene un error de edición de 0,1662 en OmniDocBench, lo que exige revisión en documentos con columnas o layout complejo.
- Las páginas manuscritas y de alta complejidad se señalan mediante `page_flags` y se recomienda derivarlas a un VLM; el modelo por sí solo no las resuelve.
- El léxico de reescorado es opcional y los resultados publicados los incluyen; sin él el CER será peor.
- Riesgo de alucinación bajo en sentido generativo (es un reconocedor CTC, no un modelo de lenguaje), pero puede producir sustituciones de caracteres en impresión degradada.
- No se documentan sesgos específicos; como modelo entrenado sobre corpus históricos y modernos, puede heredar sesgos tipográficos o lingüísticos de esos datasets.
- Licencia Apache-2.0 permite uso comercial sin restricción de campos de uso, pero conviene revisar las licencias de los datasets de entrenamiento, que no se detallan.
- El modelo depende de `loay/pg-ocr-shared-v1` para layout, orden de lectura y tablas; desplegarlo solo ofrece reconocimiento de línea, no parseo de página completo.

## Enlaces

- Hugging Face: https://huggingface.co/loay/pg-ocr-latin-v1
- Runtime compartido: https://huggingface.co/loay/pg-ocr-shared-v1
- Modelo multilingüe: https://huggingface.co/loay/pg-ocr-multilingual-v1
- Colección PG-OCR v1: https://huggingface.co/collections/loay/pretty-good-ocr-pg-ocr-v1
- Perfil del autor: https://huggingface.co/loay
- Dataset OmniDocBench: https://huggingface.co/datasets/opendatalab/OmniDocBench
- Dataset DocAtlas-Bench: https://huggingface.co/datasets/ahmedheakl/DocAtlas-Bench
- Indra OCR: https://huggingface.co/datalab-to/indra-ocr
- Myna OCR: https://huggingface.co/greasebird/myna-ocr
