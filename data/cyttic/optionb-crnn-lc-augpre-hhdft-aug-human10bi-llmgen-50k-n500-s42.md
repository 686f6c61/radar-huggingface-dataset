# cyttic/optionb-crnn-lc-augpre-hhdft-aug-human10bi-llmgen-50k-n500-s42

## Resumen

`optionb-crnn-lc-augpre-hhdft-aug-human10bi-llmgen-50k-n500-s42` es un modelo de reconocimiento de texto manuscrito (HTR, *handwritten text recognition*) tipo CRNN con decoder CTC, publicado por el usuario `cyttic` en Hugging Face. Se trata de un experimento de curva de aprendizaje (*learning curve*) sobre el *split* «HHD Option-B» (`cyttic/hhd-optionb-split`), en el que se entrena con solo 500 líneas procedentes de 29 escritores para medir el comportamiento del reconocedor en régimen de datos limitados.

La arquitectura sigue el esquema PyLaia: cinco bloques convolucionales seguidos de una BiLSTM de tres capas y una cabeza CTC que produce la secuencia de caracteres directamente desde la imagen de la línea de texto. El modelo parte de un preentrenamiento previo (`cyttic/exp42-crnn-p0pre-aug-human10bi-hhdgeom-llmgen-50k`) y aplica aumentación de datos en tiempo de entrenamiento; el mejor *checkpoint* corresponde a la época 53 sin segunda fase de ajuste.

Su relevancia es metodológica: documenta de forma reproducible (semilla 42, subconjuntos anidados de escritores, *dev* fijo del 20 %) el rendimiento de un CRNN CTC con pocos datos, con un CER de 0,1030 y un WER de 0,4293 sobre 955 líneas de test en decodificación voraz. No es un modelo de propósito general ni un LLM, pese a la etiqueta `llmgen` de su nombre, que alude al origen de los datos sintéticos utilizados en el preentrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CRNN con decoder CTC: 5 bloques convolucionales + BiLSTM de 3 capas (estilo PyLaia) |
| Parametros totales | 5.329.926 (según metadatos del Hub) |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No disponible (modelo de imagen a secuencia; la entrada es una imagen de línea de texto, no una secuencia de tokens) |
| Tipos de cuantizacion | No disponible; los pesos se publican en safetensors sin cuantizaciones alternativas |
| Idiomas soportados | No disponibles (la model card no declara idiomas; el conjunto es manuscrito y el vocabulario depende del dataset de entrenamiento) |
| Licencia | cc-by-nc-sa-4.0 |
| Formato de pesos | safetensors (archivo `model.safetensors`) |

## Arquitectura y entrenamiento

El modelo es un reconocedor de líneas manuscritas de tipo CRNN con salida CTC. La parte convolucional consta de cinco bloques que reducen la altura de la imagen de línea y extraen una secuencia de mapas de características; a continuación, una BiLSTM de tres capas modela el contexto temporal en ambas direcciones y una capa lineal con CTC alinea la secuencia de etiquetas sin necesidad de segmentación a nivel de carácter. Es el diseño habitual de PyLaia para HTR.

El entrenamiento se realizó sobre el *split* HHD Option-B (`cyttic/hhd-optionb-split`) con la configuración `lc_wgsaug_n500_s42` y semilla 42. La curva de aprendizaje usa 500 líneas de entrenamiento procedentes de 29 escritores, seleccionadas mediante subconjuntos anidados de escritores (`SUBSET_SEED` 42), y un conjunto de *dev* fijo formado por el 20 % de los escritores. El modelo parte del preentrenamiento `cyttic/exp42-crnn-p0pre-aug-human10bi-hhdgeom-llmgen-50k` y aplica aumentación de datos activada (`exp42_pinkas/pinkas_augment.py`). El mejor *checkpoint* es la época 53; no se aplicó fase 2 de ajuste. No se documentan en la información disponible el número de tokens, la composición completa del dataset ni el uso de RLHF o DPO (no aplicables a un modelo CTC supervisado).

## Capacidades

- Reconocimiento de texto manuscrito a nivel de línea: transcribe una imagen de línea en una secuencia de caracteres mediante CTC.
- Decodificación voraz (*greedy*) evaluada sobre 955 líneas de test con entrada contrastada (*contrast-stretched input*).
- Aumentación de datos integrada en el pipeline de entrenamiento (script `pinkas_augment.py`).
- Reproducibilidad experimental: semilla fija 42, subconjuntos anidados de escritores y registro de predicciones de test (`test_predictions.tsv`) y de registros de entrenamiento.
- No soporta *tool calling*, *function calling*, agentes, razonamiento multietapa, visión general, audio ni modo de razonamiento (*thinking*); la información disponible no indica ninguna de estas capacidades.

## Casos de uso

- Transcripción de documentos manuscritos históricos: el modelo convierte imágenes de líneas en texto para digitalizar archivos; su entrenamiento sobre el *split* HHD lo hace adecuado para líneas con escritura manuscrita de estilo similar al del conjunto.
- Línea base en experimentos de curvas de aprendizaje: sirve como referencia reproducible (500 líneas, 29 escritores, semilla 42) para comparar el efecto del volumen de datos en HTR con arquitecturas CRNN CTC.
- Evaluación de aumentación de datos: al incluir el script de aumentación y los registros de entrenamiento, permite medir el impacto de `pinkas_augment.py` frente a configuraciones sin aumentación.
- Prototipado de pipelines HTR con PyLaia: los pesos en safetensors y el formato de salida CTC encajan en flujos ya existentes de PyLaia para segmentación y reconocimiento de líneas.
- Análisis de robustez por escritor: el diseño con subconjuntos anidados de escritores permite estudiar la generalización a escritores no vistos con un *dev* fijo del 20 %.
- Investigación en reconocimiento con datos escasos: el CER de 0,1030 y el WER de 0,4293 sobre 955 líneas documentan el techo alcanzable con 500 líneas de entrenamiento y sirven para dimensionar expectativas antes de invertir en anotación.

## Benchmarks y rendimiento

Resultados publicados en la model card sobre el conjunto de test (955 líneas, decodificación voraz, entrada con contraste estirado):

| Metrica | Valor |
|---|---|
| CER | 0,1030 |
| WER | 0,4293 |
| Lineas de test | 955 |
| Mejor epoca | 53 |
| Lineas de entrenamiento | 500 (29 escritores) |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la información disponible; no son aplicables a un modelo HTR.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada. Con 5,33 millones de parámetros en safetensors, la huella de pesos es de aproximadamente 21 MB en fp32 (unos 11 MB en fp16), pero no se documenta el consumo real de memoria en inferencia.
- GPU recomendadas: no disponible. El tamaño del modelo permite en principio ejecución en CPU y en GPU de gama baja, aunque no hay datos publicados que lo confirmen.
- Cabe en GPU de consumo: por número de parámetros sí es compatible con cualquier GPU de consumo moderna, pero la información disponible no incluye mediciones.
- Opciones de despliegue: no disponible. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI; el formato safetensors y el diseño PyLaia apuntan a un despliegue mediante el propio framework de entrenamiento.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de datos comparativos publicados en la información proporcionada. Como referencia cualitativa, los reconocedores CRNN CTC de PyLaia son la familia directamente comparable, pero no se han incluido métricas de otros modelos en la model card.

| Modelo | Parametros | Contexto | CER / WER | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este modelo (`optionb-crnn-lc-...`) | 5.329.926 | No aplica (entrada de imagen) | 0,1030 / 0,4293 | cc-by-nc-sa-4.0 | Hugging Face |
| Alternativas CRNN CTC de PyLaia | No disponible | No aplica | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Licencia CC BY-NC-SA 4.0: prohíbe el uso comercial y exige atribución y *share-alike* en obras derivadas; cualquier despliegue en producción comercial requiere autorización del autor.
- Entrenado con solo 500 líneas de 29 escritores: el WER de 0,4293 es elevado y la generalización a escritores, dominios o estilos distintos de los del *split* HHD no está garantizada.
- El vocabulario de salida depende del conjunto de entrenamiento; caracteres, signos o alfabetos no presentes en los datos no serán reconocidos correctamente.
- Riesgo de alucinación en sentido HTR: el decoder CTC puede producir sustituciones y omisiones de caracteres en entradas de baja calidad, con contraste deficiente o ruido.
- No se documentan idiomas soportados ni evaluación multilingüe.
- Los resultados publicados corresponden a decodificación voraz con entrada contrastada; otras condiciones de preprocesado pueden degradar el CER y el WER.
- Modelo de investigación con 0 descargas y 0 *likes* en el momento de la consulta; no hay evidencia de validación externa ni de mantenimiento continuado.
- El nombre incluye `llmgen`, pero el modelo no es un LLM: no debe esperarse comportamiento generativo de lenguaje natural salvo la transcripción de la línea.

## Enlaces

- Hugging Face: https://huggingface.co/cyttic/optionb-crnn-lc-augpre-hhdft-aug-human10bi-llmgen-50k-n500-s42
- Split de datos: https://huggingface.co/datasets/cyttic/hhd-optionb-split (referenciado en la model card como `cyttic/hhd-optionb-split`)
- Modelo preentrenado: https://huggingface.co/cyttic/exp42-crnn-p0pre-aug-human10bi-hhdgeom-llmgen-50k
- Script de aumentación: `exp42_pinkas/pinkas_augment.py` (referenciado en la model card; no se proporciona URL)
- Archivos del repositorio: `model.safetensors`, `results.json`, `test_predictions.tsv`, registros de entrenamiento
