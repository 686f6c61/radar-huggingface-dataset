# DeepLearnPhysics/panda-v2-instance.next-aiss_ft_tpcpp-10m-1k

## Resumen

panda-v2-instance.next-aiss_ft_tpcpp-10m-1k es un modelo de segmentación de instancias para nubes de puntos tridimensionales procedentes de detectores de física de partículas. Lo desarrolla el grupo DeepLearnPhysics y forma parte de la familia Panda V2, una propuesta de modelo fundacional a nivel de sensor para física de altas energías y nuclear. El modelo concreto que nos ocupa es un ajuste fino del codificador `panda-v2.next-aiss` sobre 1.000 eventos etiquetados del conjunto TPCpp-10M, con adaptadores LoRA de rango 16 y la cabeza de segmentación entrenada en paralelo.

El problema que resuelve es la asignación por punto (píxel o vóxel del detector) a una instancia física concreta: trazas, vértices o depósitos de energía. En lugar de reconstruir partículas con algoritmos tradicionales, el modelo aprende una representación geométrica y semántica directamente de las coordenadas y características de la nube de puntos, y produce identificadores de instancia, clases y confianzas por punto.

Es relevante porque demuestra que un codificador preentrenado en un dominio (NEXT-AISS) se puede transferir con bajo coste computacional (LoRA) a otro detector (TPCpp-10M) manteniendo un rendimiento competitivo. El modelo tiene 59,8 millones de parámetros y un repositorio de 0,2 GB, lo que lo hace manejable en hardware de laboratorio. La información pública disponible es escasa en cuanto a licencia, idiomas y benchmarks, por lo que esta ficha marca explícitamente los datos no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Codificador de nubes de puntos Panda V2 (detector `panda-detector-v2m1`) con cabeza de segmentación de instancias; ajuste fino con LoRA de rango 16 |
| Parametros totales | 59.836.824 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo de nubes de puntos, no de texto) |
| Tipos de cuantizacion | No disponible; pesos en safetensors sin cuantización publicada |
| Idiomas soportados | No disponible (no procesa lenguaje natural) |
| Licencia | No disponible |
| Formato de pesos | safetensors |
| Libreria de inferencia | pimm |
| Tamano del repositorio | 0,2 GB |
| Backend de atención | FlashAttention por defecto; `attention_backend="torch"` en GPUs sin FlashAttention |

## Arquitectura y entrenamiento

El modelo se apoya en el codificador `panda-v2.next-aiss`, preentrenado sobre el conjunto NEXT-AISS, que procesa nubes de puntos con características geométricas y de señal del detector. Sobre ese codificador se aplican adaptadores LoRA de rango 16 y se entrena la cabeza de segmentación de instancias del detector Panda V2 (`panda-detector-v2m1`). El ajuste fino se realizó sobre 1.000 eventos etiquetados de TPCpp-10M, y los pesos publicados corresponden al mejor checkpoint de validación de la ejecución `panda-v2-sphenix-n1000-from-next`, evaluado sobre el split de test del artículo.

La innovación principal es el esquema de transferencia entre dominios: en lugar de reentrenar el codificador completo, se congela y se adapta con LoRA, lo que reduce el coste de entrenamiento y el tamaño del artefacto. El modelo opera a nivel de sensor, es decir, cada punto de la nube corresponde a una lectura del detector, y la cabeza produce una asignación de instancia por punto. No se dispone de información pública sobre el número exacto de tokens de entrenamiento, la composición detallada del dataset ni si se aplicaron técnicas de RLHF o DPO (no aplicables en este dominio). Tampoco se documentan innovaciones como decodificación especulativa o atención lineal.

## Capacidades

- Segmentación de instancias en nubes de puntos 3D: asigna a cada punto un identificador de instancia, una clase y una confianza.
- Transferencia entre dominios: el codificador preentrenado en NEXT-AISS se adapta a TPCpp-10M con LoRA de rango 16.
- Procesamiento a nivel de sensor: trabaja directamente sobre las lecturas del detector, sin reconstrucción geométrica previa.
- Postprocesado integrado: el método `postprocess` devuelve identificadores de instancia, clases y confianzas por punto.
- Compatibilidad con FlashAttention y con backend de atención alternativo (`torch`) para GPUs sin soporte.
- No soporta tool calling, function calling, agentes ni razonamiento multi-turno: es un modelo de visión 3D, no un modelo de lenguaje.
- No tiene capacidades multilingües ni modo de razonamiento explícito.

## Casos de uso

- Reconstrucción de trazas en cámaras de proyección temporal (TPC): el modelo asigna cada punto de la nube a una traza candidata, lo que permite separar partículas que se cruzan en el volumen sensible sin depender de ajustes geométricos iterativos.
- Etiquetado de eventos en experimentos de neutrinos: con 1.000 eventos de ajuste fino, se puede desplegar como etiquetador automático de eventos en pipelines de análisis, reduciendo la carga de anotación manual.
- Control de calidad de datos: comparar la segmentación del modelo con la reconstrucción oficial para detectar eventos anómalos o calibraciones defectuosas en el detector.
- Transferencia a nuevos detectores: usar el codificador `panda-v2.next-aiss` como punto de partida y aplicar LoRA sobre un conjunto pequeño de eventos del nuevo detector, como se hizo aquí con TPCpp-10M.
- Segmentación de depósitos de energía en calorímetros o detectores de píxeles: la cabeza de instancias es agnóstica al tipo de sensor siempre que la nube de puntos tenga las características esperadas.
- Generación de datasets sintéticos etiquetados: el modelo puede preetiquetar grandes volúmenes de simulación para entrenar modelos posteriores o para validar reconstrucciones alternativas.
- Investigación en modelos fundacionales para física: servir como referencia reproducible para estudiar el efecto del preentrenamiento y del ajuste con LoRA en tareas de segmentación de partículas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card indica que estos pesos son los evaluados en el split de test del artículo "Panda Diplomacy: Sensor-level Representation Learning across High-Energy and Nuclear Physics" (arXiv:2609.00611), pero no se incluyen las métricas numéricas en la información proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia: al tratarse de un modelo de 59,8 M de parámetros en safetensors (aproximadamente 0,24 GB en fp32), la inferencia cabe holgadamente en cualquier GPU consumer con 4 GB o más; el cuello de botella es el tamaño del lote de nubes de puntos, no los pesos.
- GPU recomendadas: RTX 3090, RTX 4090, A100 o H100 para lotes grandes de eventos; GPUs con FlashAttention para el máximo rendimiento.
- Cabe en GPU consumer: sí, en tarjetas con soporte CUDA y suficiente memoria para el lote de puntos; en GPUs sin FlashAttention debe pasarse `attention_backend="torch"`.
- Opciones de despliegue: librería `pimm` (carga con `pimm.from_pretrained`), con soporte para `device="cuda"`; no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye otros modelos de segmentación de instancias en nubes de puntos para física de partículas con los que comparar parámetros, contexto o rendimiento. El propio artículo referencia el codificador base `panda-v2.next-aiss`, pero no se ofrecen métricas comparativas en la documentación disponible.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados; al entrenarse con 1.000 eventos de TPCpp-10M, el modelo puede estar sesgado hacia las condiciones de ese detector y ese rango de energías.
- Riesgo de alucinación: en segmentación de instancias, el equivalente es asignar puntos a instancias inexistentes o fusionar trazas distintas; no se han publicado tasas de error en la información disponible.
- Limitaciones de contexto o idioma: no aplica en el sentido de lenguaje natural, pero el modelo está especializado en nubes de puntos con las características del detector Panda V2 y puede degradarse con otros formatos de entrada.
- Restricciones de licencia: la licencia no está disponible, por lo que no se puede confirmar el uso comercial; debe consultarse con el autor antes de desplegarlo en producción.
- Caveat para producción: requiere las transformaciones de evaluación del fichero `configs/panda/v2/tpcpp-10m/instance-panda-v2m1-1a-transfer-lora.py` del repositorio `pimm`; un preprocesado incorrecto invalida las salidas.
- Dependencia de FlashAttention: en GPUs sin soporte hay que cambiar el backend de atención, lo que puede alterar el rendimiento.
- Documentación escasa: sin métricas de test publicadas en la model card, la validación en producción requiere una evaluación propia sobre datos del detector objetivo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/DeepLearnPhysics/panda-v2-instance.next-aiss_ft_tpcpp-10m-1k
- Codificador base: https://huggingface.co/DeepLearnPhysics/panda-v2.next-aiss
- Repositorio pimm: https://github.com/DeepLearnPhysics/particle-imaging-models
- Artículo: https://arxiv.org/abs/2609.00611
- Dataset NEXT-AISS: https://huggingface.co/datasets/DeepLearnPhysics/next-aiss
- Dataset TPCpp-10M: https://huggingface.co/datasets/DeepLearnPhysics/tpcpp-10m
