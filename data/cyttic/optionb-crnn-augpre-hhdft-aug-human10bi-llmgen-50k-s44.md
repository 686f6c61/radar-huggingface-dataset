# cyttic/optionb-crnn-augpre-hhdft-aug-human10bi-llmgen-50k-s44

## Resumen

`optionb-crnn-augpre-hhdft-aug-human10bi-llmgen-50k-s44` es un modelo de reconocimiento de texto en lineas manuscritas (line reader) basado en una red neuronal convolucional recurrente (CRNN) con decodificacion CTC, entrenado por el usuario cyttic sobre el split HHD Option-B (`cyttic/hhd-optionb-split`). La arquitectura sigue el estilo PyLaia: cinco bloques convolucionales seguidos de una BiLSTM de tres capas. Cuenta con 5.329.926 parametros y se distribuye en formato `safetensors`.

El modelo se ha obtenido mediante ajuste fino en dos fases a partir del checkpoint `cyttic/exp42-crnn-p0pre-aug-human10bi-hhdgeom-llmgen-50k`: una primera fase con el 80 % de los escritores de entrenamiento (mejor epoca 54 evaluada sobre el 20 % restante) y una segunda fase de 54 epocas sobre las 4821 lineas de entrenamiento completas. Sobre el conjunto de test de 955 lineas, con decodificacion greedy y entrada con estiramiento de contraste, alcanza un CER de 0,0616 y un WER de 0,2735.

Es relevante para desarrolladores e investigadores interesados en reconocimiento de escritura manuscrita historica (documentos HHD) con modelos ligeros que pueden ejecutarse en hardware modesto. Su licencia `cc-by-nc-sa-4.0` restringe el uso comercial y obliga a compartir igual, lo que condiciona su aplicacion en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CRNN con decodificacion CTC (5 bloques convolucionales + BiLSTM de 3 capas, estilo PyLaia) |
| Parametros totales | 5.329.926 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de reconocimiento de lineas, no de lenguaje) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponibles |
| Licencia | cc-by-nc-sa-4.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La red es una CRNN al estilo PyLaia: cinco bloques convolucionales que extraen caracteristicas de la imagen de la linea manuscrita, seguidos de una BiLSTM de tres capas que modela la secuencia temporal y una capa de salida con decodificacion CTC. El modelo reconoce lineas de texto manuscrito a partir de imagenes, por lo que su "entrada" no es texto sino imagenes y su salida es una transcripcion.

El entrenamiento parte del checkpoint preentrenado `cyttic/exp42-crnn-p0pre-aug-human10bi-hhdgeom-llmgen-50k` y se estructura en dos fases sobre el split HHD Option-B: primero con el 80 % de los escritores de entrenamiento, seleccionando la mejor epoca (54) sobre el 20 % restante, y despues 54 epocas sobre las 4821 lineas de entrenamiento completas. Se aplica aumento de datos en tiempo de entrenamiento mediante `exp42_pinkas/pinkas_augment.py`. La evaluacion usa decodificacion greedy con entrada sometida a estiramiento de contraste.

## Capacidades

- Reconocimiento de texto manuscrito en lineas de imagen (OCR de escritura manuscrita).
- Transcripcion secuencia a secuencia mediante CTC sin necesidad de segmentacion previa.
- Aumento de datos integrado durante el entrenamiento con el pipeline `pinkas_augment.py`.
- Salida con probabilidades por caracter (greedy decoding) que permite calcular CER y WER.
- No dispone de capacidades de generacion de texto, razonamiento, codigo, matematiicas, vision general, tool calling ni agentes, al tratarse de un modelo especifico de OCR CRNN.

## Casos de uso

- Digitalizacion de archivos historicos manuscritos: el modelo transcribe lineas de documentos del corpus HHD, lo que resulta adecuado porque esta entrenado especificamente sobre ese split y con entrada mejorada por estiramiento de contraste.
- Pipelines de OCR de documentos manuscritos en investigacion: puede integrarse como etapa de reconocimiento sobre imagenes de lineas previamente recortadas, con CER de 0,0616 sobre el conjunto de test.
- Evaluacion comparativa de arquitecturas CRNN: su tamano reducido (5,3 millones de parametros) y sus resultados publicados permiten usarlo como linea base reproducible frente a otros modelos OCR.
- Reconocimiento sobre hardware limitado: al tratarse de un modelo pequeno en safetensors, puede desplegarse en CPU o GPU consumer para transcripciones de bajo volumen.
- Investigacion en aumento de datos para OCR: el modelo documenta la configuracion de augmentation (`pinkas_augment.py`) y las dos fases de entrenamiento, lo que lo hace util como referencia experimental.
- Analisis de errores con predicciones publicadas: el repositorio incluye `test_predictions.tsv`, lo que facilita estudiar confusiones y errores de transcripcion.
- Reentrenamiento con ajuste fino sobre otros corpus de manuscritos: el checkpoint preentrenado puede servir de inicializacion para nuevos dominios, si la licencia lo permite.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| CER (test, 955 lineas, greedy, estiramiento de contraste) | 0,0616 |
| WER (test, 955 lineas, greedy, estiramiento de contraste) | 0,2735 |

No se han publicado resultados de benchmarks generales (MMLU, HumanEval, GSM8K u otros) en la informacion disponible, al no ser aplicables a un modelo OCR.

## Requisitos de hardware

- VRAM estimada: no disponible; con 5,3 millones de parametros, la memoria de pesos en `safetensors` es de aproximadamente decenas de MB, por lo que cabe ampliamente en cualquier GPU y en CPU.
- GPU recomendadas: no se indican de forma especifica; cualquier GPU consumer (por ejemplo, RTX 3060 o superiores) es mas que suficiente; A100/H100 no son necesarias.
- Cabe en GPU consumer: si, en practicamente cualquier GPU moderna y en CPU.
- Opciones de despliegue: no se documentan; `safetensors` es compatible con frameworks de Python, y el modelo podria usarse con PyTorch o con el codigo PyLaia correspondiente al checkpoints.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se han proporcionado datos de modelos comparables en la informacion disponible.

| Modelo | Parametros | Contexto/entrada | CER/WER | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| este modelo | 5,3 M | imagenes de linea | 0,0616 / 0,2735 | cc-by-nc-sa-4.0 | Hugging Face (0 descargas) |
| Alternativas CRNN/PyLaia | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Licencia `cc-by-nc-sa-4.0`: prohibido el uso comercial y obligacion de compartir igual, lo que condiciona cualquier despliegue en produccion.
- Los resultados (CER 0,0616, WER 0,2735) corresponden al split HHD Option-B con decodificacion greedy y entrada con estiramiento de contraste; no se han validado en otros dominios ni en texto no manuscrito.
- Riesgo de confusiones en escritura manuscrita (el WER de 0,2735 indica una tasa considerable de errores a nivel de palabra).
- No se especifican idiomas soportados en los metadatos; no asumir cobertura multilingue.
- No hay informacion sobre sesgos, datos personales en el corpus ni robustez frente a imagenes de baja calidad.
- El modelo no dispone de herramientas de generacion, razonamiento ni tool calling; no es utilizable como modelo de lenguaje general.
- El repositorio tiene 0 descargas y 0 likes, lo que sugiere un modelo en fase experimental sin validacion externa.

## Enlaces

- Hugging Face: https://huggingface.co/cyttic/optionb-crnn-augpre-hhdft-aug-human10bi-llmgen-50k-s44
- Split HHD Option-B: https://huggingface.co/datasets/cyttic/hhd-optionb-split (referencia textual, sin URL en la informacion)
- Checkpoint preentrenado: https://huggingface.co/cyttic/exp42-crnn-p0pre-aug-human10bi-hhdgeom-llmgen-50k (referencia textual, sin URL en la informacion)
