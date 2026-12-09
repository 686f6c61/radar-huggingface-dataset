# chaouin/qfrblima-moderncamembert

## Resumen

QFrBLiMa — ModernCamemBERT es un clasificador supervisado de texto que distingue entre frances metropolitano (MFr) y frances de Quebec (QFr). Lo desarrolla el autor chaouin como parte del proyecto QFrBLiMa, un benchmark contrastivo de marcadores linguisticos regionales, y se construye mediante fine-tuning del modelo base almanach/moderncamembert-base. Su proposito es la investigacion en reconocimiento de variedades linguisticas regionales, no la inferencia de origen o identidad de personas.

Arquitectura ModernBERT (encoder transformer) con 136.089.602 parametros y una cabeza de clasificacion binaria de secuencia. Se entrena con secuencias de hasta 128 tokens, lo que condiciona el uso a fragmentos cortos de texto. La relevancia actual radica en que aborda una tarea poco cubierta (discriminacion de variantes regionales del frances) con un benchmark externo controlado y un intervalo de confianza reportado, lo que permite evaluar de forma reproducible la capacidad real de generalizacion frente a la puntuacion interna.

El modelo forma parte de un conjunto de cinco clasificadores evaluados sobre el benchmark QFrBLiMa (1.205 pares contrastivos, 241 marcadores, cinco contextos por marcador). Su rendimiento interno (macro-F1 97,09%) contrasta con el externo (exactitud por frase 56,97%, exactitud por pares estricta 69,38%), lo que ilustra la dificultad de la tarea fuera del dominio de entrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ModernBERT (encoder transformer) con cabeza de clasificacion de secuencia |
| Parametros totales | 136.089.602 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 128 tokens (longitud maxima de secuencia usada en entrenamiento) |
| Tipos de cuantizacion | no disponible (pesos safetensors; no se documentan cuantizaciones oficiales) |
| Idiomas soportados | frances (fr), con foco en frances metropolitano y frances de Quebec |
| Licencia | MIT |
| Formato de pesos | safetensors |
| Pipeline | text-classification |
| Etiquetas de clase | 0 = frances metropolitano (MFr, etiqueta heredada `FI`); 1 = frances de Quebec (QFr, etiqueta heredada `FQ`) |
| Tamano del repositorio | 0,5 GB |
| Modelo base | almanach/moderncamembert-base |
| Dataset de evaluacion | chaouin/qfrblima |
| Descargas | 30 |
| Likes | 0 |

## Arquitectura y entrenamiento

El modelo es un encoder transformer de la familia ModernBERT, inicializado desde almanach/moderncamembert-base y adaptado mediante fine-tuning supervisado para clasificacion binaria de secuencia. La cabeza de clasificacion produce logits sobre dos clases (MFr y QFr); las puntuaciones softmax no estan calibradas, por lo que se usan como ranking relativo y no como probabilidad calibrada.

El entrenamiento se realizo sobre un corpus supervisado separado de 938.484 ejemplos (751.288 de entrenamiento, 93.768 de validacion y 93.428 de test), balanceado por variedad dentro de cada uno de seis generos y en cada particion. Se usaron tres epocas, tamano de lote efectivo de 32, tasa de aprendizaje 2e-5, longitud maxima de secuencia de 128 y semilla 42. El checkpoint de la epoca 2 se selecciono por macro-F1 de validacion. El benchmark QFrBLiMa se uso exclusivamente para evaluacion externa, no para fine-tuning ni para seleccion de checkpoint. Siguiendo a Khan et al. (2026), el corpus supervisado y sus particiones no se redistribuyen publicamente; la documentacion de procedencia y restricciones de uso esta en el repositorio de GitHub del proyecto. No se documenta en la informacion disponible el uso de RLHF, DPO ni tecnicas de decodificacion especulativa, algo esperable en un encoder de clasificacion.

## Capacidades

- Clasificacion binaria de texto: asigna una puntuacion a cada frase segun su probabilidad de ser frances de Quebec frente a frances metropolitano.
- Evaluacion contrastiva por pares: permite comparar dos frases (una MFr y una QFr) y determinar cual obtiene mayor puntuacion de clase 1; un empate cuenta como incorrecto en la evaluacion estricta.
- Deteccion de marcadores linguisticos regionales en fragmentos cortos (hasta 128 tokens).
- Procesamiento por lotes con tokenizador rapido (`use_fast=True`) y truncado/padding estandar de transformers.
- Integracion con el ecosistema transformers y con text-embeddings-inference (tag `text-embeddings-inference` y `endpoints_compatible`).
- No dispone de generacion de texto, razonamiento, codigo, matematicas, vision ni audio.
- No documenta soporte de tool calling ni de agentes multi-paso (es un clasificador, no un modelo generativo).
- Capacidad multilingue limitada al frances; no se reporta cobertura de otras lenguas.

## Casos de uso

- Investigacion en dialectologia computacional: usar el modelo para medir la separabilidad de marcadores regionales entre MFr y QFr sobre corpus anotados, comparando la puntuacion por pares con juicios humanos y con los otros cuatro clasificadores del benchmark QFrBLiMa.
- Filtrado y anotacion de corpus: clasificar grandes volumenes de frases francesas para enriquecer o depurar conjuntos de datos con etiqueta de variedad regional, usando el umbral de 0,5 documentado para la clasificacion por frase.
- Evaluacion de modelos base: emplear el clasificador como sonda para estudiar que informacion regional conserva un encoder ModernBERT preentrenado en frances, comparando el fine-tuning con otros modelos base.
- Analisis de variacion en redes sociales o foros: procesar mensajes cortos (por debajo de 128 tokens) para detectar presencia de marcadores quebequenses en textos de usuarios, siempre con fines de investigacion linguistica y no de perfilado de personas.
- Control de calidad en localizacion: verificar que un texto traducido o adaptado al frances de Quebec contiene los marcadores esperados y no formas metropolitanas, como paso de validacion en un pipeline de localizacion.
- Docencia y divulgacion: ilustrar con un caso concreto y reproducible las diferencias entre exactitud interna y exactitud contrastiva externa, y el efecto de etiquetas de origen imperfectas en tareas de variedad linguistica.

## Benchmarks y rendimiento

| Metrica | Resultado |
|---|---:|
| Macro-F1 en test interno | 97,09% |
| Exactitud por frase en QFrBLiMa | 56,97% |
| Macro-F1 por frase en QFrBLiMa | 53,24% |
| Exactitud estricta por pares en QFrBLiMa | 69,38% |
| Intervalo de confianza al 95% (exactitud estricta por pares) | 64,98%–73,61% |

La evaluacion externa cubre 1.205 pares contrastivos, 241 marcadores y cinco contextos por marcador. La clasificacion por frase usa un umbral de 0,5. El intervalo de confianza se calcula con 20.000 replicas bootstrap agrupadas por marcador linguistico. No se han publicado en la informacion disponible resultados comparativos con los otros cuatro clasificadores del benchmark.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,5 GB en precision fp32 (136 M de parametros) y en torno a 0,3 GB en fp16/bf16; el repositorio ocupa 0,5 GB.
- GPU recomendadas: cualquier GPU con al menos 1-2 GB de VRAM libre; no requiere A100 ni H100. Una RTX 3060, RTX 4090 o incluso una GPU integrada moderna son suficientes.
- Cabe holgadamente en GPU de consumo y puede ejecutarse en CPU con latencias aceptables para clasificacion por lotes.
- Opciones de despliegue: transformers (AutoModelForSequenceClassification), text-embeddings-inference (segun los tags del modelo) y endpoints compatibles; no se documentan pesos GGUF ni soporte explicito de llama.cpp u Ollama.
- Latencia y throughput: no disponibles en la informacion proporcionada. Por el tamano del modelo y la longitud maxima de 128 tokens, se espera un throughput alto en GPU, pero no se aportan cifras medidas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| chaouin/qfrblima-moderncamembert | 136.089.602 | 128 tokens | Clasificacion MFr/QFr | MIT | Hugging Face |
| almanach/moderncamembert-base (modelo base) | no disponible | no disponible | Encoder de lenguaje (preentrenamiento) | no disponible en la informacion | Hugging Face |
| Otros cuatro clasificadores del benchmark QFrBLiMa | no disponible | no disponible | Clasificacion MFr/QFr | no disponible | Referenciados en el repositorio GitHub del proyecto |

No se dispone en la informacion proporcionada de los nombres, tamanos ni resultados de los otros cuatro clasificadores evaluados en QFrBLiMa, por lo que no es posible una comparacion numerica directa. Tampoco se documentan alternativas publicas equivalentes para la tarea concreta de discriminacion MFr/QFr.

## Limitaciones y advertencias

- El modelo esta destinado a investigacion sobre reconocimiento linguistico regional, no a inferir el origen o la identidad de una persona.
- Las etiquetas de entrenamiento basadas en la fuente son proxies imperfectos del uso linguistico; ninguna variedad implica un uso geografico exclusivo.
- La puntuacion softmax no esta calibrada; debe interpretarse como ranking relativo, no como probabilidad.
- Brecha importante entre rendimiento interno (macro-F1 97,09%) y externo (exactitud por frase 56,97%): las puntuaciones internas no garantizan reconocimiento contrastivo ni generalizacion a otros dominios.
- En la evaluacion estricta por pares, los empates cuentan como incorrectos, lo que penaliza al modelo en casos ambiguos.
- Longitud maxima de 128 tokens: los textos largos se truncan y pueden perder marcadores relevantes.
- Cobertura limitada al frances; no se documenta comportamiento en otras lenguas ni en variantes regionales distintas de MFr y QFr.
- El corpus supervisado no se redistribuye publicamente y su reconstruccion exacta no ha sido verificada, lo que dificulta la reproducibilidad completa del entrenamiento.
- Riesgo de alucinacion no aplica en sentido estricto (es un clasificador), pero si existe riesgo de falsos positivos y negativos en la asignacion de variedad.
- Licencia MIT, compatible con uso comercial, aunque el uso previsto declarado por el autor es la investigacion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/chaouin/qfrblima-moderncamembert
- Dataset QFrBLiMa: https://huggingface.co/datasets/chaouin/qfrblima
- Modelo base ModernCamemBERT: https://huggingface.co/almanach/moderncamembert-base
- Repositorio GitHub del proyecto: https://github.com/chaouin/QFrBLiMa
- Resultados de encoders: https://github.com/chaouin/QFrBLiMa/tree/main/results/encoders
- Documentacion del corpus de entrenamiento: https://github.com/chaouin/QFrBLiMa/tree/main/data/training_corpus
- Paper QFrBLiMa: https://arxiv.org/abs/2611.41884
- Referencia Khan et al. (2026): https://aclanthology.org/2026.lrec-1.840/
