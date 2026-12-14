# CKL/Ministral-3B-Armageddon-0.1

## Resumen

Ministral-3B-Armageddon-0.1 es un checkpoint de investigación publicado por CKL (equipo liderado por C-K-Loan) que parte del modelo base mistralai/Ministral-3-3B-Base-2512. El modelo ha sido entrenado mediante SFT de profesor (Mistral Small 4, 119B) seguido de self-play GRPO al estilo SPIRAL para jugar a un juego de artillería por turnos en 2D inspirado en Worms Armageddon, con recompensas verificables. El objetivo del experimento es comprobar si el entrenamiento con RL en un juego de física transfiere capacidades de razonamiento a benchmarks generales.

El checkpoint enviado a la competición WhiteCircle Halo es la carpeta `ckpt/step-0120`, que corresponde a 25 pasos de SFT más 60 actualizaciones de self-play (145 pasos de optimizador en total). El modelo alcanza una puntuación de 0,167 frente a un bot scriptado en 240 partidas, superando al profesor (0,129) y muy por encima del base (0,004), con una tasa de respuestas inválidas del 0,9 % frente al 77 % del base. Sin embargo, la transferencia a benchmarks generales es negativa: 0,321 frente a 0,368 del base.

El repositorio ocupa 77 GB e incluye múltiples checkpoints intermedios de la ejecución de self-play, no solo el modelo enviado. La model card advierte explícitamente que el modelo no está ajustado para uso general. La licencia es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de Ministral 3 3B Base) |
| Parametros totales | 3B (modelo base) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (repo con pesos safetensors sin cuantizar) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (carpetas `ckpt/step-NNNN/`, solo pesos) |

## Arquitectura y entrenamiento

El modelo parte de Ministral 3 3B Base, un transformer decoder-only de 3B parámetros. Sobre esa base se aplica un entrenamiento en dos etapas con un total de 145 pasos de optimizador. La primera etapa es SFT de profesor: se generan 2.180 muestras de turno haciendo que Mistral Small 4 (119B, razonamiento desactivado) juegue contra sí mismo durante 712 partidas en 8 tipos de mapa, descartando tablas, conservando solo los movimientos del ganador y eliminando disparos que dañan más al tirador que al enemigo. El estudiante se entrena 207 pasos sobre esos movimientos con batch size 32 y LR 1e-5; sin embargo, se selecciona el checkpoint de 25 pasos porque ya ha aprendido el formato del juego y conserva la menor pérdida en transferencia.

La segunda etapa es self-play GRPO al estilo SPIRAL, adaptado de los trabajos citados (SPIRAL, GameSmith). El modelo juega contra sí mismo en un mapa nuevo por partida, con un asiento entrenado y cada mapa jugado dos veces (una desde cada asiento) para eliminar la ventaja del primer turno. La recompensa es por partida: +1 victoria, 0 empate, -1 derrota y -1,5 si hay movimiento inválido (que termina la partida). El checkpoint enviado corresponde a 60 actualizaciones de self-play; las actualizaciones 80 y 100 colapsan en tablas por límite de rondas. El coste total del entrenamiento reportado es de 45 dólares.

## Capacidades

- Juego de artillería por turnos: el modelo genera movimientos válidos (caminar, saltar, disparar) con potencia y ángulo en un mapa 2D destructible con gravedad y viento.
- Formato estructurado de acciones: produce respuestas en el formato del motor del juego con una tasa de invalidez del 0,9 %.
- Razonamiento espacial y de física acotado al dominio del juego (trayectorias, daño, resultados de movimiento).
- Planificación multi-turno dentro de una partida (longitud media de 8,7 rondas en evaluación).
- No se reporta soporte de tool calling, function calling, agentes generales, visión ni audio.
- Capacidades multilingües: no disponibles en la información proporcionada.
- No hay modo thinking ni capacidades especiales fuera del dominio del juego.

## Casos de uso

- Investigación en RL con recompensas verificables: el checkpoint sirve como referencia reproducible para estudiar self-play GRPO en dominios de física, con curvas de entrenamiento y checkpoints intermedios disponibles.
- Estudio de transferencia negativa: permite analizar por qué el entrenamiento en un juego de física degrada el rendimiento en benchmarks generales (0,321 frente a 0,368 del base) y comparar con la literatura de RLVR.
- Evaluación de agentes en entornos con acciones estructuradas: el modelo puede usarse como baseline de un agente que debe emitir acciones válidas en un motor de juego con reglas estrictas.
- Benchmarking de robustez de formato: su tasa de invalidez del 0,9 % lo hace útil para probar pipelines de parsing y validación de acciones en entornos simulados.
- Reproducción de experimentos de bajo coste: el entrenamiento completo costó 45 dólares, lo que lo convierte en un caso práctico para equipos con presupuesto limitado que quieran replicar un ciclo SFT + GRPO.
- Demostración interactiva: el Space `agent-armageddon-play` permite jugar contra el modelo y observar su comportamiento en partidas reales.
- No es adecuado para atención al cliente, generación de código en producción, matemáticas generales ni tareas de propósito general.

## Benchmarks y rendimiento

Datos reportados en la model card (evaluación con semilla 0, 240 partidas contra bot scriptado salvo donde se indique):

| Metrica | Base | SFT 25 pasos | SFT 207 pasos | SFT 25 + self-play 60 upd. (enviado) | Profesor |
|---|---|---|---|---|---|
| Puntuacion vs bot | 0,004 | 0,123 | 0,215 | 0,167 | 0,129 |
| Respuestas invalidas | 77 % | 4,7 % | 1,1 % | 0,9 % | 4,2 % |
| Tasa de acierto | 1,2 % | 7,9 % | 9,0 % | 7,4 % | 11,2 % |
| Duracion de partida (rondas) | 0,3 | 6,5 | 8,1 | 8,7 | 6,0 |
| Longitud de respuesta (tokens) | 2.498 | 1.038 | 925 | 937 | 1.060 |
| Transferencia (1.275 items, 12 benchmarks) | 0,368 | 0,296 | 0,233 | 0,321 | no disponible |
| Game QA (200 preguntas) | 1,5 % | 3,4 % | no medido | 3,3 % | 7,5 % |
| Respuestas en bucle (juez White Circle, 100 respuestas) | 43 % | no disponible | no disponible | 12 % | no disponible |

El modelo enviado obtiene 0,193 de media en 3 semillas de mapa nuevas y una puntuación de transferencia de 0,321 frente a 0,368 del base: no hay transferencia positiva. El Game QA (6.700 preguntas verificadas por el motor, 300 reservadas) resultó demasiado difícil tanto para el estudiante como para el profesor (1-4 % y 7,5 % de acierto).

## Requisitos de hardware

- VRAM estimada para inferencia en fp16: aproximadamente 6-7 GB para un modelo de 3B parámetros; en cuantización de 8 bits, unos 3-4 GB; en 4 bits, unos 2-3 GB (estimación genérica para 3B, no confirmada en la información disponible).
- GPU recomendadas: A100, H100 o L40S para evaluación a gran escala; RTX 4090 o RTX 3090 suficientes para inferencia en fp16.
- Cabe en GPU de consumo: sí, en RTX 4090, RTX 3090, RTX 4080 y GPUs con 8 GB o más en cuantización.
- Opciones de despliegue: el repositorio solo contiene pesos safetensors sin tokenizer ni configuración de inferencia documentada; no se confirma compatibilidad con vLLM, llama.cpp, Ollama o TGI. La evaluación oficial se realiza con `crater-live/tools/eval_fresh.py` del repositorio de código asociado.
- Latencia y throughput: no disponibles. El modelo genera respuestas de unos 937 tokens de media en el dominio del juego.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en el juego | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Ministral-3B-Armageddon-0.1 | 3B | no disponible | 0,167 vs bot | Apache 2.0 | Hugging Face (repo de 77 GB) |
| Ministral 3 3B Base (mistralai) | 3B | no disponible | 0,004 vs bot | Apache 2.0 | Hugging Face |
| Mistral Small 4 (profesor, 119B) | 119B | no disponible | 0,129 vs bot | no disponible | no disponible |

La comparación con alternativas de propósito general (por ejemplo, otros modelos de 3B para razonamiento) no está disponible en la información proporcionada, ya que este checkpoint está especializado en un dominio concreto y no se han publicado resultados en benchmarks estándar como MMLU o HumanEval.

## Limitaciones y advertencias

- No está ajustado para uso general: la model card lo indica explícitamente; su utilidad fuera del juego es marginal.
- Transferencia negativa: el modelo pierde 0,047 puntos de transferencia respecto al base (0,321 frente a 0,368) en 12 benchmarks públicos.
- Riesgo de alucinación y respuestas en bucle: el 12 % de las respuestas evaluadas por el juez White Circle se consideran bucles, aunque mejora el 43 % del base.
- Colapso en checkpoints posteriores: las actualizaciones 80 y 100 del self-play degeneran en tablas por límite de rondas; solo `step-0120` es utilizable.
- Dependencia del formato del motor: el modelo espera un formato de acción concreto (potencia y ángulo); fuera de ese esquema su comportamiento no está caracterizado.
- Idiomas y contexto: no se documentan idiomas soportados ni longitud de contexto; no se recomienda su uso en tareas multilingües o de contexto largo.
- Licencia Apache 2.0 permite uso comercial, pero el modelo no ofrece garantías de calidad fuera del dominio del juego.
- Repositorio de 77 GB con múltiples checkpoints: conviene descargar solo la carpeta `ckpt/step-0120` para evitar consumo innecesario de almacenamiento.
- Sin datos de sesgos: no se han publicado evaluaciones de sesgo en la información disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/CKL/Ministral-3B-Armageddon-0.1
- Informe interactivo y demo: https://huggingface.co/spaces/CKL/agent-armageddon-report
- Jugar contra el modelo: https://huggingface.co/spaces/CKL/agent-armageddon-play
- Modelo base: https://huggingface.co/mistralai/Ministral-3-3B-Base-2512
- Paper SPIRAL: https://arxiv.org/abs/2506.24119
- Paper GameSmith: https://arxiv.org/abs/2610.13995
- Referencias adicionales citadas en la model card: https://arxiv.org/abs/2506.08011, https://arxiv.org/abs/2604.17696, https://arxiv.org/abs/2505.19914, https://arxiv.org/abs/2604.11805, https://arxiv.org/abs/2505.24760, https://arxiv.org/abs/2609.34214, https://arxiv.org/abs/2510.15414, https://arxiv.org/abs/2610.06204, https://arxiv.org/abs/2601.16276, https://arxiv.org/abs/2601.08584
- Vídeo de referencia del juego: https://www.youtube.com/watch?v=05SbgPklysM
