# CKL/agent-armageddon-t4-partial-from-t2final-ckpts

## Resumen

`agent-armageddon-t4-partial-from-t2final-ckpts` es un checkpoint de investigación publicado por el usuario CKL, derivado de `mistralai/Ministral-3-3B-Base-2512` (3B parámetros, revisión `6f9c4b12a95b139af68670a6713616b757923735`). Se trata del primer intento abortado de self-play del proyecto "Agent Armageddon", un experimento de aprendizaje por refuerzo con recompensas verificables (RLVR) y self-play estilo SPIRAL sobre un juego de artillería física en 2D inspirado en Worms Armageddon.

El modelo no está ajustado para uso general: es un artefacto experimental que documenta un intento de self-play iniciado desde el modelo SFT final (207 pasos) en lugar del paso 25, abortado tras 10 actualizaciones. El repositorio conserva un único checkpoint (`step-0020`), con pesos en formato safetensors y un `MANIFEST.json` con tamaños y hashes SHA-256 por fichero. El modelo principal del proyecto, `Ministral-3B-Armageddon-0.1`, se publica en un repositorio separado (`ckpt/step-0120`).

La relevancia de este checkpoint es fundamentalmente metodológica: forma parte de un estudio que pregunta si el RLVR y el self-play en un juego de física transfieren a benchmarks de razonamiento. Los resultados del proyecto indican que la habilidad en el juego iguala al profesor (Mistral Small 4, 119B) en fiabilidad, pero sin transferencia positiva a métricas externas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Mistral Ministral 3 3B Base; detalles internos no disponibles) |
| Parametros totales | 3B (según el modelo base Ministral 3 3B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; cuantizaciones GGUF/AWQ no publicadas) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (carpetas `ckpt/step-NNNN/`, solo pesos) |

## Arquitectura y entrenamiento

El checkpoint parte de `mistralai/Ministral-3-3B-Base-2512`, un transformer de 3B parámetros. El entrenamiento del proyecto se organiza en dos etapas con un total de 145 pasos de optimizador: primero SFT con datos generados por el profesor (Mistral Small 4, 119B, con razonamiento desactivado), y después self-play GRPO estilo SPIRAL. Los datos de SFT proceden de 712 partidas del profesor contra sí mismo en 8 tipos de mapa, de las que se descartan empates, se conservan los movimientos del ganador y se eliminan los disparos que dañan más al tirador que al enemigo, quedando 2.180 movimientos (y 259 en la variante con prompt de física). El SFT se realizó con batch size 32 y LR 1e-5 durante 207 pasos.

El self-play adapta SPIRAL: el modelo juega contra sí mismo en un mapa nuevo por partida, se entrena un asiento y cada mapa se juega dos veces (una desde cada asiento). La recompensa es por partida: +1 victoria, 0 empate, -1 derrota, y un movimiento inválido termina la partida con -1.5. Los turnos se resuelven en paralelo para eliminar la ventaja de primer jugador. Este repositorio concreto contiene el primer intento de self-play, iniciado desde el SFT de 207 pasos y abortado tras 10 actualizaciones; el informe del proyecto no reporta resultados para este intento.

## Capacidades

- Generación de texto y razonamiento general heredados del modelo base Ministral 3 3B, aunque degradados por el ajuste específico de juego.
- Juego de artillería física 2D: el modelo produce movimientos con potencia y ángulo, afectados por gravedad y viento, en un mapa destructible.
- Formato de salida estructurado para acciones de juego (movimiento, salto, disparo), aprendido durante el SFT.
- Razonamiento multi-turno dentro de una partida (hasta 8,7 rondas de media en el modelo final del proyecto).
- Capacidades multilingües: no disponibles en la información proporcionada.
- Tool calling / function calling: no disponible.
- Modo thinking: no disponible (el profesor se usó con razonamiento desactivado).
- Visión y audio: no disponibles.

## Casos de uso

- Investigación en RLVR y self-play: el checkpoint sirve como punto de comparación para estudiar el efecto de iniciar el self-play desde un SFT largo (207 pasos) frente a uno corto (25 pasos), y para reproducir el análisis de transferencia del proyecto.
- Evaluación de transferencia entre dominios: permite medir si el ajuste en un juego de física degrada o preserva el rendimiento en matemáticas, física, conocimiento general y tareas de planificación y razonamiento espacial (conjunto de transferencia de 1.275 ítems de 12 benchmarks públicos).
- Estudio de colapso de formato y bucles: el informe reporta un 12% de respuestas en bucle en el modelo final frente al 43% del base, medido con un juez de White Circle; este checkpoint permite analizar la evolución de ese fenómeno durante el self-play.
- Reproducción de experimentos de competencia: el repositorio está asociado a la WhiteCircle Halo competition y se evalúa con `crater-live/tools/eval_fresh.py`, lo que facilita la comparación con otros participantes.
- Análisis de fiabilidad de agentes: el modelo reduce las respuestas inválidas del 77% (base) al 0,9% (modelo final), lo que lo convierte en un caso de estudio sobre cómo el SFT y el RL mejoran el cumplimiento de formato en agentes.
- Docencia y divulgación: el write-up interactivo y la demo permiten ilustrar el coste y los límites del RLVR en juegos con un presupuesto de 45 dólares.

## Benchmarks y rendimiento

Los datos publicados corresponden al proyecto completo (modelo `Ministral-3B-Armageddon-0.1`, checkpoint `step-0120`), no a este checkpoint parcial. Se reproducen como referencia del contexto experimental:

| Métrica | Base | SFT 25 pasos | SFT 207 pasos | SFT 25 + Self-play 60 updates | Profesor |
|---|---|---|---|---|---|
| Puntuación vs bot | 0.004 | 0.123 | 0.215 | 0.167 | 0.129 |
| Respuestas inválidas | 77% | 4.7% | 1.1% | 0.9% | 4.2% |
| Tasa de acierto | 1.2% | 7.9% | 9.0% | 7.4% | 11.2% |
| Duración de partida (rondas) | 0.3 | 6.5 | 8.1 | 8.7 | 6.0 |
| Longitud de respuesta (tokens) | 2.498 | 1.038 | 925 | 937 | 1.060 |
| Transferencia | 0.368 | 0.296 | 0.233 | 0.321 | no disponible |
| Game QA (200 preguntas) | 1.5% | 3.4% | no medido | 3.3% | 7.5% |
| Respuestas en bucle (juez White Circle, 100 respuestas) | 43% | no disponible | no disponible | 12% | no disponible |

No se han publicado resultados de benchmarks para este checkpoint parcial (`step-0020`) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: alrededor de 6-7 GB en fp16/bf16 para un modelo de 3B; unos 2-3 GB en cuantización de 4 bits (estimación basada en el tamaño del modelo, no publicada por el autor).
- GPU recomendadas: cualquier GPU con al menos 8 GB de VRAM para fp16; A100, H100 o L40S para evaluación por lotes.
- Cabe en GPU de consumo: sí, en RTX 3060 12 GB, RTX 4070, RTX 4090 y similares con cuantización de 4 u 8 bits.
- Opciones de despliegue: no se especifican en la model card. Los pesos están en safetensors, por lo que son compatibles con vLLM, TGI y transformers; la conversión a GGUF para llama.cpp u Ollama no está publicada.
- Latencia y throughput: no disponibles.
- Nota: el repositorio pesa 7,7 GB, coherente con pesos en precisión completa más ficheros auxiliares.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento en la tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `agent-armageddon-t4-partial-from-t2final-ckpts` (este) | 3B | no disponible | Sin resultados publicados (intento abortado) | Apache 2.0 | Hugging Face, 1 checkpoint |
| `Ministral-3B-Armageddon-0.1` | 3B | no disponible | 0.167 vs bot; 0.9% inválidas; transferencia 0.321 | Apache 2.0 | Hugging Face, `ckpt/step-0120` |
| `mistralai/Ministral-3-3B-Base-2512` | 3B | no disponible | 0.004 vs bot; 77% inválidas; transferencia 0.368 | Apache 2.0 | Hugging Face |
| Mistral Small 4 (profesor) | 119B | no disponible | 0.129 vs bot; 4.2% inválidas; Game QA 7.5% | no disponible | no disponible |

La comparación relevante es interna al proyecto: el modelo final iguala al profesor en puntuación contra el bot (0.167 frente a 0.129) gracias a una fiabilidad muy superior (0.9% de inválidas frente a 4.2%), pero con una tasa de acierto menor (7.4% frente a 11.2%) y sin transferencia positiva a benchmarks externos.

## Limitaciones y advertencias

- Modelo experimental y no ajustado para uso general: la propia model card lo declara explícitamente.
- Este checkpoint concreto es un intento abortado de self-play; el informe del proyecto no reporta resultados para él, por lo que no debe usarse como referencia de rendimiento.
- Riesgo de alucinación y de respuestas en bucle: el modelo base presenta un 43% de respuestas en bucle según el juez de White Circle, que el entrenamiento reduce al 12% en el modelo final, pero no elimina.
- Sin transferencia positiva: la puntuación de transferencia cae de 0.368 (base) a 0.321 (modelo final), con una pérdida concentrada en matemáticas (0.62 a 0.48). El SFT largo es el principal responsable (0.233 a 207 pasos frente a 0.296 a 25 pasos).
- Capacidad de Game QA muy baja: 3,3% en el modelo final frente al 7,5% del profesor y al 1,5% del base, lo que indica que el modelo juega sin comprender realmente la física del juego.
- Idiomas soportados no documentados; no se garantiza un comportamiento multilingüe correcto.
- Licencia Apache 2.0: permite uso comercial, pero el modelo no está pensado para producción y no se han evaluado sesgos ni seguridad.
- El formato de pesos es safetensors sin cuantizaciones publicadas; el despliegue en entornos con poca VRAM requiere conversión manual.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/CKL/agent-armageddon-t4-partial-from-t2final-ckpts
- Modelo principal del proyecto: https://huggingface.co/CKL/Ministral-3B-Armageddon-0.1
- Informe interactivo y demo: https://huggingface.co/spaces/CKL/agent-armageddon-report
- Demo jugable: https://huggingface.co/spaces/CKL/agent-armageddon-play
- Assets del proyecto: https://huggingface.co/datasets/CKL/agent-armageddon-assets
- Modelo base: https://huggingface.co/mistralai/Ministral-3-3B-Base-2512
- Referencias citadas en la model card: arXiv 2506.24119, 2610.13995, 2506.08011, 2604.17696, 2505.19914, 2604.11805, 2505.24760, 2609.34214, 2510.15414, 2610.06204, 2601.16276, 2601.08584
- Vídeo de referencia del juego: https://www.youtube.com/watch?v=05SbgPklysM
