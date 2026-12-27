# cyttic/optionb-crnn-lc-hhdonly-aug-n1000-o43-s44

## Resumen

`optionb-crnn-lc-hhdonly-aug-n1000-o43-s44` es un modelo de reconocimiento de escritura manuscrita a nivel de linea (line reader) desarrollado por el usuario cyttic. Se trata de una red CRNN (Convolutional Recurrent Neural Network) con decodificacion CTC, compuesta por 5 bloques convolucionales seguidos de una BiLSTM de 3 capas, siguiendo el diseno clasico de PyLaia. El modelo se entrena desde cero sobre el split HHD Option-B (`cyttic/hhd-optionb-split`) y corresponde a la ejecucion `lc_hhdonly_n1000_o43_s44`, con semilla 44.

Su relevancia reside en que forma parte de un estudio de curva de aprendizaje: se ha entrenado con solo 1000 lineas de texto procedentes de 77 escritores (subconjuntos anidados de escritores, SUBSET_SEED 43), lo que permite evaluar el rendimiento de una CRNN CTC en regimen de datos escasos. El checkpoint seleccionado corresponde a la mejor epoca (120) sobre el 20 % fijo de escritores de validacion, sin fase 2 de entrenamiento. Con 5.329.926 parametros, es un modelo ligero orientado a la lectura de lineas manuscritas, no a tareas generativas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CRNN CTC (5 bloques convolucionales + BiLSTM de 3 capas, estilo PyLaia) |
| Parametros totales | 5.329.926 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de vision, entrada de imagen de linea de texto) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponibles (entrenado sobre el dataset HHD, idioma de las transcripciones no especificado) |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura es una CRNN con decodificacion CTC: 5 bloques convolucionales que extraen caracteristicas de la imagen de la linea manuscrita, seguidos de una BiLSTM de 3 capas que modela la secuencia y una capa de salida CTC. El entrenamiento se realizo desde cero (no se indica inicializacion desde pesos preentrenados) sobre el split HHD Option-B, con 1000 lineas de entrenamiento procedentes de 77 escritores seleccionados mediante subconjuntos anidados con SUBSET_SEED 43. La mejor epoca fue la 120 sobre el 20 % fijo de escritores de validacion, y no se aplico fase 2.

El modelo incorpora aumentado de datos durante el entrenamiento (referenciado como `exp42_pinkas/pinkas_augment.py`). La evaluacion en test (955 lineas) se realizo con decodificacion greedy y entrada con contraste estirado (contrast-stretched input). No se detalla el numero total de tokens de texto ni la composicion completa del dataset, ni si hubo tecnicas de refinamiento como RLHF o DPO, algo poco habitual en este tipo de modelos de vision.

## Capacidades

- Reconocimiento de texto manuscrito a nivel de linea de texto (transcripcion imagen a secuencia de caracteres).
- Decodificacion CTC greedy para obtener la transcripcion final.
- Funcionamiento con entrada de imagen preprocesada mediante estirado de contraste.
- No es un modelo generativo de lenguaje: no realiza razonamiento, generacion de texto libre ni codigo.
- No se indica soporte de tool calling, function calling ni uso como agente.
- No se indican capacidades multilingues mas alla del idioma presente en las transcripciones del dataset HHD.
- Capacidades especiales (modo thinking, vision general, audio): no disponibles; la unica capacidad es la lectura de lineas manuscritas.

## Casos de uso

- Digitalizacion de archivos historicos manuscritos: el modelo puede transcribir lineas sueltas de documentos escaneados al estar especializado en lectura de lineas con decodificacion CTC, adecuado para repositorios con pocos datos etiquetados. Estima su utilidad a partir del CER de 0.0957 en el conjunto de test.
- Reconocimiento de formularios manuscritos: integrado en un pipeline que segmente lineas de un formulario y las pase una a una al modelo para obtener texto estructurado.
- Investigacion sobre curvas de aprendizaje en HTR (Handwritten Text Recognition): el checkpoint con 1000 lineas y 77 escritores sirve como punto de referencia para estudiar el efecto del volumen de datos en CRNN CTC.
- Prototipado rapido en entornos con recursos limitados: con 5,3 millones de parametros, puede ejecutarse en CPU o GPU de gama baja para validar ideas de reconocimiento de lineas antes de escalar a modelos mayores.
- Evaluacion comparativa de estrategias de aumentado: al incluir aumentado (`pinkas_augment.py`) y una configuracion concreta de semilla y subconjunto, permite reproducir y comparar variantes de entrenamiento.
- Clasificacion y transcripcion de anotaciones manuscritas en encuestas o cuadernos: util cuando el texto esta compuesto por lineas cortas y el vocabulario es acotado, dado el WER de 0.3984 que indica mayor dificultad a nivel de palabra.

## Benchmarks y rendimiento

Resultados publicados en la model card para el conjunto de test (955 lineas, decodificacion greedy, entrada con contraste estirado):

| Metrica | Valor |
|---|---|
| CER | 0.0957 |
| WER | 0.3984 |
| Epoca seleccionada | 120 (mejor sobre dev de escritores fijos, 20 %) |
| Lineas de entrenamiento | 1000 |
| Escritores de entrenamiento | 77 |
| Semilla | 44 |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la informacion disponible, ya que no aplican a este tipo de modelo.

## Requisitos de hardware

- VRAM estimada para inferencia: al tratarse de un modelo de 5,3 millones de parametros, la huella en memoria es muy baja; no se proporciona una cifra exacta, pero en precision FP32 los pesos ocupan aproximadamente 21 MB, por lo que cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: no se especifican; cualquier GPU consumer (por ejemplo, RTX 3060, RTX 4090) o incluso CPU es suficiente para inferencia.
- Cabe en GPU consumer: si, practicamente en cualquier GPU consumer e incluso en CPU.
- Opciones de despliegue: no se indican frameworks concretos; al estar en formato safetensors y seguir el estilo PyLaia, su despliegue estaria ligado a la libreria de entrenamiento utilizada por el autor, no disponible en la informacion proporcionada.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de modelos comparables en la informacion proporcionada. Se puede indicar que la categoria corresponde a modelos CRNN CTC para HTR de tipo PyLaia, pero no se aportan cifras de alternativas.

| Modelo | Parametros | Contexto | CER test | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| optionb-crnn-lc-hhdonly-aug-n1000-o43-s44 | 5.329.926 | no disponible | 0.0957 | MIT | Hugging Face (cyttic) |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Entrenado con solo 1000 lineas y 77 escritores: el modelo esta en regimen de datos escasos y su generalizacion a nuevos escritores o dominios no esta garantizada.
- El WER de 0.3984 es elevado, lo que indica que a nivel de palabra la transcripcion tiene errores frecuentes, aunque el CER sea moderado (0.0957).
- Posible sesgo hacia los estilos de escritura de los 77 escritores del subconjunto de entrenamiento y hacia el idioma y tipo de letra del dataset HHD.
- Riesgo de alucinacion en el sentido de que CTC puede producir transcripciones plausibles pero incorrectas, especialmente con entradas de baja calidad o fuera de distribucion.
- La evaluacion se hizo con entrada con contraste estirado; usar el modelo con otro preprocesado puede degradar el rendimiento.
- Licencia MIT: permite uso comercial, pero se recomienda revisar las condiciones del dataset de origen (HHD Option-B) y de los datos de entrenamiento antes de produccion.
- No hay informacion sobre idiomas soportados ni sobre el vocabulario de salida, lo que limita su uso fuera del dominio previsto.
- Repositorio con 0 descargas y 0 likes y creado recientemente: no hay evidencia de validacion externa por parte de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/cyttic/optionb-crnn-lc-hhdonly-aug-n1000-o43-s44
- Split de datos referenciado: `cyttic/hhd-optionb-split` (no se proporciona URL en la informacion disponible)
- Script de aumentado referenciado: `exp42_pinkas/pinkas_augment.py` (no se proporciona URL en la informacion disponible)
- Archivos del repositorio: model.safetensors, results.json, test_predictions.tsv, train logs
- Papers, blogs, repos y demos adicionales: no disponibles en la informacion proporcionada
