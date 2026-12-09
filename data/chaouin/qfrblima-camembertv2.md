# chaouin/qfrblima-camembertv2

## Resumen

QFrBLiMa — CamemBERTv2 es un clasificador supervisado de variantes regionales del frances, desarrollado por el autor chaouin (GitHub: chaouin/QFrBLiMa) como fine-tuning del modelo base almanach/camembertv2-base. Su tarea concreta es distinguir entre frances metropolitano (MFr) y frances de Quebec (QFr) a nivel de frase, enmarcado en una linea de investigacion sobre reconocimiento de marcadores linguisticos regionales. Es uno de los cinco clasificadores evaluados sobre el benchmark contrastivo QFrBLiMa.

El modelo resuelve un problema acotado pero tecnicamente interesante: la identificacion de variedades dialectales dentro de una misma lengua, donde las diferencias son lexicas y de uso mas que gramaticales. Con 111.601.922 parametros (encoder tipo RoBERTa, ~111M), es un modelo compacto pensado para investigacion, no para produccion a gran escala. Su relevancia actual radica en que forma parte de un benchmark publico (QFrBLiMa) con evaluacion contrastiva por pares, una metodologia mas exigente que la clasificacion de frases aisladas.

La arquitectura es un transformer encoder basado en CamemBERTv2, con contexto de 128 tokens segun la configuracion de entrenamiento, licencia MIT y pesos en safetensors. El modelo esta pensado exclusivamente para investigacion sobre reconocimiento linguistico regional, con advertencias explicitas del autor contra su uso para inferir el origen o la identidad de personas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (RoBERTa, base CamemBERTv2) |
| Parametros totales | 111.601.922 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 128 tokens (max_length de entrenamiento) |
| Tipos de cuantizacion | no disponible (pesos safetensors en fp32/fp16 segun checkpoint) |
| Idiomas soportados | fr (frances; variantes MFr y QFr) |
| Licencia | MIT |
| Formato de pesos | safetensors |
| Tarea | Clasificacion de texto (2 clases: 0 = MFr, 1 = QFr) |
| Dataset de entrenamiento | chaouin/qfrblima (corpus supervisado de 938.484 ejemplos) |
| Modelo base | almanach/camembertv2-base |
| Tamano del repo | 0.4 GB |

## Arquitectura y entrenamiento

El modelo es un encoder transformer de tipo RoBERTa (la familia de CamemBERTv2), con una cabeza de clasificacion de secuencias de dos clases sobre el token de clasificacion. Se inicializa desde almanach/camembertv2-base y se afina de forma supervisada sobre un corpus propio de 938.484 ejemplos, dividido en 751.288 de entrenamiento, 93.768 de validacion y 93.428 de test, balanceado por variedad dentro de cada uno de seis generos y de cada particion.

El entrenamiento consistio en tres epochs, batch efectivo de 32, learning rate de 2e-5, longitud maxima de secuencia de 128 y semilla 42. El checkpoint seleccionado fue el de la epoch 3, elegido por macro-F1 de validacion. El benchmark QFrBLiMa se uso exclusivamente para evaluacion externa, nunca para el fine-tuning ni para la seleccion del checkpoint. El corpus supervisado no se redistribuye publicamente por restricciones de procedencia (siguiendo a Khan et al., 2026), aunque su documentacion de procedencia esta disponible en el repositorio de GitHub.

La innovacion metodologica no esta en la arquitectura (que es un fine-tuning estandar de un encoder) sino en la evaluacion: el benchmark QFrBLiMa emplea pares contrastivos (una frase en MFr y su equivalente en QFr) y mide tanto exactitud por frase como exactitud estricta por pares, donde un par es correcto solo si la frase QFr obtiene una puntuacion de clase 1 estrictamente mayor que su contraparte MFr (los empates cuentan como fallo). Las puntuaciones softmax no estan calibradas.

## Capacidades

- Clasificacion binaria de variante regional del frances (MFr vs. QFr) a nivel de frase.
- Puntuacion softmax por clase (no calibrada) utilizable para ranking contrastivo entre pares de frases.
- Funcionamiento sobre frases cortas (hasta 128 tokens), adecuado para marcadores lexicos y expresiones de uso regional.
- No soporta generacion de texto, razonamiento, codigo, matematicas ni vision.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- Capacidad multilingue limitada al frances (metropolitano y quebecois); no cubre otras lenguas ni otras variantes regionales del frances.
- No dispone de modo thinking ni de etiquetas think.
- No dispone de capacidades de audio ni de vision.

## Casos de uso

- Investigacion en dialectologia computacional: el modelo permite cuantificar la separabilidad de marcadores lexicos regionales entre MFr y QFr sobre corpus controlados, usando la puntuacion de clase 1 como medida continua de "quebequicidad" de una frase.
- Evaluacion de benchmarks contrastivos: sirve como uno de los cinco clasificadores de referencia del benchmark QFrBLiMa, permitiendo comparar arquitecturas encoder sobre la misma tarea de reconocimiento regional.
- Analisis de corpus literarios o mediaticos: clasificar frases de un corpus quebecois o frances para estudiar la distribucion de marcadores regionales por genero, autor o epoca, siempre que las frases no superen los 128 tokens.
- Deteccion de localizacion en contenidos editoriales: identificar si un texto o fragmento emplea lexico quebecois frente a metropolitano, como apoyo a tareas de adaptacion linguistica (con las cautelas de calibracion indicadas por el autor).
- Filtrado y curaduria de datasets: usar el clasificador para etiquetar o separar ejemplos por variedad regional en la construccion de corpus de entrenamiento para otros modelos, con la advertencia de que las etiquetas de origen son proxies imperfectos.
- Estudios de sesgo y representatividad: analizar en que generos o contextos el modelo confunde variedades, lo que informa sobre que marcadores regionales son mas robustos y cuales mas dependientes del contexto.
- Docencia y experimentacion: por su tamano (111M parametros) y licencia MIT, es un caso practico asequible para ensenar fine-tuning de encoders y evaluacion contrastiva en cursos de PLN.

## Benchmarks y rendimiento

| Metrica | Resultado |
|---|---:|
| Macro-F1 en test interno | 97,07% |
| Exactitud por frase en QFrBLiMa | 57,39% |
| Macro-F1 por frase en QFrBLiMa | 54,89% |
| Exactitud estricta por pares en QFrBLiMa | 70,37% |
| Intervalo de confianza al 95% (pares) | 65,73%–74,85% |

La evaluacion externa cubre 1.205 pares contrastivos, 241 marcadores y cinco contextos por marcador. La clasificacion por frase usa umbral de 0,5. El intervalo de confianza se calcula con 20.000 replicas bootstrap agrupadas por marcador linguistico. Las predicciones completas y los analisis estan en el repositorio de GitHub (results/encoders). No se proporcionan resultados de benchmarks de otros modelos comparables en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,5 GB en fp32 (111M parametros), menos de 0,3 GB en fp16. Cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; funciona en CPU para lotes pequenos. GPU dedicada no imprescindible.
- Cabe en GPU consumer: si, en todas las RTX (incluso series 20xx y anteriores), GTX 16xx y superiores, y en Apple Silicon via MPS.
- Opciones de despliegue: transformers (AutoModelForSequenceClassification), text-embeddings-inference (tag endpoints_compatible), y exportacion a ONNX o cuantizacion dinamica para CPU. No hay pesos GGUF publicados, por lo que llama.cpp u Ollama no son opciones directas sin conversion.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada; por el tamano del modelo se espera un throughput alto en GPU y moderado en CPU, pero no se han publicado cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| QFrBLiMa — CamemBERTv2 (este) | 111,6M | 128 tokens | Clasificacion MFr/QFr | MIT | Hugging Face |
| almanach/camembertv2-base | ~111M | 512 tokens (tipico) | MLM / encoder base | MIT | Hugging Face |
| Otros clasificadores del benchmark QFrBLiMa | no disponible | no disponible | Clasificacion MFr/QFr | no disponible | GitHub del proyecto |

La informacion proporcionada no incluye resultados de los otros cuatro clasificadores del benchmark QFrBLiMa ni de modelos alternativos de clasificacion de variantes regionales, por lo que no es posible una comparacion cuantitativa de rendimiento. El modelo base CamemBERTv2 se incluye como referencia de arquitectura y licencia, no como competidor directo en la tarea.

## Limitaciones y advertencias

- El modelo esta destinado exclusivamente a investigacion sobre reconocimiento linguistico regional; el autor prohibe explicitamente su uso para inferir el origen o la identidad de personas.
- Las etiquetas de entrenamiento basadas en la fuente son proxies imperfectos del uso linguistico real; ninguna variedad implica un uso geografico exclusivo.
- Las puntuaciones softmax no estan calibradas, por lo que no deben interpretarse como probabilidades absolutas sin calibracion previa.
- La exactitud por frase en el benchmark externo es baja (57,39%), muy por debajo del macro-F1 interno (97,07%): las altas puntuaciones internas no garantizan generalizacion ni reconocimiento contrastivo en otros dominios.
- El contexto esta limitado a 128 tokens, insuficiente para documentos largos o analisis a nivel de parrafo.
- Solo cubre frances metropolitano y quebecois; no soporta otras lenguas ni otras variantes del frances (belga, suizo, africanas, etc.).
- El corpus supervisado no se redistribuye publicamente y su reconstruccion exacta no ha sido verificada, lo que limita la reproducibilidad completa del entrenamiento.
- Riesgo de alucinacion no aplica en sentido generativo (es un clasificador), pero si existe riesgo de falsos positivos y negativos sistematicos en frases sin marcadores regionales claros.
- Licencia MIT permite uso comercial, pero las restricciones de uso etico indicadas por el autor y las limitaciones de procedencia del corpus deben respetarse.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/chaouin/qfrblima-camembertv2
- Modelo base CamemBERTv2: https://huggingface.co/almanach/camembertv2-base
- Dataset QFrBLiMa: https://huggingface.co/datasets/chaouin/qfrblima
- Repositorio GitHub del proyecto: https://github.com/chaouin/QFrBLiMa
- Resultados de encoders: https://github.com/chaouin/QFrBLiMa/tree/main/results/encoders
- Documentacion del corpus de entrenamiento: https://github.com/chaouin/QFrBLiMa/tree/main/data/training_corpus
- Paper QFrBLiMa (arXiv): https://arxiv.org/abs/2611.41884
- Referencia Khan et al. (2026): https://aclanthology.org/2026.lrec-1.840/
