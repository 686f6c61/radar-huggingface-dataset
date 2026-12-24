# cyttic/hmt-trocrscratchreg-photo3-s42

## Resumen

`cyttic/hmt-trocrscratchreg-photo3-s42` es un modelo de reconocimiento de texto manuscrito (HTR, *handwritten text recognition*) desarrollado por el usuario `cyttic`, con 22,4 millones de parametros y pesos en formato safetensors (tamano del repositorio: 0,1 GB). Forma parte de un estudio de aumento de datos denominado `htr-metrics-transfer`, concretamente la variante con aumento `photo3` y semilla 42, sobre una arquitectura TrOCR entrenada desde cero (`trocrscratchreg`).

El modelo esta especializado en transcripcion de manuscrito en hebreo (`he`) mediante un esquema de decodificacion CTC y decodificacion voraz (*greedy decoding*) sin modelo de lenguaje. Se entrena con el split de entrenamiento de `cyttic/hhd-optionb-split` excluyendo a los escritores del conjunto de desarrollo, y se evalua sobre el test HHD Option-B.

Su relevancia es acotada pero clara: no es un modelo generalista, sino un punto experimental reproducible (semilla 42, aumento `photo3`) dentro de una comparativa de tecnicas de aumento para HTR en hebreo. Su utilidad principal es para investigadores que replican el estudio o necesitan una linea base de CTC sobre TrOCR con datos aumentados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | TrOCR con cabeza CTC (entrenado desde cero, `trocrscratchreg`) |
| Parametros totales | 22.421.004 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos safetensors sin cuantizaciones publicadas) |
| Idiomas soportados | Hebreo (`he`) |
| Licencia | CC BY-NC-SA 4.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura TrOCR (Transformer encoder-decoder aplicado a imagen de texto) adaptada a reconocimiento con decodificacion CTC: el encoder procesa la imagen de la linea manuscrita y una cabeza CTC produce la secuencia de caracteres. La variante `trocrscratchreg` indica que el backbone se inicializa desde cero (no desde un checkpoint preentrenado) y que se incorpora regularizacion durante el entrenamiento.

El entrenamiento usa el split de entrenamiento de `cyttic/hhd-optionb-split`, del que se excluyen los escritores presentes en el conjunto de desarrollo, y se aplica el aumento de datos `photo3` (una de las condiciones del estudio de transferencia de metricas de HTR). La semilla es 42. La evaluacion emplea decodificacion voraz sin modelo de lenguaje sobre el conjunto de test HHD Option-B. No se detalla en la informacion disponible el numero de tokens de texto, la composicion completa del dataset ni el uso de RLHF o DPO (en HTR via CTC no es esperable). Los detalles completos del experimento se remiten al archivo `results.json` citado en la model card, cuyo contenido no esta disponible en la informacion proporcionada.

## Capacidades

- Reconocimiento de texto manuscrito (HTR) en hebreo sobre imagenes de texto.
- Decodificacion CTC con salida de caracteres mediante decodificacion voraz.
- Entrenado de forma especifica para el dominio del corpus HHD Option-B (transcripcion de lineas manuscritas).
- No dispone de soporte documentado de tool calling, function calling ni agentes.
- No dispone de modo *thinking*, vision generativa ni capacidades de audio (solo vision de entrada para OCR/HTR).
- Capacidad multilingue limitada al hebreo declarado (`he`).

## Casos de uso

- Investigacion reproducible en HTR: el modelo permite replicar la condicion `photo3` / semilla 42 del estudio `htr-metrics-transfer` y comparar CER/WER frente a otras configuraciones del mismo autor.
- Linea base para comparativas de aumento de datos: sirve como referencia cuantitativa (CER 0,5381; WER 1,1341 en HHD Option-B test) para medir si otros esquemas de aumento o inicializaciones mejoran la transcripcion.
- Digitalizacion de manuscritos historicos en hebreo en entornos de investigacion: transcripcion automatica de lineas manuscritas cuyos resultados se revisan manualmente, dado el nivel de error actual.
- Etiquetado asistido para construir nuevos corpus HHD: generar transcripciones preliminares que luego se corrigen en anotacion humana, acelerando la creacion de datos de entrenamiento.
- Estudio del efecto de la regularizacion en TrOCR sin preentrenamiento: evaluar el comportamiento de `trocrscratchreg` frente a variantes con backbone preentrenado en un corpus controlado.
- Analisis de errores por escritor: al excluir los escritores de desarrollo del entrenamiento, el modelo permite estudiar generalizacion a escritores no vistos.
- Docencia y prototipado en OCR/HOY: ejemplo compacto (22,4 M de parametros, repositorio de 0,1 GB) para demostrar un pipeline HTR con CTC en notebooks o entornos con recursos limitados.

## Benchmarks y rendimiento

Resultados publicados en la model card sobre el test HHD Option-B, con decodificacion voraz y sin modelo de lenguaje:

| Metrica | Valor (HHD Option-B test) |
|---|---|
| CER | 0,5381 |
| WER | 1,1341 |
| Decodificacion | Greedy, sin LM |
| Aumento aplicado | photo3 |
| Semilla | 42 |

No se han publicado resultados de otros benchmarks (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. El WER superior a 1,0 indica que el modelo, en su configuracion actual, produce sustituciones e inserciones en exceso, algo frecuente en CTC voraz sin modelo de lenguaje sobre hebreo manuscrito.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo tiene 22,4 M de parametros; a precision completa en FP32 ocupa aproximadamente 90 MB en pesos, y en FP16 unos 45 MB. Con margen para activaciones y batching, cabe en menos de 1 GB de VRAM.
- GPUs recomendadas: cualquier GPU consumer es suficiente; RTX 3090, RTX 4090, A100 y H100 se emplearian con holgura y permitirian lotes grandes de evaluacion.
- Cabe en GPU consumer: si, en practicamente cualquier GPU con mas de 1-2 GB de VRAM, e incluso en CPU para inferencia por lotes pequenos.
- Opciones de despliegue: al publicarse solo pesos safetensors y carecer de configuracion de librerias documentada (pipeline no disponible en el Hub), alternativas razonables son cargar con `transformers` si la arquitectura es compatible, exportar a ONNX o TorchScript, o convertirlo a GGUF mediante herramientas de conversion de vision si se necesita ejecucion en CPU. vLLM, TGI u Ollama solo son aplicables si se empaqueta con un runtime compatible, lo que no esta documentado.
- Latencia y throughput: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Metrica HHD test | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| cyttic/hmt-trocrscratchreg-photo3-s42 | 22,4 M | No disponible | CER 0,5381; WER 1,1341 | CC BY-NC-SA 4.0 | Hub, safetensors |
| Otras variantes del estudio `htr-metrics-transfer` (otros aumentos/semillas) | No disponible | No disponible | No disponible | No disponible | No documentado en esta informacion |
| TrOCR preentrenado del estandar temprano (TrOCR-Base) | ~334 M | No disponible | No aplica al dominio hebreo/HHD | No disponible | Publicado en Hub, pero fuera del dominio |
| Modelos HTR historicos tipo Kraken / Calamari | No disponible | No disponible | No aplica al mismo corpus | No disponible | No comparable directamente |

No hay datos de otros modelos del mismo autor en la informacion proporcionada; la comparativa dentro del estudio `htr-metrics-transfer` requeriria revisar el repositorio del proyecto y `results.json`.

## Limitaciones y advertencias

- Licencia CC BY-NC-SA 4.0: prohibido el uso comercial; cualquier uso derivado debe publicarse con la misma licencia y con atribucion.
- Rendimiento debil documentado: CER 0,5381 y WER 1,1341 en el test HHD Option-B con decodificacion voraz sin LM. El WER superior a 1,0 implica exceso de errores de sustitucion e insercion; no es apto para produccion sin correccion humana o un LM acoplado.
- Entrenado desde cero (`trocrscratchreg`), lo que limita su generalizacion fuera del corpus HHD.
- El entrenamiento excluye los escritores del conjunto de desarrollo, por lo que su comportamiento esta condicionado al split concreto; cambiar el dominio puede degradar aun mas el resultado.
- Idioma unico declarado (hebreo); no hay evidencia de capacidades multilingues.
- No se publica configuracion de pipeline ni forma de carga en el Hub (`pipeline: no disponible`), lo que anade friccion de integracion.
- Sesgos: no disponible en la informacion proporcionada; cabria sospechar sesgo hacia la distribucion de escritores, estilos y condiciones fotograficas del corpus HHD.
- Riesgo de alucinacion en el sentido de transcripciones incorrectas a caracteres inexistentes en la imagen, propio de CTC sin modelo de lenguaje.
- El modelo tiene 0 descargas y 0 likes en el Hub en el momento de los datos: es un artefacto experimental, no un modelo con validacion comunitaria.
- La model card delega los detalles experimentales a `results.json`, que no esta disponible en la informacion proporcionada.

## Enlaces

- Hugging Face: https://huggingface.co/cyttic/hmt-trocrscratchreg-photo3-s42
- Dataset de entrenamiento citado: `cyttic/hhd-optionb-split` (no se ha proporcionado URL directa)
- Otros enlaces (papers, blogs, repos, demos): no disponible en la informacion proporcionada
