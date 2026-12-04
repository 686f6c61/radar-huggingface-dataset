# cyttic/optionb-crnn-hhdft-human10bi-llmgen-50k-s44

## Resumen

El modelo `optionb-crnn-hhdft-human10bi-llmgen-50k-s44`, publicado por la organización cyttic, es un sistema de reconocimiento óptico de escritura manuscrita (HTR, *handwritten text recognition*) en línea de texto. No es un modelo de lenguaje generativo: se trata de una red neuronal convolucional recurrente (CRNN) con capa de salida CTC, pensada para transcribir imágenes de líneas de texto manuscrito a secuencia de caracteres. Su arquitectura sigue el estilo PyLaia, con cinco bloques convolucionales seguidos de una BiLSTM de tres capas.

El modelo se ha entrenado sobre la partición HHD Option-B (`cyttic/hhd-optionb-split`) en la ejecución `crnn_wgs_hhdft_s44` con semilla 44, partiendo de un *checkpoint* preentrenado (`cyttic/exp42-crnn-p0pre-human10bi-hhdgeom-llmgen-50k`). El entrenamiento se hizo en dos fases: una primera con el 80 % de los escritores del conjunto de entrenamiento (mejor época 40 evaluada sobre el 20 % restante) y una segunda de 40 épocas sobre las 4821 líneas completas de entrenamiento.

Su relevancia es acotada y muy específica: es un componente de un *pipeline* de investigación en transcripción manuscrita, con un tamaño de 5,33 millones de parámetros y un rendimiento declarado de CER 0,0757 y WER 0,3171 sobre un conjunto de test de 955 líneas. No está pensado como modelo de propósito general ni como *chat model*.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CRNN con CTC (5 bloques convolucionales + BiLSTM de 3 capas, estilo PyLaia) |
| Parametros totales | 5.329.926 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de secuencia de imagen, no de contexto textual) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (entrenado sobre el corpus HHD; el idioma no se declara en la model card) |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura es una CRNN clásica de reconocimiento de líneas: cinco bloques convolucionales que extraen características de la imagen de la línea de texto, seguidos de una BiLSTM de tres capas que modela la secuencia temporal y una capa de salida con decodificación CTC. Este diseño, habitual en la familia PyLaia, está orientado a alinear secuencias de imagen con secuencias de caracteres sin necesidad de segmentación previa.

El entrenamiento se organizó en dos fases sobre la partición HHD Option-B. La fase 1 usó el 80 % de los escritores de entrenamiento y seleccionó la mejor época (40) sobre el 20 % restante de escritores, lo que introduce una validación orientada a la generalización entre escritores. La fase 2 continuó durante 40 épocas sobre las 4821 líneas de entrenamiento completas. El modelo parte de un *checkpoint* preentrenado del mismo autor. La model card no detalla el número total de tokens, la composición del dataset ni si se aplicaron técnicas de aumento de datos más allá del contraste aplicado en la entrada en test.

## Capacidades

- Reconocimiento de texto manuscrito en imágenes de líneas (HTR), con salida de secuencia de caracteres vía CTC.
- Decodificación *greedy* sobre entrada con contraste estirado (*contrast-stretched*), según la configuración de evaluación declarada.
- Modelado de secuencias de longitud variable mediante BiLSTM, adecuado para líneas de texto de longitud heterogénea.
- No soporta *tool calling*, *function calling*, agentes ni razonamiento multi-paso.
- No dispone de capacidades multilingües declaradas ni de modo *thinking*.
- No es un modelo generativo de texto libre: su salida está restringida a la transcripción de la imagen de entrada.

## Casos de uso

- Digitalización de archivos manuscritos: transcripción automática de líneas de documentos históricos o administrativos digitalizados, aprovechando el entrenamiento sobre escritores diversos y la validación entre escritores de la fase 1.
- Reconocimiento de formularios manuscritos: extracción de texto de campos rellenados a mano en *pipelines* de captura documental, con la salida CTC alineada a la línea de imagen.
- Procesamiento por lotes de colecciones documentales: al ser un modelo de 5,33 M de parámetros, puede ejecutarse en CPU o GPU modesta para transcribir grandes volúmenes de imágenes de líneas.
- Componente de un *pipeline* mayor de HTR: uso como lector de líneas dentro de un sistema que primero detecte y recorte líneas y después las transcriba con este modelo.
- Investigación en reconocimiento de escritura: *baseline* reproducible (semilla 44, ejecución documentada) para comparar variantes de arquitectura o de preentrenamiento en el corpus HHD.
- Evaluación de robustez entre escritores: la partición por escritores permite medir la generalización a escritores no vistos, útil para estudiar sesgos de estilo caligráfico.

## Benchmarks y rendimiento

Resultados declarados en la model card sobre el conjunto de test (955 líneas, decodificación *greedy*, entrada con contraste estirado):

| Metrica | Valor |
|---|---|
| CER | 0,0757 |
| WER | 0,3171 |

No se han publicado en la información disponible resultados comparativos con otros modelos sobre el mismo conjunto.

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja; con 5,33 M de parámetros, el modelo en precisión completa ocupa del orden de decenas de MB, por lo que cabe holgadamente en cualquier GPU de consumo.
- GPU recomendadas: no requiere GPU dedicada; puede ejecutarse en CPU para volúmenes moderados. Cualquier GPU consumer (por ejemplo, RTX 3060 o superior) es más que suficiente.
- Cabe en GPU de consumo: sí, en cualquier modelo actual e incluso en hardware integrado.
- Opciones de despliegue: al ser un modelo PyTorch con pesos safetensors y arquitectura PyLaia, el despliegue natural es mediante el *framework* PyLaia o una implementación propia en PyTorch; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (no aplicables a este tipo de modelo).
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

No se dispone en la información proporcionada de resultados de otros modelos sobre la misma partición HHD Option-B, por lo que no es posible establecer una comparativa cuantitativa fiable. Como referencia cualitativa de la misma familia, el *checkpoint* preentrenado del que parte (`cyttic/exp42-crnn-p0pre-human10bi-hhdgeom-llmgen-50k`) es el antecesor directo, pero no se han publicado sus métricas en esta información.

| Modelo | Parametros | Contexto | CER (test) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| optionb-crnn-hhdft-human10bi-llmgen-50k-s44 | 5,33 M | no aplica | 0,0757 | MIT | Hugging Face |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Modelo especializado exclusivamente en HTR de líneas; no sirve para generación de texto, razonamiento ni tareas de lenguaje general.
- El rendimiento declarado (CER 0,0757, WER 0,3171) corresponde a un conjunto de test concreto de 955 líneas y a una configuración de decodificación *greedy* con contraste estirado; no debe extrapolarse a otros corpus sin validación.
- El WER de 0,3171 indica una tasa de error por palabra relativamente alta, relevante para aplicaciones que requieran transcripción palabra a palabra fiable.
- No se declaran los idiomas soportados; el modelo se ha entrenado sobre el corpus HHD y su cobertura lingüística es incierta.
- Riesgo de errores sistemáticos ante escritores, estilos caligráficos o condiciones de imagen no representados en el corpus de entrenamiento.
- No se documentan sesgos específicos, pero al ser un modelo entrenado sobre un corpus concreto puede heredar los sesgos de estilo y contenido de dicho corpus.
- Licencia MIT: permite uso comercial y modificación, pero conviene verificar las condiciones de los datos de entrenamiento originales (corpus HHD) antes de un despliegue en producción.
- No se documentan cuantizaciones ni formatos alternativos de pesos; solo se ofrece safetensors.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/cyttic/optionb-crnn-hhdft-human10bi-llmgen-50k-s44
- Partición de datos: https://huggingface.co/cyttic/hhd-optionb-split
- Checkpoint preentrenado: https://huggingface.co/cyttic/exp42-crnn-p0pre-human10bi-hhdgeom-llmgen-50k
