# cyttic/hmt-trocrscratchline-elastic2-s42

## Resumen

`cyttic/hmt-trocrscratchline-elastic2-s42` es un modelo de reconocimiento de texto manuscrito (HTR, Handwritten Text Recognition) publicado por el usuario `cyttic` dentro de un estudio de aumento de datos denominado `htr-metrics-transfer`. El modelo se basa en TrOCR (arquitectura encoder-decoder de tipo transformer para vision y texto) entrenado desde cero ("scratch") con decodificacion greedy y sin modelo de lenguaje externo, sobre el conjunto de datos `cyttic/hhd-optionb-split`, excluyendo los escritores de la particion de desarrollo.

La variante corresponde al experimento de augmentation `elastic2` con semilla 42. Su relevancia es acotada: se trata de un artefacto de investigacion para medir la transferencia de metricas entre variantes de aumento de datos, con un rendimiento modesto (CER 0,2587 y WER 0,8260 en el test HHD Option-B). Es relevante como referencia reproducible dentro de un barrido experimental, no como modelo listo para produccion.

El modelo tiene 22.421.004 parametros, un repositorio de 0,1 GB en formato safetensors y soporta unicamente hebreo (`he`), con licencia CC BY-NC-SA 4.0 que restringe el uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | TrOCR (encoder-decoder transformer para vision y texto), entrenado desde cero |
| Parametros totales | 22.421.004 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors) |
| Idiomas soportados | hebreo (`he`) |
| Licencia | cc-by-nc-sa-4.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo sigue el paradigma TrOCR: un encoder de vision que procesa imagenes de lineas manuscritas y un decoder autoregresivo que genera la secuencia de caracteres. En esta variante concreta se entrena "desde cero" (sin inicializar con pesos preentrenados de un modelo de vision-lenguaje), lo que explica el tamano relativamente reducido de 22,4 millones de parametros y el entrenamiento especifico sobre el dominio de lineas manuscritas en hebreo.

El entrenamiento se realizo sobre el split de entrenamiento de `cyttic/hhd-optionb-split`, excluyendo los escritores presentes en la particion de desarrollo para evitar fuga de informacion. La condicion experimental concreta es el aumento de datos `elastic2` (deformacion elastica de las imagenes de entrada) con semilla 42. La evaluacion se hizo con decodificacion greedy y sin modelo de lenguaje, sobre el test HHD Option-B, obteniendo CER 0,2587 y WER 0,8260. El autor remite a `results.json` para el detalle completo de resultados del estudio `htr-metrics-transfer`.

## Capacidades

- Reconocimiento de texto manuscrito (HTR) sobre imagenes de lineas, en hebreo.
- Decodificacion secuencial caracter a caracter mediante encoder-decoder.
- Evaluacion con metricas CER (Character Error Rate) y WER (Word Error Rate).
- Funciona sin modelo de lenguaje externo (decodificacion greedy pura).
- No soporta tool calling, function calling ni razonamiento multi-paso.
- No dispone de capacidades de vision general, audio ni generacion de texto libre fuera de la tarea HTR.
- Multilingue: no; unicamente hebreo.

## Casos de uso

- Reproduccion de experimentos de aumento de datos: el modelo sirve como punto de referencia fijo (seed 42, augmentation `elastic2`) para comparar el efecto de distintas tecnicas de augmentation en HTR.
- Investigacion en transformacion de metricas: permite analizar como varian CER y WER al cambiar la condicion de entrenamiento sobre el mismo split y dominio.
- Linea base para modelos TrOCR entrenados desde cero en hebreo: util para medir la ganancia de inicializar con pesos preentrenados frente a un entrenamiento scratch de 22,4 millones de parametros.
- Validacion de pipelines de evaluacion HTR: al tener decodificacion greedy sin LM, aísla errores del modelo frente a errores del modelo de lenguaje.
- Prototipado academico de transcripcion de manuscritos hebreos de un conjunto controlado (`hhd-optionb-split`), sin pretension de uso en produccion.
- Estudio de sesgos y degradacion por escritor: el split por escritores permite analizar el comportamiento del modelo ante escritores no vistos.
- Comparacion de estrategias de regularizacion por deformacion elastica: el sufijo `elastic2` identifica una configuracion concreta para ablaciones.

## Benchmarks y rendimiento

| Metrica | Valor | Conjunto | Condiciones |
|---|---|---|---|
| CER | 0,2587 | HHD Option-B test | Decodificacion greedy, sin LM |
| WER | 0,8260 | HHD Option-B test | Decodificacion greedy, sin LM |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la informacion disponible; el modelo es de HTR y no aplica a esos benchmarks.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 22,4 millones de parametros en precision completa (fp32) los pesos ocupan aproximadamente 90 MB, y en fp16 aproximadamente 45 MB, sin contar activaciones ni memoria del encoder de vision.
- GPU recomendadas: no disponible; por tamano cabe en cualquier GPU consumer moderna (por ejemplo, RTX 3060, RTX 4090) e incluso en CPU para inferencia por lotes pequeños.
- Cabe en GPU consumer: si, practicamente en cualquier GPU con al menos 1-2 GB de VRAM disponible, dependiendo del tamano de las imagenes de entrada.
- Opciones de despliegue: al estar en safetensors, es compatible con cargadores de PyTorch y con frameworks de inferencia tipo Transformers; no se indica soporte de GGUF, Ollama ni vLLM en la informacion disponible.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| cyttic/hmt-trocrscratchline-elastic2-s42 | 22.421.004 | no disponible | CER 0,2587 / WER 0,8260 en HHD Option-B | cc-by-nc-sa-4.0 | Hugging Face |
| Otras variantes del estudio `htr-metrics-transfer` | no disponible | no disponible | no disponible | no disponible | no disponible |
| Modelos TrOCR preentrenados (Microsoft) | no disponible en esta ficha | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos concretos de los modelos comparables en la informacion proporcionada; la comparativa se limita a la variante descrita y a las referencias genericas del estudio.

## Limitaciones y advertencias

- Rendimiento bajo en la metrica WER (0,8260), lo que indica una tasa alta de errores a nivel de palabra; no es adecuado para transcripcion de produccion sin revision humana.
- CER de 0,2587 implica aproximadamente un 26 % de errores a nivel de caracter.
- Entrenado exclusivamente en hebreo (`he`); no soporta otros idiomas.
- El entrenamiento "desde cero" con 22,4 millones de parametros limita la capacidad de generalizacion frente a modelos preentrenados.
- La licencia CC BY-NC-SA 4.0 prohibe el uso comercial y exige compartir igual bajo la misma licencia; hay que revisar implicaciones para derivados.
- Modelo de investigacion con 0 descargas y 0 likes en el momento de la consulta; sin evidencia de uso externo ni validacion independiente.
- No se indica el tamano maximo de imagen ni la longitud de contexto del decoder; puede haber limitaciones en lineas muy largas.
- Riesgo de alucinacion en el decoder autoregresivo: al no usar modelo de lenguaje, puede generar caracteres plausibles pero incorrectos en zonas ilegibles.
- Sesgos por escritor: aunque se excluyeron escritores de dev, el modelo puede degradarse ante estilos caligraficos no representados en el conjunto de entrenamiento.

## Enlaces

- Hugging Face: https://huggingface.co/cyttic/hmt-trocrscratchline-elastic2-s42
- Conjunto de datos citado: `cyttic/hhd-optionb-split` (referenciado en la model card, sin URL directa en la informacion disponible)
- Detalles del estudio: `results.json` (referenciado en la model card, sin URL directa en la informacion disponible)
