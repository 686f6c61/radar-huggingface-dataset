# CKL/agent-armageddon-t2p-ckpts

## Resumen

`CKL/agent-armageddon-t2p-ckpts` es un repositorio de checkpoints intermedios de **Ministral-3B-Armageddon-0.1**, un ajuste fino del modelo base `mistralai/Ministral-3-3B-Base-2512` (3.000 millones de parametros) entrenado por CKL (equipo liderado por @C-K-Loan) para jugar a un juego de artilleria 2D por turnos inspirado en Worms Armageddon. El entrenamiento combina SFT sobre trazas generadas por un profesor mucho mayor (Mistral Small 4, 119B) con GRPO de auto-juego estilo SPIRAL, usando recompensas verificables derivadas del motor del juego.

El repositorio concreto que nos ocupa contiene la **variante de comparacion "Physics prompt: SFT, 25 steps"**, no el modelo enviado a la competicion WhiteCircle Halo. Se trata de un checkpoint de investigacion: 25 pasos de SFT sobre las 150 respuestas mas cortas del profesor bajo un prompt de fisica bloqueado (solo bazooka, limite de 15 rondas). Su relevancia es metodologica: explora si el entrenamiento con RL verificable en un juego de fisica transfiere a benchmarks de razonamiento. El resultado reportado es negativo: el modelo aprende a jugar de forma comparable al profesor en fiabilidad, pero la transferencia a 1.275 items de 12 benchmarks publicos cae de 0,368 (base) a 0,321.

El autor advierte explicitamente que **no esta ajustado para uso general**. Los pesos se distribuyen en carpetas `ckpt/step-NNNN/` con un `MANIFEST.json` que incluye tamano y sha256 por fichero. Tamano total del repositorio: 7,7 GB. Licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada del base Ministral 3 3B; detalles finos no disponibles) |
| Parametros totales | ~3.000 millones (modelo base Ministral-3-3B-Base-2512) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos en safetensors sin cuantizar; el repo ocupa 7,7 GB) |
| Idiomas soportados | No disponibles (el modelo base es multilingue, pero no se documenta en esta ficha) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, organizados en `ckpt/step-NNNN/` con `MANIFEST.json` (sha256 y tamano por fichero) |

## Arquitectura y entrenamiento

El modelo parte de `mistralai/Ministral-3-3B-Base-2512` (revision `6f9c4b12a95b139af68670a6713616b757923735`), un transformer decoder-only de 3B. El pipeline de entrenamiento documentado para la linea principal tiene dos fases y 145 pasos de optimizador en total:

1. **SFT con profesor**: Mistral Small 4 (119B, razonamiento desactivado) juega contra si mismo 712 partidas en 8 tipos de mapa. Se descartan tablas, se conservan los movimientos del ganador y se eliminan disparos que danan mas al tirador que al enemigo: 2.180 movimientos. El estudiante se entrena 207 pasos con batch 32 y LR 1e-5. La variante de este repositorio es distinta: 25 pasos sobre las 150 respuestas mas cortas de un subconjunto de 259 movimientos bajo el prompt de fisica bloqueado (solo bazooka, tope de 15 rondas), seleccionadas por longitud tras un primer intento con las 259 filas que no paso el filtro de validez.
2. **Auto-juego GRPO estilo SPIRAL**: inspirado en SPIRAL y GameSmith. El modelo juega contra si mismo en un mapa nuevo por partida; se entrena un asiento y cada mapa se juega dos veces (una desde cada asiento) para eliminar la ventaja de primer turno. La recompensa es por partida: +1 victoria, 0 empate, -1 derrota, -1,5 si el movimiento es invalido. Los turnos de ambos jugadores se resuelven en paralelo, tambien para eliminar la ventaja de salida.

El juego: dos gusanos en un mapa 2D destructible que caminan, saltan y disparan cada turno; los disparos requieren potencia y angulo y se ven afectados por gravedad y viento.

## Capacidades

- Generacion de texto y razonamiento general, heredados del base Ministral 3 3B, aunque degradados por el ajuste especifico.
- Juego por turnos en un entorno de fisica 2D: calculo de angulo y potencia bajo gravedad y viento.
- Salida estructurada para acciones del juego (movimiento y disparo con parametros).
- Auto-juego y aprendizaje por refuerzo con recompensas verificables (fase de entrenamiento, no capacidad de inferencia).
- Capacidad multilingue: no documentada en esta ficha.
- Tool calling, function calling, modo thinking, vision, audio: no disponibles o no documentados.

## Casos de uso

- **Investigacion en RL verificable sobre juegos de fisica**: reproducir el experimento para medir si el auto-juego GRPO en un entorno fisico transfiere a benchmarks de matematicas, fisica y razonamiento espacial. El autor publica el conjunto de transferencia (1.275 items de 12 benchmarks) y el protocolo de evaluacion.
- **Evaluacion de checkpoints intermedios**: el repositorio expone `ckpt/step-NNNN/` con manifiesto de hashes, lo que permite auditar la evolucion del entrenamiento paso a paso con `eval_fresh.py --model CKL/agent-armageddon-t2p-ckpts@ckpt/step-NNNN --seed 1`.
- **Estudio de colapso de transferencia**: la variante de 25 pasos sirve como punto de comparacion para analizar por que el SFT prolongado mejora la habilidad en el juego (0,123 a 0,215 frente al bot) mientras reduce la transferencia (0,296 a 0,233).
- **Analisis de formatos de salida y fiabilidad**: medir la tasa de movimientos invalidos (77% en el base, 4,7% con 25 pasos de SFT) para estudiar como el SFT corrige el formato antes de que aparezca la perdida de capacidades generales.
- **Base para prototipos de agentes en entornos con reglas verificables**: el esquema de recompensa por partida (+1/0/-1/-1,5) es reutilizable en otros entornos de simulacion con motor determinista.
- **Docencia y divulgacion**: el coste reportado de 45 dolares para entrenar la linea principal y el desglose completo de datos y evaluaciones lo convierten en un caso practico de bajo presupuesto para explicar SFT + GRPO.

## Benchmarks y rendimiento

Resultados publicados por el autor para la linea principal (no todos medidos para esta variante de 25 pasos):

| Metrica | Base | SFT 25 pasos | SFT 207 pasos | SFT 25 + auto-juego 60 updates | Profesor (119B) |
|---|---|---|---|---|---|
| Puntuacion frente al bot | 0,004 | 0,123 | 0,215 | 0,167 | 0,129 |
| Respuestas invalidas | 77% | 4,7% | 1,1% | 0,9% | 4,2% |
| Tasa de acierto | 1,2% | 7,9% | 9,0% | 7,4% | 11,2% |
| Duracion de partida (rondas) | 0,3 | 6,5 | 8,1 | 8,7 | 6,0 |
| Longitud de respuesta (tokens) | 2.498 | 1.038 | 925 | 937 | 1.060 |
| Transferencia (1.275 items) | 0,368 | 0,296 | 0,233 | 0,321 | no disponible |
| Game QA (200 preguntas) | 1,5% | 3,4% | no medido | 3,3% | 7,5% |
| Respuestas en bucle (juez White Circle, 100 respuestas) | 43% | no disponible | no disponible | 12% | no disponible |

Datos especificos de esta variante (prompt de fisica, 150 respuestas mas cortas): puntuacion frente al bot 0,102 (base 0,004 en el mismo prompt); 118 de 240 partidas terminan por movimiento invalido propio; transferencia 0,284 (base 0,368). El autor advierte que las puntuaciones con este prompt **no son comparables** con las de la linea principal.

Conclusiones reportadas: el modelo juega a la par que el profesor por fiabilidad (una cuarta parte de sus respuestas invalidas) y no por punteria (dos tercios de su tasa de acierto). No hay transferencia positiva: la perdida se concentra en matematicas (0,62 a 0,48).

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: ~6-7 GB de pesos para 3B parametros, mas cache KV; no se documenta la longitud de contexto, por lo que el margen de cache no se puede acotar.
- En cuantizacion de 8 bits: ~3,5-4 GB; en 4 bits: ~2-2,5 GB (estimaciones por tamano, no publicadas por el autor).
- GPU recomendadas: cualquier GPU consumer con 8 GB o mas (RTX 3060 Ti, RTX 4060, RTX 4070, RTX 4090) para BF16; A100/H100 no son necesarias para el modelo, aunque se usaron en el entrenamiento.
- Cabe en GPU consumer: si, con 8 GB o mas en BF16 y con 4-6 GB si se cuantiza.
- Opciones de despliegue: el autor proporciona un script de evaluacion propio (`crater-live/tools/eval_fresh.py`). Para servir el modelo no se documenta compatibilidad con vLLM, llama.cpp, Ollama o TGI; al ser un ajuste de Ministral 3 3B en safetensors, los runners compatibles con Mistral deberian poder cargarlo, pero no esta verificado en la informacion disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento relevante | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Ministral-3B-Armageddon-0.1 (linea principal, `ckpt/step-0120`) | ~3B | no disponible | 0,167 frente al bot; 0,9% invalidas; transferencia 0,321 | Apache 2.0 | Hugging Face (CKL/Ministral-3B-Armageddon-0.1) |
| CKL/agent-armageddon-t2p-ckpts (este repo) | ~3B | no disponible | 0,102 frente al bot; 118/240 partidas por invalida; transferencia 0,284 | Apache 2.0 | Hugging Face |
| mistralai/Ministral-3-3B-Base-2512 (base) | ~3B | no disponible | 0,004 frente al bot; 77% invalidas; transferencia 0,368 | Apache 2.0 (segun la ficha) | Hugging Face |
| Mistral Small 4 (profesor) | 119B | no disponible | 0,129 frente al bot; 4,2% invalidas; Game QA 7,5% | no disponible | no disponible |

No se dispone de comparativas con otros modelos de 3B ajustados para juegos de fisica en la informacion proporcionada.

## Limitaciones y advertencias

- **No ajustado para uso general**: el autor lo indica de forma explicita. La transferencia a benchmarks generales cae respecto al base (0,368 a 0,284-0,321), con perdida concentrada en matematicas.
- **Variante de comparacion, no el modelo enviado**: las puntuaciones con el prompt de fisica no son comparables con las de la linea principal. No debe usarse para reproducir los resultados publicados del modelo principal.
- **Alta tasa de movimientos invalidos en esta variante**: 118 de 240 partidas terminan por movimiento invalido propio.
- **Riesgo de alucinacion y bucles**: el base mostraba un 43% de respuestas en bucle segun el juez White Circle (100 respuestas); la linea principal lo reduce al 12%, pero no hay medicion para esta variante.
- **Conocimiento del juego muy bajo**: en Game QA, el estudiante acierta entre el 1% y el 4% y el profesor el 7,5%; el conjunto se mantuvo fuera del entrenamiento solo para evaluacion.
- **Contexto e idiomas no documentados**: no se puede planificar el uso en produccion con ventanas largas ni confirmar cobertura multilingue.
- **Restricciones de licencia**: Apache 2.0 permite uso comercial, pero el modelo base y los datos derivados del profesor (Mistral Small 4) deberian revisarse por separado antes de un despliegue comercial.
- **Checkpoints parciales**: el repo contiene multiples `ckpt/step-NNNN/` (un update = 2 pasos de optimizador); hay que seleccionar explicitamente el checkpoint al cargar.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/CKL/agent-armageddon-t2p-ckpts
- Modelo principal: https://huggingface.co/CKL/Ministral-3B-Armageddon-0.1
- Modelo base: https://huggingface.co/mistralai/Ministral-3-3B-Base-2512
- Informe interactivo y demo: https://huggingface.co/spaces/CKL/agent-armageddon-report
- Demo para jugar contra el modelo: https://huggingface.co/spaces/CKL/agent-armageddon-play
- Assets del proyecto: https://huggingface.co/datasets/CKL/agent-armageddon-assets
- Referencia al juego original: https://www.youtube.com/watch?v=05SbgPklysM
- Papers citados en la model card: https://arxiv.org/abs/2506.24119, https://arxiv.org/abs/2610.13995, https://arxiv.org/abs/2506.08011, https://arxiv.org/abs/2604.17696, https://arxiv.org/abs/2505.19914, https://arxiv.org/abs/2604.11805, https://arxiv.org/abs/2505.24760, https://arxiv.org/abs/2609.34214, https://arxiv.org/abs/2510.15414, https://arxiv.org/abs/2610.06204, https://arxiv.org/abs/2601.16276, https://arxiv.org/abs/2601.08584
