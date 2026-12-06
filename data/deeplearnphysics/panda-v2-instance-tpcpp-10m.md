# DeepLearnPhysics/panda-v2-instance.tpcpp-10m

## Resumen

panda-v2-instance.tpcpp-10m es un modelo de segmentación de instancias para datos de física de partículas, desarrollado por el grupo DeepLearnPhysics. Se trata de la cabeza de segmentación (instance head) del detector Panda V2, construida sobre el encoder `panda-v2.tpcpp-10m`, que fue preentrenado sobre el conjunto TPCpp-10M. El modelo está adaptado mediante LoRA de rango 16 y afinado de forma conjunta con la cabeza sobre los 70 000 eventos etiquetados de TPCpp-10M. Los pesos publicados corresponden al mejor checkpoint de validación de la ejecución `panda-v2-sphenix-n70k`, evaluado sobre el split de test del artículo asociado.

El modelo resuelve el problema de asignar identificadores de instancia por punto a nubes de puntos tridimensionales procedentes de detectores de tiempo de proyección (TPC), separando las trazas de partículas individuales dentro de una misma interacción. Es relevante para la comunidad de física de altas energías y nuclear porque permite pasar de una representación a nivel de sensor a una reconstrucción por instancias, un paso clave en el análisis de eventos en experimentos como sPHENIX.

Arquitectura de red neuronal sobre nubes de puntos (point cloud), con un encoder transformer adaptado mediante LoRA y una cabeza de segmentación de instancias. El modelo tiene 59 836 824 parámetros totales y un tamaño de repositorio de 0,2 GB en formato safetensors. La licencia y los idiomas soportados no están disponibles en la información proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder de nubes de puntos (Panda V2) con cabeza de segmentación de instancias; adaptación LoRA de rango 16 |
| Parametros totales | 59 836 824 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo sobre nubes de puntos, no sobre secuencias de texto) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | no disponible |
| Formato de pesos | safetensors |
| Libreria | pimm |
| Dataset de entrenamiento | DeepLearnPhysics/tpcpp-10m (70 000 eventos etiquetados) |
| Encoder base | DeepLearnPhysics/panda-v2.tpcpp-10m |
| Checkpoint | mejor validación de `panda-v2-sphenix-n70k` |
| Tamaño del repositorio | 0,2 GB |

## Arquitectura y entrenamiento

El modelo es un sistema de segmentación de instancias sobre nubes de puntos. La entrada son puntos tridimensionales procedentes de un detector TPC, y la salida son identificadores de instancia por punto, junto con clases y confianzas tras el postprocesado. El encoder es `panda-v2.tpcpp-10m`, un modelo preentrenado sobre el conjunto TPCpp-10M; sobre él se aplica una adaptación LoRA de rango 16, y la cabeza de segmentación se entrena de forma conjunta con la adaptación LoRA sobre los 70 000 eventos etiquetados de TPCpp-10M.

El entrenamiento se realizó en el marco del artículo "Panda Diplomacy: Sensor-level Representation Learning across High-Energy and Nuclear Physics" (arXiv 2609.00611). El modelo forma parte de la librería `pimm` (particle-imaging-models), que proporciona las transformaciones de evaluación y el pipeline de inferencia. No se dispone de información detallada sobre el número de tokens, la composición exacta del dataset ni el uso de RLHF/DPO, ya que no es un modelo de lenguaje. La innovación principal es el uso de un encoder preentrenado a nivel de sensor con adaptación LoRA eficiente para una tarea concreta de segmentación de instancias en física de partículas.

## Capacidades

- Segmentación de instancias por punto en nubes de puntos de detectores TPC.
- Asignación de identificadores de instancia, clases y confianzas por punto tras el postprocesado.
- Aprovechamiento de un encoder preentrenado a nivel de sensor (Panda V2) para representaciones de física de altas energías y nuclear.
- Adaptación eficiente mediante LoRA de rango 16 sobre el encoder base.
- Inferencia con backend de atención FlashAttention, con opción de backend `torch` en GPUs sin FlashAttention.
- Integración con la librería `pimm` mediante `pimm.from_pretrained` y `model.postprocess`.
- No dispone de capacidades de generación de texto, tool calling, agentes ni multilingüismo, al no ser un modelo de lenguaje.

## Casos de uso

- Reconstrucción de trazas en experimentos TPC: el modelo asigna un identificador de instancia a cada punto de la nube, permitiendo separar las trazas de partículas individuales dentro de un mismo evento de colisión. Es adecuado porque está entrenado específicamente sobre eventos etiquetados de TPCpp-10M.
- Análisis de eventos en sPHENIX: al estar afinado sobre el checkpoint `panda-v2-sphenix-n70k`, puede emplearse en la cadena de reconstrucción de eventos de este experimento para obtener segmentación por instancias a partir de datos a nivel de sensor.
- Preprocesado para pipelines de física de altas energías: la salida por instancias puede alimentar etapas posteriores de reconstrucción y análisis, sustituyendo o complementando métodos tradicionales de clustering.
- Investigación en representaciones a nivel de sensor: el encoder base `panda-v2.tpcpp-10m` y esta cabeza permiten estudiar el transfer learning entre tareas de física de altas energías y nuclear.
- Evaluación comparativa de segmentación de instancias: el modelo sirve como referencia reproducible sobre el split de test de TPCpp-10M para comparar con otros métodos de segmentación.
- Prototipado en GPUs de consumo: con 59,8 millones de parámetros y 0,2 GB de pesos, el modelo puede ejecutarse en GPUs de gama media para experimentación, usando el backend de atención `torch` si no hay FlashAttention.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 59,8 millones de parámetros y pesos en safetensors de 0,2 GB, la inferencia en precisión de 16 bits requiere aproximadamente 0,12 GB solo para pesos, más memoria para activaciones y el batch de nubes de puntos.
- GPU recomendadas: no disponible en la información proporcionada; el modelo soporta FlashAttention y ofrece un backend `torch` alternativo para GPUs sin FlashAttention.
- Cabe en GPU de consumo: sí, por el tamaño reducido de parámetros (59,8 M), aunque la memoria de activaciones depende del tamaño del batch de puntos.
- Opciones de despliegue: librería `pimm` (`pimm.from_pretrained` con `device="cuda"` y `attention_backend="torch"` si no hay FlashAttention). No se mencionan vLLM, llama.cpp, Ollama ni TGI, al no ser un modelo de lenguaje.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye modelos comparables de la misma categoría (segmentación de instancias en nubes de puntos para física de partículas) con parámetros, contexto, rendimiento o licencia que permitan una comparación rigurosa.

## Limitaciones y advertencias

- Licencia no disponible: no se puede confirmar si el uso comercial está permitido; es necesario contactar con el autor antes de usarlo en producción.
- Modelo específico de dominio: está entrenado sobre TPCpp-10M y afinado para eventos de sPHENIX; su rendimiento fuera de esa distribución de datos no está garantizado.
- No es un modelo de lenguaje: no soporta generación de texto, tool calling, agentes ni capacidades multilingües.
- Riesgo de alucinación no aplicable en el sentido habitual, pero sí existe riesgo de segmentaciones incorrectas o identificadores de instancia erróneos en eventos con alta densidad de trazas.
- Requiere las transformaciones de evaluación específicas de `configs/panda/v2/tpcpp-10m/instance-panda-v2m1-0a-lora.py` en `pimm`; un preprocesado distinto puede degradar los resultados.
- En GPUs sin FlashAttention es necesario pasar `attention_backend="torch"`, lo que puede afectar al rendimiento.
- Sesgos conocidos: no disponibles en la información proporcionada.
- Limitaciones de contexto o idioma: no aplicables al no ser un modelo de texto.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/DeepLearnPhysics/panda-v2-instance.tpcpp-10m
- Encoder base: https://huggingface.co/DeepLearnPhysics/panda-v2.tpcpp-10m
- Dataset: https://huggingface.co/datasets/DeepLearnPhysics/tpcpp-10m
- Repositorio pimm: https://github.com/DeepLearnPhysics/particle-imaging-models
- Artículo (arXiv): https://arxiv.org/abs/2609.00611
