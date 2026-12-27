# cyttic/optionb-crnn-lc-hhdonly-aug-n100-fixed70-s44

## Resumen

`optionb-crnn-lc-hhdonly-aug-n100-fixed70-s44` es un modelo de reconocimiento de texto manuscrito a nivel de linea (line-level handwritten text recognition) desarrollado por el usuario cyttic. Se trata de una red neuronal recurrente convolucional (CRNN) entrenada con la funcion de perdida CTC, siguiendo el esquema clasico del framework PyLaia: cinco bloques convolucionales seguidos de una BiLSTM de tres capas que decodifica la secuencia de caracteres.

El modelo no es un modelo de lenguaje generativo, sino un reconocedor de escritura manuscrita entrenado desde cero sobre el split HHD Option-B (`cyttic/hhd-optionb-split`). Forma parte de un estudio de curva de aprendizaje: el experimento `lc_hhdonly_n100_fixed70_s44` usa tan solo 100 lineas de entrenamiento procedentes de 11 escritores (subconjuntos anidados de escritores con `SUBSET_SEED 42`) y un calendario fijo de 70 epocas. Sobre el conjunto de test de 955 lineas obtiene un CER de 0,2416 y un WER de 0,7865 con decodificacion greedy y entrada con contraste estirado.

Su relevancia es experimental: sirve como punto de referencia en regimen de bajos datos (low-resource) para evaluar cuanto texto manuscrito necesita una CRNN-CTC para generalizar, y documenta de forma reproducible el efecto de la aumentacion en tiempo de entrenamiento y del tamano del conjunto de entrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CRNN CTC tipo PyLaia: 5 bloques convolucionales + BiLSTM de 3 capas + cabeza de clasificacion con CTC |
| Parametros totales | 5.329.926 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de reconocimiento de lineas, no autoregresivo) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; no se publican versiones cuantizadas) |
| Idiomas soportados | no disponible (entrenado sobre datos HHD; el alfabeto depende del corpus) |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura es una CRNN clasica de reconocimiento de linea: cinco bloques convolucionales que extraen caracteristicas 2D de la imagen de la linea manuscrita, seguidos de una BiLSTM de tres capas que modela la secuencia y una capa de salida entrenada con perdida CTC, sin necesidad de segmentacion a nivel de caracter. El modelo se entrena desde cero (no fine-tuning), con aumentacion activada mediante `exp42_pinkas/pinkas_augment.py`.

El entrenamiento usa 100 lineas de 11 escritores del split HHD Option-B, con subconjuntos anidados de escritores (`SUBSET_SEED 42`) y un calendario fijo de 70 epocas, evaluando el modelo final sin usar los escritores de desarrollo. Los hiperparametros concretos (learning rate, optimizador, tamano de batch, resolucion de entrada) no estan disponibles en la informacion proporcionada. El repositorio incluye `model.safetensors`, `results.json`, `test_predictions.tsv` y los logs de entrenamiento.

## Capacidades

- Reconocimiento de texto manuscrito a nivel de linea (transcripcion de imagenes de lineas a secuencia de caracteres).
- Decodificacion CTC greedy sobre la salida de la BiLSTM.
- Funcionamiento en regimen de bajos datos: entrenado con solo 100 lineas y 11 escritores.
- Entrenado con aumentacion de datos en tiempo de entrenamiento (script `pinkas_augment.py`).
- No soporta tool calling, agentes, razonamiento multi-paso ni generacion de texto libre.
- No dispone de modo thinking, vision general ni capacidades de audio.
- Capacidades multilingues: no disponible.

## Casos de uso

- Investigacion en reconocimiento de escritura manuscrita con pocos datos: el modelo sirve como punto de referencia para medir el CER/WER alcanzable con 100 lineas de entrenamiento frente a modelos entrenados con el corpus completo.
- Reproduccion de experimentos de curva de aprendizaje: los archivos `results.json` y los logs permiten replicar y comparar el efecto de ampliar el numero de escritores o lineas.
- Evaluacion de tecnicas de aumentacion: al estar entrenado con aumentacion activada, permite comparar contra variantes sin aumentacion en el mismo split HHD Option-B.
- Transcripcion de lineas manuscritas en entornos controlados: util para procesar lineas de formularios o documentos historicos cuando el dominio coincide con el corpus HHD.
- Base para fine-tuning en dominios especificos: el checkpoint puede inicializar modelos CRNN-CTC adaptados a otras colecciones de escritura manuscrita.
- Analisis de errores por caracter y palabra: `test_predictions.tsv` facilita estudiar confusiones tipicas y disenar post-procesado o correccion ortografica.
- Validacion de pipelines de OCR manuscrito: permite probar infraestructura de inferencia (preprocesado, contraste estirado, decodificacion greedy) antes de escalar a modelos mayores.

## Benchmarks y rendimiento

| Metrica | Valor | Conjunto | Modo de decodificacion |
|---|---|---|---|
| CER | 0,2416 | Test HHD Option-B (955 lineas) | Greedy, entrada con contraste estirado |
| WER | 0,7865 | Test HHD Option-B (955 lineas) | Greedy, entrada con contraste estirado |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la informacion disponible; no son aplicables a un modelo de reconocimiento de texto manuscrito.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en precision completa (5,3 M de parametros en float32 ocupan aproximadamente 21 MB de pesos; el consumo dominante es la activacion de los mapas convolucionales y la secuencia de la BiLSTM).
- GPU recomendadas: cualquier GPU con al menos 1-2 GB de VRAM es suficiente; no requiere A100, H100 ni tarjetas de gama alta.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU consumer (GTX 1050, RTX 2060, RTX 3060, RTX 4090) e incluso en CPU para lotes pequenos.
- Opciones de despliegue: al ser un modelo PyLaia/CRNN con pesos en safetensors, el despliegue natural es mediante PyTorch; no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI (no aplicables a este tipo de modelo).
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Tipo | Contexto | CER (referencia) | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| este modelo (cyttic/optionb-crnn-lc-hhdonly-aug-n100-fixed70-s44) | 5.329.926 | CRNN CTC (PyLaia) | no aplica | 0,2416 en test HHD (955 lineas) | MIT | Hugging Face |
| Modelos PyLaia completos sobre HHD | no disponible | CRNN CTC | no aplica | no disponible | no disponible | no disponible |
| Modelos transformer de HTR (p. ej. TrOCR, Kraken) | no disponible | transformer | no aplica | no disponible | no disponible | no disponible |

No se dispone de datos comparativos publicados de alternativas concretas en la informacion proporcionada; la comparativa detallada con modelos de HTR de referencia queda como no disponible.

## Limitaciones y advertencias

- Rendimiento limitado por diseno: entrenado con solo 100 lineas y 11 escritores, el CER de 0,2416 y el WER de 0,7865 indican una tasa de error alta para uso en produccion sin fine-tuning adicional.
- Riesgo de sobreajuste al dominio del corpus HHD y a los 11 escritores del subconjunto; la generalizacion a otros escritores o dominios no esta documentada.
- El WER (0,7865) es especialmente elevado, lo que sugiere que la mayoria de palabras contienen al menos un error de caracter.
- No se especifican los idiomas ni el alfabeto soportados; el modelo depende del vocabulario del corpus HHD.
- Sensibilidad al preprocesado: los resultados reportados corresponden a entrada con contraste estirado y decodificacion greedy; otros preprocesados pueden degradar el CER.
- Licencia MIT: permite uso comercial y modificacion con atribucion, pero el autor no ofrece garantias sobre el rendimiento en produccion.
- No es un modelo generativo: no debe usarse para tareas de lenguaje, razonamiento o generacion de codigo.
- Sin resultados de benchmarks externos ni validacion independiente; los numeros provienen unicamente de la model card del autor.

## Enlaces

- Hugging Face: https://huggingface.co/cyttic/optionb-crnn-lc-hhdonly-aug-n100-fixed70-s44
- Split de datos referenciado: cyttic/hhd-optionb-split (repositorio de Hugging Face del mismo autor)
- No se han encontrado papers, blogs, repositorios de codigo ni demos adicionales en la informacion disponible.
