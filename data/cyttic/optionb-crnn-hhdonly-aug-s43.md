# cyttic/optionb-crnn-hhdonly-aug-s43

## Resumen

optionb-crnn-hhdonly-aug-s43 es un modelo de reconocimiento optico de escritura manuscrita (HTR, *handwritten text recognition*) para lineas de texto, desarrollado por el usuario cyttic. Se trata de una red neuronal convolucional recurrente (CRNN) con una cabeza CTC, construida al estilo de PyLaia: cinco bloques convolucionales seguidos de una BiLSTM de tres capas. El modelo se ha entrenado desde cero sobre el split Option-B del conjunto de datos HHD (`cyttic/hhd-optionb-split`), con la semilla 43 y con aumento de datos activado.

El modelo resuelve el problema de transcribir imagenes de lineas manuscritas a texto, una tarea clasica en digitalizacion de archivos historicos y documentos administrativos. No es un modelo de lenguaje generativo: no produce texto libre ni mantiene conversaciones, sino que emite una secuencia de caracteres alineada con la imagen de entrada mediante decodificacion CTC voraz.

Con 5.329.926 parametros (unos 5,3 millones), es un modelo muy compacto, adecuado para inferencia en CPU y para despliegues de bajo coste. Su relevancia es acotada: se trata de un artefacto de investigacion especifico de un experimento concreto, no de un modelo de proposito general. La licencia MIT facilita su reutilizacion, pero no se documentan idiomas soportados ni detalles del conjunto HHD mas alla de lo que indica la model card.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CRNN (5 bloques convolucionales + BiLSTM de 3 capas) con cabeza CTC, estilo PyLaia |
| Parametros totales | 5.329.926 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (depende de la longitud de la linea de imagen de entrada) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (repo con model.safetensors, results.json, test_predictions.tsv y logs de entrenamiento) |

## Arquitectura y entrenamiento

La arquitectura es una CRNN clasica de reconocimiento de lineas: cinco bloques convolucionales que extraen caracteristicas visuales de la imagen de la linea, seguidos de una BiLSTM de tres capas que modela la secuencia temporal y una capa de salida con funcion de perdida CTC. Esta disposicion es la habitual en la libreria PyLaia para HTR y permite alinear secuencias de longitud variable sin segmentacion previa a nivel de caracter.

El entrenamiento se realizo desde cero en dos fases sobre el split Option-B del conjunto HHD. En la fase 1 se utilizo el 80 % de los escritores del conjunto de entrenamiento, seleccionando la mejor epoca (117) sobre el 20 % restante de escritores. En la fase 2 se entrenaron 117 epocas sobre la totalidad de las 4821 lineas de entrenamiento. Se aplico aumento de datos en tiempo de entrenamiento mediante el script `exp42_pinkas/pinkas_augment.py`. La evaluacion en test (955 lineas, decodificacion voraz, entrada con contraste estirado) arroja un CER de 0,0722 y un WER de 0,3084. No se documentan detalles sobre el numero total de tokens de entrenamiento ni sobre el uso de RLHF o DPO, que no aplican a este tipo de modelo.

## Capacidades

- Reconocimiento de texto manuscrito en imagenes de lineas completas, con salida de secuencia de caracteres mediante CTC.
- Transcripcion a nivel de caracter con CER de 0,0722 en el conjunto de test declarado.
- Manejo de lineas de longitud variable gracias a la capa CTC, sin necesidad de segmentacion previa.
- Robustez parcial a variaciones de contraste, ya que la evaluacion se realizo con entrada de contraste estirado.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- No dispone de capacidades multilingues documentadas.
- No dispone de modo thinking, vision general, audio ni otras capacidades especiales mas alla del HTR.

## Casos de uso

- Digitalizacion de archivos historicos: el modelo transcribe lineas manuscritas escaneadas y puede integrarse en un pipeline de preservacion documental junto con un detector de lineas previo; su tamano reducido permite procesar grandes volumenes en CPU.
- Lectura de formularios manuscritos: en entornos administrativos o bancarios, puede extraer el contenido textual de campos de lineas manuscritas tras un recorte por region, con la ventaja de que la licencia MIT permite uso comercial sin restricciones.
- Reconocimiento de notas y apuntes: util para aplicaciones de digitalizacion personal que convierten fotos de cuadernos en texto editable, siempre que el dominio de escritura sea similar al del conjunto HHD.
- Preprocesado para busqueda documental: la transcripcion generada puede indexarse en motores de busqueda de texto completo para archivos escaneados, habilitando busqueda por contenido en colecciones manuscritas.
- Evaluacion comparativa de arquitecturas HTR: al ser un artefacto reproducible (semilla 43, split publico, logs incluidos), sirve como linea base para comparar variantes de CRNN o de aumento de datos en investigacion.
- Despliegue en dispositivos de borde: con 5,3 millones de parametros, el modelo puede ejecutarse en CPUs modestas o en sistemas embebidos para digitalizacion offline, sin necesidad de GPU.
- Generacion de datos de entrenamiento sinteticos: las predicciones del modelo sobre imagenes sin etiquetar pueden servir para preetiquetar y acelerar la anotacion de nuevos corpus HTR.

## Benchmarks y rendimiento

Los unicos resultados publicados en la informacion disponible son los del conjunto de test del split Option-B (955 lineas, decodificacion voraz, entrada con contraste estirado):

| Metrica | Valor |
|---|---|
| CER (test) | 0,0722 |
| WER (test) | 0,3084 |

No se han publicado resultados comparativos con otros modelos (MMLU, HumanEval, GSM8K u otros) en la informacion disponible, ya que no son benchmarks aplicables a un modelo HTR.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en precision completa, dado el tamano de 5,3 millones de parametros; cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: no requiere GPU; funciona en CPU. Cualquier GPU consumer (por ejemplo, GTX 1650, RTX 3060) es mas que suficiente si se desea acelerar el procesamiento por lotes.
- Cabe en GPU consumer: si, en practicamente cualquier modelo, e incluso en sistemas embebidos.
- Opciones de despliegue: al ser un modelo PyTorch con pesos safetensors, puede servirse con PyTorch nativo o con librerias HTR como PyLaia; no se documenta soporte para vLLM, llama.cpp, Ollama o TGI, que no son adecuados para esta arquitectura.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye datos de otros modelos HTR comparables (por ejemplo, variantes de PyLaia, Kraken o TrOCR) con los que contrastar parametros, contexto, rendimiento o licencia.

## Limitaciones y advertencias

- El modelo esta especializado exclusivamente en lineas manuscritas del dominio HHD Option-B; su rendimiento fuera de ese dominio (otras escrituras, idiomas o tipos de documento) no esta documentado y probablemente degrade de forma significativa.
- No se especifican los idiomas soportados; la model card no indica el idioma o idiomas del conjunto de entrenamiento.
- Riesgo de alucinacion inherente a los modelos CTC: pueden emitir caracteres espurios o saltarse trazos ambiguos, especialmente en lineas con ruido o baja calidad de escaneo.
- El WER de 0,3084 indica que aproximadamente una de cada tres palabras del test no se transcribe correctamente; para produccion con requisitos altos se recomienda postprocesado o verificacion humana.
- La evaluacion se realizo con decodificacion voraz y entrada con contraste estirado; no se documenta el comportamiento con otras estrategias de decodificacion ni con imagenes sin ese preprocesado.
- Restricciones de licencia: la licencia MIT permite uso comercial y modificacion, pero el autor no ofrece garantias ni soporte; conviene verificar las condiciones del conjunto de datos HHD subyacente antes de un uso comercial.
- Es un artefacto de investigacion de un experimento concreto (semilla 43), sin mantenimiento ni versionado posteriores documentados; la fecha de creacion indicada (2026-12-04) debe tratarse con cautela.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/cyttic/optionb-crnn-hhdonly-aug-s43
- Split del conjunto de datos: https://huggingface.co/cyttic/hhd-optionb-split
