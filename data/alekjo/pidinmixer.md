# alekjo/pidinmixer

## Resumen

PiDIn-Mixer es una coleccion de modelos entrenados que implementan PiDIn-Mixer (pipeline-distributed inference of Mixer models with one short integer code per token), una tecnica de inferencia distribuida en pipeline para modelos de arquitectura MLP-Mixer. El autor es alekjo (IosifidisAlekos en GitHub) y el repositorio contiene los pesos entrenados junto con el codigo de referencia publicado en GitHub. El modelo resuelve el problema de ejecutar modelos Mixer en entornos con recursos limitados o distribuidos, comprimiendo cada token o parche a un codigo entero corto (120 bits por fila de parche o por token) y repartiendo la inferencia entre varios dispositivos.

El repositorio incluye dos modelos concretos: PiDIn-TTM para pronostico de series temporales sobre el dataset ETTm1 (2 dispositivos, 120 bits por fila de parche, MSE de test 0.2836, identico al modelo original) y PiDIn-MLP-Mixer para clasificacion de imagenes sobre CIFAR-10 (2 dispositivos, 120 bits por token, precision de test del 96,35% frente al 97,44% del modelo original). Ambos se seleccionaron entre tres ejecuciones de entrenamiento (semillas 0, 1 y 2) segun su resultado de validacion, sin usar el conjunto de test.

La relevancia actual del proyecto radica en su enfoque de inferencia distribuida en pipeline sobre arquitecturas Mixer, una alternativa a los transformers para series temporales y vision, con una perdida de rendimiento muy contenida en el caso de TTM y moderada en el caso de MLP-Mixer. El repositorio es pequeno (0,5 GB) y la licencia es MIT, lo que facilita su reutilizacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MLP-Mixer (PiDIn-Mixer: inferencia distribuida en pipeline con un codigo entero corto por token) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (depende del tamano de parche y del modelo Mixer subyacente) |
| Tipos de cuantizacion | no disponible (los pesos se distribuyen en formato PyTorch `.pt`; la compresion se realiza a nivel de codigo entero de 120 bits por token o fila de parche) |
| Idiomas soportados | no disponible (modelo no linguistico: series temporales y vision) |
| Licencia | MIT |
| Formato de pesos | PyTorch (`.pt`) |

## Arquitectura y entrenamiento

PiDIn-Mixer se basa en la arquitectura MLP-Mixer, que sustituye la atencion por capas de mezcla de tokens y de canales implementadas como perceptrones multicapa. La innovacion del trabajo es un esquema de inferencia distribuida en pipeline en el que cada token o fila de parche se representa mediante un codigo entero corto (120 bits por token en el caso de MLP-Mixer y 120 bits por fila de parche en el caso de TTM), lo que permite repartir el calculo entre varios dispositivos y reducir el intercambio de datos entre etapas del pipeline.

El repositorio contiene dos modelos entrenados. El primero, PiDIn-TTM, se evalua sobre el dataset ETTm1 para pronostico de series temporales con 2 dispositivos y 120 bits por fila de parche, alcanzando un MSE de test de 0,2836, identico al del modelo original. El segundo, PiDIn-MLP-Mixer, se evalua sobre CIFAR-10 para clasificacion de imagenes con 2 dispositivos y 120 bits por token, alcanzando una precision de test del 96,35% frente al 97,44% del modelo original. En ambos casos, el modelo final se selecciono entre tres ejecuciones con semillas 0, 1 y 2 en funcion del resultado de validacion, sin emplear el conjunto de test. Los ficheros `.json` del repositorio recogen la configuracion y los resultados de cada ejecucion. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni el uso de RLHF o DPO.

## Capacidades

- Pronostico de series temporales multivariantes (modelo PiDIn-TTM sobre ETTm1).
- Clasificacion de imagenes (modelo PiDIn-MLP-Mixer sobre CIFAR-10).
- Inferencia distribuida en pipeline entre varios dispositivos (2 dispositivos en los modelos publicados).
- Compresion de tokens o parches a codigos enteros cortos de 120 bits para reducir el trafico entre etapas.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- No tiene capacidades multilingues (no es un modelo de lenguaje).
- No dispone de modo thinking, vision generativa ni audio.

## Casos de uso

- Pronostico de demanda energetica: el modelo PiDIn-TTM puede aplicarse a series temporales multivariantes como las de ETTm1 para predecir consumo o generacion a corto plazo, con la ventaja de poder ejecutarse repartido entre dos dispositivos.
- Monitorizacion de sensores industriales: uso del modelo TTM para predecir la evolucion de variables de proceso y detectar desviaciones, aprovechando su capacidad de manejar series multivariantes con contexto de parches.
- Clasificacion de imagenes en el borde: el modelo PiDIn-MLP-Mixer permite clasificar imagenes de 32x32 (tipo CIFAR-10) en entornos con recursos limitados, distribuyendo la inferencia entre dos nodos ligeros.
- Investigacion en inferencia distribuida: el repositorio sirve como referencia reproducible para estudiar el compromiso entre numero de dispositivos, bits por token y precision del modelo en arquitecturas Mixer.
- Prototipado de sistemas de vision de bajo coste: clasificacion de imagenes en pipelines de control de calidad donde no se requiere la precision maxima de un transformer y se prefiere un modelo Mixer comprimido.
- Experimentacion academica con arquitecturas Mixer: comparacion de resultados de TTM y MLP-Mixer bajo el esquema PiDIn frente a sus versiones originales, usando los ficheros `.json` de configuracion y resultados.

## Benchmarks y rendimiento

| Modelo | Tarea / dataset | Configuracion | Resultado PiDIn | Resultado modelo original |
|---|---|---|---|---|
| PiDIn-TTM | Pronostico de series temporales / ETTm1 | 2 dispositivos, 120 bits por fila de parche | MSE de test 0,2836 | MSE 0,2836 |
| PiDIn-MLP-Mixer | Clasificacion de imagenes / CIFAR-10 | 2 dispositivos, 120 bits por token | Precision de test 96,35% | Precision 97,44% |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la informacion disponible, ya que el modelo no es linguistico.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el repositorio ocupa 0,5 GB y los pesos son de dos modelos Mixer de tamano moderado, pero no se especifica el numero de parametros.
- GPU recomendadas: no disponible; al tratarse de modelos Mixer pequenos, es probable que quepan en GPUs de consumo, pero no se confirma en la informacion.
- Cabe en GPU de consumo: no confirmado; por el tamano del repositorio (0,5 GB) es plausible, pero no se dispone de datos oficiales.
- Opciones de despliegue: PyTorch con el codigo del repositorio de GitHub (`test_ttm.py`); no se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| PiDIn-TTM (este repo) | no disponible | no disponible | MSE 0,2836 en ETTm1 | MIT | Hugging Face |
| TTM original | no disponible | no disponible | MSE 0,2836 en ETTm1 | no disponible | no disponible |
| PiDIn-MLP-Mixer (este repo) | no disponible | no disponible | 96,35% en CIFAR-10 | MIT | Hugging Face |
| MLP-Mixer original | no disponible | no disponible | 97,44% en CIFAR-10 | no disponible | no disponible |

No se dispone de datos suficientes para comparar con otras alternativas de la misma categoria (por ejemplo, otros modelos de series temporales o clasificadores Mixer) mas alla de las versiones originales citadas en la model card.

## Limitaciones y advertencias

- El modelo no es linguistico: no genera texto, no soporta tool calling ni agentes, y no tiene capacidades multilingues.
- La precision en CIFAR-10 cae del 97,44% al 96,35% respecto al modelo original, una perdida de aproximadamente 1,09 puntos porcentuales.
- En ETTm1 el MSE coincide con el original (0,2836), pero solo se evalua con 2 dispositivos y 120 bits por fila de parche; no se documenta el comportamiento con otras configuraciones.
- Los modelos se seleccionaron entre tres semillas por validacion, lo que puede introducir un sesgo de seleccion favorable en los resultados reportados.
- No se dispone de informacion sobre sesgos, riesgo de alucinacion (no aplica al no ser generativo de texto) ni limitaciones de contexto o idioma.
- La licencia MIT permite uso comercial, pero el autor no ofrece garantias sobre el rendimiento en produccion ni sobre la idoneidad para dominios distintos de ETTm1 y CIFAR-10.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validacion externa de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/alekjo/pidinmixer
- Codigo en GitHub: https://github.com/IosifidisAlekos/pidinmixer
- Paper: no disponible (la model card incluye una entrada BibTeX sin datos del paper en la informacion proporcionada)
