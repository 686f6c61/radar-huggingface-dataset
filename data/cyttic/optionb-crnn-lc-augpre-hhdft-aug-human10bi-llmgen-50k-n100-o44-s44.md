# cyttic/optionb-crnn-lc-augpre-hhdft-aug-human10bi-llmgen-50k-n100-o44-s44

## Resumen

El modelo `cyttic/optionb-crnn-lc-augpre-hhdft-aug-human10bi-llmgen-50k-n100-o44-s44` es un lector de líneas de texto manuscrito basado en una red neuronal recurrente convolucional (CRNN) con decodificación CTC, desarrollado por el usuario `cyttic` y publicado en Hugging Face bajo licencia MIT. Se trata de un experimento de curva de aprendizaje (*learning curve*) pensado para medir el rendimiento de un reconocedor de texto manuscrito cuando el conjunto de entrenamiento se limita a un número muy reducido de líneas anotadas.

El modelo parte de un checkpoint preentrenado (`cyttic/exp42-crnn-p0pre-aug-human10bi-hhdgeom-llmgen-50k`) y se ajusta con solo 100 líneas de entrenamiento procedentes de 7 escritores del conjunto de datos HHD, en la partición "Option-B" (`cyttic/hhd-optionb-split`). La arquitectura sigue el estilo de PyLaia: 5 bloques convolucionales seguidos de una BiLSTM de 3 capas, con salida CTC.

Es relevante para investigadores de reconocimiento óptico de escritura manuscrita (HTR/OCR) interesados en escenarios de bajos recursos (pocos datos etiquetados) y en la evaluación sistemática de curvas de aprendizaje. El modelo tiene 5.329.926 parámetros y reporta un CER de 0,1471 y un WER de 0,5703 sobre un conjunto de test de 955 líneas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CRNN con CTC (5 bloques convolucionales + BiLSTM de 3 capas, estilo PyLaia) |
| Parametros totales | 5.329.926 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de reconocimiento de líneas, no de contexto secuencial) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (`model.safetensors`) |

## Arquitectura y entrenamiento

El modelo es una CRNN (Convolutional Recurrent Neural Network) de extremo a extremo con decodificación CTC. La parte convolucional consta de 5 bloques que extraen características visuales de la imagen de la línea de texto; a continuación, una BiLSTM de 3 capas modela las dependencias secuenciales sobre la secuencia de características, y la salida se decodifica mediante CTC, siguiendo el estilo de la librería PyLaia. Cuenta con 5.329.926 parámetros.

El entrenamiento se realizó sobre la partición "HHD Option-B" (`cyttic/hhd-optionb-split`), en la ejecución `lc_wgsaug_n100_o44_s44` con semilla 44. Se partió del checkpoint preentrenado `cyttic/exp42-crnn-p0pre-aug-human10bi-hhdgeom-llmgen-50k` y se ajustó con 100 líneas de entrenamiento pertenecientes a 7 escritores (subconjuntos anidados de escritores, `SUBSET_SEED` 44), sin segunda fase de entrenamiento. El mejor epoch fue el 24, evaluado sobre el 20 % de escritores de desarrollo fijados. Se utilizó aumento de datos durante el entrenamiento (script `exp42_pinkas/pinkas_augment.py`). La evaluación sobre test se realizó con decodificación greedy y entrada con contraste estirado (*contrast-stretched*).

## Capacidades

- Reconocimiento de texto manuscrito en líneas de imagen (line reader) mediante transcripción secuencial con CTC.
- Decodificación greedy y evaluación con métricas CER y WER.
- Capacidad de manejar baja disponibilidad de datos: entrenado con solo 100 líneas de 7 escritores gracias a preentrenamiento previo y aumento de datos.
- No se informa de soporte de tool calling, function calling, agentes ni razonamiento multi-paso.
- No se informa de capacidades multilingües específicas ni de soporte de visión general más allá del reconocimiento de texto.
- No dispone de modo de razonamiento (*thinking mode*) ni de otras capacidades especiales.

## Casos de uso

- Investigación en curvas de aprendizaje de HTR: sirve como punto de referencia para medir cómo evoluciona el CER/WER con 100 líneas etiquetadas y comparar con configuraciones de más datos o distintos aumentos.
- Transcripción de documentos históricos o manuscritos con recursos limitados: dado su preentrenamiento y ajuste con pocos datos, es adecuado para digitalizar líneas cuando no se dispone de un corpus anotado amplio.
- Evaluación de técnicas de aumento de datos: al haber sido entrenado con `pinkas_augment.py`, permite estudiar la contribución del aumento sobre el rendimiento final.
- Benchmarking interno de arquitecturas CRNN/CTC: útil como línea base de tamaño reducido (5,3 M parámetros) frente a modelos mayores en tareas de lectura de líneas.
- Reproducción de experimentos: con semilla fija (44) y splits documentados (`cyttic/hhd-optionb-split`), permite reproducir y extender experimentos de baja supervisión.
- Análisis de errores por escritor: los registros (`results.json`, `test_predictions.tsv`, logs) permiten inspeccionar predicciones y estudiar el impacto de la variabilidad entre escritores.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| CER (test, 955 lineas, greedy) | 0,1471 |
| WER (test, 955 lineas, greedy) | 0,5703 |
| Mejor epoch | 24 |
| Lineas de entrenamiento | 100 (7 escritores) |

No se han publicado resultados de benchmarks adicionales (como MMLU, HumanEval o GSM8K) en la información disponible; estos no son aplicables a un modelo de reconocimiento de texto manuscrito.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible con precisión; con 5.329.926 parámetros (en torno a 21 MB en fp32), cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: cualquier GPU moderna consumer (por ejemplo RTX 3060, RTX 4090) o incluso CPU para inferencia línea a línea.
- Cabe en GPU consumer: sí, dado su reducido tamaño de parámetros.
- Opciones de despliegue: no se especifican; al ser un CRNN con CTC de estilo PyLaia, encaja en flujos de inferencia de OCR/HTR, aunque no se documentan integraciones concretas con vLLM, llama.cpp u Ollama.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento (CER) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| optionb-crnn-lc-augpre-hhdft-aug-human10bi-llmgen-50k-n100-o44-s44 | 5.329.926 | no disponible | 0,1471 | MIT | Hugging Face |
| cyttic/exp42-crnn-p0pre-aug-human10bi-hhdgeom-llmgen-50k (checkpoint base) | no disponible | no disponible | no disponible | no disponible | Hugging Face |
| Modelos HTR tipo PyLaia (referencia general) | no disponible | no disponible | no disponible | no disponible | no disponible |

No hay modelos comparables adicionales claramente documentados en la información proporcionada; únicamente se conoce el checkpoint base del que deriva y la arquitectura de referencia de PyLaia.

## Limitaciones y advertencias

- El modelo se ha ajustado con solo 100 líneas de 7 escritores; es probable que generalice peor a escritores, estilos y dominios no vistos.
- WER elevado (0,5703) frente a un CER moderado (0,1471): los errores a nivel de palabra son frecuentes, lo que limita su uso directo en producción sin postprocesado.
- Sesgos conocidos: no disponibles, aunque la limitada diversidad de escritores introduce un sesgo hacia sus estilos.
- Riesgo de alucinación: propio de modelos CTC/OCR; el modelo puede producir transcripciones incorrectas en entradas borrosas o fuera de distribución.
- Restricciones de licencia: MIT, por lo que permite uso comercial con las condiciones habituales de atribución; no obstante, se recomienda revisar los términos del conjunto HHD y del checkpoint base del que deriva.
- No se informan requisitos de preprocesado en detalle, aunque la evaluación utiliza entrada con contraste estirado; cambiar el preprocesado (por ejemplo, eliminar el ajuste de contraste) puede alterar el rendimiento.
- Estado del repositorio: tamaño de 0.0 GB y 0 descargas; conviene verificar la disponibilidad real de los archivos antes de integrarlo.

## Enlaces

- Hugging Face: https://huggingface.co/cyttic/optionb-crnn-lc-augpre-hhdft-aug-human10bi-llmgen-50k-n100-o44-s44
- Checkpoint base: https://huggingface.co/cyttic/exp42-crnn-p0pre-aug-human10bi-hhdgeom-llmgen-50k
- Split de datos: https://huggingface.co/cyttic/hhd-optionb-split
