# LafouCC/PG-Personalization-ckpt

## Resumen

PG-Personalization-ckpt es un conjunto de checkpoints y artefactos de evaluación de un *parameter generator* (PG): una hiperred compartida que transforma el historial de un usuario en una LoRA específica para ese usuario sobre un Qwen2.5-7B-Instruct congelado, en un único forward pass. Lo desarrolla el usuario LafouCC y se publica como material de reproducción de un repositorio de código externo. El problema que aborda es la personalización por usuario sin fine-tuning individual ni optimización en tiempo de inferencia: el coste de adaptar el modelo a cada usuario se paga en una sola pasada de la hiperred.

La relevancia es metodológica: el repositorio incluye ablaciones del objetivo de entrenamiento (con y sin *gap loss*), controles de condición (condición real frente a condición barajada entre usuarios) y análisis de geometría del espacio de LoRAs generadas (rango efectivo 6,004 sobre 8, coseno entre usuarios 0,572). El modelo base es Qwen2.5-7B-Instruct, un transformer decoder-only de 7 mil millones de parámetros, y la adaptación se empaqueta como LoRA de rango 8.

El repositorio ocupa 1.535,7 GB, pero la mayor parte corresponde a estados de entrenamiento y artefactos auxiliares; los checkpoints publicados de la hiperred pesan 3,1 GB cada uno y los adaptadores compartidos entre 9 y 21 MB. No hay pipeline, licencia ni idiomas declarados en la información disponible.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Hiperred generadora de parámetros (PG) que produce una LoRA por usuario sobre un transformer decoder-only congelado (Qwen2.5-7B-Instruct) |
| Parametros totales | No disponible para la hiperred; modelo base Qwen2.5-7B-Instruct con 7 mil millones |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la información del repositorio; el script de evaluación usa `max_prompt_len 1024` y `max_condition_tokens 4096` |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible |
| Licencia | No disponible |
| Formato de pesos | PyTorch (`.pt`) y safetensors para los adaptadores; el modelo base fusionado (~15 GB) no se publica y debe reconstruirse |
| Rango de LoRA generada | 8 |
| Tamaño del checkpoint PG | 3,1 GB por brazo |
| Tamaño del adaptador compartido G | 21 MB (G), 9 MB (G-ctrl y variante Amazon) |

## Arquitectura y entrenamiento

La pieza central es una hiperred que mapea el historial de un usuario a los pesos de una LoRA de rango 8 aplicada sobre un backbone Qwen2.5-7B-Instruct congelado. El PG no se aplica directamente sobre el modelo original: se apoya en un adaptador compartido `G` (rango 8) que se fusiona en los pesos del backbone antes de la inferencia, de modo que la LoRA generada actúa como residuo sobre esa base fusionada. La arquitectura interna del trunk se selecciona con `PG_ARCH=v5s`, y la variante concreta (`v5o2`) se define por dos claves de configuración: `decode_head: per_site` y `self_attn_rope`/`cross_attn_rope` a falso.

El entrenamiento se realizó sobre dos corpus: el corpus P2P de 10 tareas (brazos `t9_v5o2` y `t9_v5o3`) y episodios de reseñas de Amazon-2023 (brazo `t10_a23_v5o3`). El objetivo combina entropía cruzada con una *gap loss* que se puntúa contra la CE por fila de `base+G` almacenada en `share_ce.pt`; el brazo `t9_v5o3` es la ablación con `--gap_lambda 0`. El corpus P2P utilizado no es el público: la historia de `longlamp_product_review` se reconstruyó para incluir el cuerpo de la reseña en lugar del título, por lo que entrenar o evaluar con `Zhaoxuan/P2P_data` no reproduce los números publicados. Los checkpoints publicados son únicamente el mejor paso de cada ejecución (`pg_best_step16000.pt`, `pg_best_step15000.pt`, `pg_best_step10000.pt`); no se publican estados de optimizador ni pasos intermedios.

## Capacidades

- Generación de texto condicionada al historial de un usuario concreto mediante una LoRA generada en un solo forward pass.
- Personalización sin fine-tuning por usuario ni optimización en tiempo de inferencia.
- Adaptación multi-tarea: el brazo P2P cubre 10 tareas (escritura de temas, reseñas de producto, generación de abstracts, entre otras según los nombres de tarea del corpus).
- Generación de reseñas de producto personalizadas (brazo Amazon-2023, 3.410 usuarios de test).
- Evaluación de transferencia: los artefactos `transfer_{random,ood}_test.json` permiten comprobar si la condición de usuario se usa realmente.
- Análisis de routing contenido-frente-a-posición mediante los informes `attn_task_layer_*.json`.
- No se declaran capacidades de tool calling, agentes, visión, audio ni modo de razonamiento explícito en la información disponible.

## Casos de uso

- Investigación en personalización eficiente: reproducir el pipeline completo (fusión de `G`, carga del PG, evaluación sobre `random_test` y `ood_test`) para comparar hiperredes generadoras de LoRA frente a fine-tuning por usuario. El repositorio incluye todos los artefactos de evaluación necesarios.
- Generación de reseñas personalizadas: el brazo `t10_a23_v5o3` produce reseñas de producto condicionadas al historial del usuario, con ROUGE-1 de 0,3168 en los 3.410 usuarios de test, frente a 0,2851 con la condición barajada.
- Ablación de objetivos de entrenamiento: comparar `t9_v5o2` (CE + gap loss) con `t9_v5o3` (solo CE) para medir el efecto de la gap loss en exactitud y macro-F1 sobre el mismo corpus y backbone.
- Auditoría de fuga de información: usar los controles `user_shuffle` y `nocross` para verificar que la mejora proviene de la condición real del usuario y no de artefactos del dataset. En Amazon, las tres formas de eliminar la condición caen dentro de 0,0015 de ROUGE-L entre sí.
- Estudio de geometría del espacio de adaptadores: los informes de rango efectivo y coseno entre usuarios permiten analizar cuánta diversidad real introduce el PG (rango efectivo 6,004 de 8, coseno 0,572).
- Routing por tarea y capa: los informes `attn_task_layer_*.json` sirven para estudiar si la atención del PG se guía por contenido o por posición, útil para diseñar hiperredes más interpretables.
- Despliegue de personalización a escala: dado que la LoRA se genera en una pasada, el coste por usuario nuevo es una inferencia de la hiperred, no un entrenamiento; apto para escenarios con muchos usuarios y historiales cortos.

## Benchmarks y rendimiento

P2P `random_test` / `ood_test`, macro sobre las 10 tareas:

| Brazo | Exactitud | Macro-F1 | ROUGE-L |
|---|---|---|---|
| `t9_v5o2` (CE + gap loss) | 0,7377 / 0,7003 | 0,6721 / 0,6109 | 0,2667 / 0,2656 |
| `t9_v5o3` (sin gap loss) | 0,7137 / 0,6514 | 0,6403 / 0,5531 | 0,2686 / 0,2702 |

Geometría de `t9_v5o2`: rango efectivo 6,004 de 8 y coseno entre usuarios 0,572. Frente a una condición con usuarios barajados, gana +0,139 de exactitud en `random_test`.

Amazon-2023, generación de reseñas, `t10_a23_v5o3`, 3.410 usuarios de test:

| Condición | ROUGE-1 | ROUGE-L | METEOR | BLEU |
|---|---|---|---|---|
| `self` | 0,3168 | 0,1592 | 0,1910 | 0,0190 |
| `user_shuffle` | 0,2851 | 0,1431 | 0,1693 | 0,0118 |
| `nocross` | 0,2874 | 0,1435 | 0,1632 | 0,0115 |
| `base+G` | 0,2853 | 0,1446 | 0,1700 | 0,0129 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita. El backbone fusionado ocupa ~15 GB en precisión de entrenamiento; el checkpoint PG añade 3,1 GB y el adaptador `G` 21 MB.
- El script de evaluación oficial usa `torchrun --standalone --nproc_per_node=8`, es decir, 8 GPUs por ejecución de referencia.
- GPU recomendadas: no especificadas por el autor. Por tamaño del backbone, el despliegue en precisión completa requiere GPUs de clase A100 o H100; no se confirma compatibilidad con RTX 4090 en la información disponible.
- Opciones de despliegue: el repositorio proporciona scripts propios (`scripts/merge_shared_lora.py`, `scripts/eval_pg.py`, `scripts/drift_test/eval_pg_temporal.py`). No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque de personalización | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| PG-Personalization (este) | 7B base + PG de 3,1 GB | No disponible | Hiperred que genera LoRA por usuario en una pasada | No disponible | Checkpoints en HF; base fusionado reproducible |
| Qwen2.5-7B-Instruct | 7B | No disponible en esta ficha | Ninguno (modelo base) | No disponible en esta ficha | Público en HF |
| LoRA por usuario (SFT) | 7B + LoRA r8 | No disponible | Fine-tuning individual por usuario | Depende del pipeline | Requiere entrenamiento por usuario |
| G-ctrl (baseline incluido) | 7B + LoRA r8 | No disponible | SFT con rango emparejado, sin PG | No disponible | Incluido en el repo (9 MB) |

No se dispone de datos de benchmarks de los modelos alternativos en la información proporcionada para una comparación cuantitativa directa.

## Limitaciones y advertencias

- Licencia no declarada: no se puede asumir uso comercial permitido sin consultar al autor.
- El modelo base fusionado (~15 GB) no se publica; hay que reconstruirlo y verificar que el `merge_id` resultante sea `af208c939624f71f56ee9dbc8b47c0e4` para los brazos P2P. Un desajuste produce métricas incorrectas sin error de carga.
- Es obligatorio usar el `pg_config.json` que acompaña a cada checkpoint: las claves que definen `v5o2` no cambian ningún parámetro, por lo que una configuración equivocada carga sin aviso y da resultados falsos.
- El corpus P2P no es el público: `longlamp_product_review` se reconstruyó con el cuerpo de la reseña. Entrenar o evaluar con `Zhaoxuan/P2P_data` no reproduce los números.
- `share_ce.pt` está indexado por el índice global del sampler y solo es válido con los flags exactos del entrenamiento original; se usa para reentrenar, no para inferir.
- Los números reportados son de tareas de personalización (exactitud, F1, ROUGE, METEOR, BLEU), no de benchmarks generales de razonamiento o código.
- Riesgo de alucinación y sesgos: no evaluados en la información disponible; el modelo hereda los del backbone Qwen2.5-7B-Instruct.
- Idiomas soportados no declarados; la evaluación se realizó sobre corpus en inglés presumiblemente, pero no se confirma.
- Solo se publica el mejor checkpoint de cada ejecución; no hay pasos intermedios ni estados de optimizador para reanudar entrenamiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/LafouCC/PG-Personalization-ckpt
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-7B-Instruct
- Repositorio de código: https://github.com/…/PG-Personalization (la URL aparece truncada en la model card; no se dispone de la ruta completa)
- Dataset P2P público (no equivalente al usado): https://huggingface.co/datasets/Zhaoxuan/P2P_data
