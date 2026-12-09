# namikazii25/inkling2-mini-the-tell-stage2v2-rlvr

## Resumen

Inkling2-mini-the-tell-stage2v2-rlvr es un adaptador LoRA de tipo routed-expert publicado por el usuario namikazii25 sobre el modelo base thinkingmachines/Inkling-2-Mini, un MoE con bucle de tres pasadas y 26,4 mil millones de parametros. El adaptador se ha entrenado especificamente para jugar a Liar's Dice (tambien llamado "the tell") dentro del marco de la White Circle Halo Competition, en la pista ft-inkling con seguimiento en Modal. No es un modelo de proposito general: es un artefacto de investigacion orientado a una tarea concreta de razonamiento bajo incertidumbre y teoria de juegos.

El adaptador combina dos etapas de entrenamiento mediante apilado bit-exacto de rangos: una primera fase de SFT sobre cinco arquetipos de oponentes resueltos con un solver exacto de POMDP (r=8) y una segunda fase de RLVR con GRPO puntuado por verificador y politica on-policy (r=8). El resultado es un unico adaptador con r=16 y alpha=32 que modula las proyecciones gate_up_proj, down_proj y o_proj.linear del modelo base.

La relevancia de esta ficha es doble: por un lado documenta un caso practico de RLVR aplicado a un juego de informacion imperfecta, con metricas de exito medibles frente al modelo base sin ajustar; por otro, sirve como referencia de como se compone un adaptador PEFT sobre un MoE de 26,4B sin reentrenar los pesos completos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA routed-expert sobre MoE con bucle de 3 pasadas (base Inkling-2-Mini) |
| Parametros totales | 26,4B (modelo base); el adaptador ocupa 0,8 GB en el repositorio |
| Parametros activos | no disponible (no se detalla el reparto de expertos del MoE base) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (el adaptador se distribuye en safetensors sin cuantizar) |
| Idiomas soportados | no disponible |
| Licencia | hereda la del modelo base thinkingmachines/Inkling-2-Mini (no especificada en la model card) |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |
| Rango LoRA | r=16, alpha=32 (apilado de dos adaptadores r=8) |
| Modulos adaptados | gate_up_proj, down_proj, o_proj.linear |
| Libreria | peft |

## Arquitectura y entrenamiento

El adaptador se construye sobre thinkingmachines/Inkling-2-Mini, descrito en la model card como un MoE de 26,4B con bucle de tres pasadas. El adaptador en si es un LoRA de rango 16 y alpha 32 que actua sobre las proyecciones gate_up_proj, down_proj y o_proj.linear, es decir, sobre las capas de mezcla y las proyecciones de salida de atencion. La tecnica de composicion es el apilado bit-exacto de dos adaptadores de rango 8 en uno de rango 16, realizado con el script the_tell/scripts/stack_halo_lora_adapters.py del fork publico de Halo del autor.

El entrenamiento se divide en dos etapas. La Stage 1v2 es un SFT sobre cinco arquetipos de oponentes resueltos con un solver exacto de POMDP, manteniendo los arquetipos skeptical, bluffer y Base estrictamente fuera del conjunto de entrenamiento. La Stage 2v2 es un RLVR con GRPO conservador puntuado por verificador, con lr=1.5e-5, kl_beta=0.05, batch_size=64 y 2 epocas, ejecutado con Halo 1.3.0 sobre una GPU H200 en Modal. La innovacion destacable es el uso de un verificador externo para puntuar la politica on-policy en lugar de self-play ingenuo, lo que segun la model card evita el colapso observado en la Stage 2 Ep1 (55,9% de win rate) y permite alcanzar el 65,2% en el benchmark completo de 750 partidas.

## Capacidades

- Juego de Liar's Dice ("the tell") con informacion imperfecta: el adaptador esta especializado en decidir apuestas y faroles contra cinco arquetipos de oponentes (bayesian, probability, honest, skeptical, bluffer).
- Razonamiento bajo incertidumbre con teoria de juegos: la Stage 1v2 se entreno sobre soluciones exactas de POMDP, lo que le permite modelar creencias sobre el estado oculto.
- Generacion de texto y razonamiento general: heredadas del modelo base Inkling-2-Mini, aunque no evaluadas en esta ficha.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no documentado para este adaptador.
- Capacidades multilingues: no disponibles.
- Modo thinking explicito: no disponible; la model card no menciona etiquetas think para este adaptador.

## Casos de uso

- Evaluacion de algoritmos de RLVR en juegos de informacion imperfecta: el adaptador sirve como referencia reproducible para comparar GRPO con verificador frente a self-play ingenuo, ya que la model card documenta ambos resultados (65,2% frente a 55,9%) con pruebas de McNemar.
- Investigacion en teoria de juegos computacional: permite estudiar como un MoE de 26,4B internaliza creencias bayesianas y faroles tras SFT sobre soluciones exactas de POMDP.
- Generacion de agentes para entornos con estado oculto: el patron de entrenamiento (SFT sobre arquetipos + RLVR con verificador) es trasladable a dominios como subastas, negociacion o diagnostico diferencial, donde el agente debe actuar sin observar el estado completo.
- Benchmark de infraestructura de inferencia: el adaptador se usa con un tope de 4.096 tokens y batch de 150 partidas en una H200, lo que permite medir throughput y latencia en cargas de razonamiento largo (248 tokens medios por movimiento en el campeon frente a 1.496 del base).
- Docencia y divulgacion: como ejemplo compacto (0,8 GB) de adaptador PEFT sobre un MoE grande, util para explicar apilado de LoRAs, routed experts y evaluacion pareada.
- Reproduccion de experimentos de competicion: el comando de evaluacion de la model card permite reproducir el 66,0% con 150 partidas pareadas y semilla 42 en el contenedor publico de Halo.

## Benchmarks y rendimiento

Los datos siguientes proceden de la model card del autor y se refieren al juego de Liar's Dice, no a benchmarks academicos estandar.

| Metrica | Base sin ajustar | Stage 1v2 (r=8) | Stage 2v2 (este adaptador) |
|---|---|---|---|
| Win rate, 150 partidas pareadas, 3 repeticiones | 39,3% (59/150) | no disponible | 66,0% (99/150) |
| Delta frente a base | - | no disponible | +26,7 pp |
| Partidas cortadas por limite de tokens | 36 | no disponible | 0 |
| Tokens medios por movimiento | 1.496 | no disponible | 248 |
| Tiempo total (150 partidas, 1x H200) | no disponible | no disponible | 4,85 min |
| Benchmark completo 750 partidas (semillas 0..149) | no disponible | 64,4% (483/750) | 65,2% (489/750) |
| Movimientos malos no vistos | no disponible | no disponible | 0 |
| Win rate en arquetipos no vistos | no disponible | 69,3% | 67,3% |
| Comparacion directa contra base (148 partidas) | - | no disponible | 72,3% bruto (107/148, p=1e-7) |
| Comparacion directa limpia sin forfeits | - | no disponible | 66,1% (80/121, p=0,0005) |
| Significacion frente a Stage 1v2 | - | - | McNemar p=0,705 |
| Significacion frente a Stage 2 Ep1 (55,9%) | - | - | p<0,0001 |

No se han publicado resultados de benchmarks academicos (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la model card; el adaptador pesa 0,8 GB y se suma a los pesos del modelo base de 26,4B, que en fp16 requeriria del orden de 53 GB solo para pesos, mas cache KV.
- GPU recomendadas: la model card reporta ejecuciones en 1x H200 (141 GB HBM3e) para el benchmark de 150 partidas; no se documentan pruebas en otras GPU.
- Cabe en GPU de consumo: no disponible; un MoE de 26,4B en fp16 no cabe en una RTX 4090 de 24 GB sin cuantizacion, y la model card no reporta resultados en cuantizaciones de 4 u 8 bits.
- Opciones de despliegue: el autor usa el contenedor public.ecr.aws/whitecircle/halo:hopper-1.3.0 con el fork de Halo en la rama work; no se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 4,85 minutos para 150 partidas pareadas con 3 repeticiones en 1x H200, con 248 tokens medios por movimiento y tope de 4.096 tokens nuevos por movimiento.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Inkling2-mini-the-tell-stage2v2-rlvr (este) | 26,4B base + LoRA r=16 | no disponible | RLVR con verificador sobre Liar's Dice | hereda la del base | Hugging Face, 0 descargas |
| Inkling2-mini-the-tell-stage1v2-solver-sft | 26,4B base + LoRA r=8 | no disponible | SFT sobre solver POMDP | hereda la del base | Hugging Face |
| Inkling-2-Mini (base) | 26,4B | no disponible | MoE con bucle de 3 pasadas, sin ajuste | no disponible | Hugging Face |
| Stage 2 Ep1 naive self-play GRPO (rechazado) | 26,4B base + LoRA | no disponible | GRPO con self-play ingenuo | no disponible | no disponible publicamente |

No se dispone de comparativas con modelos de proposito general de tamano similar (por ejemplo, Qwen o Llama de 27-32B) porque la model card no reporta benchmarks academicos que permitan una comparacion justa.

## Limitaciones y advertencias

- Especializacion extrema: el adaptador esta entrenado unicamente para Liar's Dice; su comportamiento fuera de ese dominio no esta evaluado y probablemente degrade las capacidades generales del modelo base.
- Licencia no explicitada: la model card indica que hereda la del modelo base thinkingmachines/Inkling-2-Mini, pero no la concreta; es imprescindible verificar la licencia del base antes de cualquier uso comercial.
- Sin datos de sesgo ni de alucinacion: no se han publicado evaluaciones de sesgo, toxicidad o tasa de alucinacion para este adaptador.
- Idiomas no documentados: se desconoce si el adaptador conserva el multilingueismo del base o lo ha perdido durante el ajuste.
- Dependencia de infraestructura propietaria: la reproduccion requiere el contenedor publico de White Circle y el fork de Halo del autor; no hay garantia de compatibilidad con ecosistemas estandar como vLLM o llama.cpp.
- Cero descargas y cero likes en Hugging Face en el momento de la consulta: el artefacto no ha sido validado por la comunidad.
- El resultado de 66,0% procede de 150 partidas pareadas con una sola configuracion de semilla; la mejora frente a Stage 1v2 en el benchmark completo de 750 partidas es de solo +0,8 pp y no es estadisticamente significativa (p=0,705).
- El win rate en arquetipos no vistos baja de 69,3% a 67,3% respecto a Stage 1v2, lo que sugiere un ligero sobreajuste a los arquetipos de entrenamiento.

## Enlaces

- Hugging Face del adaptador: https://huggingface.co/namikazii25/inkling2-mini-the-tell-stage2v2-rlvr
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Stage 1v2 solver SFT: https://huggingface.co/namikazii25/inkling2-mini-the-tell-stage1v2-solver-sft
- Datasets de entrenamiento: https://huggingface.co/datasets/namikazii25/the-tell-stage1v2-stage2v2-datasets
- Fork de Halo del autor (rama work): https://github.com/namikazi25/halo
- Contenedor de evaluacion: public.ecr.aws/whitecircle/halo:hopper-1.3.0
