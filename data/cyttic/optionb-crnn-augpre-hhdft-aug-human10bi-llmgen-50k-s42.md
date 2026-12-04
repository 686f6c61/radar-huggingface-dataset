# cyttic/optionb-crnn-augpre-hhdft-aug-human10bi-llmgen-50k-s42

## Resumen

`cyttic/optionb-crnn-augpre-hhdft-aug-human10bi-llmgen-50k-s42` es un modelo de reconocimiento óptico de escritura manuscrita (HTR, *handwritten text recognition*) a nivel de línea, desarrollado por el grupo cyttic. No es un modelo de lenguaje: es un lector de líneas basado en una red convolucional recurrente (CRNN) con capa CTC, siguiendo el estilo de PyLaia. Con 5,33 millones de parámetros, está diseñado para transcribir imágenes de líneas de texto manuscrito a secuencia de caracteres.

El modelo se entrena sobre el *split* HHD Option-B (dataset `cyttic/hhd-optionb-split`) y parte de un modelo preentrenado previo del mismo autor (`cyttic/exp42-crnn-p0pre-aug-human10bi-hhdgeom-llmgen-50k`). El entrenamiento se realiza en dos fases: una primera con el 80 % de los escritores del conjunto de entrenamiento (mejor época 71 sobre el 20 % restante) y una segunda de ajuste fino sobre las 4821 líneas de entrenamiento completas durante 71 épocas.

Su relevancia es acotada y práctica: es un componente especializado para pipelines de digitalización de documentos manuscritos, con métricas publicadas en el propio repositorio (CER 0,0620 y WER 0,2727 sobre 955 líneas de test). No compite en la categoría de modelos generativos, sino en la de motores HTR ligeros y desplegables en hardware modesto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CRNN con CTC (5 bloques convolucionales + BiLSTM de 3 capas, estilo PyLaia) |
| Parametros totales | 5.329.926 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo de secuencia de imagen, no de contexto textual) |
| Tipos de cuantizacion | no disponible (pesos en safetensors, sin variantes GGUF publicadas) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura es una CRNN clásica para HTR: cinco bloques convolucionales que extraen características de la imagen de la línea de texto, seguidos de una BiLSTM de tres capas que modela la secuencia temporal y una capa de salida con pérdida CTC para alinear caracteres sin segmentación explícita. El diseño sigue el esquema de PyLaia, habitual en la comunidad de reconocimiento de escritura manuscrita por su buen equilibrio entre precisión y coste computacional.

El entrenamiento se organiza en dos fases sobre el *split* HHD Option-B. La fase 1 usa el 80 % de los escritores de entrenamiento y valida sobre el 20 % restante, con mejor época en la 71. La fase 2 ajusta el modelo sobre las 4821 líneas de entrenamiento completas durante 71 épocas. Se aplica *data augmentation* en tiempo de entrenamiento (script `exp42_pinkas/pinkas_augment.py`) y el modelo parte de un preentrenamiento previo del mismo autor. No se documenta el número de tokens ni la composición detallada del dataset más allá del recuento de líneas y escritores.

## Capacidades

- Transcripción de líneas de texto manuscrito a secuencia de caracteres mediante CTC.
- Reconocimiento a nivel de línea (no de palabra ni de página completa de forma nativa).
- Funciona sobre imágenes de entrada con contraste estirado (*contrast-stretched*), tal como se evaluó en test.
- Entrenado con aumento de datos, lo que aporta cierta robustez a variaciones de estilo de escritura dentro de la distribución del corpus HHD.
- No soporta *tool calling*, function calling, agentes ni razonamiento multi-paso: es un modelo puramente discriminativo de secuencia.
- Capacidades multilingües: no disponibles; el modelo card no declara idiomas.

## Casos de uso

- Digitalización de archivos manuscritos históricos: el modelo transcribe líneas segmentadas previamente, adecuado para corpus con estilos de escritura similares al HHD gracias a su entrenamiento con aumento de datos.
- Pipelines de OCR documental en producción: al ser un modelo de 5,3 M de parámetros, puede integrarse como etapa de reconocimiento tras un segmentador de líneas en sistemas de gestión documental.
- Extracción de texto de formularios y manuscritos administrativos: útil cuando el volumen es alto y se prioriza coste de inferencia bajo frente a modelos generativos grandes.
- Investigación en HTR: sirve como *baseline* reproducible (semilla 42, logs y predicciones de test publicados) para comparar técnicas de aumento de datos o esquemas de entrenamiento en dos fases.
- Reconocimiento en dispositivos con recursos limitados: su tamaño reducido permite despliegue en CPU o GPU de gama baja para tareas de transcripción por lotes.
- Post-procesado de digitalizaciones masivas: combinado con un corrector ortográfico o un modelo de lenguaje, puede reducir el WER de 0,2727 en dominios donde el léxico sea predecible.

## Benchmarks y rendimiento

Resultados publicados en el modelo card sobre el conjunto de test (955 líneas, decodificación *greedy*, entrada con contraste estirado):

| Metrica | Valor |
|---|---|
| CER (Character Error Rate) | 0,0620 |
| WER (Word Error Rate) | 0,2727 |

No se han publicado resultados comparativos con otros modelos en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB con los pesos en safetensors en precisión nativa; un modelo de 5,3 M de parámetros ocupa aproximadamente 21 MB en fp32.
- GPU recomendadas: cualquier GPU moderna sirve; no requiere A100 ni H100. Una RTX 4090 o incluso una GTX 1650 son sobradas.
- Cabe holgadamente en GPU de consumo e incluso en CPU para inferencia por lotes.
- Opciones de despliegue: al ser un modelo PyTorch/safetensors sin pipeline declarado en Hugging Face, requiere cargarlo con código propio (por ejemplo, la implementación PyLaia o el script del autor). No hay variantes GGUF ni soporte nativo en llama.cpp, Ollama o vLLM, ya que no es un modelo de lenguaje.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| cyttic/optionb-crnn-augpre-hhdft-aug-human10bi-llmgen-50k-s42 | 5,33 M | no aplica | CER 0,0620 / WER 0,2727 (test HHD) | MIT | Hugging Face |
| Modelos HTR PyLaia genéricos | variable | no aplica | no disponible | variable | varía |
| TrOCR (Microsoft) | ~334 M (base) | no aplica | no disponible en esta ficha | MIT | Hugging Face |

No se dispone de datos de benchmarks comparables entre estos modelos en la información proporcionada; la comparación se limita a tamaño y licencia.

## Limitaciones y advertencias

- Modelo especializado en líneas manuscritas del corpus HHD; su generalización a otros dominios, idiomas o estilos de escritura no está documentada.
- El WER de 0,2727 indica una tasa de error por palabra considerable; en producción conviene combinarlo con corrección posterior o un modelo de lenguaje.
- Requiere entrada segmentada por líneas y con preprocesado de contraste similar al de evaluación; desviarse de ese preprocesado puede degradar el CER.
- No declara idiomas soportados, por lo que no se puede asumir cobertura multilingüe.
- Licencia MIT: permite uso comercial y modificación, pero conviene revisar las condiciones del dataset HHD subyacente, que no se detallan en la información disponible.
- Riesgo de alucinación en el sentido de sustituciones o inserciones de caracteres propio de los modelos CTC; no genera texto libre, pero puede producir transcripciones incorrectas en imágenes ruidosas.
- Sin pipeline declarado en Hugging Face: la integración requiere código propio y conocimiento de la implementación PyLaia.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/cyttic/optionb-crnn-augpre-hhdft-aug-human10bi-llmgen-50k-s42
- Dataset split: https://huggingface.co/cyttic/hhd-optionb-split
- Modelo preentrenado base: https://huggingface.co/cyttic/exp42-crnn-p0pre-aug-human10bi-hhdgeom-llmgen-50k
