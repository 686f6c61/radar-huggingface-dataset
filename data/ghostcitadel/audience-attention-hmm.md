# ghostcitadel/audience-attention-hmm

## Resumen

Audience Attention HMM es un modelo probabilistico compacto desarrollado por el usuario `ghostcitadel` que implementa un modelo oculto de Markov (HMM) de cuatro estados con Gaussianas diagonales. Su objetivo es inferir el estado dominante de atencion de una pantalla en reproduccion a partir de datos sinteticos de audiencia, clasificando entre cuatro estados: activo, parcial, en segundo plano y ausente. No se trata de un modelo de lenguaje ni de una red neuronal profunda, sino de un HMM entrenado desde cero sobre caracteristicas tabulares secuenciales.

El modelo se distribuye en formato NumPy comprimido (`checkpoint.npz`) acompanado de un `feature_spec.json` con la especificacion de caracteristicas, mapeo de estados y reglas de preprocesado. Se entreno exclusivamente sobre hogares de desarrollo A/B de los dias 1 a 14 del dataset sintetico `ghostcitadel/the-vanishing-audience`, reservando los dias 15 a 21 para calibracion y seleccion. El repositorio ocupa 0.0 GB y no contiene pesos en formatos convencionales de inferencia de LLM como safetensors o GGUF.

Su relevancia es fundamentalmente metodologica: el propio autor lo publica como ejemplo de modelo fallido. En hogares retenidos (858 ventanas), el HMM obtiene una precision de 0.149 y un macro-F1 de 0.149, por debajo de una prediccion constante basada en las proporciones de entrenamiento (precision 0.538, macro-F1 0.175). Resulta util como caso de estudio reproducible sobre seleccion de modelos, calibracion y clasificacion selectiva, no como detector de atencion utilizable en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo oculto de Markov (HMM) de 4 estados con emisiones gaussianas diagonales |
| Parametros totales | No disponible (matrices de transicion, inicio, medias y varianzas; no se reporta recuento) |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No disponible (modelo secuencial sobre ventanas; sin ventana de contexto en tokens) |
| Tipos de cuantizacion | No disponible (checkpoint en `checkpoint.npz`, sin cuantizacion documentada) |
| Idiomas soportados | No disponible (no es un modelo linguistico) |
| Licencia | Apache 2.0 (pesos y codigo); datos bajo CC BY 4.0, Ghost Citadel |
| Formato de pesos | `checkpoint.npz` (NumPy comprimido) + `feature_spec.json` |

## Arquitectura y entrenamiento

El modelo es un HMM de cuatro estados (activo, parcial, segundo plano y ausente) con distribuciones de emision gaussianas diagonales sobre un vector de caracteristicas ordenado y definido en `feature_spec.json`. El estado observado representa el nivel de atencion mas alto entre las personas presentes, pero no identifica el numero de espectadores. El checkpoint almacena las matrices de transicion y de inicio, las medias y varianzas de cada estado, el centro y la escala del escalador de caracteristicas, y un parametro de temperatura para calibracion.

El entrenamiento se realizo desde cero sobre el dataset congelado `ghostcitadel/the-vanishing-audience` en el commit `570c744348f620ed049a2a687d88a71e7c300fee`. El ajuste final se limpio unicamente con hogares A/B de desarrollo en los dias 1 a 14, y los dias 15 a 21 se emplearon para calibracion y seleccion. La verdad de los hogares retenidos nunca se uso para alinear etiquetas. El repositorio incluye el codigo completo de entrenamiento y evaluacion en `vanishing/` y `train.py`, y el script de inferencia `inference.py`, que genera predicciones en JSONL con probabilidades por estado, confianza, marcas temporales, conjunto de informacion y estado de filtrado o suavizado. No se documentan datos de RLHF, DPO ni tecnicas de decodificacion especulativa, dado que el modelo no es un LLM.

## Capacidades

- Inferencia secuencial sobre ventanas de observaciones sinteticas para estimar el estado dominante de atencion entre cuatro clases.
- Modos de filtrado y suavizado, con conjuntos de informacion configurables (por ejemplo, A, B y C) mediante el parametro `--information-set`.
- Salida estructurada en JSONL con probabilidades por estado, confianza, marcas temporales y estado de filtrado o suavizado.
- Soporte de umbrales de abstencion para clasificacion selectiva, que reducen la cobertura a cambio de intentar mejorar la precision.
- Ejecucion sobre caracteristicas tabulares, no sobre texto, imagen ni audio; no dispone de generacion de lenguaje, codigo, vision ni tool calling.
- Capacidades multilingues no aplicables.

## Casos de uso

- Reproduccion de un estudio metodologico: el modelo sirve como linea base de referencia para ilustrar como un HMM mal calibrado puede caer por debajo de una prediccion constante en un problema de series temporales sinteticas, usando el script `inference.py` con los hogares retenidos.
- Docencia en clasificacion selectiva y calibracion: su ECE de 0.850 y log loss de 19.520 frente a la constante (ECE 0.111, log loss 1.25) lo convierten en un ejemplo de aula sobre por que una metrica de calibracion alta debe invalidar un clasificador.
- Comparacion de arquitecturas sobre el dataset `the-vanishing-audience`: investigadores que entrenen redes neuronales o modelos lineales pueden contrastar sus resultados con esta linea base HMM en las mismas 858 ventanas retenidas.
- Analisis de sensibilidad a conjuntos de informacion: el script permite ejecutar inferencia con `--information-set B --mode filtering` y `--information-set C --mode smoothing`, util para estudiar como cambia la calidad de inferencia al variar la informacion disponible.
- Auditoria de pipelines de evaluacion: el modelo sirve para validar que la infraestructura de evaluacion (division por hogares, alineacion de etiquetas, metricas macro-F1, log loss y ECE) funciona correctamente, ya que se conoce a priori que el resultado debe ser pobre.
- Pruebas de integracion en entornos de investigacion: al ser un checkpoint NumPy pequeno y con dependencias ligeras, se puede usar como fixture en pruebas de extremo a extremo de scripts de inferencia que leen JSONL y producen predicciones.
- Estudio de mecanismos de no identificacion: el modelo y sus experimentos sobre habitaciones vacias, visionado compartido, perfiles compartidos y telemetria ausente permiten explorar cuando el estado de atencion no es identificable a partir de los datos.

## Benchmarks y rendimiento

Resultados publicados en la model card para los hogares retenidos (858 ventanas):

| Modelo | Precision | Macro-F1 | Log loss | ECE |
|---|---:|---:|---:|---:|
| HMM (este estudio) | 0.149 | 0.149 | 19.52 | 0.850 |
| Prior constante (proporciones de entrenamiento) | 0.538 | 0.175 | 1.25 | 0.111 |
| Regla de inactividad | 0.221 | 0.166 | 3.42 | 0.741 |
| Modelo logistico sin secuencia | 0.290 | 0.206 | 2.45 | 0.428 |

No se han publicado otros resultados de benchmarks (MMLU, HumanEval, GSM8K u otros) en la informacion disponible, al no tratarse de un modelo de lenguaje.

## Requisitos de hardware

- VRAM estimada: no disponible; el checkpoint es un fichero NumPy de tamanio reducido y la inferencia se ejecuta en CPU sin GPU.
- GPU recomendadas: no aplica; no se documenta uso de GPU ni requisitos de aceleracion.
- Ventura en GPU de consumo: no aplica, no requiere GPU.
- Opciones de despliegue: ejecucion directa con Python mediante `inference.py`; no se documenta soporte de vLLM, llama.cpp, Ollama ni TGI, ya que no es un modelo de lenguaje.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Tipo | Precision | Macro-F1 | Log loss | ECE | Licencia |
|---|---|---:|---:|---:|---:|---|
| HMM (este estudio) | HMM gaussiano de 4 estados | 0.149 | 0.149 | 19.52 | 0.850 | Apache 2.0 |
| Prior constante | Linea base sin secuencia | 0.538 | 0.175 | 1.25 | 0.111 | No aplica |
| Regla de inactividad | Heuristica | 0.221 | 0.166 | 3.42 | 0.741 | No aplica |
| Modelo logistico sin secuencia | Regresion logistica | 0.290 | 0.206 | 2.45 | 0.428 | No disponible |

No se conocen modelos publicos comparables de la misma categoria (HMM para atencion de audiencia sintetica) en la informacion disponible.

## Limitaciones y advertencias

- El propio autor advierte de que el modelo es peor que una prediccion constante y debe usarse como ejemplo de modelo fallido, no como detector de atencion.
- Log loss de 19.520 y ECE de 0.850 indican probabilidades severamente mal calibradas; no son fiables para decisiones automatizadas.
- El estado inferido es el nivel de atencion mas alto entre las personas presentes y no identifica el numero de espectadores.
- Uso previsto restringido a investigacion reproducible sobre medicion ficticia de reproduccion y atencion; no debe emplearse para monitorizacion de personas reales, segmentacion individual, inferencia de satisfaccion o retencion, ni decisiones de producto sin supervision.
- Perfiles compartidos, habitaciones vacias, visionado conjunto, telemetria ausente y ruido de panel generan problemas de no identificacion que el modelo no resuelve.
- Los resultados de los mecanismos C y de solo reproduccion son analisis de estres o de frontera, no validaciones completas.
- Los umbrales de abstencion reducen la cobertura y no garantizan precision.
- La verdad del simulador publico no puede usarse como test secreto de competicion.
- El modelo solo maneja datos sinteticos del dataset indicado; no se documenta generalizacion a otros dominios ni a datos reales.
- Licencia Apache 2.0 para pesos y codigo, con datos bajo CC BY 4.0 de Ghost Citadel; verificar atribucion en uso derivado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ghostcitadel/audience-attention-hmm
- Dataset congelado: https://huggingface.co/datasets/ghostcitadel/the-vanishing-audience/tree/570c744348f620ed049a2a687d88a71e7c300fee
- Dataset (raiz): https://huggingface.co/datasets/ghostcitadel/the-vanishing-audience
- ML Intern (chat): https://hf.co/chat?mode=ml-intern
- Evaluar el dataset con un nuevo modelo de atencion: https://hf.co/chat?mode=ml-intern&prompt=Evaluate%20the%20vanishing-audience%20dataset%20on%20a%20new%20attention%20model
- Reproducir el experimento de hogares con mayor muestra: https://hf.co/chat?mode=ml-intern&prompt=Reproduce%20the%20autoplay%20household%20experiment%20with%20a%20larger%20sample
