# cyttic/exp42-crnn-real-aug-k6p-seed43

## Resumen

`cyttic/exp42-crnn-real-aug-k6p-seed43` es un checkpoint de reconocimiento óptico de caracteres (OCR) basado en una red neuronal convolucional recurrente (CRNN) con decodificación CTC, desarrollado por el usuario `cyttic` en el marco del piloto «exp42» sobre el conjunto de datos Pinkas. El modelo está entrenado desde cero y ajustado con 136 líneas reales procedentes de manuscritos Pinkas, aplicando aumentación de datos durante el entrenamiento mediante `exp42_pinkas/pinkas_augment.py`.

El modelo resuelve la tarea de lectura de líneas de texto manuscrito histórico: recibe una imagen de línea y produce una transcripción de caracteres mediante CTC. Es relevante por su carácter experimental y reciente (creado en diciembre de 2026), y porque documenta explícitamente su métrica en el conjunto de desarrollo: CER 0,2436 y WER 0,6815 sobre 3 páginas (108 líneas) contrast-stretched con decodificación greedy.

Se trata de un modelo pequeño (5.329.926 parámetros en pesos completos según los metadatos del Hub), con licencia CC BY-NC-SA 4.0, orientado a investigación en reconocimiento de escritura histórica y sin capacidad de generación de texto ni de conversación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CRNN (red convolucional recurrente) con decodificacion CTC |
| Parametros totales | 5.329.926 |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible (modelo de vision por linea, sin ventana de contexto textual) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (transcribe escritura manuscrita del dataset Pinkas) |
| Licencia | CC BY-NC-SA 4.0 |
| Formato de pesos | safetensors (model.safetensors) |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura CRNN, es decir, una combinacion de capas convolucionales para extraccion de rasgos visuales de la imagen de la linea y capas recurrentes encargadas de modelar la secuencia de caracteres, entrenada con la funcion de perdida CTC para alinear las predicciones con la transcripcion sin necesidad de segmentacion por caracter. El checkpoint corresponde al run `crnn_real_aug_k6_s43`: entrenamiento *finetune from scratch* con semilla 43 y 136 lineas reales del dataset Pinkas correspondientes a 6 paginas adaptadas.

Durante el entrenamiento se aplico aumentacion de datos activada (`exp42_pinkas/pinkas_augment.py`). Los datos proceden del dataset Pinkas (Rabaev, Kurar Barakat y El-Sana, *The Pinkas Dataset*, Zenodo 2019, CC-BY-4.0). No se dispone de informacion sobre el numero total de tokens o muestras vistas, la composicion completa del conjunto de entrenamiento ni sobre el uso de RLHF o DPO, que no aplican a este tipo de modelo.

## Capacidades

- Reconocimiento de texto manuscrito linea a linea (OCR de lineas) en imagenes del dominio Pinkas.
- Decodificacion CTC greedy sobre las predicciones del modelo.
- Entrenamiento con aumentacion de datos, lo que permite cierta robustez ante variaciones de contraste y deformacion.
- No dispone de generacion de texto libre, razonamiento, codigo, matematicas, vision general, audio ni modo «pensamiento».
- No soporta tool calling, function calling ni uso como agente.
- Capacidades multilingues: no disponible (no se declaran idiomas en la model card).

## Casos de uso

- Digitalizacion de registros historicos Pinkas: el modelo transcribe lineas manuscritas de paginas escaneadas, permitiendo construir buscadores de texto sobre libros de actas y registros comunitarios historicos.
- Investigacion en reconocimiento de escritura manuscrita historica: sirve como punto de partida y linea base reproducible (semilla 43, configuracion documentada) para comparar tecnicas de aumentacion o arquitecturas CRNN.
- Evaluacion de tecnicas de aumentacion de datos: al tener activada la aumentacion (`pinkas_augment.py`) y metricas de desarrollo publicadas, permite medir el impacto de dicha aumentacion frente a variantes sin aumentacion.
- Transcripcion asistida en archivos y bibliotecas: integrado en un pipeline que preprocesa las imagenes (por ejemplo, *contrast stretching* como en el conjunto de desarrollo) y pasa cada linea por el modelo para generar transcripciones preliminares revisables por paleografos.
- Extraccion de texto para humanidades digitales: procesamiento por lotes de 108 lineas de 3 paginas de desarrollo para generar `dev_predictions.tsv` y alimentar corpus textuales anotados.
- Estudio de ruido y errores de OCR: con CER 0,2436 y WER 0,6815, el modelo permite analizar patrones de error tipicos (confusiones entre caracteres, clasificacion de tokens raros) y disenar correcciones posteriores.

## Benchmarks y rendimiento

Metricas publicadas por el autor en la model card (conjunto de desarrollo: 3 paginas, 108 lineas, contrast-stretched, decodificacion greedy):

| Metrica | Valor | Conjunto |
|---|---|---|
| CER | 0,2436 | Dev (3 paginas, 108 lineas, greedy) |
| WER | 0,6815 | Dev (3 paginas, 108 lineas, greedy) |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 5,33 M de parametros, el modelo cabe en CPU y en cualquier GPU con poca memoria (del orden de decenas o cientos de MB, segun la resolucion de entrada).
- GPUs recomendadas: no disponible en la informacion proporcionada; por tamano, es viable en GPUs de consumo como RTX 3060, RTX 4090 o incluso en CPU.
- Cabe en GPU de consumo: si, por el reducido numero de parametros (5,33 M).
- Opciones de despliegue: no disponible; el repositorio incluye `model.safetensors`, `results.json`, `dev_predictions.tsv` y el log de entrenamiento, por lo que el despliegue depende del codigo de inferencia del autor no incluido en la informacion.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye resultados de otros modelos CRNN o de OCR de manuscritos historicos (por ejemplo, TrOCR o similares) para comparar. El propio autor describe el modelo como un experimento dentro del piloto exp42, sin tabla comparativa publicada.

## Limitaciones y advertencias

- Licencia CC BY-NC-SA 4.0: restringe el uso comercial y exige compartir igual, ademas de atribucion; cualquier despliegue en produccion comercial queda fuera de la licencia.
- Rendimiento modesto: CER 0,2436 y WER 0,6815 en el conjunto de desarrollo indican un numero importante de errores, en especial a nivel de palabra; no es apto para transcripcion automatica sin revision humana.
- Evaluacion limitada: solo hay metricas sobre 3 paginas (108 lineas) del propio dataset Pinkas, sin conjunto de test independiente documentado.
- Dominio muy restringido: entrenado con 136 lineas de 6 paginas; probablemente no generalice a otros corpus manuscritos, tipografias, idiomas o condiciones de captura.
- Idioma y alfabeto: no se declaran idiomas soportados ni alfabeto objetivo en la informacion disponible.
- Repositorio vacio en apariencia: tamano del repositorio de 0,0 GB y 0 descargas/0 likes, por lo que conviene verificar los ficheros reales antes de usarlo.
- Riesgo de alucinacion en el sentido de transcripciones incorrectas: al ser un modelo CTC, puede producir secuencias plausibles pero erroneas en imagenes ruidosas.
- Sin informacion sobre cuantizacion ni scripts de inferencia, el despliegue requiere implementar el pipeline de preprocesado (contrast stretching) y decodificacion greedy.

## Enlaces

- Hugging Face: https://huggingface.co/cyttic/exp42-crnn-real-aug-k6p-seed43
- Dataset Pinkas (referencia citada): Rabaev, Kurar Barakat y El-Sana, *The Pinkas Dataset*, Zenodo 2019 (CC-BY-4.0); no se proporciona URL directa en la informacion disponible.
