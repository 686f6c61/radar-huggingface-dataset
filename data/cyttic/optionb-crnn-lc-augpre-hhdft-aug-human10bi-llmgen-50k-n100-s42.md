# cyttic/optionb-crnn-lc-augpre-hhdft-aug-human10bi-llmgen-50k-n100-s42

## Resumen

El modelo `cyttic/optionb-crnn-lc-augpre-hhdft-aug-human10bi-llmgen-50k-n100-s42` es un sistema de reconocimiento óptico de escritura manuscrita (HTR, *handwritten text recognition*) construido como un lector de líneas con arquitectura CRNN y decodificación CTC, al estilo de PyLaia. Lo desarrolla el usuario `cyttic` y se distribuye con licencia MIT. No es un modelo de lenguaje generativo pese a que su identificador contenga el sufijo `llmgen`: ese sufijo hace referencia al modelo base del que se parte (`cyttic/exp42-crnn-p0pre-aug-human10bi-hhdgeom-llmgen-50k`), no a que este checkpoint sea un LLM.

El checkpoint forma parte de un experimento de curva de aprendizaje (*learning curve*) sobre el split HHD Option-B (`cyttic/hhd-optionb-split`), en la ejecución `lc_wgsaug_n100_s42` con semilla 42. Concretamente, se ha entrenado con solo 100 líneas de texto procedentes de 11 escritores (subconjuntos anidados de escritores, `SUBSET_SEED` 42) y se ha evaluado sobre un conjunto de test fijo de 955 líneas, obteniendo CER 0,1188 y WER 0,4822 en decodificación greedy con la entrada normalizada por contraste. El mejor epoch fue el 37 sobre el 20 % de escritores de desarrollo, sin fase 2.

Su relevancia es acotada pero clara: sirve como referencia reproducible para estudiar cuánto rinde un CRNN clásico con datos muy escasos (100 líneas, 11 escritores) y aumento de datos, en un contexto de investigación sobre HTR y no de despliegue generalista. El modelo pesa 5.329.926 parámetros (unos 5,3 M) y se distribuye únicamente en formato `safetensors`.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | CRNN (5 bloques convolucionales + BiLSTM de 3 capas) con decodificación CTC, estilo PyLaia |
| Parámetros totales | 5.329.926 (≈5,3 M) |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo de líneas de imagen, no de texto) |
| Tipos de cuantización | no disponible (solo se publica `safetensors` en fp32 presumiblemente) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | `safetensors` (`model.safetensors`) |

## Arquitectura y entrenamiento

La arquitectura es una CRNN de tipo PyLaia: cinco bloques convolucionales que extraen características de la imagen de la línea de texto, seguidos de una BiLSTM de tres capas que modela la secuencia, y una capa de salida con decodificación CTC. Es un diseño clásico de HTR, sin atención, sin mecanismos híbridos y sin componentes generativos, pensado para transcribir imágenes de líneas manuscritas a secuencias de caracteres.

El entrenamiento se realizó sobre el split HHD Option-B con la configuración `lc_wgsaug_n100_s42`: 100 líneas de entrenamiento de 11 escritores, seleccionadas mediante subconjuntos anidados de escritores con `SUBSET_SEED` 42, y un 20 % de escritores reservados para desarrollo. El mejor epoch fue el 37 y no hubo fase 2. Se aplicó aumento de datos en tiempo de entrenamiento (`exp42_pinkas/pinkas_augment.py`) y el modelo parte del checkpoint preentrenado `cyttic/exp42-crnn-p0pre-aug-human10bi-hhdgeom-llmgen-50k`. No se documentan en la información disponible el número de tokens, la composición del dataset ni si hubo RLHF/DPO (no aplicable en este tipo de modelo).

## Capacidades

- Reconocimiento de texto manuscrito a nivel de línea (transcripción imagen → secuencia de caracteres) mediante CTC.
- Funciona sobre imágenes de línea normalizadas por contraste (contrast-stretched input), según la evaluación reportada.
- Entrenado con aumento de datos (pinkas augment), lo que puede aportar cierta robustez a variaciones de trazo y estilo dentro del dominio de entrenamiento.
- No soporta *tool calling* ni *function calling*.
- No soporta agentes ni razonamiento multi-paso.
- Capacidades multilingües: no disponibles; el modelo no declara idiomas y su vocabulario de salida depende del dataset de entrenamiento.
- No dispone de modo *thinking*, visión general, audio ni otras capacidades especiales más allá de la transcripción de líneas.

## Casos de uso

- Investigación en curvas de aprendizaje de HTR: sirve como punto de referencia reproducible para medir el efecto de entrenar con muy pocos datos (100 líneas, 11 escritores) frente a configuraciones con más datos.
- Transcripción de líneas manuscritas en colecciones históricas pequeñas: adecuado cuando se dispone de un conjunto reducido de líneas anotadas de un número limitado de escritores y se quiere una primera línea base antes de escalar.
- Evaluación de aumento de datos: permite comparar el efecto de `pinkas_augment` frente a entrenamientos sin aumento sobre el mismo split.
- Reproducción de experimentos: al publicarse `results.json`, `test_predictions.tsv` y los logs de entrenamiento, se puede auditar la métrica CER/WER y reentrenar con la misma semilla.
- Prototipado de pipelines de HTR: integrable como componente de transcripción de líneas en un sistema mayor (segmentación + reconocimiento) para validar el flujo completo.
- Estudio de robustez a escritores no vistos: el diseño con subconjuntos anidados de escritores permite analizar la generalización a escritores fuera del conjunto de entrenamiento.

## Benchmarks y rendimiento

Resultados reportados por el autor en la model card, sobre el conjunto de test de 955 líneas, decodificación greedy y entrada normalizada por contraste:

| Métrica | Valor |
|---|---|
| CER (test, 955 líneas) | 0,1188 |
| WER (test, 955 líneas) | 0,4822 |
| Mejor epoch (dev, 20 % escritores) | 37 |
| Líneas de entrenamiento | 100 (11 escritores) |

No se han publicado comparaciones con otros modelos en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja; con 5,3 M de parámetros el modelo ocupa del orden de decenas de MB en fp32, por lo que cabe holgadamente en cualquier GPU consumer e incluso en CPU.
- GPU recomendadas: no se especifican; cualquier GPU moderna (RTX 3060 o superior) es más que suficiente. Para lotes grandes, una A100 o H100 no aportaría ventaja significativa por el tamaño del modelo.
- Cabe en GPU consumer: sí, en cualquier GPU con al menos unos cientos de MB libres.
- Opciones de despliegue: no se documentan en la información disponible; al ser un CRNN CTC estilo PyLaia, el despliegue natural sería mediante PyLaia o un runtime de inferencia propio que cargue `model.safetensors`. No se indica soporte para vLLM, llama.cpp, Ollama ni TGI (no aplicables a este tipo de modelo).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de comparaciones publicadas en la información proporcionada. Como referencia cualitativa, este checkpoint se sitúa en la categoría de CRNN CTC para HTR (estilo PyLaia), comparable a otros modelos de la misma familia, pero no se aportan cifras de parámetros, contexto ni rendimiento de alternativas concretas.

| Modelo | Parámetros | Contexto | CER test | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| cyttic/optionb-crnn-lc-augpre-hhdft-aug-human10bi-llmgen-50k-n100-s42 | 5,3 M | no aplica | 0,1188 | MIT | Hugging Face |
| Alternativas de la misma categoría | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Entrenado con solo 100 líneas de 11 escritores: la generalización a escritores, dominios y estilos fuera de ese conjunto es muy limitada y no está garantizada.
- El WER de 0,4822 en test indica una tasa elevada de errores a nivel de palabra; el CER de 0,1188 es moderado pero no apto para producción sin revisión humana.
- Riesgo de alucinación en el sentido de inserciones o sustituciones de caracteres propio de la decodificación CTC; no hay mecanismo de verificación semántica.
- No se declaran idiomas soportados; el vocabulario de salida depende del dataset de entrenamiento y no se documenta.
- No hay información sobre sesgos; al ser un modelo de transcripción, los sesgos relevantes serían de estilo de escritura y de los escritores del corpus.
- Licencia MIT: permite uso comercial, pero el autor no ofrece garantías ni soporte; conviene revisar la licencia del dataset HHD subyacente antes de un uso comercial.
- No es un modelo de lenguaje: no debe usarse para generación de texto, razonamiento, código ni tareas conversacionales pese al sufijo `llmgen` del identificador.
- Repositorio con 0 descargas y 0 likes: no hay evidencia de uso comunitario ni de validación externa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/cyttic/optionb-crnn-lc-augpre-hhdft-aug-human10bi-llmgen-50k-n100-s42
- Split de datos: https://huggingface.co/cyttic/hhd-optionb-split
- Checkpoint preentrenado de partida: https://huggingface.co/cyttic/exp42-crnn-p0pre-aug-human10bi-hhdgeom-llmgen-50k
- No se han encontrado papers, blogs, repositorios ni demos adicionales en la información disponible.
