# CKL/agent-armageddon-t4c-hp-ckpts

## Resumen

Agent Armageddon t4c hp ckpts es una colección de checkpoints de investigación publicada por el usuario CKL en Hugging Face, derivada de un ajuste fino del modelo base `mistralai/Ministral-3-3B-Base-2512`. El modelo se entrena para jugar a un juego de artillería física 2D por turnos inspirado en Worms Armageddon, donde dos gusanos caminan, saltan y disparan con potencia y ángulo afectados por gravedad y viento. El objetivo del experimento es evaluar si el aprendizaje por refuerzo con recompensas verificables (RLVR) y self-play estilo SPIRAL en un juego de física transfiere capacidades a benchmarks de razonamiento.

Este repositorio concreto corresponde a una "side run": self-play con recompensa moldeada (health reward) partiendo del paso 25 del SFT, detenida tras 20 actualizaciones porque no superó a la recompensa binaria de resultado. Alcanzó una puntuación de 0,131 frente a un bot guionizado en 240 partidas, con 50 de esas 240 partidas perdidas por movimiento inválido propio y un transfer de 0,280. El modelo se distribuye como checkpoints en carpetas `ckpt/step-NNNN/` con pesos en safetensors y un `MANIFEST.json` con tamaños y hashes SHA-256.

Es relevante como ejemplo reproducible de entrenamiento de agentes con RL a bajo coste (el run principal se entrenó por 45 dólares) y como evidencia negativa sobre la transferencia de habilidades de juego a razonamiento general. No está ajustado para uso general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Ministral 3 3B Base); detalles internos no disponibles |
| Parametros totales | 3B (según el modelo base Ministral-3-3B-Base-2512) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; no se documentan cuantizaciones GGUF/AWQ/GPTQ) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (carpetas `ckpt/step-NNNN/` con `MANIFEST.json` de tamaños y sha256) |

## Arquitectura y entrenamiento

El modelo parte de `mistralai/Ministral-3-3B-Base-2512` (revisión `6f9c4b12a95b139af68670a6713616b757923735`) y se entrena en dos etapas documentadas para el run principal: primero SFT de profesor (Mistral Small 4 de 119B, con razonamiento desactivado) sobre 2.180 movimientos ganadores extraídos de 712 partidas en 8 tipos de mapa, con batch size 32 y LR 1e-5 durante 207 pasos; después self-play GRPO estilo SPIRAL sobre mapas nuevos, con recompensa por partida (+1 victoria, 0 empate, -1 derrota, -1,5 movimiento inválido) y turnos jugados en paralelo para eliminar la ventaja del primer jugador. El total del run principal son 145 pasos de optimizador.

Este repositorio concreto es una variante: self-play desde el paso 25 del SFT con una recompensa moldeada que añade la diferencia de salud y penalizaciones por disparos desperdiciados, detenida tras 20 actualizaciones (una actualización equivale a 2 pasos de optimizador). Los términos moldeados resultaron pequeños frente al resultado binario, por lo que el modelo aprendió casi exclusivamente de la señal de victoria o derrota. No se documentan innovaciones de inferencia como decodificación especulativa o atención lineal.

## Capacidades

- Generación de texto y razonamiento dentro del dominio del juego de artillería (selección de movimiento, potencia y ángulo de disparo).
- Formato de salida estructurado para acciones del juego, aprendido vía SFT del profesor.
- Planificación multi-turno en partidas de hasta ~8,7 rondas de media.
- Razonamiento espacial y físico básico limitado al dominio del juego (trayectorias con gravedad y viento).
- Capacidades generales heredadas del modelo base Ministral 3B, pero degradadas por el ajuste (el transfer baja de 0,368 a 0,321).
- No se documenta soporte de tool calling, function calling, agentes generales, visión, audio ni modo de razonamiento explícito.
- Capacidades multilingües no documentadas.

## Casos de uso

- Investigación en RLVR y self-play: reproducir el pipeline SFT + GRPO sobre un juego con recompensas verificables y evaluar transferencia con `eval_fresh.py --model CKL/agent-armageddon-t4c-hp-ckpts@ckpt/step-NNNN --seed 1`.
- Estudio de recompensas moldeadas: comparar esta side run (recompensa con salud y penalizaciones) frente al run principal con recompensa binaria para analizar por qué los términos moldeados apenas influyen.
- Análisis de fallos de agente: inspeccionar los 50 movimientos inválidos de 240 partidas para estudiar modos de fallo en salidas estructuradas.
- Benchmark de evaluación de agentes en juegos: usar el bot guionizado y las 240 partidas como referencia reproducible para modelos de 3B.
- Docencia sobre transferencia negativa: ilustrar con datos concretos (caída en matemáticas de 0,62 a 0,48) que el RL en juegos no garantiza mejora en razonamiento general.
- Demo interactiva: jugar contra el modelo en el Space `CKL/agent-armageddon-play` para inspeccionar cualitativamente su comportamiento táctico.
- No es adecuado para producción general, atención al cliente, generación de código ni tareas fuera del dominio del juego.

## Benchmarks y rendimiento

Resultados publicados en la model card para el run principal (no específicos de esta side run, salvo donde se indica):

| Metrica | Base | SFT 25 pasos | SFT 207 pasos | SFT 25 + self-play 60 updates | Profesor (119B) |
|---|---|---|---|---|---|
| Puntuación vs bot | 0,004 | 0,123 | 0,215 | 0,167 | 0,129 |
| Respuestas inválidas | 77% | 4,7% | 1,1% | 0,9% | 4,2% |
| Tasa de acierto | 1,2% | 7,9% | 9,0% | 7,4% | 11,2% |
| Duración de partida (rondas) | 0,3 | 6,5 | 8,1 | 8,7 | 6,0 |
| Longitud de respuesta (tokens) | 2.498 | 1.038 | 925 | 937 | 1.060 |
| Transfer (1.275 ítems, 12 benchmarks) | 0,368 | 0,296 | 0,233 | 0,321 | no medido |
| Game QA (200 preguntas) | 1,5% | 3,4% | no medido | 3,3% | 7,5% |
| Respuestas en bucle (juez White Circle, 100 respuestas) | 43% | no medido | no medido | 12% | no medido |

Datos específicos de esta side run (recompensa moldeada, actualización 20): puntuación 0,131 frente al bot guionizado en 240 partidas, 50 de 240 partidas perdidas por movimiento inválido propio, transfer 0,280. El conjunto de transfer consta de 1.275 ítems de 12 benchmarks públicos; el Game QA tiene 6.700 preguntas verificadas por el motor con 300 reservadas, donde el estudiante acierta entre el 1% y el 4% y el profesor el 7,5%.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la documentación; por el tamaño de 3B parámetros en safetensors (repo de 15,4 GB con múltiples checkpoints), se requiere GPU con al menos ~6-8 GB en fp16 para un único checkpoint, aunque el dato no está confirmado por el autor.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no confirmada; el tamaño del modelo base (3B) sugiere viabilidad en GPUs de consumo con cuantización, pero no se documenta.
- Opciones de despliegue: no se documentan vLLM, llama.cpp, Ollama ni TGI; la evaluación se realiza con el script `crater-live/tools/eval_fresh.py` del repositorio de código asociado.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento en el juego | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Agent Armageddon t4c hp ckpts (este) | 3B | no disponible | 0,131 vs bot (side run, 240 partidas) | Apache 2.0 | Hugging Face (0 descargas, 0 likes) |
| Ministral-3B-Armageddon-0.1 (run principal) | 3B | no disponible | 0,167 vs bot; transfer 0,321 | Apache 2.0 | Hugging Face, `ckpt/step-0120` |
| Ministral-3-3B-Base-2512 (base) | 3B | no disponible | 0,004 vs bot; transfer 0,368 | Apache 2.0 | Hugging Face |
| Mistral Small 4 (profesor) | 119B | no disponible | 0,129 vs bot; Game QA 7,5% | no disponible | no disponible |

## Limitaciones y advertencias

- No está ajustado para uso general: el propio autor lo indica explícitamente.
- Transferencia negativa: el transfer cae de 0,368 (base) a 0,321 (run principal) y a 0,280 (esta side run); la mayor pérdida está en matemáticas (0,62 a 0,48).
- Alto riesgo de respuestas en bucle: 12% de respuestas en bucle según el juez White Circle (frente al 43% del base).
- Tasa de acierto baja (7,4% en el run principal, 0,131 en esta side run): el modelo juega "en paridad" con el profesor por fiabilidad, no por puntería.
- Movimientos inválidos: 50 de 240 partidas perdidas por movimiento inválido propio en esta side run.
- Sesgos conocidos: no documentados.
- Limitaciones de contexto e idioma: no documentadas.
- Licencia Apache 2.0 permite uso comercial, pero el modelo es un checkpoint de investigación sin garantías de calidad.
- El repositorio contiene múltiples checkpoints (15,4 GB totales); hay que seleccionar explícitamente `ckpt/step-NNNN` al cargar.
- Los checkpoints son solo pesos; no se incluye tokenizador ni configuración de inferencia documentada.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/CKL/agent-armageddon-t4c-hp-ckpts
- Modelo principal: https://huggingface.co/CKL/Ministral-3B-Armageddon-0.1
- Write-up interactivo y demo: https://huggingface.co/spaces/CKL/agent-armageddon-report
- Jugar contra el modelo: https://huggingface.co/spaces/CKL/agent-armageddon-play
- Activos (imagen de cabecera): https://huggingface.co/datasets/CKL/agent-armageddon-assets
- Modelo base: https://huggingface.co/mistralai/Ministral-3-3B-Base-2512
- Referencias citadas en la model card: arXiv:2506.24119, arXiv:2610.13995, arXiv:2506.08011, arXiv:2604.17696, arXiv:2505.19914, arXiv:2604.11805, arXiv:2505.24760, arXiv:2609.34214, arXiv:2510.15414, arXiv:2610.06204, arXiv:2601.16276, arXiv:2601.08584
- Vídeo de referencia (Worms Armageddon): https://www.youtube.com/watch?v=05SbgPklysM
