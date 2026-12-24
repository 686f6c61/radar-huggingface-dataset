# cyttic/hmt-trocrscratchstem-photo2-s42

## Resumen

`cyttic/hmt-trocrscratchstem-photo2-s42` es un modelo de reconocimiento de texto manuscrito (HTR, Handwritten Text Recognition) para hebreo, publicado por el usuario `cyttic` en Hugging Face. Se trata de un modelo basado en la arquitectura TrOCR con decodificacion CTC y cabeza de clasificacion sobre vocabulario de caracteres hebreos, entrenado desde cero ("scratch") como parte de un estudio de aumento de datos denominado `htr-metrics-transfer`.

El modelo corresponde a una ablacion concreta: la variante de aumento `photo2` con semilla aleatoria 42, entrenada sobre el conjunto `cyttic/hhd-optionb-split` excluyendo los escritores de validacion (dev writers). El autor reporta sobre el conjunto de test HHD Option-B, con decodificacion greedy y sin modelo de lenguaje, un CER de 0,0861 y un WER de 0,3797.

Su relevancia es acotada pero util: sirve como referencia reproducible para evaluar el efecto de aumentos fotograficos en tareas HTR en hebreo, y como punto de partida para desarrolladores que necesiten un checkpoint CTC ligero (unos 24,9 millones de parametros totales, repo de 0,1 GB) sobre alfabeto hebreo. La licencia CC-BY-NC-SA 4.0 restringe el uso comercial, por lo que su aplicacion practica principal es la investigacion academica y la comparacion experimental.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | TrOCR (codificador-decoder transformer) con decodificacion CTC |
| Parametros totales | 24.928.588 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | hebreo (he) |
| Licencia | CC-BY-NC-SA 4.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo sigue el diseno TrOCR combinado con una cabeza CTC en lugar de la generacion autoregresiva habitual. La arquitectura transformadora procesa la imagen de la linea o region manuscrita como entrada y emite una secuencia de caracteres mediante CTC, lo que simplifica la decodificacion (greedy en la evaluacion reportada) y evita la necesidad de un decoder autoregresivo en produccion.

El entrenamiento se realizo desde cero (no es un fine-tuning de un checkpoint preentrenado de TrOCR) sobre `cyttic/hhd-optionb-split`, con los escritores de validacion excluidos del conjunto de entrenamiento para evitar fuga de datos. La variante `photo2` corresponde a un esquema de aumento fotografico (perturbaciones de iluminacion, contraste, ruido y similares), y la semilla 42 garantiza la reproducibilidad de la inicializacion y del orden de los datos. No se describe en la model card el volumen de imagenes, el numero de pasos de entrenamiento, la composicion exacta del dataset ni el uso de tecnicas como RLHF o DPO (no aplicables en una tarea CTC supervisada).

## Capacidades

- Reconocimiento de texto manuscrito (HTR) en hebreo, caracter por caracter, mediante CTC.
- Decodificacion greedy sin modelo de lenguaje adicional (esta es la configuracion con la que se midio el rendimiento).
- Salida de transcripcion lineal de una linea o region de imagen manuscrita.
- Evaluacion con metricas CER y WER, documentadas en `results.json`.
- No se reporta soporte de tool calling, agentes, razonamiento multi-paso, vision generativa ni audio.
- No es un modelo de generacion de texto libre: su dominio es estrictamente la transcripcion OCR/HTR.

## Casos de uso

- Investigacion en HTR para hebreo: comparar sistematicamente el efecto del aumento `photo2` frente a otras variantes del estudio `htr-metrics-transfer` usando la misma semilla y el mismo split.
- Transcipcion de manuscritos historicos en hebreo dentro de proyectos de humanidades digitales: el modelo emite transcripciones por linea con CER de 0,0861 sobre el test HHD Option-B, util como base de recuperacion documental.
- Generacion de lineas base en pipelines de digitalizacion: usar el checkpoint como detector inicial de texto manuscrito sobre el que aplicar correccion posterior con un modelo de lenguaje hebreo.
- Prototipado ligero en CPU o GPU consumer: con 24,9 millones de parametros y un repo de 0,1 GB, es viable cargarlo en memoria sin infraestructura dedicada para experimentos de transcripcion.
- Evaluacion de robustez a perturbaciones fotograficas: el checkpoint esta entrenado especificamente con aumento `photo2`, por lo que sirve como referencia para medir derivas de CER/WER ante cambios de iluminacion o calidad de escaneo.
- Reproducibilidad de experimentos: semilla 42, split documentado y `results.json` permiten replicar las cifras del autor y contrastarlas con otras configuraciones.

## Benchmarks y rendimiento

| Benchmark | Resultado |
|---|---|
| CER (HHD Option-B test, greedy, sin LM) | 0,0861 |
| WER (HHD Option-B test, greedy, sin LM) | 0,3797 |

No se han publicado resultados de benchmarks en la informacion disponible mas alla de las metricas CER y WER indicadas por el autor.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la model card; con 24,9 millones de parametros, los pesos en safetensors (~0,1 GB) requieren una huella inferior a 1 GB en precision completa.
- GPU recomendadas: no se especifican; por tamano del modelo, cualquier GPU consumer moderna (RTX 3060, RTX 4060, RTX 4090) seria suficiente en teoria, aunque no hay datos publicados de latencia.
- Cabe en GPU consumer: si, dado el tamano del checkpoint (0,1 GB de repo), aunque el autor no publica mediciones.
- Opciones de despliegue: no se documentan; al usar formato safetensors, es compatible con librerias estandar de transformers si el codigo de modelo esta disponible, pero no se menciona soporte de vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| cyttic/hmt-trocrscratchstem-photo2-s42 | 24.928.588 | no disponible | CER 0,0861; WER 0,3797 (HHD Option-B test) | CC-BY-NC-SA 4.0 | Hugging Face |
| Otras variantes del estudio htr-metrics-transfer del mismo autor | no disponible | no disponible | no disponible | no disponible | no disponible |
| TrOCR original (fine-tuning) | no disponible en la informacion proporcionada | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos comparativos de modelos alternativos en la informacion proporcionada.

## Limitaciones y advertencias

- Licencia CC-BY-NC-SA 4.0: prohibido el uso comercial y obligatoria la atribucion y comparticion igual (share-alike) de derivados.
- Dominio limitado al hebreo y a tareas HTR; no debe emplearse como modelo de lenguaje general.
- La evaluacion se realiza con decodificacion greedy y sin modelo de lenguaje; el rendimiento en produccion puede variar segun la calidad de las imagenes y el preprocesamiento.
- El checkpoint pertenece a un estudio de ablacion con una semilla concreta (42) y un aumento especifico (`photo2`); sus cifras no son extrapolables a otros datasets ni a otros idiomas.
- El conjunto de entrenamiento excluye los escritores de validacion, por lo que el modelo puede degradarse ante estilos de escritura no vistos.
- Riesgo de alucinacion de caracteres en regiones de imagen de baja calidad: historico y comun en modelos CTC, no cuantificado por el autor.
- No hay informacion sobre sesgos, composicion demografica de los escritores ni sobre el dominio historico o contemporaneo de los manuscritos.
- No se documenta soporte de cuantizacion ni de despliegue en frameworks de inferencia de alto rendimiento.
- Descargas y likes nulos en el momento de la consulta: el modelo no cuenta con validacion externa de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/cyttic/hmt-trocrscratchstem-photo2-s42
