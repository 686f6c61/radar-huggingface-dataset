# cyttic/optionb-crnn-lc-augpre-hhdft-aug-human10bi-llmgen-50k-n500-s43

## Resumen

El modelo `cyttic/optionb-crnn-lc-augpre-hhdft-aug-human10bi-llmgen-50k-n500-s43` es un sistema de reconocimiento de escritura manuscrita (HTR, Handwritten Text Recognition) basado en una arquitectura CRNN (red convolucional recurrente) con salida CTC, al estilo de PyLaia. Lo desarrolla el usuario `cyttic` y forma parte de una curva de aprendizaje experimental sobre el particionado HHD Option-B (`cyttic/hhd-optionb-split`), concretamente el punto de la curva con 500 líneas de entrenamiento procedentes de 29 escritores.

El modelo resuelve la transcripción de líneas manuscritas a texto usando 5 bloques convolucionales seguidos de una BiLSTM de 3 capas y decodificación CTC voraz (greedy). Cuenta con aproximadamente 5,33 millones de parámetros, un tamaño que lo sitúa dentro de la categoría ligera de los sistemas HTR, apto para inferencia en hardware modesto.

Su relevancia es fundamentalmente experimental: sirve para estudiar el efecto de la cantidad de datos de entrenamiento y de la aumentación (aumentos 「pinkas」 y preentrenamiento desde un run previo con 10 veces más datos sintéticos generados por LLM) en el rendimiento HTR, con métricas publicadas sobre un conjunto de test de 955 líneas (CER 0,1022 y WER 0,4228). Es un artefacto de investigación, no un modelo de propósito general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CRNN (5 bloques convolucionales + BiLSTM de 3 capas, estilo PyLaia) con salida CTC |
| Parametros totales | 5.329.926 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de lectura de líneas, sin ventana de contexto en el sentido de los LLM) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponibles (entrenado sobre transcripciones del dataset HHD; idioma de los datos no especificado) |
| Licencia | CC BY-NC-SA 4.0 |
| Formato de pesos | safetensors (acompañado de results.json, test_predictions.tsv y logs de entrenamiento) |

## Arquitectura y entrenamiento

La arquitectura es una CRNN clásica para HTR: 5 bloques convolucionales que extraen características locales de la imagen de la línea manuscrita, seguidos de una red recurrente bidireccional de 3 capas (BiLSTM) que modela dependencias temporales a lo largo del ancho de la imagen, y una cabeza de predicción con función de pérdida CTC y decodificación greedy en inferencia. Este esquema es el utilizado por PyLaia, referencia habitual en competiciones de HTR (ICFHR, IJDAR). El modelo tiene 5.329.926 parámetros.

El entrenamiento se realizó sobre el split Option-B de HHD (`cyttic/hhd-optionb-split`) con el run `lc_wgsaug_n500_s43`, semilla 43, usando una curva de aprendizaje con 500 líneas de entrenamiento de 29 escritores (subconjuntos anidados de escritores con `SUBSET_SEED 42`). Se partió de los pesos preentrenados de `cyttic/exp42-crnn-p0pre-aug-human10bi-hhdgeom-llmgen-50k`, es decir, un run previo con aumentación y datos sintéticos generados por LLM (10 veces «human10bi», 50k muestras). Se aplicó aumentación de datos en entrenamiento (`exp42_pinkas/pinkas_augment.py`), y el mejor epoch fue el 44 sobre el 20 % fijo de escritores de validación, sin fase 2. En test se aplicó preprocesado de contraste estirado (contrast-stretching) sobre las imágenes de entrada.

## Capacidades

- Reconocimiento de texto manuscrito a nivel de línea (transcripción imagen a texto).
- Decodificación CTC voraz (greedy), con las limitaciones propias de este método frente a decodificación con modelo de lenguaje.
- Entrenamiento con aumentación de datos y preentrenamiento desde un modelo previo con datos sintéticos generados por LLM.
- Funciona sobre imágenes preprocesadas con estiramiento de contraste.
- No dispone de generación de texto libre, razonamiento, código, matemáticas, visión general, tool calling, agentes ni capacidades multilingües en el sentido de los LLM.

## Casos de uso

- Transcripción de manuscritos históricos o archivos: el modelo convierte líneas manuscritas escaneadas en texto plano, aplicable a digitalización de legajos y colecciones documentales, siempre que la calidad de imagen y el preprocesado (contraste estirado) sean los adecuados.
- Línea base experimental para curvas de aprendizaje en HTR: al estar entrenado con exactamente 500 líneas de 29 escritores, permite comparar el efecto de la cantidad de datos frente a otros modelos de la misma serie.
- Estudio de aumentación de datos («pinkas», pre-aumentación, datos sintéticos LLM): el modelo y sus resultados publicados (CER 0,1022, WER 0,4228) sirven para validar métodos de aumentación en condiciones controladas.
- Investigación sobre preentrenamiento con datos sintéticos generados por LLM: el run parte de un modelo preentrenado con 50k muestras LLM son «human10bi», por lo que es útil como referencia en estudios de destilación o generación sintética de datos HTR.
- Prototipado de sistemas de lectura de formularios manuscritos en entornos de investigación con pocos datos anotados (500 líneas), donde el coste de etiquetado es el factor limitante.
- Evaluación comparativa de decodificadores CTC: disponer de `test_predictions.tsv` permite analizar errores y comparar decodificación greedy con estrategias más avanzadas (beam search, modelos de lenguaje) sobre el mismo modelo.

## Benchmarks y rendimiento

Los únicos resultados publicados en la información disponible son los del test propio del autor (955 líneas, decodificación greedy, entrada con contraste estirado):

| Conjunto | Métrica | Valor |
|---|---|---|
| Test (955 líneas) | CER | 0,1022 |
| Test (955 líneas) | WER | 0,4228 |

No se han publicado resultados de benchmarks estandarizados (MMLU, HumanEval, GSM8K u otros) en la información disponible, ya que el modelo no es un LLM de propósito general.

## Requisitos de hardware

- VRAM estimada: con 5,33 millones de parámetros, los pesos ocupan aproximadamente 21 MB en fp32 (unas decenas de MB contando buffers y salidas intermedias de la BiLSTM y la red convolucional). Cabe en cualquier GPU de consumo.
- GPU recomendadas: cualquiera con al menos unos pocos GB de VRAM; para lotes grandes se recomienda una RTX 3060 o superior, aunque es viable en GPU integradas y CPU.
- Opciones de despliegue: al ser un modelo PyLaia-style con pesos safetensors, el despliegue natural es mediante el ecosistema PyLaia o PyTorch propio; no hay soporte documentado para vLLM, llama.cpp, Ollama o TGI (no son aplicables a este tipo de modelo).
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|
| cyttic/optionb-crnn-lc-augpre-hhdft-aug-human10bi-llmgen-50k-n500-s43 | 5,33 M | HTR (línea manuscrita) | CC BY-NC-SA 4.0 | Hugging Face |
| cyttic/exp42-crnn-p0pre-aug-human10bi-hhdgeom-llmgen-50k | no disponible | HTR (preentrenamiento base de este run) | no disponible en esta ficha | Hugging Face |
| Otros modelos HTR estilo PyLaia | no disponible | HTR | variable | no disponible |

No se dispone de datos detallados de los modelos comparables en la información proporcionada, por lo que la comparativa se limita a señalar el modelo preentrenado del que deriva el run y a indicar que esta familia usa el mismo esquema CRNN+CTC.

## Limitaciones y advertencias

- Licencia CC BY-NC-SA 4.0: uso comercial prohibido y obligación de compartir derivados con la misma licencia. Es un impedimento directo para producción empresarial.
- Modelo de investigación con 0 descargas y 0 likes, y sin model card detallada más allá de las métricas de test; no hay garantías de soporte ni mantenimiento.
- Entrenado con solo 500 líneas de 29 escritores, con un WER de 0,4228 que indica un rendimiento limitado, especialmente si se requiere transcripción exacta.
- Decodificación greedy sin modelo de lenguaje: no corrige errores léxicos, a diferencia de pipelines con LM o beam search.
- Preprocesado específico (estiramiento de contraste) necesario; otras distribuciones de imagen pueden degradar el rendimiento.
- El idioma de los manuscritos no se especifica explícitamente, por lo que no puede asumirse cobertura multilingüe.
- Al ser un modelo HTR de línea, no gestiona páginas completas ni segmentación de líneas por sí mismo; requiere un pipeline de segmentación previo.
- Riesgo de sobreajuste a los escritores de HHD (29 escritores) y de sesgo hacia características de escritura de ese conjunto.

## Enlaces

- Hugging Face: https://huggingface.co/cyttic/optionb-crnn-lc-augpre-hhdft-aug-human10bi-llmgen-50k-n500-s43
- Dataset de particionado HHD Option-B: https://huggingface.co/cyttic/hhd-optionb-split
- Modelo preentrenado base: https://huggingface.co/cyttic/exp42-crnn-p0pre-aug-human10bi-hhdgeom-llmgen-50k
- Archivos incluidos en el repositorio: model.safetensors, results.json, test_predictions.tsv y logs de entrenamiento (dentro del propio repositorio).
