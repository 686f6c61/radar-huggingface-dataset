# cyttic/exp43-crnn-exp35recipe-allreal-synpunct-s42

## Resumen

`exp43-crnn-exp35recipe-allreal-synpunct-s42` es un modelo de reconocimiento de texto manuscrito (HTR, *handwritten text recognition*) en linea basado en una arquitectura CRNN con CTC, entrenado por el usuario `cyttic` del Hub de Hugging Face. Concretamente, implementa un lector de lineas de texto con 5 bloques convolucionales y una BiLSTM de 3 capas, con un total de 5.329.926 parametros, lo que lo situa en la categoria de modelos ligeros aptos para despliegue en CPU o GPU de consumo.

El modelo se plantea como un experimento (`exp43`) que aplica la receta de entrenamiento de `exp35` sobre un conjunto de datos especifico: HHD train+test, SCE, datos reales Pinkas con un 20 % de lineas sinteticas de digitos y puntuacion por epoca, y aumento de datos Mishkefet. Se trata, por tanto, de un modelo especializado en transcripcion de lineas manuscritas, no de un modelo de lenguaje generativo generalista.

Su relevancia es limitada fuera del ambito de investigacion en HTR: no soporta generacion de texto libre, tool calling ni agentes. Su valor practico reside en su tamano reducido y en la posibilidad de reproducir el experimento (semilla 42, receta documentada) para investigacion academica o para construir pipelines de digitalizacion de manuscritos con licencia no comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CRNN con CTC: 5 bloques convolucionales + BiLSTM de 3 capas |
| Parametros totales | 5.329.926 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible |
| Licencia | CC BY-NC-SA 4.0 |
| Formato de pesos | safetensors (model.safetensors) junto a charset.json, results.json y train_log.tsv |

## Arquitectura y entrenamiento

La arquitectura es una red neuronal convolucional recurrente (CRNN) entrenada con Connectionist Temporal Classification (CTC). Consta de 5 bloques convolucionales segun la model card y una BiLSTM de 3 capas, con un total de 5.329.926 parametros. El vocabulario de salida tiene 198 clases, con `blank` en el indice 0, definido en `charset.json`.

El entrenamiento sigue la "receta exp35": datos HHD (train+test), funcion de perdida SCE, datos reales de Pinkas mas un 20 % de lineas sinteticas de digitos y puntuacion generadas por epoca, aumento de datos Mishkefet, y seleccion del mejor modelo evaluando sobre un 10 % de los escritores de HHD. La semilla utilizada es 42. El mejor checkpoint corresponde a la epoca 56, con un CER en validacion de HHD de 0.0527 en modo greedy y de 0.0467 usando beam search de anchura 12 combinado con un modelo de lenguaje a nivel de caracter. No se documenta en la informacion disponible el numero de tokens ni el tamano total del conjunto de entrenamiento.

## Capacidades

- Reconocimiento de texto manuscrito en linea sobre lineas individuales (lectura CTC).
- Decodificacion greedy y decodificacion beam search (anchura 12) combinada con un modelo de lenguaje de caracteres, segun se reporta en la model card.
- Salida restringida a 198 clases definidas en `charset.json`, con simbolo blank en el indice 0.
- No se documentan capacidades de generacion libre, razonamiento, codigo, matematicas, vision, audio, tool calling ni agentes.
- No se documenta el conjunto de idiomas efectivamente cubiertos (el campo de idiomas del Hub figura como no disponible).
- El entrenamiento incorpora sintesis de digitos y puntuacion, por lo que el modelo puede reconocer ese tipo de caracteres sin datos reales abundantes de esas clases.

## Casos de uso

- Digitalizacion de archivos manuscritos historicos: el modelo puede transcribir lineas individuales para construir corpus de investigacion en paleografia o humanidades digitales, dado su bajo coste de inferencia y su especializacion en lineas manuscritas.
- Segmentacion y transcripcion en cadena dentro de un pipeline HTR: combinado con un segmentador de lineas, permite procesar paginas completas linea a linea y recomponer el texto final; la decodificacion beam con LM de caracteres reduce el CER segun se indica en la model card.
- Reproduccion de experimentos academicos: la semilla, la receta y los ficheros `results.json` y `train_log.tsv` permiten reproducir y auditar la comparativa exp43 frente a exp35 en un entorno de investigacion.
- Generacion de datos sinteticos para HTR: las lineas sinteticas de digitos y puntuacion integradas en la receta pueden reutilizarse para entrenar modelos de reconocimiento de carateres numericos y puntuacion en documentos administrativos.
- Prototipado rapido en equipos de bajo presupuesto: con 5.3M de parametros puede ejecutarse en CPU o en GPUs de gama media para validar ideas de preprocesado o aumento de datos (Mishkefet) antes de escalar a modelos mayores.
- Analisis de escritores en HTR: la seleccion de checkpoints por escritores HHD (10 % de validacion) sugiere su uso en estudios de generalizacion entre manos distintas o en la evaluacion de sesgos por escritor.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| HHD validacion, CER greedy | 0.0527 |
| HHD validacion, CER beam 12 + LM caracteres | 0.0467 |
| Mejor epoca | 56 |

No se han publicado resultados comparativos con otros modelos en la informacion disponible; los datos anteriores son unicamente los reportados por el autor en la model card.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la model card. Con 5.329.926 parametros (del orden de 21 MB en FP32 y unos 10-11 MB en FP16), el peso en memoria es muy reducido; cualquier GPU consumer reciente puede alojarlo sin problemas.
- GPU recomendadas: no se especifican. Por tamano, cabe holgadamente en GPUs de gama media y baja, y probablemente en memoria compartida de sistemas con CPU.
- Cabe en GPU consumer: si, practicamente cualquier GPU consumer moderna (por el tamano de 5.3M de parametros).
- Opciones de despliegue: no se documentan en la model card. Se dispone de pesos en `safetensors`, por lo que el despliegue dependeria del codigo de inferencia del autor, que no esta incluido en la informacion disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye modelos comparables ni resultados frente a alternativas de la misma categoria.

## Limitaciones y advertencias

- Licencia CC BY-NC-SA 4.0: prohibido el uso comercial y obligacion de compartir bajo la misma licencia cualquier derivado.
- El modelo es un reconocedor de lineas (CTC), no un modelo de lenguaje: no genera texto libre ni ejecuta instrucciones de tipo chat.
- El dominio de entrenamiento se limita a datos reales Pinkas y HHD, mas lineas sinteticas de digitos y puntuacion; fuera de ese dominio el rendimiento no esta documentado.
- La salida esta restringida a las 198 clases de `charset.json`; cualquier caracter fuera de ese conjunto producira errores sistematicos.
- El CER reportado (0.0467 con beam + LM) implica que aproximadamente un 5 % de los caracteres se reconocen de forma erronea en la validacion de HHD, lo que obliga a revision humana en usos documentales.
- No se documentan sesgos, comportamiento multilingue ni el repositorio no incluye codigo de inferencia, por lo que la replicabilidad del despliegue depende de reconstruir el pipeline desde la descripcion.
- El tamano del repo figura como 0.0 GB en los metadatos del Hub, aunque la model card menciona `model.safetensors`, `charset.json`, `results.json` y `train_log.tsv`; conviene verificar los ficheros reales antes de integrar el modelo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/cyttic/exp43-crnn-exp35recipe-allreal-synpunct-s42
- No se han encontrado otros enlaces (paper, blog, repositorio o demo) en la informacion disponible.
