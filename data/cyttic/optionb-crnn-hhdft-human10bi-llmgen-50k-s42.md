# cyttic/optionb-crnn-hhdft-human10bi-llmgen-50k-s42

## Resumen

optionb-crnn-hhdft-human10bi-llmgen-50k-s42 es un modelo de reconocimiento optico de escritura manuscrita (HTR, *handwritten text recognition*) desarrollado por el usuario cyttic. No es un modelo de lenguaje: se trata de una red neuronal convolucional recurrente (CRNN) con capa de salida CTC, disenada para leer lineas de texto manuscrito y transcribirlas a caracteres. Su arquitectura sigue el estilo PyLaia: cinco bloques convolucionales para extraer caracteristicas de la imagen de entrada seguidos de una BiLSTM de tres capas que modela la secuencia temporal antes de la decodificacion CTC.

El modelo se ha entrenado sobre el split HHD Option-B (repositorio `cyttic/hhd-optionb-split`) y parte de un modelo preentrenado del mismo autor (`cyttic/exp42-crnn-p0pre-human10bi-hhdgeom-llmgen-50k`). El entrenamiento se realizo en dos fases: una primera con el 80 % de los escritores del conjunto de entrenamiento y una segunda de ajuste fino sobre las 4821 lineas completas. Con 5.329.926 parametros, es un modelo muy ligero, adecuado para despliegue en CPU o GPU de gama baja.

Su relevancia es acotada: se publica como artefacto de investigacion reproducible (semilla 42, resultados y predicciones incluidas en el repositorio) para tareas de transcripcion de manuscritos, no como modelo de proposito general. No tiene descargas ni likes en el momento de la consulta, lo que refleja su caracter experimental.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CRNN con CTC (5 bloques convolucionales + BiLSTM de 3 capas, estilo PyLaia) |
| Parametros totales | 5.329.926 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo de vision sobre imagen de linea, no secuencial de texto) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura es una CRNN clasica para HTR: cinco bloques convolucionales que procesan la imagen de la linea de texto y producen una secuencia de mapas de caracteristicas, seguidos de una BiLSTM de tres capas que captura dependencias contextuales en ambas direcciones y una capa lineal con decodificacion CTC. Este diseno es el habitual en la familia PyLaia y permite alinear secuencias de imagen y texto sin segmentacion explicita de caracteres.

El entrenamiento se estructura en dos fases sobre el split HHD Option-B. La fase 1 entrena con el 80 % de los escritores del conjunto de train y selecciona la mejor epoca (46) evaluando sobre el 20 % restante de escritores, lo que mide generalizacion a escritores no vistos. La fase 2 ajusta durante 46 epocas sobre las 4821 lineas completas de entrenamiento. El modelo parte de un preentrenamiento previo del mismo autor. No se detalla en la informacion disponible el numero de tokens, la composicion exacta del dataset ni si se aplicaron tecnicas de aumento de datos mas alla del contraste aplicado en la entrada en test.

## Capacidades

- Transcripcion de lineas de texto manuscrito a texto digital (reconocimiento de caracteres sobre imagen).
- Decodificacion CTC en modo greedy, tal como se reporta en la evaluacion.
- Funcionamiento sobre imagenes con contraste estirado (*contrast-stretched input*), segun la configuracion de test reportada.
- Generalizacion a escritores no vistos parcialmente, dado el esquema de validacion por escritor de la fase 1.
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso.
- No dispone de capacidades multilingues declaradas ni de modo thinking.
- No procesa audio ni texto generativo; su entrada es exclusivamente imagen.

## Casos de uso

- Digitalizacion de archivos historicos: el modelo transcribe lineas manuscritas escaneadas, lo que permite indexar y buscar en colecciones documentales sin transcripcion manual.
- Procesamiento por lotes de formularios manuscritos: al ser un modelo de 5,3 M de parametros, puede ejecutarse sobre miles de lineas en CPU en pipelines de digitalizacion masiva.
- Preprocesado para OCR de documentos mixtos: se puede encadenar tras un detector de lineas de texto para separar el flujo manuscrito del impreso.
- Investigacion en HTR: el repositorio incluye `results.json`, `test_predictions.tsv` y logs de entrenamiento, lo que facilita la reproducibilidad y la comparacion con otras arquitecturas CRNN.
- Correccion asistida de transcripciones: las predicciones con CER del 7,53 % pueden servir como borrador que un revisor humano valida, reduciendo el coste frente a la transcripcion desde cero.
- Despliegue en entornos con recursos limitados: su tamano reducido permite inferencia en dispositivos sin GPU dedicada, util para digitalizacion en campo o en archivos con infraestructura modesta.

## Benchmarks y rendimiento

Los unicos resultados publicados en la informacion disponible son los del conjunto de test del split HHD Option-B (955 lineas, decodificacion greedy, entrada con contraste estirado):

| Metrica | Valor |
|---|---|
| CER (Character Error Rate) | 0,0753 |
| WER (Word Error Rate) | 0,3220 |

No se han publicado resultados comparativos con otros modelos (MMLU, HumanEval, GSM8K u otros) en la informacion disponible, ya que no son benchmarks aplicables a un modelo HTR.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB con pesos en precision completa, dado el tamano de 5,3 M de parametros; cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: cualquier GPU con al menos 2 GB de memoria; tambien funciona en CPU para inferencia por lotes.
- Cabe en GPU consumer: si, en practicamente cualquier modelo (GTX 1050, RTX 3060, RTX 4090, etc.).
- Opciones de despliegue: al ser un modelo PyTorch con pesos safetensors, requiere cargarlo con la libreria del autor o con PyTorch directamente; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | CER reportado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| optionb-crnn-hhdft-human10bi-llmgen-50k-s42 | 5,3 M | no aplica | 0,0753 (test HHD Option-B) | MIT | Hugging Face |
| Modelos CRNN PyLaia genericos | no disponible | no aplica | no disponible | variable | no disponible |
| Modelos HTR basados en transformers (p. ej. TrOCR) | no disponible | no aplica | no disponible | variable | no disponible |

No se dispone de datos de benchmarks comparables en la informacion proporcionada para establecer una comparacion cuantitativa con alternativas.

## Limitaciones y advertencias

- Modelo especializado exclusivamente en HTR; no sirve para generacion de texto, codigo, matematicas ni tareas de lenguaje general.
- El CER del 7,53 % y el WER del 32,20 % implican un volumen notable de errores a nivel de palabra; en produccion requerira revision humana o un modelo de correccion posterior.
- Los resultados se han medido sobre un unico split (HHD Option-B) y con una configuracion concreta de preprocesado (contraste estirado); el rendimiento puede degradarse con otras fuentes, idiomas o calidades de escaneo.
- No se declaran idiomas soportados, por lo que no hay garantia de cobertura linguistica fuera del dataset de entrenamiento.
- Riesgo de sesgo hacia los estilos de escritura presentes en el corpus HHD; la validacion por escritor mitiga parcialmente este problema, pero no lo elimina.
- Licencia MIT: permite uso comercial y modificacion, pero el autor no ofrece garantias ni soporte.
- Repositorio sin descargas ni validacion externa en el momento de la consulta; tratarlo como artefacto experimental y validar antes de integrarlo en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/cyttic/optionb-crnn-hhdft-human10bi-llmgen-50k-s42
- Split de datos: https://huggingface.co/cyttic/hhd-optionb-split
- Modelo preentrenado base: https://huggingface.co/cyttic/exp42-crnn-p0pre-human10bi-hhdgeom-llmgen-50k
