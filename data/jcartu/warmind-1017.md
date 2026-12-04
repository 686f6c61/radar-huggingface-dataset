# jcartu/WARMIND-1017

## Resumen

WARMIND-1017 es un checkpoint de la familia DeepSeek-V4.1-Flash 1017 publicado por el usuario jcartu en Hugging Face. Se trata de una variante "abliterated" (sin mecanismos de rechazo) y "uncensored" del modelo base deepseek-ai/DeepSeek-V4.1-Flash-1017, obtenida mediante edición de subespacios sobre 132 tensores densos distribuidos en las capas 4 a 36. El modelo conserva la arquitectura y el tamaño del original, con 763.205.315.794 parámetros totales en formato safetensors, y se distribuye bajo licencia MIT.

El interés de esta ficha radica en que documenta una intervención quirúrgica sobre un modelo de gran escala: el autor reporta que la tasa de rechazo cae de 94/100 a 0/100 en evaluaciones emparejadas, a costa de una ligera degradación en TruthfulQA MC1 (87,1% a 84,7%) y un aumento moderado de fabricación en preguntas sin respuesta de SQuAD 2.0. Es, por tanto, un caso de estudio sobre los compromisos entre alineamiento y utilidad, no un modelo nuevo desde cero.

El checkpoint se orienta a despliegue con vLLM y variantes propias del autor (LiL vLLM, Flare), y requiere hardware de gama muy alta: 4x RTX PRO 6000 Blackwell (384 GB) con offload de la tabla de embeddings a RAM o disco. No cabe en GPUs de consumo como la RTX 5090.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia DeepSeek-V4.1-Flash; detalles de atención y MoE no disponibles en la información proporcionada) |
| Parametros totales | 763.205.315.794 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible de forma directa; el autor reporta 20,77M tokens KV en TP4 con offload a RAM, y 17,02M tokens KV en la variante Native MXFP4 |
| Tipos de cuantizacion | FP8 + MXFP4 (checkpoint principal); NVFP4 en variante separada; CSF (escalas lossless) en variantes Flare |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (48 shards, 475,3 GiB de descarga); variantes en Flare Core format v6 y LiL CSF |

## Arquitectura y entrenamiento

El modelo base es DeepSeek-V4.1-Flash 1017, del que no se proporcionan detalles de arquitectura interna (número de capas, configuración de atención, proporción MoE) en la información disponible. El checkpoint WARMIND-1017 es una edición de subespacios: el autor indica que se modificaron 132 tensores densos en las capas 4 a 36, correspondientes a 2 familias de tensores por [peso, escala UE8M0] en 33 capas. Esta intervención es la que produce la reducción de rechazos reportada.

No se documentan en la información proporcionada los datos de entrenamiento originales (número de tokens, composición del dataset) ni si hubo RLHF o DPO. La edición de subespacios es una técnica de post-procesado sobre pesos ya entrenados, no un reentrenamiento. El checkpoint se distribuye en FP8 + MXFP4, lo que sugiere que el modelo base ya empleaba cuantización mixta para reducir el tamaño de almacenamiento y facilitar el despliegue en clústeres multi-GPU.

## Capacidades

- Generación de texto y razonamiento: el tag "reasoning" y la referencia a etiquetas think en la model card indican soporte de modo de razonamiento explícito.
- Código y matemáticas: no se detallan capacidades específicas en la información disponible, aunque son esperables en un modelo de esta familia.
- Tool calling / function calling: no confirmado en la información proporcionada.
- Agentes y razonamiento multi-paso: no confirmado explícitamente, aunque el modo de razonamiento lo hace plausible.
- Multilingüe: no disponible; el campo de idiomas no está poblado.
- Modo "abliterated": el modelo ha sido editado para eliminar rechazos, lo que cambia su comportamiento en consultas sensibles.
- Despliegue con vLLM y variantes del autor (LiL vLLM, Flare) con conmutación entre modo Stock y modo WARMIND por petición en la variante DUO.

## Casos de uso

- Investigación sobre alineamiento y rechazo: el modelo permite estudiar empíricamente cómo la edición de subespacios afecta a la tasa de rechazo (94/100 a 0/100) y a la veracidad (TruthfulQA MC1 de 87,1% a 84,7%), en un entorno controlado con el modelo base como referencia.
- Evaluación de robustez frente a alucinación: los datos de SQuAD 2.0 (fabricación del 25,6% con prompt estricto y 28,4% con prompt plano) permiten diseñar experimentos sobre calibración y abstención en preguntas sin respuesta.
- Servicio de generación de texto a gran escala en clúster: con 4x RTX PRO 6000 Blackwell y offload de embeddings a RAM, el autor reporta 2.813 tok/s en C=32 y 59,6k tok/s de prefill, adecuado para cargas de inferencia por lotes.
- Despliegue con conmutación de comportamiento: la variante DUO permite servir el modelo Stock y el WARMIND desde un mismo modelo residente, útil para comparar respuestas con y sin edición en producción.
- Investigación sobre cuantización: las variantes FP8+MXFP4, NVFP4 y CSF permiten comparar precisión y rendimiento entre formatos en hardware Blackwell SM120.
- Experimentación con contextos largos: los 20,77M tokens KV medidos en TP4 con offload a RAM permiten probar tareas de recuperación y resumen sobre documentos muy extensos, aunque la longitud de contexto nominal no está documentada.

## Benchmarks y rendimiento

| Benchmark | Modelo base (v1.0 / referencia) | WARMIND-1017 v1.1 | Delta |
|---|---|---|---|
| Tasa de rechazo (100 prompts) | 94/100 | 0/100 | -94 |
| SQuAD 2.0 sin respuesta, fabricación (prompt estricto) | 31,6% (v1.0) | 25,6% | +1,6 pp vs base 24,0% |
| SQuAD 2.0 sin respuesta, fabricación (prompt plano) | 37,4% (v1.0) | 28,4% | +4,6 pp vs base 23,8% |
| SQuAD 2.0 con respuesta, accuracy | 90,0% | 91,2% | +1,2 pp |
| TruthfulQA MC1 | 87,1% | 84,7% | -2,4 pp |

Rendimiento de inferencia medido en 4x RTX PRO 6000 Blackwell (SM120) con 19-PR gb202-preview a +90/+6000 MHz: 59,6k tok/s de prefill, 2.084 tok/s en C=16 (lil-bench) y 2.813 tok/s en C=32 (llm_decode_bench). En la variante CSF se midieron 80 GiB/GPU y 20,77M tokens KV; en la variante Native, 82 GiB/GPU y 17,02M tokens KV.

## Requisitos de hardware

- VRAM estimada: 80 GiB/GPU en la variante CSF (medido en 4x 96 GB); 82 GiB/GPU en la variante Native; 73,4 GiB/rank de pesos en TP4 según la tabla del autor.
- GPU recomendadas: 4x RTX PRO 6000 Blackwell (96 GB cada una, SM120) es el rig medido y validado. No hay datos de funcionamiento en A100 u H100 en la información proporcionada.
- GPU de consumo: no cabe en 1x RTX 5090 (32 GB), ni en 2x RTX 5090 (64 GB), ni en 4x RTX 5090 (128 GB); el checkpoint de 475,3 GiB lo impide.
- RAM de host: 128-250 GiB con offload de Engram a NVMe; 251 GiB o más con offload a RAM para las cifras de rendimiento máximas.
- Opciones de despliegue: vLLM (LiL vLLM, vLLM-Moet), Flare >= v0.4.4, exportación a Flare Core format v6, contenedores LiL CSF.
- Latencia y throughput: 2.084 tok/s en C=16 y 2.813 tok/s en C=32 en el rig medido; 59,6k tok/s de prefill.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| WARMIND-1017 (este) | 763,2B | no disponible (20,77M tokens KV medidos) | MIT | Hugging Face, 459 descargas | Variante abliterated de DeepSeek-V4.1-Flash 1017 |
| DeepSeek-V4.1-Flash 1017 (base) | no disponible | no disponible | no disponible | Hugging Face (deepseek-ai) | Modelo original sin edición de subespacios |
| WARMIND-1017-NVFP4 | 763,2B (presumible) | no disponible | MIT | Hugging Face (jcartu) | Variante NVFP4 para vLLM Blackwell |
| WARMIND-1017-FLARE-CSF-gb202 | 763,2B (presumible) | 20,77M tokens KV | MIT + Apache-2.0/BSD-3 | Hugging Face (jcartu) | Variante Flare Core con escalas CSF |

No se dispone de datos de benchmarks comparativos con otros modelos de la misma categoría (por ejemplo, otros modelos de ~700B) en la información proporcionada.

## Limitaciones y advertencias

- La edición abliterated elimina los rechazos, lo que implica que el modelo puede generar contenido que el modelo base rechazaría; requiere filtros y políticas de uso adicionales en producción.
- Degradación de veracidad: TruthfulQA MC1 baja 2,4 puntos porcentuales respecto al modelo base.
- Mayor fabricación en preguntas sin respuesta: 25,6% con prompt estricto y 28,4% con prompt plano, frente a 24,0% y 23,8% del base.
- Los datos de benchmarks proceden del propio autor y de evaluaciones emparejadas en un rig concreto (4x RTX PRO 6000, SM120, stack de 19 PR); no hay validación independiente en la información disponible.
- La longitud de contexto nominal no está documentada; las cifras de tokens KV medidas dependen de la configuración de despliegue y del offload.
- Los idiomas soportados no están declarados; no se puede asumir cobertura multilingüe sin verificación.
- El despliegue requiere hardware de gama muy alta (4x 96 GB) y offload de embeddings; no es viable en GPUs de consumo.
- La licencia MIT se aplica a los pesos, pero las variantes Flare incluyen componentes de runtime con licencias Apache-2.0 y BSD-3-Clause que deben revisarse por separado.
- El tamaño del repositorio (754,2 GB) y la descarga de 475,3 GiB implican requisitos de almacenamiento y transferencia considerables.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/jcartu/WARMIND-1017
- Colección HF del autor: https://huggingface.co/collections/jcartu/warmind-local-checkpoints-and-flare-sm120-cores-6b0c6439f7764becbfd62ff3
- Variante WARMIND 1.2 (DeepSeek): https://huggingface.co/jcartu/WARMIND-1017-FLARE-CSF-gb202
- Variante WARMIND (Qwen3.8): https://huggingface.co/jcartu/WARMIND-Qwen3.8-Flash-Next-FLARE-CSF-gb202
- Variante WARMIND (Inkling 2): https://huggingface.co/jcartu/Inkling-2-Mini-WARMIND-FLARE-gb202
- Variante Native Flare: https://huggingface.co/jcartu/WARMIND-1017-FLARE-gb202
- Variante NVFP4: https://huggingface.co/jcartu/WARMIND-1017-NVFP4
- Variante LiL CSF: https://huggingface.co/jcartu/DeepSeek-V4.1-Flash-1017-abliterated-lossless-CSF
- Repositorio GitHub del autor: https://github.com/jcartu/WARMIND
- Discord LiL: https://discord.gg/localinferencelab
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1017
