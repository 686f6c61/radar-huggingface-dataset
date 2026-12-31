# chomeed/maniskill3_lift_peg_upright

## Resumen

`chomeed/maniskill3_lift_peg_upright` es un paquete de artefactos para la tarea robótica LiftPegUpright del benchmark ManiSkill3, publicado por el autor `chomeed` como material complementario del artículo *Online Robot Policy Refinement via Dynamics–Value Decomposition* (DVD), aceptado en ICLR 2027. No es un modelo de lenguaje: es un conjunto de políticas robóticas, datos de demostración, modelos de dinámica, modelos de valor y adaptadores de recompensa entrenados con aprendizaje por refuerzo e imitación sobre un simulador físico.

El repositorio contiene 13 GB repartidos en seis bloques funcionales: 1.200 demostraciones en formato LeRobot dataset v3.0, una política base congelada de tipo flow-matching (DiT multi-tarea) que propone chunks de 8 acciones, un modelo de dinámica basado en Transformer sobre características congeladas de DINOv2-S/14, un ensamble de tres modelos de valor con lectura por atención multi-query, un adaptador LoRA de RoboMeter-4B que etiqueta el progreso de cada rollout, y varias políticas refinadas mediante RL online (DICE-RL con DVD, DSRL y baselines Direct-Q).

Su relevancia es metodológica: DVD propone refinar una política de imitación congelada mediante RL online sin Q-function, puntuando cada chunk de acciones por predicción del siguiente estado latente con un modelo de dinámica y su evaluación con un modelo de valor. El repositorio permite reproducir la comparativa completa de métodos y semillas, aunque solo incluye una ejecución DICE-RL+DVD de LiftPegUpright (seed 43, 600k pasos de entorno). El resto de ejecuciones se quedó en otro cluster y no está publicado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Paquete multi-componente: política flow-matching DiT, Transformer de dinámica sobre DINOv2-S/14, ensamble de 3 modelos de valor con atención multi-query, adaptador LoRA sobre RoboMeter-4B |
| Parametros totales | No disponible de forma agregada. Componentes: base_policy 1,00 GB; dynamics 0,06 GB; value 0,03 GB; RoboMeter+LoRA 9,44 GB; refined_policies 0,49 GB; demos 1,98 GB |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible. Los chunks de acción son de 8 pasos; el modelo de dinámica predice 8 pasos hacia delante |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible (no es un modelo de lenguaje) |
| Licencia | No disponible |
| Formato de pesos | `safetensors` (según etiquetas del repo), `.pt`, `.json` de configuración, `.zip` (DSRL), LoRA adapter y modelo fusionado para RoboMeter |

## Arquitectura y entrenamiento

La política base (`base_policy/`) es un DiT multi-tarea de flow-matching entrenado por imitación sobre las 1.200 demostraciones (204.782 fotogramas a 20 Hz con dos cámaras de 224×224) durante 10.000 pasos. Produce chunks de 8 acciones. El modelo de dinámica (`dynamics/`) es un Transformer que opera sobre características congeladas de parches de DINOv2-S/14 de las dos cámaras: dado un chunk de acciones, predice las características visuales y la propiocepción a 8 pasos de distancia. El modelo de valor (`value/`) es un ensamble de tres redes con una lectura de atención de 4 queries por cámara. RoboMeter-4B se ajusta con LoRA sobre la tarea durante 1.000 pasos para etiquetar el progreso de cada fotograma de rollout; la variante `failure_cut` corta los rollouts fallidos en el punto en que el fallo se vuelve irreversible antes del ajuste.

El refinamiento viene dado por DVD: sin Q-function, la puntuación de un chunk de acciones se obtiene prediciendo el siguiente estado latente con el modelo de dinámica y evaluándolo con el modelo de valor. El papel del artículo es refinar una política de imitación congelada mediante RL online (DICE-RL+DVD) y compararla con baselines Direct-Q que usan solo la política base. No consta uso de RLHF ni DPO; el único ajuste supervisado adicional es el LoRA de RoboMeter para etiquetado de progreso.

## Capacidades

- Generación de chunks de acción de 8 pasos para un brazo robótico en la tarea LiftPegUpright del simulador ManiSkill3.
- Política multi-tarea en la fase base (DiT multi-tarea), aunque este repositorio solo incluye la tarea LiftPegUpright.
- Predicción de dinámica latente a 8 pasos vista sobre características DINOv2-S/14 de dos cámaras.
- Estimación de valor para seleccionar entre chunks de acciones (lectura por atención de 4 queries por cámara, ensamble de 3 redes).
- Etiquetado de progreso de tarea sobre fotogramas de rollout con RoboMeter-4B ajustado con LoRA.
- Políticas refinadas con RL online: DICE-RL+DVD, DSRL y baselines Direct-Q, con configuraciones de método, evaluador y semilla.
- No soporta tool calling, agentes en el sentido de LLM, generación de texto, visión general ni audio.

## Casos de uso

- Reproducción del artículo DVD: el repositorio contiene los artefactos exactos de la ejecución principal (DICE-RL+DVD, seed 43, 600k pasos de entorno), con los configs de cada ejecución, para replicar la curva de refinamiento.
- Evaluación comparativa de métodos de refinamiento: sirve para confrontar DICE-RL+DVD frente a DSRL y frente a baselines Direct-Q entrenados sobre la misma política base y con los mismos evaluadores.
- Ablación de inicialización del modelo de valor: los modelos `mc_return` y `robometer_progress` permiten comparar inicializar el valor con retornos Monte Carlo frente a etiquetas de progreso de RoboMeter.
- Estudio de modelos de dinámica en robótica: el Transformer sobre características DINOv2-S/14 sirve como punto de partida para experimentar con predictores de estado latente en tareas de manipulación.
- Investigación en uso de modelos de recompensa de progreso: el adaptador LoRA de RoboMeter-4B (`failure_cut`) puede reutilizarse para etiquetar rollouts de otras tareas del simulador.
- Integración en código de robótica: el script `scripts/fetch_assets.sh --task lift_peg --with refined` deja cada componente en la ruta esperada por el código, lo que facilita lanzar entrenamientos desde cero.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye tablas de tasas de éxito ni comparativas numéricas entre métodos; solo describe qué método usa qué componente.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. La política base ocupa 1,00 GB en disco, el modelo de dinámica 0,06 GB y el modelo de valor 0,03 GB, pero la model card no desglosa qué fracción es de parámetros y qué fracción es de optimizador.
- GPU recomendadas: no disponibles. El repositorio se describe como material de investigación para simulación, no como un artefacto de despliegue.
- ¿Cabe en GPU consumer? El tamaño de los componentes de política, dinámica y valor sugiere que cabe en GPU consumer, pero no hay confirmación en la model card.
- Opciones de despliegue: las del código del proyecto en `github.com/chomeed/dvd`, con el script de descarga `scripts/fetch_assets.sh`. No constan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.
- Para RoboMeter-4B (9,44 GB de pesos en el repo) se requiere una GPU con VRAM suficiente para un modelo de 4B en precisión bf16 o fp16; no se especifican valores concretos.

## Comparativa con modelos similares

No disponible. La model card no lista políticas robóticas alternativas de referencia; solo describe las variantes internas del propio repositorio (DICE-RL+DVD, DSRL y Direct-Q).

## Limitaciones y advertencias

- Solo hay ejecución DICE-RL+DVD de LiftPegUpright (seed 43, 600k pasos). Las demás ejecuciones de lift peg se entrenaron en otro cluster y no está aquí.
- No se incluyen replay buffers ni checkpoints intermedios, por lo que no se puede reanudar el entrenamiento ni auditar la curva completa.
- Faltan los encoders congelados DINOv2-S/14 y CLIP ViT-B/16 y la base de RoboMeter-4B, que provienen de sus releases originales.
- La tarea es LiftPegUpright en ManiSkill3 (simulación); no hay garantía de transferencia directa a un robot físico.
- No consta licencia explícita: antes de uso comercial o redistribución hay que contactar con el autor.
- No hay datos de sesgos ni de alucinación porque no es un modelo de lenguaje.
- No hay información sobre cuantización; el despliegue en hardware con VRAM limitada no está probado en la documentación.

## Enlaces

- Repositorio de Hugging Face: https://huggingface.co/chomeed/maniskill3_lift_peg_upright
- Código: https://github.com/chomeed/dvd
- Colección DVD (otras tareas): https://huggingface.co/collections/chomeed/dvd-6acf4093c7708d288bf0c223
