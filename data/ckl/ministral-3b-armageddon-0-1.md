# CKL/Ministral-3B-Armageddon-0.1

## Resumen

Ministral-3B-Armageddon-0.1 es un checkpoint de investigación desarrollado por CKL (equipo liderado por @C-K-Loan) a partir del modelo base mistralai/Ministral-3-3B-Base-2512. El modelo se entrenó para jugar a un juego de artillería por turnos en 2D inspirado en Worms Armageddon, con el objetivo de estudiar si el aprendizaje por refuerzo con recompensas verificables (RLVR) y el autoaprendizaje tipo SPIRAL en un juego de física transfieren capacidades de razonamiento a benchmarks generales.

El entrenamiento combina dos fases: SFT con datos generados por un profesor (Mistral Small 4, 119B de parámetros) y autoaprendizaje GRPO sobre mapas nuevos en cada partida, con recompensas por victoria, empate, derrota y movimientos inválidos. El checkpoint enviado (`ckpt/step-0120`) alcanza una puntuación de 0,167 contra un bot programado frente al 0,004 del modelo base y el 0,129 del profesor, reduciendo las respuestas inválidas del 77% al 0,9%.

El modelo no está ajustado para uso general y su relevancia es estrictamente investigadora: documenta que la habilidad en el juego iguala al profesor en fiabilidad, pero no produce transferencia positiva a benchmarks de razonamiento (0,321 frente a 0,368 del base).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de Ministral 3 3B Base) |
| Parametros totales | 3B (modelo base) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (checkpoints en safetensors; repo de 77,0 GB con múltiples checkpoints) |
| Idiomas soportados | No disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de Ministral-3-3B-Base-2512 (revisión `6f9c4b12a95b139af68670a6713616b757923735`) y se entrena en dos etapas con un total de 145 pasos de optimizador. La primera etapa es SFT con 2.180 muestras de turno generadas por el profesor Mistral Small 4 (119B, razonamiento desactivado) jugando contra sí mismo durante 712 partidas en 8 tipos de mapa; se descartan empates, se conservan los movimientos del ganador y se eliminan disparos que dañan más al tirador que al enemigo. El entrenamiento usa batch size 32 y LR 1e-5. Se selecciona el checkpoint tras 25 pasos porque ya ha aprendido el formato del juego y presenta la menor pérdida de transferencia.

La segunda etapa es autoaprendizaje GRPO estilo SPIRAL: el modelo juega contra sí mismo en un mapa nuevo por partida, entrenando un asiento y jugando cada mapa dos veces (una desde cada asiento). La recompensa es +1 por victoria, 0 por empate, -1 por derrota y -1,5 si el movimiento es inválido. Los turnos se resuelven en paralelo para eliminar la ventaja del primer jugador. El checkpoint enviado corresponde a 25 pasos de SFT más 60 actualizaciones de autoaprendizaje (cada actualización equivale a 2 pasos de optimizador); los checkpoints de las actualizaciones 80 y 100 colapsan en tablas por límite de rondas.

## Capacidades

- Juego de artillería por turnos en 2D: dos gusanos en un mapa destructible pueden caminar, saltar y disparar; los disparos requieren potencia y ángulo y se ven afectados por gravedad y viento.
- Generación de movimientos en formato estructurado con baja tasa de invalidez (0,9% en el checkpoint enviado).
- Planificación de turnos con razonamiento multi-paso limitado al dominio del juego.
- No está ajustado para uso general: no se documentan capacidades de código, matemáticas, visión, tool calling ni agentes fuera del juego.
- Capacidades multilingües: no disponibles.

## Casos de uso

- Investigación en RLVR y autoaprendizaje: el modelo sirve como banco de pruebas reproducible para estudiar si el entrenamiento con recompensas verificables en juegos de física transfiere a razonamiento general, con métricas de transferencia sobre 1.275 ítems de 12 benchmarks públicos.
- Evaluación de transferencia negativa: permite comparar checkpoints (base, SFT 25, SFT 207, self-play 60) y documentar cómo el SFT prolongado degrada la transferencia (de 0,368 a 0,233) mientras mejora la habilidad en el juego.
- Demostración interactiva: el Space `agent-armageddon-play` permite a investigadores jugar contra el modelo y observar su política en condiciones reales.
- Estudio de colapso en autoaprendizaje: los checkpoints de las actualizaciones 80 y 100 documentan el colapso en tablas por límite de rondas, útil para analizar estabilidad de GRPO en dominios con recompensas dispersas.
- Generación de datos sintéticos de juego: el modelo puede producir trayectorias de turno válidas para aumentar datasets de entrenamiento en dominios similares.
- Análisis de fiabilidad frente a precisión: con una tasa de acierto del 7,4% frente al 11,2% del profesor pero solo un 0,9% de respuestas inválidas frente al 4,2% del profesor, es adecuado para estudiar el compromiso entre precisión y robustez en políticas aprendidas.

## Benchmarks y rendimiento

| Metrica | Base | SFT 25 pasos | SFT 207 pasos | SFT 25 + self-play 60 | Profesor |
|---|---|---|---|---|---|
| Puntuacion vs bot | 0,004 | 0,123 | 0,215 | 0,167 | 0,129 |
| Respuestas invalidas | 77% | 4,7% | 1,1% | 0,9% | 4,2% |
| Tasa de acierto | 1,2% | 7,9% | 9,0% | 7,4% | 11,2% |
| Duracion de partida (rondas) | 0,3 | 6,5 | 8,1 | 8,7 | 6,0 |
| Longitud de respuesta (tokens) | 2.498 | 1.038 | 925 | 937 | 1.060 |
| Transferencia | 0,368 | 0,296 | 0,233 | 0,321 | no medido |
| Game QA (200 preguntas) | 1,5% | 3,4% | no medido | 3,3% | 7,5% |
| Respuestas en bucle (juez White Circle, 100 respuestas) | 43% | no medido | no medido | 12% | no medido |

La evaluación contra el bot usa 240 partidas (30 por cada uno de 8 tipos de mapa, semilla 0); la puntuación media sobre 3 semillas de mapa nuevas es 0,193. El conjunto de transferencia consta de 1.275 ítems de 12 benchmarks públicos en matemáticas, física, conocimiento general y tareas cercanas al juego. El Game QA contiene 6.700 preguntas verificadas por el motor (300 reservadas), con tasas de acierto del 1-4% para el estudiante y del 7,5% para el profesor.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; para un modelo de 3B en safetensors se requiere aproximadamente 6 GB en fp16 y menos con cuantización, pero el repositorio no documenta cuantizaciones.
- GPU recomendadas: no disponibles.
- Compatibilidad con GPU de consumo: no documentada; el tamaño del modelo (3B) es compatible con GPUs de consumo de gama media-alta, pero no se especifica.
- Opciones de despliegue: no disponibles; el repositorio solo documenta la evaluación mediante `crater-live/tools/eval_fresh.py` desde el repositorio de código.
- Latencia y throughput: no disponibles.
- Nota: el repositorio ocupa 77,0 GB porque contiene múltiples checkpoints (`ckpt/step-NNNN/`), no porque el modelo individual sea grande.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Ministral-3B-Armageddon-0.1 | 3B | no disponible | Apache 2.0 | Hugging Face (CKL) | Checkpoint de investigación para juego de artillería |
| Ministral-3-3B-Base-2512 | 3B | no disponible | Apache 2.0 | Hugging Face (mistralai) | Modelo base; puntuación 0,004 vs bot |
| Mistral Small 4 (profesor) | 119B | no disponible | no disponible | no disponible | Profesor; puntuación 0,129 vs bot |

No se dispone de datos de benchmarks generales (MMLU, HumanEval, GSM8K) para estos modelos en la información proporcionada.

## Limitaciones y advertencias

- No está ajustado para uso general: el autor lo indica explícitamente; su utilidad fuera del juego no está demostrada.
- Sin transferencia positiva: la puntuación de transferencia (0,321) es inferior a la del modelo base (0,368), por lo que el entrenamiento en el juego no mejora el razonamiento general.
- Colapso en checkpoints tardíos: las actualizaciones 80 y 100 colapsan en tablas por límite de rondas; debe usarse `step-0120`.
- Tasa de acierto limitada: 7,4% frente al 11,2% del profesor; la paridad con el profesor se basa en fiabilidad (0,9% de respuestas inválidas), no en precisión.
- Game QA muy bajo: 3,3% de acierto en 200 preguntas reservadas sobre el juego, frente al 7,5% del profesor.
- Sesgos conocidos: no disponibles.
- Riesgo de alucinación: no evaluado fuera del dominio del juego; las respuestas en bucle se reducen del 43% al 12% según el juez White Circle.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el modelo es un checkpoint de investigación sin garantías de calidad.
- Idiomas y contexto: no documentados; no se recomienda su uso en producción para tareas de lenguaje natural.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/CKL/Ministral-3B-Armageddon-0.1
- Informe interactivo y demo: https://huggingface.co/spaces/CKL/agent-armageddon-report
- Jugar contra el modelo: https://huggingface.co/spaces/CKL/agent-armageddon-play
- Activos del proyecto: https://huggingface.co/datasets/CKL/agent-armageddon-assets
- Modelo base: https://huggingface.co/mistralai/Ministral-3-3B-Base-2512
- Referencias citadas en la model card: arxiv:2506.24119, arxiv:2610.13995, arxiv:2506.08011, arxiv:2604.17696, arxiv:2505.19914, arxiv:2604.11805, arxiv:2505.24760, arxiv:2609.34214, arxiv:2510.15414, arxiv:2610.06204, arxiv:2601.16276, arxiv:2601.08584
