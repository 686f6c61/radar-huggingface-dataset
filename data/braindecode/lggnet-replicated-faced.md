# braindecode/lggnet-replicated-faced

## Resumen

LGGNet (Replicated on FACED) es un checkpoint supervisado del modelo LGGNet, una arquitectura de red neuronal para clasificacion de senales EEG, replicado por el proyecto braindecode sobre el conjunto de datos FACED (variante Chen2023Large) para la tarea de reconocimiento de emociones. Su proposito no es el procesamiento de lenguaje natural, sino el analisis de senales cerebrales: se trata de un modelo de ~920.000 parametros entrenado desde cero (sin pesos preentrenados) que aprende representaciones de grafos locales-globales sobre canales EEG.

El checkpoint tiene un interes metodologico para la comunidad de BCI (brain-computer interface): documenta una replicacion reproducible bajo el protocolo estandarizado de NeuralBench, con splits predefinidos y preprocesado fijo (128 Hz, ventanas de 5 s), y compara los resultados frente a lo publicado en el paper original de LGGNet (IEEE TNNLS 2023). Los resultados obtenidos son cercanos al azar (acc de test 0,1519 frente a un azar aproximado de 0,1429 en una tarea de 7 clases), lo que el propio autor senala como limitacion esperable en modelos entrenados desde cero sin pesos liberados.

Es relevante ahora porque forma parte de un esfuerzo de replicacion sistematica de arquitecturas EEG dentro de NeuralBench/braindecode, estableciendo una linea base de referencia y trazabilidad (hashes de checkpoint, commits, configuracion completa) para comparaciones honestas en un dominio donde abundan las metricas no comparables entre protocolos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LGGNet (red neuronal de grafos locales-globales para EEG, referencia BCI) |
| Parametros totales | 920.085 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (clasificacion sobre ventanas EEG de 5,0 s a 128 Hz) |
| Tipos de cuantizacion | no disponible (checkpoint PyTorch Lightning en coma flotante; no se documentan cuantizaciones) |
| Idiomas soportados | no aplica (modelo multimodal sobre senales EEG, no textual) |
| Licencia | MIT |
| Formato de pesos | PyTorch Lightning checkpoint (`best.ckpt`, 3,70 MB), SHA256 `19d98a65a0ae90d17ac7e463ec84d46ad4ae6a7dc87a9bdae66de7eca92b2a47` |

## Arquitectura y entrenamiento

LGGNet (Learning From Local-Global-Graph Representations for Brain-Computer Interface) modela la relacion espacial entre electrodos EEG mediante grafos: extrae representaciones locales (vecindades de canales) y globales (conectividad entre regiones del cuero cabelludo) antes de la agregacion para clasificacion. El checkpoint contiene 920.085 parametros totales y ha sido entrenado desde cero con inicializacion aleatoria, sin cargar pesos preentrenados ni usar checkpoints aguas arriba.

El entrenamiento sigue el protocolo NeuralBench sobre el dataset FACED (Chen2023Large), tarea `emotion` (7 clases), con muestreo a 128,0 Hz, inicio en 0,0 s y duracion de ventana de 5,0 s, y el split train/val/test predefinido por el estudio. La optimizacion se prolongo hasta 60 epocas con parada temprana (paciencia 15) sobre `val/bal_acc`. El checkpoint subido corresponde a la semilla 35, la mejor de una ejecucion con tres semillas (33, 34 y 35) en el directorio `wave2a/lggnet_faced`. La configuracion completa (`config.yaml`) y las referencias de commits (`neuralbench`/`neuraltrain` en `a70d83f5...`, `braindecode` en `7b062b84...`) quedan documentadas para reproducibilidad.

## Capacidades

- Clasificacion de senales EEG en 7 clases emocionales sobre ventanas de 5 s a 128 Hz.
- Extraccion de representaciones grafales locales-globales sobre los canales del cuero cabelludo.
- Inferencia en modo supervisado (no generativo): produce predicciones de clase, no texto.
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso.
- No dispone de capacidades multilingues (no procesa texto).
- No dispone de modo de razonamiento, vision ni audio.

## Casos de uso

- Linea base reproducible para investigacion en reconocimiento de emociones a partir de EEG: sirve como referencia cuantitativa (test acc 0,1519) frente a la cual comparar nuevas arquitecturas bajo el mismo protocolo NeuralBench (128 Hz, ventanas de 5 s, split predefinido).
- Validacion de pipelines de BCI en braindecode: el checkpoint permite comprobar que una instalacion de braindecode + PyTorch Lightning reproduce las metricas documentadas, gracias al hash SHA256 y a los commits registrados.
- Estudio de generalizacion cross-subject: al entrenarse y evaluarse con splits predefinidos del estudio, permite analizar el impacto de la variabilidad inter-sujeto en modelos de EEG de ~1 M de parametros.
- Formacion de investigadores: el repo y la configuracion (`config.yaml`) sirven como ejemplo de trazabilidad completa (semillas, early stopping, metricas val/test) en trabajos de neurociencia computacional.
- Auditoria de reproducibilidad en benchmarks EEG: los autores documentan explicitamente que los resultados no son comparables a configuraciones within-subject del paper original, lo que convierte al checkpoint en un caso de estudio sobre honestidad metodologica.
- Prototipado de clasificadores ligeros para despliegue embebido: con 920.085 parametros y un checkpoint de 3,70 MB, es viable ejecutar inferencia en hardware modesto (CPU o GPU de gama baja) para tareas de clasificacion EEG offline.

## Benchmarks y rendimiento

Datos publicados en la model card (semilla 35 subida y media ± desviacion tipica de 3 semillas):

| Metrica | Semilla subida (35) | Media 3 semillas ± std |
|---|---:|---:|
| `test/acc` | 0,1519 | 0,1427 ± 0,0081 |
| `test/bal_acc` | 0,1519 | 0,1427 ± 0,0081 |
| `test/f1_score_macro` | 0,1370 | 0,1358 ± 0,0044 |
| `test/f1_score_micro` | 0,1519 | 0,1427 ± 0,0081 |
| `test/auroc` | 0,5672 | 0,5564 ± 0,0103 |
| `test/auprc` | 0,1489 | 0,1425 ± 0,0055 |
| `test/loss` | 2,3454 | 2,6573 ± 0,3257 |
| `val/bal_acc` | 0,2286 | 0,2202 ± 0,0076 |

La model card no incluye las cifras numericas de los benchmarks del paper original (Tabla III: tareas Attention, Fatigue y DEAP); los valores de referencia del paper aparecen sin datos en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB; el checkpoint ocupa 3,70 MB y el modelo tiene 920.085 parametros, por lo que cabe en cualquier GPU consumer actual e incluso en CPU.
- GPU recomendadas: ninguna en concreto; cualquier GPU consumer (por ejemplo, RTX 3060 o superior) o CPU es suficiente. No se requieren A100 ni H100.
- Cabe en GPU consumer: si, en practicamente cualquier GPU consumer y tambien en CPU.
- Opciones de despliegue: PyTorch Lightning / braindecode (formato nativo del checkpoint); no se documentan exportaciones a ONNX, GGUF ni integraciones con vLLM, llama.cpp, Ollama o TGI (no aplicables a un modelo EEG).
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / Ventana | Tarea y dataset | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| LGGNet (Replicated on FACED) | 920.085 | Ventana 5 s a 128 Hz | Emotion, FACED (Chen2023Large) | MIT | Hugging Face (braindecode) |
| LGGNet original (paper IEEE TNNLS 2023) | no disponible | 3-4 s, 0,5-50 / 1-50 / 4-45 Hz segun tarea | Attention (DSR), Fatigue (VR driving), DEAP | no disponible | Articulo y codigo; pesos no confirmados en la informacion |
| Otras replicaciones NeuralBench / braindecode | no disponible | Protocolo NeuralBench (128 Hz, 5 s) | Emotion, FACED | MIT (previsible segun el proyecto) | Hugging Face (braindecode) |

La licencia MIT y el protocolo comun de NeuralBench facilitan la comparacion con otras replicaciones del mismo proyecto, pero en la informacion disponible no se detallan los modelos concretos ni sus metricas.

## Limitaciones y advertencias

- Rendimiento cercano al azar: test acc 0,1519 frente a un azar aproximado de 0,1429 en 7 clases; el propio autor advierte que los modelos entrenados desde cero sin pesos liberados suelen quedar cerca del azar bajo el protocolo NeuralBench.
- No comparabilidad con el paper original: NeuralBench usa preprocesado estandarizado y splits cross-subject o predefinidos por el estudio; los resultados no son comparables con configuraciones within-subject o subject-dependent del articulo.
- Entrenamiento desde cero: no se cargo ningun peso preentrenado, lo que limita la calidad de las representaciones con solo 60 epocas y early stopping.
- Semillero limitado: el checkpoint corresponde a la mejor de 3 semillas (33, 34, 35); la desviacion tipica documentada en `test/acc` es ± 0,0081.
- Sesgos conocidos y riesgo de alucinacion: no aplican en el sentido habitual (no es un modelo generativo de texto); los sesgos derivarian de los datos EEG de FACED (poblacion, montaje de electrodos, protocolo experimental) y no se documentan en la model card.
- Limitaciones de idioma y contexto: no aplica; el modelo no procesa texto.
- Restricciones de licencia: MIT, sin restricciones conocidas para uso comercial, siempre que se respete la atribucion.
- En produccion: no se deben esperar resultados fiables de clasificacion emocional con este checkpoint; cualquier uso real requeriria reentrenar con datos propios y evaluar bajo un protocolo comparable.
- Repositorio sin descargas ni likes en el momento de la consulta; el tamano del repo es 0,0 GB, pero el checkpoint individual pesa 3,70 MB.

## Enlaces

- Hugging Face: https://huggingface.co/braindecode/lggnet-replicated-faced
- Paper LGGNet (IEEE TNNLS 2023): https://doi.org/10.1109/TNNLS.2023.3236635
- Issue/PR de braindecode: `braindecode/braindecode#2148` (referenciado en la model card)
- No se han encontrado otros enlaces (repos, demos o blogs) en la informacion proporcionada.
