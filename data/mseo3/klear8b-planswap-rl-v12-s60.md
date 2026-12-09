# mseo3/klear8b-planswap-rl-v12-s60

## Resumen

klear8b-planswap-rl-v12-s60 es un checkpoint de ajuste fino por aprendizaje por refuerzo (RL) publicado por el usuario mseo3 en Hugging Face. Se trata de una copia en bf16 de un guardado previo en fp32, construida sobre el checkpoint de DPO mseo3/klear8b-planswap-rfdpo-v1-s60. Por la nomenclatura y los tags del repositorio, el modelo base pertenece a la familia Qwen3 y cuenta con 8.190.735.360 parametros totales, lo que lo situa en la categoria de modelos de aproximadamente 8.000 millones de parametros.

El entrenamiento se centra en un objetivo muy especifico: el "plan-swap point RL", una fase de RL con GRPO sobre puntos de entrenamiento del dataset DAPO-Math en los que se fuerza al modelo a sustituir su propio plan de resolucion por uno ajeno o por un salto (SKIP). Cada punto se evalua con ocho muestras, con una puntuacion de paso basada en un juez G1 y una recompensa de resultado sobre los tokens de continuacion, penalizando la repeticion de lineas de plan y aplicando una divergencia KL de 0,001 respecto al checkpoint de partida.

La relevancia de este modelo es fundamentalmente experimental: no es un modelo de proposito general ni un lanzamiento oficial, sino un artefacto de investigacion sobre el comportamiento de planificacion y repeticion en modelos de razonamiento matematico. No se dispone de informacion publica sobre licencia, idiomas o pipeline, y el repositorio no registra descargas ni interacciones.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Qwen3, deducido de los tags; no confirmado en la model card) |
| Parametros totales | 8.190.735.360 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible (el entrenamiento uso un presupuesto de respuesta de 30.463 tokens) |
| Tipos de cuantizacion | no disponible (pesos publicados en bf16) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (bf16) |

## Arquitectura y entrenamiento

La model card no describe la arquitectura interna mas alla de los tags del repositorio, que apuntan a Qwen3. El checkpoint es una conversion exacta a bf16 de un guardado en fp32, que puede no conservarse. El entrenamiento parte del checkpoint de DPO mseo3/klear8b-planswap-rfdpo-v1-s60 (commit 73d70df8), que actua tambien como referencia de anclaje para la KL, con un optimizador nuevo.

El procedimiento de RL se articula en torno a puntos de entrenamiento de DAPO-Math: se toma la linea de plan k de los rollouts de una fase anterior (RL v7 s60), antes de cualquier plan repetido, y se fuerza un plan propio, un SKIP (el siguiente plan propio) o un plan ajeno (FOREIGN, de otro problema), en posicion temprana, media o tardia. Para cada punto se generan ocho muestras; cuatro de ellas continuan hasta el final de la solucion dentro de un presupuesto de 30.463 tokens y el resto se detienen tras el paso forzado. La puntuacion de paso combina la etiqueta del juez G1 (DONE 1, UNDER 0,5, OVER 0,5, OFF 0) con el resultado de la continuacion: finalizar dentro del presupuesto y acertar la respuesta final en caja respecto a la verdad de referencia de DAPO, con GRPO entre las muestras continuadas y recompensa escalada por longitud (min(1, 1100/n) por token).

Se aplica una penalizacion local de repeticion (-1 por token, maximo 1100 por muestra) sobre lineas de plan reabiertas (coincidencia exacta o Jaccard de palabras superior a 0,8, salvo hermanos de caso siguiente) y sobre sus cuerpos cuando repiten parrafos anteriores. La KL es de 0,001 (low_var_kl) respecto al checkpoint inicial, con perdida de media por token, 64 puntos por paso, tasa de aprendizaje 5e-6 y paso global 60.

## Capacidades

- Generacion de texto y razonamiento matematico, entrenado especificamente sobre problemas de DAPO-Math.
- Planificacion multi-paso: el modelo fue optimizado para seguir, sustituir o saltar lineas de plan dentro de una solucion.
- Continuacion de soluciones largas dentro de un presupuesto de hasta 30.463 tokens de respuesta.
- Produccion de respuestas finales en formato de caja (boxed), segun el esquema de evaluacion del entrenamiento.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso general: no disponible fuera del esquema de planes descrito.
- Capacidades multilingues: no disponible.
- Capacidades especiales (modo thinking, vision, audio): no disponible.

## Casos de uso

- Investigacion sobre planificacion en modelos de razonamiento: el checkpoint permite estudiar como un modelo de 8.000 millones de parametros reacciona cuando se le fuerza a adoptar un plan ajeno o a saltarse un paso, un escenario util para analizar robustez de planes.
- Analisis de repeticion en cadenas de razonamiento: la penalizacion de repeticion incorporada y el checkpoint de partida (repeat-fix DPO) lo hacen adecuado para medir la tendencia a repetir lineas de plan o parrafos en soluciones largas.
- Evaluacion de jueces automaticos: los datos de entrenamiento dependen de un juez G1 con rubrica de etiquetas DONE/UNDER/OVER/OFF, por lo que el modelo sirve para validar pipelines de evaluacion con esos criterios.
- Experimentos de RL con GRPO sobre matematicas: util como referencia de una etapa concreta (paso global 60) para comparar contra checkpoints anteriores o posteriores de la misma serie.
- Reproduccion de pipelines de ajuste fino: el MANIFEST.md5 y los hashes de commit permiten reconstruir la cadena de checkpoints (DPO, RL v7, RL v12) para replicar el entrenamiento.
- Estudio de calibracion de recompensas escaladas por longitud: el esquema min(1, 1100/n) por token permite analizar como la longitud de respuesta afecta al comportamiento aprendido.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: aproximadamente 16,4 GB solo para pesos, mas overhead de activaciones y cache KV; en la practica, alrededor de 18-20 GB para contextos cortos.
- Cuantizacion: no se publican versiones GGUF ni cuantizadas; seria necesario generarlas a partir de los safetensors bf16.
- GPU recomendadas: A100 40/80 GB, H100 o L40S para produccion; en consumer, RTX 4090 (24 GB) o RTX 3090 (24 GB) pueden alojar los pesos en bf16 con margen limitado.
- Cabe en GPU consumer de 24 GB en bf16 con contextos moderados; para contextos cercanos a 30.000 tokens seria recomendable cuantizar o usar GPUs con mas memoria.
- Opciones de despliegue: vLLM, TGI o llama.cpp (previa conversion a GGUF); Ollama solo si se genera una version compatible.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| klear8b-planswap-rl-v12-s60 | 8,19 B | no disponible | no disponible | Hugging Face, 0 descargas |
| mseo3/klear8b-planswap-rfdpo-v1-s60 (checkpoint de partida) | no disponible | no disponible | no disponible | Hugging Face |
| Qwen3 8B (familia base probable) | ~8 B | no disponible en esta ficha | no disponible en esta ficha | Hugging Face |

No se dispone de datos de rendimiento comparables entre estos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo experimental de investigacion: no hay evidencia de evaluacion en tareas generales fuera del dominio de DAPO-Math.
- Licencia no especificada: no se puede asumir uso comercial permitido; es necesario contactar con el autor o revisar el repositorio base.
- Idiomas no declarados: se desconoce el soporte multilingue real.
- Riesgo de alucinacion y de repeticion: aunque el entrenamiento penaliza la repeticion, no hay datos que confirmen su eliminacion en produccion.
- El checkpoint es una conversion bf16 de un guardado fp32 que puede no conservarse; la precision original no esta garantizada a largo plazo.
- Sin descargas ni validacion comunitaria: no existen informes independientes de calidad.
- El comportamiento esta fuertemente condicionado por el esquema de planes forzados (propio, SKIP, FOREIGN) y por el juez G1; fuera de ese esquema el rendimiento es incierto.
- El presupuesto de respuesta de 30.463 tokens y la recompensa escalada por longitud pueden sesgar hacia respuestas de cierta extension.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mseo3/klear8b-planswap-rl-v12-s60
- Checkpoint de partida (DPO): https://huggingface.co/mseo3/klear8b-planswap-rfdpo-v1-s60
- Commit de referencia del checkpoint de partida: 73d70df8376770b759ab360424facb12187c00fd
- Dataset DAPO-Math: no disponible en la informacion proporcionada
- Paper o blog del metodo plan-swap: no disponible en la informacion proporcionada
