# Avaterd/lumine2-1v1-halo

## Resumen

Lumine2 1v1 mid lane (Halo) es un modelo de vision-lenguaje derivado de LumineResearch/Lumine2 (Qwen3.5-9B VL) y ajustado mediante SFT con la herramienta Halo (whitehalo 1.3.0) para actuar como agente de juego en partidas 1v1 del carril central de League of Legends. Desarrollado por el usuario Avaterd, el modelo recibe una captura de pantalla de 1280x720 cada 200 ms y emite texto de accion: movimiento relativo del raton, botones del raton y teclas.

El modelo se presenta a la competicion White Circle Halo Competition (track ft-hf) y parte de un modelo intermedio (Avaterd/lumine2-1v1-runT-merged) entrenado con un trainer propio en dos fases LoRA. La etapa Halo aplica un nuevo adaptador LoRA (r 64, alpha 64) sobre todas las capas lineales del modelo de lenguaje, con la torre de vision y el merger congelados, optimizando unicamente la perdida sobre los turnos de accion.

Es relevante como ejemplo de post-entrenamiento de un VLM de ~9B para control de agentes en entornos visuales de alta frecuencia, con evaluacion determinista sobre sesiones retenidas y una licencia permisiva (Apache-2.0) que facilita su reutilizacion e inspeccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (Qwen3.5-9B VL) con torre de vision y merger; cabeza MTP adicional (`mtp.*`) no entrenada |
| Parametros totales | No disponible (el recuento de parametros no esta verificado; tamano del repo 20,1 GB) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos en safetensors; el autor no documenta cuantizaciones) |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (incluye `model-extra-lumine.safetensors` con la cabeza `mtp.*`) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de LumineResearch/Lumine2, un Qwen3.5-9B VL con torre de vision y merger, mas una cabeza de prediccion multi-token (`mtp.*`) que se copia sin cambios del modelo base y no se entrena en esta etapa. El entrenamiento se divide en dos fases: primero, Avaterd/lumine2-1v1-runT-merged se entrena con un trainer propio (no con Halo) durante 4.000 pasos sobre 4.282 filas de 16 pasos procedentes de 20 sesiones grabadas, seguido de 1.000 pasos que anaden pensamientos escritos breves; ambas fases fusionan LoRA. Despues, la etapa Halo 1.3.0 aplica VLM SFT con un nuevo LoRA (r 64, alpha 64) sobre todas las capas lineales del modelo de lenguaje, con torre de vision y merger congelados y perdida solo en los turnos de accion.

Hiperparametros de la etapa Halo: AdamW, learning rate constante 1e-4, sin weight decay, grad clip 1.0, batch de 1 fila, 800 pasos, semilla 0, sobre el split `trainAQ` de Avaterd/lumine2-1v1-halo-rows (filas de accion con etiquetas Q-skillshot corregidas). El adaptador se fusiono con `merge-peft-adapters`. La ejecucion se detuvo en el paso 600 y se reanudo desde ese adaptador hasta el paso 800; como solo se habia guardado el adaptador, el estado del optimizador se reinicio en la reanudacion. El hardware empleado fue una Lambda GH200 (GPU de clase H100 con 96 GB, arm64), ejecutando `scripts/training/sft.py` de Halo directamente en el host.

## Capacidades

- Generacion de acciones de juego a partir de imagenes: movimiento relativo del raton, pulsaciones de botones del raton y teclas.
- Procesamiento de imagenes (image-text-to-text) con capturas de 1280x720 a 5 Hz (cada 200 ms).
- Razonamiento de corto alcance mediante "pensamientos escritos breves" introducidos en la segunda fase de entrenamiento del modelo intermedio.
- Especializacion en un emparejamiento concreto: Ezreal contra Ezreal en carril central 1v1, a nivel 6 fijo.
- No se documenta soporte de tool calling, function calling, agentes multi-paso generales ni capacidades multilingues.

## Casos de uso

- Investigacion en agentes de juego visual: el modelo sirve como referencia reproducible para estudiar como un VLM de ~9B mapea frames a acciones de bajo nivel en un entorno de alta frecuencia (5 Hz), con scripts de entrenamiento y evaluacion publicados.
- Evaluacion de metodos de post-entrenamiento: permite comparar el efecto de una etapa LoRA adicional (Halo) frente al modelo intermedio sobre metricas deterministas de precision de siguiente accion y apuntado.
- Control automatizado en entornos de prueba offline: puede integrarse en simuladores o entornos de grabacion/reproduccion de League of Legends para generar trayectorias de Ezreal en carril central sin interaccion humana.
- Generacion de datos sinteticos de acciones: al imitar una politica guionizada, puede producir anotaciones de accion sobre frames nuevos para ampliar datasets de comportamiento.
- Baseline para competiciones de agentes visuales: la configuracion de Halo y los scripts de evaluacion (`lumine2_1v1/eval.sh`) sirven como punto de partida en retos tipo White Circle Halo Competition.
- Estudio de alineacion de etiquetas de habilidad: el split `trainAQ` con etiquetas Q-skillshot corregidas documenta un caso practico de limpieza de anotaciones y su impacto en el rendimiento.
- Prototipado de pipelines VLM en transformers: el modelo se carga con `AutoModelForImageTextToText` y `AutoProcessor` en bfloat16, util para validar flujos de inferencia multimodal antes de escalar.

## Benchmarks y rendimiento

Evaluacion teacher-forced sobre sesiones retenidas s030 y s031 (517 filas, 8.272 pasos), nunca usadas en entrenamiento. Los intervalos son intervalos bootstrap al 95% por fila (2.000 remuestreos de las 517 filas).

| Modelo | Precision de token [IC 95%] | Mediana de apuntado Q (px) [IC 95%] | Q dentro de 50 px | Pasos exactos | Exactos en pasos quietos | Exactos en pasos en movimiento |
|---|---|---|---|---|---|---|
| LumineResearch/Lumine2 (base) | 69,53% [69,17; 69,67] | 179 [133; 223] | 20% | 0,9% | 4,9% | 0,0% |
| Avaterd/lumine2-1v1-runT-merged (inicio de la etapa Halo) | 82,28% [82,02; 82,53] | 90 [73; 112] | 36% | 11,4% | 58,7% | 0,6% |
| Este modelo (Lumine2 1v1 Halo) | 83,10% [82,84; 83,37] | 73 [59; 92] | 40% | 13,6% | 70,7% | 0,7% |

Advertencias del autor: los intervalos de apuntado Q de las dos ultimas filas se solapan, por lo que la mejora en apuntado Q atribuible a la etapa Halo no es segura; ademas, el split retenido solo contiene 2 sesiones de juego, de modo que los intervalos son mas estrechos que la incertidumbre real. La evaluacion es determinista y no se ha puntuado en partidas en vivo.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial; el repo ocupa 20,1 GB en safetensors, por lo que la carga en bfloat16 requiere del orden de 20 GB de VRAM, sin contar activaciones ni cache.
- GPU recomendadas: el entrenamiento se realizo en una Lambda GH200 (96 GB, clase H100). Para inferencia en bfloat16 se necesita una GPU con al menos ~24 GB, como una RTX 4090 o A10G; en GPUs de 16 GB seria necesario cuantizar, opcion no documentada por el autor.
- Cabe en GPU consumer: si, en RTX 4090 (24 GB) en bfloat16 con margen ajustado; en GPUs de 16 GB no hay datos de cuantizacion publicados.
- Opciones de despliegue: transformers con `AutoModelForImageTextToText.from_pretrained("Avaterd/lumine2-1v1-halo", dtype=torch.bfloat16)` y `AutoProcessor` del mismo repo. El autor indica que el servicio con vLLM no ha sido probado. No se documentan soportes para llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles. El caso de uso exige una inferencia cada 200 ms (5 Hz), pero no se publican mediciones de latencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en la tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| LumineResearch/Lumine2 (base) | ~9B (Qwen3.5-9B VL) | No disponible | 69,53% precision de token; apuntado Q mediano 179 px | Apache-2.0 | Hugging Face |
| Avaterd/lumine2-1v1-runT-merged | ~9B | No disponible | 82,28% precision de token; apuntado Q mediano 90 px | Apache-2.0 (heredada) | Hugging Face |
| Avaterd/lumine2-1v1-halo (este modelo) | ~9B | No disponible | 83,10% precision de token; apuntado Q mediano 73 px | Apache-2.0 | Hugging Face |

No se dispone de comparativas con otros agentes de juego basados en VLM en la informacion proporcionada.

## Limitaciones y advertencias

- Imita una unica politica guionizada en un unico emparejamiento (Ezreal contra Ezreal) y a nivel 6 fijo; no generaliza a otros campeones, niveles o modos de juego.
- La evaluacion se realizo sobre precision de siguiente accion en modo teacher-forced, no en partidas en vivo; el rendimiento real en juego no esta medido.
- El split retenido tiene solo 2 sesiones (517 filas), por lo que la incertidumbre real es mayor que la reflejada en los intervalos bootstrap.
- La mejora de apuntado Q de la etapa Halo no es estadisticamente concluyente (intervalos solapados con el modelo intermedio).
- La ejecucion de entrenamiento se interrumpio en el paso 600 y se reanudo sin estado del optimizador, lo que puede afectar a la reproducibilidad exacta.
- La cabeza `mtp.*` no se entreno en esta etapa; su comportamiento en inferencia no esta documentado.
- El servicio con vLLM no ha sido probado; no hay datos de cuantizacion ni de latencia que permitan planificar despliegues en produccion.
- Riesgo de alucinacion y sesgos: no evaluados en la informacion disponible; al ser un modelo de accion sobre imagenes, los errores se manifiestan como acciones incorrectas mas que como texto.
- Restricciones legales: League of Legends es una marca de Riot Games y el modelo no esta respaldado por Riot Games. La licencia Apache-2.0 permite uso comercial, pero el uso en entornos de juego reales puede estar sujeto a los terminos de servicio de Riot Games.
- Idiomas soportados no documentados; el modelo esta orientado a la salida de acciones, no a conversacion general.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Avaterd/lumine2-1v1-halo
- Modelo base intermedio: https://huggingface.co/Avaterd/lumine2-1v1-runT-merged
- Modelo base original: https://huggingface.co/LumineResearch/Lumine2
- Dataset de entrenamiento: https://huggingface.co/datasets/Avaterd/lumine2-1v1-halo-rows
- Writeup: https://huggingface.co/spaces/Avaterd/lumine2-1v1-halo-writeup
- Repositorio de Halo: https://github.com/whitecircle/halo
- Repositorio con scripts de entrenamiento (rama `work`): https://github.com/MiscellaneousStuff/halo
