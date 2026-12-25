# DanieleGammelli/g1-agentic-qwen35-9b-wave1

## Resumen

g1-agentic-qwen35-9b-wave1 es un conjunto de dos checkpoints de ablación ("wave 1") obtenidos mediante ajuste fino supervisado (SFT) agéntico sobre el modelo base Qwen/Qwen3.5-9B, publicado por DanieleGammelli. El objetivo es dotar al modelo de capacidades de robótica encarnada: interpretar observaciones RGB-D de un robot Unitree G1 y emitir llamadas a herramientas (tool calls) estructuradas que controlan acciones de manipulación, como orientación xyz, comandos de pinza y posturas.

El entrenamiento se realizó sobre 256 demostraciones "golden" de Unitree G1 RGB-D con FSDP1 FULL_SHARD en 4 GPU B200 (3 épocas, 48 pasos, cosine anneal completo hasta 0,1x LR). El repositorio contiene dos variantes: `a8/`, con pérdida ponderada por acción (`token_loss_weights` con pesos 0.25 para think, 1.0 para estructura, 2.0 para nombre de herramienta y 3.0 para argumentos), y `a3/`, con profundidad nativa a resolución [832,512] y `max_seq_len` de 122880 tokens.

Es relevante ahora porque documenta de forma rigurosa qué modificaciones de entrenamiento mejoran métricas de contacto y precisión espacial en robótica, y porque el autor advierte explícitamente de que estos checkpoints no están establecidos como superiores al modelo incumbente `R0_ep03`, que debe ejecutarse como control.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (VLM) derivado de Qwen/Qwen3.5-9B |
| Parametros totales | 9B (según el nombre del modelo base Qwen3.5-9B) |
| Parametros activos | no disponible |
| Longitud de contexto | Hasta 122880 tokens en la variante a3 (profundidad nativa); no disponible para a8 |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | other |
| Formato de pesos | safetensors |
| Tarea (pipeline) | robotics |
| Modelo base | Qwen/Qwen3.5-9B |
| Tamano del repo | 37.7 GB |
| Variantes incluidas | a8 (pérdida ponderada por acción), a3 (profundidad nativa) |
| Dataset de entrenamiento | mjf-su/g1-agentic-sft256 (256 demos Unitree G1 RGB-D) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-9B, un modelo de lenguaje multimodal de 9B parámetros, y se ajusta mediante SFT agéntico sobre demostraciones de robótica. El entrenamiento se ejecutó en Mira con 4x B200 usando FSDP1 FULL_SHARD, 3 épocas y 48 pasos, con un cosine anneal completo hasta 0,1x LR. La provenance indica `sft_qwen38 @ 33ec19a`, `policy_sha256=1aeba0d6b4ce1f9c` y el dataset `mjf-su/g1-agentic-sft256`, verificado con SHA256SUMS.txt.

Las dos variantes exploran hipótesis distintas. La variante `a8` aplica una pérdida ponderada por tipo de token (`think` 0.25, `struct` 1.0, `name` 2.0, `args` 3.0), desplazando aproximadamente el 80% del gradiente hacia los argumentos de la llamada a herramienta. La variante `a3` utiliza profundidad nativa a resolución [832,512] con `max_seq_len` de 122880 tokens (4x tokens de profundidad), lo que según el autor abre la puerta a mayor precisión espacial. El coste medido en Mira fue de 87.0 GB de VRAM pico para A3 y 90.7 GB para A5 (variante con profundidad y ViT descongelado), con tiempos de paso de 47-57 segundos y aproximadamente 4.0-4.5 GPU-horas por brazo.

## Capacidades

- Generación de llamadas a herramientas (tool calling) estructuradas para control robótico, con tasa de llamada válida (`valid_tool_call_rate`) de 1.0 en todos los brazos evaluados.
- Razonamiento multi-paso en formato agéntico, con secciones diferenciadas de pensamiento (`think`), estructura, nombre de herramienta y argumentos.
- Percepción visual RGB-D: procesamiento de imágenes de profundidad nativa en la variante a3 (resolución [832,512]).
- Predicción de acciones de manipulación: comandos de pinza, orientación xyz, posturas del robot y selección de herramienta.
- Capacidades multilingües: no disponible.
- Modo de pensamiento: sí, con etiquetas think diferenciadas en la pérdida.
- Soporte de agentes: sí, diseñado para bucles agénticos sobre observaciones del robot Unitree G1.

## Casos de uso

- Control de manipulación robótica en Unitree G1: el modelo recibe observaciones RGB-D y emite tool calls con argumentos de orientación xyz y comandos de pinza. La variante a3 es adecuada cuando se requiere precisión espacial (mean_abs_delta_xyz_m de 0.0893 m, 16% más ajustada que R0_ep03).
- Investigación en ablaciones de entrenamiento: los checkpoints sirven como referencia reproducible para estudiar el efecto de la ponderación de pérdida por tipo de token y de la profundidad nativa en tareas de robótica.
- Evaluación de políticas de selección de herramienta: la variante a8 muestra una compensación clara entre precisión de argumentos (mejor xyz_sign_acc, 0.8222) y selección de herramienta (peor tool_name_acc, 0.5133), útil para estudiar ese trade-off.
- Generación de datos sintéticos de acciones robóticas: el modelo puede producir secuencias de tool calls etiquetadas para aumentar datasets de SFT en robótica.
- Integración en pipelines de simulación: al ser un VLM con tool calling, puede conectarse a entornos simulados para evaluar políticas antes de desplegar en hardware.
- Análisis de fallos en tareas de agarre: el modelo permite auditar tasas de cierre vacío y recall de comandos de pinza, relevantes para depurar políticas de manipulación.
- Benchmarking de modelos multimodales en robótica: los datos de M1, M2 y M3 permiten comparar variantes con métricas deterministas (temperature 0.0).

## Benchmarks y rendimiento

Los resultados publicados corresponden a tres evaluaciones (M1, M2, M3) sobre el conjunto de validación de 36 demos, comparando los brazos A1, A3, A4, A5, A8 y el incumbente R0_ep03.

M1 — validación hold-out época 3 (36 demos):

| Brazo | total | think | args | name | struct | entropy_args |
|---|---|---|---|---|---|---|
| R0_ep03 | 0.3488 | 1.0617 | 0.6288 | 0.0582 | 0.0085 | 0.6264 |
| A1 | 0.3495 | 1.0619 | 0.6356 | 0.0582 | 0.0080 | 0.6186 |
| A3 | 0.3483 | 1.0564 | 0.6350 | 0.0590 | 0.0083 | 0.6201 |
| A4 | 0.3509 | 1.0652 | 0.6395 | 0.0566 | 0.0081 | 0.6278 |
| A5 | 0.3491 | 1.0580 | 0.6379 | 0.0580 | 0.0082 | 0.6330 |
| A8 | 0.3675 | 1.1343 | 0.6270 | 0.0537 | 0.0118 | 0.5847 |

M2 — NLL de tool_args pre-agarre (3 turnos antes de cada cierre; 148 turnos / 3321 tokens de argumento):

| Brazo | m2_pregrasp_args_nll |
|---|---|
| R0_ep03 | 0.6098 |
| A1 | 0.6225 |
| A3 | 0.6218 |
| A4 | 0.6239 |
| A5 | 0.6232 |
| A8 | 0.6093 |

M3 — auditoría decodificada greedy (150 turnos estratificados, temperature 0.0):

| Brazo | tool_name_acc (150) | xyz_sign_acc (141) | mean_abs_delta_xyz_m (70) | median_mag_ratio (70) | close_recall (9) | gripper_cmd_acc (20) | posture_mode_acc (11) |
|---|---|---|---|---|---|---|---|
| R0_ep03 | 0.5867 | 0.7730 | 0.1064 | 0.9550 | 0.4444 | 0.6000 | 0.4545 |
| A1 | 0.5933 | 0.7500 | 0.1031 | 0.9852 | 0.3333 | 0.5500 | 0.1818 |
| A3 | 0.5733 | 0.7914 | 0.0893 | 0.9577 | 0.3333 | 0.5000 | 0.3636 |
| A4 | 0.6000 | 0.7483 | 0.1094 | 0.9053 | 0.2222 | 0.4500 | 0.2727 |
| A5 | 0.5800 | 0.8028 | 0.1155 | 1.0060 | 0.3333 | 0.5500 | 0.2727 |
| A8 | 0.5133 | 0.8222 | 0.0948 | 0.9899 | 0.2222 | 0.4500 | 0.4545 |

`valid_tool_call_rate` = 1.0 en todos los brazos. `rare_posture_n` = 0 en todos los brazos, por lo que `rare_posture_recall` es null. La evaluación M3 es bit-determinista (temperature 0.0, semilla fija), verificada al reproducir todos los valores de A8 en un nodo distinto.

## Requisitos de hardware

- VRAM para inferencia: no disponible en la información proporcionada. Como referencia de entrenamiento, los picos medidos fueron 76-79 GB (A1, A8, R0), 87.0 GB (A3) y 90.7 GB (A5) con `max_seq_len=122880` en B200 de 183 GB.
- GPU recomendadas: no disponibles para inferencia; el entrenamiento se realizó en 4x NVIDIA B200.
- Cabe en GPU consumer: no disponible.
- Opciones de despliegue: el repositorio incluye `chat_template.jinja`, `g1_context_policy.json`, `processor_config.json` y ficheros de tokenizer para paridad con vLLM y SGLang.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento clave | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| g1-agentic-qwen35-9b-wave1 (a8/a3) | 9B | Hasta 122880 (a3) | tool_name_acc 0.5133 (a8) / 0.5733 (a3); xyz_sign_acc 0.8222 (a8) / 0.7914 (a3) | other | Hugging Face (repo 37.7 GB) |
| R0_ep03 (g1-agentic-qwen35-9b-r0) | 9B | no disponible | tool_name_acc 0.5867; close_recall 0.4444; gripper_cmd_acc 0.6000 | other | Hugging Face |
| A1 baseline (mismo experimento) | 9B | no disponible | tool_name_acc 0.5933; xyz_sign_acc 0.7500; close_recall 0.3333 | other | Hugging Face |
| Qwen/Qwen3.5-9B (base) | 9B | no disponible | no disponible | no disponible | Hugging Face |

## Limitaciones y advertencias

- Los checkpoints wave-1 no están establecidos como superiores al incumbente R0_ep03. El autor recomienda ejecutar R0_ep03 como control en lugar de reemplazarlo.
- R0_ep03 mantiene el liderazgo en métricas de contacto: close_recall 0.4444 frente a 0.2222 y gripper_cmd_acc 0.60 frente a 0.45, aunque con n=9 y n=20 respectivamente, por lo que no son concluyentes.
- La variante a8 empeora la selección de herramienta (tool_name_acc 0.5133 frente a 0.6000 de A4) al desplazar aproximadamente el 80% del gradiente hacia argumentos.
- La variante a3 mejora la precisión espacial (mean_abs_delta_xyz_m 0.0893 m) pero sigue siendo aproximadamente 2x el error del profesor (0.045 m).
- `rare_posture_n` = 0 en todos los brazos: la hipótesis de colapso de posturas raras no es testeable con este conjunto de validación.
- El split de validación es un split de semilla disjunta de las mismas 71 tareas de entrenamiento, por lo que `val_nll_unseen_task` es null y no se mide transferencia entre tareas.
- Riesgo de alucinación en tool calls: no disponible en la información proporcionada.
- Sesgos conocidos: no disponible.
- Restricciones de licencia: licencia "other"; no se detallan términos de uso comercial en la información disponible.
- La variante A6 (historial de 6 turnos de imagen) fue cancelada por expandir el schedule de 48 a 1377 pasos y fallar a mitad de ejecución con FileNotFoundError.
- El modelo está especializado en el robot Unitree G1; su uso fuera de ese dominio no está validado.

## Enlaces

- Hugging Face: https://huggingface.co/DanieleGammelli/g1-agentic-qwen35-9b-wave1
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Checkpoint incumbente R0: https://huggingface.co/DanieleGammelli/g1-agentic-qwen35-9b-r0
- Dataset de entrenamiento: https://huggingface.co/datasets/mjf-su/g1-agentic-sft256
