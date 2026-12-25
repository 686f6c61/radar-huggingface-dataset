# Abiray/DeepSeek-V4.1-Flash-1214-Uncensored-GSQ-RCO-GGUF

## Resumen
DeepSeek-V4.1-Flash-1214-Uncensored-GSQ-RCO-GGUF es una cuantizacion GGUF en formato `IQ1_M` (1,75 bits por peso) de un modelo MoE de gran escala de la familia DeepSeek-V4.1-Flash-1214, publicada por el usuario Abiray sobre cuantizaciones ya existentes de ISTA-DASLab y OpenUncensored. El modelo base emplea arquitectura Mixture-of-Experts con 384 expertos enrutados (6 activos por token) y una ventana de contexto declarada de 1 millon de tokens. El build concreto ocupa 121,68 GB repartidos en cinco shards y aplica una eliminacion quirurgica de la subespacio de rechazo (abliteration de rango 2) solo sobre las capas de salida densas, manteniendo intactos los expertos enrutados.

La relevancia de esta ficha es doble. Por un lado, documenta una tecnica de abliteration "weight-baked" que evita LoRA en tiempo de inferencia y preserva las calibraciones de cuantizacion de los expertos. Por otro, muestra un patron de despliegue llamado "shared Engram": un fichero auxiliar de 110,60 GB mapeado en disco SSD mediante `--ple` en llama.cpp, que permite ejecutar el modelo en una maquina de 128 GB de RAM con una GPU de 12 GB o mas, en lugar de requerir VRAM equivalente al modelo completo. Todo el conjunto se distribuye con licencia MIT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (DeepSeek-V4.1-Flash-1214), 384 expertos enrutados con 6 activos por token; backbone con residual stream denso |
| Parametros totales | 551.880.794.224 (~552B) segun metadatos del Hub; 763.2B reportados por la model card (dato conflictivo) |
| Parametros activos | No disponible (la model card no indica cuantos parametros activos por token) |
| Longitud de contexto | 1 millon de tokens (1M) |
| Tipos de cuantizacion | `IQ1_M` (~1.75 bpw) en el backbone; fichero Engram compartido en `IQ4_NL`; `mmproj` de vision en BF16; capas abliteradas reescaladas de `Q5_K` a `Q8_0` |
| Idiomas soportados | No disponibles en la informacion proporcionada |
| Licencia | MIT |
| Formato de pesos | GGUF (5 shards de backbone, 1 fichero Engram y 1 `mmproj` de vision) |

Metadatos adicionales del Hub: tamano del repositorio 122,6 GB, pipeline `image-text-to-text`, creado el 2026-12-24, descargas y likes en cero en el momento de la consulta. Modelos base declarados: `ISTA-DASLab/DeepSeek-V4.1-Flash-1214-GSQ-RCO-GGUF` y `OpenUncensored/DeepSeek-V4.1-Flash-1214-Uncensored`.

## Arquitectura y entrenamiento
El modelo base es un transformer de arquitectura Mixture-of-Experts de la familia DeepSeek-V4.1-Flash-1214. Segun la model card, dispone de 384 expertos enrutados con 6 expertos activos por token, y una capa especifica denominada Engram que actua como tabla compartida de pesos (equivalente a una embedding/contextualizacion persistente) que se carga por separado con el parametro `--ple` de llama.cpp. Esta separacion es la que permite mantener el backbone en 121,68 GB y la tabla Engram en 110,60 GB mapeados en disco. El modelo tambien incorpora un proyector multimodal (`mmproj` en BF16) que habilita entrada de imagenes.

En cuanto al proceso de alineacion, la model card del build cuantizado no aporta informacion sobre datos de entrenamiento (tokens, composicion del dataset, RLHF o DPO del modelo original). Si que describe en detalle la intervencion post-entrenamiento realizada para esta publicacion: se ha aplicado la subespacio de rechazo de rango 2 proporcionada por OpenUncensored sobre 62 tensores de tipo "residual-stream writer" densos, reescribiendo esos tensores en FP64 y reescalando su cuantizacion de `Q5_K` a `Q8_0` para evitar el efecto de "snapback" tras cuantizar. Los 980 tensores restantes (incluidos 120 de 120 expertos enrutados calibrados por GSQ) se declaran identicos bit a bit (`BLAKE2b`) al modelo `IQ1_M` original de ISTA-DASLab. La model card reporta una divergencia KLD media de 0.00669 nats frente al modelo base.

## Capacidades
- Generacion de texto y conversacion multi-turno, con modo conversacional nativo (tag `conversational`).
- Razonamiento extenso mediante un modo "thinking" activable o desactivable (`--reasoning on/off`) y un parametro de esfuerzo de razonamiento entre 1 y 100 (`low`=50, `high`=75 por defecto, `max`=100).
- Entrada multimodal de imagenes y texto (`pipeline_tag: image-text-to-text`), gracias al proyector BF16 incluido en el repo.
- Ventana de contexto de hasta 1 millon de tokens, apta para documentos muy largos o sesiones agenticas prolongadas.
- Decodificacion especulativa opcional mediante DSpark, con aceleracion reportada de 1,17x a 1,51x.
- Compatible con servidor OpenAI (`llama-server`) con plantilla Jinja y con la API de endpoints de Hugging Face (`endpoints_compatible`).
- Razonamiento multi-paso y uso en flujos agenticos (soportado por el modo thinking y el backend llama.cpp, aunque la model card no documenta de forma explicita tool calling ni function calling).
- Soporte de recuperacion de contexto entre turnos de razonamiento, con opcion `--no-reasoning-preserve` para eliminar el mantenimiento por defecto del razonamiento previo.

## Casos de uso
- Atencion al cliente de alta complejidad: con 1M de tokens de contexto, el modelo puede ingerir historiales completos de clientes, contratos y documentacion interna sin truncar, manteniendo coherencia en conversaciones largas. La ausencia de rechazos forzados reduce fricciones en dominios sensibles como reclamaciones legales o financieras.
- Analisis de documentos extensos con imagenes: el pipeline es `image-text-to-text`, por lo que puede combinar OCR visual con analisis textual sobre escaneos, informes o diapositivas en un mismo turno.
- Asistentes de investigacion con razonamiento controlado: el parametro de esfuerzo (`1-100`) permite graduar el coste computacional segun la tarea, usando `--reasoning off` para respuestas rapidas y `--reasoning-effort max` para problemas complejos de matematica o logica.
- Despliegue en estaciones de trabajo de 128 GB: al usar `--ple` con la tabla Engram mapeada en SSD y `-ngl 99`, el modelo se ejecuta con una GPU de 12 GB o mas, lo que lo hace viable en hardware prosumer de alta gama y no solo en clusters.
- Generacion asistida en entornos sin filtros editoriales: el build abliterado esta pensado para escritura creativa, guiones, redaccion tecnica y escenarios donde las politicas de rechazo del modelo original suponen un obstaculo.
- Evaluacion e investigacion sobre abliteration: al mantener intactos los 120 expertos GSQ y publicar KLD medianas, sirve como referencia reproducible para estudiar el impacto de ediciones quirurgicas sobre modelos MoE cuantizados.
- Orquestacion agentica local: con `llama-server` en modo OpenAI-compatible y decodificacion especulativa DSpark, puede actuar como cerebro de agentes locales en pipelines que requieran razonamiento largo y multiples pasos.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible. La model card unicamente aporta dos metricas internas del proceso de cuantizacion y abliteration:

| Metrica | Valor | Contexto |
|---|---|---|
| KLD media frente al modelo base | 0.00669 nats | Verificacion empirica del build `IQ1_M` abliterado |
| Recuperacion de tareas respecto al base | 100.2% | Recuperacion del backbone GSQ-RCO (`IQ1_M`) |
| Aceleracion por decodificacion especulativa DSpark | 1.17x - 1.51x | Reportado por la model card |
| Tensores identicos bit a bit al base `IQ1_M` | 980 de 980 (excluyendo los 62 abliterados) | Incluye 120/120 expertos GSQ |
| Tensores abliterados | 62 (residual-stream writers densos) | Reescritos en FP64 y reescalados a `Q8_0` |

## Requisitos de hardware
- VRAM/RAM: el conjunto completo ocupa unos 232 GB sumando backbone (121,68 GB) y Engram (110,60 GB). La model card indica que encaja en 128 GB de RAM + 12 GB de GPU manteniendo la tabla Engram mapeada en SSD (`--ple`), o en un sistema con memoria unificada de capacidad equivalente.
- GPU recomendadas: la model card no prescribe GPU concretas; sugiere 12 GB o mas de VRAM con `-ngl 99`. En la practica, el offload total a GPU requeriria aceleradores con 128 GB o mas de memoria (H100 80 GB en pares, B200, GH200 o similares) o bien ejecucion hibrida con la tabla Engram en disco.
- Cabe en GPU consumer: si se usa el esquema `--ple` con Engram en SSD, la parte pesada en GPU puede limitarse a unas pocas capas, siendo viable en RTX 3090, RTX 4090 o RTX 5090 con 12-24 GB. No cabe integro en ninguna GPU consumer.
- Opciones de despliegue: `llama.cpp` (CLI con `llama-cli` y servidor con `llama-server`), con soporte nativo de `deepseek41` y `--ple` verificado en el commit `d5805a3` / build `b13176+`. No se documenta soporte para vLLM, TGI ni Ollama con esta cuantizacion `IQ1_M`.
- Latencia y throughput: no disponibles de forma directa; la unica referencia es la aceleracion de 1,17x-1,51x con decodificacion especulativa DSpark frente a la decodificacion no especulativa. El mapeo en SSD de la tabla Engram anade latencia dependiente del dispositivo de almacenamiento.
- Ajustes recomendados: `temperature = 1.0`, `top_p = 1.0`, `--jinja`, `-ngl 99`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion principal | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|---|
| Este modelo (`Abiray/DeepSeek-V4.1-Flash-1214-Uncensored-GSQ-RCO-GGUF`) | 552B en metadatos / 763.2B en model card | 1M | GGUF `IQ1_M` + Engram `IQ4_NL` | MIT | Hugging Face, 0 descargas y 0 likes | Build abliterado con 62 tensores editados |
| `ISTA-DASLab/DeepSeek-V4.1-Flash-1214-GSQ-RCO-GGUF` | Los mismos que el base | 1M | GGUF `IQ1_M` | No disponible en la informacion | Hugging Face | Modelo base oficial sin abliteration |
| `OpenUncensored/DeepSeek-V4.1-Flash-1214-Uncensored` | Los mismos que el base | 1M | No disponible en la informacion | No disponible en la informacion | Hugging Face | Origen del subespacio de rechazo de rango 2 |
| `deepseek-ai/DeepSeek-V4.1-Flash-1214` (modelo original) | 763.2B segun la model card | 1M | No disponible en la informacion (pesos originales) | MIT (segun badge) | Hugging Face | Modelo sin cuantizar ni modificar |

No se dispone en la informacion proporcionada de otros modelos comparables en la misma franja de tamano y categoria, por lo que la comparativa se limita a la cadena de derivacion del propio modelo.

## Limitaciones y advertencias
- La model card no documenta composicion del dataset de entrenamiento ni politicas de alineacion del modelo base, por lo que no se puede caracterizar el sesgo original.
- La cuantizacion `IQ1_M` (1,75 bpw) es agresiva; aunque la model card reporta 100.2% de recuperacion y KLD de 0.00669 nats, la practica habitual con cuantizaciones sub-2 bits es esperar degradaciones en tareas de codigo y matematicas no verificadas aqui.
- La abliteration elimina la subespacio de rechazo del modelo original: es esperable que aumente la probabilidad de contenido sensible, y no se documenta ninguna mitigacion de seguridad posterior.
- Existe una discrepancia en el numero de parametros totales (551.9B en metadatos del Hub frente a 763.2B en la model card); conviene considerar este dato como no fiable hasta verificarlo contra el modelo base.
- No se dispone de informacion sobre benchmarking independiente ni sobre evaluacion de alucinacion.
- Requiere un `llama.cpp` con soporte especifico para `deepseek41` y `--ple`, en una version concreta (commit `d5805a3` o build `b13176+`); versiones anteriores o forks populares pueden no cargar el modelo.
- El despliegue practico asume 128 GB de RAM y SSD rapido para el mapeo de la tabla Engram; sin esto, la latencia puede degradarse de forma severa.
- La licencia declarada es MIT, pero el modelo base aguas arriba debe verificarse antes de produccion por si impone condiciones adicionales.
- La model card solo garantiza que 980 tensores (excluidos los 62 editados) son identicos bit a bit al base `IQ1_M`; cualquier otra diferencia de inferencia puede deberse a cambios de precision en los tensores editados (`Q5_K` a `Q8_0`) y no a un fallo de la abliteration.
- El modelo no documenta soporte explicito de tool calling o function calling; si se requiere en produccion, debe validarse el comportamiento real con la plantilla Jinja y el servidor OpenAI-compatible.

## Enlaces
- Repositorio Hugging Face: https://huggingface.co/Abiray/DeepSeek-V4.1-Flash-1214-Uncensored-GSQ-RCO-GGUF
- Modelo base GSQ-RCO: https://huggingface.co/ISTA-DASLab/DeepSeek-V4.1-Flash-1214-GSQ-RCO-GGUF
- Fichero Engram compartido: https://huggingface.co/ISTA-DASLab/DeepSeek-V4.1-Flash-1214-GSQ-RCO-GGUF/blob/main/DeepSeek-V4.1-Flash-1214-Engram-IQ4_NL.gguf
- Origen de la abliteration: https://huggingface.co/OpenUncensored/DeepSeek-V4.1-Flash-1214-Uncensored
- Modelo original DeepSeek: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
- Referencias arXiv citadas en los tags: arxiv:2604.18556 y arxiv:2605.00649 (no se incluyen URLs resueltas en la informacion disponible)
