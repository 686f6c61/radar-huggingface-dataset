# cyttic/optionb-crnn-augpre-hhdft-aug-human10bi-llmgen-50k-s44

## Resumen

El modelo `cyttic/optionb-crnn-augpre-hhdft-aug-human10bi-llmgen-50k-s44` es una red neuronal convolucional recurrente (CRNN) con capa CTC para reconocimiento de texto manuscrito linea a linea (line reader), desarrollada por el autor cyttic en el contexto del proyecto HHD (Hebrew Handwriting Dataset). No se trata de un modelo de lenguaje generativo, sino de un modelo de vision especializado en transcripcion de escritura manuscrita hebrea, construido con el estilo arquitectonico de PyLaia.

La arquitectura combina 5 bloques convolucionales con una BiLSTM de 3 capas y decodificacion CTC, con un total de 5.329.926 parametros. Se entrena en dos fases sobre el split `cyttic/hhd-optionb-split`: una primera fase con el 80% de los escritores del conjunto de entrenamiento y una segunda fase sobre las 4821 lineas completas. El modelo parte del checkpoint `cyttic/exp42-crnn-p0pre-aug-human10bi-hhdgeom-llmgen-50k`.

Su relevancia es acotada y muy especifica: es una pieza de investigacion reproducible (semilla 44, run `crnn_wgsaug_hhdft_aug_s44`) que documenta resultados de CER y WER en un split concreto, con ficheros de predicciones y logs de entrenamiento publicados. No es un modelo de proposito general ni tiene descargas ni validacion comunitaria; su interes radica en servir como referencia tecnica para tareas de HTR (handwritten text recognition) en hebreo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CRNN CTC (5 bloques convolucionales + BiLSTM de 3 capas, estilo PyLaia) |
| Parametros totales | 5.329.926 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de line reader, no de contexto) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponibles (dataset HHD, presumiblemente hebreo manuscrito) |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura es una CRNN clasica de reconocimiento de texto: cinco bloques convolucionales que extraen caracteristicas de la imagen de la linea manuscrita, seguidos de una BiLSTM de tres capas que modela la secuencia temporal, y una capa de salida CTC para la decodificacion sin alineamiento explicito. Sigue el esquema de PyLaia, una libreria consolidada para HTR. El modelo tiene 5.329.926 parametros, un tamano muy contenido que refleja su especializacion.

El entrenamiento se realizo en dos fases sobre el split `cyttic/hhd-optionb-split`. La fase 1 uso el 80% de los escritores del conjunto de entrenamiento, con mejor epoca en la 54 sobre el 20% restante de escritores; la fase 2 se ejecuto durante 54 epocas sobre las 4821 lineas de entrenamiento completas. Se aplico aumento de datos en tiempo de entrenamiento (`exp42_pinkas/pinkas_augment.py`) y se partio del checkpoint `cyttic/exp42-crnn-p0pre-aug-human10bi-hhdgeom-llmgen-50k`. La semilla fue 44 y el run se identifica como `crnn_wgsaug_hhdft_aug_s44`. No se documenta el numero total de tokens ni la composicion del dataset mas alla del split HHD.

## Capacidades

- Reconocimiento de texto manuscrito linea a linea (HTR) sobre imagenes de lineas.
- Decodificacion CTC con estrategia greedy en evaluacion.
- Preprocesado de entrada con contraste estirado (contrast-stretched input) en test.
- Entrenamiento con aumento de datos (augmentation) para robustez frente a variaciones de escritura.
- Capacidad multilingue: no disponible; el dataset HHD apunta a hebreo manuscrito.
- Tool calling / function calling: no soportado (no es un modelo generativo).
- Soporte de agentes o razonamiento multi-paso: no soportado.
- Modo thinking, vision general o audio: no soportado.

## Casos de uso

- Digitalizacion de archivos manuscritos en hebreo: el modelo transcribe lineas de documentos historicos o administrativos, aprovechando su entrenamiento especifico sobre HHD para reducir el esfuerzo manual de catalogacion.
- Investigacion en HTR: sirve como baseline reproducible (semilla fija, logs y predicciones publicadas) para comparar nuevas arquitecturas o tecnicas de aumento de datos sobre el mismo split.
- Reproducibilidad de experimentos: al incluir `results.json`, `test_predictions.tsv` y logs, permite auditar el pipeline completo y validar resultados de CER/WER de forma independiente.
- Preprocesado de corpus para NLP: las transcripciones generadas pueden alimentar pipelines posteriores de procesamiento del lenguaje sobre textos hebreos manuscritos.
- Fine-tuning sobre dominios concretos: sus 5,3 millones de parametros permiten reentrenar o adaptar el modelo con recursos modestos a nuevos estilos de escritura o colecciones.
- Despliegue en entornos con recursos limitados: el tamano reducido del checkpoint facilita la inferencia en CPU o GPUs de gama baja para volumenes moderados de lineas.

## Benchmarks y rendimiento

Resultados publicados en la model card sobre el conjunto de test (955 lineas, decodificacion greedy, entrada con contraste estirado):

| Metrica | Valor |
|---|---|
| CER (Character Error Rate) | 0.0616 |
| WER (Word Error Rate) | 0.2735 |

No se han publicado resultados comparativos con otros modelos en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja; con 5,3 millones de parametros el checkpoint en safetensors ocupa del orden de decenas de MB (el repo figura como 0.0 GB), por lo que cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: cualquier GPU con suficiente memoria para el lote de imagenes; una RTX 3060 o superior es mas que suficiente, e incluso CPU es viable para volumenes moderados.
- Cabe en GPU consumer: si, en practicamente todas las GPU modernas.
- Opciones de despliegue: al ser un modelo PyLaia/CRNN no es compatible con vLLM, llama.cpp, Ollama o TGI; requiere el stack de PyTorch/PyLaia para cargar los pesos safetensors.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| cyttic/optionb-crnn-augpre-hhdft-aug-human10bi-llmgen-50k-s44 | 5.329.926 | no aplica | CER 0.0616 / WER 0.2735 en HHD test | MIT | Hugging Face |
| cyttic/exp42-crnn-p0pre-aug-human10bi-hhdgeom-llmgen-50k (checkpoint base) | no disponible | no aplica | no disponible | no disponible | Hugging Face |
| Otros modelos HTR PyLaia | no disponible | no aplica | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks de alternativas en la informacion proporcionada para establecer una comparacion cuantitativa fiable.

## Limitaciones y advertencias

- Modelo altamente especializado: solo realiza reconocimiento de lineas manuscritas; no genera texto libre ni responde a instrucciones.
- Dominio restringido al dataset HHD y, presumiblemente, a escritura hebrea; el rendimiento fuera de ese dominio no esta documentado.
- El WER de 0.2735 indica que aproximadamente una de cada cuatro palabras presenta errores en test, lo que exige revision humana en produccion.
- Sin descargas ni likes: no hay evidencia de validacion por parte de la comunidad.
- Riesgo de sobreajuste al split y a los escritores concretos del dataset; la generalizacion a nuevos escritores no esta cuantificada.
- No se documentan sesgos especificos, pero al entrenar sobre un corpus acotado puede heredar las caracteristicas demograficas y estilisticas de sus escritores.
- Licencia MIT: permite uso comercial, pero conviene verificar las condiciones del dataset HHD subyacente antes de explotar el modelo en produccion.
- No compatible con stacks de inferencia LLM habituales; requiere infraestructura PyTorch/PyLaia.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/cyttic/optionb-crnn-augpre-hhdft-aug-human10bi-llmgen-50k-s44
- Split del dataset: https://huggingface.co/cyttic/hhd-optionb-split
- Checkpoint base: https://huggingface.co/cyttic/exp42-crnn-p0pre-aug-human10bi-hhdgeom-llmgen-50k
- Paper, blog, repositorio o demo adicionales: no disponibles en la informacion proporcionada.
