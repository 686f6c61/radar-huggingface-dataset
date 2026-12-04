# datpq91/vietocr-bctc-v1.0.3_2

## Resumen

vietocr-bctc-v1.0.3_2 es un modelo de reconocimiento optico de caracteres (OCR) especializado en lineas de texto recortadas de informes financieros en vietnamita. Lo desarrolla el usuario datpq91 y se publica bajo licencia Apache 2.0. El modelo no procesa paginas completas ni reconstruye estructuras de tabla: su entrada es una imagen de una linea de texto ya segmentada, y su salida es la transcripcion de esa linea. Esta restriccion de alcance es deliberada y conviene tenerla presente al integrarlo en cualquier pipeline.

El modelo parte de VietOCR, una arquitectura encoder-decoder habitual para OCR de vietnamita, y se ha afinado sobre el dataset datpq91/bctc-ocr-v1.0.3_2, compuesto por recortes de lineas procedentes de informes financieros. Segun la model card, el entrenamiento se interrumpio tras 3 de 10 epocas (paso de optimizador 3189) y los pesos liberados son los seleccionados por validacion entre los checkpoints alcanzados, sin seleccion basada en test.

Su relevancia practica esta en el salto de calidad reportado frente al modelo base en el dominio financiero vietnamita: la exactitud exacta pasa del 73,47% al 93,55% y el CER baja del 19,27% al 0,90% sobre el conjunto de test "current". Es un modelo pequeno (repositorio de 0,2 GB) y de uso directo en CPU o GPU consumer, lo que lo hace adecuado para tareas de extraccion de texto acotadas y no para OCR generalista multilingue.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VietOCR (encoder-decoder para OCR de lineas, segun el codigo empaquetado en el repo) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible; el modelo opera sobre una unica imagen de linea recortada |
| Tipos de cuantizacion | no disponible (pesos en model.pth, formato PyTorch) |
| Idiomas soportados | vietnamita (vi) |
| Licencia | Apache 2.0 |
| Formato de pesos | PyTorch (model.pth) con codigo Python empaquetado (carpeta code/) |

## Arquitectura y entrenamiento

El modelo se construye sobre VietOCR, un sistema de OCR para vietnamita que sigue el esquema encoder-decoder tipico de los reconocedores de texto: un extractor de caracteristicas visuales sobre la imagen de la linea y un decodificador que genera la secuencia de caracteres. La model card no detalla la variante concreta del backbone ni el numero de parametros; el repositorio incluye el codigo necesario (model.py con la clase Recognizer) y los ficheros de preprocesado y vocabulario, que forman parte del modelo y deben conservarse junto a los pesos.

El entrenamiento se realizo por fine-tuning sobre el dataset datpq91/bctc-ocr-v1.0.3_2, con un fingerprint documentado, y se interrumpio tras 3 de 10 epocas en el paso de optimizador 3189. Los pesos publicados se eligieron por validacion entre los checkpoints alcanzados, sin seleccion sobre test. El checkpoint tiene un SHA-256 publicado. No se documentan en la informacion disponible el volumen de tokens, la composicion exacta del dataset ni el uso de RLHF o DPO, algo esperable en un modelo OCR. Como innovacion practica, el paquete incluye un decodificador propio pensado para lineas largas, ya que los limites por defecto del Predictor original de VietOCR pueden ser mas cortos.

## Capacidades

- Reconocimiento de texto en imagenes de lineas recortadas de documentos financieros en vietnamita.
- Transcripcion de caracteres con diacriticos vietnamitas, incluyendo la normalizacion de similitud de edicion reportada en la evaluacion.
- Manejo de lineas largas mediante el decodificador empaquetado, con limites de generacion propios.
- Inferencia en CPU o GPU (parametro device del Recognizer).
- Reutilizacion de model.pth como inicializacion para otros fine-tunes (sin estado de optimizador).
- No soporta vision general, tool calling, agentes, audio ni razonamiento multi-paso; su alcance es exclusivamente OCR de lineas.

## Casos de uso

- Digitalizacion de extractos financieros vietnamitas: tras segmentar las lineas de cada pagina con un detector de layout, el modelo transcribe cada recorte y se reconstruye el texto por orden de lectura; su CER de 0,90% en el dominio lo hace adecuado para este flujo.
- Extraccion de importes y conceptos en contabilidad: los recortes de las columnas de concepto e importe se pasan al modelo y la salida se valida con expresiones regulares y comprobaciones de suma antes de volcar a un ERP.
- Procesamiento por lotes en CPU: al ser un modelo pequeno (repo de 0,2 GB) y ejecutable en CPU, permite procesar grandes volumenes de recortes en servidores sin GPU, priorizando coste frente a latencia.
- Preprocesado para pipelines de NLP: la transcripcion de lineas alimenta etapas posteriores de extraccion de entidades o clasificacion de documentos, donde el OCR actua como primer eslabon.
- Correccion de OCR existente: dado un documento ya digitalizado con errores, se reejecuta el modelo sobre los recortes problematicos y se comparan las salidas para detectar discrepancias.
- Fine-tuning adicional en dominios cercanos: model.pth sirve como inicializacion para afinar sobre otros tipos de documentos vietnamitas, siempre que se mantengan el vocabulario y el preprocesado empaquetados.
- Auditoria de calidad documental: la similitud de edicion normalizada (99,00% en test current) permite usar el modelo como referencia para medir la calidad de otros motores OCR en el mismo corpus.

## Benchmarks y rendimiento

Resultados publicados en la model card (exactitud exacta, CER y similitud de edicion normalizada):

| Pesos | Test | Exactitud exacta | CER | Similitud normalizada |
|---|---|---:|---:|---:|
| baseline | current | 73,4694% | 19,2701% | 92,3271% |
| baseline | reference_v1 | 81,1847% | 14,4462% | 93,7647% |
| finetuned | current | 93,5453% | 0,8957% | 99,0045% |
| finetuned | reference_v1 | 92,5087% | 1,0391% | 97,9528% |

Advertencia del autor: los conjuntos de test proceden de divisiones de pagina dentro de cuatro PDFs revisados, no de una empresa no vista, y las etiquetas se auditaron visualmente a partir de analisis de errores previos; el test no es un benchmark externo intacto. No hay resultados de MMLU, HumanEval ni GSM8K, que no aplican a un modelo OCR.

## Requisitos de hardware

- VRAM estimada: no disponible con precision; el repositorio ocupa 0,2 GB y el modelo es pequeno, por lo que la inferencia cabe holgadamente en cualquier GPU consumer (por ejemplo, RTX 3060 o superior) y en CPU.
- GPU recomendadas: cualquier GPU con CUDA compatible con PyTorch; para volumen alto, A100 o H100 no son necesarias, pero pueden aumentar el throughput por lotes.
- Cabe en GPU consumer: si, practicamente en todas las de gama media y alta.
- Despliegue: el paquete esta pensado para usarse con el codigo empaquetado (clase Recognizer) y la version fijada de VietOCR (commit ebd1a86d1d26ca65306e97b72779563e76e00dd8). No se documenta soporte para vLLM, llama.cpp, Ollama o TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Tipo | Idiomas | Licencia | Contexto/entrada | Rendimiento reportado |
|---|---|---|---|---|---|
| vietocr-bctc-v1.0.3_2 | OCR de lineas (VietOCR afinado) | vi | Apache 2.0 | imagen de linea recortada | CER 0,90% en test current |
| VietOCR base (upstream pbcquoc) | OCR de lineas | vi | segun repositorio upstream (no detallada aqui) | imagen de linea recortada | CER 19,27% en test current (baseline de esta ficha) |
| Tesseract (vie) | OCR clasico | multilingue, incluye vi | Apache 2.0 | pagina o region | no disponible en esta informacion |
| PaddleOCR (modelos vietnamitas) | OCR deteccion+reconocimiento | multilingue | Apache 2.0 | pagina o region | no disponible en esta informacion |

La comparacion con Tesseract y PaddleOCR no puede cuantificarse con los datos disponibles; solo el baseline VietOCR esta medido sobre el mismo test.

## Limitaciones y advertencias

- Solo reconoce lineas de texto ya recortadas; no detecta lineas, no procesa paginas completas ni reconstruye tablas. Requiere un paso previo de segmentacion.
- Entrenamiento incompleto: 3 de 10 epocas, con seleccion por validacion; el autor advierte que el test no es un benchmark externo intacto y procede de cuatro PDFs revisados.
- Dominio estrecho: informes financieros vietnamitas; el rendimiento fuera de ese dominio no esta medido.
- Un solo idioma (vietnamita); no se documenta soporte multilingue.
- Riesgo de alucinacion en OCR: el decodificador puede generar caracteres plausibles en recortes de baja calidad; conviene validar importes y campos criticos con reglas posteriores.
- Dependencia del paquete: el preprocesado, el vocabulario y los limites de generacion forman parte del modelo; usar el Predictor original de VietOCR con sus limites por defecto puede degradar lineas largas.
- Licencia Apache 2.0: permite uso comercial con atribucion y sin garantias; no se documentan restricciones adicionales.
- No hay informacion sobre sesgos especificos; en OCR estos suelen aparecer como peor rendimiento en tipografias, ruido o diacriticos poco representados en el dataset.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/datpq91/vietocr-bctc-v1.0.3_2
- Dataset: https://huggingface.co/datasets/datpq91/bctc-ocr-v1.0.3_2
- Repositorio VietOCR upstream (version fijada): https://github.com/pbcquoc/vietocr/tree/ebd1a86d1d26ca65306e97b72779563e76e00dd8
- No se han encontrado en la informacion disponible papers, blogs ni demos adicionales.
