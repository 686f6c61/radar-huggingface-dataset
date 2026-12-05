# cyttic/optionb-crnn-lc-augpre-hhdft-aug-human10bi-llmgen-50k-n100-s44

## Resumen

El modelo `optionb-crnn-lc-augpre-hhdft-aug-human10bi-llmgen-50k-n100-s44`, publicado por el usuario cyttic en Hugging Face, es un reconocedor de líneas de texto manuscrito basado en una CRNN con CTC. Su arquitectura sigue el estilo PyLaia: cinco bloques convolucionales para la extracción de características visuales seguidos de una BiLSTM de tres capas que modela la secuencia antes de la capa de clasificación con CTC. Con 5.329.926 parámetros, es un modelo compacto orientado a transcripción de líneas, no a generación de lenguaje natural.

El modelo se ha entrenado sobre el split denominado HHD Option-B (`cyttic/hhd-optionb-split`) y forma parte de un estudio de curva de aprendizaje: la variante concreta se ha entrenado con solo 100 líneas de 11 escritores (subconjuntos anidados de escritores, semilla de subconjunto 42), partiendo del checkpoint `cyttic/exp42-crnn-p0pre-aug-human10bi-hhdgeom-llmgen-50k`. La mejor época fue la 19 sobre el 20 % fijo de escritores de desarrollo, sin segunda fase de entrenamiento.

Su relevancia es fundamentalmente experimental: sirve para medir cómo se comporta una CRNN de transcripción de manuscrito con muy pocos datos etiquetados y con aumento de datos activado. Sobre el conjunto de test (955 líneas, decodificación greedy, entrada con contraste estirado) obtiene un CER de 0,1206 y un WER de 0,4959, cifras que deben interpretarse en el contexto de un régimen de datos extremadamente reducido.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | CRNN con CTC (5 bloques convolucionales + BiLSTM de 3 capas, estilo PyLaia) |
| Parámetros totales | 5.329.926 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de visión para líneas de texto, no aplica ventana de contexto de lenguaje) |
| Tipos de cuantización | no disponible |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura es una red neuronal convolucional recurrente (CRNN) con función de pérdida CTC, en la línea de los sistemas de reconocimiento de texto manuscrito tipo PyLaia. La parte convolucional consta de cinco bloques que reducen progresivamente la resolución espacial de la imagen de entrada y extraen mapas de características; la parte recurrente es una BiLSTM de tres capas que modela la secuencia de características a lo largo del eje horizontal, y la salida se decodifica con CTC. El modelo no emplea mecanismos de atención ni decodificación autorregresiva.

El entrenamiento se realizó sobre el split HHD Option-B con la configuración `lc_wgsaug_n100_s44` (semilla 44), partiendo del checkpoint preentrenado `cyttic/exp42-crnn-p0pre-aug-human10bi-hhdgeom-llmgen-50k`. La variante corresponde a un punto de la curva de aprendizaje con 100 líneas de entrenamiento de 11 escritores, seleccionados mediante subconjuntos anidados de escritores con semilla 42. El aumento de datos estuvo activo en tiempo de entrenamiento (script `exp42_pinkas/pinkas_augment.py`). La mejor época fue la 19, evaluada sobre el 20 % fijo de escritores de desarrollo, y no hubo una segunda fase de ajuste. No se dispone de información sobre el número total de tokens ni sobre la composición completa del dataset más allá de lo indicado.

## Capacidades

- Reconocimiento de texto manuscrito a nivel de línea mediante decodificación CTC (greedy).
- Transcripción de imágenes de líneas de escritura, con entrada preprocesada mediante estiramiento de contraste.
- Entrenamiento con aumento de datos activado, lo que aporta cierta robustez a variaciones de estilo de escritura dentro del conjunto de escritores visto.
- No dispone de tool calling ni function calling.
- No dispone de capacidades de agente ni de razonamiento multi-paso.
- No dispone de capacidades multilingües documentadas.
- No dispone de modo thinking, visión general, audio ni otras capacidades especiales más allá del reconocimiento de líneas.

## Casos de uso

- Investigación en curvas de aprendizaje de HTR: el modelo sirve como punto de referencia para estudiar el efecto del tamaño del conjunto de entrenamiento en una CRNN CTC, comparándolo con variantes entrenadas con más líneas y los mismos escritores.
- Transcripción de líneas manuscritas en colecciones históricas digitalizadas: puede integrarse en un pipeline de segmentación de líneas y posterior reconocimiento para digitalizar documentos con estilos similares a los del corpus HHD.
- Evaluación de técnicas de aumento de datos: al haberse entrenado con `pinkas_augment.py`, permite medir el impacto del aumento en regímenes de pocos datos frente a variantes sin aumento.
- Prototipado rápido en entornos con recursos limitados: con 5,3 millones de parámetros, el modelo cabe en CPU y en GPUs de gama baja, lo que facilita experimentos de bajo coste.
- Baseline para comparativas de arquitecturas HTR: útil como referencia CRNN clásica frente a modelos basados en transformers o en attention para transcripción de líneas.
- Reproducibilidad de experimentos: al publicarse junto con `results.json`, `test_predictions.tsv` y los logs de entrenamiento, permite reproducir y auditar las métricas reportadas.

## Benchmarks y rendimiento

| Métrica | Valor | Condiciones |
|---|---|---|
| CER | 0,1206 | Test de 955 líneas, decodificación greedy, entrada con contraste estirado |
| WER | 0,4959 | Test de 955 líneas, decodificación greedy, entrada con contraste estirado |

No se han publicado resultados comparativos con otros modelos en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en precisión completa dada la magnitud del modelo (5,3 millones de parámetros); no se dispone de cifras oficiales.
- GPU recomendadas: cualquier GPU moderna es suficiente; el modelo es viable incluso en CPU para inferencia por lotes pequeños.
- Cabe en GPU de consumo: sí, en cualquier GPU de consumo actual, e incluso en CPU.
- Opciones de despliegue: no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI (no aplican a este tipo de modelo); el despliegue típico sería mediante PyTorch y el código de inferencia del autor.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | CER (test) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| optionb-crnn-lc-augpre-hhdft-aug-human10bi-llmgen-50k-n100-s44 | 5,3 M | no aplica | 0,1206 | MIT | Hugging Face |
| Otras variantes del mismo autor (exp42, curvas de aprendizaje) | no disponible | no aplica | no disponible | MIT | Hugging Face |
| CRNN PyLaia genéricas | no disponible | no aplica | no disponible | variable | no disponible |

No se dispone de datos de benchmarks de modelos comparables en la información proporcionada.

## Limitaciones y advertencias

- Entrenado con solo 100 líneas de 11 escritores: la generalización a escritores no vistos es muy limitada y el WER de 0,4959 en test refleja un rendimiento modesto.
- El CER de 0,1206 se ha medido con una configuración concreta de preprocesado (contraste estirado) y decodificación greedy; cambios en el pipeline pueden alterar los resultados.
- No hay información sobre sesgos; al tratarse de un corpus manuscrito concreto, puede heredar sesgos de estilo y de los escritores del corpus HHD.
- Riesgo de alucinación en el sentido de sustituciones, omisiones e inserciones de caracteres propio de los sistemas CTC; no genera texto libre.
- No se documentan idiomas soportados; la aplicabilidad fuera del dominio del corpus de entrenamiento es incierta.
- Licencia MIT: permite uso comercial, pero la ausencia de garantías y de documentación sobre el dataset subyacente debe tenerse en cuenta en producción.
- No apto para tareas de lenguaje natural, tool calling ni agentes; su uso está restringido al reconocimiento de líneas manuscritas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/cyttic/optionb-crnn-lc-augpre-hhdft-aug-human10bi-llmgen-50k-n100-s44
- Checkpoint preentrenado de partida: https://huggingface.co/cyttic/exp42-crnn-p0pre-aug-human10bi-hhdgeom-llmgen-50k
- Split de datos: https://huggingface.co/cyttic/hhd-optionb-split
