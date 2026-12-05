# cyttic/optionb-crnn-lc-augpre-hhdft-aug-human10bi-llmgen-50k-n1000-s42

## Resumen

El modelo `cyttic/optionb-crnn-lc-augpre-hhdft-aug-human10bi-llmgen-50k-n1000-s42` es un reconocedor de líneas de escritura manuscrita (line reader) basado en una red neuronal convolucional recurrente (CRNN) con decodificación CTC, desarrollado por el autor `cyttic`. No se trata de un modelo de lenguaje generativo pese a que su identificador incluya el sufijo `llmgen`: ese sufijo procede del modelo preentrenado del que parte, un CRNN de la familia exp42. El modelo resuelve el problema de transcripción automática de líneas de texto manuscrito (HTR, handwritten text recognition) sobre el conjunto de datos HHD en su partición Option-B.

Técnicamente es una CRNN de estilo PyLaia con 5 bloques convolucionales y una BiLSTM de 3 capas, con 5.329.926 parámetros totales. Se ha entrenado sobre una curva de aprendizaje reducida de 1000 líneas de entrenamiento procedentes de 74 escritores (subconjuntos anidados de escritores con semilla 42), partiendo del checkpoint `cyttic/exp42-crnn-p0pre-aug-human10bi-hhdgeom-llmgen-50k`. La mejor época fue la 64 sobre el 20 % de escritores de desarrollo fijos, sin fase 2.

Su relevancia es acotada y experimental: sirve para estudiar el comportamiento de un CRNN de transcripción bajo regímenes de pocos datos (1000 líneas), con aumento de datos activado y evaluación sobre un test fijo de 955 líneas. Los resultados reportados son CER 0.0838 y WER 0.3617 en decodificación greedy con entrada con contraste estirado. No es un modelo para producción general ni para tareas de lenguaje natural.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | CRNN con CTC (5 bloques convolucionales + BiLSTM de 3 capas, estilo PyLaia) |
| Parámetros totales | 5.329.926 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de líneas de imagen, no de texto) |
| Tipos de cuantización | no disponible |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (`model.safetensors`) |

## Arquitectura y entrenamiento

La arquitectura es una CRNN de reconocimiento de líneas de escritura manuscrita: cinco bloques convolucionales que extraen características de la imagen de la línea y una BiLSTM de tres capas que modela la secuencia, con salida CTC para alinear caracteres sin segmentación previa. Sigue el esquema habitual de PyLaia. El modelo parte de un checkpoint preentrenado (`cyttic/exp42-crnn-p0pre-aug-human10bi-hhdgeom-llmgen-50k`) y se afina sobre la partición HHD Option-B (`cyttic/hhd-optionb-split`).

El entrenamiento corresponde a la ejecución `lc_wgsaug_n1000_s42` con semilla 42: una curva de aprendizaje con 1000 líneas de entrenamiento de 74 escritores, usando subconjuntos anidados de escritores (SUBSET_SEED 42) y un 20 % de escritores de desarrollo fijos. La mejor época fue la 64 y no hubo fase 2. El aumento de datos en tiempo de entrenamiento está activado (script `exp42_pinkas/pinkas_augment.py`). La evaluación se hizo con decodificación greedy sobre entrada con contraste estirado. No se dispone de información sobre el número total de tokens ni sobre la composición completa del dataset más allá de lo indicado.

## Capacidades

- Reconocimiento de texto manuscrito a nivel de línea (HTR): transcribe imágenes de líneas manuscritas a secuencia de caracteres mediante CTC.
- Decodificación greedy sobre imágenes preprocesadas con contraste estirado.
- Aumento de datos de entrenamiento (no es una capacidad de inferencia, pero condiciona su comportamiento).
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- Capacidades multilingües: no disponible.
- No dispone de modo thinking, visión general, audio ni otras capacidades especiales más allá de la transcripción de líneas.

## Casos de uso

- Investigación en HTR con pocos datos: permite reproducir y comparar curvas de aprendizaje con 1000 líneas y 74 escritores, usando la partición Option-B y la semilla 42 como referencia reproducible.
- Transcripción de líneas manuscritas en colecciones históricas digitalizadas: el modelo puede procesar imágenes de línea y devolver la secuencia de caracteres con un CER de 0.0838 en el test fijo, adecuado para tareas de indexación asistida.
- Baseline para experimentos de aumento de datos: sirve como punto de comparación para medir el efecto del pipeline `pinkas_augment.py` frente a entrenamientos sin aumento.
- Evaluación de estrategias de preprocesado: al haberse evaluado con contraste estirado y decodificación greedy, es útil para comparar variantes de preprocesado de imagen sobre el mismo test de 955 líneas.
- Estudio de subconjuntos anidados de escritores: el diseño con SUBSET_SEED 42 y subconjuntos anidados permite analizar la variabilidad por escritor en regímenes de pocos datos.
- Docencia y reproducción de pipelines PyLaia: el repo incluye `results.json`, `test_predictions.tsv` y logs de entrenamiento, lo que facilita su uso como ejemplo didáctico de un flujo CRNN-CTC completo.

## Benchmarks y rendimiento

Resultados reportados en la model card sobre el test fijo de 955 líneas, con decodificación greedy y entrada con contraste estirado:

| Métrica | Valor |
|---|---|
| CER | 0.0838 |
| WER | 0.3617 |

No se han publicado en la información disponible resultados comparativos con otros modelos (MMLU, HumanEval, GSM8K u otros) ni cifras de otros checkpoints de la misma familia.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 5,33 M de parámetros el peso en precisión completa ronda los 21 MB, por lo que la VRAM necesaria es muy reducida y está dominada por las activaciones de la BiLSTM y los mapas convolucionales, no por los pesos.
- GPU recomendadas: cualquier GPU con al menos unos pocos GB de VRAM es suficiente; una RTX 4090 o una A100 están sobradamente dimensionadas para este modelo.
- Cabe en GPU de consumo: sí, en cualquier GPU de consumo moderna (por ejemplo, serie RTX 30/40 o equivalentes) e incluso en CPU para volúmenes moderados.
- Opciones de despliegue: al ser un CRNN PyLaia con pesos en safetensors, el despliegue natural es mediante el propio framework PyLaia o una implementación propia en PyTorch; no se indica soporte de vLLM, llama.cpp, Ollama ni TGI, que están orientados a modelos de lenguaje.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se dispone en la información proporcionada de datos de otros modelos comparables de la misma familia o del mismo autor (por ejemplo, otros checkpoints exp42 o variantes sin aumento de datos) con los que establecer una comparativa de parámetros, contexto, rendimiento y licencia. Se indica, por tanto, "no disponible".

## Limitaciones y advertencias

- Modelo especializado exclusivamente en transcripción de líneas manuscritas; no es un modelo de lenguaje y no debe usarse para generación de texto, código ni razonamiento.
- Entrenado con solo 1000 líneas de 74 escritores: la generalización a escritores y estilos no vistos fuera de la partición Option-B es limitada y debe validarse antes de cualquier uso real.
- El WER de 0.3617 es elevado en términos absolutos; el CER de 0.0838 indica errores a nivel de carácter que pueden acumularse en documentos largos.
- Los resultados dependen del preprocesado (contraste estirado) y de la decodificación greedy; otros ajustes pueden degradar el rendimiento.
- Sesgos conocidos: no disponible; al entrenarse sobre un conjunto concreto de escritores, es probable un sesgo hacia sus estilos caligráficos, aunque no se documenta formalmente.
- Riesgo de alucinación: en HTR se manifiesta como sustituciones o inserciones de caracteres plausibles; no hay análisis de este riesgo en la información disponible.
- Restricciones de licencia: MIT permite uso comercial y modificación, pero el modelo se distribuye sin garantías y su uso en producción exige validación propia.
- No se documentan idiomas soportados ni limitaciones de contexto de texto, al no ser un modelo de secuencias de texto.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/cyttic/optionb-crnn-lc-augpre-hhdft-aug-human10bi-llmgen-50k-n1000-s42
- Checkpoint preentrenado de partida: https://huggingface.co/cyttic/exp42-crnn-p0pre-aug-human10bi-hhdgeom-llmgen-50k
- Partición de datos: https://huggingface.co/cyttic/hhd-optionb-split
- No se han encontrado en la búsqueda web papers, blogs, repositorios ni demos adicionales asociados a este modelo.
