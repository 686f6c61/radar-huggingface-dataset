# CKL/agent-armageddon-a2-moveonly-ckpts

## Resumen

`CKL/agent-armageddon-a2-moveonly-ckpts` es un repositorio de checkpoints de investigación publicado por el usuario CKL (equipo liderado por @C-K-Loan) que contiene la ablación A2 de un experimento de fine-tuning sobre `mistralai/Ministral-3-3B-Base-2512`. El objetivo del proyecto es entrenar un modelo de 3B parámetros para jugar a un juego de artillería 2D por turnos inspirado en Worms Armageddon, usando SFT con datos de un profesor (Mistral Small 4, 119B) seguido de autoaprendizaje con GRPO estilo SPIRAL.

La ablación A2 reproduce la misma receta y filas de datos que el run principal de SFT, pero las respuestas contienen únicamente el movimiento, sin razonamiento intermedio. El checkpoint final obtiene una puntuación de 0.173 contra un bot scriptado en 240 partidas, sin partidas inválidas y con una longitud media de respuesta de 100 tokens. El modelo no está ajustado para uso general y el propio autor lo describe como experimental y distinto del modelo enviado a la competición White Circle Halo.

El repositorio ocupa 69.3 GB y contiene únicamente pesos organizados en carpetas `ckpt/step-NNNN/`, donde cada actualización equivale a 2 pasos de optimizador. La licencia es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Ministral 3 3B Base) |
| Parametros totales | 3B (según el modelo base Ministral-3-3B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (carpetas `ckpt/step-NNNN/`, con `MANIFEST.json` de tamaños y sha256) |

## Arquitectura y entrenamiento

El modelo parte de `mistralai/Ministral-3-3B-Base-2512` (revisión `6f9c4b12a95b139af68670a6713616b757923735`), un transformer de 3B parámetros. El entrenamiento del proyecto principal consta de dos etapas con un total de 145 pasos de optimizador: primero SFT con 2.180 muestras de turnos generadas por el profesor Mistral Small 4 (119B, con razonamiento desactivado) jugando contra sí mismo en 8 tipos de mapa, y después autoaprendizaje con GRPO estilo SPIRAL, donde el modelo juega contra sí mismo en mapas nuevos y recibe recompensa por partida (+1 victoria, 0 empate, -1 derrota, -1.5 movimiento inválido).

En esta ablación A2 las respuestas del SFT contienen solo el movimiento, sin cadena de razonamiento. El checkpoint final obtiene 0.173 contra el bot scriptado en 240 partidas, sin partidas inválidas y con una respuesta media de 100 tokens. El autor señala que la transferencia a benchmarks externos colapsa hasta 0.005 en el conjunto de transferencia. El repositorio incluye checkpoints intermedios (`ckpt/step-NNNN/`) para evaluar con `python3 crater-live/tools/eval_fresh.py --model CKL/agent-armageddon-a2-moveonly-ckpts@ckpt/step-NNNN --seed 1`.

## Capacidades

- Generación de movimientos en un juego de artillería 2D por turnos con física verificable (ángulo, potencia, caminar, saltar).
- Formato de respuesta restringido al movimiento en esta ablación, sin razonamiento explícito.
- Juego contra sí mismo y contra un bot scriptado en 8 tipos de mapa.
- Evaluación de transferencia a 12 benchmarks públicos (matemáticas, física, conocimiento general, planificación, razonamiento espacial, puzzles).
- Capacidades multilingües: no disponibles en la información proporcionada.
- Soporte de tool calling, agentes y visión: no disponible.

## Casos de uso

- Investigación en RL con recompensas verificables: el modelo sirve como banco de pruebas para estudiar si el autoaprendizaje en un juego de física transfiere a razonamiento general, comparando la ablación move-only con el run principal.
- Estudio de ablaciones de formato de respuesta: permite medir el efecto de eliminar la cadena de razonamiento en el SFT sobre la puntuación contra bot y sobre la transferencia.
- Evaluación de checkpoints intermedios: las carpetas `ckpt/step-NNNN/` permiten trazar la curva de aprendizaje paso a paso con `eval_fresh.py`.
- Desarrollo de agentes para juegos de artillería: el modelo puede integrarse en el entorno `crater-live` para jugar partidas completas contra un bot scriptado.
- Análisis de validez de respuestas: con 0 partidas inválidas en 240 partidas, es adecuado para estudiar la fiabilidad de formato en modelos pequeños.
- Reproducción de experimentos de autoaprendizaje SPIRAL: el repositorio documenta la receta completa (2.180 muestras SFT, 145 pasos, recompensas por partida) para replicar el pipeline en otros dominios.

## Benchmarks y rendimiento

Resultados del run principal del proyecto (no de la ablación A2), según la model card:

| Metrica | Base | SFT 25 pasos | SFT 207 pasos | SFT 25 + Self-play 60 updates | Profesor |
|---|---|---|---|---|---|
| Puntuación vs bot | 0.004 | 0.123 | 0.215 | 0.167 | 0.129 |
| Respuestas inválidas | 77% | 4.7% | 1.1% | 0.9% | 4.2% |
| Tasa de acierto | 1.2% | 7.9% | 9.0% | 7.4% | 11.2% |
| Duración de partida (rondas) | 0.3 | 6.5 | 8.1 | 8.7 | 6.0 |
| Longitud de respuesta (tokens) | 2.498 | 1.038 | 925 | 937 | 1.060 |
| Transferencia | 0.368 | 0.296 | 0.233 | 0.321 | no disponible |
| Game QA (200 preguntas) | 1.5% | 3.4% | no medido | 3.3% | 7.5% |
| Respuestas en bucle (juez White Circle, 100 respuestas) | 43% | no disponible | no disponible | 12% | no disponible |

Para la ablación A2 concreta, la model card solo reporta: puntuación 0.173 contra el bot scriptado en 240 partidas, 0 partidas inválidas, respuesta media de 100 tokens y transferencia de 0.005 en el conjunto de transferencia.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; para un modelo de 3B en fp16 se sitúa en torno a 6-8 GB, pero el dato no está confirmado por el autor.
- GPU recomendadas: no disponible.
- Cabe en GPU de consumo: no disponible (el tamaño de 3B sugiere que sí, pero no hay confirmación).
- Opciones de despliegue: no disponible en la model card; el autor indica evaluar con `crater-live/tools/eval_fresh.py`.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| CKL/agent-armageddon-a2-moveonly-ckpts | 3B | no disponible | 0.173 vs bot (240 partidas), transferencia 0.005 | Apache 2.0 | Hugging Face |
| CKL/Ministral-3B-Armageddon-0.1 | 3B | no disponible | 0.167 vs bot, transferencia 0.321 | Apache 2.0 | Hugging Face |
| mistralai/Ministral-3-3B-Base-2512 | 3B | no disponible | 0.004 vs bot (base) | Apache 2.0 | Hugging Face |

La ablación A2 se compara directamente con el run principal del mismo proyecto (`Ministral-3B-Armageddon-0.1`, checkpoint `ckpt/step-0120`), que obtiene una puntuación ligeramente inferior contra el bot (0.167 frente a 0.173) pero una transferencia muy superior (0.321 frente a 0.005). El modelo base obtiene 0.004 contra el bot.

## Limitaciones y advertencias

- El autor indica explícitamente que el modelo no está ajustado para uso general.
- La transferencia a benchmarks externos colapsa hasta 0.005 en esta ablación, frente a 0.321 en el run principal.
- El modelo está especializado en un juego de artillería 2D por turnos y no debe usarse como modelo de propósito general.
- Al restringir las respuestas al movimiento, se elimina la cadena de razonamiento, lo que degrada la transferencia.
- Sesgos conocidos: no disponibles en la información proporcionada.
- Riesgo de alucinación: no evaluado específicamente; el autor reporta 0 partidas inválidas en 240 partidas contra el bot.
- Limitaciones de contexto e idioma: no disponibles.
- Licencia Apache 2.0: permite uso comercial con atribución, pero el modelo es experimental y no apto para producción.
- El repositorio ocupa 69.3 GB por incluir múltiples checkpoints intermedios; conviene descargar solo la carpeta `ckpt/step-NNNN/` necesaria.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/CKL/agent-armageddon-a2-moveonly-ckpts
- Modelo principal: https://huggingface.co/CKL/Ministral-3B-Armageddon-0.1
- Informe interactivo y demo: https://huggingface.co/spaces/CKL/agent-armageddon-report
- Jugar contra el modelo: https://huggingface.co/spaces/CKL/agent-armageddon-play
- Modelo base: https://huggingface.co/mistralai/Ministral-3-3B-Base-2512
- Referencias citadas en la model card: arXiv 2506.24119, 2610.13995, 2506.08011, 2604.17696, 2505.19914, 2604.11805, 2505.24760, 2609.34214, 2510.15414, 2610.06204, 2601.16276, 2601.08584.
