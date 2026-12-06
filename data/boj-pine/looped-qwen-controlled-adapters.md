# boj-pine/looped-qwen-controlled-adapters

## Resumen

Looped Qwen controlled adapters es un conjunto de checkpoints de adaptadores LoRA publicados por el usuario boj-pine para reproducir un experimento controlado sobre adaptadores en bucle (looped adapters) aplicados a modelos de la familia Qwen. No es un modelo completo, sino una coleccion de adaptadores entrenados que deben cargarse sobre los modelos base indicados (Qwen3.5-35B-A3B, Qwen3.6-35B-A3B, Qwen3-30B-A3B, Qwen4-35B-A3B, entre otros) mediante el codigo del repositorio GitHub asociado.

El objetivo del experimento es medir si un adaptador pequeno con un mecanismo de bucle (reutilizacion iterativa de capas o del adaptador) reduce el numero de tokens de razonamiento ("pensar menos") en comparacion con un fine-tune gemelo sin bucle. El hallazgo declarado por el autor es que el bucle reduce el pensamiento en Qwen3.5-35B y Qwen3.6-35B, no lo hace en Qwen4-35B y nunca mejora la precision.

La relevancia es metodologica: se trata de un artefacto de investigacion reproducible con pares controlados (adaptador con bucle frente a gemelo sin bucle, multiples semillas) mas que de un modelo listo para produccion. La licencia es MIT y los adaptadores se distribuyen en formato safetensors.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptadores LoRA sobre transformers de la familia Qwen (incluye variantes MoE como Qwen3.6-35B-A3B y Qwen3-Next-80B-A3B); el adaptador incorpora un mecanismo de bucle |
| Parametros totales | no disponible (depende del modelo base; los adaptadores son un subconjunto de parametros) |
| Parametros activos | no disponible (los modelos base MoE citados son A3B, es decir, aproximadamente 3B activos, pero el repositorio no publica el desglose de los adaptadores) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible para los adaptadores; los modelos base se entrenaron en 8-bit MLX (Qwen3.x) y FP8 con PyTorch/vLLM (Qwen4) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (checkpoints `.safetensors` con `.json` de configuracion asociado) |

## Arquitectura y entrenamiento

El repositorio contiene exclusivamente adaptadores LoRA entrenados sobre modelos Qwen de distintos tamanos y generaciones. La innovacion experimental es el "bucle": una modificacion del adaptador que reutiliza su computo de forma iterativa, comparada contra un gemelo control (`ctrl`) identico pero sin bucle. Los pares se entrenan con varias semillas (0-4 en Qwen3.6-35B-A3B, 0-1 en el resto) para permitir comparaciones estadisticas.

El entrenamiento se realizo sobre Qwen3.6-35B-A3B en 8-bit con MLX y sobre Qwen4-35B-A3B en FP8 con PyTorch/vLLM. Ademas de la receta original, el repositorio incluye variantes de diseno: una puerta por token (`glm`), una receta "open channel" (`oc`) y la receta original con conectores open-channel (`ocl`). Los checkpoints finales son `ckpt_600.safetensors` para las ejecuciones Qwen3.x y `ckpt_best.safetensors` (menor perdida en held-out) para Qwen4. No se detallan en la informacion disponible el volumen de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO.

## Capacidades

- El artefacto no es un modelo autonomo: sus capacidades son las del modelo base sobre el que se carga cada adaptador.
- Modificacion del comportamiento de razonamiento: el bucle reduce el numero de tokens de pensamiento en Qwen3.5-35B y Qwen3.6-35B segun el autor.
- Pares controlados para ablacion: cada adaptador con bucle tiene su gemelo sin bucle con la misma semilla.
- Multiples recetas: bucle original, puerta por token, open channel y conectores open-channel.
- Cobertura de varios modelos base: Qwen3-30B-A3B, Qwen3.8-27B, Qwen3.5-9B, Qwen3.5-35B-A3B, Qwen3.6-35B-A3B, Qwen3-Next-80B-A3B, Qwen4-35B-A3B y gpt-oss-20b.
- No se documentan en la informacion disponible capacidades de tool calling, agentes, vision, audio ni soporte multilingue especifico de los adaptadores.

## Casos de uso

- Reproduccion de investigacion: cargar los pares bucle/control sobre el modelo base indicado y replicar las metricas de tokens de razonamiento y precision del articulo del repositorio GitHub.
- Ablacion de mecanismos de bucle: comparar `runs/v3_a3b_loop_sK` frente a `runs/v3_a3b_ctrl_sK` con la misma semilla para aislar el efecto del bucle del de un fine-tune equivalente.
- Estudio de eficiencia en razonamiento: medir la reduccion de tokens de pensamiento en Qwen3.5-35B y Qwen3.6-35B y verificar la ausencia de mejora en precision reportada por el autor.
- Extension a nuevos modelos base: reutilizar la receta y el codigo del repositorio para entrenar adaptadores bucle/control sobre otros transformers.
- Comparacion de recetas de adaptador: evaluar la puerta por token (`glm`) y la receta open channel (`oc`, `ocl`) frente a la receta original sobre el mismo modelo base.
- Analisis de transferencia entre generaciones: contrastar el efecto del bucle en Qwen3.5/Qwen3.6 frente a Qwen4-35B-A3B usando los runs `q4c_*`.
- Docencia y formacion: usar los pares controlados como ejemplo reproducible de diseno experimental con semillas multiples en fine-tuning de LLM.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El unico resultado declarado es cualitativo: el bucle reduce el pensamiento en Qwen3.5-35B y Qwen3.6-35B, no en Qwen4-35B, y nunca mejora la precision. Las salidas por problema y las metricas completas estan en el repositorio GitHub, no en la model card.

## Requisitos de hardware

- VRAM: no disponible para los adaptadores; dependera del modelo base. Qwen3.6-35B-A3B en 8-bit MLX y Qwen4-35B-A3B en FP8 requieren GPUs de alta gama (clase A100/H100 o equivalentes con memoria suficiente para el modelo base cuantizado).
- GPU recomendadas: no disponible en la informacion; por el tamano de los modelos base (hasta 80B-A3B) se necesita hardware de datacenter para la mayoria de runs.
- Consumer GPU: no confirmado; los modelos base de 27B-80B no caben en GPUs consumer tipicas sin cuantizacion agresiva, y los adaptadores no se han validado en ese escenario.
- Despliegue: MLX para los runs Qwen3.x en 8-bit y PyTorch/vLLM para Qwen4 en FP8, segun el autor; los adaptadores se cargan con el codigo del repositorio GitHub.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Looped Qwen controlled adapters | Adaptadores LoRA de investigacion | no disponible | no disponible | MIT | Hugging Face (0 descargas) |
| jasontitus/loopedqwen | Codigo y modelo de bucle original | no disponible | no disponible | MIT | GitHub |
| jasontitus/loopedqwen-next | Codigo y modelo de bucle (siguiente version) | no disponible | no disponible | MIT | GitHub |
| Modelos base Qwen citados (Qwen3.6-35B-A3B, Qwen4-35B-A3B, etc.) | LLM completos | 35B-A3B y otros | no disponible | segun Qwen | Hugging Face |

## Limitaciones y advertencias

- No es un modelo autonomo: sin el codigo del repositorio GitHub y el modelo base correcto, los checkpoints no son utilizables.
- El autor declara que el bucle nunca mejoro la precision; el beneficio es solo de reduccion de tokens de razonamiento y solo en dos generaciones de Qwen.
- El efecto no se reproduce en Qwen4-35B-A3B, lo que limita la generalizacion del hallazgo.
- Repositorio con 0 descargas y 0 likes: sin validacion externa ni adopcion conocida.
- No se documentan sesgos, tasas de alucinacion ni evaluaciones de seguridad; estos dependen del modelo base.
- Idiomas soportados no disponibles; no se garantiza comportamiento multilingue mas alla del modelo base.
- Los runs Qwen3.x usan 8-bit MLX y Qwen4 usa FP8: los resultados pueden no transferirse a otras precisiones o backends.
- Licencia MIT permite uso comercial del adaptador, pero el uso del modelo base queda sujeto a la licencia de Qwen correspondiente.
- Fechas de creacion y actualizacion del repositorio (2026-12-06) y nombres de modelos (Qwen3.5, Qwen3.6, Qwen4) no verificables de forma independiente en la informacion disponible.

## Enlaces

- Hugging Face: https://huggingface.co/boj-pine/looped-qwen-controlled-adapters
- Repositorio del experimento: https://github.com/bojieli/looped-qwen-controlled
- Codigo base (loopedqwen): https://github.com/jasontitus/loopedqwen
- Codigo base (loopedqwen-next): https://github.com/jasontitus/loopedqwen-next
