# CKL/agent-armageddon-t4-selfplay-ckpts

## Resumen
Agent Armageddon es un experimento de investigación publicado por el usuario CKL que entrena un modelo de 3B parámetros (Ministral-3-3B-Base-2512) para jugar a un juego de artillería 2D inspirado en Worms Armageddon. El objetivo no es crear un asistente general, sino comprobar si el aprendizaje por refuerzo con recompensas verificables (RLVR) y el self-play estilo SPIRAL en un juego de física transfieren capacidades de razonamiento a benchmarks externos. El modelo se entrenó con SFT de un profesor de 119B (Mistral Small 4) seguido de GRPO self-play, con un coste declarado de 45 dólares.

El repositorio contiene los checkpoints del run de self-play (100 updates, donde un update equivale a dos pasos de optimizador). El checkpoint enviado a la competición WhiteCircle Halo es `ckpt/step-0120` (25 pasos de SFT más 60 updates de self-play). El autor advierte explícitamente que el modelo no está ajustado para uso general y que los checkpoints posteriores (update 80 y 100) colapsan en tablas por límite de rondas.

La relevancia actual reside en el resultado negativo del experimento: el modelo iguala al profesor en habilidad dentro del juego (0,167 frente a 0,129 contra un bot scriptado), pero no muestra transferencia positiva a métricas externas (0,321 frente a 0,368 del modelo base).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Ministral-3-3B-Base-2512) |
| Parametros totales | 3B (según modelo base) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento
El modelo parte de `mistralai/Ministral-3-3B-Base-2512` (revisión `6f9c4b12a95b139af68670a6713616b757923735`) y se entrena en dos fases con un total de 145 pasos de optimizador. La primera fase es SFT con datos generados por el profesor Mistral Small 4 (119B, razonamiento desactivado) jugando contra sí mismo durante 712 partidas en 8 tipos de mapa; se descartan tablas, se conservan los movimientos del ganador y se eliminan disparos que dañan más al tirador que al enemigo, resultando en 2.180 muestras de turno. El estudiante se entrena 207 pasos con batch size 32 y LR 1e-5, pero se continúa el RL desde el checkpoint de 25 pasos porque ya ha aprendido el formato del juego y presenta la menor pérdida en transferencia.

La segunda fase es GRPO self-play inspirado en SPIRAL y GameSmith. El modelo juega contra sí mismo en un mapa nuevo por partida; se entrena un asiento y cada mapa se juega dos veces, una desde cada asiento. La recompensa es por partida: +1 victoria, 0 empate, -1 derrota, y un movimiento inválido termina la partida con -1,5. Los turnos se resuelven en paralelo para eliminar la ventaja de primer jugador. El juego consiste en dos gusanos sobre un mapa 2D destructible que caminan, saltan y disparan con potencia y ángulo afectados por gravedad y viento.

## Capacidades
- Juego de artillería 2D por turnos: selección de potencia y ángulo, movimiento y salto sobre mapa destructible con gravedad y viento.
- Generación de respuestas en formato estructurado de movimiento del juego.
- Razonamiento de planificación a corto plazo dentro de la partida (8,7 rondas de media).
- No se ha verificado soporte de tool calling, function calling ni agentes multi-paso.
- Capacidades multilingües: no disponibles (el modelo no está ajustado para uso general).
- No se ha verificado modo de razonamiento extendido, visión ni audio.

## Casos de uso
- Investigación en RLVR y self-play: el checkpoint `ckpt/step-0120` sirve como referencia reproducible para estudiar si el entrenamiento en juegos de física transfiere a razonamiento; el autor documenta el resultado negativo (transferencia 0,321 frente a 0,368 del base).
- Evaluación de agentes en entornos con recompensa verificable: el modelo puede integrarse en el repositorio `crater-live` mediante `eval_fresh.py` para medir habilidad contra bots scriptados en 8 tipos de mapa.
- Estudio de colapso en self-play: los checkpoints de update 80 y 100 documentan un caso de colapso a tablas por límite de rondas, útil como material didáctico sobre inestabilidad en GRPO.
- Benchmark de formatos de salida: el modelo reduce las respuestas inválidas del 77% (base) al 0,9%, lo que permite estudiar cómo el SFT y el RL moldean el cumplimiento de formato.
- Demo interactiva: el Space `agent-armageddon-play` permite jugar contra el modelo para evaluar cualitativamente su política de disparo y movimiento.
- Análisis de coste computacional: el run completo (145 pasos de optimizador, 45 dólares) sirve como referencia de coste para experimentos de RL a pequeña escala con modelos de 3B.

## Benchmarks y rendimiento

| Metrica | Base | SFT 25 pasos | SFT 207 pasos | SFT 25 + self-play 60 updates | Profesor |
|---|---|---|---|---|---|
| Puntuación vs bot | 0,004 | 0,123 | 0,215 | 0,167 | 0,129 |
| Respuestas inválidas | 77% | 4,7% | 1,1% | 0,9% | 4,2% |
| Tasa de acierto | 1,2% | 7,9% | 9,0% | 7,4% | 11,2% |
| Duración de partida (rondas) | 0,3 | 6,5 | 8,1 | 8,7 | 6,0 |
| Longitud de respuesta (tokens) | 2.498 | 1.038 | 925 | 937 | 1.060 |
| Transferencia (1.275 ítems, 12 benchmarks) | 0,368 | 0,296 | 0,233 | 0,321 | no disponible |
| Game QA (200 preguntas) | 1,5% | 3,4% | no medido | 3,3% | 7,5% |
| Respuestas en bucle (juez White Circle, 100 respuestas) | 43% | no disponible | no disponible | 12% | no disponible |

El modelo enviado obtiene 0,167 contra el bot scriptado en 240 partidas (seed-0) y 0,193 de media sobre 3 seeds de mapa nuevo. La transferencia es de 0,321 frente a 0,368 del base: no hay transferencia positiva.

## Requisitos de hardware
- VRAM estimada para inferencia: no disponible en la información proporcionada; por tamaño (3B), cabría en GPUs de consumo con cuantización, pero el repositorio solo publica pesos safetensors sin cuantizaciones.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no confirmada; el modelo base de 3B suele caber en RTX 3090/4090 en precisión reducida, pero no hay datos publicados para este checkpoint.
- Opciones de despliegue: no se documentan vLLM, llama.cpp, Ollama ni TGI; la evaluación se realiza con `python3 crater-live/tools/eval_fresh.py` desde el repositorio de código.
- Latencia y throughput: no disponibles.
- Tamaño del repositorio: 77,0 GB (incluye múltiples checkpoints con `MANIFEST.json` de tamaño y sha256 por archivo).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en juego | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Agent Armageddon (este) | 3B | no disponible | 0,167 vs bot; transferencia 0,321 | Apache 2.0 | Hugging Face, 0 descargas, 0 likes |
| Ministral-3-3B-Base-2512 | 3B | no disponible | 0,004 vs bot; transferencia 0,368 | Apache 2.0 | Modelo base público |
| Mistral Small 4 (profesor) | 119B | no disponible | 0,129 vs bot; Game QA 7,5% | no disponible | Usado solo como profesor |

No se dispone de otros modelos comparables de la misma categoría (agentes entrenados para juegos de artillería con self-play GRPO) en la información proporcionada.

## Limitaciones y advertencias
- El autor declara explícitamente que el modelo no está ajustado para uso general.
- No hay transferencia positiva a benchmarks externos: 0,321 frente a 0,368 del modelo base en 1.275 ítems de 12 benchmarks.
- Los checkpoints de update 80 y 100 colapsan en tablas por límite de rondas; solo `ckpt/step-0120` es utilizable.
- El modelo iguala al profesor por fiabilidad (0,9% de respuestas inválidas frente a 4,2%), no por puntería (7,4% de acierto frente a 11,2%).
- Riesgo de alucinación en preguntas sobre el propio juego: 3,3% de acierto en Game QA frente al 7,5% del profesor.
- Sesgos conocidos: no disponibles.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el modelo carece de utilidad fuera del juego.
- El repositorio ocupa 77,0 GB por incluir todos los checkpoints; conviene descargar solo `ckpt/step-0120`.
- El modelo base tiene revisión fijada (`6f9c4b12a95b139af68670a6713616b757923735`); cambios en el base pueden afectar la reproducibilidad.

## Enlaces
- Repositorio Hugging Face: https://huggingface.co/CKL/agent-armageddon-t4-selfplay-ckpts
- Modelo enviado: https://huggingface.co/CKL/Ministral-3B-Armageddon-0.1
- Informe interactivo y demo: https://huggingface.co/spaces/CKL/agent-armageddon-report
- Jugar contra el modelo: https://huggingface.co/spaces/CKL/agent-armageddon-play
- Assets del proyecto: https://huggingface.co/datasets/CKL/agent-armageddon-assets
- Modelo base: https://huggingface.co/mistralai/Ministral-3-3B-Base-2512
- Referencias citadas en la model card: arXiv 2506.24119, 2610.13995, 2506.08011, 2604.17696, 2505.19914, 2604.11805, 2505.24760, 2609.34214, 2510.15414, 2610.06204, 2601.16276, 2601.08584
