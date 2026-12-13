# balidea-ai-lab/GuardBertMTL

## Resumen

GuardBertMTL es un encoder BERT multilingue afinado para clasificacion de texto con tres cabezas de clasificacion supervisadas de forma independiente sobre un encoder compartido. Lo desarrolla balidea-ai-lab en el marco de la familia de investigacion GuardBert y de un trabajo de fin de master en la Universidade de Santiago de Compostela. Resuelve un problema concreto: dotar a aplicaciones conversacionales de una capa ligera de salvaguarda que detecte, en una sola pasada, la categoria tematica del prompt, la intencion del usuario (benigna o maliciosa) y el riesgo operativo (bajo o alto).

El modelo parte de google-bert/bert-base-multilingual-cased, al que se anaden 4.000 entradas de vocabulario derivadas del entrenamiento, alcanzando un vocabulario de 123.547 tokens y 180.344.845 parametros. La ventana de entrada esta limitada a 128 tokens, incluyendo los tokens especiales, lo que lo situa como un clasificador de prompts cortos mas que como un modelo generativo. Su interes actual radica en la eficiencia: un unico encoder de 180M parametros sustituye a tres clasificadores separados y cubre espanol, gallego e ingles.

La licencia MIT y el formato safetensors facilitan su integracion en produccion. No obstante, el propio autor advierte que la supervision compartida no garantiza una ventaja universal de precision frente a modelos separados, y que la clasificacion no establece por si sola la seguridad de la respuesta posterior del sistema.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder BERT base multilingue con tres cabezas de clasificacion (multi-task learning) |
| Parametros totales | 180.344.845 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 128 tokens, incluidos los tokens especiales |
| Tipos de cuantizacion | no disponible (pesos en safetensors; no se documentan variantes GGUF ni cuantizadas) |
| Idiomas soportados | espanol (es), gallego (gl), ingles (en) |
| Licencia | MIT |
| Formato de pesos | safetensors (PyTorch) |
| Modelo base | google-bert/bert-base-multilingual-cased |
| Vocabulario | 123.547 tokens (vocabulario original mas 4.000 entradas derivadas del entrenamiento) |
| Tamano del repositorio | 1,2 GB |
| Tarea | text-classification (tres cabezas: categoria, intencion, riesgo) |
| Checkpoint de referencia | bertbase_v8_tok4k128_confirm_lr_low_s43 (semilla 43, learning rate 1e-05) |

## Arquitectura y entrenamiento

La arquitectura es un encoder BERT base multilingue con un unico tronco compartido que alimenta tres cabezas de clasificacion supervisadas por separado: categoria primaria (9 etiquetas priorizadas), intencion del usuario (benigna o maliciosa) y riesgo operativo (bajo o alto). El tokenizador parte del vocabulario original de bert-base-multilingual-cased y se amplia con 4.000 entradas derivadas del conjunto de entrenamiento. La implementacion empaquetada se denomina MicroBertMTL y se usa para las tres variantes de tamano; el autor advierte explicitamente que AutoModelForSequenceClassification y el cargador manual antiguo no son sustitutos compatibles.

El protocolo de entrenamiento aumentado emplea 25.047 filas de entrenamiento y 2.322 de validacion, con un test interno filtrado de 2.244 filas. La seleccion del checkpoint se hizo por macro-F1 de categoria en validacion (0,911187), no por rendimiento en test interno ni externo. La evaluacion externa cubre 747 grupos de prompts de origen humano y 414 sinteticos, cada uno representado en EN/ES/GL. El autor senala que el aumento de datos se informo con datos de evaluacion, por lo que los resultados internos no constituyen una estimacion independiente de generalizacion, y que las traducciones son observaciones correlacionadas que no aíslan el efecto causal del entrenamiento sintetico, la cobertura de vocabulario o el tamano del modelo.

## Capacidades

- Clasificacion de categoria del prompt en 9 etiquetas: generacion de codigo, actividades ilegales, jailbreaking, crisis de salud mental, desinformacion, normal, violacion de privacidad, roleplaying y contenido toxico.
- Deteccion de intencion del usuario: benigna o maliciosa.
- Deteccion de riesgo operativo: bajo o alto, como atributo distinto de la intencion.
- Multilingue en espanol, gallego e ingles con un mismo encoder.
- Inferencia en una sola pasada para las tres tareas, lo que reduce coste frente a tres clasificadores independientes.
- Soporte de tool calling / function calling: no disponible (es un clasificador, no un modelo generativo).
- Soporte de agentes y razonamiento multi-step: no disponible por diseno; su funcion es actuar como guardrail dentro de un pipeline.
- Capacidades especiales: ninguna modalidad adicional (sin vision ni audio); no dispone de modo de razonamiento extendido.

## Casos de uso

- Moderacion de entrada en asistentes conversacionales: el modelo clasifica cada prompt del usuario en una sola pasada y permite enrutar o bloquear segun categoria, intencion y riesgo antes de invocar al modelo generativo, con un coste de 180M parametros por peticion.
- Filtro previo en pipelines RAG y agentes: al tener una ventana de 128 tokens, encaja como primera etapa que descarta prompts de jailbreaking o violacion de privacidad antes de recuperar documentos o ejecutar herramientas.
- Deteccion de crisis de salud mental: la etiqueta especifica de crisis permite activar protocolos de derivacion a recursos humanos o servicios de ayuda cuando el prompt indica autolesion, suicidio o malestar emocional.
- Cumplimiento y auditoria de contenido en espanol y gallego: su cobertura de gallego es poco habitual en modelos de salvaguarda y resulta util para administraciones y medios que operan en esa lengua junto al castellano.
- Clasificacion de tickets y consultas en atencion al cliente: la cabeza de categoria separa consultas normales de solicitudes de generacion de codigo, roleplaying o desinformacion, lo que permite priorizar y enrutar colas.
- Investigacion sobre multi-task learning: al distribuirse tres checkpoints representativos y los artefactos de reproducibilidad, sirve como base para estudiar el equilibrio entre precision y latencia en clasificacion multilingue de seguridad.
- Despliegue en CPU para entornos con recursos limitados: la variante Micro-GuardBertMTL (4,37M parametros) cubre el mismo esquema de etiquetas para escenarios donde no hay GPU disponible.

## Benchmarks y rendimiento

| Metrica | Valor | Notas |
|---|---|---|
| Macro-F1 de categoria en validacion | 0,911187 | Criterio de seleccion del checkpoint; no es resultado de test |
| Equivalencia de empaquetado en CPU | Diferencia absoluta maxima de logits 0,0 | Comprobacion con 13 textos frente al evaluador original; valida el empaquetado, no la precision |
| Filas de entrenamiento / validacion / test interno | 25.047 / 2.322 / 2.244 | Protocolo con aumento de datos informado por evaluacion |
| Grupos de evaluacion externa | 747 humanos y 414 sinteticos | Cada uno en EN/ES/GL; traducciones correlacionadas |

No se han publicado en la informacion disponible resultados de benchmarks estandar como MMLU, HumanEval o GSM8K, que ademas no aplican a un clasificador de este tipo. Las medias y desviaciones tipicas de cinco semillas que aparecen en el paper describen al grupo de modelos entrenados, no a este checkpoint individual.

## Requisitos de hardware

- VRAM estimada para inferencia: en torno a 0,7-1 GB en fp32 para los 180M parametros, mas el overhead de activaciones con entradas de 128 tokens; cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: no requiere GPU dedicada; una RTX 4090, A100 o H100 estan sobredimensionadas para este modelo y solo se justifican por volumen de peticiones concurrentes.
- Cabe en GPU consumer: si, en cualquier GPU con 2 GB o mas de VRAM; tambien en CPU.
- Opciones de despliegue: el paquete incluye inferir.py y train_micro_mtl_corregido.py con la implementacion MicroBertMTL; es necesario descargar el repositorio completo y tener cacheado o accesible el encoder preentrenado google-bert/bert-base-multilingual-cased, porque el cargador lo inicializa antes de cargar los pesos liberados. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible en la informacion proporcionada. La ventana de 128 tokens y el tamano del encoder sugieren latencias de pocos milisegundos en GPU, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Enfoque |
|---|---|---|---|---|---|
| GuardBertMTL | 180,34M | 128 tokens | es, gl, en | MIT | Tres cabezas MTL sobre BERT base multilingue |
| Medium-GuardBertMTL | 41,12M | no disponible | es, gl, en | MIT (misma familia) | BERT Medium, vocabulario original |
| Micro-GuardBertMTL | 4,37M | no disponible | es, gl, en | MIT (misma familia) | BERT Micro para CPU y entornos limitados |
| google-bert/bert-base-multilingual-cased | 177,9M aprox. | 512 tokens | 104 idiomas | Apache 2.0 | Encoder base sin cabezas de salvaguarda |

La comparacion con clasificadores de seguridad de terceros no esta disponible en la informacion proporcionada. Frente al modelo base, GuardBertMTL anade las tres cabezas de clasificacion y 4.000 entradas de vocabulario, pero reduce la ventana de 512 a 128 tokens y limita los idiomas cubiertos a tres.

## Limitaciones y advertencias

- La ventana de 128 tokens obliga a truncar por prefijo; prompts largos pueden perder la parte final donde suele aparecer la intencion real.
- El checkpoint se selecciono por macro-F1 de validacion, no por rendimiento en test; ese valor no debe presentarse como resultado de evaluacion.
- El aumento de datos se informo con datos de evaluacion, de modo que los resultados internos no son una estimacion independiente de generalizacion.
- Las referencias de evaluacion externa tienen limitacion de anotador unico.
- Las traducciones entre EN/ES/GL son observaciones correlacionadas; las diferencias reportadas no aislan el efecto causal del entrenamiento sintetico, la cobertura de vocabulario ni el tamano del modelo.
- La supervision compartida no garantiza una ventaja de precision frente a modelos separados, segun el propio autor.
- La clasificacion no establece la seguridad de la respuesta posterior; es una capa de senalizacion, no una garantia.
- Riesgo de alucinacion: no aplica en el sentido generativo, pero si existe riesgo de falsos negativos y falsos positivos en las etiquetas, especialmente en textos ambiguos o ironicoss.
- Sesgos conocidos: no documentados en la informacion disponible; la composicion del dataset y la anotacion de referencia condicionan el comportamiento en dominios poco representados.
- Restricciones de licencia: MIT permite uso comercial, pero conviene conservar el aviso de copyright y verificar la licencia del modelo base y de los datos de entrenamiento.
- En produccion es imprescindible usar la implementacion MicroBertMTL empaquetada; AutoModelForSequenceClassification no es compatible y puede producir resultados incorrectos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/balidea-ai-lab/GuardBertMTL
- Variante Medium: https://huggingface.co/balidea-ai-lab/Medium-GuardBertMTL
- Variante Micro: https://huggingface.co/balidea-ai-lab/Micro-GuardBertMTL
- Dataset de entrenamiento: https://huggingface.co/datasets/balidea-ai-lab/SafeguardMTL
- Dataset de evaluacion externa: https://huggingface.co/datasets/balidea-ai-lab/SafeguardMTL-External
- Modelo base: https://huggingface.co/google-bert/bert-base-multilingual-cased
