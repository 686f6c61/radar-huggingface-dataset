# Karan-2301/ChessQueenwen-Qwen2.5-1.5B-v3-mixed

## Resumen
ChessQueenwen-Qwen2.5-1.5B-v3-mixed es un adaptador LoRA construido sobre Qwen/Qwen2.5-1.5B-Instruct, publicado por el usuario Karan-2301. Su función no es conversacional general: convierte el modelo base en un predictor de jugadas de ajedrez. Dada una posición en notación FEN y la lista completa de movimientos legales en notación UCI, devuelve una única jugada (por ejemplo, `e2e4`, `g1f3` o `e7e8q`).

El modelo base de Qwen2.5-1.5B-Instruct es un transformer decoder-only de 1,56B parámetros totales con licencia Apache 2.0. El adaptador tiene 18.464.768 parámetros entrenables (el 1,18% del total) y unos 74 MB en safetensors. Se entrenó mediante fine-tuning supervisado (SFT) sobre un dataset mixto de ajedrez, usando Unsloth y TRL.

Es relevante en el ecosistema open source porque demuestra cómo un modelo de 1.5B parámetros puede especializarse en una tarea concreta con un coste de entrenamiento y despliegue mínimo, viable en GPU de consumo e incluso en CPU. Además, v3 sirve de checkpoint base sobre el que se apila el adaptador v4 (DPO).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (base Qwen2.5-1.5B-Instruct) con adaptador LoRA (PEFT) |
| Parametros totales | 1,56B en el modelo base; 18.464.768 entrenables en el adaptador (1,18%) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (el base se entrenó cargado en 4-bit; el adaptador es safetensors sin cuantizar) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT LoRA); requiere merge con el modelo base para inferencia completa |

## Arquitectura y entrenamiento
El adaptador se aplica sobre una arquitectura transformer decoder-only densa: el checkpoint Qwen2.5-1.5B-Instruct, cargado en 4-bit mediante la versión BNB-4bit de Unsloth y entrenado con `FastLanguageModel` de Unsloth junto a `SFTTrainer` de TRL. La configuración LoRA es rango 16, alpha 32 y dropout 0.0, aplicada sobre los siete módulos de proyección del bloque Qwen (`q_proj`, `k_proj`, `v_proj`, `o_proj`, `gate_proj`, `up_proj`, `down_proj`). El adaptador se guardó con PEFT 0.22.0.

El entrenamiento es SFT sobre "un dataset mixto de ajedrez" (composición exacta y número de tokens no disponibles). El prompt de entrenamiento, `CHESS_POSITION_TO_BEST_MOVE`, se renderiza con la plantilla ChatML de Qwen2.5; el objetivo es siempre un único movimiento en UCI. El modelo depende críticamente de la lista de movimientos legales proporcionada en el prompt, por lo que hay que pasarla siempre completa. v3 es el checkpoint base que usa v4 (DPO) mediante un delta aplicado sobre el modelo v3 ya fusionado.

## Capacidades
- Predicción de jugadas de ajedrez: recibe FEN + lista de movimientos legales y devuelve una jugada UCI.
- Soporte de promociones UCI (5 caracteres, por ejemplo `e7e8q`).
- Generación de texto en el formato chat de Qwen2.5 (ChatML) con su plantilla incluida (`chat_template.jinja`) y los ficheros del tokenizador.
- Razonamiento de una sola jugada, sin multi-step reasoning ni planificación.
- No hay soporte de tool calling, function calling, agentes, visión ni audio documentado.
- Capacidades multilingües: no disponibles.
- Modo thinking: no disponible.

## Casos de uso
- Predicción de jugada en pipelines de análisis: dado un tablero generado con `python-chess`, se construye el prompt con FEN y lista UCI y se obtiene una propuesta de jugada a integrar en un motor o en un estudio de partidas. El tamaño de 1.56B permite un despliegue barato.
- Prototipado de asistentes de ajedrez: se puede incrustar en una interfaz que sugiera una jugada a jugadores inexpertos, con validación de pertenencia a la lista legal.
- Generación de datos sintéticos de ajedrez: usar el modelo para etiquetar posiciones con una jugada candidata y luego filtrar por corrección con un motor clásico (Stockfish) para construir pares de entrenamiento.
- Evaluación de modelos pequeños en tareas de razonamiento restrictivo: sirve como referencia de cómo un LoRA sobre un base de 1.5B aprende una tarea de salida estructurada, útil en investigación sobre SFT.
- Pruebas de integración con PEFT/TRL: el adaptador incluye tokenizador y plantilla, por lo que es un ejemplo reproducible de merge LoRA + inferencia greedy en CUDA, CPU y GPU.
- Base para experimentos de refuerzo: al ser el punto de partida del adaptador v4 (DPO), se usa como línea base para comparar frente a mejoras posteriores de preferencia.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware
- VRAM estimada: el adaptador es de 74 MB; el modelo base Qwen2.5-1.5B en bfloat16/float16 ocupa aproximadamente 3 GB, por lo que la inferencia requiere del orden de 3 a 4 GB de VRAM (estimación a partir del tamaño nominal, no confirmada en la información proporcionada).
- GPU recomendadas: la model card indica que funciona en GPU con bfloat16/float16, sin especificar modelos concretos.
- Cabe en GPU de consumo: el modelo base de 1.5B cabe en tarjetas con 4 GB o más de VRAM; la model card no cita tarjetas concretas.
- CPU: la propia model card indica que también funciona en CPU en float32 (con penalización de latencia no cuantificada).
- Despliegue: uso principal mediante `transformers` + `peft` (`PeftModel.from_pretrained` y `merge_and_unload`) en CUDA o CPU; la generación recomendada es greedy (`do_sample=False`, `max_new_tokens=8`).
- Latencia y throughput: no disponibles. La model card recomienda fusionar el LoRA para acelerar la inferencia.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ChessQueenwen-Qwen2.5-1.5B-v3-mixed | 1.56B base + 18,46M adaptador | no disponible | sin benchmarks publicados | Apache 2.0 | HF, adaptador PEFT |
| ChessQueenwen-Qwen2.5-1.5B-v2-puzzles | 1.56B base + adaptador | no disponible | sin benchmarks publicados | no disponible | HF (familia ChessQueenwen) |
| ChessQueenwen-Qwen2.5-1.5B-v4 | 1.56B base + delta DPO sobre v3 | no disponible | sin benchmarks publicados | no disponible | HF |
| Qwen/Qwen2.5-1.5B-Instruct | 1.56B | no disponible en esta ficha | sin datos en la información disponible | Apache 2.0 | HF |

## Limitaciones y advertencias
- No es un motor de ajedrez: la model card indica explícitamente que es un modelo de 1.5B parámetros con adaptador LoRA y comete errores tácticos y posicionales.
- Depende de la lista de movimientos legales del prompt; si esa lista falta o está incompleta, el modelo puede generar jugadas ilegales. Hay que validar `move in legal_moves` y, si corresponde, restringir logits a un trie de jugadas legales.
- Hay que usar el prompt exacto y la plantilla ChatML incluida; cambiar el formato degrada la salida.
- Se recomienda decodificación greedy; la model card advierte de que los adaptadores no están ajustados para sampling.
- Sesgos: no documentados.
- Riesgo de alucinación: el modelo puede devolver una cadena que no sea una jugada legal o válida; se debe validar siempre.
- Idiomas: no disponibles.
- Licencia Apache 2.0, pero el uso real del adaptador está condicionado por la del modelo base (Qwen2.5-1.5B-Instruct, Apache 2.0). Para usar v4 es obligatorio cargar y fusionar antes el v3 sobre Qwen2.5-1.5B-Instruct.
- El repo tiene 0 descargas y 0 likes en el momento de la ficha, por lo que no hay evidencia de uso en producción.

## Enlaces
- Hugging Face del modelo: https://huggingface.co/Karan-2301/ChessQueenwen-Qwen2.5-1.5B-v3-mixed
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct
- Checkpoint 4-bit de base usado en entrenamiento: https://huggingface.co/unsloth/Qwen2.5-1.5B-Instruct-unsloth-bnb-4bit
- Adaptador v4: https://huggingface.co/Karan-2301/ChessQueenwen-Qwen2.5-1.5B-v4
