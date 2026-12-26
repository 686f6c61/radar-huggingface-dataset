# MHkhan50/dkt-knowledge-tracing-assist2009-statics2011

## Resumen
Repositorio de Hugging Face que contiene dos modelos LSTM pequenos de Deep Knowledge Tracing (DKT), entrenados para predecir la probabilidad de que un estudiante acierte la siguiente respuesta a partir de su historial de interacciones (habilidad, acierto/error). El modelo sigue el planteamiento original de Piech et al. (2015) y se distribuye en dos carpetas, una para ASSISTments 2009 (actualizado) y otra para STATICS 2011, con particiones de entrenamiento y prueba en las que los estudiantes de test no aparecen en entrenamiento.

Lo desarrolla Muzammal Hussain (MHKhan50), ingeniero de software e investigador, y forma parte de un proyecto sobre aprendizaje personalizado que compara modelos neuronales de knowledge tracing con modelos basados en conteo como PFA. Su relevancia es practica para investigacion educativa: ofrece pesos ligeros (LSTM de 100 unidades) que permiten reproducir experimentos de modelado de conocimiento del estudiante sin depender del dataset original durante la inferencia. No es un modelo generativo de lenguaje: es un clasificador tabular/secuencial sobre interacciones de aprendizaje.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LSTM de una capa (100 unidades) con embedding de habilidad y resultado y capa lineal de salida por habilidad |
| Parametros totales | no disponible (modelo pequeno; repo de 0.0 GB) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | ventanas de 200 respuestas |
| Tipos de cuantizacion | no disponible (pesos en safetensors, presumiblemente fp32/fp16) |
| Idiomas soportados | no disponibles (datos numericos/categoricos, sin texto) |
| Licencia | MIT |
| Formato de pesos | safetensors (`model.safetensors`) + `config.json` por carpeta |

## Arquitectura y entrenamiento
Cada carpeta contiene un modelo DKT con la misma estructura descrita por el autor: un embedding de tamano 100 que codifica la combinacion de habilidad (`skill`) y resultado (`correct`) mediante la indexacion `skill + n_skills x correct`, seguido de una unica capa LSTM de 100 unidades con dropout 0.2 y una capa lineal con una salida por habilidad. En inferencia se lee la salida correspondiente a la siguiente habilidad para obtener la probabilidad de acierto. Las secuencias de entrada se trocean en ventanas de 200 respuestas.

El entrenamiento usa Adam con tasa de aprendizaje 0.001, 20 epocas y tamano de lote 64, sobre las particiones estandar de DKVMN para ASSISTments 2009 (actualizado) y STATICS 2011, garantizando que los estudiantes de test no se han visto en entrenamiento. No se menciona uso de RLHF/DPO ni tecnicas de decodificacion especulativa; tampoco se detalla el numero de tokens (no aplica, al ser datos tabulares/secuenciales) ni la composicion exacta de los datasets mas alla de las fuentes citadas.

## Capacidades
- Prediccion de la probabilidad de acierto en la siguiente interaccion de un estudiante a partir de su historial.
- Modelado secuencial de conocimiento del estudiante (knowledge tracing) sobre habilidades discretas.
- Clasificacion tabular/secuencial (pipeline `tabular-classification`).
- Dos dominios preentrenados: ASSISTments 2009 (actualizado) y STATICS 2011.
- Carga de pesos mediante `safetensors` y reconstruccion con `learnpath.dkt` (nombres de capa `emb`, `lstm`, `out`).
- No dispone de generacion de texto, razonamiento linguistico, codigo, vision, audio, tool calling ni capacidades de agente.

## Casos de uso
- Investigacion en knowledge tracing: reproducir y comparar DKT frente a modelos basados en conteo (PFA, PFA + estudiante) usando las particiones estandar y los pesos ya entrenados.
- Evaluacion de politicas de tutoria: utilizar las probabilidades predichas como senal para simular cuando intervenir o recomendar el siguiente ejercicio.
- Sistemas de recomendacion de ejercicios en plataformas educativas: ordenar habilidades segun la probabilidad estimada de acierto para priorizar refuerzo.
- Estudios de personalizacion del aprendizaje: comparar el rendimiento del modelo cuando se incorpora informacion del estudiante frente a aproximaciones agregadas, como plantea el repositorio asociado.
- Docencia universitaria y trabajo de fin de master: emplear los modelos como linea base reproducible en asignaturas de mineria de datos educativos.
- Prototipos de analitica de aprendizaje: integrar la salida probabilistica en paneles que muestren la progresion estimada del estudiante a lo largo de una secuencia de hasta 200 interacciones.
- Validacion metodologica: comprobar el efecto de la fuga de datos (data leakage) comparando las particiones estandar de DKVMN con evaluaciones mas estrictas.

## Benchmarks y rendimiento
Los datos publicados en la model card son los siguientes (AUC en el conjunto de test):

| Dataset | Test AUC (modelo DKT, media de 3 semillas) | Mejor modelo de conteo (PFA + estudiante) |
|---|---|---|
| ASSISTments 2009 (actualizado) | 0.820 | 0.734 |
| STATICS 2011 | 0.830 | 0.818 |

El autor remite a `results.json` de cada carpeta para la AUC de la semilla concreta almacenada. No se han publicado resultados de otros benchmarks (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware
- VRAM estimada: minima; al ser una LSTM de 100 unidades y un embedding de tamano 100, el modelo cabe en CPU y en cualquier GPU consumer.
- GPU recomendadas: no requiere GPU; cualquier GPU (incluso integrada) es suficiente. No se especifica hardware de referencia.
- Cabe holgadamente en tarjetas consumer como RTX 3060, RTX 4060 o superiores, y tambien en CPU.
- Opciones de despliegue: PyTorch con `safetensors` y reconstruccion mediante `learnpath.dkt`, tal como muestra la model card; no se documenta soporte directo para vLLM, llama.cpp, Ollama ni TGI (no aplica a este tipo de modelo).
- Latencia y throughput: no disponibles; por el tamano y la ventana de 200 pasos se espera inferencia en milisegundos en CPU, aunque no hay cifras oficiales.

## Comparativa con modelos similares

| Modelo | Enfoque | Contexto/secuencia | AUC citada | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DKT (este repositorio) | LSTM (Piech et al., 2015) | Ventanas de 200 respuestas | 0.820 (ASSISTments 2009), 0.830 (STATICS 2011) | MIT | Hugging Face |
| PFA + informacion del estudiante | Modelo de conteo (referencia del autor) | No secuencial | 0.734 (ASSISTments 2009), 0.818 (STATICS 2011) | No disponible en la informacion | Implementado en el repositorio del autor |
| DKVMN | Memoria dinamica con clave-valor | No disponible en la informacion | No disponible | No disponible | Particiones estandar usadas por este proyecto |
| SAKT u otros transformers de knowledge tracing | Atencion | No disponible | No disponible | No disponible | No disponible en la informacion |

No se dispone de comparativas adicionales con modelos fuera de la documentacion del autor.

## Limitaciones y advertencias
- El autor indica explicitamente que los modelos no estan ajustados (una sola configuracion de hiperparametros) y que las predicciones son para investigacion sobre politicas de tutoria, no para calificar estudiantes.
- Riesgo de alucinacion no aplica como tal, pero si existe riesgo de extrapolacion: las predicciones dependen de la distribucion de habilidades vista en entrenamiento y las secuencias se truncan a ventanas de 200 respuestas.
- Los pesos no contienen datos de estudiantes, pero los datasets originales (ASSISTments y STATICS, via el repositorio DKVMN) mantienen sus propios terminos de uso, que deben respetarse.
- Solo se ha evaluado en dos dominios concretos y en ingles/contexto estadounidense (ASSISTments y STATICS); no hay validacion en otros idiomas ni sistemas educativos.
- La licencia MIT del repositorio cubre los pesos y el codigo, pero no exime del cumplimiento de las condiciones de los datos de origen.
- No soporta texto libre ni funciona como modelo de lenguaje: cualquier uso fuera del knowledge tracing requiere reentrenamiento.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/MHkhan50/dkt-knowledge-tracing-assist2009-statics2011
- Repositorio del proyecto (codigo, preparacion de datos y comparativa con modelos de conteo): https://github.com/MHKhan50/education-personalised-learning-agents
- Perfil del autor: https://masmatixinnovations.co.uk/muzammal-hussain.html
- ORCID del autor: https://orcid.org/0009-0001-2570-5686
- Articulo de referencia de DKT (Piech et al., 2015): no disponible como enlace en la informacion proporcionada
- Repositorio DKVMN para las particiones de datos: no disponible como enlace en la informacion proporcionada
