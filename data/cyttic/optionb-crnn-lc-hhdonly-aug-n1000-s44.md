# cyttic/optionb-crnn-lc-hhdonly-aug-n1000-s44

## Resumen

El modelo `optionb-crnn-lc-hhdonly-aug-n1000-s44`, publicado por el usuario cyttic en Hugging Face, es un reconocedor de lineas de texto manuscrito (line reader) basado en una arquitectura CRNN con funcion de perdida CTC, al estilo de PyLaia. Concretamente, combina cinco bloques convolucionales para la extraccion de caracteristicas visuales con una red BiLSTM de tres capas que modela la secuencia temporal antes de la decodificacion CTC. Cuenta con 5.329.926 parametros y se distribuye en formato safetensors bajo licencia MIT.

El modelo forma parte de un experimento de curva de aprendizaje (learning curve) sobre el conjunto de datos HHD en su particion "Option-B", identificado como `cyttic/hhd-optionb-split`. La ejecucion concreta, `lc_hhdonly_n1000_s44` con semilla 44, se entreno desde cero unicamente con 1000 lineas de entrenamiento procedentes de 74 escritores, seleccionados mediante subconjuntos anidados de escritores (SUBSET_SEED 42). El mejor epoch fue el 67, evaluado sobre un 20 % fijo de escritores de desarrollo, sin una segunda fase de entrenamiento.

Su relevancia es acotada y de caracter experimental: no es un modelo de lenguaje generalista ni compite en tareas de generacion de texto, sino una pieza de investigacion orientada al reconocimiento optico de escritura manuscrita (HTR) en regimen de pocos datos. Sirve para estudiar como escala el rendimiento de un CRNN cuando se limita drasticamente el volumen de lineas de entrenamiento, y proporciona predicciones de test y registros de entrenamiento junto con los pesos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CRNN con CTC (5 bloques convolucionales + BiLSTM de 3 capas, estilo PyLaia) |
| Parametros totales | 5.329.926 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de vision/secuencia, no de contexto textual) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura es una red neuronal convolucional recurrente (CRNN) con decodificacion CTC. La parte convolucional consta de cinco bloques que reducen progresivamente la resolucion espacial de la imagen de linea de texto y extraen mapas de caracteristicas; a continuacion, una BiLSTM de tres capas modela la secuencia resultante en ambas direcciones, y la salida se decodifica mediante CTC para producir la transcripcion de caracteres. Este diseno es el habitual en la libreria PyLaia para reconocimiento de texto manuscrito.

El entrenamiento se realizo desde cero sobre la particion HHD Option-B (`cyttic/hhd-optionb-split`), en la ejecucion `lc_hhdonly_n1000_s44` con semilla 44. El conjunto de entrenamiento se limito a 1000 lineas de 74 escritores, elegidos mediante subconjuntos anidados de escritores con SUBSET_SEED 42. Se reservo un 20 % fijo de escritores para desarrollo y se selecciono el mejor epoch (67) sobre esa particion, sin fase 2. Se aplico aumento de datos en tiempo de entrenamiento mediante el script `exp42_pinkas/pinkas_augment.py`. No se especifican en la informacion disponible el numero total de tokens ni la composicion completa del dataset, ni si se emplearon tecnicas de RLHF o DPO (no aplicables a un modelo HTR).

## Capacidades

- Reconocimiento de lineas de texto manuscrito (HTR): transcribe imagenes de lineas manuscritas a texto mediante decodificacion CTC.
- Extraccion de caracteristicas visuales y modelado secuencial: los bloques convolucionales y la BiLSTM procesan la imagen de linea completa.
- Decodificacion greedy: las predicciones de test se generaron con decodificacion greedy sobre entrada con contraste estirado (contrast-stretched input).
- Aumento de datos en entrenamiento: el modelo se entreno con el pipeline de augmentacion `exp42_pinkas/pinkas_augment.py`.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponibles (no se especifican idiomas).
- Capacidades especiales (thinking mode, vision general, audio): no disponible; la unica modalidad es imagen de linea manuscrita.

## Casos de uso

- Investigacion en curvas de aprendizaje para HTR: el modelo permite analizar como evoluciona el CER/WER de un CRNN al variar el numero de lineas de entrenamiento (aqui, 1000 lineas de 74 escritores), sirviendo de punto de referencia en estudios de eficiencia de datos.
- Reconocimiento de manuscritos historicos en proyectos de digitalizacion: puede emplearse como componente de transcripcion de lineas en pipelines de archivos y bibliotecas, aunque su CER de 0.1036 en test limita su uso a entornos con revision humana.
- Baseline para comparacion de arquitecturas y aumentos de datos: al estar entrenado con un pipeline de augmentacion concreto (`pinkas_augment.py`), sirve para medir el efecto de tecnicas de aumento frente a variantes sin aumento.
- Prototipado de sistemas de lectura de formularios y notas manuscritas: integrable en un pipeline que segmente lineas y las pase al CRNN para obtener transcripciones, con validacion posterior.
- Experimentacion con decodificacion CTC: permite probar estrategias de decodificacion (greedy frente a beam search) y preprocesado de imagen (contrast stretching) sobre los mismos pesos.
- Docencia y reproduccion de experimentos: al incluir `results.json`, `test_predictions.tsv` y los registros de entrenamiento, facilita la reproduccion y el analisis del comportamiento del modelo en un entorno controlado.

## Benchmarks y rendimiento

Los unicos datos de rendimiento publicados en la informacion disponible son los del conjunto de test (955 lineas, decodificacion greedy, entrada con contraste estirado):

| Metrica | Valor |
|---|---|
| CER (Character Error Rate) | 0.1036 |
| WER (Word Error Rate) | 0.4239 |
| Lineas de test | 955 |
| Mejor epoch (dev) | 67 |
| Lineas de entrenamiento | 1000 (74 escritores) |

No se han publicado resultados comparativos con otros modelos (MMLU, HumanEval, GSM8K u otros) en la informacion disponible, ya que no son benchmarks aplicables a un modelo HTR.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 5,33 millones de parametros el modelo es muy ligero y cabe holgadamente en cualquier GPU consumer (el peso en precision FP32 ronda los 21 MB).
- GPU recomendadas: cualquier GPU con al menos unos pocos GB de VRAM; no se especifican modelos concretos (A100, H100, RTX 4090) en la informacion disponible.
- Cabe en GPU consumer: si, practicamente en cualquier GPU consumer moderna e incluso en CPU para inferencia por lotes pequenos.
- Opciones de despliegue: no disponible; al ser un CRNN estilo PyLaia, el despliegue tipico seria mediante la propia libreria PyLaia o un runtime de PyTorch, no mediante vLLM, llama.cpp u Ollama (no aplicables a esta arquitectura).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye modelos comparables de la misma categoria (CRNN CTC para HTR) ni sus metricas, por lo que no es posible establecer una comparativa con datos verificables.

## Limitaciones y advertencias

- Rendimiento limitado: el CER de 0.1036 y, sobre todo, el WER de 0.4239 indican una tasa de error elevada a nivel de palabra, lo que hace necesario un paso de revision humana en aplicaciones reales.
- Entrenamiento con pocos datos: solo 1000 lineas de 74 escritores, lo que reduce la generalizacion a escritores y estilos no vistos.
- Sesgos conocidos: no disponibles; al entrenarse sobre un subconjunto pequeno de escritores del corpus HHD, es probable que herede sesgos de ese corpus, pero no se documentan.
- Riesgo de alucinacion: no aplicable en el sentido de los modelos generativos, pero la decodificacion CTC puede producir transcripciones incorrectas o caracteres espurios en lineas de baja calidad.
- Limitaciones de contexto o idioma: no se especifican idiomas soportados; el alcance linguistico queda determinado por el corpus HHD, no documentado en la ficha.
- Restricciones de licencia: licencia MIT, que permite uso comercial y modificacion con atribucion; no se indican restricciones adicionales.
- Caveats para produccion: el modelo se presenta como un experimento de curva de aprendizaje, no como un sistema listo para produccion; no hay informacion sobre cuantizacion, latencia ni despliegue, y el repositorio tiene 0 descargas y 0 likes, sin validacion externa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/cyttic/optionb-crnn-lc-hhdonly-aug-n1000-s44
- Particion del dataset: https://huggingface.co/cyttic/hhd-optionb-split (referenciada en la model card)
- Script de aumento de datos: `exp42_pinkas/pinkas_augment.py` (referenciado en la model card; no se proporciona URL)
- Paper, blog, repositorio o demo adicionales: no disponibles en la informacion proporcionada.
