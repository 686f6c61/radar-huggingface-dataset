# impresso-project/frakturline-classification-cnn

## Resumen
`frakturline-classification-cnn` es un clasificador binario de imagenes basado en una CNN de tres capas que determina si una linea de texto escaneada esta compuesta en tipografia Fraktur (gotica o blackletter) o en "Other" (fundamentalmente romana, antiqua o latina). Lo desarrolla el proyecto de humanidades digitales Impresso, que procesa millones de paginas de prensa historica europea en aleman, frances y luxemburgues, y necesita separar automaticamente las lineas de tipografia gotica del resto para canalizar cada imagen hacia el motor de OCR adecuado.

La version 1.4.0 amplia el corpus de entrenamiento a 33 649 lineas anotadas manualmente o asistidas por IA (13 723 Fraktur y 19 926 Other), incorporando lineas antiqua inglesas de la British Library del siglo XIX con tinta densa, cursivas francesas del siglo XVIII con s larga y fuentes grotescas alemanas de los anos treinta. El modelo es muy ligero (unos 2,1 millones de parametros), trabaja sobre imagenes en escala de grises de 60 x 800 pixeles y produce un unico logit cuya parte positiva indica Fraktur. Por su huella minima y su precision en el conjunto de prueba congelado (F1 de 99,70 % en Fraktur, con 0 falsos positivos y 6 falsos negativos sobre 2 000 imagenes), resulta directamente desplegable en pipelines masivos de digitalizacion de archivos sin requisitos de GPU de datacenter.

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | CNN binaria `BinaryClassificationCNN`: 3 capas convolucionales con LayerNorm y Dropout |
| Parametros totales | ~2,1 M |
| Parametros activos | no aplica (no es un modelo MoE) |
| Longitud de contexto | no aplica; entrada de imagen en escala de grises de 60 x 800 px |
| Tipos de cuantizacion | no disponible (no se documentan variantes cuantizadas; el checkpoint es de ~2,1 M de parametros) |
| Idiomas soportados | aleman (de), frances (fr), luxemburgues (lb); en la practica el modelo discrimina tipografias, no idiomas |
| Licencia | AGPL-3.0 |
| Formato de pesos | PyTorch (checkpoint con `pipeline.py` descargable de Hugging Face Hub; no se mencionan safetensors ni GGUF) |

## Arquitectura y entrenamiento
La red recibe un tensor `(1, 60, 800)` y aplica tres bloques convolucionales: `Conv2d(1→32)` con ReLU y MaxPool a `LayerNorm[32, 30, 400]`; `Conv2d(32→64)` con ReLU y MaxPool a `LayerNorm[64, 15, 200]` seguido de `Dropout(0.15)`; y `Conv2d(64→128)` con LayerNorm, ReLU y `AdaptiveMaxPool2d(1x8)`. La salida se aplana a 1 024 dimensiones y pasa por `FC(128)` con ReLU y una capa final `FC(1)`. Se entrena con `BCEWithLogitsLoss`, optimizador Adam con tasa de aprendizaje 1e-4 y `ReduceLROnPlateau` (factor 0,5, paciencia 2), hasta 20 epocas con parada temprana (paciencia 8), semilla 42 y `WeightedRandomSampler` para compensar el desequilibrio de clases (Other ~19,4 k frente a Fraktur ~13,7 k).

El aumento de datos incluye rotacion aleatoria de ±2 grados, ruido gaussiano con sigma 0,05 y enmascarado derecho aleatorio (probabilidad 0,15, hasta el 50 % del ancho) para ganar robustez en lineas cortas o truncadas. La version 1.4.0 se entreno a partir del dataset `impresso-project/frakturline-dataset` en el commit `4c02179315bc76b815b51f6fa01bcfadab682b7b` (etiqueta `v1.4.0`) con la configuracion `configs/model-v1.4.0.mk` del repositorio de trabajo. La trazabilidad de dataset, semilla y evaluacion oficial se registra en `config.json`.

## Capacidades
- Clasificacion binaria de imagenes de lineas de texto: Fraktur frente a Other.
- Deteccion de tipografia gotica en prensa historica europea (siglos XVIII a XX), incluidos tipos con s larga, cursivas antiqua y fuentes grotescas.
- Entrada de imagen en escala de grises redimensionada o rellenada a 60 x 800 px.
- Salida interpretable: un unico logit, de modo que `logit > 0` equivale a `sigmoid(logit) > 0.5` y se etiqueta como Fraktur.
- Integracion sencilla en pipelines de OCR para enrutar lineas hacia modelos especificos de reconocimiento de escritura.
- Ejecucion en CPU o GPU de gama baja por su tamano reducido (~2,1 M de parametros).
- No soporta generacion de texto, razonamiento, tool calling, agentes, vision general ni capacidades multilingues generativas.

## Casos de uso
- Enrutamiento previo a OCR en proyectos de digitalizacion de prensa historica: clasificar cada linea como Fraktur u Other antes de invocar al motor de reconocimiento correspondiente, evitando enviar lineas goticas a modelos entrenados en tipografia moderna y viceversa.
- Procesado de colecciones masivas con millones de paginas: al ser una CNN de ~2,1 M de parametros, puede ejecutarse en lote sobre CPU o una sola GPU consumidora y escalar horizontalmente sobre la infraestructura de digitalizacion existente.
- Cifrado y filtrado de corpus para estudios filologicos: aislar automaticamente las secciones en tipografia gotica de un periodico para analisis linguistico o historiografico posterior sin revision manual linea a linea.
- Mejora de la calidad de OCR en archivos regionales: en titulos germanicos como el *Hamburger Echo* (1887-1932) cuyos tipos estaban infrarrepresentados en versiones previas, la version 1.4.0 permite reetiquetar lineas mal clasificadas y corregir el flujo de reconocimiento.
- Control de calidad en la ingesta de nuevos fondos: usar el modelo como clasificador de primera pasada para marcar lineas dudosas y enviarlas a revision humana, reduciendo el coste de anotacion manual.
- Investigacion sobre historia de la tipografia: cuantificar la proporcion de Fraktur frente a Antiqua por titulo, ano o region para trazar la transicion tipografica en la prensa europea del siglo XIX y principios del XX.
- Construccion de datasets de entrenamiento para otros modelos: etiquetar automaticamente lineas a gran escala y despues validar por muestreo, acelerando la creacion de corpus anotados de tipografia historica.

## Benchmarks y rendimiento
Evaluacion oficial sobre el conjunto de prueba congelado `impresso-project/frakturline-testset` (2 000 imagenes equilibradas, 1 000 por clase, excluidas estrictamente del entrenamiento; commit de dataset `1b2bb656f6b0162ceac8c905ca4f773a8c918468`):

| Metrica | v1.4.0 | v1.2.0 | v1.1.0 | legacy |
|---|---|---|---|---|
| Accuracy | 99,70 % | 99,95 % | 99,80 % | 99,75 % |
| Precision (Fraktur) | 100,0 % | 100,0 % | 100,0 % | 100,0 % |
| Recall (Fraktur) | 99,4 % | 99,9 % | 99,6 % | 99,5 % |
| F1 (Fraktur) | 99,70 % | 99,95 % | 99,80 % | 99,75 % |
| FP / FN | 0 FP / 6 FN | 0 FP / 1 FN | 0 FP / 4 FN | 0 FP / 5 FN |

Ademas, sobre un benchmark multi-proveedor retenido de 419 lineas (`testdata_v2`), la version 1.4.0 eleva el F1 de 0,900 (v1.2.0, con 41 falsos positivos) a 0,992 (3 falsos positivos, 0 falsos negativos). Conviene senalar que el conjunto de prueba congelado no contiene lineas de los nuevos periodicos de Hamburgo, por lo que estas cifras miden la preservacion del rendimiento y no la mejora especifica sobre el *Hamburger Echo*.

## Requisitos de hardware
- VRAM estimada para inferencia: muy baja, del orden de decenas de megabytes para pesos y activaciones dado el tamano de ~2,1 M de parametros y entradas de 60 x 800 px en un solo canal.
- GPU recomendadas: cualquier GPU moderna sirve; no se requieren A100 ni H100. Una RTX 4090, RTX 3090 o incluso una GTX 1660 son mas que suficientes, y el modelo puede ejecutarse en CPU sin problemas.
- Cabe en GPU consumidora: si, en practicamente cualquier GPU consumer con soporte CUDA, y tambien en CPU y en entornos sin acelerador.
- Opciones de despliegue: inferencia directa en PyTorch (dependencias `torch`, `torchvision`, `Pillow`, `huggingface_hub`); el modelo se carga descargando `pipeline.py` y el checkpoint desde el Hub. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, ya que no es un modelo de lenguaje.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada; por el tamano de la red y la resolucion de entrada, se espera un coste por imagen muy reducido, pero no hay cifras publicadas.

## Comparativa con modelos similares
No se han encontrado en la informacion proporcionada modelos comparables de clasificacion Fraktur/Antiqua con los que contrastar parametros, contexto, rendimiento o licencia. Se indica como "no disponible".

| Modelo | Parametros | Contexto / entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `impresso-project/frakturline-classification-cnn` v1.4.0 | ~2,1 M | Imagen 60 x 800 px | F1 99,70 % en Fraktur (testset de 2 000 lineas) | AGPL-3.0 | Hugging Face |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias
- El modelo solo distingue dos clases (Fraktur frente a Other); no reconoce tipografias concretas, no transcribe texto ni detecta el idioma de la linea.
- El conjunto de prueba congelado no incluye los nuevos periodicos de Hamburgo, de modo que la mejora sobre el *Hamburger Echo* no esta cuantificada en el benchmark oficial.
- La evaluacion se realizo sobre imagenes de 60 x 800 px en escala de grises; las lineas muy cortas, muy danadas o con segmentacion deficiente pueden degradar la precision, aunque se aplico enmascarado aleatorio durante el entrenamiento para mitigarlo.
- La licencia AGPL-3.0 impone obligaciones de copyleft: cualquier uso en un servicio en red puede obligar a publicar el codigo fuente derivado. Debe revisarse antes de integrarlo en productos propietarios.
- El modelo se entrena con datos de prensa historica europea (aleman, frances y luxemburgues), por lo que su generalizacion a otras tradiciones tipograficas o a documentos no europeos no esta documentada.
- Riesgo de falsos negativos: en la version 1.4.0 hay 6 lineas Fraktur clasificadas como Other sobre 2 000; en un corpus de millones de lineas esto puede traducirse en un volumen apreciable de errores y conviene prever revision por muestreo.
- No se documentan sesgos especificos, pero el rendimiento por titulo, periodo o proveedor de digitalizacion puede variar y no aparece desglosado en la informacion disponible.
- El repositorio ocupa 0,0 GB, por lo que el checkpoint es muy pequeno; aun asi, la carga requiere descargar `pipeline.py` ademas de los pesos, lo que anade una dependencia de codigo remoto que debe auditarse en entornos de produccion.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/impresso-project/frakturline-classification-cnn
- Dataset de entrenamiento: https://huggingface.co/datasets/impresso-project/frakturline-dataset
- Dataset de prueba congelado: https://huggingface.co/datasets/impresso-project/frakturline-testset
- Repositorio de trabajo: https://github.com/impresso/impresso-frakturline-classifier-workbench
- Proyecto Impresso: https://impresso-project.ch/
