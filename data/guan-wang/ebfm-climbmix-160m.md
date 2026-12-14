# guan-wang/EBFM-ClimbMix-160M

## Resumen

EBFM-ClimbMix-160M es un modelo de lenguaje de tipo energy-based (EBFM, energy-based foundation model) desarrollado por el autor guan-wang dentro del proyecto OpenEBFM, mantenido en el repositorio de GitHub datamllab/openebfm. Se trata de un checkpoint de preentrenamiento exportado al formato de Transformers, con cabecera de modelado `AutoModelForMaskedLM` y pipeline `fill-mask`, entrenado sobre el dataset ClimbMix. Su relevancia radica en que explora una familia arquitectonica distinta a los transformers autoregresivos convencionales: un modelo de energia con implementacion personalizada (variante d12), lo que lo convierte en una pieza interesante para investigacion sobre funciones de energia aplicadas al lenguaje.

El modelo tiene 160.556.544 parametros (etiqueta de escala 160M), 12 bloques transformer, dimension de embedding 768, 6 cabezas de atencion, contexto de 2048 tokens y vocabulario de 32.768 entradas. La licencia es MIT, lo que facilita su reutilizacion y experimentacion, aunque al tratarse de un checkpoint de preentrenamiento sin ajuste fino posterior, su utilidad practica directa es limitada y esta orientada a investigacion y a servir de base para posteriores ajustes.

La informacion publica disponible es escasa: no se detallan idiomas soportados, composicion del dataset de entrenamiento, numero de tokens vistos ni resultados de benchmarks. Esto condiciona la ficha, en la que se indica explicitamente "no disponible" en los campos sin datos verificables.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | OpenEBFM personalizada (energy-based language model), variante d12, 12 bloques transformer |
| Parametros totales | 160.556.544 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 2048 tokens |
| Tipos de cuantizacion | no disponible (pesos en safetensors; cuantizacion no documentada por el autor) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (model.safetensors), con codigo remoto en Python (modeling_ebfm.py, configuration_ebfm.py) y tokenizer serializado (tokenizer.pkl) |
| Dimension de embedding | 768 |
| Cabezas de atencion | 6 |
| Tamano de vocabulario | 32768 |
| Etapa de entrenamiento | preentrenamiento (pretraining) |
| Dataset de entrenamiento | ClimbMix |
| Tamano del repositorio | 1,3 GB |

## Arquitectura y entrenamiento

La arquitectura es una implementacion personalizada de OpenEBFM, un modelo de lenguaje basado en energia. El checkpoint declara 12 bloques transformer, dimension de embedding 768 y 6 cabezas de atencion, con una ventana de contexto de 2048 tokens y un vocabulario de 32.768 tokens gestionado por un tokenizer propio serializado en `tokenizer.pkl`. El modelo se carga mediante `AutoModelForMaskedLM` con `trust_remote_code=True`, lo que implica que la definicion de la arquitectura y del tokenizer viaja dentro del repositorio (`modeling_ebfm.py`, `configuration_ebfm.py`) y no forma parte del nucleo estandar de Transformers. El repositorio incluye ademas `token_bytes.pt`, una tabla de bytes empleada por las metricas de OpenEBFM.

El entrenamiento se realizo sobre el dataset ClimbMix en una unica etapa de preentrenamiento. No se especifican en la model card el numero de tokens procesados, la composicion del dataset, ni si hubo tecnicas de alineacion posteriores como RLHF o DPO. Tampoco se documentan innovaciones tecnicas concretas mas alla de la propia formulacion energy-based y de la variante d12. Cualquier afirmacion sobre decodificacion especulativa, atencion lineal u otras optimizaciones no esta respaldada por la informacion disponible.

## Capacidades

- Modelado de lenguaje enmascarado (fill-mask): el pipeline declarado es `fill-mask`, por lo que la interfaz natural del modelo es predecir tokens enmascarados en una secuencia.
- Puntuacion de secuencias mediante funcion de energia: al ser un modelo energy-based, puede emplearse para asignar puntuaciones de verosimilitud no normalizadas a secuencias, util en reranking y evaluacion.
- Extraccion de representaciones internas: al ser un transformer de 12 bloques y 768 dimensiones, permite obtener embeddings contextuales de tokens y secuencias.
- Generacion de texto autoregresiva: no documentada por el autor; el pipeline declarado no es `text-generation`, por lo que no debe asumirse capacidad generativa directa sin validacion.
- Tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponibles; no se declara lista de idiomas.
- Capacidades especiales (modo thinking, vision, audio): no disponibles.

## Casos de uso

- Investigacion en modelos energy-based: sirve como checkpoint de referencia para reproducir y analizar la formulacion OpenEBFM en tareas de lenguaje, comparando su comportamiento con transformers autoregresivos de tamano similar.
- Punto de partida para ajuste fino: al ser un checkpoint de preentrenamiento con licencia MIT, puede servir de base para tareas posteriores de clasificacion, fill-mask o modelado de lenguaje especifico de dominio, siempre que se valide primero su calidad.
- Reranking de candidatos: la puntuacion de energia del modelo puede usarse para reordenar un conjunto de respuestas o traducciones generadas por otro sistema, aprovechando su capacidad de asignar verosimilitud a secuencias.
- Deteccion de anomalias textuales: comparando la energia asignada a textos normales frente a textos corruptos o fuera de distribucion, en un contexto de control de calidad de datos.
- Filtrado de datasets: puntuar grandes colecciones de texto para descartar muestras de baja calidad o mal formadas antes de usarlas en el entrenamiento de otros modelos.
- Experimentos academicos de eficiencia: con 160M parametros y contexto de 2048, cabe en GPU de consumo y permite estudiar el coste computacional de la inferencia energy-based frente a alternativas autoregresivas.
- Ensenanza y divulgacion: util para demostrar en un curso o articulo como se implementa y se carga un modelo de lenguaje con arquitectura personalizada en el ecosistema Transformers.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: los pesos en safetensors ocupan aproximadamente 0,6 GB en precision FP32 (160,5M parametros x 4 bytes); en FP16 o BF16 se reduce a unos 0,32 GB. El repositorio completo ocupa 1,3 GB por los ficheros auxiliares.
- GPU recomendadas: cualquier GPU con al menos 2-4 GB de VRAM libre es suficiente para FP32; una RTX 3060, RTX 4060, RTX 4090, A100 o H100 son mas que suficientes.
- GPU de consumo: si, cabe holgadamente en cualquier GPU de consumo moderna e incluso en CPU para inferencia por lotes pequenos.
- Opciones de despliegue: al requerir `trust_remote_code=True` y codigo personalizado, el despliegue esta limitado a Transformers con codigo remoto habilitado. No hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI, ya que estos motores no reconocen la arquitectura OpenEBFM personalizada.
- Latencia y throughput: no disponibles; dependen de la implementacion personalizada y del hardware.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Arquitectura | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| EBFM-ClimbMix-160M | 160,5M | 2048 | OpenEBFM energy-based (d12) | MIT | Hugging Face, codigo remoto |
| BERT-base | 110M | 512 | Transformer encoder | Apache 2.0 | Hugging Face, ampliamente soportado |
| RoBERTa-base | 125M | 512 | Transformer encoder | MIT | Hugging Face, ampliamente soportado |
| GPT-2 small | 124M | 1024 | Transformer decoder | MIT | Hugging Face, ampliamente soportado |

La comparativa se limita a la escala de parametros y al tipo de tarea (modelado de lenguaje enmascarado en el caso de BERT y RoBERTa). No hay datos de rendimiento del EBFM-ClimbMix-160M que permitan una comparacion cuantitativa con estas alternativas. La diferencia principal es arquitectonica: los tres modelos de referencia son transformers estandar con soporte nativo en multiples motores de inferencia, mientras que el EBFM requiere codigo remoto y carece de ecosistema de despliegue.

## Limitaciones y advertencias

- Modelo de preentrenamiento sin ajuste fino: no esta alineado para instrucciones, dialogo ni tareas concretas; su salida directa no debe tratarse como un asistente.
- Idiomas no declarados: se desconoce que lenguas cubre el dataset ClimbMix y en que medida; no debe asumirse un rendimiento multilingue.
- Riesgo de alucinacion y sesgos: no evaluado por el autor; al ser un modelo de lenguaje entrenado sobre datos web, es probable que reproduzca sesgos presentes en el corpus, aunque no hay documentacion al respecto.
- Dependencia de codigo remoto: la carga exige `trust_remote_code=True`, lo que implica ejecutar codigo Python del repositorio; conviene auditar `modeling_ebfm.py` y `configuration_ebfm.py` antes de usarlo en produccion.
- Ecosistema limitado: no hay soporte documentado en vLLM, llama.cpp, Ollama, TGI ni en herramientas de cuantizacion estandar, lo que complica el despliegue a escala.
- Contexto corto: 2048 tokens limita casos de uso que requieran documentos largos o conversaciones multi-turno extensas.
- Sin benchmarks publicados: no es posible verificar su calidad frente a alternativas; cualquier uso en produccion deberia ir precedido de una evaluacion propia.
- Licencia MIT: permite uso comercial y modificacion, pero no exime de las obligaciones de atribucion ni de las responsabilidades sobre el codigo remoto ejecutado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/guan-wang/EBFM-ClimbMix-160M
- Repositorio OpenEBFM en GitHub: https://github.com/datamllab/openebfm
