# cyttic/exp42-crnn-p3augft-aug-f0k12p-seed44

## Resumen

exp42-crnn-p3augft-aug-f0k12p-seed44 es un modelo de reconocimiento óptico de caracteres (OCR) basado en una red neuronal convolucional recurrente (CRNN) con decodificación CTC, desarrollado por el autor cyttic dentro de la serie experimental "exp42" orientada al reconocimiento de escritura manuscrita hebrea histórica. El modelo se ha afinado (fine-tuning) a partir del checkpoint cyttic/exp42-crnn-p3pre-aug-pinkasglyph-f0k12p-llmgen-50k, con semilla 44, sobre 428 líneas reales del corpus Pinkas procedentes de 12 páginas adaptadas.

El problema que aborda es la transcripción automática de manuscritos hebreos del corpus Pinkas, un conjunto de documentos históricos anotados manualmente. No se trata de un modelo de lenguaje generativo, sino de un lector de líneas de texto que produce una secuencia de caracteres a partir de una imagen, por lo que su relevancia es acotada al ámbito de la investigación en humanidades digitales y reconocimiento de escritura histórica.

El modelo cuenta con 5.329.926 parámetros totales en formato safetensors y licencia MIT. La model card reporta métricas sobre el conjunto de desarrollo (3 páginas, 108 líneas, con estiramiento de contraste y decodificación greedy): CER de 0,0943 y WER de 0,3285. No se dispone de información sobre arquitectura detallada más allá de la designación CRNN-CTC, ni sobre el número de tokens de entrenamiento del preentrenamiento original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CRNN con decodificacion CTC (lector de lineas de texto manuscrito) |
| Parametros totales | 5.329.926 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo de vision, procesa lineas de imagen, no secuencias de texto) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | escritura hebrea (corpus Pinkas); no se especifican otros idiomas |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura es una CRNN (red convolucional recurrente) con capa de salida CTC para el reconocimiento de secuencias de caracteres a partir de imagenes de lineas de texto. El modelo se obtiene por fine-tuning del checkpoint exp42-crnn-p3pre-aug-pinkasglyph-f0k12p-llmgen-50k, con semilla 44, sobre 428 lineas reales del corpus Pinkas correspondientes a 12 paginas adaptadas. El entrenamiento emplea aumento de datos en tiempo de entrenamiento mediante el script exp42_pinkas/pinkas_augment.py, con un pliegue de rotacion A1 (rotation fold 0).

La particion de evaluacion reserva como paginas no vistas (held-out) pinkas:Page 127_1, pinkas:Page 122_2, pinkas:Page 113_2, pinkas:Page 121_1, pinkas:Page 114_2 y pinkas:Page 116_1. El conjunto de desarrollo consta de 3 paginas y 108 lineas, evaluadas con estiramiento de contraste y decodificacion greedy. No se detalla en la informacion disponible la composicion completa del dataset de preentrenamiento, el numero de tokens ni si hubo etapas de RLHF o DPO (no aplicables en un modelo CTC de reconocimiento).

## Capacidades

- Reconocimiento de texto manuscrito hebreo a nivel de linea de imagen, produciendo una secuencia de caracteres mediante decodificacion CTC.
- Transcripcion de documentos historicos del corpus Pinkas (manuscritos hebreos anotados).
- Robustez parcial a variaciones de rotacion gracias al aumento de datos con pliegue de rotacion A1.
- Evaluacion con estiramiento de contraste, lo que sugiere tolerancia a variaciones de iluminacion y contraste en las imagenes de entrada.
- No soporta tool calling ni function calling.
- No soporta razonamiento multi-paso ni comportamiento agentico.
- No dispone de modo thinking, vision general, audio ni generacion de texto libre.
- Capacidades multilingues: no disponible; el modelo esta especializado en escritura hebrea del corpus Pinkas.

## Casos de uso

- Digitalizacion de manuscritos hebreos historicos: el modelo transcribe lineas de imagenes de documentos del corpus Pinkas, lo que permite generar transcripciones auxiliares para proyectos de humanidades digitales con revision humana posterior.
- Investigacion en reconocimiento de escritura historica: sirve como punto de partida (baseline) reproducible, con semilla y particion documentadas, para comparar tecnicas de aumento de datos y fine-tuning en OCR de manuscritos.
- Anotacion asistida de corpus: al producir transcripciones con un CER de aproximadamente 0,09 en el conjunto de desarrollo, puede reducir el esfuerzo de transcripcion manual en flujos de anotacion supervisada.
- Indexacion y busqueda de archivos documentales: las transcripciones generadas pueden alimentar indices de texto para localizar pasajes en colecciones de manuscritos digitalizados.
- Experimentacion con aumento de datos: el modelo y su configuracion de augmentation (rotacion, contraste) permiten estudiar el impacto del aumento en el rendimiento de lectores CTC sobre datos escasos (428 lineas de entrenamiento).
- Reproducibilidad de experimentos: al incluir results.json, dev_predictions.tsv y el log de entrenamiento, se puede reutilizar como referencia en estudios comparativos de arquitecturas CRNN-CTC para escritura hebrea.
- Prototipado de pipelines OCR especializados: integrable como componente de reconocimiento de lineas dentro de un sistema mayor de segmentacion y transcripcion de paginas.

## Benchmarks y rendimiento

Los unicos resultados publicados en la informacion disponible corresponden al conjunto de desarrollo del propio modelo (3 paginas, 108 lineas, estiramiento de contraste, decodificacion greedy):

| Metrica | Valor |
|---|---|
| CER (Character Error Rate) | 0,0943 |
| WER (Word Error Rate) | 0,3285 |
| Conjunto de evaluacion | 3 paginas de desarrollo, 108 lineas |

No se han publicado resultados comparativos con otros modelos (MMLU, HumanEval, GSM8K u otros) en la informacion disponible, ya que no son benchmarks aplicables a un modelo OCR.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en precision completa, dado que el modelo tiene 5,3 millones de parametros (aproximadamente 21 MB en fp32 y 11 MB en fp16).
- GPU recomendadas: cualquier GPU con al menos 1 GB de memoria; el modelo cabe holgadamente en GTX 1650, RTX 3060, RTX 4090, A100 o H100.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU consumer moderna e incluso en CPU para inferencia por lotes pequenos.
- Opciones de despliegue: al ser un modelo CRNN-CTC con pesos safetensors, requiere un runtime compatible con la arquitectura (por ejemplo, PyTorch con el codigo del repositorio del autor); no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, que estan orientados a modelos de lenguaje.
- Latencia y throughput estimados: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

No se dispone de informacion sobre modelos comparables en la documentacion proporcionada. Como referencia cualitativa, podria compararse con otros lectores CRNN-CTC para escritura historica (por ejemplo, variantes de la serie exp42 del mismo autor), pero no se aportan sus especificaciones ni metricas en esta ficha.

| Modelo | Parametros | Contexto | CER (dev) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| exp42-crnn-p3augft-aug-f0k12p-seed44 | 5.329.926 | no aplica | 0,0943 | MIT | Hugging Face |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Modelo altamente especializado: solo reconoce escritura hebrea del corpus Pinkas; no es un OCR general ni un modelo de lenguaje.
- Entrenado con un volumen muy reducido de datos reales (428 lineas de 12 paginas), lo que limita su generalizacion a otros manuscritos o estilos caligraficos.
- Riesgo de error considerable: el WER de 0,3285 en desarrollo implica que aproximadamente uno de cada tres palabras contiene errores; no es apto para transcripcion sin revision humana.
- Las metricas reportadas corresponden a un conjunto de desarrollo de solo 108 lineas, por lo que su fiabilidad estadistica es limitada.
- Posibles sesgos derivados del corpus Pinkas (epoca, region, escribanos concretos) que no se documentan en la model card.
- No se especifican limitaciones de contexto ni de idioma mas alla de la escritura hebrea; el rendimiento en otros idiomas es desconocido.
- Licencia MIT: permite uso comercial y modificacion, pero el corpus de origen (Pinkas Dataset, Zenodo 2019) tiene licencia CC-BY-4.0, lo que exige atribucion en trabajos derivados.
- No se documentan procesos de calibracion ni evaluacion en produccion; el modelo debe considerarse experimental (serie exp42, run de pilotaje).

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/cyttic/exp42-crnn-p3augft-aug-f0k12p-seed44
- Checkpoint base del fine-tuning: https://huggingface.co/cyttic/exp42-crnn-p3pre-aug-pinkasglyph-f0k12p-llmgen-50k
- Dataset Pinkas (Rabaev, Kurar Barakat, El-Sana, Zenodo 2019, CC-BY-4.0): no se proporciona URL directa en la informacion disponible; referencia bibliografica citada en la model card.
