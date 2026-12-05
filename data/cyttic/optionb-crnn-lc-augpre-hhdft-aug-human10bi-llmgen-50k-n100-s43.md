# cyttic/optionb-crnn-lc-augpre-hhdft-aug-human10bi-llmgen-50k-n100-s43

## Resumen

El modelo `optionb-crnn-lc-augpre-hhdft-aug-human10bi-llmgen-50k-n100-s43`, publicado por el usuario `cyttic` en Hugging Face, es un reconocedor de lineas de texto manuscrito basado en una red neuronal convolucional recurrente (CRNN) con capa de salida CTC, al estilo de PyLaia. No es un modelo de lenguaje generativo pese a las siglas "llmgen" de su identificador: se trata de un modelo de vision especializado en transcripcion de escritura manual, entrenado sobre el split HHD Option-B del propio autor y con solo 100 lineas de entrenamiento procedentes de 11 escritores.

El modelo parte de un checkpoint previo (`cyttic/exp42-crnn-p0pre-aug-human10bi-hhdgeom-llmgen-50k`) y se ha afinado dentro de un experimento de curva de aprendizaje (*learning curve*) con semilla 43. Su interes es fundamentalmente metodologico: sirve para estudiar como se comporta una arquitectura CRNN cuando el volumen de datos supervisados es extremadamente reducido, y para validar pipelines de aumentacion de datos y preprocesado (contrast stretching) en tareas de reconocimiento de escritura.

Con 5.329.926 parametros totales, es un modelo muy ligero que puede ejecutarse en CPU o en GPUs de gama baja. Su alcance es acotado: un unico experimento reproducible con licencia MIT, sin pipeline declarado, sin idiomas especificados y sin descargas ni interacciones registradas en el momento de redactar esta ficha.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CRNN con CTC (5 bloques convolucionales + BiLSTM de 3 capas, estilo PyLaia) |
| Parametros totales | 5.329.926 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de vision, no secuencial de texto) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura combina un extractor de caracteristicas convolucional de cinco bloques con una pila de tres capas BiLSTM y una cabeza de decodificacion CTC, siguiendo el esquema clasico de PyLaia para reconocimiento de lineas de texto manuscrito. La entrada se procesa con *contrast stretching* en el momento de test, y durante el entrenamiento se aplica aumentacion de datos mediante el modulo `exp42_pinkas/pinkas_augment.py` del autor.

El entrenamiento se realizo sobre el split HHD Option-B (`cyttic/hhd-optionb-split`), en la ejecucion `lc_wgsaug_n100_s43` con semilla 43, partiendo del checkpoint `cyttic/exp42-crnn-p0pre-aug-human10bi-hhdgeom-llmgen-50k`. El conjunto de entrenamiento consta de solo 100 lineas de 11 escritores, seleccionadas mediante subconjuntos anidados de escritores con `SUBSET_SEED 42`. La mejor epoca fue la 23, evaluada sobre un 20 % fijo de escritores de desarrollo, sin fase 2 de entrenamiento. No se documenta el numero total de tokens ni la composicion completa del dataset, ni si hubo etapas de RLHF o DPO (no aplicables a un modelo CTC de reconocimiento).

## Capacidades

- Reconocimiento de texto manuscrito a nivel de linea (transcripcion de imagenes de lineas a secuencias de caracteres).
- Decodificacion CTC en modo greedy, con entrada preprocesada mediante contrast stretching.
- Entrenamiento con aumentacion de datos activada, lo que aporta cierta robustez a variaciones de estilo de escritura.
- No dispone de soporte de tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- No se documentan capacidades multilingues; los idiomas soportados figuran como no disponibles.
- No dispone de modo thinking, vision general, audio ni otras capacidades especiales mas alla del reconocimiento de escritura.

## Casos de uso

- Investigacion sobre curvas de aprendizaje en reconocimiento de escritura: el modelo permite reproducir el experimento con 100 lineas y 11 escritores para estudiar el efecto del tamano del conjunto de entrenamiento en el CER.
- Evaluacion de pipelines de aumentacion de datos: sirve como referencia para medir el impacto de `pinkas_augment.py` frente a entrenamientos sin aumentacion en el mismo split.
- Digitalizacion de archivos historicos a pequena escala: util para prototipar la transcripcion de lineas manuscritas cuando solo se dispone de un conjunto anotado muy reducido.
- Baseline ligero en entornos con recursos limitados: con 5,3 millones de parametros puede ejecutarse en CPU, lo que facilita pruebas rapidas en portatiles o contenedores sin GPU.
- Validacion de preprocesado de imagen: el uso de contrast stretching en test permite experimentar con normalizacion de entrada en tareas de OCR manuscrito.
- Reproducibilidad de experimentos academicos: al publicarse pesos, `results.json`, `test_predictions.tsv` y logs de entrenamiento, se puede auditar el resultado (CER 0,1193 y WER 0,4888 sobre 955 lineas de test) y comparar contra variantes del mismo autor.

## Benchmarks y rendimiento

Los unicos resultados publicados en la informacion disponible son los del conjunto de test del propio autor (955 lineas, decodificacion greedy, entrada con contrast stretching):

| Metrica | Valor |
|---|---|
| CER (test) | 0,1193 |
| WER (test) | 0,4888 |
| Mejor epoca | 23 |
| Lineas de entrenamiento | 100 (11 escritores) |

No se han publicado resultados comparativos con otros modelos (MMLU, HumanEval, GSM8K u otros) en la informacion disponible, ya que no son benchmarks aplicables a este tipo de modelo.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en precision completa, dado el tamano de 5,3 millones de parametros; no se dispone de cifras oficiales de cuantizacion.
- GPU recomendadas: cualquier GPU consumer moderna es suficiente; tambien es viable en CPU.
- Cabe en cualquier GPU consumer (GTX 1060, RTX 3060, RTX 4090, etc.) y en entornos sin GPU.
- Opciones de despliegue: no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI; al ser un modelo CRNN de vision, requeriria un servidor de inferencia propio (por ejemplo, PyTorch o PyLaia) y no los runners habituales de LLM.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| optionb-crnn-lc-augpre-hhdft-aug-human10bi-llmgen-50k-n100-s43 | 5.329.926 | no aplica | CER 0,1193 / WER 0,4888 (test propio) | MIT | Hugging Face |
| cyttic/exp42-crnn-p0pre-aug-human10bi-hhdgeom-llmgen-50k (checkpoint base) | no disponible | no aplica | no disponible | no disponible | Hugging Face |
| Otros modelos CRNN CTC de PyLaia | no disponible | no aplica | no disponible | variable | Hugging Face / repositorios PyLaia |

No se dispone de datos suficientes para una comparativa cuantitativa con alternativas de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- Entrenado con solo 100 lineas de 11 escritores: la generalizacion a escritores no vistos es limitada, como refleja el WER de 0,4888.
- El CER de 0,1193 corresponde al conjunto de test del propio autor; no hay validacion externa independiente.
- No se documentan sesgos conocidos, pero el reducido numero de escritores puede introducir sesgo hacia sus estilos de escritura.
- Riesgo de alucinacion presente en la decodificacion CTC: el modelo puede generar caracteres plausibles no presentes en la imagen.
- Idiomas soportados no disponibles; no se garantiza cobertura multilingue.
- Licencia MIT: permite uso comercial, pero el autor no ofrece garantias sobre el rendimiento en produccion.
- Sin pipeline declarado ni descargas registradas: el soporte de la comunidad es practicamente nulo.
- No es un modelo de lenguaje: no debe emplearse para generacion de texto, razonamiento ni tareas de chat.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/cyttic/optionb-crnn-lc-augpre-hhdft-aug-human10bi-llmgen-50k-n100-s43
- Checkpoint base: https://huggingface.co/cyttic/exp42-crnn-p0pre-aug-human10bi-hhdgeom-llmgen-50k
- Split de datos: https://huggingface.co/cyttic/hhd-optionb-split
