# DeepLearnPhysics/panda-v2-instance.wand-sk-like_ft_wand-sk-like-1k

## Resumen

panda-v2-instance.wand-sk-like_ft_wand-sk-like-1k es un modelo de segmentación de instancias para física de partículas, desarrollado por DeepLearnPhysics. Se trata de un ajuste fino (fine-tuning) del encoder panda-v2.wand-sk-like, preentrenado sobre datos del detector WAND con eventos tipo SK, al que se le añade una cabeza de segmentación y se adapta mediante LoRA de rango 16 sobre 1.000 eventos etiquetados de WAND SK-like. El modelo forma parte de la familia Panda V2 (panda-detector-v2m1) y se distribuye a través de la librería pimm, específica para imagen de partículas.

El modelo resuelve el problema de asignar identificadores de instancia, clases y confianzas a cada punto de una nube de puntos procedente de un detector de partículas. A diferencia de los modelos de lenguaje, opera sobre datos de nubes de puntos (point clouds) en el dominio de la física de altas energías y nuclear, y su relevancia radica en que aplica aprendizaje de representación a nivel de sensor para tareas de reconstrucción y análisis de eventos en experimentos de física.

Con 60.122.830 parámetros totales y un tamaño de repositorio de 0,2 GB, es un modelo compacto orientado a inferencia en GPU. Los pesos corresponden al mejor checkpoint de validación del run panda-v2-wand-n1000-from-wand, evaluado sobre el split de test del artículo "Panda Diplomacy: Sensor-level Representation Learning across High-Energy and Nuclear Physics".

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Panda V2 (panda-detector-v2m1), encoder de nubes de puntos con cabeza de segmentación de instancias; adaptación LoRA rango 16 |
| Parametros totales | 60.122.830 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo sobre nubes de puntos, no texto) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; sin variantes GGUF publicadas) |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | no disponible |
| Formato de pesos | safetensors |
| Libreria | pimm |
| Tamano del repositorio | 0,2 GB |
| Dataset de ajuste | DeepLearnPhysics/wand-sk-like (1.000 eventos etiquetados) |
| Backend de atencion | FlashAttention por defecto; `attention_backend="torch"` en GPUs sin FlashAttention |

## Arquitectura y entrenamiento

El modelo se basa en el detector Panda V2 (panda-detector-v2m1), un encoder para nubes de puntos que procesa eventos de detectores de partículas y produce representaciones a nivel de sensor. Sobre este encoder se aplica una adaptación LoRA de rango 16, junto con el ajuste de la cabeza de segmentación de instancias. El entrenamiento parte del encoder preentrenado panda-v2.wand-sk-like y se ajusta sobre 1.000 eventos etiquetados del conjunto WAND SK-like. Los pesos publicados corresponden al mejor checkpoint de validación del run panda-v2-wand-n1000-from-wand, que es el evaluado sobre el split de test en el artículo asociado.

No se dispone de información detallada sobre el número total de tokens o eventos de preentrenamiento, la composición completa del dataset ni si se emplearon técnicas de RLHF o DPO (no aplicables en este dominio). La innovación técnica principal es el uso de adaptación LoRA sobre un encoder preentrenado de física de partículas, lo que permite transferir representaciones aprendidas en un conjunto de datos a otro con solo 1.000 eventos etiquetados, reduciendo el coste de anotación. El modelo emplea FlashAttention como backend por defecto, con opción de usar atención estándar de PyTorch en GPUs sin soporte.

## Capacidades

- Segmentación de instancias sobre nubes de puntos: asigna identificadores de instancia por punto, junto con clases y confianzas.
- Procesamiento de eventos de detectores de partículas en el dominio de física de altas energías y nuclear.
- Transferencia de aprendizaje mediante LoRA desde un encoder preentrenado (panda-v2.wand-sk-like).
- Inferencia en GPU con backend FlashAttention o atención torch.
- Postprocesado integrado para extraer instancias, clases y confianzas a partir de la salida del modelo.
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso (no es un modelo de lenguaje).
- No dispone de capacidades multilingües, visión genérica, audio ni modo de razonamiento (thinking mode).

## Casos de uso

- Reconstrucción de eventos en experimentos de física de partículas: el modelo segmenta las nubes de puntos de un detector para identificar instancias individuales, lo que permite reconstruir trayectorias y vértices en análisis de eventos de altas energías.
- Análisis de datos del detector WAND: dado que el ajuste se realizó sobre eventos WAND SK-like, es adecuado para tareas de segmentación en ese detector concreto, aprovechando el preentrenamiento específico del dominio.
- Transferencia a nuevos conjuntos de datos con pocas etiquetas: gracias a la adaptación LoRA sobre un encoder preentrenado, se puede reajustar con un número reducido de eventos etiquetados para adaptarse a nuevas condiciones del detector.
- Investigación en aprendizaje de representación a nivel de sensor: sirve como punto de partida para estudiar técnicas de preentrenamiento y ajuste fino en física de partículas, comparando con el encoder base sin ajustar.
- Prototipado de pipelines de segmentación de instancias: la API de pimm permite cargar el modelo con `pimm.from_pretrained`, ejecutar la inferencia y aplicar `model.postprocess` para obtener instancias, lo que facilita la integración en flujos de análisis existentes.
- Evaluación comparativa de arquitecturas de nubes de puntos: al estar evaluado sobre el split de test del artículo, puede usarse como referencia para comparar con otros modelos de segmentación en el mismo dominio.
- Docencia y experimentación en física computacional: modelo compacto (60M parámetros, 0,2 GB) que cabe en GPUs de consumo y permite experimentar con segmentación de instancias en nubes de puntos sin infraestructura pesada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo tiene 60,1 millones de parámetros y el repositorio ocupa 0,2 GB en safetensors; en precisión completa (fp32) requeriría aproximadamente 0,24 GB solo para pesos, más memoria para activaciones y nubes de puntos. En fp16 o bf16, el peso de los parámetros se reduce a unos 0,12 GB. La VRAM total dependerá del tamaño del batch de puntos y de las activaciones.
- GPU recomendadas: cualquier GPU con soporte CUDA es suficiente por tamaño; se recomienda una GPU con FlashAttention para el backend por defecto (por ejemplo, A100, H100 o RTX 4090). En GPUs sin FlashAttention, debe pasarse `attention_backend="torch"`.
- Cabe en GPU de consumo: sí, por el reducido número de parámetros (60M) y el tamaño del repositorio (0,2 GB); es viable en GPUs de consumo con suficiente memoria para el batch de nubes de puntos.
- Opciones de despliegue: la librería pimm (carga con `pimm.from_pretrained`); no se han publicado variantes para vLLM, llama.cpp, Ollama o TGI, que no son aplicables a este tipo de modelo.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la información proporcionada. El modelo pertenece a la familia Panda V2 y se puede comparar con su encoder base panda-v2.wand-sk-like (sin cabeza de segmentación ni ajuste LoRA), pero no se han proporcionado datos de rendimiento de alternativas.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| panda-v2-instance.wand-sk-like_ft_wand-sk-like-1k | 60.122.830 | no disponible | no disponible | Hugging Face (pimm) |
| panda-v2.wand-sk-like (encoder base) | no disponible | no disponible | no disponible | Hugging Face |
| Otros modelos de segmentación de nubes de puntos | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Sesgos conocidos: no disponible; al entrenarse sobre eventos de un detector concreto (WAND SK-like), el rendimiento puede degradarse en datos de otros detectores o condiciones experimentales distintas.
- Riesgo de alucinación: no aplicable en el sentido de modelos de lenguaje, pero existe riesgo de segmentaciones erróneas o asignaciones de instancia incorrectas en eventos con alta ocupación o ruido.
- Limitaciones de contexto o idioma: no es un modelo de lenguaje; no procesa texto ni tiene ventana de contexto lingüístico. Su ámbito es exclusivamente nubes de puntos de física de partículas.
- Restricciones de licencia para uso comercial: la licencia no está disponible en la información proporcionada, por lo que debe verificarse antes de cualquier uso comercial.
- Caveats para producción: el modelo se ajustó con solo 1.000 eventos etiquetados, lo que puede limitar su generalización; se recomienda validar sobre datos propios antes de desplegarlo. En GPUs sin FlashAttention es necesario configurar `attention_backend="torch"`. El modelo requiere las transformaciones de evaluación del fichero de configuración de pimm para preparar las entradas correctamente.

## Enlaces

- Hugging Face: https://huggingface.co/DeepLearnPhysics/panda-v2-instance.wand-sk-like_ft_wand-sk-like-1k
- Encoder base: https://huggingface.co/DeepLearnPhysics/panda-v2.wand-sk-like
- Repositorio pimm: https://github.com/DeepLearnPhysics/particle-imaging-models
- Artículo (arXiv): https://arxiv.org/abs/2609.00611
- Dataset: DeepLearnPhysics/wand-sk-like
