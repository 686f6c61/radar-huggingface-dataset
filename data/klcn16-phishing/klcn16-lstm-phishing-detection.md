# klcn16-phishing/KLCN16-LSTM-Phishing-Detection

## Resumen

KLCN16-LSTM-Phishing-Detection es un modelo de clasificación binaria orientado a la detección de phishing, publicado en Hugging Face por el usuario klcn16-phishing bajo licencia MIT. El repositorio contiene artefactos en formato Keras (modelo) y joblib (probablemente vectorizadores o codificadores serializados), lo que sugiere un pipeline de preprocesado textual acoplado a una red neuronal recurrente de tipo LSTM. El tamaño del repositorio es de aproximadamente 0,2 GB.

La model card publicada es prácticamente vacía: únicamente declara la licencia MIT, sin descripción del dataset de entrenamiento, arquitectura concreta, hiperparámetros, métricas ni instrucciones de uso. Esto limita severamente cualquier evaluación rigurosa del modelo y obliga a marcar la mayor parte de las especificaciones como no disponibles.

Por su naturaleza (clasificador LSTM para phishing), el modelo se posiciona en el nicho de la seguridad defensiva aplicada a texto, probablemente URLs, correos electrónicos o contenido HTML. No es un modelo generativo ni un LLM, por lo que no compite en la categoría de modelos de lenguaje sino en la de clasificadores especializados de seguridad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LSTM (red neuronal recurrente), implementada en Keras; numero de capas y unidades no disponible |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (formato nativo Keras/joblib, no se documentan conversiones) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | Keras (modelo) y joblib (artefactos auxiliares de preprocesado) |

## Arquitectura y entrenamiento

La informacion disponible solo permite afirmar que se trata de una red LSTM construida con Keras. No se especifica el numero de capas, el tamano del estado oculto, la presencia de embeddings, el uso de attention, ni si es una LSTM unidireccional o bidireccional. Tampoco se documenta si el modelo opera sobre secuencias de caracteres, tokens de URL, texto de correo o caracteristicas numericas extraidas previamente. La presencia de archivos joblib sugiere que parte del pipeline (vectorizacion, tokenizacion o escalado) se serializo por separado.

No hay informacion sobre el corpus de entrenamiento: ni numero de muestras, ni proporcion de clases (phishing vs. legitimo), ni fuentes de datos, ni tecnicas de aumento de datos, ni procesos de validacion. Tampoco se indica si hubo ajuste fino, regularizacion (dropout, weight decay) o estrategias de balanceo. Sin estos datos no es posible evaluar la robustez del modelo ni su capacidad de generalizacion a dominios distintos del de entrenamiento.

## Capacidades

- Clasificacion binaria de contenido asociado a phishing (etiqueta phishing / no phishing); la naturaleza exacta de la entrada no esta documentada.
- Procesamiento de secuencias mediante LSTM, adecuado en principio para texto corto o URLs.
- Integracion en pipelines de Python mediante Keras y joblib.
- No se documenta soporte de tool calling, function calling ni razonamiento multi-paso.
- No se documentan capacidades multilingues.
- No se documentan modos especiales (thinking, vision, audio).
- No es un modelo generativo: no produce texto, solo una prediccion de clasificacion.

## Casos de uso

- Filtrado de correo entrante: clasificar cuerpos de correo o asuntos como sospechosos de phishing antes de entregarlos al usuario, usando el modelo como una capa adicional sobre reglas heuristicas existentes.
- Analisis de URLs en pasarelas web: puntuar URLs desconocidas en un proxy o gateway DNS para bloquear dominios con patrones tipicos de phishing, aprovechando la capacidad de la LSTM para capturar dependencias secuenciales en cadenas de caracteres.
- Enriquecimiento de alertas SOC: incorporar la prediccion del modelo como una senal mas en el triaje de alertas de un SIEM, reduciendo falsos positivos cuando se combina con reputacion de dominios.
- Deteccion de paginas clonadas: analizar el HTML o el texto visible de paginas web para identificar suplantaciones de marcas, siempre que el modelo se haya entrenado con ese tipo de entrada (no confirmado).
- Prototipado y educacion: servir como ejemplo base de clasificador LSTM en cursos o proyectos de seguridad, dado su formato Keras facilmente inspeccionable y su licencia permisiva.
- Investigacion comparativa: usar el modelo como baseline en experimentos que comparen clasificadores clasicos (LSTM, CNN, transformers pequenos) para deteccion de phishing, aprovechando que la licencia MIT permite redistribucion y modificacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye accuracy, precision, recall, F1, AUC ni matrices de confusion, ni comparaciones con otros detectores de phishing.

## Requisitos de hardware

- VRAM estimada: no disponible con precision; por el tamano del repositorio (0,2 GB) y la naturaleza de una LSTM, es plausible que la inferencia quepa en menos de 1 GB de VRAM, pero es una estimacion no confirmada.
- GPU recomendadas: no disponible; una LSTM de este tamano puede ejecutarse en CPU para cargas moderadas.
- Compatibilidad con GPU de consumo: probable en cualquier GPU con soporte CUDA (GTX 1060 en adelante), aunque no verificado.
- Opciones de despliegue: TensorFlow/Keras en Python; exportacion a TensorFlow Serving, ONNX o TFLite no documentada. No hay soporte nativo de vLLM, llama.cpp, Ollama ni TGI, ya que no es un modelo de lenguaje.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| KLCN16-LSTM-Phishing-Detection | LSTM (Keras) | no disponible | no disponible | MIT | Hugging Face |
| PhishStorm / clasificadores URL clasicos | Heuristicos / ML clasico | no aplica | no aplica | variable | Articulos academicos |
| PhishTank + Random Forest (baselines) | ML clasico | no aplica | no aplica | variable | Repositorios comunitarios |
| Transformers pequenos afinados para phishing (p. ej. DistilBERT) | Transformer encoder | ~66 M | 512 tokens | Apache 2.0 / MIT segun base | Hugging Face |

La comparacion es cualitativa: no existen metricas publicadas del modelo KLCN16 que permitan contrastarlo numericamente con alternativas. Los clasificadores basados en transformers pequenos suelen ofrecer mejor generalizacion en texto, mientras que las LSTM son mas ligeras y rapidas en inferencia sobre secuencias cortas.

## Limitaciones y advertencias

- Ausencia total de documentacion: no hay informacion sobre datos de entrenamiento, metricas ni validacion, lo que impide evaluar su fiabilidad en produccion.
- Riesgo de sesgo de dominio: al desconocerse el corpus, el modelo puede sobreajustarse a patrones especificos de un conjunto de datos y fallar ante tecnicas de phishing nuevas o evasivas.
- Riesgo de falsos positivos y falsos negativos no cuantificado; sin matriz de confusion no se puede calibrar el umbral de decision.
- No es un modelo generativo ni un LLM: no admite instrucciones en lenguaje natural ni razonamiento; su uso esta restringido a clasificacion.
- Idiomas soportados desconocidos; si el entrenamiento fue solo en ingles, el rendimiento en otros idiomas puede degradarse.
- La licencia MIT permite uso comercial y modificacion, pero no exime de responsabilidad al desplegarlo sin validacion propia.
- Fecha de creacion y actualizacion poco habituales (2026) y ausencia de likes o descargas elevadas (70 descargas): senal de proyecto incipiente, sin validacion por la comunidad.
- No se recomienda su uso como unico mecanismo de defensa; debe combinarse con listas de reputacion, reglas y revision humana.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/klcn16-phishing/KLCN16-LSTM-Phishing-Detection
- No se han encontrado papers, blogs, repositorios ni demos adicionales en la informacion proporcionada.
