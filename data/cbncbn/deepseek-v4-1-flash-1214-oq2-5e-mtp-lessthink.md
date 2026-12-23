# CBNCBN/DeepSeek-V4.1-Flash-1214-oQ2.5e-mtp-lessthink

## Resumen

DeepSeek-V4.1-Flash-1214-oQ2.5e-mtp-lessthink es una edición de pesos del cuantizado mlx-community/DeepSeek-V4.1-Flash-1214-oQ2.5e-mtp, publicado por el usuario CBNCBN en Hugging Face. No es un modelo nuevo: es una modificación quirúrgica del modelo base que elimina una dirección de "reflexión / segunda comprobación" del residual stream, con el objetivo de reducir el gasto de tokens de razonamiento sin degradar la precisión. El resultado es un reemplazo directo del cuantizado original, con la misma configuración, tamaño y velocidad de decodificación.

El modelo subyacente es DeepSeek-V4.1-Flash, una arquitectura MoE de DeepSeek con 102.433.367.858 parámetros totales según los metadatos del Hub, distribuida en 54 shards (51 modificados en esta edición). La edición se aplica sobre el cuantizado oQ2.5e en formato MLX, pensado para ejecución en Apple Silicon mediante oMLX/mlx. La licencia es MIT.

Su relevancia radica en que demuestra una técnica de edición de pesos aplicable dentro de un cuantizado existente, sin necesidad de los pesos FP originales, que reduce entre un 11 % y un 37 % los tokens de salida en benchmarks de matemáticas, código, ciencia y tareas agénticas, manteniendo la precisión dentro del ruido entre ejecuciones.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (deepseek_v41) con capas MTP/DSpark; detalles internos no disponibles |
| Parametros totales | 102.433.367.858 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (mediciones realizadas hasta 26K tokens) |
| Tipos de cuantizacion | oQ2.5e (cuantización oQ de mlx-community); edición aplicada sobre la rejilla del propio cuantizado |
| Idiomas soportados | no disponible (benchmarks únicamente en inglés) |
| Licencia | MIT |
| Formato de pesos | safetensors (MLX), 54 shards, repo de 342,7 GB |

## Arquitectura y entrenamiento

El modelo base es DeepSeek-V4.1-Flash, una arquitectura MoE con capas de draft MTP/DSpark para decodificación especulativa. Los metadatos del Hub indican 102.433.367.858 parámetros totales, pero no se dispone de información sobre parámetros activos, número de tokens de entrenamiento, composición del dataset ni si hubo RLHF o DPO. La edición no modifica las capas de draft MTP/DSpark.

La innovación técnica de esta ficha es el método de edición de pesos, basado en SEAL (Chen et al., 2025). Se extrajeron trazas de razonamiento del propio modelo sobre 144 problemas de MATH y LiveCodeBench, se dividieron por párrafos y se etiquetaron con palabras marcadoras en tres categorías: reflexión ("wait", "hmm", "let me double-check"), transición ("alternatively", "another approach") y ejecución. Se calculó la dirección r = media(reflexión ∪ transición) − media(ejecución) en el residual stream (entrada HC) de la capa 24. Después se editó cada escritor del residual (salida de atención `wo_b`, down-projections de expertos compartidos y enrutados `w2`, filas de valor de Engram y embedding de tokens) como W ← W − r rᵀ W.

La edición se realizó dentro del cuantizado existente, sin pesos FP originales: se conservan escalas y sesgos de oQ y solo se modifican los códigos enteros, redondeando a la rejilla del cuantizado y avanzando un paso los códigos más baratos por columna hasta eliminar la proyección sobre r. El residuo es ≤ 1,2 % del componente original en cada tipo de escritor. El componente r en el residual stream cae aproximadamente 400×, mientras el resto del residual difiere entre un 14 % y un 19 % (coseno 0,985). El repositorio incluye `direction_r.npy` (5120 × float32), `bake.py` para reproducir la edición y sumas SHA256 de verificación.

## Capacidades

- Generación de texto y razonamiento con modo thinking y presupuesto de tokens configurable (medido con 16K).
- Razonamiento matemático (AIME 2025+2026, MATH-500) y científico (GPQA-Diamond).
- Generación y evaluación de código (LiveCodeBench v6 hard).
- Tool calling / function calling (evaluado con BFCL).
- Tareas agénticas multi-paso sobre repositorios (4 tareas × 3 ejecuciones con límite de 45 minutos).
- Decodificación especulativa mediante capas MTP/DSpark.
- Reducción de sobre-razonamiento: menos tokens de reflexión y transición, misma precisión dentro del ruido.
- Capacidades multilingües: no disponibles; los benchmarks son solo en inglés.

## Casos de uso

- Razonamiento matemático en producción: el modelo mantiene 59/60 en AIME 2025+2026 con un 19 % menos de tokens de salida y un 25 % menos de mediana por tarea, lo que reduce coste y latencia en pipelines de resolución de problemas.
- Generación de código asistida: con 33/40 en LiveCodeBench v6 hard y un 11 % menos de tokens, es adecuado para autocompletado y revisión de código donde el presupuesto de razonamiento es el cuello de botella.
- Evaluación científica y QA de dominio: 181/198 en GPQA-Diamond con un 37 % menos de tokens y un 47 % menos de mediana por tarea, útil en sistemas de preguntas y respuestas técnicas con límites de tiempo.
- Agentes sobre repositorios: en tareas agénticas de 45 minutos, 10/12 ejecuciones completadas frente a 8/12 del original, con un 31 % menos de tokens; adecuado para agentes que editan código y deben terminar dentro de un presupuesto de tiempo.
- Tool calling en asistentes: soporta BFCL (26/30 en esta edición) y puede integrarse en asistentes con llamadas a funciones; conviene revisar el caso conocido de relleno de argumentos opcionales.
- Despliegue local en Apple Silicon: al ser un reemplazo directo del cuantizado MLX, se carga igual que el original en oMLX/mlx sobre Mac Studio de 256 GB, con velocidad de decodificación sin cambios (60,1 vs 60,7 tok/s en contexto corto; 76,4 vs 71,8 tok/s a 26K).
- Reducción de coste en inferencia con presupuesto de thinking: al recortar tokens de reflexión, encaja en entornos donde el presupuesto de razonamiento (16K) limita el throughput.

## Benchmarks y rendimiento

Resultados publicados por el autor (una ejecución por modelo, oMLX 0.8.6rc2, reasoning high, thinking budget 16K, MTP activado, T 1.0 / top_p 1.0):

| Benchmark | Original correcto | Editado correcto | Tokens de salida | Mediana por tarea |
|---|---|---|---|---|
| AIME 2025 + 2026 (60) | 59 | 59 | −19 % | −25 % |
| LiveCodeBench v6, hard (40) | 34 | 33 | −11 % | −19 % |
| GPQA-Diamond (198) | 178 | 181 | −37 % | −47 % |
| MATH-500 subset (50, sin presupuesto) | 48 | 49 | −20 % | no disponible |
| Tareas agénticas de repo (4 × 3, 45 min) | 8/12 | 10/12 | −31 % | 0 vs 7 ejecuciones agotaron el tiempo |
| BFCL (30, T 0) | 27 | 26 | no disponible | no disponible |

Velocidad de decodificación y aceptación MTP sin cambios: 60,1 vs 60,7 tok/s en contexto corto y 76,4 vs 71,8 tok/s a 26K. El autor advierte que los resultados son de una sola ejecución a T 1.0 y que las victorias y derrotas por tarea están dentro del ruido; la señal consistente es la reducción de tokens. Corrección del 2026-12-22: LiveCodeBench se listó inicialmente como 31 vs 32 y se recalificó a 34 vs 33 tras corregir un fallo del verificador con `sys.stdin.buffer.readline()` y `sys.stdout.buffer`.

## Requisitos de hardware

- VRAM/RAM estimada: el repo ocupa 342,7 GB en disco; el autor lo ejecutó en un Apple Mac Studio con 256 GB de memoria unificada. `bake.py` alcanzó un RSS pico de aproximadamente 100 GB al aplicar la edición.
- GPU recomendadas: no disponibles para el formato MLX; el modelo está orientado a Apple Silicon (M-series). No se han publicado requisitos para GPU NVIDIA.
- Cabe en GPU de consumo: no disponible; el tamaño de 102,4 mil millones de parámetros y 342,7 GB de repo exceden la memoria de GPU de consumo convencionales.
- Opciones de despliegue: oMLX/mlx (probado con oMLX 0.8.6rc2). No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 60,1 tok/s en contexto corto y 76,4 tok/s a 26K en Mac Studio de 256 GB; la edición no altera la velocidad de decodificación ni la aceptación MTP.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DeepSeek-V4.1-Flash-1214-oQ2.5e-mtp-lessthink (esta ficha) | 102.433.367.858 | no disponible | AIME 59/60, GPQA 181/198, LCB 33/40 con −11 % a −37 % tokens | MIT | Hugging Face, MLX |
| mlx-community/DeepSeek-V4.1-Flash-1214-oQ2.5e-mtp (base) | 102.433.367.858 | no disponible | AIME 59/60, GPQA 178/198, LCB 34/40 | MIT | Hugging Face, MLX |
| CBNCBN/DeepSeek-V4.1-Flash-1214-oQ2.5h-lessthink-lora (adaptador para oQh v2) | no disponible | no disponible | no disponible | no disponible | Hugging Face |

No se dispone de datos de otros modelos comparables de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- Los benchmarks son de una sola ejecución por modelo a T 1.0; las diferencias por tarea están dentro del ruido y no debe interpretarse como una mejora de inteligencia.
- Solo se ha evaluado en inglés; no hay datos de rendimiento multilingüe.
- Diferencia conocida en BFCL: en `simple_379` el modelo editado rellena un argumento opcional `timezone` que la referencia espera vacío (reproducible a T 0).
- El efecto de reducción de tokens se midió con presupuesto de thinking de 16K; sin presupuesto el efecto es probablemente mayor (MATH subset: −20 %).
- La edición modifica 51 de 54 shards y altera el residual stream en un 14-19 % fuera de la dirección r; no es una copia bit a bit del original.
- Requiere hardware Apple Silicon con memoria suficiente (probado en Mac Studio de 256 GB); no hay soporte documentado para GPU NVIDIA ni para otros motores de inferencia.
- Licencia MIT del modelo y del cuantizado; el método SEAL procede de Chen et al. (2025) y debe citarse.
- Riesgo de alucinación no evaluado específicamente en la información disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/CBNCBN/DeepSeek-V4.1-Flash-1214-oQ2.5e-mtp-lessthink
- Modelo base: https://huggingface.co/mlx-community/DeepSeek-V4.1-Flash-1214-oQ2.5e-mtp
- Adaptador LoRA para oQh v2: https://huggingface.co/CBNCBN/DeepSeek-V4.1-Flash-1214-oQ2.5h-lessthink-lora
- Repositorio oQ / oMLX: https://github.com/jundot/omlx
- Referencia del método SEAL: Chen et al., 2025, "SEAL: Steerable Reasoning Calibration of Large Language Models for Free" (sin enlace directo en la información proporcionada)
