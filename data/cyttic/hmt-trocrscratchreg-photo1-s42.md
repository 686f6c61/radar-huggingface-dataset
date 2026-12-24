# cyttic/hmt-trocrscratchreg-photo1-s42

## Resumen

`cyttic/hmt-trocrscratchreg-photo1-s42` es un modelo de reconocimiento de texto manuscrito (HTR, handwritten text recognition) publicado por el usuario `cyttic` en Hugging Face. Se trata de un checkpoint concreto dentro de un estudio de ablacion sobre aumento de datos (data augmentation) denominado "htr-metrics-transfer": el modelo base es `trocrscratchreg`, la estrategia de aumento aplicada es `photo1` y la semilla de entrenamiento es 42.

El modelo emplea una arquitectura TrOCR entrenada desde cero (scratch) con cabeza de decodificacion CTC, orientada a transcripcion de lineas manuscritas en hebreo (`he`). Cuenta con 22.421.004 parametros y un tamano de repositorio de aproximadamente 0,1 GB en formato safetensors.

Su relevancia es acotada y experimental: no es un modelo listo para produccion, sino un artefacto de investigacion para comparar el efecto de distintas estrategias de aumento sobre metricas HTR. Los resultados reportados por el autor en el split HHD Option-B test con decodificacion greedy y sin modelo de lenguaje son CER 0,5458 y WER 1,1350.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | TrOCR con cabeza CTC (transformer encoder-decoder para HTR, segun nomenclatura `trocrscratchreg` y tag `ctc`) |
| Parametros totales | 22.421.004 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | hebreo (`he`) |
| Licencia | cc-by-nc-sa-4.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo sigue la familia TrOCR (Transformer-based Optical Character Recognition), un modelo de vision-lenguaje que combina un encoder de imagen con un decoder de texto, en este caso con decodificacion CTC (`ctc` en los tags). La variante `scratch` indica que no parte de un backbone preentrenado generico, sino que se entrena desde inicializacion aleatoria, y `reg` sugiere algun tipo de regularizacion aplicada durante el entrenamiento.

El entrenamiento se realizo sobre el split de train de `cyttic/hhd-optionb-split`, excluyendo los escritores del conjunto de desarrollo (dev writers). La estrategia de aumento de datos es `photo1`, una de las variantes del estudio "htr-metrics-transfer", con semilla 42. La evaluacion se hizo sobre el conjunto HHD Option-B test con decodificacion greedy y sin modelo de lenguaje. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion detallada del dataset ni si se aplicaron tecnicas de RLHF o DPO (no aplicables tipicamente a HTR).

## Capacidades

- Reconocimiento de texto manuscrito en hebreo a partir de imagenes de lineas de texto.
- Transcripcion secuencia a secuencia mediante decodificacion CTC o encoder-decoder.
- Evaluacion reproducible: incluye `results.json` con las metricas del experimento.
- Capacidad de servir como baseline o punto de comparacion en estudios de aumento de datos para HTR.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no, solo hebreo (`he`).
- Capacidades especiales: no disponible.

## Casos de uso

- Investigacion en HTR para hebreo: el modelo sirve como fine-tuning base o como checkpoint de referencia para comparar el impacto de distintas estrategias de augmentation (`photo1` frente a otras) sobre CER y WER en el benchmark HHD Option-B.
- Reproduccion de experimentos: permite reproducir la semilla 42 del estudio "htr-metrics-transfer" y verificar las metricas publicadas (CER 0,5458, WER 1,1350) con decodificacion greedy y sin LM.
- Analisis de transferencia de metricas: util para estudiar por que un modelo con CER relativamente alto (0,5458) y WER superior a 1 (1,1350) no es adecuado para transcripcion automatica fiable, pero si para entender el comportamiento del pipeline.
- Prototipado academico de transcripcion de manuscritos hebreos: puede integrarse en cuadernos de investigacion que procesen imagenes de lineas manuscritas para obtener transcripciones preliminares y analizar errores.
- Baseline en articulos: sirve como punto de partida para publicar comparativas en trabajos academicos sobre reconocimiento de escritura hebrea, dado que la licencia CC BY-NC-SA 4.0 restringe el uso comercial.
- Validacion de codigos de evaluacion CTC: al incluir resultados con decodificacion greedy sin LM, es util para probar scripts de calculo de CER y WER antes de aplicar correcciones o modelos de lenguaje.

## Benchmarks y rendimiento

| Conjunto | Decodificacion | CER | WER |
|---|---|---|---|
| HHD Option-B test | Greedy, sin LM | 0,5458 | 1,1350 |

No se han publicado comparaciones contra otros modelos en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en precision completa (FP32): aproximadamente 90 MB solo para pesos (22,4 M de parametros); en FP16 alrededor de 45 MB, sin contar las activaciones ni el encoder de imagen.
- VRAM estimada en BF16/FP16 con batch pequeno: inferior a 1 GB en la mayoria de configuraciones, por lo que cabe sobradamente en GPU consumer (GTX 1660, RTX 3060, RTX 4090, etc.) y en CPU.
- GPUs recomendadas: cualquier GPU con al menos 2 GB de VRAM para inferencia; para fine-tuning, una GPU con 8-16 GB o superior.
- Cabe en consumer GPU: si, practicamente en cualquier GPU moderna.
- Opciones de despliegue: PyTorch con `transformers` (carga via `AutoModelForCTC`/`TrOCR`), exportacion a ONNX no confirmada; vLLM, llama.cpp, Ollama y TGI no son aplicables de forma estandar a este tipo de modelo.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

No se dispone de datos comparativos detallados en la informacion proporcionada. Los modelos comparables tipicamente serian otros checkpoints de la misma familia `trocrscratchreg` del propio autor (`cyttic`) con distintas augmentations y semillas, o modelos TrOCR preentrenados ajustados a hebreo. Se puede indicar como referencia que:

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| cyttic/hmt-trocrscratchreg-photo1-s42 | 22,4 M | no disponible | CC BY-NC-SA 4.0 | Hugging Face |
| Otros checkpoints de la familia trocrscratchreg | no disponible | no disponible | etiquetados como cc-by-nc-sa-4.0 | Hugging Face |
| Otros modelos HTR en hebreo | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Licencia CC BY-NC-SA 4.0: prohibido el uso comercial; cualquier redistribucion debe hacerse bajo la misma licencia y con atribucion.
- Modelo experimental de investigacion, no destinado a produccion; las metricas son bajas (CER 0,5458, WER 1,1350), lo que implica una tasa de errores elevada en transcripcion.
- Solo soporta hebreo (`he`); no es multilingue.
- Riesgo de alucinacion en la transcripcion: con CTC y sin modelo de lenguaje, los errores de secuencia son frecuentes y las metricas reportadas sin LM muestran un WER superior a 1, indicativo de sustituciones, inserciones y borradores elevados.
- No se dispone de informacion sobre sesgos, limite de longitud de secuencia, ni comportamiento sobre imagenes fuera de dominio.
- El checkpoint corresponde a una semilla concreta (42) y una estrategia de augmentation concreta (`photo1`); no debe generalizarse su rendimiento.
- No hay pipeline declarado en el Hub (`Pipeline: no disponible`), lo que puede complicar la carga automatica mediante `pipeline()` sin configuracion explicita.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/cyttic/hmt-trocrscratchreg-photo1-s42
- Conjunto de datos citado: https://huggingface.co/datasets/cyttic/hhd-optionb-split
