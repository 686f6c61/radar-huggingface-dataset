# ColtColdbain/DeepSeek-V4.1-Flash-1214-Uncensored-GSQ-RCO-GGUF

## Resumen

DeepSeek-V4.1-Flash-1214 Uncensored GSQ-RCO es una reconstrucción GGUF del modelo DeepSeek-V4.1-Flash-1214 en su variante GSQ-RCO cuantizada a IQ1_M (1,75 bits por peso), publicada por el usuario ColtColdbain sobre el trabajo previo de ISTA-DASLab y OpenUncensored. Se trata de una arquitectura de mezcla de expertos (MoE) de 763,2B parámetros totales con 384 expertos enrutados y 6 activos por token, cuya huella de pesos en este formato es de 121,68 GB repartidos en cinco fragmentos shard.

El modelo aplica una abliteración quirúrgica de rango 2 (subespacio ortogonal de rechazo) sobre únicamente 62 tensores que escriben en el flujo residual, manteniendo sin tocar el resto del backbone, incluidos los 120 expertos enrutados calibrados con GSQ. Incorpora además soporte nativo de visión mediante un proyector `mmproj` en BF16, ventana de contexto de 1M de tokens, modo de razonamiento configurable y soporte de decodificación especulativa DSpark.

Su relevancia radica en que ejemplifica una tendencia concreta: destilaciones cuantizadas agresivamente (1,75 bpw) de modelos frontera de cientos de miles de millones de parámetros que caben en una máquina de 128 GB de RAM con GPU de 12 GB, a cambio de una pérdida de fidelidad controlada y de la eliminación quirúrgica de los mecanismos de rechazo del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DeepSeek-V4.1-Flash-1214, transformer MoE con tabla Engram compartida |
| Parametros totales | 763,2 mil millones (551.880.794.224 segun metadatos del Hub) |
| Parametros activos | 6 de 384 expertos enrutados por token (cifra exacta no disponible) |
| Longitud de contexto | 1.000.000 de tokens |
| Tipos de cuantizacion | IQ1_M (1,75 bpw), Engram IQ4_NL, tensores ablacionados ascendidos a Q8_0, proyector de vision BF16 |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (5 shards, 121,68 GB) + `mmproj` BF16 (0,97 GB) + fichero Engram IQ4_NL (110,60 GB) |

## Arquitectura y entrenamiento

El modelo base es DeepSeek-V4.1-Flash-1214, una variante MoE de gran escala con 763,2B parámetros totales y 384 expertos enrutados de los cuales se activan 6 por token. La cuantizacion aplicada por ISTA-DASLab, denominada GSQ-RCO, produce un backbone en IQ1_M de 1,75 bpw con una recuperacion de tareas del 100,2% respecto al modelo sin cuantizar, segun los datos de la model card. Adicionalmente, el modelo depende de una tabla compartida Engram (soporte `--ple` en llama.cpp) servida en cuantizacion IQ4_NL y de 110,60 GB, que se mapea en memoria desde SSD.

Sobre esa base, el autor aplica una abliteración de rango 2 ortogonal procedente de OpenUncensored, editable sin LoRA y horneada directamente en los pesos. Solo se editan 62 tensores que escriben en el flujo residual denso; estos se procesan en FP64 y se ascienden de Q5_K a Q8_0 para evitar el fenómeno de retroceso de cuantizacion (snapback). Los 980 tensores restantes, incluidos los 120 expertos enrutados calibrados con GSQ, permanecen bit a bit idénticos al IQ1_M original de ISTA-DASLab, verificado con hashes BLAKE2b. La divergencia media medida es de 0,00669 nats de KLD.

El modelo soporta modo de razonamiento configurable con esfuerzo entre 1 y 100 (niveles low/high/max) y decodificación especulativa DSpark, que segun la model card acelera la inferencia entre 1,17 y 1,51 veces.

## Capacidades

- Generacion de texto conversacional con ventana de contexto de 1M de tokens.
- Razonamiento en modo thinking con esfuerzo ajustable (1-100) y opcion de desactivarlo para respuestas instantaneas.
- Procesamiento de imagenes: pipeline `image-text-to-text` con proyector visual BF16 incluido.
- Salida de rechazo eliminada mediante abliteración de rango 2 sobre 62 tensores residuales.
- Ejecucion nativa en llama.cpp con soporte `--ple` para la tabla Engram compartida.
- Servidor compatible con API OpenAI (`llama-server`) con `--jinja`.
- Decodificacion especulativa DSpark para acelerar la generacion.
- Tool calling y razonamiento multi-paso: no confirmado de forma explicita en la informacion disponible; el modelo base es conversational y compatible con endpoints, pero no se documenta su funcionamiento con herramientas.

## Casos de uso

- Inferencia local de gran escala en una sola maquina: el paquete completo (backbone de 121,68 GB + Engram de 110,60 GB en SSD + proyector de 0,97 GB) se ejecuta en un equipo con 128 GB de RAM y una GPU de 12 GB o memoria unificada, permitiendo tener un modelo de 763B en local sin cluster.
- Analisis de documentos y codigo de contexto extremo: la ventana de 1M de tokens permite procesar repositorios completos, expedientes o libros enters de una sola pasada, con recuperacion de datos mediante la tabla Engram.
- Atencion al cliente multi-turno con razonamiento desactivable: el flag `--reasoning off` reduce latencia para conversaciones rutinarias, y el modo thinking sirve para consultas complejas sobre el mismo hilo.
- Asistente multimodal para extraccion de informacion de capturas e imagenes: el proyector BF16 permite combinar imagen y texto en un flujo `image-text-to-text`.
- Generacion de codigo asistida en pipelines de desarrollo: el modelo se sirve mediante `llama-server` en un endpoint compatible con OpenAI y puede integrarse como backend en editores o agentes.
- Investigacion sobre alineacion y seguridad: la variante abliterada es util para estudiar los efectos de eliminar el subespacio de rechazo (KLD medido de 0,00669 nats) y comparar comportamiento frente al modelo base sin editar.
- Prototipado de razonamiento especulativo: el soporte DSpark permite medir el impacto en throughput de distintos niveles de esfuerzo de razonamiento (low/high/max) en un modelo de este tamano.
- Evaluacion de cuantizaciones extremas: sirve como caso de estudio para validar la perdida de calidad de IQ1_M con recuperacion declarada del 100,2% frente al modelo sin cuantizar.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card unicamente reporta metricas internas de verificacion:

| Metrica | Valor |
|---|---|
| KLD media frente al modelo sin editar | 0,00669 nats |
| Recuperacion de tarea del backbone IQ1_M | 100,2% respecto al base |
| Aceleracion por decodificacion especulativa DSpark | 1,17x a 1,51x |
| Tensores modificados | 62 de 1042 |
| Tensores identicos al original (BLAKE2b) | 980 de 1042 |

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo esta disenado para 128 GB de RAM del sistema + 12 GB de GPU (o memoria unificada equivalente). El backbone IQ1_M ocupa 121,68 GB en disco, el Engram 110,60 GB (mapeado desde SSD) y el proyector de vision 0,97 GB.
- GPU recomendadas: no hay recomendaciones formales en la informacion, pero la configuracion de referencia exige al menos 12 GB de VRAM para descargar parte de las capas (`-ngl 99`) y soporta backends de llama.cpp en NVIDIA, AMD o Apple Silicon por memoria unificada.
- No cabe en GPU consumer de un solo dispositivo: la huella de pesos supera cualquier VRAM de consumo; requiere offload a RAM o memoria unificada.
- Opciones de despliegue: llama.cpp (CLI y servidor `llama-server`), requiere una version con soporte `deepseek41` y `--ple` (verificado en commit `d5805a3` / build `b13176+`). No se documenta compatibilidad con vLLM, TGI ni Ollama en la informacion disponible.
- Latencia y throughput: la model card menciona una aceleracion del 1,17x-1,51x con decodificacion especulativa DSpark, pero no reporta latencias absolutas ni tokens por segundo.

## Comparativa con modelos similares

No se dispone de datos de rendimiento de este modelo ni del modelo base que permitan una comparativa cuantitativa con alternativas. Las diferencias estructurales con la version base son:

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DeepSeek-V4.1-Flash-1214 Uncensored GSQ-RCO (este) | 763,2B | 1M | IQ1_M (1,75 bpw) + Engram IQ4_NL | MIT | GGUF en Hugging Face |
| ISTA-DASLab/DeepSeek-V4.1-Flash-1214-GSQ-RCO-GGUF | 763,2B | 1M | IQ1_M | MIT | GGUF en Hugging Face |
| OpenUncensored/DeepSeek-V4.1-Flash-1214-Uncensored | 763,2B | 1M | no disponible | MIT | no disponible |
| deepseek-ai/DeepSeek-V4.1-Flash-1214 | 763,2B | 1M | pesos completos | MIT | Hugging Face |

## Limitaciones y advertencias

- La abliteracion elimina el subespacio de rechazo del modelo base; el comportamiento ante peticiones daninas o sensibles cambiara y no hay garantias de seguridad ni revision de contenido en esta variante.
- La cuantizacion IQ1_M con 1,75 bpw es extremadamente agresiva; aunque la model card declara una recuperacion del 100,2% en tareas internas, la fidelidad en usos fuera de la distribucion de evaluacion no esta demostrada.
- Requiere descargar por separado la tabla Engram de ISTA-DASLab (110,60 GB) y el proyector de vision BF16; el paquete completo supera los 230 GB en disco.
- La version de llama.cpp debe incluir soporte `deepseek41` y `--ple`; sin ella, el modelo no carga correctamente. La referencia en la model card indica builds >= `b13176` o commit `d5805a3`.
- Los enlaces de la model card apuntan a un repositorio `Abiray/DeepSeek-V4.1-Flash-1214-Uncensored-GSQ-RCO-IQ1_M-GGUF`, distinto del repositorio de ColtColdbain donde reside esta ficha; conviene verificar la procedencia antes de descargar.
- La model card contiene una advertencia de que las etiquetas de razonamiento y el comportamiento multi-turno pueden requerir ajustes de flags (`--no-reasoning-preserve`), lo que sugiere posibles diferencias frente al modelo base en conversaciones largas.
- No hay informacion sobre los idiomas soportados ni sobre sesgos conocidos; al tratarse de una edicion no supervisada de un modelo propietario, los sesgos del modelo original se conservan y no han sido mitigados.
- Con licencia MIT no hay restricciones de uso comercial declaradas, pero el autor de la abliteracion no documenta evaluaciones de seguridad ni responsabilidad sobre el uso resultante.
- El modelo no tiene descargas ni validaciones de la comunidad en el momento de la redaccion de esta ficha (0 descargas, 0 likes).

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/ColtColdbain/DeepSeek-V4.1-Flash-1214-Uncensored-GSQ-RCO-GGUF
- Modelo base cuantizado (ISTA-DASLab): https://huggingface.co/ISTA-DASLab/DeepSeek-V4.1-Flash-1214-GSQ-RCO-GGUF
- Modelo abliterado de origen (OpenUncensored): https://huggingface.co/OpenUncensored/DeepSeek-V4.1-Flash-1214-Uncensored
- Modelo original de DeepSeek: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
- Referencias arXiv citadas en las etiquetas: arxiv:2604.18556 y arxiv:2605.00649
