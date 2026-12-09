# chaouin/qfrblima-roberta-base

## Resumen

QFrBLiMa — RoBERTa-base es un clasificador supervisado de variantes regionales del frances, desarrollado por el autor chaouin, que distingue entre frances metropolitano (MFr) y frances de Quebec (QFr). Se obtiene mediante fine-tuning de FacebookAI/roberta-base sobre un corpus supervisado de 938.484 ejemplos y forma parte de un conjunto de cinco clasificadores evaluados sobre QFrBLiMa, un benchmark contrastivo de marcadores linguisticos regionales.

El modelo resuelve una tarea acotada de clasificacion binaria de texto: dado un enunciado en frances, devuelve una puntuacion softmax para la clase 1 (QFr) frente a la clase 0 (MFr). Su relevancia es metodologica: sirve como referencia para investigar hasta que punto los codificadores tipo transformer reconocen marcadores lexicos regionales cuando se evaluan de forma contrastiva, es decir, emparejando la misma idea expresada en ambas variedades.

Con 124,6 millones de parametros y una ventana de 128 tokens, es un modelo pequeno y ligero, pensado exclusivamente para investigacion linguistica y no para inferir el origen o la identidad de personas. Su licencia MIT y su compatibilidad con text-embeddings-inference facilitan su reproduccion en entornos academicos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (RoBERTa-base) con cabeza de clasificacion de secuencias |
| Parametros totales | 124.647.170 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 128 tokens (longitud maxima de secuencia usada en entrenamiento) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | frances (fr) |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de RoBERTa-base, un transformer encoder de 12 capas y 124 millones de parametros, al que se anade una cabeza de clasificacion para dos clases. El fine-tuning se realizo sobre un corpus supervisado separado de 938.484 ejemplos (751.288 de entrenamiento, 93.768 de validacion y 93.428 de test), balanceado por variedad dentro de cada uno de seis generos y de cada particion. Se entrenaron tres epocas con tamano de lote efectivo de 32, tasa de aprendizaje de 2e-5, longitud maxima de secuencia de 128 y semilla 42; el checkpoint de la epoca 3 se selecciono por macro-F1 de validacion.

El benchmark QFrBLiMa se uso unicamente para evaluacion externa, no para el ajuste ni para la seleccion del checkpoint. El corpus supervisado y sus particiones no se redistribuyen publicamente, siguiendo el trabajo de Khan et al. (2026), y su reconstruccion exacta no ha sido verificada. No se documentan innovaciones arquitectonicas adicionales ni tecnicas de RLHF o DPO: se trata de un fine-tuning supervisado convencional.

## Capacidades

- Clasificacion binaria de texto frances en dos clases: clase 0 (frances metropolitano, etiqueta heredada FI) y clase 1 (frances de Quebec, etiqueta heredada FQ).
- Puntuacion softmax por clase, utilizable para evaluacion contrastiva por pares.
- Procesamiento de secuencias de hasta 128 tokens.
- Compatibilidad con la libreria transformers y con text-embeddings-inference.
- No soporta generacion de texto, tool calling, razonamiento multi-paso, vision ni audio.
- No dispone de modo thinking ni de capacidades de agente.
- Capacidad multilingue limitada al frances; no se documenta soporte de otras lenguas.

## Casos de uso

- Investigacion en linguistica de corpus: medir la sensibilidad de un codificador transformer a marcadores lexicos regionales del frances comparando pares de enunciados equivalentes en MFr y QFr.
- Evaluacion de benchmarks contrastivos: usar el modelo como una de las cinco referencias sobre QFrBLiMa para estudiar la brecha entre precision de clasificacion interna y reconocimiento contrastivo.
- Analisis de variacion dialectal en textos digitales: clasificar muestras de foros, redes sociales o prensa regional para estudiar la distribucion de marcadores quebequenses frente a metropolitanos, siempre con fines de investigacion agregada.
- Reproducibilidad academica: servir de linea base ligera (124 M de parametros) para comparar con otros codificadores o con modelos mayores en tareas de identificacion de variedades.
- Filtrado y anotacion auxiliar de datasets: preetiquetar corpus franceses por variedad regional antes de una revision humana, aprovechando su bajo coste computacional.
- Docencia y experimentacion: ejemplo practico de fine-tuning de RoBERTa para clasificacion de secuencias con licencia MIT y pesos en safetensors, facil de desplegar en entornos con recursos limitados.

## Benchmarks y rendimiento

| Metrica | Resultado |
|---|---:|
| Macro-F1 en test interno | 96,36 % |
| Precision por frase en QFrBLiMa | 54,27 % |
| Macro-F1 por frase en QFrBLiMa | 53,68 % |
| Precision estricta por pares en QFrBLiMa | 59,67 % |
| Intervalo de confianza al 95 % (pares) | 54,94 %–64,32 % |

La evaluacion externa cubre 1.205 pares contrastivos, 241 marcadores y cinco contextos por marcador; la clasificacion por frase usa umbral de 0,5 y el intervalo se calcula con 20.000 replicas bootstrap agrupadas por marcador linguistico. No se han publicado en la informacion disponible resultados comparativos con otros modelos en esta tabla.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en precision completa (124 M de parametros, aproximadamente 0,5 GB de pesos); en fp16 alrededor de 0,25 GB.
- GPU recomendadas: cualquier GPU consumer moderna es suficiente; una RTX 3060, RTX 4060 o superior permite lotes grandes sin problemas. En A100 o H100 el modelo queda muy sobredimensionado para la GPU.
- Cabe en GPU consumer y tambien en CPU para inferencia por lotes de tamano moderado.
- Opciones de despliegue: transformers (PyTorch), text-embeddings-inference y endpoints compatibles; no se documentan pesos GGUF ni soporte nativo en llama.cpp u Ollama.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| QFrBLiMa — RoBERTa-base | 124,6 M | 128 tokens | Clasificacion MFr/QFr | MIT | Hugging Face |
| FacebookAI/roberta-base | 124,6 M | 512 tokens | Modelo base enmascarado | MIT | Hugging Face |
| Otros clasificadores de QFrBLiMa | no disponible | no disponible | Clasificacion MFr/QFr | no disponible | GitHub del proyecto |

La model card indica que este modelo es uno de cinco clasificadores evaluados sobre QFrBLiMa, pero no detalla en la informacion disponible los nombres, tamanos ni resultados de los otros cuatro. No se dispone de comparativas con modelos especificos de identificacion de dialectos del frances.

## Limitaciones y advertencias

- Uso previsto exclusivamente para investigacion sobre reconocimiento linguistico regional; no debe emplearse para inferir el origen o la identidad de una persona.
- Las etiquetas de entrenamiento basadas en la fuente son proxies imperfectos del uso linguistico real; ninguna variedad implica un uso geografico exclusivo.
- La alta puntuacion interna (96,36 % macro-F1) no garantiza el reconocimiento contrastivo ni la generalizacion a otros dominios: en QFrBLiMa la precision por pares cae al 59,67 %.
- Las puntuaciones softmax no estan calibradas; en evaluacion contrastiva los empates cuentan como incorrectos.
- Corpus supervisado no redistribuido publicamente y reconstruccion exacta no verificada, lo que limita la reproducibilidad completa del entrenamiento.
- Ventana de contexto de solo 128 tokens, insuficiente para documentos largos.
- Soporte limitado al frances; no se documenta comportamiento en otras lenguas.
- Riesgo de alucinacion no aplicable en sentido generativo por ser un clasificador, pero si de sobreinterpretacion de las puntuaciones.
- Licencia MIT, compatible con uso comercial, aunque el uso etico queda restringido por la finalidad de investigacion declarada por el autor.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/chaouin/qfrblima-roberta-base
- Dataset QFrBLiMa: https://huggingface.co/datasets/chaouin/qfrblima
- Repositorio GitHub del proyecto: https://github.com/chaouin/QFrBLiMa
- Resultados de evaluacion de encoders: https://github.com/chaouin/QFrBLiMa/tree/main/results/encoders
- Documentacion del corpus de entrenamiento: https://github.com/chaouin/QFrBLiMa/tree/main/data/training_corpus
- Paper QFrBLiMa en arXiv: https://arxiv.org/abs/2611.41884
- Referencia Khan et al. (2026): https://aclanthology.org/2026.lrec-1.840/
- Modelo base RoBERTa-base: https://huggingface.co/FacebookAI/roberta-base
