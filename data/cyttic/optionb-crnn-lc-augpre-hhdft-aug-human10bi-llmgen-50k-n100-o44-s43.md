# cyttic/optionb-crnn-lc-augpre-hhdft-aug-human10bi-llmgen-50k-n100-o44-s43

## Resumen

`cyttic/optionb-crnn-lc-augpre-hhdft-aug-human10bi-llmgen-50k-n100-o44-s43` es un modelo de reconocimiento de escritura manuscrita en linea (line reader) basado en una arquitectura CRNN con CTC, al estilo de PyLaia, publicado por el usuario `cyttic`. Combina cinco bloques convolucionales con una red BiLSTM de tres capas y un cabezal de decodificacion CTC para transcribir lineas de texto manuscrito a partir de la senal de escritura.

El modelo forma parte de un experimento de curva de aprendizaje (learning curve) sobre el split HHD Option-B: se entrena con solo 100 lineas de entrenamiento procedentes de 7 escritores, usando subconjuntos anidados de escritores (SUBSET_SEED 44), y se evalua sobre 955 lineas de test con decodificacion greedy, obteniendo CER 0,1456 y WER 0,5693. Parte del checkpoint preentrenado `cyttic/exp42-crnn-p0pre-aug-human10bi-hhdgeom-llmgen-50k`.

Su interes reside en que documenta el comportamiento de un reconocedor CRNN-CTC cuando se dispone de datos escasos y altamente sesgados por escritor, con aumento de datos activado en entrenamiento. El repositorio pesa 0,0 GB y los pesos editados ascienden a 5.329.926 parametros.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CRNN (5 bloques convolucionales + BiLSTM de 3 capas + CTC), estilo PyLaia |
| Parametros totales | 5.329.926 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (lector de lineas, no modelo de lenguaje) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo sigue el esquema PyLaia de reconocimiento de texto manuscrito en linea: cinco bloques convolucionales que extraen caracteristicas de la secuencia de trazos, una BiLSTM de tres capas que modela el contexto temporal en ambas direcciones y una capa de salida entrenada con perdida CTC. La decodificacion empleada en test es greedy, con la entrada contrast-stretched.

El entrenamiento se realizo sobre el split HHD Option-B (`cyttic/hhd-optionb-split`), en la ejecucion `lc_wgsaug_n100_o44_s43` con semilla 43, partiendo de `cyttic/exp42-crnn-p0pre-aug-human10bi-hhdgeom-llmgen-50k`. Se usaron 100 lineas de entrenamiento de 7 escritores seleccionados mediante subconjuntos anidados (SUBSET_SEED 44). El mejor epoch fue el 32 sobre el conjunto de desarrollo fijo del 20% de escritores, sin fase 2. El aumento de datos estuvo activo en entrenamiento (`exp42_pinkas/pinkas_augment.py`). Resultados de test sobre 955 lineas: CER 0,1456 y WER 0,5693.

## Capacidades

- Reconocimiento de texto manuscrito en linea mediante decodificacion CTC greedy.
- Extraccion de representaciones secuenciales con CRNN y modelado bidireccional con BiLSTM.
- Aumento de datos durante entrenamiento (pipeline `pinkas_augment.py`).
- No dispone de capacidades de generacion de texto, razonamiento, codigo, matematicas ni vision.
- No incorpora tool calling, function calling ni comportamiento de agente.
- Soporte multilingue: no disponible.

## Casos de uso

- Prototipado de OCR manuscrito en linea: permite transcribir trazos digitalizados (tabletas, digitalizadores) en entornos con pocos datos etiquetados, ya que el modelo esta entrenado con solo 100 lineas.
- Evaluacion de curvas de aprendizaje en investigacion: sirve como punto de referencia para estudiar el efecto del numero de escritores y lineas en el CER/WER de un CRNN-CTC.
- Linea base para comparacion de pipelines de aumento de datos: al habilitar `pinkas_augment.py`, permite medir la mejora frente a modelos entrenados sin aumento.
- Integracion en aplicaciones de digitalizacion de formularios manuscritos en linea, siempre que se acepte la tasa de error medida (CER ~14,6%).
- Investigacion academica sobre sesgo por escritor en reconocimiento de escritura: el conjunto de 7 escritores permite analizar generalizacion.
- Componente de preentrenamiento: puede usarse como checkpoint inicial para ajustar con mas datos o para experimentar con nuevas cabezas CTC.

## Benchmarks y rendimiento

| Metric | Valor | Conjunto | Notas |
|---|---|---|---|
| CER | 0,1456 | 955 lineas de test | Decodificacion greedy, entrada contrast-stretched |
| WER | 0,5693 | 955 lineas de test | Decodificacion greedy, entrada contrast-stretched |

No se han publicado resultados de benchmarks adicionales en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma exacta; con 5,3 millones de parametros en safetensors, la huella en inferencia es muy reducida (previsiblemente por debajo de 1 GB en precision completa, aunque el dato no esta documentado).
- GPU recomendadas: no disponible; por tamano, cualquier GPU consumer (RTX 3060, RTX 4090) o incluso CPU deberia ser suficiente, pero no esta verificado.
- Cabe en GPU consumer: previsiblemente si, dado el tamano de 5,3 millones de parametros, aunque no hay mediciones publicadas.
- Opciones de despliegue: no disponible (el repositorio incluye `model.safetensors`, `results.json`, `test_predictions.tsv` y logs de entrenamiento; no se documenta vLLM, llama.cpp ni Ollama).
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|
| cyttic/optionb-crnn-lc-augpre-... | 5,3 M | CRNN CTC para escritura manuscrita en linea | MIT | Hugging Face |
| cyttic/exp42-crnn-p0pre-aug-human10bi-hhdgeom-llmgen-50k | no disponible | Checkpoint preentrenado base | no disponible | Hugging Face |
| Otros CRNN PyLaia | no disponible en la informacion | Reconocimiento de escritura manuscrita | no disponible | no disponible |

No hay datos comparativos de rendimiento entre modelos en la informacion disponible.

## Limitaciones y advertencias

- Rendimiento limitado: CER 0,1456 y WER 0,5693 sobre test indican una tasa de error alta para produccion.
- Sesgo por escritor: entrenado con solo 7 escritores y 100 lineas, por lo que la generalizacion a nuevos escritores es acotada.
- Riesgo de alucinacion: como modelo CTC de reconocimiento, puede producir secuencias erroneas o repetitivas en trazos ambiguos.
- Idioma: no disponible; no se documenta que idiomas o alfabetos cubre.
- Licencia MIT: permite uso comercial con atribucion, pero la model card no detalla mas restricciones.
- No es un modelo de lenguaje ni de proposito general: no soporta generacion de texto, chat, vision ni tool calling.
- Repositorio de tamano 0,0 GB con 0 descargas: estado experimental, sin validacion comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/cyttic/optionb-crnn-lc-augpre-hhdft-aug-human10bi-llmgen-50k-n100-o44-s43
- Checkpoint preentrenado: https://huggingface.co/cyttic/exp42-crnn-p0pre-aug-human10bi-hhdgeom-llmgen-50k
- Split HHD Option-B: https://huggingface.co/cyttic/hhd-optionb-split
- Paper / blog / repos adicionales: no disponible en la informacion proporcionada.
