# bdmaurer/bdmaurer-hf-repo

## Resumen

`bdmaurer/bdmaurer-hf-repo` no es un modelo de lenguaje, sino un repositorio de proyecto que implementa un sistema de deteccion de malware basado en la arquitectura MalConv, una red neuronal convolucional sobre bytes crudos de ejecutables Windows (PE). El autor, bdmaurer, lo desarrolla en el contexto de un trabajo academico (CSIS582) y publica en Hugging Face el codigo, la configuracion y los pesos entrenados (`model/model.pt`), pero no los ejecutables maliciosos del dataset.

El modelo clasifica un fichero PE como benigno o malicioso a partir de sus primeros 1.048.576 bytes, sin necesidad de extraer caracteristicas manualmente ni de ejecutar el binario. La arquitectura es deliberadamente ligera: 1.042.953 parametros entrenables, una capa de embedding de 257 tokens a 8 dimensiones, una convolucion 1D con compuerta de 128 filtros y kernel 500, max pooling global y una capa densa final. El umbral de decision es 0,55, ajustado sobre validacion.

Su relevancia es practica y educativa: demuestra que un modelo de menos de 1,1 millones de parametros puede alcanzar un ROC-AUC de 0,998 y una precision de malware de 0,9985 en el conjunto de test del DikeDataset, sirviendo como referencia reproducible para pipelines de analisis estatico y como ejemplo de despliegue con Gradio. No obstante, el repositorio pesa 0,0 GB y no incluye informacion de licencia, idiomas ni pipeline, por lo que no debe confundirse con un modelo generativo ni con un producto listo para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MalConv (CNN 1D sobre bytes crudos, con compuerta) |
| Parametros totales | 1.042.953 parametros entrenables |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no aplica; longitud maxima de entrada 1.048.576 bytes |
| Tipos de cuantizacion | no disponible (pesos PyTorch en `model.pt`) |
| Idiomas soportados | no disponible (no es un modelo linguistico) |
| Licencia | no disponible |
| Formato de pesos | PyTorch (`model/model.pt`) y configuracion JSON (`model/model_config.json`) |

## Arquitectura y entrenamiento

MalConv procesa la secuencia de bytes del fichero PE como una secuencia de tokens (vocabulario de 257: 256 valores de byte mas un token de relleno). Cada token se proyecta a un embedding de 8 dimensiones. Sobre esa secuencia se aplica una convolucion 1D con compuerta (gated convolution) de 128 filtros, kernel de tamano 500 y stride 500, seguida de max pooling global sobre la dimension temporal, una capa densa de 128 unidades con ReLU y una capa de salida con un unico logit para clasificacion binaria. La funcion de perdida es entropia cruzada binaria ponderada (para compensar el desbalance de clases) y el optimizador es Adam con tasa de aprendizaje 0,0003.

El entrenamiento se realizo sobre el DikeDataset tras limpieza: 962 ficheros benignos y 8.970 maliciosos (9.932 en total), con particiones estratificadas 70/15/15 y semilla fija 42. La deduplicacion y la verificacion de integridad se hicieron con SHA-256. El umbral de clasificacion (0,55) y los hiperparametros se seleccionaron sobre validacion. El autor declara el uso de ChatGPT como asistente para el codigo, la implementacion en PyTorch, la depuracion y la documentacion, y afirma que las metricas se obtuvieron por ejecucion real, no por estimacion generativa. No se especifica el numero total de tokens de entrenamiento ni si hubo aumento de datos.

## Capacidades

- Clasificacion binaria de ficheros PE de Windows (benigno vs. malicioso) a partir de bytes crudos.
- Analisis estatico sin ejecucion del binario: procesa hasta 1.048.576 bytes del fichero.
- Salida con puntuacion de confianza ademas de la etiqueta, segun la aplicacion Gradio descrita.
- Deteccion basada en patrones de bytes aprendidos, sin ingenieria de caracteristicas manual.
- Interfaz web de demostracion mediante Gradio para subir ficheros y obtener clasificacion.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni capacidades multilingues: no es un modelo de lenguaje.
- No dispone de modo thinking, vision ni audio.

## Casos de uso

- Triaje previo en analisis de malware: clasificar rapidamente muestras PE recogidas de un sandbox o de un feed de inteligencia, priorizando las marcadas como maliciosas para analisis manual posterior.
- Filtrado en pipelines de ingestión de muestras: usar el modelo como primera etapa de un pipeline que descarte ficheros benignos antes de pasarlos a herramientas mas costosas (desensambladores, emuladores).
- Educacion y docencia en seguridad: el repositorio incluye notebooks de exploracion, entrenamiento y evaluacion, utiles para ensenar deteccion de malware con deep learning sobre bytes crudos.
- Investigacion reproducible: sirve como baseline MalConv ligero (1,04 M de parametros) para comparar con modelos mas grandes o con enfoques basados en caracteristicas.
- Demostracion interactiva: la app Gradio permite a analistas no tecnicos subir un ejecutable y ver la clasificacion y la confianza, en un entorno aislado.
- Prototipado de antivirus basado en ML: como componente de un sistema mayor, aporta una senal de clasificacion estatica que se puede combinar con firmas y reglas heuristicas.
- Validacion de datasets: el script `dataset/build_dataset.py` y el manifiesto con hashes SHA-256 permiten reconstruir y verificar el corpus DikeDataset de forma controlada.

## Benchmarks y rendimiento

Resultados sobre el conjunto de test reservado (15 % del DikeDataset), segun la model card:

| Metrica | Resultado en test |
|---|---|
| Accuracy | 0,9819 |
| Balanced accuracy | 0,9838 |
| ROC-AUC | 0,998 |
| Precision (malware) | 0,9985 |
| Recall (malware) | 0,9814 |
| F1 (malware) | 0,9899 |

El autor indica que los resultados se compararon con una regresion logistica baseline entrenada con histogramas de bytes, entropia de bytes y tamano del fichero, pero no se proporcionan en la informacion disponible las cifras de ese baseline ni comparaciones con otros modelos MalConv publicados.

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja; con 1,04 M de parametros, el modelo cabe holgadamente en cualquier GPU consumer (menos de 1 GB en la mayoria de configuraciones, aunque la cifra exacta no esta disponible).
- GPU recomendadas: cualquier GPU con al menos unos pocos GB de memoria; el autor uso una T4 de Google Colab para entrenamiento. Para inferencia basta una GPU integrada o incluso CPU.
- Cabe en GPU consumer: si, practicamente en cualquier modelo (GTX 10xx en adelante, RTX 20xx/30xx/40xx, etc.).
- Opciones de despliegue: PyTorch nativo (`model/model.pt`), aplicacion Gradio (`app/app.py`). No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles en la informacion proporcionada. El coste dominante es la lectura de hasta 1 MB de bytes por fichero y la convolucion de kernel 500.

## Comparativa con modelos similares

| Modelo | Parametros | Entrada | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| bdmaurer/bdmaurer-hf-repo (MalConv) | 1.042.953 | 1.048.576 bytes | Clasificacion binaria PE | no disponible | Hugging Face (repo de proyecto) |
| MalConv original (Raff et al., 2018) | no disponible en la informacion | bytes crudos de EXE | Clasificacion binaria PE | no disponible | Publicacion academica |
| Baseline de regresion logistica del propio proyecto | no disponible | histogramas de bytes, entropia, tamano | Clasificacion binaria PE | no disponible | Incluido en notebooks |

No se dispone de datos suficientes para comparar parametros, contexto ni rendimiento con alternativas como MalConv2, AvastNet u otros detectores neuronales; esos datos no estan en la informacion proporcionada.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no genera texto, no razona y no soporta conversacion ni agentes.
- El dataset esta muy desbalanceado (962 benignos frente a 8.970 maliciosos); aunque se usa perdida ponderada, el rendimiento en benignos puede estar menos representado.
- El modelo solo ve hasta 1.048.576 bytes del fichero; malware que coloque su carga util mas alla de ese limite podria evadirlo.
- No se documenta robustez frente a ofuscacion, empaquetado o adversarial examples, tecnicas habituales para evadir detectores estaticos.
- Riesgo de falsos positivos y negativos: la propia model card advierte que las predicciones son estimaciones y no deben tratarse como evaluaciones de seguridad definitivas.
- Licencia no disponible: no se puede confirmar el uso comercial sin consultar al autor.
- El repositorio no incluye muestras ejecutables; la reconstruccion del dataset descarga malware real y debe hacerse solo en un entorno Linux aislado.
- No sustituye a un antivirus de produccion; esta orientado a educacion e investigacion.
- El autor declara uso de ChatGPT en el desarrollo; aunque afirma que las metricas se obtuvieron por ejecucion real, conviene revisar los notebooks antes de reutilizar el codigo.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/bdmaurer/bdmaurer-hf-repo
- DikeDataset: https://github.com/iosifache/DikeDataset
- Referencia academica: Raff, E., et al. (2018). *Malware Detection by Eating a Whole EXE*.
- No se han encontrado en la busqueda web otros enlaces (papers, blogs, demos o repos) asociados a este proyecto.
