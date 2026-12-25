# kall-me-dy/khmer-ocr-models

## Resumen
Repositorio publicado por kall-me-dy que agrupa seis modelos de reconocimiento de texto manuscrito jemer (khmer) a nivel de linea, entrenados y evaluados bajo un mismo pipeline de datos, divisiones, preprocesado, entrenador y metrica. Incluye cinco modelos CTC (CNN-BiLSTM, ResNet-18 CRNN, WaveNet-SVTR, SVTR-T y CRNN) y un TrOCR fine-tuneado, con entre 4,0M y 334M de parametros y ventanas de entrada horizontales de hasta 1464 px.

La propuesta es practica: ofrecer varias alternativas de reconocimiento de linea manuscrita en jemer (idioma con alfabeto complejo de clusters) con metricas comparables directamente entre si. El mejor modelo, CNN-BiLSTM (7,2M de parametros), alcanza un CER del 13,53% sobre 879 lineas de test y del 11,43% en el subconjunto CADT gold (217 lineas, dividido por escritor), mientras que TrOCR logra la mayor tasa de coincidencia exacta (45,05%).

Es relevante para desarrolladores que necesiten OCR de jemer manuscrito en produccion con licencia MIT, modelos ligeros (los CTC de 4-9M pueden ejecutarse en CPU) y un pipeline reproducible. El repositorio pesa 1,7 GB y los pesos se publican en fp32 en formato safetensors.

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | Seis modelos: CNN-BiLSTM, ResNet-18 CRNN, WaveNet-SVTR, SVTR-T, CRNN (todos CTC) y TrOCR (encoder-decoder) |
| Parametros totales | CNN-BiLSTM: 7,2M; ResNet-18 CRNN: 4,0M; WaveNet-SVTR: 4,6M; SVTR-T: 4,7M; CRNN: 9,1M; TrOCR: 334M |
| Parametros activos | No disponible (no son modelos MoE) |
| Longitud de contexto | No disponible (entrada en imagen: 64x1464, 48x1100, 32x1100 o 384x384 px segun modelo) |
| Tipos de cuantizacion | No disponible (pesos publicados en fp32; no se documentan cuantizaciones precomputadas) |
| Idiomas soportados | Jemer (km) |
| Licencia | MIT |
| Formato de pesos | safetensors (fp32), config.yaml, vocab.json y meta.json por carpeta de modelo |

## Arquitectura y entrenamiento
Cada carpeta contiene un modelo distinto entrenado con el mismo pipeline. Los cinco modelos CTC usan reconocimiento secuencia-a-secuencia con decodificacion voraz y un vocabulario de 1.871 clases a nivel de grafema (cluster de caracteres jemer); TrOCR emplea su propio tokenizador y genera subpalabras una a una. Todos reciben como entrada una unica linea de texto recortada; el reconocimiento de paginas completas requiere un detector de texto previo.

Los datos de entrenamiento provienen de SoyVitou/khmer-handwritten-dataset-4.2k (MIT), Thareah/khmer-handwriting (MIT), LaySopanha/Khmer-Handwritten-Dataset (CC BY 4.0) y el conjunto gold del curso de vision por computador de CADT (uso solo en el curso, no redistribuido). Cada modelo conserva el tamano de entrada y los hiperparametros de su autor y se entreno una unica vez (semilla 42), de modo que las diferencias pequenas entre modelos no son fiables. El presupuesto de entrenamiento es de 500 epocas; tres ejecuciones CTC (SVTR-T, WaveNet-SVTR y CNN-BiLSTM) se puntuaron antes de agotarlo, en su mejor checkpoint hasta ese momento. No se documentan tecnicas de RLHF ni DPO.

## Capacidades
- Reconocimiento de texto manuscrito jemer a nivel de linea (image-to-text).
- Reconocimiento de texto impreso, en la medida en que los datos de entrenamiento lo cubran (no se detalla).
- Decodificacion CTC voraz en los cinco modelos no generativos; generacion token a token en TrOCR.
- Manejo de vocabulario de grafemas jemer de 1.871 clases (TrOCR usa tokenizador propio).
- Evaluacion por CER sobre grafemas y coincidencia exacta de linea.
- No soporta tool calling, function calling, agentes, vision general, audio ni razonamiento multi-paso; no se documentan capacidades multilingues distintas del jemer.

## Casos de uso
- Digitalizacion de archivos manuscritos jemeres: recortar lineas con un detector previo y pasar cada linea por CNN-BiLSTM (CER 11,43% en CADT gold) para transcripcion asistida con revision humana.
- Procesamiento de formularios y documentos historicos: los modelos CTC de 4-9M caben en CPU y permiten procesar lotes grandes sin GPU, sacrificando algo de precision (CRNN: CER 19,52%).
- OCR en el borde o en dispositivos con recursos limitados: CRNN (9,1M) y ResNet-18 CRNN (4,0M) con entradas de 32x1100 y 64x1464 px son adecuados para aplicaciones moviles o embebido.
- Lineas dificiles con escritura densa: TrOCR (334M) obtiene la mayor coincidencia exacta (45,05%) y puede usarse como modelo de alta precision cuando el presupuesto de computo lo permite.
- Validacion de calidad y comparacion de motores OCR: el repositorio ofrece seis modelos evaluados con la misma metrica y divisiones, util para elegir arquitectura con datos propios.
- Investigacion en OCR de alfabetos no latinos: el codigo y las configuraciones en github.com/Phal-Sovandy/khmer-ocr sirven de base reproducible para experimentos con CTC y modelos transformer.
- Demo de reconocimiento de lineas: el script `demo/app.py` permite probar todos los modelos con `OCR_HF_REPO=kall-me-dy/khmer-ocr-models`.

## Benchmarks y rendimiento
| Modelo | Parametros | Entrada (H x W) | Test CER | Coincidencia exacta | CADT gold CER |
|---|---|---|---|---|---|
| CNN-BiLSTM | 7,2M | 64 x 1464 | 13,53% | 43,91% | 11,43% |
| ResNet-18 CRNN | 4,0M | 64 x 1464 | 15,91% | 41,98% | 15,61% |
| WaveNet-SVTR | 4,6M | 48 x 1100 | 16,60% | 38,79% | 16,60% |
| SVTR-T | 4,7M | 48 x 1100 | 17,47% | 35,95% | 17,62% |
| TrOCR (fine-tuned) | 334M | 384 x 384 | 18,40% | 45,05% | 18,17% |
| CRNN | 9,1M | 32 x 1100 | 19,52% | 34,47% | 22,23% |

CER medida sobre grafemas jemer en 879 lineas de test de cuatro fuentes; el subconjunto CADT gold (217 lineas) esta dividido por escritor y mide escritura no vista. No hay comparacion con modelos externos en la informacion disponible.

## Requisitos de hardware
- VRAM estimada: los modelos CTC de 4-9M en fp32 ocupan del orden de decenas de MB y pueden ejecutarse en CPU; TrOCR (334M) en fp32 requiere aproximadamente 1,3 GB de pesos, por lo que cabe en cualquier GPU consumer.
- GPU recomendadas: no se especifican; por tamano, cualquier GPU consumer reciente (por ejemplo, RTX 3060/4090) es suficiente, y para el procesamiento por lotes de TrOCR se recomienda al menos 8 GB de VRAM.
- Cabe en GPU consumer: si, todos los modelos.
- Opciones de despliegue: la model card documenta el codigo de inferencia en PyTorch con safetensors y huggingface_hub; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares
| Aspecto | CNN-BiLSTM (este repo) | TrOCR fine-tuned (este repo) | CRNN (este repo) |
|---|---|---|---|
| Parametros | 7,2M | 334M | 9,1M |
| Tamano de entrada | 64 x 1464 | 384 x 384 | 32 x 1100 |
| Test CER | 13,53% | 18,40% | 19,52% |
| Coincidencia exacta | 43,91% | 45,05% | 34,47% |
| Licencia | MIT | MIT | MIT |
| Disponibilidad | safetensors fp32 en HF | safetensors fp32 en HF | safetensors fp32 en HF |

No se dispone de comparativas con modelos externos de OCR jemer en la informacion proporcionada.

## Limitaciones y advertencias
- Cada modelo mantiene el tamano de entrada y los hiperparametros de su autor; entrenados una sola vez (semilla 42), las diferencias pequenas entre modelos no son fiables.
- Las lineas largas tipo ensayo (conjunto Thareah) son el caso mas dificil para todos los modelos, con CER de entre 23% y 31%.
- Los modelos CTC no pueden producir grafemas no vistos durante el entrenamiento.
- Entrada limitada a una linea recortada; las paginas completas necesitan un detector de texto previo.
- Tres ejecuciones CTC se puntuaron antes de finalizar su presupuesto de 500 epocas, por lo que sus metricas corresponden a checkpoints intermedios.
- El conjunto gold de CADT es de uso solo en el curso y no se redistribuye; su uso en produccion puede requerir verificacion de derechos.
- No se documentan sesgos concretos ni tasas de alucinacion; en OCR, el riesgo principal es el error de transcripcion. Se recomienda revision humana en flujos criticos.
- Uso comercial permitido por la licencia MIT del repositorio, pero los datos de terceros tienen licencias propias (MIT y CC BY 4.0) que conviene comprobar.

## Enlaces
- [Hugging Face: kall-me-dy/khmer-ocr-models](https://huggingface.co/kall-me-dy/khmer-ocr-models)
- [GitHub: khmer-ocr (codigo, configuraciones y reporte)](https://github.com/Phal-Sovandy/khmer-ocr)
- Dataset SoyVitou/khmer-handwritten-dataset-4.2k (MIT): no disponible enlace directo en la informacion.
- Dataset Thareah/khmer-handwriting (MIT): no disponible enlace directo en la informacion.
- Dataset LaySopanha/Khmer-Handwritten-Dataset (CC BY 4.0): no disponible enlace directo en la informacion.
