# cyttic/hmt-trocrscratchreg-stroke1-s42

## Resumen

`cyttic/hmt-trocrscratchreg-stroke1-s42` es un modelo de reconocimiento de texto manuscrito (HTR, por sus siglas en ingles *Handwritten Text Recognition*) entrenado con el marco TrOCR, publicado por el usuario `cyttic` en Hugging Face. Se trata de una variante experimental de un estudio de aumento de datos denominado `htr-metrics-transfer`: el modelo `trocrscratchreg` entrenado con la estrategia de *data augmentation* `stroke1` y semilla 42. El identificador de la variante (`scratchreg`, `stroke1`, `s42`) sugiere un entrenamiento desde cero con regularizacion y una transformacion de trazo de tipo estresado, aunque los metadatos de la model card no detallan la configuracion exacta.

El modelo resuelve el problema de transcripcion automatica de manuscritos en hebreo (`he`), una tarea con escasez de modelos publicos abiertos. Su relevancia es limitada y especifica: no es un modelo listo para produccion, sino un punto de control de investigacion con 22,42 millones de parametros totales, licencia CC BY-NC-SA 4.0 y un rendimiento modesto en la particion de test del autor (CER 0,5147 y WER 1,0960 con decodificacion voraz y sin modelo de lenguaje). La informacion disponible sobre arquitectura, datos de entrenamiento y cuantizaciones es escasa; lo que sigue refleja exclusivamente lo que consta en la ficha del Hub y la model card.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | TrOCR (transformer encoder-decoder) segun el nombre del modelo; detalles no disponibles |
| Parametros totales | 22.421.004 |
| Parametros activos | no disponible (no es MoE segun los datos disponibles) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | hebreo (`he`) |
| Licencia | cc-by-nc-sa-4.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La model card identifica la arquitectura como TrOCR con salida CTC (`tags: htr, ctc`). TrOCR es un transformer encoder-decoder diseñado para OCR/HTR: la entrada es una imagen de texto manuscrito y la salida es la secuencia de caracteres. El sufijo `scratchreg` del nombre sugiere un entrenamiento desde cero con regularizacion, pero el autor no documenta en la model card el detalle del encoder visual, los hiperparametros, el numero de tokens/epochs ni el esquema de regularizacion. La salida se decodifica mediante CTC, y el evaluador declara decodificacion voraz (*greedy decoding*) sin modelo de lenguaje.

El entrenamiento se realizo sobre `cyttic/hhd-optionb-split`, concretamente la particion de entrenamiento excluyendo los escritores de la particion de desarrollo (*dev writers*). La estrategia de augmentation es `stroke1`, presumiblemente una transformacion sobre el trazo de la imagen, aunque su definicion no se detalla. La semilla es 42. No consta informacion sobre RLHF, DPO, composicion exacta del dataset o volumen de imagenes de entrenamiento.

## Capacidades

- Reconocimiento de texto manuscrito en hebreo a partir de imagenes.
- Salida de secuencia via CTC, apta para transcripcion linea a linea o region a region segun el preprocesado del usuario.
- No consta soporte de tool calling, function calling ni comportamiento de agente.
- No consta modo *thinking*, vision conversacional, audio ni capacidades multimodales mas alla de la propia entrada de imagen para OCR.
- Capacidades multilingues: limitadas al hebreo segun el campo `language`.
- Rendimiento bajo en la particion de test del autor: CER 0,5147, WER 1,0960 sin modelo de lenguaje.

## Casos de uso

- Investigacion en HTR: sirve como punto de control de referencia en estudios de transferencia de metricas y de aumento de datos (el propio contexto de `htr-metrics-transfer`), para comparar el efecto de la augmentation `stroke1` frente a otras variantes.
- Digitizacion experimental de manuscritos hebreos historicos: transcripcion asistida de lineas de texto escaneadas, siempre con revision humana dada la tasa de error.
- Generacion de datos sinteticos o etiquetados debiles: usar las transcripciones como aproximacion inicial para entrenar o filtrar modelos posteriores, con verificacion manual.
- Base para *fine-tuning* en dominios especificos de escritura hebrea: al ser pequeño (22,4 M de parametros), se ajusta con recursos modestos.
- Evaluacion reproducibilidad de semillas: el checkpoint con semilla 42 permite replicar el estudio y comparar con otras semillas de la misma familia.
- Analisis de sensibilidad a transformaciones de trazo: util para estudiar como afecta la augmentation `stroke1` al CER/WER frente al modelo base `trocrscratchreg`.

## Benchmarks y rendimiento

| Modelo | CER | WER | Decodificacion | Conjunto |
|---|---|---|---|---|
| cyttic/hmt-trocrscratchreg-stroke1-s42 | 0,5147 | 1,0960 | Codiciosa, sin LM | HHD Option-B test |
| trocrscratchreg (base, sin augmentacion) | no disponible | no disponible | no disponible | no disponible |
| Otras variantes `stroke*` | no disponible | no disponible | no disponible | no disponible |

Los unicos numeros publicados en la informacion disponible son los del modelo en cuestion; no se dispone de resultados comparativos con otros modelos en la model card ni en la ficha del Hub.

## Requisitos de hardware

- VRAM estimada para inferencia en precision completa (FP32): aproximadamente 90 MB solo de pesos (22,4 M parametros); en BF16/FP16, alrededor de 45 MB, mas memoria de activaciones y del encoder visual que no se especifica.
- El modelo cabe holgadamente en cualquier GPU de consumo (GTX 1060, RTX 3060, RTX 4090) y tambien en CPU, siempre que el preprocesado de imagen sea el apropiado.
- Opciones de despliegue: al ser un modelo safetensors de transformers/TrOCR, es compatible con `transformers`, inferencia en CPU con PyTorch y despliegue en frameworks tipo ONNX si se exporta. No consta una version GGUF ni soporte verificado de llama.cpp, vLLM, Ollama o TGI.
- Latencia y throughput: no disponibles.
- El tamano del repositorio es de 0,1 GB, coherente con pesos pequenos en safetensors.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| cyttic/hmt-trocrscratchreg-stroke1-s42 | 22.421.004 | no disponible | CER 0,5147 / WER 1,0960 en HHD Option-B test | cc-by-nc-sa-4.0 | Hugging Face, 0 descargas, 0 likes |
| trocr-base-printed | no disponible | no disponible | no disponible | no disponible | no disponible |
| Otros HTR hebreos | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de modelos comparables documentados en la informacion proporcionada. La comparativa con alternativas de la misma categoria (HTR en hebreo o TrOCR ajustado para manuscritos) no esta disponible.

## Limitaciones y advertencias

- Rendimiento bajo: CER de 0,5147 y WER de 1,0960 indican que mas de la mitad de los caracteres se reconocen incorrectamente en el conjunto de test, por lo que no es apto para produccion sin revision humana o *fine-tuning*.
- Licencia CC BY-NC-SA 4.0: prohibido el uso comercial, obliga a atribuir y a compartir derivados bajo la misma licencia.
- Modelo de investigacion con 0 descargas y 0 likes: no hay validacion comunitaria ni soporte del autor.
- Entrenado sobre un conjunto especifico (`hhd-optionb-split`) excluyendo escritores de desarrollo, lo que puede limitar la generalizacion a escritores, estilos o dominios distintos.
- Solo hebreo: no debe usarse para otros idiomas.
- Decodificacion CTC sin modelo de lenguaje: propenso a errores de secuencia y de normalizacion ortografica.
- No se documenta la composicion del dataset de entrenamiento ni sesgos de los escritores, por lo que no puede evaluarse el sesgo de genero, origen o estilo.
- No se proporcionan requisitos de preprocesado de imagen (resolucion, tipo de linea), lo que puede afectar los resultados si se usa fuera de las condiciones del estudio.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/cyttic/hmt-trocrscratchreg-stroke1-s42
- Conjunto de datos de entrenamiento mencionado: https://huggingface.co/datasets/cyttic/hhd-optionb-split
- No constan articulos, blogs, repositorios ni demos adicionales en la informacion disponible.
