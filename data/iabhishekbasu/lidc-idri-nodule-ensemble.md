# iabhishekbasu/lidc-idri-nodule-ensemble

## Resumen

LIDC-IDRI nodule ensemble es un conjunto de tres redes neuronales convolucionales (ResNet-152, DenseNet-169 y EfficientNet-B7) ajustadas para clasificacion binaria de recortes de nodulos pulmonares en tomografia computarizada (TC), distinguiendo entre benigno y maligno. Lo publica el autor iabhishekbasu como reproduccion del estudio de Nandita Gautam, Abhishek Basu y Ram Sarkar, e incluye los pesos entrenados en PyTorch junto con las trazas de pesos del ensemble.

El modelo no es un modelo de lenguaje ni un transformer generativo: es un clasificador de imagen medica orientado a investigacion y reproducibilidad. Cada red se inicializa con pesos de ImageNet y se ajusta sobre recortes RGB de 256 x 256 procedentes del dataset LIDC-IDRI, y la prediccion final se obtiene mediante un ensemble calibrado sobre validacion.

Su relevancia reside en la reproducibilidad: el autor libera los state dictionaries, las predicciones de referencia y los digests SHA-256 para replicar los resultados del paper original. El ensemble alcanza un 97,23% de acierto sobre el split de test publicado (1.577 de 1.622 recortes), aunque el propio autor advierte que el rendimiento clinico en pacientes nuevos o exploraciones completas no esta establecido.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Ensemble de CNN: ResNet-152, DenseNet-169 y EfficientNet-B7 (cada una como `Sequential(backbone, head)`) |
| Parametros totales | no disponible (depende de la suma de los tres backbones; no se detalla en la model card) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (clasificador de imagen, entrada 256 x 256 RGB) |
| Tipos de cuantizacion | no disponible (se distribuyen state dictionaries en PyTorch, sin versiones cuantizadas) |
| Idiomas soportados | no aplica (modelo de vision) |
| Licencia | no disponible |
| Formato de pesos | PyTorch state dictionaries (`.pth`/`.pt`), cargados con `weights_only=True`; digests en `SHA256SUMS` |

## Arquitectura y entrenamiento

El modelo combina tres arquitecturas convolucionales independientes inicializadas con pesos de ImageNet y ajustadas con semilla 43 sobre recortes de nodulos pulmonares. Cada red se compone de un backbone (ResNet-152, DenseNet-169 o EfficientNet-B7) seguido de una cabeza de clasificacion binaria. Los recortes de entrada son RGB, redimensionados a 256 x 256 y normalizados con las medias y desviaciones tipicas de ImageNet. La salida es una etiqueta binaria: benigno = 0, maligno = 1.

El ensemble se construye a partir de dos trazas de pesos calculadas: una calibrada sobre validacion y otra segun la seccion 4.3 del paper original (calibrada sobre test). Ambas producen las mismas decisiones sobre el split liberado. El autor proporciona `reference_predictions.csv` con las probabilidades recalculadas en CPU usando los pesos derivados de validacion, y advierte que pueden aparecer pequenas diferencias numericas entre dispositivos. No se detalla en la informacion disponible el numero de tokens ni la composicion exacta del dataset de entrenamiento mas alla de su origen en LIDC-IDRI.

## Capacidades

- Clasificacion binaria de recortes de nodulos pulmonares en TC (benigno frente a maligno).
- Ensemble de tres arquitecturas CNN con pesos calibrados sobre validacion.
- Reproducibilidad: state dictionaries, predicciones de referencia y digests SHA-256 incluidos.
- Inferencia en CPU y GPU (PyTorch), con resultados practicamente identicos entre dispositivos.
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso.
- No tiene capacidades multilingues ni de generacion de texto.
- No dispone de modo thinking, vision general, audio ni otras capacidades especiales.

## Casos de uso

- Reproduccion de resultados academicos: permite replicar el estudio de Gautam, Basu y Sarkar cargando los state dictionaries y comparando las predicciones con `reference_predictions.csv`, lo que facilita la verificacion independiente de las cifras publicadas.
- Investigacion en clasificacion de nodulos pulmonares: sirve como linea base para comparar nuevas arquitecturas o tecnicas de aumento de datos sobre el mismo split de LIDC-IDRI.
- Docencia en imagen medica: el ensemble y sus tres backbones permiten ilustrar tecnicas de ensemble, calibracion de pesos y evaluacion con matrices de confusion en un caso real.
- Desarrollo de pipelines de preprocesado: el formato de entrada (RGB 256 x 256, normalizacion ImageNet) sirve como referencia para construir etapas de carga y normalizacion de recortes de TC.
- Analisis de sensibilidad y especificidad: con 260 verdaderos positivos, 23 falsos positivos y 22 falsos negativos sobre 282 malignos, el modelo permite estudiar el equilibrio entre sensibilidad y especificidad en cribado asistido.
- Evaluacion de robustez entre dispositivos: la comparacion de probabilidades CPU frente a GPU permite medir la estabilidad numerica de un ensemble en distintos entornos de inferencia.
- Prototipado de herramientas de apoyo a la decision: como componente de investigacion en un sistema que marque recortes sospechosos para revision por radiólogos, siempre con validacion clinica adicional.

## Benchmarks y rendimiento

| Metrica | Resultado |
|---|---|
| Acierto en test (ensemble calibrado en validacion) | 97,23% (1.577 de 1.622 recortes) |
| Verdaderos positivos (malignos detectados) | 260 de 282 |
| Falsos positivos | 23 |
| Falsos negativos | 22 |
| Paper original (referencia) | 19 falsos positivos y 26 falsos negativos |

No se han publicado en la informacion disponible resultados de benchmarks estandar como MMLU, HumanEval o GSM8K, que no aplican a un clasificador de imagen. Las unicas cifras disponibles son las del split de test descrito.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con tres backbones de gran tamano (ResNet-152, DenseNet-169, EfficientNet-B7) en precision FP32 se requiere probablemente una GPU con al menos 8-16 GB, aunque el dato no se confirma en la model card.
- GPU recomendadas: no especificadas; el autor menciona inferencia en CPU como opcion valida para replicar las predicciones de referencia.
- Cabe en GPU de consumo: probablemente si en tarjetas con 8 GB o mas en FP32, aunque no se documenta.
- Opciones de despliegue: PyTorch nativo (carga de state dictionaries con `weights_only=True`); no se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto/entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| LIDC-IDRI nodule ensemble (este) | no disponible | 256 x 256 RGB | 97,23% acierto en test; 23 FP / 22 FN | no disponible | Hugging Face |
| Estudio original de Gautam, Basu y Sarkar | no disponible | no disponible | 19 FP / 26 FN segun el paper | no disponible | Publicacion DOI |
| Otras reproducciones de LIDC-IDRI | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de informacion suficiente para comparar con alternativas concretas de la misma categoria mas alla de la referencia al paper original.

## Limitaciones y advertencias

- El rendimiento clinico en pacientes nuevos o en exploraciones completas de TC no esta establecido; el split publico carece de identificadores de paciente.
- Riesgo de sesgo: el dataset LIDC-IDRI tiene una distribucion concreta de casos y el modelo puede no generalizar a otras poblaciones o protocolos de adquisicion.
- Riesgo de alucinacion en el sentido de falsos positivos y falsos negativos: 23 FP y 22 FN sobre el split de test, con implicaciones clinicas potencialmente graves si se usa sin supervision.
- Limitacion de entrada: solo clasifica recortes individuales de 256 x 256, no exploraciones completas ni volumenes 3D.
- Diferencias numericas entre CPU y GPU pueden alterar ligeramente las probabilidades, aunque no las decisiones en el split liberado.
- Licencia no disponible: no se puede confirmar el uso comercial; debe verificarse antes de cualquier despliegue en produccion.
- No es un dispositivo medico ni sustituye el diagnostico profesional; su uso debe limitarse a investigacion y validacion.

## Enlaces

- Hugging Face: https://huggingface.co/iabhishekbasu/lidc-idri-nodule-ensemble
- Dataset: https://huggingface.co/datasets/iabhishekbasu/lidc-idri-nodule-crops
- Paper: https://doi.org/10.1007/s00521-023-09130-7
- Repositorio quickstart: https://github.com/iabh1shekbasu/LungCancerDetectionEnsemble#replay-the-released-checkpoints
