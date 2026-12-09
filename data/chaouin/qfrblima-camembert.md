# chaouin/qfrblima-camembert

## Resumen

QFrBLiMa — CamemBERT es un clasificador supervisado de texto que distingue entre frances metropolitano (MFr) y frances de Quebec (QFr). Lo desarrolla el autor chaouin como parte del proyecto QFrBLiMa, un banco de pruebas contrastivo de marcadores linguisticos regionales. El modelo resuelve una tarea acotada: dado un par de frases que difieren en un marcador lexico o morfosintactico regional, asignar una puntuacion de probabilidad a cada variante.

Se trata de un ajuste fino (fine-tuning) del encoder CamemBERT base de almanach, con 110,6 millones de parametros totales y un repositorio de 0,4 GB en formato safetensors. La longitud maxima de secuencia utilizada en entrenamiento e inferencia es de 128 tokens, suficiente para frases y parrafos cortos. La licencia es MIT y el unico idioma declarado es el frances.

Su relevancia es metodologica: no es un modelo generativo ni un asistente, sino una sonda de evaluacion para investigar hasta que punto los encoders de lenguaje capturan variacion dialectal fina. El propio autor advierte que el rendimiento interno (macro-F1 del 97,56 %) no se traslada al reconocimiento contrastivo externo (59,38 % de exactitud por frase en QFrBLiMa), lo que lo convierte en una referencia util para estudiar sobreajuste a la fuente y sesgos de dominio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (CamemBERT base, tipo RoBERTa) para clasificacion de secuencias |
| Parametros totales | 110.623.490 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 128 tokens (longitud maxima de secuencia en entrenamiento e inferencia) |
| Tipos de cuantizacion | no disponible (el autor no publica variantes cuantizadas; al ser safetensors FP32/FP16 admite cuantizacion estandar via transformers/bitsandbytes) |
| Idiomas soportados | frances (fr) |
| Licencia | MIT |
| Formato de pesos | safetensors |
| Tarea | Clasificacion binaria (0 = MFr, 1 = QFr) |
| Etiquetas de clase | 0: frances metropolitano (MFr); 1: frances de Quebec (QFr) |
| Modelo base | camembert/camembert-base (almanach/camembert-base-legacy) |
| Dataset de ajuste | chaouin/qfrblima (corpus supervisado no redistribuido) |
| Tamano del repositorio | 0,4 GB |

## Arquitectura y entrenamiento

El modelo es un encoder Transformer de la familia CamemBERT con una cabeza de clasificacion de secuencias (`AutoModelForSequenceClassification`) de dos clases. No incorpora mecanismos de decodificacion, atencion lineal ni arquitecturas hibridas: es un clasificador discriminativo puro que produce logits por secuencia.

El ajuste fino se realizo sobre un corpus supervisado separado de 938.484 ejemplos (751.288 de entrenamiento, 93.768 de validacion y 93.428 de test), equilibrado por variedad dentro de cada uno de seis generos y en cada particion. Se entrenaron tres epocas con tamano de lote efectivo 32, tasa de aprendizaje 2e-5, longitud maxima de secuencia 128 y semilla 42. El checkpoint de la epoca 3 se selecciono por macro-F1 de validacion. El banco QFrBLiMa se uso exclusivamente para evaluacion externa, nunca para ajuste ni para seleccion de checkpoint. No se documenta RLHF, DPO ni tecnicas de alineacion, algo coherente con la naturaleza discriminativa del modelo.

## Capacidades

- Clasificacion binaria de variedad regional del frances: distingue frances metropolitano (clase 0) de frances de Quebec (clase 1) a nivel de frase.
- Puntuacion de probabilidad por clase mediante softmax sobre los logits (las puntuaciones no estan calibradas).
- Evaluacion contrastiva por pares: dado un par MFr/QFr, el modelo se considera correcto cuando la frase QFr obtiene una puntuacion estrictamente mayor en la clase 1.
- Procesamiento de secuencias cortas de hasta 128 tokens, adecuado para frases, titulares y parrafos breves.
- No soporta generacion de texto, razonamiento, codigo, matematicas, vision, audio, tool calling, function calling ni razonamiento multi-paso.
- No dispone de modo de pensamiento (thinking mode) ni de etiquetas think.
- Capacidad multilingue: limitada al frances; no se declara soporte de otras lenguas.

## Casos de uso

- Investigacion en linguistica de corpus: usar el clasificador como sonda para medir si un texto contiene marcadores del frances de Quebec frente al metropolitano, integrandolo en pipelines de anotacion automatica de corpus.
- Evaluacion de modelos de lenguaje: comparar la sensibilidad dialectal de distintos encoders o LLM frente a este clasificador de referencia sobre el banco QFrBLiMa, siguiendo la metodologia del paper.
- Deteccion de variacion lexica en pares minimos: dado un par de frases que difieren en un unico marcador (por ejemplo, "puzzle" frente a "casse-tete"), ordenar cual se aproxima mas al frances quebequense.
- Filtrado y curaduria de datasets: puntuar grandes lotes de frases francesas para enriquecer o equilibrar conjuntos de datos con representacion regional, con la cautela de que las etiquetas de origen son proxies imperfectos.
- Analisis de localizacion de contenidos: comprobar si una traduccion o adaptacion al frances de Quebec conserva marcadores regionales coherentes frente a una version metropolitana, en contextos editoriales o de marketing.
- Docencia y divulgacion: ilustrar con un modelo abierto y ligero (0,4 GB) como el ajuste fino de un encoder captura senales dialectales y donde falla, usando los resultados publicados como material de clase.
- Reproducibilidad de experimentos: servir como uno de los cinco clasificadores de referencia del proyecto QFrBLiMa para replicar las comparativas del paper en entornos con recursos limitados.

## Benchmarks y rendimiento

| Metrica | Resultado |
|---|---:|
| Macro-F1 en test interno | 97,56 % |
| Exactitud por frase en QFrBLiMa | 59,38 % |
| Macro-F1 por frase en QFrBLiMa | 59,20 % |
| Exactitud estricta por pares en QFrBLiMa | 72,45 % |
| Exactitud estricta por pares (IC 95 %) | 67,97 % – 76,68 % |

La evaluacion externa cubre 1.205 pares contrastivos, 241 marcadores y cinco contextos por marcador. La clasificacion por frase usa un umbral de 0,5 y los empates cuentan como incorrectos. El intervalo de confianza se calcula con 20.000 replicas bootstrap agrupadas por marcador linguistico. No se han publicado en la informacion disponible resultados comparativos frente a otros modelos en la misma tabla.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,5 GB en FP32 y alrededor de 0,25 GB en FP16, dado el tamano de 110,6 millones de parametros.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; tarjetas como RTX 3060, RTX 4060, RTX 4090, A100 o H100 funcionan sin problema, aunque el modelo esta sobredimensionado para estas ultimas.
- Cabe holgadamente en GPU de consumo e incluso en CPU para lotes pequenos; la inferencia en CPU es viable por el reducido numero de parametros y la longitud maxima de 128 tokens.
- Opciones de despliegue: transformers (referencia del autor), Text Embeddings Inference (el modelo declara compatibilidad con endpoints), y en general cualquier runtime que cargue safetensors; al ser un clasificador, no aplican vLLM ni llama.cpp para generacion.
- Latencia y throughput: no disponibles en la informacion proporcionada; por el tamano y la longitud de secuencia, se espera un throughput alto en GPU moderna, pero no se aportan cifras medidas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| QFrBLiMa — CamemBERT | 110,6 M | 128 tokens | Clasificacion MFr/QFr | MIT | Hugging Face |
| CamemBERT base (modelo base) | ~110 M | 512 tokens | Encoder general (MLM) | MIT | Hugging Face |
| Otros clasificadores del banco QFrBLiMa | no disponible | no disponible | Clasificacion MFr/QFr | no disponible | Referenciados en el paper y el repositorio GitHub |

El autor indica que este modelo es uno de cinco clasificadores evaluados en QFrBLiMa, pero la informacion disponible no detalla cuales son los otros cuatro ni sus resultados individuales. No se dispone de comparativas numericas con alternativas en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo esta pensado exclusivamente para investigacion sobre reconocimiento linguistico regional; no debe usarse para inferir el origen o la identidad de una persona.
- Las etiquetas de entrenamiento basadas en la fuente son proxies imperfectos del uso linguistico real; ninguna variedad implica un uso geografico exclusivo.
- Riesgo de sobreajuste a la fuente: el macro-F1 interno del 97,56 % contrasta con el 59,38 % de exactitud por frase en la evaluacion externa, lo que evidencia escasa generalizacion a dominios distintos.
- Las puntuaciones softmax no estan calibradas; no deben interpretarse como probabilidades absolutas sin calibracion previa.
- Ventana de contexto limitada a 128 tokens, insuficiente para documentos largos o analisis a nivel de discurso.
- Solo admite frances; no se declara soporte de otras lenguas ni de variantes regionales distintas de MFr y QFr.
- El corpus supervisado no se redistribuye publicamente y su reconstruccion exacta no ha sido verificada, lo que limita la reproducibilidad completa del entrenamiento.
- Licencia MIT: permite uso comercial, pero el autor no valida usos fuera del ambito de investigacion descrito; conviene revisar las restricciones del corpus de origen documentadas en el repositorio GitHub.
- En produccion, cualquier decision basada en la salida del clasificador deberia acompanarse de validacion humana y de una evaluacion en el dominio concreto de aplicacion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/chaouin/qfrblima-camembert
- Dataset QFrBLiMa: https://huggingface.co/datasets/chaouin/qfrblima
- Repositorio GitHub del proyecto: https://github.com/chaouin/QFrBLiMa
- Documentacion del corpus de entrenamiento: https://github.com/chaouin/QFrBLiMa/tree/main/data/training_corpus
- Resultados de encoders: https://github.com/chaouin/QFrBLiMa/tree/main/results/encoders
- Paper (arXiv): https://arxiv.org/abs/2611.41884
- Referencia Khan et al. (2026): https://aclanthology.org/2026.lrec-1.840/
- Modelo base CamemBERT: https://huggingface.co/almanach/camembert-base
