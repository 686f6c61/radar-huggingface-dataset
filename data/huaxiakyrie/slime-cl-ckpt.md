# huaXiaKyrie/slime-cl-ckpt

## Resumen

`slime-cl-ckpt` es un archivo curado de checkpoints de investigación publicado por el usuario huaXiaKyrie en Hugging Face. No es un modelo único, sino una colección de pesos y resultados experimentales generados con el framework `slime` sobre modelos base de la familia Qwen3 (`Qwen3-4B-Base`, `Qwen3-8B-Base` y `Qwen3.5-9B-Base`). La colección cubre tres líneas de trabajo: aprendizaje por refuerzo (RL) sobre OpenThoughts-Math-30k, aprendizaje continuo (continual learning) sobre el benchmark TRACE y experimentos de inyección de conocimiento y olvido con SimpleQA.

El repositorio ocupa 62,8 GB (el autor declara 226,72 GiB y 15.434 ficheros en el conjunto completo) y está organizado en directorios por familia de tarea, modelo base, experimento y método de entrenamiento (Full, LiT y LoRA). Su relevancia es metodológica: documenta sistemáticamente barridos de hiperparámetros, presupuestos de actualización y comparativas entre ajuste completo, actualizaciones dispersas (LiT) y adaptadores LoRA, con tablas de resultados en CSV/JSON/PDF por cada experimento.

El modelo base subyacente es Qwen3, un transformer denso de 4B, 8B o 9B parámetros según la variante. La licencia declarada es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Qwen3 / Qwen3.5, denso) |
| Parametros totales | 4B, 8B o 9B segun el modelo base del checkpoint |
| Parametros activos | no disponible (modelos densos, no MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos almacenados en BF16 para Full; adaptadores en safetensors) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (BF16 para Full; coordenadas dispersas + valores para LiT; PEFT para LoRA) |

## Arquitectura y entrenamiento

Los checkpoints se construyen sobre modelos base densos de la familia Qwen3 (4B, 8B y 9B). El entrenamiento se realiza con el framework `slime` (repositorio `kyrieLei/slime`) e incluye tres metodologías: ajuste completo (Full), actualizaciones dispersas por coordenadas denominadas LiT (sparse fine-tuning) y adaptadores LoRA estándar en formato PEFT.

Los experimentos de RL se ejecutan sobre OpenThoughts-Math-30k con los algoritmos GRPO y DAPO. Los experimentos de aprendizaje continuo cubren el benchmark TRACE (8 tareas y configuraciones de geometría local de 4 tareas), con barridos de presupuesto de actualización (de 0,00001 % a 50 %), barridos de learning rate (7 valores) y experimentos de merging de modelos sobre SNLI, MNLI, QNLI y SciTail. La línea de inyección de conocimiento y olvido usa SimpleQA, incluyendo entrenamiento continuo en 4 chunks y evaluación de olvido tras pasar a TRACE. No se detallan en la información disponible el número de tokens de entrenamiento ni la composición exacta de los datasets más allá de los nombres citados.

## Capacidades

- Generación de texto y razonamiento matemático, heredados del modelo base Qwen3 y reforzados en los checkpoints de RL sobre OpenThoughts-Math-30k.
- Evaluación de aprendizaje continuo y retención de conocimiento en tareas de clasificación NLI (SNLI, MNLI, QNLI) y SciTail.
- Inyección de conocimiento factual y medición de olvido con SimpleQA.
- Soporte de tres formatos de checkpoint: Full (BF16), LiT (actualizaciones dispersas reconstruibles sobre el modelo base) y LoRA (PEFT).
- Capacidades de tool calling, agentes, visión o audio: no disponibles en la información proporcionada (no se documentan para estos checkpoints).

## Casos de uso

- Investigación en aprendizaje continuo: reproducir los barridos de presupuesto y learning rate sobre TRACE para estudiar el compromiso entre retención y plasticidad en modelos Qwen3 de 4B a 9B.
- Estudio de métodos de RL para matemáticas: utilizar los checkpoints GRPO y DAPO entrenados sobre OpenThoughts-Math-30k como línea base en experimentos de razonamiento matemático.
- Comparativa de eficiencia de fine-tuning: contrastar Full frente a LiT y LoRA usando los mismos modelos base y tareas, con tablas de resultados ya publicadas en CSV/JSON.
- Análisis de olvido catastrófico: emplear los checkpoints de SimpleQA y la transición SimpleQA-100 a TRACE para medir cuánto conocimiento factual se pierde tras el entrenamiento continuo.
- Merging de modelos: reutilizar los checkpoints de merging sobre SNLI/MNLI/QNLI/SciTail para evaluar técnicas de combinación de adaptadores.
- Desarrollo de herramientas de reconstrucción: integrar los scripts `trace_compact_checkpoints.py` y `delta_rl.py` en pipelines propios para recomponer checkpoints LiT sobre los modelos base de Qwen.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El autor indica que cada directorio de experimento incluye tablas cuantitativas propias en formato CSV, JSON y PDF, pero los valores concretos no aparecen en la información proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; como referencia, un modelo denso de 4B en BF16 requiere aproximadamente 8 GB de VRAM, uno de 8B unos 16 GB y uno de 9B unos 18 GB, sin contar la caché KV.
- GPU recomendadas: no disponible en la información proporcionada. Por tamaño, caben en RTX 4090 (24 GB) en BF16 para las variantes de 4B y 8B; las de 9B requerirían cuantización o GPUs de mayor memoria.
- Cabe en GPU de consumo: previsiblemente sí para las variantes de 4B y 8B, aunque el autor no lo documenta.
- Opciones de despliegue: no disponible. Los checkpoints Full son safetensors BF16 compatibles con frameworks estándar de Hugging Face; los LoRA se cargan con `peft`; los LiT requieren los scripts de reconstrucción de `kyrieLei/slime`.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| `slime-cl-ckpt` (Qwen3-4B/8B/9B) | 4B, 8B, 9B | no disponible | Apache 2.0 | Hugging Face (huaXiaKyrie) |
| `Qwen/Qwen3-4B-Base` | 4B | no disponible | Apache 2.0 | Hugging Face (Qwen) |
| `Qwen/Qwen3-8B-Base` | 8B | no disponible | Apache 2.0 | Hugging Face (Qwen) |
| `Qwen/Qwen3.5-9B-Base` | 9B | no disponible | Apache 2.0 | Hugging Face (Qwen) |

Los modelos base de Qwen son los puntos de partida sobre los que se aplican los checkpoints; la diferencia principal es que `slime-cl-ckpt` contiene pesos derivados de experimentos de RL, aprendizaje continuo y SFT, no modelos base genéricos.

## Limitaciones y advertencias

- Es un archivo de checkpoints de investigación, no un modelo listo para producción: cada subdirectorio corresponde a un experimento concreto con su propio modelo base y método.
- Los checkpoints LiT no son autocontenidos: requieren el modelo base de Qwen correspondiente y los scripts de reconstrucción de `kyrieLei/slime` para combinarse.
- No se documentan sesgos conocidos, idiomas soportados ni riesgos de alucinación específicos en la información disponible.
- La licencia Apache 2.0 permite uso comercial, pero los modelos base subyacentes de Qwen tienen sus propias condiciones que deben verificarse.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; no hay validación comunitaria ni mantenimiento garantizado.
- El tamaño del repositorio (62,8 GB según Hugging Face, 226,72 GiB según el autor) puede dificultar la descarga y el almacenamiento.

## Enlaces

- Hugging Face: https://huggingface.co/huaXiaKyrie/slime-cl-ckpt
- Framework `slime`: https://github.com/kyrieLei/slime
