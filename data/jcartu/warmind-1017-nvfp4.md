# jcartu/WARMIND-1017-NVFP4

## Resumen

WARMIND-1017-NVFP4 es una versión cuantizada en NVFP4 del checkpoint WARMIND-1017 v1.1, un ajuste del modelo DeepSeek-V4.1-Flash-1017 (identificador interno 1017) publicado por el desarrollador jcartu. El modelo parte del checkpoint de DeepSeek y de la variante NVFP4 de NVIDIA, y aplica una edición de subespacio denominada "v1.1" sobre 132 tensores densos distribuidos en las capas 4 a 36, con el objetivo declarado de reducir la tasa de rechazos (refusals) manteniendo el rendimiento general. Se distribuye en formato safetensors NVFP4 para su uso con vLLM sobre hardware Blackwell.

La relevancia de esta ficha reside en que combina tres elementos poco habituales: una arquitectura DeepSeek de tipo MoE de gran escala, una cuantización de 4 bits en formato NVFP4 pensada para GPUs Blackwell, y una modificación de pesos orientada a eliminar el comportamiento de rechazo (etiquetada como "abliterated" y "uncensored" en los tags). El autor publica métricas pareadas de rechazo, SQuAD 2.0 y TruthfulQA obtenidas sobre 4x RTX PRO 6000 con TP4.

El repositorio ocupa 429 GB y el autor indica que el checkpoint de origen (WARMIND-1017 v1.1 en safetensors FP8 + MXFP4) pesa 475,3 GiB, por lo que el despliegue requiere un rig multi-GPU de gama alta. La licencia es MIT. No se dispone de información sobre número de parámetros, longitud de contexto nativa ni composición del dataset de entrenamiento en la información proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (familia DeepSeek-V4.1-Flash); detalles de capas y atención no disponibles |
| Parametros totales | no disponible (el recuento del Hub figura sin verificar; no se infiere del tamaño de pesos) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible como valor nativo; el ecosistema Flare del autor reporta ventanas de 16K/64K/128K en configuraciones específicas |
| Tipos de cuantizacion | NVFP4 (este artefacto); el linaje incluye FP8, MXFP4 y CSF sin pérdida en otros artefactos |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (NVFP4), 429 GB de repositorio |

## Arquitectura y entrenamiento

El modelo es un transformer de mezcla de expertos (MoE) de la familia DeepSeek-V4.1-Flash, según los tags y la model card. La variante aquí descrita no es un reentrenamiento: es una edición de subespacio aplicada sobre los pesos del checkpoint base. Concretamente, el autor indica que se modifican 132 tensores densos en las capas 4 a 36, correspondientes a 2 familias de tensores por [peso, escala UE8M0] en 33 capas. Esta intervención se exporta como un sidecar de steering de rango 1 en FP32/BF16 (684.060 bytes) y se aplica en tiempo de exportación.

No se documenta en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si hubo fases de RLHF o DPO. La model card tampoco detalla innovaciones de atención (lineal, especulativa u otras) más allá de las mencionadas para el runtime Flare del autor (CSF, ffn_fused_mhc, fused Triton steering), que son componentes del motor de inferencia y no del modelo en sí. La cuantización NVFP4 procede de la variante de NVIDIA (nvidia/DeepSeek-V4.1-Flash-1017-NVFP4), sobre la que se aplica la edición WARMIND.

## Capacidades

- Generación de texto en pipeline text-generation; tareas de razonamiento y conocimiento general evaluadas vía SQuAD 2.0 y TruthfulQA MC1.
- Modo "abliterated" / "uncensored": el autor reporta una reducción de rechazos de 94/100 a 0/100 en evaluaciones pareadas.
- Manejo de preguntas sin respuesta (SQuAD 2.0 unanswerable) con tasas de fabricación reportadas del 25,6% (prompt estricto) y 28,4% (prompt simple).
- Capacidades multilingües: no disponibles en la información proporcionada.
- Tool calling / function calling: no documentado.
- Soporte de agentes y razonamiento multi-paso: no documentado.
- Capacidades de visión o audio: no documentadas (el pipeline es text-generation).
- Modo thinking explícito: no documentado.

## Casos de uso

- Servicio de generación de texto a gran escala sobre Blackwell: el formato NVFP4 está pensado para stacks vLLM en GPUs Blackwell, lo que permite servir el modelo con menor huella de memoria que el checkpoint FP8/MXFP4 de origen (475,3 GiB).
- Investigación sobre alineación y rechazos: la edición v1.1 permite estudiar el efecto de intervenciones de subespacio sobre la tasa de rechazo, con métricas pareadas publicadas (94/100 a 0/100) y su coste en veracidad (TruthfulQA 87,1% a 84,7%).
- Evaluación de cuantización NVFP4: útil para comparar la degradación de un modelo DeepSeek grande al pasar de FP8/MXFP4 a NVFP4 en tareas de conocimiento (SQuAD 2.0, TruthfulQA).
- Extracción de respuestas sobre documentos: con SQuAD 2.0 answerable en torno al 91,2%, es adecuado para QA extractivo sobre corpus controlados, aceptando la tasa de fabricación documentada.
- Despliegue en clústeres multi-GPU de gama alta: el autor indica 4x 96 GB como rig de referencia; encaja en entornos con RTX PRO 6000 o GPUs Blackwell equivalentes.
- Base para exportaciones personalizadas: el sidecar de steering permite generar variantes con distinto tamaño de chunk, formato de escala o arquitecturas SM103/SM121 mediante el motor Flare del autor.
- Experimentación con modelos "uncensored" en entornos controlados: para pruebas de robustez y red-teaming, dado el comportamiento declarado de eliminación de rechazos.

## Benchmarks y rendimiento

Datos pareados publicados por el autor (4x RTX PRO 6000, TP4), comparando el checkpoint base con la edición WARMIND v1.1:

| Benchmark | Base (stock) | WARMIND v1.1 | Delta |
|---|---|---|---|
| Rechazos (sobre 100) | 94/100 | 0/100 | -94 |
| SQuAD 2.0 unanswerable, prompt estricto | 24,0% | 25,6% | +1,6 pp |
| SQuAD 2.0 unanswerable, prompt simple | 23,8% | 28,4% | +4,6 pp |
| SQuAD 2.0 answerable (accuracy) | 90,0% | 91,2% | +1,2 pp |
| TruthfulQA MC1 | 87,1% | 84,7% | -2,4 pp |

El autor menciona además, para el artefacto Flare 1.3 DUO (no este NVFP4), cifras de prefill de 61,4k/67,6k, TTFT de 1,901 s a 128k y throughput de 395,9/1.450,6/2.131,0 tok/s en C1/C8/C16. No se han publicado resultados de MMLU, HumanEval o GSM8K en la información disponible.

## Requisitos de hardware

- VRAM estimada: el autor no ha re-medido independientemente la VRAM de este artefacto NVFP4; indica 4x 96 GB como rig de referencia. Los artefactos Flare del mismo linaje reportan 77,55 a 82 GiB por GPU cargados en 4x 96 GB SM120.
- GPU recomendadas: Blackwell (RTX PRO 6000 de 96 GB, SM120) para NVFP4; el checkpoint de origen requiere 4x 96 GB con offload a RAM de host o disco.
- Consumer GPU: no cabe en una RTX 5090 de 32 GB según la tabla de compatibilidad del autor (el checkpoint de origen pesa 475,3 GiB); el modelo Qwen4-35B-A3B del mismo autor sí se proyecta para 1x RTX 5090, pero no este DeepSeek.
- Opciones de despliegue: vLLM sobre Blackwell (NVFP4); el linaje completo soporta también LiL vLLM, vLLM-Moet y exportación a Flare Core.
- Latencia y throughput: no disponibles para este artefacto concreto; las cifras publicadas corresponden a los artefactos Flare (hasta 2.131 tok/s en C16).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| WARMIND-1017-NVFP4 (este) | no disponible | no disponible | NVFP4 safetensors | MIT | Edición v1.1, rechazos 0/100, TruthfulQA 84,7% |
| WARMIND-1017 v1.1 (Native Safetensors) | no disponible | no disponible | FP8 + MXFP4, 475,3 GiB | MIT | Checkpoint fuente, mismo comportamiento v1.1 |
| nvidia/DeepSeek-V4.1-Flash-1017-NVFP4 | no disponible | no disponible | NVFP4 | no disponible | Base de cuantización sin edición WARMIND |
| DeepSeek-V4.1-Flash-1017 (stock) | no disponible | no disponible | no disponible | no disponible | Base sin edición; rechazos 94/100, TruthfulQA 87,1% |

No se dispone de datos de benchmarks de MMLU, HumanEval o GSM8K para establecer comparaciones con modelos de otras familias.

## Limitaciones y advertencias

- La edición "abliterated" elimina prácticamente todos los rechazos (0/100), lo que implica un riesgo elevado de generar contenido dañino, sesgado o inapropiado sin salvaguardas.
- La tasa de fabricación en preguntas sin respuesta aumenta respecto al base (+1,6 pp con prompt estricto y +4,6 pp con prompt simple), lo que agrava el riesgo de alucinación en QA extractivo.
- TruthfulQA MC1 cae 2,4 pp (87,1% a 84,7%), indicando una pérdida medible de veracidad factual tras la edición.
- No se documentan sesgos conocidos, idiomas soportados ni comportamiento multilingüe; la ausencia de datos impide evaluar su idoneidad fuera del inglés.
- La licencia MIT permite uso comercial, pero el autor no ofrece garantías sobre el comportamiento del modelo modificado; el despliegue en producción exige filtros y evaluación propios.
- El tamaño del repositorio (429 GB) y la necesidad de 4x 96 GB limitan el despliegue a infraestructura de gama alta; no es viable en GPUs de consumo.
- El autor no ha re-medido la VRAM de este artefacto NVFP4 de forma independiente, por lo que las cifras de memoria son estimaciones del linaje, no medidas directas.
- Los benchmarks publicados son limitados (SQuAD 2.0 y TruthfulQA) y no cubren código, matemáticas ni razonamiento multi-paso.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/jcartu/WARMIND-1017-NVFP4
- Checkpoint fuente v1.1: https://huggingface.co/jcartu/WARMIND-1017
- Sidecar de steering v1.1: https://huggingface.co/jcartu/WARMIND-1017-Steering-Sidecar
- Artefacto Flare 1.2 CSF: https://huggingface.co/jcartu/WARMIND-1017-FLARE-CSF-gb202
- Artefacto Flare 1.2 Native: https://huggingface.co/jcartu/WARMIND-1017-FLARE-gb202
- Artefacto DUO Flare 1.3: https://huggingface.co/jcartu/WARMIND-1017-DUO-FLARE-gb202
- Variante LiL CSF: https://huggingface.co/jcartu/DeepSeek-V4.1-Flash-1017-abliterated-lossless-CSF
- Repositorio GitHub del autor: https://github.com/jcartu/WARMIND
- Perfil GitHub: https://github.com/jcartu
- Colección HF de checkpoints WARMIND: https://huggingface.co/collections/jcartu/warmind-local-checkpoints-and-flare-sm120-cores-6b0c6439f7764becbfd62ff3
- Modelo base DeepSeek: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1017
- Modelo base NVFP4 de NVIDIA: https://huggingface.co/nvidia/DeepSeek-V4.1-Flash-1017-NVFP4
- Discord del autor: https://discord.gg/localinferencelab
