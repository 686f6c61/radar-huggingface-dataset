# jcallahanp/spec-distill-qwen3-8b-merged-v2

## Resumen

spec-distill-qwen3-8b-merged-v2 es un ajuste fino del modelo base Qwen/Qwen3-8B, desarrollado por el usuario jcallahanp, especializado en la extraccion de requisitos estructurados a partir de transcripciones de llamadas de ventas (sales discovery calls). El modelo lee una transcripcion y devuelve un registro de requisitos en formato JSON, donde cada requisito queda respaldado por una cita textual, un hablante y una marca temporal. El modelo se distribuye con licencia Apache 2.0 y pesos en safetensors fusionados a partir de un adaptador LoRA.

La relevancia del modelo reside en su relacion coste-rendimiento: segun la model card, alcanza un F1 de requisitos de 0.80 sobre un conjunto de 50 llamadas de test bloqueadas, frente a 0.89 de Claude Fable 5.2 y 0.86 de Claude Sonnet 5.5, pero a un coste estimado de 3,80 dolares por 1.000 llamadas frente a 410 y 146 dolares respectivamente. El modelo base sin entrenar cae a 0.59 de F1 y solo produce JSON valido en el 56% de los casos.

Con 8.190.735.360 parametros (8B), el modelo esta pensado para despliegue en una sola GPU A100 con vLLM. El entrenamiento se realizo sobre datos sinteticos generados por DeepSeek V4.1 Flash, sin texto escrito por Claude, y el modelo esta orientado exclusivamente al ingles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3) con adaptador LoRA fusionado |
| Parametros totales | 8.190.735.360 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 32.768 tokens (configurado en el ejemplo de vLLM con `--max-model-len 32768`) |
| Tipos de cuantizacion | no disponible (solo se distribuyen pesos safetensors en bf16) |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de Qwen3-8B, un transformer decoder-only denso de 8B parametros. Sobre el se aplico un ajuste fino con LoRA de rango 32 y alpha 64 sobre todas las proyecciones de atencion y MLP, durante 3 epocas con learning rate 1e-4 (cosine), perdida solo sobre la completion, precision bf16 y ejecucion en una unica A100 mediante Hugging Face Jobs. Los pesos del adaptador se fusionaron con el modelo base para producir el repositorio final.

El conjunto de entrenamiento consta de 410 llamadas ficticias, con transcripciones y etiquetas generadas por DeepSeek V4.1 Flash, cuyos terminos permiten entrenar con sus salidas. Cada etiqueta paso las comprobaciones deterministas de call-to-spec. No se uso texto escrito por Claude en el entrenamiento. El prompt de sistema es el fichero `extract.md` de call-to-spec, seguido de una instruccion de devolver un unico objeto JSON que valide contra un JSON Schema. La decodificacion recomendada es greedy (temperatura 0), con `enable_thinking=False` en la plantilla de chat de Qwen3 y hasta 12.000 tokens de salida.

## Capacidades

- Extraccion de requisitos estructurados: convierte una transcripcion de llamada de ventas en un registro JSON con requisitos, cada uno con cita textual, hablante y marca temporal.
- Generacion de JSON validable: produce salida que valida contra un JSON Schema en el 92% de los casos del test.
- Trazabilidad de citas: cada requisito queda respaldado por una cita verbatim, con una tasa de citas inventadas de 0.06 por llamada.
- Procesamiento de transcripciones largas: soporta entradas con formato `[HH:MM:SS] Speaker: text` y contexto de hasta 32.768 tokens.
- Decodificacion determinista: funciona en modo greedy sin thinking, adecuado para pipelines reproducibles.
- Multilingue: no disponible; entrenado y evaluado solo en ingles.

## Casos de uso

- Primera pasada de extraccion de requisitos en pipelines de ventas: el modelo procesa cada transcripcion y genera un borrador de requisitos JSON que despues pasa por las comprobaciones deterministas de call-to-spec, un reintento automatico y revision humana. Es adecuado por su bajo coste (3,80 dolares por 1.000 llamadas) y su F1 de 0.80.
- Generacion de actas estructuradas de reuniones comerciales: a partir de la transcripcion de una discovery call, produce un registro con requisitos citados y localizados temporalmente, util para CRM y seguimiento.
- Preprocesado masivo de transcripciones: al caber en una A100 y procesar unas 658 llamadas por hora en modo batched, sirve para procesar volumenes grandes antes de una revision selectiva por modelos mas caros.
- Enriquecimiento de bases de conocimiento de producto: los requisitos extraidos con citas permiten mapear necesidades de clientes a funcionalidades documentadas.
- Control de calidad de transcripciones: la deteccion de citas inventadas (0.06 por llamada) y la validacion JSON permiten marcar llamadas problematicas para revision.
- Automatizacion de propuestas tecnicas: los requisitos estructurados alimentan plantillas de propuesta o estimaciones de alcance con trazabilidad a la fuente.
- Evaluacion comparativa de coste: como alternativa barata a modelos frontera en tareas de extraccion acotada, con degradacion controlada de precision.

## Benchmarks y rendimiento

Resultados sobre las mismas 50 llamadas de test bloqueadas, primer intento de cada modelo, evaluados contra las etiquetas de Claude Fable 5.2:

| Modelo | F1 de requisitos | JSON valido | Citas inventadas por llamada | Dolares por 1.000 llamadas |
|---|---|---|---|---|
| Claude Fable 5.2 | 0.89 | 100% | 0.00 | 410 |
| Claude Sonnet 5.5 | 0.86 | 98% | 0.00 | 146 |
| spec-distill-qwen3-8b-merged-v2 | 0.80 | 92% | 0.06 | 3,80 |
| Qwen3 8B sin entrenar | 0.59 | 56% | 0.96 | 4,67 |

El coste asume llamadas en batch sobre una A100 a 2,50 dolares por hora (unas 658 llamadas por hora).

## Requisitos de hardware

- VRAM estimada para inferencia: en bf16, los 8.190.735.360 parametros ocupan aproximadamente 16,4 GB solo en pesos; con cache KV para contexto de 32.768 tokens la huella supera los 20 GB. No se han publicado cifras de cuantizacion.
- GPU recomendadas: A100 (usada en el entrenamiento y en la estimacion de coste); H100 para mayor throughput.
- GPU de consumo: no se han publicado pruebas en GPU de consumo; en bf16 probablemente no cabe en tarjetas de 16 GB y requeriria cuantizacion (no disponible en el repositorio).
- Opciones de despliegue: vLLM (ejemplo documentado con `vllm serve`, `--max-model-len 32768`, `--default-chat-template-kwargs '{"enable_thinking": false}'` y `--override-generation-config '{"temperature": 0}'`). Otros motores no estan documentados.
- Latencia y throughput: aproximadamente 658 llamadas por hora en una A100 en modo batched, segun la estimacion de coste de la model card.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | F1 de requisitos | JSON valido | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| spec-distill-qwen3-8b-merged-v2 | 8B | 32.768 | 0.80 | 92% | Apache 2.0 | Hugging Face |
| Qwen3 8B sin entrenar | 8B | no disponible | 0.59 | 56% | Apache 2.0 | Hugging Face |
| Claude Fable 5.2 | no disponible | no disponible | 0.89 | 100% | propietaria | API |
| Claude Sonnet 5.5 | no disponible | no disponible | 0.86 | 98% | propietaria | API |

La comparativa se limita a los modelos incluidos en la evaluacion del autor; no se dispone de datos frente a otros modelos abiertos de extraccion de requisitos.

## Limitaciones y advertencias

- Procesa una sola llamada a la vez; el modo de fusion (actualizar un registro a partir de una llamada de seguimiento) no esta entrenado.
- Entrenado y evaluado con llamadas sinteticas; las llamadas reales seran mas ruidosas y el rendimiento puede degradarse.
- Claude Sonnet y Fable son mas precisos; el autor recomienda usarlo como primera pasada detras de las comprobaciones de call-to-spec, su reintento unico y la revision humana.
- Las llamadas con muchos requisitos caen ocasionalmente en bucles de repeticion (2 de 50 llamadas de test).
- Todos los datos de entrenamiento y test son ficticios; no hay personas ni empresas reales.
- Riesgo de alucinacion de citas: 0.06 citas inventadas por llamada en el test, no cero.
- Solo ingles; no hay soporte multilingue documentado.
- Licencia Apache 2.0, que permite uso comercial, pero el modelo base Qwen3-8B tiene sus propios terminos que conviene revisar.
- Solo se distribuyen pesos safetensors fusionados; no hay versiones GGUF ni cuantizadas publicadas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/jcallahanp/spec-distill-qwen3-8b-merged-v2
- Repositorio de codigo, datos y resultados: https://github.com/jcallahanp/spec-distill
- Proyecto call-to-spec: https://github.com/jcallahanp/call-to-spec
- Adaptador LoRA: https://huggingface.co/jcallahanp/spec-distill-qwen3-8b-lora-v2
- Modelo base: https://huggingface.co/Qwen/Qwen3-8B
