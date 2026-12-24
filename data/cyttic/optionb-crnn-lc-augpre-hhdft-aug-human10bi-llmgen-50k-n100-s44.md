# cyttic/optionb-crnn-lc-augpre-hhdft-aug-human10bi-llmgen-50k-n100-s44

## Resumen

`optionb-crnn-lc-augpre-hhdft-aug-human10bi-llmgen-50k-n100-s44` es un modelo de reconocimiento óptico de escritura manuscrita (HTR, *handwritten text recognition*) publicado por el usuario `cyttic` en Hugging Face. Se trata de un lector de líneas de tipo CRNN con decodificación CTC: cinco bloques convolucionales seguidos de una BiLSTM de tres capas, al estilo de las arquitecturas PyLaia. Con 5.329.926 parámetros, es un modelo pequeño orientado a la transcripción de líneas manuscritas sobre el conjunto de datos HHD (Hispalense Handwritten Dataset), en su partición *Option-B*.

El modelo no es un modelo de lenguaje general, sino un experimento de curva de aprendizaje (*learning curve*) sobre el checkpoint base `cyttic/exp42-crnn-p0pre-aug-human10bi-hhdgeom-llmgen-50k`. Concretamente, se ha afinado con solo 100 líneas de entrenamiento procedentes de 11 escritores (subconjuntos anidados de escritores, semilla 42), lo que lo convierte en una referencia útil para estudiar cuánto rinde un CRNN cuando los datos de entrenamiento son muy escasos. El mejor epoch fue el 19, sin fase 2, y el modelo alcanza un CER de 0,1206 y un WER de 0,4959 sobre el conjunto de test (955 líneas, decodificación greedy, entrada con contraste estirado).

Su relevancia es metodológica: documenta un punto de la curva de aprendizaje con datos mínimos y augmentación activada, y publica predicciones y registros de entrenamiento junto con los pesos, lo que facilita la reproducibilidad y la comparación con otros puntos de la misma curva.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | CRNN: 5 bloques convolucionales + BiLSTM de 3 capas, decodificación CTC (estilo PyLaia) |
| Parámetros totales | 5.329.926 |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo de reconocimiento de líneas, no tiene ventana de contexto textual) |
| Tipos de cuantización | no disponible |
| Idiomas soportados | no disponible |
| Licencia | CC BY-NC-SA 4.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura es un CRNN clásico para HTR: una pila de cinco bloques convolucionales que extrae características visuales de la imagen de la línea manuscrita, seguida de una BiLSTM de tres capas que modela la secuencia y una cabeza de salida entrenada con pérdida CTC. La decodificación utilizada en evaluación es greedy sobre la salida CTC, con la imagen de entrada sometida a un estiramiento de contraste (*contrast stretching*).

El entrenamiento parte del checkpoint preentrenado `cyttic/exp42-crnn-p0pre-aug-human10bi-hhdgeom-llmgen-50k` y se ejecuta sobre la partición HHD Option-B (`cyttic/hhd-optionb-split`), en el experimento `lc_wgsaug_n100_s44` con semilla 44. La particularidad del experimento es el tamaño del conjunto de entrenamiento: 100 líneas pertenecientes a 11 escritores, seleccionadas mediante subconjuntos anidados de escritores con semilla 42. La augmentación de datos está activada durante el entrenamiento (`exp42_pinkas/pinkas_augment.py`). El mejor checkpoint corresponde al epoch 19 sobre el 20 % fijo de escritores de desarrollo y no se aplicó una segunda fase de entrenamiento.

## Capacidades

- Reconocimiento de texto manuscrito a nivel de línea (HTR) sobre imágenes de escritura latina.
- Decodificación CTC greedy integrada en el pipeline de evaluación.
- Preprocesado de entrada con estiramiento de contraste para mejorar la separación tinta-fondo.
- Funcionamiento con conjuntos de entrenamiento extremadamente reducidos (100 líneas, 11 escritores).
- No dispone de generación de texto libre, razonamiento, tool calling, capacidades de agente ni multimodalidad más allá de la lectura de imágenes de líneas.

## Casos de uso

- Investigación sobre curvas de aprendizaje en HTR: el modelo proporciona un punto de referencia con 100 líneas de entrenamiento para comparar cómo escala el CER/WER al aumentar el número de escritores o de líneas.
- Validación de pipelines de transcripción manuscrita: sirve como baseline ligero (5,3 M de parámetros) para comprobar el funcionamiento end-to-end de un sistema de lectura de líneas antes de desplegar modelos mayores.
- Reproducción de experimentos: al publicarse pesos, `results.json`, `test_predictions.tsv` y registros de entrenamiento, permite verificar resultados y reproducir la evaluación sobre las 955 líneas de test.
- Estudio de augmentación de datos: al estar activada la augmentación (`pinkas_augment.py`), permite analizar su efecto en escenarios de pocos datos comparándolo con puntos sin augmentación de la misma serie.
- Docencia y formación en arquitecturas CRNN+CTC: su tamaño reducido y su código de referencia lo hacen adecuado para explicar cómo se combinan CNN, BiLSTM y CTC en reconocimiento de secuencias.
- Prototipado de digitalización de documentos históricos o formularios manuscritos en entornos de investigación, siempre que se respete la restricción no comercial de la licencia.

## Benchmarks y rendimiento

| Conjunto | Métrica | Valor |
|---|---|---|
| Test HHD Option-B (955 líneas, greedy, contrast stretch) | CER | 0,1206 |
| Test HHD Option-B (955 líneas, greedy, contrast stretch) | WER | 0,4959 |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la información disponible, ya que el modelo no es un modelo de lenguaje general.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 5,3 M de parámetros en safetensors, el peso en precisión de 32 bits ronda los 21 MB, por lo que cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: cualquiera con soporte CUDA; el modelo es lo bastante pequeño para ejecutarse en CPU con latencia aceptable en lotes pequeños.
- Cabe en GPU consumer: sí, en cualquier tarjeta moderna (por ejemplo, RTX 3060 o superiores); también en CPU.
- Opciones de despliegue: no disponible en la información proporcionada (no se documenta integración con vLLM, llama.cpp, Ollama ni TGI; al ser un CRNN de visión, esos motores de LLM no son aplicables directamente).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `cyttic/optionb-crnn-lc-augpre-hhdft-aug-human10bi-llmgen-50k-n100-s44` | 5.329.926 | no aplica | CER 0,1206 / WER 0,4959 en test HHD Option-B | CC BY-NC-SA 4.0 | Hugging Face (`cyttic`) |
| `cyttic/exp42-crnn-p0pre-aug-human10bi-hhdgeom-llmgen-50k` (checkpoint base) | no disponible | no aplica | no disponible | no disponible | Hugging Face (`cyttic`) |
| Otros modelos CRNN/PyLaia de la misma serie | no disponible | no aplica | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks de los modelos comparables en la información proporcionada, por lo que la comparativa cuantitativa no está disponible.

## Limitaciones y advertencias

- Licencia CC BY-NC-SA 4.0: prohíbe el uso comercial y exige compartir bajo la misma licencia las obras derivadas; además impone atribución.
- Entrenado con solo 100 líneas de 11 escritores: la generalización a escritores, estilos y dominios no vistos es muy limitada; el WER de 0,4959 refleja un rendimiento bajo en términos de palabras.
- Riesgo de alucinación en el sentido de sustituciones y omisiones de caracteres propias del decodificado CTC, especialmente en palabras poco frecuentes.
- No se documentan idiomas ni alfabetos soportados; no hay información sobre sesgos demográficos o de estilo de escritura.
- No es un modelo de lenguaje: no admite prompts, tool calling ni razonamiento multi-paso, por lo que no debe usarse fuera de tareas de reconocimiento de líneas.
- El checkpoint corresponde a un experimento concreto de curva de aprendizaje (semilla 44, 100 líneas); no debe interpretarse como el modelo final de la serie.
- No se documenta el pipeline de inferencia ni los requisitos exactos de preprocesado más allá del estiramiento de contraste aplicado en test.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/cyttic/optionb-crnn-lc-augpre-hhdft-aug-human10bi-llmgen-50k-n100-s44
- Checkpoint base: https://huggingface.co/cyttic/exp42-crnn-p0pre-aug-human10bi-hhdgeom-llmgen-50k
- Partición de datos HHD Option-B: https://huggingface.co/datasets/cyttic/hhd-optionb-split (referencia citada en la model card como `cyttic/hhd-optionb-split`)
