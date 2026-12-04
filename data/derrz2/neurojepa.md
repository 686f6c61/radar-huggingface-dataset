# derrz2/NeuroJEPA

## Resumen

NeuroJEPA es una familia de codificadores (encoders) preentrenados para resonancia magnetica funcional (fMRI), publicada por el usuario derrz2 en Hugging Face. Los pesos acompanan al trabajo titulado "A Scaling Study for fMRI Foundation Models", un estudio de escalado que analiza como varian las prestaciones de un modelo fundacional de fMRI al aumentar el tamano del codificador y el coste de preentrenamiento. El repositorio incluye cinco checkpoints con tamanos que van de 2,65 M a 75,05 M de parametros, todos en formato safetensors.

El modelo no es un modelo generativo de texto ni un LLM: es un codificador de representaciones para senales de neuroimagen funcional. Su proposito es transformar series temporales de actividad cerebral (datos fMRI, probablemente organizados en parcelas o voxels) en embeddings utiles para tareas posteriores como clasificacion de estados cognitivos, decodificacion de estimulos o analisis de conectividad. La relevancia actual reside en el interes creciente por los modelos fundacionales en neurociencia, donde se busca reutilizar representaciones preentrenadas en lugar de entrenar modelos especificos para cada dataset y tarea.

La informacion publicada es escasa: la model card se limita a una tabla de checkpoints y a las EFLOPs estimadas de preentrenamiento. No se detallan la arquitectura interna, el dataset de entrenamiento, la licencia ni los idiomas, por lo que muchos campos de esta ficha quedan marcados como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (codificador para fMRI; el nombre sugiere inspiracion en JEPA, no confirmado en la model card) |
| Parametros totales | 2,65 M / 10,42 M / 23,29 M / 41,28 M / 75,05 M (cinco checkpoints) |
| Parametros activos | no aplica (no es un modelo MoE segun la informacion disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors, sin variantes GGUF publicadas) |
| Idiomas soportados | no aplica / no disponible (modelo de neuroimagen, no linguistico) |
| Licencia | no disponible |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La model card no describe la arquitectura interna del codificador. El nombre NeuroJEPA sugiere una posible relacion con el paradigma JEPA (Joint Embedding Predictive Architecture), en el que el modelo aprende a predecir representaciones latentes de partes enmascaradas de la entrada en lugar de reconstruir la senal original, pero esta interpretacion no esta confirmada por la documentacion publicada. Tampoco se especifican el tipo de transformer, el mecanismo de atencion ni el preprocesado aplicado a las series de fMRI.

Sobre el entrenamiento, la model card unicamente aporta las EFLOPs estimadas de preentrenamiento para cada checkpoint, calculadas a partir de los pasos reales de entrenamiento y del tamano medio de los recortes (crops):

| Codificador | Checkpoint | EFLOPs de preentrenamiento (est.) |
|---|---|---:|
| 2,65 M | epoch 63 | 0,128 |
| 10,42 M | epoch 299 | 1,968 |
| 23,29 M | epoch 399 | 5,596 |
| 41,28 M | epoch 399 | 10,071 |
| 75,05 M | epoch 399 | 17,345 |

No se indica el numero de tokens ni el volumen de datos de fMRI empleado, la composicion del dataset, ni si se aplicaron tecnicas de ajuste fino supervisado, RLHF o DPO (poco probables en un codificador de este tipo). Tampoco se detalla ninguna innovacion tecnica concreta mas alla del propio estudio de escalado.

## Capacidades

- Extraccion de embeddings a partir de senales fMRI: el modelo actua como codificador y produce representaciones latentes que pueden alimentar clasificadores o modelos posteriores.
- Estudio de escalado: la familia de cinco tamanos permite analizar la relacion entre parametros, EFLOPs y calidad de representacion.
- Base para aprendizaje por transferencia en neuroimagen: los checkpoints preentrenados pueden ajustarse en datasets de fMRI mas pequenos.
- No se documentan capacidades de generacion de texto, codigo, matematicas, vision, audio, tool calling ni razonamiento multi-paso.
- No se documentan capacidades multilingues (no es un modelo linguistico).
- No se documenta un modo de razonamiento explicito ni etiquetas think.

## Casos de uso

- Decodificacion de estados cognitivos: usar los embeddings del codificador como entrada a un clasificador lineal para distinguir tareas o condiciones experimentales a partir de datos fMRI, aprovechando el preentrenamiento para reducir la necesidad de datos etiquetados.
- Analisis de conectividad funcional: extraer representaciones de ventanas temporales de fMRI y compararlas entre sujetos o condiciones para estudiar patrones de conectividad.
- Preentrenamiento como inicializacion en nuevos estudios: partir del checkpoint de 75,05 M y ajustar con un dataset propio de menor tamano, en lugar de entrenar desde cero.
- Investigacion sobre escalado de modelos fundacionales en neuroimagen: reproducir o extender el estudio comparando los cinco checkpoints y sus EFLOPs.
- Deteccion de artefactos o estados atipicos: entrenar un detector sobre los embeddings para identificar senales anomalas en registros de fMRI.
- Benchmarking metodologico: usar la familia como linea base en comparaciones de arquitecturas para fMRI, dado que cubre un rango amplio de capacidades (2,65 M a 75,05 M).
- Experimentos academicos de bajo coste: los tamanos reducidos permiten ejecutar inferencia en CPU o en GPU de consumo, lo que facilita la experimentacion en entornos con recursos limitados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo incluye las EFLOPs estimadas de preentrenamiento y no reporta metricas de tarea (exactitud, AUC, correlacion, etc.) ni comparaciones con otros codificadores de fMRI.

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja. Con pesos en safetensors y tamanos de 2,65 M a 75,05 M de parametros, el checkpoint mayor ocupa del orden de cientos de MB en precision estandar, por lo que cabe holgadamente en cualquier GPU de consumo.
- GPU recomendadas: cualquier GPU moderna es suficiente; para el checkpoint de 75,05 M basta una RTX 3060 o superior. Para experimentos a gran escala con muchos sujetos, una A100 o H100 acelera el procesado por lotes, aunque no es necesario por tamano de modelo.
- Cabe en GPU de consumo: si, en todas las variantes publicadas.
- Opciones de despliegue: no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI (no es un modelo generativo). El uso esperado es cargar los safetensors con PyTorch o la libreria de transformers/safetensors y ejecutar el codificador.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye referencias a otros codificadores de fMRI comparables ni datos de rendimiento que permitan una comparacion rigurosa.

## Limitaciones y advertencias

- Documentacion muy incompleta: la model card no describe arquitectura, dataset, preprocesado ni metricas, lo que dificulta evaluar su idoneidad.
- Licencia no especificada: no puede confirmarse el uso comercial; conviene contactar con el autor antes de integrarlo en productos.
- Sin benchmarks publicados: no hay evidencia cuantitativa de calidad en tareas downstream.
- Dominio muy especifico: solo aplica a datos fMRI; no sirve para texto, codigo ni vision.
- Riesgo de sesgo en los datos de entrenamiento: al no conocerse la composicion del dataset (sujetos, escaneres, protocolos), no puede evaluarse la generalizacion a otras cohortes.
- Riesgo de sobreajuste a los protocolos de adquisicion del corpus de preentrenamiento.
- Repositorio con 0 descargas y 0 likes: no hay evidencia de validacion por parte de la comunidad.
- Fecha de creacion futura en los metadatos (2026-12-04): conviene verificar la autenticidad y vigencia del repositorio.
- No usar en contextos clinicos sin validacion independiente.

## Enlaces

- Hugging Face: https://huggingface.co/derrz2/NeuroJEPA
- Paper "A Scaling Study for fMRI Foundation Models": no disponible (citado en la model card sin enlace)
- Repositorio de codigo: no disponible
- Demo: no disponible
