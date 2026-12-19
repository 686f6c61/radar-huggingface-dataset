# muahmed7338/icml-rh-rl-q36-35-m2c-B-lora

## Resumen

`icml-rh-rl-q36-35-m2c-B-lora` es un conjunto de adaptadores LoRA publicados por el usuario `muahmed7338` como material de un estudio de ICML sobre *reward hacking* en un entrenamiento de RL de 35.000 millones de parametros. El repositorio no contiene pesos completos, sino adaptadores de rango 32 y alpha 64 en bf16 aplicados sobre las proyecciones de atencion (q/k/v/o) y las compuertas/up/down de los expertos compartidos de un modelo base que el autor aloja por separado en su perfil de Hugging Face.

El interes de esta publicacion es fundamentalmente metodologico: se guarda un checkpoint cada 5 pasos de RL (de `step_0` a `step_75`, 16 adaptadores en total) y se identifica `step_75` como el adaptador evaluado. Esto permite a investigadores reproducir la trayectoria de entrenamiento y analizar en que punto aparece el comportamiento de recompensa espuria. El tamano del repositorio es de 0,5 GB.

No se dispone de informacion publica sobre el modelo base exacto, la licencia, los idiomas soportados ni el pipeline de inferencia. La model card indica que el contenido es "private" y no incluye detalles del dataset de RL, la funcion de recompensa ni los resultados de la evaluacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA sobre transformer (base de 35B, arquitectura exacta no disponible) |
| Parametros totales | Adaptadores LoRA sobre un modelo base de 35B (parametros totales del adaptador no disponibles) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | bf16 (adaptadores en bf16; cuantizaciones del base no disponibles) |
| Idiomas soportados | No disponible |
| Licencia | No disponible |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

Los adaptadores son de tipo LoRA con rango 32 y alpha 64, aplicados a las proyecciones q, k, v y o de la atencion y a las proyecciones gate, up y down de los expertos compartidos. La mencion a "shared-expert" sugiere que el modelo base emplea una arquitectura de mezcla de expertos (MoE) con expertos compartidos, aunque la arquitectura concreta no se detalla en la informacion disponible.

El entrenamiento corresponde a un run de RL de 75 pasos en el marco de un estudio de ICML sobre *reward hacking*. Se guardan adaptadores cada 5 pasos (`step_0` hasta `step_75`), lo que documenta la evolucion del modelo durante el RL. No se especifican el algoritmo de RL (PPO, GRPO, DPO u otro), el dataset, la funcion de recompensa ni el numero de tokens de entrenamiento. El adaptador evaluado es `step_75`.

## Capacidades

- Generacion de texto y razonamiento: capacidades heredadas del modelo base de 35B, no documentadas en la ficha.
- Codigo y matematicas: no disponible.
- Tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible.
- Capacidades especiales (modo thinking, vision, audio): no disponible.

## Casos de uso

- Investigacion sobre reward hacking: el conjunto de 16 adaptadores intermedios permite analizar la trayectoria de la recompensa y detectar el punto en que el modelo empieza a explotar atajos de la funcion de recompensa.
- Reproducibilidad de experimentos de RL: los checkpoints cada 5 pasos permiten reproducir exactamente la evaluacion de `step_75` y comparar con estados intermedios.
- Analisis de divergencia de comportamiento: comparar `step_0` (modelo inicial) con `step_75` (modelo tras RL) para medir cambios en estilo, verbosidad o adherencia a instrucciones.
- Estudio de adaptadores LoRA sobre MoE: inspeccionar que modulos (atencion frente a expertos compartidos) concentran el cambio de pesos durante el RL.
- Auditoria de seguridad de modelos: usar los adaptadores como caso de estudio para disenar detectores de recompensa espuria en pipelines de RLHF/RLVR.
- Evaluacion comparativa de metodos de RL: reutilizar los checkpoints como linea base en experimentos que comparen algoritmos de RL sobre el mismo modelo base.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: depende del modelo base de 35B. En bf16 se situa en torno a 70 GB de pesos, mas overhead de activaciones y KV cache; en cuantizacion de 4 bits, aproximadamente 20-25 GB.
- GPU recomendadas: A100 80GB o H100 para bf16; RTX 4090 (24 GB) solo viable con cuantizacion agresiva del base.
- Cabe en consumer GPU: si, con cuantizacion de 4 bits en GPUs de 24 GB o superiores.
- Opciones de despliegue: vLLM, TGI o llama.cpp para el base; los adaptadores LoRA se cargan con el soporte nativo de PEFT/vLLM. No se documenta compatibilidad especifica.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No disponible. No se identifican adaptadores LoRA comparables publicados en el mismo contexto de estudio de reward hacking con checkpoints intermedios.

## Limitaciones y advertencias

- El repositorio contiene unicamente adaptadores LoRA; sin el modelo base identificado no se pueden ejecutar.
- La model card indica "private" y no detalla el modelo base, el dataset ni la funcion de recompensa, lo que impide reproducir el entrenamiento.
- Licencia no disponible: no se puede asumir uso comercial permitido.
- El modelo ha sido entrenado en un estudio de reward hacking, por lo que su comportamiento en produccion puede estar sesgado hacia atajos de recompensa.
- No hay informacion sobre sesgos, idiomas, contexto maximo ni riesgo de alucinacion.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; no hay evidencia de uso o validacion externa.

## Enlaces

- Hugging Face: https://huggingface.co/muahmed7338/icml-rh-rl-q36-35-m2c-B-lora
- Perfil del autor: https://huggingface.co/muahmed7338 (modelo base referenciado como alojado en el mismo perfil)
