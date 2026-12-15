# ajensenwaud/Ling-3.2-flash-TFQ6-2.61bpw

## Resumen

Ling-3.2-flash-TFQ6-2.61bpw es una cuantizacion del modelo inclusionAI/Ling-3.2-flash realizada por el usuario ajensenwaud mediante el formato TFQ6 de TensorFold. Se trata de un modelo de mezcla de expertos (MoE) multimodal de tipo image-text-to-text, orientado a servir en dos NVIDIA DGX Spark (GB10) con paralelismo de tensores, con un presupuesto de 2,61 bits por peso sobre los 572,6B parametros del modelo original.

El checkpoint empaqueta 187 GB en total: los expertos enrutados a 2,53 bits por peso de media (colocados mediante una traza de enrutamiento), mientras que la atencion, los expertos compartidos y la cabeza conservan mas bits. Incluye ademas una capa MTP (capa 72) afinada sobre las propias salidas del paquete para decodificacion especulativa, y el tower de vision con su proyeccion en bf16 para entrada de imagen y video.

Su relevancia radica en que permite ejecutar un MoE de 572,6B parametros con ventana de 1M tokens en hardware de escritorio de NVIDIA (DGX Spark), algo inviable con el modelo en precision completa o FP8. La licencia es MIT, igual que el modelo original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE multimodal (bailing_moe_v3_vl), transformer con capa MTP para drafting |
| Parametros totales | 572,6B (según model card); metadatos del Hub: 1.266.610.736 pesos en safetensors |
| Parametros activos | no disponible |
| Longitud de contexto | 1M tokens (medido en la model card) |
| Tipos de cuantizacion | TFQ6 a 2,61 bits por peso (expertos enrutados a 2,53 bits); vision tower y proyeccion en bf16 |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (custom_code, requiere TensorFold) |

## Arquitectura y entrenamiento

El modelo base es Ling-3.2-flash de inclusionAI, un MoE multimodal con arquitectura `bailing_moe_v3_vl` que procesa texto e imagen (pipeline image-text-to-text). Esta version es una cuantizacion post-entrenamiento: los expertos enrutados se cuantizan a 2,53 bits por peso de media usando una traza de enrutamiento para decidir la asignacion de bits, mientras que atencion, expertos compartidos y cabeza mantienen mayor precision. El vision tower y su proyeccion se conservan en bf16.

Como innovacion destacable, el paquete incluye una capa MTP (layer 72) afinada sobre las salidas del propio checkpoint cuantizado para decodificacion especulativa: según la model card, el primer draft se acepta el 78% de las veces y el segundo el 62% en texto held-out. No se dispone de datos sobre el numero de tokens de entrenamiento, composicion del dataset ni si hubo RLHF o DPO en el modelo original.

## Capacidades

- Generacion de texto conversacional multi-turno con ventana de hasta 1M tokens.
- Entrada multimodal de imagen y video (vision tower en bf16).
- Razonamiento con modo thinking (evaluado en GSM8K con thinking activado).
- Decodificacion especulativa mediante capa MTP integrada.
- Recuperacion de informacion en contextos muy largos (la model card reporta localizacion de un hecho plantado en una conversacion de 900K tokens).
- Soporte de tool calling y agentes: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible.

## Casos de uso

- Analisis de documentos extensos: con 1M tokens de contexto, el modelo puede ingerir contratos, informes o bases de codigo completas y responder preguntas sobre ellos; la model card demuestra recuperacion de hechos en conversaciones de 900K tokens.
- Asistente multimodal en local: al incluir vision tower en bf16, permite describir imagenes y video en un despliegue on-premise sobre dos DGX Spark, sin depender de APIs externas.
- Razonamiento matematico asistido: el 97,0% en GSM8K (500 preguntas, thinking on) lo hace adecuado para tutoria o resolucion de problemas paso a paso en entornos educativos.
- Generacion y revision de codigo en contextos grandes: la baja divergencia KL frente a FP8 en codigo (0,065) indica que la cuantizacion preserva calidad en dominios de programacion, util para asistencia sobre repositorios enteros.
- Servicio de chatbot de larga duracion: conversaciones multi-turno con memoria de contexto muy extendida (hasta 128K o 1M segun la receta de despliegue), con throughput de 33-35 tok/s con drafts a 128K.
- Investigacion en cuantizacion extrema: el checkpoint sirve como referencia reproducible de TFQ6 a 2,61 bpw con metricas KL publicadas frente a FP8, util para estudiar el compromiso calidad-compresion en MoE.
- Despliegue air-gapped: licencia MIT y pesos locales permiten uso en entornos sin conexion con requisitos de soberania de datos.

## Benchmarks y rendimiento

| Metrica | Resultado | Contexto |
|---|---|---|
| GSM8K (500 preguntas, thinking on) | 97,0% | Medido en dos DGX Spark |
| KL vs FP8 en Wikipedia | 0,161 | Divergencia de la cuantizacion |
| KL vs FP8 en codigo | 0,065 | Divergencia de la cuantizacion |
| Aceptacion primer draft (MTP) | 78% | Texto held-out |
| Aceptacion segundo draft (MTP) | 62% | Texto held-out |
| Throughput, prompts cortos | 43 tok/s con drafts; 26 tok/s sin drafts | Dos DGX Spark, 1M window |
| Throughput a 128K | 33-35 tok/s con drafts | Dos DGX Spark |
| Decodificacion a 900K tokens | 16 tok/s | Ventana de 1M |

## Requisitos de hardware

- VRAM estimada: el paquete ocupa 187 GB en disco; se sirve en dos NVIDIA DGX Spark (GB10) con paralelismo de tensores, es decir, aproximadamente la mitad de la memoria por nodo.
- GPU recomendadas: dos NVIDIA DGX Spark (GB10), configuracion para la que fue dimensionado el checkpoint.
- GPU consumer: no cabe en GPUs consumer convencionales (RTX 4090, etc.) por el tamano del paquete; el objetivo declarado es DGX Spark.
- Opciones de despliegue: exclusivamente TensorFold con los parches de Ling-3.2-flash; la model card indica explicitamente que no carga en transformers ni en vLLM. Se usa la receta LingSpark 3.2 (Docker, `start.sh` / `stop.sh`, configuraciones 1M x 1 o 8 x 128K).
- Latencia y throughput: 43 tok/s con drafts y 26 tok/s sin drafts en prompts cortos; 33-35 tok/s con drafts a 128K; 16 tok/s decodificando a 900K tokens.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Despliegue |
|---|---|---|---|---|---|
| Ling-3.2-flash-TFQ6-2.61bpw | 572,6B (MoE) | 1M | 2,61 bpw (TFQ6) | MIT | TensorFold, 2x DGX Spark |
| inclusionAI/Ling-3.2-flash (FP8) | 572,6B (MoE) | no disponible | FP8 | MIT | no disponible |
| inclusionAI/Ling-3.2-flash (original) | 572,6B (MoE) | no disponible | bf16/fp16 | MIT | no disponible |

La comparativa se limita al modelo base y su release FP8, referenciados en la model card; no se dispone de datos de rendimiento de alternativas de otros desarrolladores en la informacion proporcionada.

## Limitaciones y advertencias

- No carga en transformers ni en vLLM: requiere TensorFold con parches especificos de Ling-3.2-flash, lo que limita la portabilidad y el ecosistema de herramientas disponibles.
- Cuantizacion agresiva (2,61 bpw): la divergencia KL frente a FP8 es de 0,161 en Wikipedia y 0,065 en codigo; puede haber degradacion en tareas sensibles a precision no cubiertas por esas metricas.
- Hardware muy especifico: dimensionado para dos DGX Spark (GB10); no hay datos de despliegue en otras configuraciones.
- Idiomas soportados no disponibles: no se puede asumir cobertura multilingue sin verificacion.
- Sesgos conocidos: no disponible en la informacion proporcionada.
- Riesgo de alucinacion: no cuantificado en la model card; como todo LLM, requiere validacion en produccion.
- Soporte de tool calling y agentes no documentado; verificar antes de integrar en pipelines agenticos.
- El checkpoint tiene 0 descargas y 0 likes en el Hub en el momento de la consulta: es un artefacto reciente y poco validado por la comunidad.
- El paquete depende de la receta externa LingSpark 3.2 para el servicio; su mantenimiento y compatibilidad no estan garantizados por el autor del modelo base.

## Enlaces

- Hugging Face: https://huggingface.co/ajensenwaud/Ling-3.2-flash-TFQ6-2.61bpw
- Modelo base: https://huggingface.co/inclusionAI/Ling-3.2-flash
- TensorFold (repositorio): https://github.com/ashhart/TensorFold
