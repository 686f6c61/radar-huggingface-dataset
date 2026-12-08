# mseo3/klear8b-planswap-rfdpo-v1-s120

## Resumen

klear8b-planswap-rfdpo-v1-s120 es un modelo de lenguaje de 8.190.735.360 parametros (aproximadamente 8,2 mil millones) publicado por el usuario mseo3 en Hugging Face. Se trata de una copia en bf16 (cast exacto) del checkpoint fusionado de un entrenamiento FSDP en el paso 120 de un total de 134, es decir, un modelo que no ha completado su ciclo de entrenamiento. El nombre y la model card indican que deriva de la familia Qwen3 y que ha pasado por un proceso de DPO (Direct Preference Optimization) orientado a corregir repeticiones, denominado "Repeat-fix DPO v1".

El modelo parte de un checkpoint previo de aprendizaje por refuerzo (RL v7 s60, identificado como mseo3/klear8b-planswap-rl-v7-s60) y aplica preferencias construidas a partir de las propias rollouts de entrenamiento DAPO-Math de ese checkpoint, sin datos de evaluacion ni ground truth. El entrenamiento se centra en pares de comportamiento de tipo stop, continue, verify-once y re-open, con la perdida calculada unicamente sobre el token de frontera y la linea de plan.

La relevancia de este modelo es limitada y de nicho: se trata de un artefacto de investigacion intermedio, con cero descargas y cero likes en el momento de la consulta, sin licencia ni idiomas declarados y sin pipeline definido. Resulta util como referencia para quienes sigan la linea de experimentos de mseo3 sobre plan-swapping y correccion de repeticiones, pero no es un modelo pensado para produccion ni para uso general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Qwen3, segun tags; detalles no disponibles) |
| Parametros totales | 8.190.735.360 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en bf16) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna mas alla de la etiqueta "qwen3" y del hecho de que los pesos se publican como un cast exacto en bf16 de un guardado FSDP fusionado. No se especifican numero de capas, dimensiones ocultas, mecanismo de atencion ni si incorpora innovaciones como atencion lineal o decodificacion especulativa. El tamano del repositorio (16,4 GB) es coherente con un modelo denso de unos 8,2 mil millones de parametros en bf16.

El entrenamiento descrito en la model card es un DPO de correccion de repeticiones ("Repeat-fix DPO v1", fechado el 2026-12-07). La inicializacion y la referencia son el checkpoint RL v7 s60 (mseo3/klear8b-planswap-rl-v7-s60, commit 59081efa). Los pares de preferencia se generan a partir de las propias rollouts de entrenamiento DAPO-Math del checkpoint v7 s60, sin usar datos de evaluacion ni ground truth, y cubren cuatro tipos de comportamiento: stop, continue, verify-once y re-open, bajo reglas fechadas el 12-03. La perdida se aplica solo sobre el token de frontera y la linea de plan. Los hiperparametros declarados son beta 2.0, learning rate 1e-6 y 32 pares por paso, con un fichero de entrenamiento cuyo md5 es 5937c84d. No se indica el volumen total de tokens ni la composicion del dataset mas alla de esta descripcion.

## Capacidades

- Generacion de texto y razonamiento: el modelo hereda las capacidades del checkpoint Qwen3 subyacente, aunque no se documentan explicitamente.
- Razonamiento matematico: el entrenamiento DPO se construye sobre rollouts de DAPO-Math, lo que sugiere especial atencion a tareas matematicas y a la gestion de pasos de plan.
- Control de repeticiones: el objetivo declarado del DPO es corregir comportamientos repetitivos mediante pares stop/continue/verify-once/re-open.
- Gestion de planes: el nombre "planswap" y la perdida sobre la linea de plan indican un enfasis en la planificacion multi-paso.
- Tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no documentado, aunque el enfasis en planes y verificacion sugiere orientacion a flujos multi-paso.
- Capacidades multilingues: no disponible.
- Capacidades especiales (modo thinking, vision, audio): no disponible.

## Casos de uso

- Investigacion sobre correccion de repeticiones: el modelo sirve como punto de comparacion para estudiar si el DPO sobre tokens de frontera reduce bucles repetitivos en generacion de texto largo.
- Experimentos de planificacion multi-paso: util para evaluar como un modelo entrenado con perdida sobre la linea de plan gestiona la transicion entre pasos y la verificacion de resultados intermedios.
- Reproduccion de experimentos de RL y DPO: al estar documentados los hiperparametros (beta 2.0, lr 1e-6, 32 pares/paso) y el md5 del fichero de entrenamiento, permite replicar el pipeline sobre el checkpoint base.
- Analisis de razonamiento matematico: dado que los pares provienen de rollouts DAPO-Math, puede usarse para inspeccionar como el modelo decide detenerse o continuar en cadenas de razonamiento matematico.
- Estudio de checkpoints intermedios: al ser el paso 120 de 134, permite analizar la evolucion del entrenamiento y comparar con el checkpoint final.
- Base para fine-tuning posterior: un investigador puede partir de estos pesos en bf16 para aplicar tecnicas adicionales de alineamiento o correccion de comportamiento.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: aproximadamente 16,4 GB solo para pesos, mas overhead de activaciones y cache KV; en la practica se recomienda al menos 24 GB.
- VRAM estimada en cuantizacion de 8 bits: en torno a 8-9 GB para pesos, aunque no se han publicado versiones cuantizadas.
- VRAM estimada en cuantizacion de 4 bits: en torno a 4-5 GB para pesos, no disponible en el repositorio.
- GPU recomendadas: A100 40/80 GB, H100, L40S o RTX 4090 (24 GB) para bf16; GPUs consumer de 16 GB requeririan cuantizacion.
- Cabe en GPU consumer: si, en RTX 4090 en bf16 con margen ajustado; en GPUs de 16 GB solo mediante cuantizacion.
- Opciones de despliegue: vLLM, TGI, llama.cpp u Ollama, siempre que se genere una conversion a GGUF (no incluida en el repositorio).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| klear8b-planswap-rfdpo-v1-s120 | 8,19 B | no disponible | no disponible | Hugging Face (repo publico) |
| Qwen3-8B (referencia de familia) | ~8 B | no disponible en esta ficha | no disponible en esta ficha | Hugging Face |
| Checkpoint base RL v7 s60 (mseo3) | ~8 B | no disponible | no disponible | Hugging Face |

No se dispone de datos de rendimiento comparativo entre estos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- Checkpoint intermedio: es el paso 120 de 134, por lo que no representa el estado final del entrenamiento.
- Sin licencia declarada: no se especifica licencia, lo que impide determinar si el uso comercial esta permitido; debe contactarse con el autor antes de cualquier uso en produccion.
- Sin idiomas declarados: se desconoce el soporte multilingue real.
- Sin pipeline definido: la plataforma no asigna tarea, lo que complica su uso directo en herramientas estandar.
- Riesgo de alucinacion: no se han publicado evaluaciones de fidelidad; al derivar de un proceso DPO sobre rollouts propios, el riesgo es desconocido.
- Sesgos: no documentados; al no haber datos de evaluacion ni ground truth en la construccion de pares, los sesgos del checkpoint base persisten sin control adicional.
- Uso experimental: cero descargas y cero likes indican ausencia de validacion por la comunidad.
- Perdida restringida: al calcularse solo sobre el token de frontera y la linea de plan, el efecto del DPO sobre el resto de la generacion es limitado y no garantiza una mejora general.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mseo3/klear8b-planswap-rfdpo-v1-s120
- Checkpoint base RL v7 s60: https://huggingface.co/mseo3/klear8b-planswap-rl-v7-s60
- Commit del checkpoint base: 59081efa (referenciado en la model card)
