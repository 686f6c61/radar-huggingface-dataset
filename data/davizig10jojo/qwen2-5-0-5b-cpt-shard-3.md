# Davizig10jojo/qwen2.5-0.5b-cpt-shard-3

## Resumen

qwen2.5-0.5b-cpt-shard-3 es un checkpoint intermedio de un entrenamiento por continuacion (continual pre-training, CPT) sobre el modelo base Qwen2.5-0.5B de Alibaba, orientado a adaptar el modelo al portugues de Brasil. Lo publica el usuario Davizig10jojo y se trata de la tercera "fatia" (shard) de una secuencia de entrenamiento planificada para alcanzar unos 500 millones de tokens en total, con un objetivo de unos 12 shards. No es un modelo final ni un modelo instruido: es un punto de retomada para el siguiente tramo del CPT.

El modelo conserva la arquitectura transformer decoder-only de Qwen2.5-0.5B, con 494.032.768 parametros reales en pesos float32, y una licencia Apache-2.0 heredada del modelo base. Su relevancia es acotada: sirve como evidencia de un proceso de adaptacion linguistica incremental y como base para quien quiera continuar el entrenamiento o evaluar el efecto parcial del CPT en portugues. Al estar a mitad de la secuencia de shards, no debe considerarse un modelo listo para produccion.

La ficha se basa exclusivamente en la informacion disponible en Hugging Face y en la model card del autor, por lo que muchos datos tecnicos (contexto, cuantizaciones, benchmarks) no estan publicados y se indican como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Qwen2), causal-lm |
| Parametros totales | 494.032.768 (494M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en float32) |
| Idiomas soportados | Portugues (pt), portugues de Brasil segun la model card |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (float32) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen2.5-0.5B, un transformer decoder-only causal con atencion estandar de la familia Qwen2. Sobre esa base se aplica un continual pre-training en portugues de Brasil, ejecutado en Kaggle con una sola GPU mediante Unsloth (notebook `davirediske/cpt-qwen2-5-0-5b-pt-br`, version v13). El shard 3 retoma desde el checkpoint `Davizig10jojo/qwen2.5-0.5b-cpt-shard-2` y esta pensado para encadenar con el shard 4 mediante `RESUME_FROM` y `START_SHARD=4`.

Segun la model card, la fatia nominal era de 25M tokens, pero los shards anteriores rindieron unos 41-43M tokens reales, de modo que la meta de 500M tokens se alcanzaria en torno a 12 shards. En este shard concreto se procesaron 39,6M tokens en 12.649 segundos, con una loss en el holdout que paso de 2,4527 a 2,4519. No se documentan tecnicas adicionales como RLHF, DPO, decodificacion especulativa ni atencion lineal; el proceso es CPT puro sobre un modelo base.

## Capacidades

- Generacion de texto autoregresiva y completado de texto, propia de un modelo base causal-lm.
- No es un modelo instruido: no mantiene conversaciones ni sigue instrucciones de forma fiable.
- Adaptacion parcial al portugues de Brasil por efecto del CPT, aunque al ser un shard intermedio la adaptacion es incompleta.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: la model card declara solo portugues (pt); el resto de idiomas heredados de Qwen2.5-0.5B no se documenta en esta ficha.
- Capacidades especiales (vision, audio, thinking mode): no disponibles.

## Casos de uso

- Continuacion del propio entrenamiento CPT: el caso principal es retomar desde este checkpoint con `RESUME_FROM="Davizig10jojo/qwen2.5-0.5b-cpt-shard-3"` y `START_SHARD=4` para seguir acumulando tokens en portugues.
- Investigacion sobre adaptacion linguistica incremental: permite medir como evoluciona la loss en holdout entre shards consecutivos y estudiar el efecto de cada tramo de CPT.
- Generacion de texto en portugues de Brasil en tareas de completado: util para prototipos de autocompletado o generacion libre donde no se requiera seguir instrucciones.
- Experimentos de bajo coste en una sola GPU: con 494M parametros y pesos float32, cabe en entornos modestos y en notebooks tipo Kaggle, lo que facilita reproducir el pipeline.
- Base para fine-tuning posterior: al ser un modelo base con licencia Apache-2.0, puede servir de punto de partida para tareas especificas en portugues antes de llegar al modelo final.
- Evaluacion comparativa de checkpoints intermedios: util para analizar el impacto del CPT en metricas de perplejidad o calidad de texto frente a Qwen2.5-0.5B original.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El unico dato de rendimiento reportado es la loss en holdout del propio entrenamiento: 2,4527 antes y 2,4519 despues de procesar 39,6M tokens en 12.649 segundos.

## Requisitos de hardware

- VRAM estimada para inferencia en float32: en torno a 2 GB solo para pesos (494M parametros x 4 bytes), mas overhead de activaciones y contexto.
- VRAM estimada en cuantizaciones de 8 o 4 bits: no disponible, ya que no se publican versiones cuantizadas; en teoria cabria en menos de 1 GB con cuantizacion agresiva.
- GPU recomendadas: cualquier GPU consumer con 4 GB o mas de VRAM deberia bastar para inferencia en float32; el entrenamiento se realizo en una unica GPU en Kaggle.
- Cabe en GPU consumer: si, previsiblemente en tarjetas como RTX 3060, RTX 4060 o superiores, aunque no se documenta oficialmente.
- Opciones de despliegue: no disponible en la model card; al ser safetensors de la familia Qwen2, seria compatible con frameworks habituales como transformers, vLLM o llama.cpp previa conversion, sin confirmacion del autor.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Estado |
|---|---|---|---|---|
| qwen2.5-0.5b-cpt-shard-3 | 494M | no disponible | Apache-2.0 | Checkpoint intermedio de CPT en pt-BR |
| Qwen/Qwen2.5-0.5B | 494M | no disponible en esta ficha | Apache-2.0 | Modelo base original, multilingue |
| Davizig10jojo/qwen2.5-0.5b-cpt-shard-2 | 494M | no disponible | Apache-2.0 | Shard previo de la misma secuencia |
| Shards posteriores (4 y siguientes) | 494M | no disponible | Apache-2.0 | No disponibles en la informacion proporcionada |

La comparativa se limita a los checkpoints de la misma secuencia y al modelo base, ya que no se dispone de datos de benchmarks ni de modelos alternativos evaluados en la informacion proporcionada.

## Limitaciones y advertencias

- Es un checkpoint intermedio de una secuencia de CPT: no representa el modelo final y su adaptacion al portugues es parcial.
- Modelo base no instruido: no sigue instrucciones ni mantiene dialogos de forma fiable; usarlo como asistente daria resultados pobres.
- Riesgo de alucinacion y de texto incoherente, especialmente por el estado temprano del entrenamiento y el tamano reducido del modelo.
- Sesgos: no documentados por el autor; al heredar de Qwen2.5-0.5B y entrenarse sobre un corpus de portugues no descrito, pueden persistir sesgos del modelo base y del dataset.
- Limitaciones de idioma: la model card solo declara portugues (pt); el rendimiento en otros idiomas no esta documentado.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero el autor no ofrece garantias ni documenta el origen del corpus de CPT, lo que conviene verificar antes de un uso en produccion.
- No apto para produccion: sin benchmarks, sin cuantizaciones publicadas y sin pipeline declarado, no hay evidencia de calidad suficiente para desplegarlo en un entorno real.
- El repositorio tiene 0 descargas y 0 likes, por lo que no hay validacion externa de su comportamiento.

## Enlaces

- Hugging Face: https://huggingface.co/Davizig10jojo/qwen2.5-0.5b-cpt-shard-3
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-0.5B
- Checkpoint previo: https://huggingface.co/Davizig10jojo/qwen2.5-0.5b-cpt-shard-2
- Notebook de entrenamiento (mencionado en la model card): `davirediske/cpt-qwen2-5-0-5b-pt-br` en Kaggle (v13)
