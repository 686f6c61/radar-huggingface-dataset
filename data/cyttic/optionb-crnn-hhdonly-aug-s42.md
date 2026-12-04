# cyttic/optionb-crnn-hhdonly-aug-s42

## Resumen

optionb-crnn-hhdonly-aug-s42 es un modelo de reconocimiento óptico de escritura manuscrita (HTR, *handwritten text recognition*) desarrollado por cyttic. Se trata de una red neuronal convolucional recurrente (CRNN) con salida CTC, pensada para la lectura de líneas de texto manuscrito, probablemente en el contexto del proyecto HHD (posiblemente *Hispanic Handwriting Dataset* o similar). El modelo sigue el estilo de PyLaia, una herramienta de referencia en HTR, y se ha entrenado desde cero sobre una partición concreta del corpus HHD denominada Option-B (`cyttic/hhd-optionb-split`), con la semilla 42.

La arquitectura combina 5 bloques convolucionales para la extracción de rasgos visuales con una BiLSTM de 3 capas que modela la secuencia temporal de los caracteres, y una capa de salida CTC que permite alinear sin segmentación explícita. El entrenamiento se realizó en dos fases: una primera con el 80 % de los escritores del conjunto de entrenamiento (mejor época 72 sobre el 20 % restante) y una segunda de 72 épocas sobre las 4821 líneas completas de entrenamiento. En el conjunto de test (955 líneas) obtiene un CER de 0,0690 y un WER de 0,2964 con decodificación greedy sobre entrada con contraste estirado.

Con 5.329.926 parámetros, es un modelo compacto y ligero, adecuado para despliegue en entornos con recursos limitados. Su relevancia radica en que ofrece un punto de referencia reproducible (semilla fija, partición pública, augmentación documentada) para tareas de transcripción de manuscritos, un ámbito donde los modelos genéricos de visión-lenguaje suelen tener dificultades por la variabilidad caligráfica.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CRNN (5 bloques convolucionales + BiLSTM de 3 capas + CTC), estilo PyLaia |
| Parametros totales | 5.329.926 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo de secuencia de imagen, no de texto) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es una CRNN clásica para HTR: cinco bloques convolucionales que procesan la imagen de la línea de texto y extraen un mapa de características, seguidos de una BiLSTM de tres capas que recorre la secuencia horizontal y una capa densa con decodificación CTC. Esta combinación permite transcribir líneas completas sin segmentación previa a nivel de carácter, que es el enfoque estándar en herramientas como PyLaia.

El entrenamiento se realizó desde cero sobre la partición `cyttic/hhd-optionb-split` con la semilla 42, en dos fases. La fase 1 usó el 80 % de los escritores de entrenamiento y seleccionó la mejor época (72) sobre el 20 % restante de escritores, lo que introduce una validación *writer-disjoint* que reduce el sobreajuste a caligrafías concretas. La fase 2 reentrenó durante 72 épocas sobre las 4821 líneas de entrenamiento completas. Se aplicó augmentación de datos en tiempo de entrenamiento mediante el script `exp42_pinkas/pinkas_augment.py`, y en inferencia se emplea entrada con estiramiento de contraste (*contrast-stretched*). No se documentan en la información disponible detalles sobre el número total de tokens ni sobre el uso de RLHF/DPO, que no aplican a este tipo de modelo.

## Capacidades

- Reconocimiento de texto manuscrito a nivel de línea (HTR), con salida de secuencia de caracteres.
- Decodificación CTC greedy, sin necesidad de modelo de lenguaje externo.
- Manejo de caligrafías no vistas durante el entrenamiento gracias a la validación *writer-disjoint* de la fase 1.
- Robustez ante variaciones de contraste, gracias al preprocesado de estiramiento de contraste en inferencia.
- No soporta tool calling, function calling ni razonamiento multi-paso.
- No es un modelo multimodal general: no procesa texto libre ni imágenes arbitrarias, solo líneas de escritura manuscrita.
- Capacidades multilingües: no disponibles en la información proporcionada.

## Casos de uso

- Digitalización de archivos históricos: transcripción automática de líneas manuscritas en colecciones documentales, con un CER del 6,9 % que permite revisión humana rápida sobre las predicciones de menor confianza.
- Procesamiento por lotes de manuscritos: al ser un modelo de 5,3 M de parámetros, puede ejecutarse sobre CPU o GPU modesta para transcribir miles de líneas en pipelines nocturnos.
- Generación de transcripciones auxiliares para investigadores: el modelo produce `test_predictions.tsv` y logs que facilitan la auditoría y la corrección manual en proyectos de humanidades digitales.
- Punto de partida para *fine-tuning* sobre un corpus propio: la licencia MIT y el tamaño reducido permiten reentrenar sobre nuevas caligrafías o dominios con recursos limitados.
- Evaluación comparativa de sistemas HTR: al ser reproducible (semilla 42, partición pública, augmentación documentada), sirve como *baseline* en experimentos académicos.
- Integración en herramientas de anotación: el modelo puede actuar como sugeridor de transcripciones en interfaces de etiquetado, reduciendo el coste de anotación manual.

## Benchmarks y rendimiento

Los únicos datos publicados en la información disponible son los del conjunto de test (955 líneas, decodificación greedy, entrada con contraste estirado):

| Metrica | Valor |
|---|---|
| CER (Character Error Rate) | 0,0690 |
| WER (Word Error Rate) | 0,2964 |

No se han publicado resultados comparativos con otros modelos (MMLU, HumanEval, GSM8K u otros) en la información disponible, ya que no aplican a esta tarea.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en fp32 dado el tamaño de 5,3 M de parámetros; en la práctica, la memoria vendrá dominada por el tamaño del lote de imágenes de línea.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; una RTX 3060 o superior es más que suficiente para lotes grandes.
- Cabe en GPU de consumo: sí, en cualquier GPU consumer moderna e incluso en CPU para inferencia por lotes moderados.
- Opciones de despliegue: el modelo se distribuye en safetensors y está pensado para cargarse con PyTorch; no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI, que no aplican a este tipo de arquitectura. El código de entrenamiento e inferencia parece basarse en el ecosistema PyLaia.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | CER (test) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| optionb-crnn-hhdonly-aug-s42 | 5,3 M | no aplica | 0,0690 | MIT | Hugging Face |
| PyLaia (modelos públicos HTR) | variable | no aplica | no disponible | MIT | GitHub / Hugging Face |
| TrOCR (Microsoft) | 334 M (base) | 512 tokens | no disponible | MIT | Hugging Face |
| Kraken (modelos HTR) | variable | no aplica | no disponible | Apache 2.0 / varias | GitHub / Zenodo |

La comparación con TrOCR y Kraken es orientativa: TrOCR es un transformer visión-lenguaje de mayor tamaño y propósito general, mientras que Kraken es un ecosistema de HTR con modelos específicos por corpus. No se dispone de resultados de CER comparables en la información proporcionada para establecer una comparación numérica directa.

## Limitaciones y advertencias

- Entrenado exclusivamente sobre la partición HHD Option-B; el rendimiento fuera de ese dominio (otras lenguas, otras caligrafías, documentos impresos) no está garantizado.
- El WER de 0,2964 indica que aproximadamente una de cada tres palabras contiene algún error, lo que exige revisión humana en aplicaciones de producción.
- La validación *writer-disjoint* de la fase 1 mitiga, pero no elimina, el sesgo hacia caligrafías del corpus de entrenamiento.
- Riesgo de alucinación: como todo modelo CTC, puede producir caracteres plausibles pero incorrectos en zonas ambiguas o degradadas de la imagen.
- No se documentan sesgos demográficos ni de otro tipo en la información disponible.
- Licencia MIT: permite uso comercial y modificación, pero conviene verificar las condiciones de la partición de datos subyacente (`cyttic/hhd-optionb-split`) si se redistribuye el modelo entrenado.
- No se especifican los idiomas cubiertos; la ausencia de esta información impide garantizar soporte multilingüe.
- El repositorio no incluye pipeline declarado en Hugging Face, por lo que la integración requiere cargar los pesos manualmente con el código adecuado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/cyttic/optionb-crnn-hhdonly-aug-s42
- Partición de datos: https://huggingface.co/cyttic/hhd-optionb-split
- PyLaia (framework de referencia): https://github.com/jpuigcerver/PyLaia
- TrOCR (alternativa transformer para HTR): https://huggingface.co/microsoft/trocr-base-handwritten
- Kraken (ecosistema HTR): https://github.com/mittagessen/kraken
