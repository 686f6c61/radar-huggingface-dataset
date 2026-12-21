# beileng/rewrite4-flash-early-q4km

## Resumen

rewrite4-flash es un modelo de generacion de texto especializado en la reescritura de novelas web y textos de rol en chino, con el objetivo concreto de eliminar el llamado "estilo AI" (八股, estructuras formulaicas y giros repetitivos tipicos de texto generado por IA). Lo desarrolla el usuario `beileng` sobre el modelo base Qwen/Qwen4-35B-A3B, una arquitectura MoE de Qwen con 35B parametros totales y aproximadamente 3B activos por token. El repositorio publicado es un checkpoint temprano de SFT puro (v18, step 2742) en formato GGUF Q4_K_M, destinado a `llama.cpp`.

La relevancia practica del modelo es su enfoque de nicho: no es un modelo de proposito general, sino un rewriter afinado especificamente para reescribir pasajes de ficcion china manteniendo coherencia de persona gramatical, genero de pronombres y consistencia de hablantes. El autor advierte de que ya existe una version posterior con alineamiento por RL (GRM + BRPO) que supera a este checkpoint en calidad de des-formulacion, consistencia y estabilidad logica, por lo que este repositorio debe considerarse una version de investigacion o de despliegue temprano.

El paquete GGUF integra una tabla PLE (per-layer token embedding) de 20,5B parametros embebida en el fichero y una capa nativa de decodificacion especulativa MTP (multi-token prediction). El modelo esta cuantizado con una matriz de importancia `imatrix_v18.dat` calculada sobre 96 chunks de 2048 tokens de contexto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con PLE (per-layer token embedding) y capa MTP nativa; variante `qwen4exp` |
| Parametros totales | 56.376.690.560 (metadatos Hub); ~35B en el modelo base Qwen4-35B-A3B |
| Parametros activos | ~3B (segun nomenclatura A3B del modelo base) |
| Longitud de contexto | 14336 o 16384 recomendados; calibracion imatrix con 2048 tokens |
| Tipos de cuantizacion | Q4_K_M (este repo); IQ4_NL para la tabla PLE; Q3_K_M y NVFP4 en otros repos del autor |
| Idiomas soportados | Chino (zh) |
| Licencia | Apache-2.0 (sujeta a los terminos de Qwen) |
| Formato de pesos | GGUF (llama.cpp); tambien NVFP4 y LoRA en repos hermanos |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen4-35B-A3B, un transformer con mezcla de expertos (MoE) de 35B parametros totales y unos 3B activos por token. Sobre esa base, el autor aplica un ajuste fino supervisado (SFT puro) orientado a la tarea de reescritura de novelas web en chino, con instrucciones propias (`INSTRUCTION.txt`) que incluyen reglas de verificacion de persona, pronombres de genero y consistencia de hablantes. El checkpoint publicado corresponde al step 2742 de la version v18 del dataset de entrenamiento.

La innovacion tecnica mas destacable es la integracion de una tabla PLE (per-layer token embedding) de 20,5B parametros dentro del propio GGUF, cuantizada a IQ4_NL y usada unicamente mediante consulta dispersa (no participa en multiplicaciones matriciales). Esto permite que el fichero total ocupe ~31,2 GiB mientras que el esqueleto MoE y de atencion que realmente entra en VRAM ronda los 19 GiB. El modelo incluye ademas una capa nativa de decodificacion especulativa MTP. Segun el autor, el entrenamiento posterior con RL (GRM + BRPO) produce una version intermedia claramente superior en calidad de reescritura, consistencia y robustez en dominios marginales.

## Capacidades

- Generacion y reescritura de texto en chino, orientada a ficcion, novelas web y textos de rol.
- Eliminacion de estructuras formulaicas y giros repetitivos ("des-formulacion" de estilo AI).
- Mantenimiento de persona gramatical, pronombres de genero y consistencia de hablantes entre fragmentos.
- Razonamiento en cadena de pensamiento largo (el autor recomienda hasta 10240 tokens de generacion).
- Decodificacion especulativa nativa via capa MTP.
- Compatible con endpoints tipo OpenAI (`endpoints_compatible`).
- No se documentan capacidades de vision, audio ni tool calling en la informacion disponible.

## Casos de uso

- Reescritura de novelas web en chino: el modelo recibe un capitulo o fragmento con estilo formulaico y devuelve una version con variacion lexica y sintactica, manteniendo la trama y los personajes. Es el caso de uso principal y para el que fue entrenado.
- Limpieza de textos generados por IA en pipelines editoriales: se integraria como etapa de post-procesado entre la generacion y la publicacion, con contexto de 14336-16384 tokens para procesar capitulos completos de una pasada.
- Adaptacion de guiones o dialogos de rol: gracias a las reglas de consistencia de hablantes y pronombres, es adecuado para textos con multiples personajes donde la coherencia de quien habla es critica.
- Investigacion sobre estilistica y deteccion de texto IA: el modelo sirve como referencia de "texto reescrito" frente a "texto original" en experimentos de clasificacion o evaluacion con jueces automaticos (el autor menciona un scorer `jevnovel3 0.8B`).
- Despliegue local en estaciones de trabajo con GPU de 24 GiB: con `-ot "per_layer_token_embd=CPU"` se puede ejecutar en una RTX 4090 o similar, lo que lo hace viable para escritores o pequenos estudios sin infraestructura cloud.
- Servicio de reescritura por lotes en servidor: la variante NVFP4 del mismo checkpoint esta pensada para despliegue de alta concurrencia en vLLM.
- Fine-tuning adicional: el repositorio hermano de LoRA permite adaptar el modelo a dominios concretos (por ejemplo, un genero narrativo especifico) partiendo de este checkpoint.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor remite a un informe tecnico (`TECHNICAL_REPORT.md`) que, segun la model card, contiene 13 evaluaciones comparativas y experimentos de muestreo, pero los numeros no aparecen en la informacion proporcionada.

## Requisitos de hardware

- VRAM para inferencia: ~19 GiB para el esqueleto MoE y de atencion en Q4_K_M; el fichero completo con la tabla PLE ocupa ~31,2 GiB.
- GPU de 24 GiB (RTX 4090, RTX 3090, A10, L4): ejecutable si se descarga la tabla PLE a RAM del sistema con `-ot "per_layer_token_embd=CPU"`.
- GPU de 48 GiB o mas (A6000, A100 80GB, H100): carga del modelo completo en VRAM sin descarga parcial.
- Despliegue: `llama.cpp` / `llama-server` (rama principal reciente con soporte `qwen4exp`); variante NVFP4 para vLLM en alta concurrencia.
- Parametros de muestreo recomendados: `temperature=0.90`, `min_p=0.08`, `top_p=1.0`, `top_k=0`, `repeat_penalty=1.0`, `max_tokens=10240`.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| rewrite4-flash (este) | ~35B MoE (3B activos) | 14336-16384 | Reescritura de novelas web en chino, SFT temprano | Apache-2.0 | GGUF Q4_K_M, NVFP4, LoRA |
| rewrite4-flash (checkpoint intermedio RL) | ~35B MoE (3B activos) | no disponible | Mismo enfoque, alineado con GRM + BRPO | Apache-2.0 | GGUF Q4_K_M, Q3_K_M, NVFP4 |
| Qwen4-35B-A3B (base) | ~35B MoE (3B activos) | no disponible | Modelo generalista multilingue | Apache-2.0 | safetensors, GGUF |
| rewrite4-medium (version anterior) | no disponible | no disponible | Reescritura, version previa | Apache-2.0 | segun repos del autor |

## Limitaciones y advertencias

- Modelo de nicho: solo soporta chino y esta entrenado para reescritura, no para creacion desde cero ni continuacion de texto.
- Checkpoint temprano de SFT: el propio autor recomienda usar la version intermedia con RL para despliegue diario, por mejor calidad de reescritura, consistencia y estabilidad logica.
- Riesgo de alucinacion y de deriva de trama en pasajes muy largos, aunque el autor recomienda contextos de 14336-16384 tokens y hasta 10240 tokens de generacion para mitigarlo.
- Sensibilidad a parametros de muestreo: con `top_p` o `top_k` distintos de los recomendados aparecen errores gramaticales y sustituciones lexicas forzadas.
- Licencia: Apache-2.0 para los pesos, pero sujeta a los terminos oficiales de Qwen; el autor restringe el uso a fines de investigacion y prohibe generacion ilegal.
- Requiere una version reciente de `llama.cpp` con soporte `qwen4exp`; versiones antiguas no cargaran el modelo.
- La cuantizacion IQ4_NL de la tabla PLE introduce perdida adicional respecto a los pesos originales; no se han publicado evaluaciones de esa perdida en la informacion disponible.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/beileng/rewrite4-flash-early-q4km
- Informe tecnico: https://huggingface.co/beileng/rewrite4-flash-early-q4km/blob/main/TECHNICAL_REPORT.md
- Coleccion de checkpoints intermedios (RL, recomendada): https://huggingface.co/collections/beileng/rewrite4-flashbrpo-6b266c8c240dc30859539fbe
- Checkpoint intermedio GGUF Q4_K_M: https://huggingface.co/beileng/rewrite4-flash-in-brpo-q4km
- Checkpoint intermedio GGUF Q3_K_M: https://huggingface.co/beileng/rewrite4-flash-in-brpo-q3km
- Checkpoint intermedio NVFP4: https://huggingface.co/beileng/rewrite4-flash-in-brpo-nvfp4
- Coleccion de checkpoints tempranos: https://huggingface.co/collections/beileng/rewrite4-flash-6b1d6649badee1f4161b53bb
- Version temprana NVFP4: https://huggingface.co/beileng/rewrite4-flash-early-nvfp4
- Adaptador LoRA temprano: https://huggingface.co/beileng/rewrite4-flash-early-lora
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
