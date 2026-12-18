# cwz19/offp-momentum-purge-ckpt

## Resumen

`cwz19/offp-momentum-purge-ckpt` es un repositorio de checkpoints finales de actores (pesos del modelo tras el entrenamiento) publicados por el usuario cwz19 como material reproducible de un estudio sobre métricas off-policy y una técnica denominada "momentum purge". El modelo base sobre el que se entrena es Qwen3-0.6B, un transformer decoder-only de aproximadamente 0,6 mil millones de parámetros, ajustado mediante GRPO (Group Relative Policy Optimization) con la receta totalmente asíncrona de verl.

El repositorio no contiene un modelo único listo para usar, sino nueve carpetas correspondientes a distintas ejecuciones experimentales sobre tres tareas de razonamiento (Countdown, MATH y GSM8K), comparando entrenamiento on-policy con entrenamiento off-policy con distintos grados de staleness (K~4, k=4, k=20) y variantes como el "momentum purge" o el control PID de sincronización. Cada carpeta incluye un state dict completo de FSDP (`actor/model_world_size_1_rank_0.pt`) y un subdirectorio `actor/huggingface/` con configuración y tokenizador.

Su relevancia es fundamentalmente de investigación: permite reproducir y auditar los resultados del estudio sobre entrenamiento asíncrono de modelos de razonamiento con RL, no está pensado como un modelo de producción y no incluye estados del optimizador ni documentación de licencia o idiomas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3-0.6B) |
| Parametros totales | ~0,6 mil millones (modelo base Qwen3-0.6B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | State dict PyTorch de FSDP (`actor/model_world_size_1_rank_0.pt`) + config y tokenizer en `actor/huggingface/` |

## Arquitectura y entrenamiento

El modelo subyacente es Qwen3-0.6B, un transformer decoder-only de la familia Qwen3 con aproximadamente 0,6 mil millones de parámetros. Sobre esta base se aplica ajuste fino con GRPO (Group Relative Policy Optimization), un algoritmo de RL para razonamiento, implementado en la receta fully-async de verl. El entrenamiento se realiza con FSDP y los checkpoints publicados corresponden a world size 1, es decir, state dicts completos de un único rango.

El estudio compara tres tareas: Countdown, MATH y GSM8K. Las ejecuciones incluyen configuraciones on-policy (por ejemplo, `FA_cd3_on_s0_s31_lr6`, versión 120), off-policy con staleness aproximada K~4 como baseline (`FA_cd3_unc_s4_s31_lr6`, versión 180), la variante principal con momentum purge (`FA_cd3_rsmp_s4_c15nvATKSH10E4_s31_lr6`, versión 200), variantes de MATH con y sin purge y con learning rate 4,6e-6, y tres ejecuciones sobre GSM8K con staleness fija k=20, k=4 y control PID de sincronización sin importance sampling. Los nombres de carpeta codifican tarea, estrategia de staleness, learning rate, semilla y versión del checkpoint. No se conservaron estados del optimizador. No se dispone de información sobre el número de tokens de entrenamiento ni sobre la composición de los datasets de RL.

## Capacidades

- Generación de texto y razonamiento en tareas matemáticas y de conteo (Countdown, MATH, GSM8K), que son las tareas de entrenamiento del estudio.
- Ajuste mediante RL con GRPO, lo que implica capacidad de producir cadenas de razonamiento para resolver problemas de varios pasos.
- No hay información sobre soporte de tool calling, function calling ni uso como agente.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Capacidades especiales (modo thinking, visión, audio): no disponibles.

## Casos de uso

- Reproducción de experimentos de RL asíncrono: cargar los state dicts con `torch.load` en `AutoModelForCausalLM.from_config(...)` o convertirlos con el model_merger de verl para replicar las curvas de recompensa del estudio en Countdown, MATH y GSM8K.
- Investigación sobre staleness en entrenamiento off-policy: comparar los checkpoints `FA_cd3_unc_s4_s31_lr6` (baseline K~4) frente a `FA_cd3_rsmp_s4_c15nvATKSH10E4_s31_lr6` (momentum purge) para medir el efecto de la técnica sobre la calidad final del actor.
- Estudio de control de sincronización: las tres ejecuciones de GSM8K (k=20, k=4 y PID) permiten analizar el compromiso entre frescura de datos y throughput de entrenamiento.
- Auditoría de metodología: al publicar pesos finales junto al código en GitHub, el repositorio sirve para verificar que las conclusiones del informe son reproducibles a partir de los checkpoints.
- Evaluación de sensibilidad al learning rate: las dos ejecuciones de MATH con lr 6e-6 y 4,6e-6 permiten estudiar la interacción entre staleness y tasa de aprendizaje.
- Punto de partida para ajuste posterior: los pesos de Qwen3-0.6B tras RL pueden servir como inicialización para experimentos propios con verl en entornos con recursos limitados (un solo GPU).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card únicamente enumera las carpetas de checkpoints y remite al informe completo en el repositorio de GitHub (`docs/EXPERIMENTS.md`), sin incluir cifras de exactitud ni de recompensa.

## Requisitos de hardware

- VRAM estimada para inferencia: para un modelo de ~0,6 mil millones de parámetros en FP16/BF16 se necesitan aproximadamente 1,2-1,5 GB de pesos, más overhead de activaciones y KV cache; en cuantización de 8 bits bajaría a ~0,7 GB y en 4 bits a ~0,4 GB (estimación orientativa, no confirmada en la documentación).
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4060, RTX 4090) es suficiente para inferencia; para el entrenamiento con GRPO y FSDP se requiere al menos una GPU con memoria suficiente para el state dict completo más estados de activación.
- Cabe en GPU consumer: sí, con margen amplio, dado el tamaño de 0,6B.
- Opciones de despliegue: los pesos están en formato state dict de PyTorch/FSDP, no en safetensors ni GGUF; es necesario convertirlos con el model_merger de verl o cargarlos con `torch.load` en `AutoModelForCausalLM.from_config(...)` antes de usar vLLM, TGI, llama.cpp u Ollama.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| cwz19/offp-momentum-purge-ckpt (Qwen3-0.6B + GRPO) | ~0,6B | no disponible | no disponible | State dict FSDP en HF, 0 descargas |
| Qwen3-0.6B (base oficial) | ~0,6B | no disponible en esta ficha | Apache 2.0 (según la familia Qwen3, no confirmado aquí) | Pesos safetensors en HF |
| DeepSeek-R1-Distill-Qwen-1.5B | ~1,5B | no disponible | MIT (según la familia, no confirmado aquí) | Pesos safetensors en HF |
| SmolLM2-1.7B-Instruct | ~1,7B | no disponible | Apache 2.0 (no confirmado aquí) | Pesos safetensors en HF |

La comparativa es aproximada: el repositorio no documenta licencia ni contexto, y los modelos alternativos se citan como referencia de categoría (modelos pequeños ajustados para razonamiento) sin datos verificados en la información proporcionada.

## Limitaciones y advertencias

- El repositorio contiene nueve checkpoints experimentales distintos, no un modelo único; es necesario elegir la carpeta adecuada según la tarea y la variante que se quiera evaluar.
- Los pesos están en formato state dict de FSDP y requieren conversión previa (model_merger de verl o `torch.load` con `AutoModelForCausalLM.from_config`); no son directamente cargables por vLLM, llama.cpp ni Ollama.
- No se conservaron estados del optimizador, por lo que no es posible reanudar el entrenamiento desde estos checkpoints.
- Licencia no disponible: no se puede asumir uso comercial sin consultar al autor o al repositorio de GitHub.
- Idiomas y longitud de contexto no documentados.
- Riesgo de alucinación y sesgos: no evaluados en la información disponible; al ser checkpoints de RL sobre tareas matemáticas, su comportamiento fuera de dominio no está caracterizado.
- El repositorio tiene 0 descargas y 0 likes, y las fechas de creación (diciembre de 2026) son posteriores a la fecha actual, lo que sugiere metadatos inconsistentes o un repositorio de muy reciente publicación; conviene verificar la integridad de los archivos antes de usarlos.
- No hay benchmarks publicados en la model card; cualquier comparación de rendimiento debe hacerse ejecutando el código del estudio.

## Enlaces

- Repositorio de Hugging Face: https://huggingface.co/cwz19/offp-momentum-purge-ckpt
- Código y informe del estudio: https://github.com/WentseChen/offp-offpolicy-metrics/tree/wentse/momentum-purge
- Documentación de experimentos: https://github.com/WentseChen/offp-offpolicy-metrics/tree/wentse/momentum-purge/docs/EXPERIMENTS.md
