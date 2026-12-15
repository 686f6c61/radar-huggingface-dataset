# Aziolla/moe-fusion-sft

## Resumen

`Aziolla/moe-fusion-sft` es un repositorio de investigación publicado por el usuario Aziolla que contiene checkpoints nativos de dos estudios separados: por un lado, fusiones nativas de un modelo MoE denominado Marin, y por otro, un ajuste supervisado (SFT) sobre `Qwen/Qwen3.5-2B-Base` con datos compartidos entre tres condiciones experimentales (BASELINE, LOOP_KV_REUSE y FORESIGHT_POST). No es un modelo listo para usar: los pesos están en formato `.pt` nativo y requieren una implementación personalizada, no son exportables directamente con `AutoModel` de Transformers.

El repositorio ocupa 263 GB y se centra en comparar arquitecturas y objetivos auxiliares bajo presupuestos de datos iguales pero distinto cómputo. Incluye resultados de evaluación downstream en 23 tareas (105.877 preguntas por modelo) con decodificación greedy y 2048 tokens nuevos, además de pérdidas de validación (NLL) y horas de GPU H100. La relevancia actual es metodológica: documenta con precisión hashes, revisiones inmutables y condiciones de recuperación, algo poco habitual en checkpoints de investigación.

La licencia no está declarada en el repositorio, los datos de entrenamiento son privados y no existe una model card orientada a uso en producción, sino un registro experimental.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer derivado de Qwen3.5-2B-Base (estudio Qwen SFT) y MoE Marin (estudio de fusión); detalles internos no disponibles |
| Parametros totales | 1.881.825.088 (BASELINE y LOOP_KV_REUSE); 1.905.561.408 (FORESIGHT_POST). Estudio Marin: no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (la evaluación downstream usa 2048 tokens nuevos; existe una reevaluación en curso a 8192 tokens) |
| Tipos de cuantizacion | no disponible (solo checkpoints nativos `.pt`, sin GGUF ni safetensors publicados) |
| Idiomas soportados | inglés (`en` en los tags de la model card) |
| Licencia | no disponible (la model card indica "preserve upstream licenses") |
| Formato de pesos | PyTorch nativo (`.pt`) con estados de optimizador y recuperación; requiere implementación personalizada |

## Arquitectura y entrenamiento

El estudio Qwen SFT parte de `Qwen/Qwen3.5-2B-Base` (revisión `b1485b2fa6dfa1287294f269f5fb618e03d52d7c`) y entrena tres condiciones sobre un mismo pase de datos: 5.999.999.774 inputs no padding, 5.769.938.335 etiquetas principales, 3.435.728 registros y 26.842 actualizaciones. La mezcla aprobada contiene un 70,84 % de tokens de entrada de NTP en texto plano y un 29,16 % de tokens de entrada de chat. La condición FORESIGHT_POST añade un adaptador que utiliza el pseudo-objetivo crudo previo, el estado actual del refinador final y el embedding real del token, con un objetivo auxiliar adicional de 0,2. LOOP_KV_REUSE modifica el mecanismo de reutilización de KV.

El estudio Marin MoE fusion completó condiciones PRE/POST de fusión con una y tres ramas pseudo, con checkpoints de referencia F-P y F-B3 emparejados; cada condición realizó 11.420 actualizaciones y una evaluación fija de 30 familias. Se indica explícitamente que este trabajo es distinto del anterior HRM de 246M, ya retirado. No se detalla la composición del dataset ni si hubo RLHF o DPO; la model card solo menciona SFT y objetivos auxiliares.

## Capacidades

- Generación de texto en inglés con decodificación greedy y modo de razonamiento (los resultados incluyen tokens de razonamiento dentro de los 2048 tokens nuevos).
- Razonamiento matemático y numérico evaluado en gsm8k, math y math500.
- Comprensión de lenguaje y conocimiento evaluados en mmlu, arc_challenge, boolq, hellaswag y winogrande.
- Capacidad de seguir instrucciones en formato chat (29,16 % de tokens de entrada de chat en la mezcla).
- No se documenta soporte de tool calling, function calling, agentes, visión, audio ni multilingüismo más allá del inglés.
- El estudio Marin MoE fusion explora fusión de expertos y ramas pseudo, pero no se describen capacidades funcionales adicionales.

## Casos de uso

- Investigación en arquitecturas MoE: comparar fusiones PRE/POST con una y tres ramas pseudo usando los checkpoints emparejados F-P y F-B3, ya que el repositorio conserva estados de optimizador y recuperación para reproducir cada condición.
- Estudio de objetivos auxiliares en SFT: analizar el efecto del adaptador FORESIGHT_POST (0,2 del pseudo-objetivo crudo) frente a BASELINE y LOOP_KV_REUSE bajo el mismo pase de datos de 5.999.999.774 inputs.
- Reproducción de experimentos con hashes verificables: los tres checkpoints finales de 6B tienen SHA256 público y revisión fija `5dce5732c5c197990f9f595e6081cf830c23e4c7`, lo que permite auditar resultados en un entorno de laboratorio.
- Evaluación de reutilización de KV: LOOP_KV_REUSE sirve para medir el impacto de esta técnica en pérdida de validación (1,2868 frente a 1,2866 de BASELINE en 3B NLL) y en tareas downstream.
- Análisis de coste computacional: el repositorio reporta horas de GPU H100 puras (221,75 para BASELINE, 336,04 para LOOP_KV_REUSE y 665,43 para FORESIGHT_POST), útil para planificar presupuestos de entrenamiento comparables.
- Línea base para reevaluaciones a contexto largo: existe una reevaluación autorizada a 8192 tokens sobre siete familias matemáticas, numéricas y BBH, que puede servir como referencia para estudiar el efecto del presupuesto de salida.

## Benchmarks y rendimiento

Evaluación downstream generada con 2048 tokens nuevos, greedy, prompts zero-shot nativos de Qwen (23 tareas, 105.877 preguntas por modelo):

| Tarea | BASELINE % | LOOP_KV_REUSE % | FORESIGHT_POST % |
|---|---:|---:|---:|
| gsm8k | 48,2183 | 49,1281 | 43,8211 |
| math | 42,6000 | 41,3200 | 34,8200 |
| math500 | 44,8000 | 40,2000 | 36,4000 |
| arc_challenge | 76,1945 | 77,6451 | 78,0717 |
| mmlu | 48,2766 | 48,4618 | 46,0618 |
| boolq | 69,2355 | 72,1101 | 70,5199 |
| hellaswag | 53,0372 | 53,5053 | 62,1390 |
| winogrande | 54,3015 | 52,8019 | 52,7230 |

Pérdida de validación principal (NLL en nats por objetivo, 1002 registros, 2.323.891 objetivos):

| Condición | Parámetros de texto | NLL 3B | NLL 6B | Horas GPU H100 |
|---|---:|---:|---:|---:|
| BASELINE | 1.881.825.088 | 1,2865517644 | 1,2583433196 | 221,750793 |
| LOOP_KV_REUSE | 1.881.825.088 | 1,2867989532 | 1,2584799872 | 336,043173 |
| FORESIGHT_POST | 1.905.561.408 | 1,2840210495 | 1,2551077717 | 665,429632 |

Los resultados son mixtos: FORESIGHT_POST obtiene menor NLL agregada pero peor rendimiento en matemáticas; entre el 45 % y el 63 % de las generaciones matemáticas alcanzan el límite de tokens. No se reclama ninguna mejora de velocidad especulativa ni longitud de aceptación medida.

## Requisitos de hardware

- VRAM estimada: no disponible en el repositorio. Como referencia orientativa para un modelo de ~1,9B parámetros en precisión completa serían necesarios aproximadamente 8 GB de VRAM, pero el repositorio no publica cuantizaciones ni mediciones.
- GPU recomendadas: el entrenamiento reportado se realizó en H100 (221,75 a 665,43 horas GPU por condición). No hay datos de inferencia.
- Compatibilidad con GPU de consumo: no disponible; al no haber pesos en GGUF ni safetensors, no se puede confirmar despliegue en RTX 4090 u otras.
- Opciones de despliegue: no disponibles. Los `.pt` requieren la implementación personalizada del autor; no son compatibles con vLLM, llama.cpp, Ollama ni TGI sin conversión previa no documentada.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Aziolla/moe-fusion-sft (BASELINE) | 1.881.825.088 | no disponible | mmlu 48,28 %, gsm8k 48,22 % | no disponible | checkpoints `.pt` públicos, datos privados |
| Qwen/Qwen3.5-2B-Base | ~2B (base de partida) | no disponible | no disponible en esta ficha | no disponible en esta ficha | Hugging Face |
| Modelos comparables adicionales | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparación directa con Qwen3.5-2B-Base no es posible con los datos proporcionados, ya que el repositorio no incluye métricas del modelo base sin ajuste.

## Limitaciones y advertencias

- Licencia no declarada: el uso comercial queda sin garantía explícita; la model card solo pide preservar las licencias upstream y los hashes de procedencia.
- Los pesos son `.pt` nativos con estados de optimizador y recuperación; no son exportables directamente con Transformers `AutoModel` y requieren la implementación personalizada del autor.
- Los datos de entrenamiento, manifiestos de muestras y registros de recuperación están en un dataset privado (`Aziolla/moe-fusion-sft-data`), por lo que la reproducibilidad completa no es posible.
- Un solo seed de entrenamiento: la model card advierte explícitamente que no establece significancia ni superioridad universal.
- Posible solapamiento desconocido con los benchmarks evaluados.
- Entre el 45 % y el 63 % de las generaciones matemáticas alcanzan el límite de 2048 tokens, lo que sesga las puntuaciones de math, math500 y gsm8k.
- La NLL agregada no equivale a precisión de seguimiento de instrucciones.
- Presupuestos de datos iguales no implican FLOPs ni horas de GPU iguales (FORESIGHT_POST consume casi el triple que BASELINE).
- Solo inglés documentado; sin soporte declarado de tool calling, agentes, visión ni audio.
- La reevaluación a 8192 tokens está en curso y sin resultados completos; los registros originales de 2048 tokens permanecen sin cambios.
- Un nodo nuevo requiere cualificación de runtime, CUDA y causalidad antes de ejecutar trabajo en GPU; la disponibilidad de checkpoints no constituye dicha cualificación.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Aziolla/moe-fusion-sft
- Checkpoint BASELINE 6B: https://huggingface.co/Aziolla/moe-fusion-sft/resolve/5dce5732c5c197990f9f595e6081cf830c23e4c7/checkpoints/qwen_sft/BASELINE/input_5999999774_step_26842.pt
- Checkpoint LOOP_KV_REUSE 6B: https://huggingface.co/Aziolla/moe-fusion-sft/resolve/5dce5732c5c197990f9f595e6081cf830c23e4c7/checkpoints/qwen_sft/LOOP_KV_REUSE/input_5999999774_step_26842.pt
- Checkpoint FORESIGHT_POST 6B: https://huggingface.co/Aziolla/moe-fusion-sft/resolve/5dce5732c5c197990f9f595e6081cf830c23e4c7/checkpoints/qwen_sft/FORESIGHT_POST/input_5999999774_step_26842.pt
- Seguimiento MoE: https://forge.coreweave.com/wandb/LoopTF-4-CSPs/moe-fusion
- Seguimiento Qwen SFT: https://forge.coreweave.com/wandb/LoopTF-4-CSPs/SFT
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B-Base
- Dataset privado de entrenamiento (no accesible): `Aziolla/moe-fusion-sft-data`
