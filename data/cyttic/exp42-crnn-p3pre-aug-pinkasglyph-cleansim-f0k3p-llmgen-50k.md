# cyttic/exp42-crnn-p3pre-aug-pinkasglyph-cleansim-f0k3p-llmgen-50k

## Resumen

`cyttic/exp42-crnn-p3pre-aug-pinkasglyph-cleansim-f0k3p-llmgen-50k` es un modelo de reconocimiento óptico de escritura manuscrita (OCR/HTR) basado en una red neuronal convolucional recurrente (CRNN) con decodificación CTC, publicado por el usuario `cyttic` en Hugging Face. Forma parte de una serie de experimentos denominada «exp42» o «Pinkas pilot» y corresponde a la ejecución `sim_f0_pre_s42`, entrenada desde cero con semilla 42 sobre el conjunto sintético `cyttic/heb-pinkasglyph-cleansim-f0k3p-llmgen-50k`.

El modelo no es un modelo de lenguaje generativo pese a que su nombre incluya la cadena `llmgen` (en referencia al dataset sintético generado con LLM); se trata de un lector CRNN cuyo objetivo es transcribir líneas de texto manuscrito del corpus histórico *The Pinkas Dataset*. El repositorio ocupa 0.0 GB según los metadatos del Hub y declara 5.329.926 parámetros totales, con licencia MIT.

Su relevancia es acotada: se publica como artefacto de investigación con métricas de desarrollo modestas (CER 0.2815, WER 0.7908 sobre 3 páginas y 108 líneas) y sin descargas ni interacciones registradas en el Hub. Resulta útil como referencia reproducible de un pipeline de preentrenamiento desde cero con aumento de datos sobre un corpus sintético de escritura hebrea histórica.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CRNN (convolucional recurrente) con decodificacion CTC |
| Parametros totales | 5.329.926 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de OCR por linea, sin ventana de contexto de lenguaje) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (el corpus de origen es *The Pinkas Dataset*, manuscrito historico) |
| Licencia | MIT |
| Formato de pesos | safetensors |

Otros metadatos del Hub: ID `cyttic/exp42-crnn-p3pre-aug-pinkasglyph-cleansim-f0k3p-llmgen-50k`, autor `cyttic`, etiquetas `safetensors`, `license:mit`, `region:us`, pipeline no disponible, creado el 2026-12-31T17:44:43Z y actualizado el 2027-01-01T02:35:22Z. Descargas registradas: 0. Likes: 0.

## Arquitectura y entrenamiento

La arquitectura es una CRNN con cabeza CTC, es decir, un extractor de características convolucional seguido de capas recurrentes y una capa de salida que decodifica la secuencia de caracteres mediante Connectionist Temporal Classification. El entrenamiento se realizó desde cero («pretrain from scratch») con semilla 42, sobre el conjunto sintético `cyttic/heb-pinkasglyph-cleansim-f0k3p-llmgen-50k`, de 50.000 muestras según el sufijo del identificador.

El pipeline incluye aumento de datos en tiempo de entrenamiento, implementado en el fichero `exp42_pinkas/pinkas_augment.py`, con un pliegue de rotación identificado como «A1 rotation fold 0». Las páginas de evaluación retenidas («held-out») son `pinkas:Page 127_1`, `pinkas:Page 122_2`, `pinkas:Page 113_2`, `pinkas:Page 121_1`, `pinkas:Page 114_2` y `pinkas:Page 116_1`. No se documenta en la model card el número de tokens de entrenamiento, la composición detallada del dataset ni el uso de RLHF o DPO, que no aplican a un modelo discriminativo de OCR.

La decodificación empleada en la evaluación de desarrollo es voraz («greedy»), con contraste estirado de las imágenes.

## Capacidades

- Reconocimiento de texto manuscrito línea a línea mediante CRNN con decodificación CTC.
- Transcripción sobre imágenes con contraste estirado, según la configuración de evaluación declarada.
- Robustez parcial a rotaciones gracias al aumento de datos de entrenamiento (pliegue de rotación A1).
- No dispone de generación de texto libre, razonamiento, matemáticas ni código.
- No dispone de soporte de tool calling ni function calling.
- No dispone de capacidades de agente ni de razonamiento multi-paso.
- Capacidades multilingües: no disponibles; el dominio declarado es el corpus *The Pinkas Dataset*.
- No se declaran modos especiales como modo de razonamiento, visión general o audio.

## Casos de uso

- Digitalización de manuscritos históricos del corpus Pinkas: el modelo transcribe líneas de las páginas del dataset y puede emplearse como primer paso de un pipeline de indexación documental, con revisión humana posterior dada la tasa de error declarada.
- Investigación reproducible en HTR: sirve como punto de partida («baseline») para comparar arquitecturas CRNN-CNN frente a modelos transformer de reconocimiento de texto manuscrito sobre el mismo conjunto sintético.
- Generación de pseudoetiquetas para preentrenamiento: al haberse entrenado sobre un dataset sintético de 50.000 muestras, puede utilizarse para etiquetar imágenes similares y ampliar corpus de entrenamiento.
- Evaluación de técnicas de aumento de datos: el repositorio incluye el script `pinkas_augment.py`, lo que permite reproducir y medir el efecto del aumento (rotación, contraste) sobre el CER y el WER.
- Prototipado de lectores OCR para escritura histórica en entornos de investigación con licencia permisiva MIT, integrándolo en scripts de evaluación por línea.
- Análisis de errores documental: el fichero `dev_predictions.tsv` y el registro de entrenamiento permiten estudiar patrones de confusión del modelo antes de decidir un despliegue mayor.
- Filtro de calidad en proyectos de transcripción colaborativa: usar el modelo para priorizar las líneas con mayor discrepancia respecto a transcripciones humanas.

## Benchmarks y rendimiento

El único dato de rendimiento publicado en la información disponible corresponde al conjunto de desarrollo (3 páginas, 108 líneas, contraste estirado, decodificación voraz):

| Metrica | Valor | Conjunto | Notas |
|---|---|---|---|
| CER | 0.2815 | Dev (3 paginas, 108 lineas) | Decodificacion greedy, contraste estirado |
| WER | 0.7908 | Dev (3 paginas, 108 lineas) | Decodificacion greedy, contraste estirado |

No se han publicado resultados de benchmarks de referencia (MMLU, HumanEval, GSM8K u otros) en la información disponible, ni comparaciones numéricas con modelos similares en la model card.

## Requisitos de hardware

- VRAM estimada para inferencia en precisión nativa (safetensors): no disponible en la información proporcionada. Con 5,3 millones de parámetros, el punto de partida razonable es del orden de decenas de megabytes, pero la model card no documenta el coste real.
- GPU recomendadas: no disponibles; el tamaño del modelo permite inferencia en CPU y en GPU de gama básica, aunque no se declaran requisitos.
- Encaje en GPU de consumo: previsiblemente sí por el tamaño de parámetros, pero no confirmado por el autor.
- Opciones de despliegue: no se documentan exportaciones a GGUF, ONNX ni integraciones con vLLM, llama.cpp, Ollama o TGI. El único formato de pesos publicado es safetensors.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| cyttic/exp42-crnn-p3pre-aug-pinkasglyph-cleansim-f0k3p-llmgen-50k | 5,3 M | no disponible | CER 0.2815 / WER 0.7908 en dev | MIT | Hugging Face, 0 descargas |
| Alternativas CRNN-CTC para HTR | no disponible | no disponible | no disponible | no disponible | no disponible |

No se han identificado en la información proporcionada modelos comparables concretos con los que contrastar parámetros, contexto y rendimiento; la comparativa queda limitada a la fila del propio modelo.

## Limitaciones y advertencias

- El error de carácter (CER 0.2815) y el error de palabra (WER 0.7908) son elevados para uso productivo; el modelo no es apto para transcripción automática sin revisión humana.
- La evaluación se realizó sobre solo 3 páginas y 108 líneas de desarrollo, por lo que las métricas tienen alta varianza y no deben extrapolarse.
- Los resultados declarados corresponden a decodificación voraz y a imágenes con contraste estirado; otros preprocesados pueden degradar el rendimiento.
- El nombre del modelo contiene `llmgen`, lo que puede inducir a error: no es un modelo de lenguaje y no admite prompts ni generación de texto.
- No se documentan idiomas soportados ni sesgos conocidos; el dominio de entrenamiento es un corpus histórico concreto (*The Pinkas Dataset*) y no hay garantía de generalización fuera de él.
- La licencia es MIT, lo que permite uso comercial, pero el dataset de origen *The Pinkas Dataset* (Rabaev, Kurar Barakat, El-Sana, Zenodo 2019) se distribuye bajo CC-BY-4.0, con obligación de atribución si se redistribuyen datos derivados.
- El repositorio figura con tamaño de 0.0 GB y 0 descargas, lo que sugiere un artefacto de investigación no validado por terceros.
- La página de modelo no declara pipeline, por lo que las herramientas automáticas del Hub no pueden inferir la tarea; el integrador debe indicar la tarea de OCR/HTR manualmente.

## Enlaces

- Hugging Face: https://huggingface.co/cyttic/exp42-crnn-p3pre-aug-pinkasglyph-cleansim-f0k3p-llmgen-50k
- Dataset sintético referenciado: `cyttic/heb-pinkasglyph-cleansim-f0k3p-llmgen-50k` (mencionado en la model card; URL no disponible en la información proporcionada)
- *The Pinkas Dataset*: Rabaev, Kurar Barakat, El-Sana, Zenodo 2019 (CC-BY-4.0); URL no disponible en la información proporcionada
- Script de aumento de datos: `exp42_pinkas/pinkas_augment.py` (referenciado en la model card; URL no disponible en la información proporcionada)
- Ficheros del repositorio: `model.safetensors`, `results.json`, `dev_predictions.tsv`, registro de entrenamiento (URLs completas no disponibles en la información proporcionada)
