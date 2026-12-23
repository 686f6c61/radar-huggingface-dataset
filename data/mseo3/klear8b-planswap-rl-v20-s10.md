# mseo3/klear8b-planswap-rl-v20-s10

## Resumen

klear8b-planswap-rl-v20-s10 es un checkpoint de un modelo de lenguaje de 8.190.735.360 parametros (aproximadamente 8,2 mil millones) derivado de la familia Qwen3, publicado por el usuario mseo3 en Hugging Face. Se trata de una copia en precision bf16 (cast directo desde el guardado original en fp32) de un modelo sometido a un proceso de aprendizaje por refuerzo denominado "Plan-swap point RL v20", ejecutado en diciembre de 2026 y correspondiente a una sola etapa (global step 10).

El modelo parte de un checkpoint anterior de la misma serie, mseo3/klear8b-planswap-rl-v12-s40 (commit 07a6a955b211142cfce42fe54af74c7269896cb4), que actua tambien como referencia KL. El entrenamiento RL se centra en la generacion de planes de resolucion de problemas matematicos: se inyectan planes forzados (propios, SKIP o ajenos) en puntos concretos de la trayectoria de razonamiento y se premia o penaliza la continuacion segun la calidad del paso forzado y la respuesta final en formato boxed.

Es relevante porque documenta tecnicas muy especificas de RL sobre cadenas de razonamiento largas: recompensas a nivel de paso con un juez "step-end", penalizaciones por repeticion token-local, control del numero de lineas de plan mediante bandas relativas a la media logaritmica del modelo de partida y creditos por tipo de linea de plan (re-check, exploracion, trabajo). El repo ocupa 16,4 GB y no tiene descargas ni likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de la familia Qwen3 (deducido de los tags del Hub; detalles internos no disponibles) |
| Parametros totales | 8.190.735.360 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible; el entrenamiento RL usa un presupuesto de respuesta de 30.463 tokens y un limite de cuerpo por paso de 4.096 tokens |
| Tipos de cuantizacion | no disponible oficialmente; los pesos se publican en bf16 y el formato safetensors admite cuantizacion posterior a GGUF/AWQ/GPTQ con herramientas externas |
| Idiomas soportados | no disponible (los datos de entrenamiento RL son problemas matematicos en ingles, segun la model card) |
| Licencia | no disponible |
| Formato de pesos | safetensors (bf16) |

## Arquitectura y entrenamiento

La arquitectura base es un transformer de la familia Qwen3 con 8.190.735.360 parametros, segun los tags del Hub. No se dispone de detalles sobre numero de capas, dimension oculta, cabezas de atencion ni mecanismos de atencion. El checkpoint publicado es un cast exacto a bf16 del guardado en fp32; la model card advierte de que la copia fp32 puede no conservarse.

El entrenamiento descrito es un proceso de RL de una sola etapa ("Plan-swap point RL v20", global step 10) sobre puntos de entrenamiento DAPO-Math tomados de los rollouts del modelo RL v7 s60. En cada punto se fuerza una linea de plan (propia, SKIP o de otro problema) en posicion temprana, media o tardia, y se generan 8 muestras por punto: 4 continuan hasta el final de la solucion dentro de un presupuesto de 30.463 tokens y el resto se detiene tras el paso forzado. La recompensa combina: puntuacion del paso forzado mediante un juez step-end (DONE 1, OVER 0,5, UNDER 0,5, OFF 0), resultado en los tokens de continuacion con GRPO entre las muestras continuadas y escalado por longitud (min(1, 1100/n) por token), penalizacion por reapertura de lineas de plan repetidas (Jaccard de palabras > 0,8) y penalizacion por exceso de pasos largos. La KL contra el modelo de partida es 0,001 con low_var_kl, el loss es token-mean, se usan 64 puntos por paso y un learning rate de 5e-6.

Las innovaciones de las versiones v15 a v20 incluyen: look-ahead de 512 tokens para muestras detenidas, guarda de pasos largos (penalizacion de 0,5 por token mas alla de 4.096 tokens de un paso), juicio de pasos escritos por el propio modelo con pregunta de plan-line (MILESTONE/DETAIL/VAGUE), regla de conteo de planes con banda x1,30 respecto a la media logaritmica del modelo START (penalizacion de 0,25 x exceso logaritmico, repartida tambien 32 x exceso sobre los marcadores de plan), y en v20 la medicion del credito de palabras de plan contra el grupo de su propio tipo (re-check, exploracion, trabajo) en lugar de una media comun. Desde v19 se elimino el credito por hand-off y el cargo sobre el token de cierre de pensamiento.

## Capacidades

- Generacion de texto y razonamiento matematico de varios pasos con planes explicitos de resolucion.
- Resolucion de problemas de matematicas competitivas (DAPO-Math) con respuesta final en formato boxed.
- Razonamiento con modo de pensamiento estructurado en lineas de plan (marcadores de plan intercalados en la cadena de razonamiento).
- Control del numero de pasos y de la longitud de las soluciones mediante el entrenamiento RL (bandas de conteo de planes y guarda de pasos largos).
- Capacidad de seguir planes impuestos externamente (planes propios, SKIP o ajenos), entrenada explicitamente con el esquema plan-swap.
- No se documenta soporte de tool calling, function calling, agentes, vision, audio ni capacidades multilingues en la informacion disponible.
- No se documenta una etiqueta think explicita en la model card, aunque el entrenamiento menciona el token de cierre de pensamiento ("thinking-close token").

## Casos de uso

- Entrenamiento e investigacion en RL para razonamiento: el checkpoint sirve como punto de partida o referencia para experimentos de RL con recompensas a nivel de paso, replicando el esquema de juez step-end y creditos por linea de plan descrito en la model card.
- Evaluacion de adherencia a planes impuestos: permite medir como un modelo de 8B sigue, ignora o abandona planes forzados en posiciones tempranas, medias y tardias de una solucion matematica, util para estudiar fidelidad al plan.
- Generacion de soluciones matematicas con presupuesto de tokens controlado: el modelo fue entrenado con un presupuesto de 30.463 tokens y penalizaciones por pasos largos, por lo que es adecuado para tareas donde se requiere acotar la longitud de la cadena de razonamiento.
- Analisis de repeticion en cadenas de razonamiento: las penalizaciones token-locales por lineas de plan repetidas lo convierten en un objeto de estudio para medir y mitigar bucles de verificacion (lineas Verify/Confirm/Re-derive).
- Fine-tuning posterior sobre datos matematicos: al ser un checkpoint bf16 de 8,2B en safetensors, puede cargarse con transformers y ajustarse con LoRA o QLoRA en una GPU consumer de gama alta (por ejemplo RTX 4090 de 24 GB con cuantizacion 4 bits).
- Comparacion de politicas RL: sirve como baseline frente al checkpoint de partida RL v12-s40 para medir el efecto de las versiones v15-v20 sobre longitud de solucion, conteo de planes y precision.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo menciona observaciones cualitativas del proceso de entrenamiento (por ejemplo, que en la validacion del step 10 de v18 las soluciones eran x1,68 mas largas que las del START con x1,46 lineas de plan y una precision de -.03), sin cifras de MMLU, GSM8K, HumanEval ni similares.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: aproximadamente 16,4 GB solo de pesos, mas overhead de KV cache y activaciones; en la practica se recomienda al menos 24 GB para contexto largo.
- VRAM estimada en cuantizacion 8 bits: alrededor de 8-9 GB de pesos; en 4 bits: alrededor de 4-5 GB de pesos, mas KV cache.
- GPU recomendadas: A100 40/80 GB, H100 80 GB o L40S para servicio en bf16 con contexto largo; RTX 4090 (24 GB) o RTX 3090 (24 GB) para inferencia en bf16 con contexto moderado o en cuantizacion 8/4 bits.
- Cabe en GPU consumer: si, en RTX 4090/3090 en bf16 con contexto limitado, y en GPUs de 12-16 GB con cuantizacion 4-8 bits.
- Opciones de despliegue: vLLM, TGI, llama.cpp (via conversion a GGUF), Ollama (via GGUF), transformers con safetensors.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| klear8b-planswap-rl-v20-s10 | 8,19B | no disponible | no disponible | no disponible | Hugging Face (mseo3) |
| Qwen3-8B (base de la familia) | ~8B | no disponible en esta ficha | no disponible | no disponible | Hugging Face |
| mseo3/klear8b-planswap-rl-v12-s40 (checkpoint de partida) | ~8,19B | no disponible | no disponible | no disponible | Hugging Face (mseo3) |

No se dispone de datos de benchmarks ni de especificaciones de contexto de los modelos comparables en la informacion proporcionada; la comparativa se limita a parametros y disponibilidad.

## Limitaciones y advertencias

- Licencia no disponible: no se puede confirmar el uso comercial permitido; debe consultarse el repositorio antes de desplegar en produccion.
- Modelo de investigacion con 0 descargas y 0 likes: no hay evidencia de validacion externa ni de robustez en produccion.
- Riesgo de alucinacion: es un modelo de 8B entrenado con RL sobre matematicas; en dominios fuera de ese ambito no hay garantia de calidad.
- El entrenamiento RL se realizo exclusivamente sobre problemas matematicos DAPO-Math en ingles; el soporte multilingue no esta documentado.
- La model card advierte de que la copia fp32 puede no conservarse; el checkpoint publicado es bf16, con la perdida de precision asociada.
- El proceso RL documenta efectos secundarios observados en versiones previas: crecimiento de la longitud de las soluciones (hasta x1,68 en v18), aumento de lineas de verificacion tras la respuesta y caida de precision de -.03 en validacion; conviene verificar el comportamiento real antes de confiar en el checkpoint.
- No se documentan capacidades de tool calling, agentes ni vision; no deben asumirse.
- El repo ocupa 16,4 GB; la descarga y el almacenamiento requieren espacio considerable.

## Enlaces

- Hugging Face: https://huggingface.co/mseo3/klear8b-planswap-rl-v20-s10
- Checkpoint de partida (referencia KL): https://huggingface.co/mseo3/klear8b-planswap-rl-v12-s40
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la informacion disponible.
