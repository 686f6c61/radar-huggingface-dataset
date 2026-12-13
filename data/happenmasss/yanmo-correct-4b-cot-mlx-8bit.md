# Happenmasss/yanmo-correct-4b-cot-mlx-8bit

## Resumen

Yanmo Correct 4B CoT V21 es un modelo derivado de Qwen/Qwen3.5-4B, ajustado por el autor Happenmasss para dos tareas concretas: el pulido de texto dictado (text polishing) en distintos estilos de salida y la extraccion de terminos corregidos para un lexico personal. El modelo se distribuye cuantizado en 8 bits con el formato affine de MLX (group size 64) y esta pensado para ejecutarse en Apple Silicon, no en GPUs convencionales.

La relevancia tecnica del artefacto esta en el modulo `mtp/`, una cabeza nativa de Multi-Token Prediction entrenada en BF16 sobre el backbone congelado, que actua como decodificacion especulativa. Segun la model card, esa cabeza alcanza un 77,94% de tasa de aceptacion ponderada de drafts en la benchmark `mtp_bench` de 40 casos, con una aceleracion de 1,2223x respecto a la cabeza MTP sin entrenar.

El modelo tiene 4.205.751.296 parametros reales segun safetensors, licencia Apache 2.0 y soporte declarado de chino, ingles y japones, aunque el pipeline y el entrenamiento estan claramente orientados al chino. El repositorio ocupa 31,8 GB, lo que incluye pesos en distintas variantes ademas del backbone de 4,47 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer basado en Qwen3.5, con cabeza nativa Multi-Token Prediction (MTP) para decodificacion especulativa |
| Parametros totales | 4.205.751.296 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | MLX affine 8-bit, group size 64 (backbone); BF16 para la cabeza MTP |
| Idiomas soportados | zh, en, ja |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX); backbone `model.safetensors` de 4.469.632.533 bytes y `mtp/model.safetensors` de 241.200.736 bytes |

## Arquitectura y entrenamiento

El backbone es Qwen3.5-4B, un transformer denso de 32 capas. El ajuste se hizo en dos etapas. La primera, via el script oficial `trl/scripts/sft.py`, aplica LoRA completo sobre las 32 capas con rank 16, alpha 32, schedule coseno y 3.402 pasos, sobre 13.607 ejemplos de entrenamiento y 452 de validacion. Esa etapa incluye 3.211 casos duros auditados (V21-H2b) reformulados para producir entre 50 y 98 tokens de razonamiento, mas 199 ejemplos de contraste sin fuga de contexto (V21-H5).

La segunda etapa entrena la cabeza MTP nativa de Qwen3.5 con el `UnslothMTPTrainer` oficial sobre el backbone fusionado y congelado, durante 1.701 pasos, con `mtp_num_steps=1`, `mtp_loss_type="kl_div"` y `mtp_label_source="teacher"`. La cabeza se exporta de forma independiente en BF16. El resultado es un modelo con modo de razonamiento (etiquetas think) acotado en longitud, disenado para no arrastrar texto del contexto y para producir salidas de pulido con formato controlado.

## Capacidades

- Generacion de texto y pulido de dictado en cuatro estilos: mensaje inmediato (`即时消息`), organizacion natural (`自然整理`), parrafo de documento (`文档段落`) e instrucciones personalizadas.
- Extraccion de terminos corregidos comparando texto original y editado, para alimentar un lexico personal.
- Razonamiento corto con etiquetas think limitadas a 50-98 tokens en los casos duros.
- Decodificacion especulativa nativa mediante la cabeza MTP incluida en `mtp/`.
- Soporte multilingue declarado para chino, ingles y japones, con dominio practico del chino.
- No se documenta soporte de tool calling ni de function calling.
- No se documenta vision ni audio.

## Casos de uso

- Dictado por voz en chino: el modelo recibe la transcripcion cruda y la reescribe en estilo mensaje inmediato, adecuado para mensajeria, gracias a su entrenamiento especifico en pulido de dictado.
- Redaccion de parrafos de documento: convierte una transcripcion oral desordenada en un parrafo cohesionado con el estilo `文档段落`, util para actas y notas de reunion.
- Organizacion natural de notas: transforma listas dictadas en texto estructurado con el estilo `自然整理`, sin necesidad de postprocesado.
- Mantenimiento de un lexico personal: con el prompt `engine/correction-terms.txt`, compara original y editado y devuelve los terminos corregidos para actualizar un diccionario de usuario.
- Correccion de nombres propios y jerga: los resultados de `ab2` muestran rescate de terminos dificiles como `悦贤里`, `流式预览`, `则英` y `覆写`, lo que lo hace util en dominios con vocabulario propio.
- Deteccion de errores tipograficos y autocorrecciones: los conjuntos `D_typo` (19/30) y `E_self_corr` (21/30) indican capacidad de manejar erratas y correcciones habladas dentro del dictado.
- Asistente de escritura local en Mac: al estar en MLX 8-bit y con cabeza MTP, puede desplegarse en Apple Silicon con latencia reducida gracias a la decodificacion especulativa, sin depender de la nube.

## Benchmarks y rendimiento

| Benchmark | Resultado |
|---|---|
| `ab2` correccion de lexico, stream unico positivo | 14/15 |
| `ab2` correccion de lexico, doble stream positivo | 13/15 (86,67%) |
| Fuga de copia de contexto | 0/120 |
| `contrast_triplets` | 29/30 |
| `val_real62` violaciones de punto final | 0/62 (avg_sim 0,8902) |
| `unfinished_thinking` | 0 |
| `val210` multi-facet y hotwords | 179/210 (shards 01-10: 139/150 = 92,67%) |
| `val210` `D_typo` | 19/30 |
| `val210` `E_self_corr` | 21/30 |
| `hotwords-60` | 56/60 con 0/19 falsos positivos (F1 = 0,9437) |
| `mtp_bench` (40 casos, blockSize=2, temp=0), aceptacion ponderada de drafts | 77,94% (+5,41 pp sobre MTP base sin entrenar) |
| Aceleracion de decodificacion especulativa | 1,2223x |
| `401-dual data-3269` | corregido a `薄力` |

No se han publicado resultados en benchmarks estandar como MMLU, HumanEval o GSM8K en la informacion disponible.

## Requisitos de hardware

- Entorno objetivo: Apple Silicon con MLX; el modelo no esta pensado para CUDA.
- VRAM/memoria unificada estimada: el backbone en 8-bit ocupa unos 4,47 GB de pesos, mas la cabeza MTP en BF16 de unos 0,24 GB; con overhead de ejecucion conviene disponer de 8 GB o mas de memoria unificada.
- Macs recomendados: equipos con 16 GB o mas de memoria unificada para trabajar con comodidad; 8 GB puede ser justo segun el contexto.
- No cabe en GPUs consumer tipo RTX 4090 mediante este formato MLX; requeriria conversion a otro runtime.
- Despliegue: libreria `mlx` con los prompts incluidos en `engine/polish.txt` y `engine/correction-terms.txt`; la cabeza MTP se usa para decodificacion especulativa con blockSize configurable (2 en la benchmark).
- Latencia y throughput: la model card solo reporta una aceleracion relativa de 1,2223x por la cabeza MTP; no se publican tokens por segundo absolutos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Yanmo Correct 4B CoT V21 (MLX 8-bit) | 4,2B | no disponible | Pulido de dictado y extraccion de terminos, con MTP | Apache 2.0 | Hugging Face, solo MLX |
| Qwen/Qwen3.5-4B (base) | 4B | no disponible | Modelo generalista | Apache 2.0 | Hugging Face |
| Modelos de pulido de texto genericos | no disponible | no disponible | Reescritura general | variable | variable |

La comparacion con alternativas especializadas en pulido de dictado en chino no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo esta especializado en pulido de dictado y extraccion de terminos; su rendimiento en tareas generales no esta evaluado y probablemente sea inferior al de Qwen3.5-4B sin ajustar.
- El sesgo linguistico es marcado hacia el chino; el soporte de ingles y japones es declarado pero no se aportan metricas.
- Riesgo de alucinacion en la extraccion de terminos: aunque se reportan 0/19 falsos positivos en `hotwords-60`, el conjunto es pequeno y no cubre todos los dominios.
- Fallos conocidos: `ab2 n03` (1/15) y aparicion ocasional de numerales chinos en `val210 A_positive_rescue_calibrated`.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base Qwen3.5-4B impone sus propias condiciones, que deben verificarse.
- El formato MLX limita el despliegue a Apple Silicon; no hay pesos GGUF ni versiones para vLLM o TGI.
- La longitud de contexto no se documenta, lo que impide planificar casos con entradas largas.
- El repositorio de 31,8 GB incluye artefactos adicionales; conviene descargar solo los ficheros necesarios.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Happenmasss/yanmo-correct-4b-cot-mlx-8bit
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Repositorio TRL (script `sft.py`): https://github.com/huggingface/trl
- Unsloth (`UnslothMTPTrainer`): https://github.com/unslothai/unsloth
- Libreria MLX: https://github.com/ml-explore/mlx
