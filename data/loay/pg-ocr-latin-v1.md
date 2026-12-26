# loay/pg-ocr-latin-v1

## Resumen
PG-OCR Latin v1 es un modelo especializado de reconocimiento óptico de caracteres (OCR) para escritura latina, modernas y documentación histórica europea, desarrollado por loay como parte de la familia PG-OCR (Pretty Good OCR). Se distribuye en formato ONNX y está diseñado para ejecutarse íntegramente en CPU con onnxruntime, sin necesidad de PyTorch, CUDA ni GPU, lo que reduce los requisitos de despliegue a un fichero de 21,59 MB en cuantización INT8.

El modelo está pensado para digitalización y archivado de documentos, cubriendo desde páginas estructuradas contemporáneas (tablas, layout, orden de lectura) hasta libros impresos de los siglos XVII–XIX con tipografía antigua, ligaduras y diacríticos. Cubre 472 clases de caracteres en once idiomas: inglés, francés, alemán, español, italiano, portugués, neerlandés, polaco, turco, vietnamita y latín.

Su relevancia radica en ofrecer una alternativa ligera y con licencia Apache-2.0 frente a grandes modelos visión-lenguaje en GPU (de 0,3B a 9,6B parámetros), manteniendo un CER competitivo en OCR histórico y moderno con un consumo de recursos mínimo y cero bucles de repetición según los datos publicados por su autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal con decodificación CTC (OCR de línea/página), exportada a ONNX; arquitectura interna concreta no disponible |
| Parametros totales | ~18M |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo de imagen a texto); anchura de entrada dinámica hasta 2048 px con H=80 |
| Tipos de cuantizacion | INT8 (recomendado, 21,59 MB) y FP16 (34,35 MB) |
| Idiomas soportados | en, fr, de, es, it, pt, nl, pl, tr, vi, la (472 clases de caracteres) |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (onnxruntime), vocab.json, config.json, lexicon surface_freq.tsv.gz |

## Arquitectura y entrenamiento
El modelo emplea una arquitectura de reconocimiento de texto basada en CTC con salida de 472 clases de caracteres, pensada para inferencia pura en ONNX Runtime. La configuracion admite anchura dinámica de entrada de hasta 2048 px con altura fija de 80 px. No se publica en la información disponible el detalle de capas (backbone convolucional o transformer ligero), ni el número de tokens de entrenamiento, composición del dataset o técnicas de ajuste como RLHF o DPO.

La innovación destacada por el autor es su integración con el runtime compartido `pg-ocr-shared-v1`, que aporta detección de líneas, segmentación de layout, reconstrucción del orden de lectura, extracción de tablas a HTML y fórmulas matemáticas en LaTeX. Además, incorpora un router CPU a VLM basado en `page_flags` (`no_text`, `is_handwritten`, `hard_page_recommend_vlm`) que emite señales por página en ~7 ms, permitiendo descartar páginas en blanco o derivar páginas manuscritas o muy complejas a un modelo visión-lenguaje. Dispone de un léxico opcional `surface_freq.tsv.gz` de 1,5 MB para rescoring con beam search CTC en impresión histórica ruidosa.

## Capacidades
- Reconocimiento OCR de texto impreso moderno en scripts latinos (inglés, francés, alemán, neerlandés, español, italiano, portugués, polaco, turco, vietnamita, latín).
- Lectura de tipografía histórica europea temprana: `ſ`, ligaduras `æ/œ`, diacríticos acentuados, símbolos como `€` y `№`.
- OCR de página completa cuando se combina con `pg-ocr-shared-v1`: detección de líneas, segmentación de layout y orden de lectura.
- Extracción de tablas a HTML con métricas TEDS reportadas.
- Reconocimiento de fórmulas matemáticas a LaTeX (mediante el runtime compartido).
- Generación de flags de calidad por página (`no_text`, `is_handwritten`, `hard_page_recommend_vlm`) en ~7 ms por página.
- Inferencia pura en CPU mediante onnxruntime, sin dependencia de PyTorch, CUDA ni frameworks de deep learning pesados.
- Rescoring opcional con léxico de frecuencias mediante CTC beam search.
- No dispone de tool calling, agentes, razonamiento multi-paso ni generación de texto libre; es un modelo especializado de OCR/imagen a texto.

## Casos de uso
- Digitalización de libros históricos de los siglos XVII–XIX: el modelo está entrenado para tipografía antigua, ligaduras y diacríticos, con CER de 1,86% mediano en el slice `strat300` de BHL, lo que lo hace adecuado para proyectos de archivado masivo en bibliotecas digitales.
- Procesamiento de PDFs europeos con preservación de diacríticos y símbolos: reporta B3W de 0,066/0,062 y SK de 0,101/0,109 en el corpus `cast42` de PDFs neerlandeses, con 100% de diacríticos y `€` preservado.
- Extracción de tablas de documentos administrativos: a través del runtime `pg-ocr-shared-v1` obtiene 73,9% TEDS medio y 85,5% TEDS mediano en el benchmark Latin Multi-Domain (n=179 páginas).
- Automatización de pipelines de OCR en CPU sin GPU: al ejecutarse completamente con onnxruntime en un fichero de 21,59 MB, puede desplegarse en contenedores o dispositivos sin aceleración, reduciendo costes frente a soluciones basadas en VLM.
- Enrutamiento previo en pipelines multi-modelo: los `page_flags` emitidos en ~7 ms por página permiten filtrar páginas en blanco, detectar manuscritos y derivar páginas difíciles a un VLM, evitando coste innecesario en GPU.
- Digitalización de documentos multilingües europeos: cubre once idiomas latinos, lo que permite procesar colecciones mixtas (por ejemplo, libros latinos con fragmentos en alemán y francés) con un único modelo.
- OCR sobre impresión ruidosa: el rescoring con el léxico de frecuencias (`surface_freq.tsv.gz`) mejora la precisión en impresiones históricas degradadas mediante CTC beam search.

## Benchmarks y rendimiento

Resultados del benchmark Latin Multi-Domain (n=179 páginas, CPU):

| Benchmark | Modelo / Motor | CER mediano rel. ↓ | CER micro/medio rel. ↓ | CER estricto ↓ | TEDS / velocidad |
|---|---|---:|---:|---:|---|
| Latin Multi-Domain (n=179p) | PG-OCR Latin v1 (INT8 + léxico, CPU) | 9,98% | 15,42% | 19,12% | 73,9% medio / 85,5% mediano TEDS (97,7% rec.) |
| Latin Multi-Domain (n=179p) | OCRia-nano-1.5.2 (CPU) | 13,87% | 18,62% | 22,11% | 66,7% TEDS |
| Latin Multi-Domain (n=179p) | Tesseract-5.5.0 (CPU) | 20,82% | 22,08% | 25,94% | 0,0% TEDS |
| Latin Multi-Domain (n=179p) | kraken-ppocrv6-medium (CPU) | 36,41% | 33,01% | — | 94,7 s/página CPU |
| Latin Multi-Domain (n=179p) | PaddleOCR PP-OCRv5 (ONNX CPU) | 29,55% | 46,13% | 49,26% | 0,0% TEDS |

Resultados en libros históricos BHL (`strat300`, 300 páginas estratificadas, 50 por volumen en EN, DE, FR, LA y mixto RU+LA):

| Modelo | Tipo y hardware | Params / tamaño | CER (total) ↓ | CER diplomático ↓ | Recall ↑ |
|---|---|---:|---:|---:|---:|
| Chandra-OCR-2 | VLM GPU | 5,30B | 0,0213 | 0,0930 | 98,1% |
| PaddleOCR-VL-1.8 | VLM GPU | 0,96B | 0,0236 | 0,1205 | 97,4% |
| LightOnOCR-3-4B | VLM GPU | 4,54B | 0,0307 | 0,0546 | 97,1% |
| kraken PP-OCRv6 | CPU | 15,9M | 0,0338 | 0,0405 | 97,6% |
| PG-OCR Multilingual v1 (`strat300`) | ONNX CPU | ~47M (51,5 MB) | 0,0360 | 0,0750 | 95,8% |
| olmOCR-2 | VLM GPU | 8,29B | 0,0370 | 0,0576 | 95,7% |
| PG-OCR Latin v1 (`strat300`) | ONNX CPU | ~18M (21,6 MB) | 0,0382 | 0,0774 | 95,9% |
| LightOnOCR-3-0.8B | VLM GPU | 0,85B | 0,0437 | 0,0896 | 96,6% |
| LiteParse + OCRia-nano-1 | CPU | 8,2M | 0,0462 | 0,0765 | 93,4% |
| GLM-OCR | VLM GPU | 1,33B | 0,0527 | 0,0669 | 96,7% |
| LightOnOCR-2 | VLM GPU | 1,01B | 0,0556 | 0,0864 | 96,9% |
| Nemotron-3.5-Parse | VLM GPU | 0,63B | 0,0584 | 0,0962 | 92,0% |
| Tesseract 5 | CPU | — | 0,0642 | 0,0788 | 92,1% |

Dutch PDFs (`cast42`, Raster / Native): PG-OCR Latin v1 INT8 + léxico obtiene B3W 0,066/0,062, SK 0,101/0,109, 100% diacríticos y `€` preservado.

## Requisitos de hardware
- Inferencia pura en CPU con onnxruntime; no requiere GPU ni CUDA.
- Tamaño de modelo: 21,59 MB (INT8, recomendado) o 34,35 MB (FP16); adicionalmente 1,5 MB de léxico opcional.
- VRAM estimada: 0 GB, al ejecutarse en CPU (el consumo de memoria depende del tamaño de imagen de entrada; no se publica cifra exacta).
- GPU recomendadas: no aplica; el modelo está orientado exclusivamente a CPU.
- Cabe en cualquier CPU de consumo apta para onnxruntime; no se publican requisitos mínimos de CPU específicos.
- Opciones de despliegue: onnxruntime (único runtime soportado explícitamente en la información disponible). No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia: emisión de `page_flags` en ~7 ms por página. El bundle completo con detección de líneas, layout y tablas se ejecuta en CPU; no se proporciona una cifra de throughput global por página más allá del dato de kraken-ppocrv6-medium (94,7 s/página).

## Comparativa con modelos similares

| Modelo | Tipo y hardware | Params / tamaño | CER (BHL strat300) ↓ | Licencia | Disponibilidad |
|---|---|---:|---:|---|---|
| PG-OCR Latin v1 | ONNX CPU | ~18M (21,6 MB) | 0,0382 | Apache-2.0 | Hugging Face (loay/pg-ocr-latin-v1) |
| PG-OCR Multilingual v1 | ONNX CPU | ~47M (51,5 MB) | 0,0360 | No disponible en la información | Hugging Face (loay/pg-ocr-multilingual-v1) |
| kraken PP-OCRv6 | CPU | 15,9M | 0,0338 | No disponible | No disponible |
| Tesseract 5 | CPU | No disponible | 0,0642 | Apache-2.0 (histórica) | No disponible en la información |
| LiteParse + OCRia-nano-1 | CPU | 8,2M | 0,0462 | No disponible | No disponible |
| PaddleOCR-VL-1.8 | VLM GPU | 0,96B | 0,0236 | No disponible | No disponible |
| LightOnOCR-3-0.8B | VLM GPU | 0,85B | 0,0437 | No disponible | No disponible |
| olmOCR-2 | VLM GPU | 8,29B | 0,0370 | No disponible | No disponible |

Los datos de licencia y disponibilidad de los modelos de comparación no aparecen en la información proporcionada y se marcan como no disponibles.

## Limitaciones y advertencias
- Modelo especializado exclusivamente en OCR/ imagen a texto con script latino; no cubre escrituras no latinas (cirílico, árabe, CJK, devanagari) salvo la mención de mezcla RU+LA en el benchmark BHL, donde el modelo se evalúa sobre páginas mixtas.
- Al ser un modelo CTC de ~18M de parámetros, su precisión en páginas manuscritas o de muy alta complejidad es limitada; el autor recomienda derivar esas páginas a un VLM mediante `hard_page_recommend_vlm` e `is_handwritten`.
- El CER diplomático de 0,0774 en BHL es peor que el de modelos VLM grandes como LightOnOCR-3-4B (0,0546), olmOCR-2 (0,0576) o PaddleOCR-VL-1.8 (0,1205 superado, pero por debajo de los dos primeros) y kraken PP-OCRv6 (0,0405); en escenarios de transcripción diplomática muy precisa puede ser preferible un modelo mayor.
- Riesgo de errores en tipografía muy degradada, manchas, dobleces o impresión de baja calidad; el rescoring con léxico mitiga parcialmente estos errores pero no los elimina.
- La salida CTC no genera texto libre ni razonamiento; no debe usarse para tareas generativas ni de comprensión semántica.
- Licencia Apache-2.0: uso comercial permitido, pero se recomienda verificar el texto completo de la licencia y los términos de los componentes auxiliares como el léxico `surface_freq.tsv.gz`.
- No se dispone de datos publicados sobre sesgos lingüísticos concretos del modelo, pero al entrenarse sobre corpora históricos europeos puede reflejar sesgos de esos materiales.
- El tamaño de repo (0,1 GB) incluye los ficheros de modelo, vocabulario, configuración y léxico; el despliegue completo en producción debe contabilizar también el runtime `pg-ocr-shared-v1` para layout y tablas.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/loay/pg-ocr-latin-v1
- Perfil del autor: https://huggingface.co/loay
- Runtime compartido PG-OCR: https://huggingface.co/loay/pg-ocr-shared-v1
- Modelo multilingüe PG-OCR: https://huggingface.co/loay/pg-ocr-multilingual-v1
- Colección completa OCR de loay: https://huggingface.co/collections/loay/open-vision-layout-and-ocr-models-by-loay
- Repositorio, paper, blog o demo adicionales: no disponibles en la información proporcionada.
