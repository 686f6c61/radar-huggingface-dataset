# MAIN-Lab/qwen3-0.6b-tictactoe

## Resumen

Qwen3-0.6B · tic-tac-toe es un ajuste fino completo del modelo Qwen3-0.6B de Alibaba, desarrollado por MAIN Lab como parte de su serie de benchmarks internos (concretamente el Benchmark #006). El objetivo no es un asistente generalista, sino demostrar que un modelo de lenguaje pequeno puede absorber de forma exacta el comportamiento de un profesor perfecto: en este caso, un solucionador minimax del tres en raya. El resultado es un modelo que juega de forma optima a este juego y que, segun la model card, no pierde ninguna partida contra ninguna linea de oponente posible.

El modelo parte de la arquitectura Qwen3 de 0.6B parametros (transformer denso, con un total real de 751.632.384 parametros segun los pesos en safetensors) y se entrena mediante destilacion desde el profesor minimax. El interes practico es limitado fuera del juego, pero tecnicamente es relevante como prueba de concepto de destilacion exacta en modelos pequenos y como caso de estudio de ajuste fino completo sobre hardware modesto (4 nucleos de CPU).

La relevancia actual reside en su valor metodologico: demuestra que una tarea completamente resoluble por enumeracion puede transferirse a un modelo de 0.6B con una tasa de acierto del 100% en el conjunto completo de tableros y del 96.8% en tableros no vistos durante una fase de entrenamiento. No es un modelo para produccion general, sino una referencia de investigacion sobre destilacion y evaluacion exhaustiva.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (base Qwen3-0.6B) |
| Parametros totales | 751.632.384 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (heredada de Qwen3-0.6B; no especificada en la model card) |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; no se documentan GGUF ni otras variantes) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un ajuste fino completo (full fine-tune) de Qwen3-0.6B, un transformer denso de la familia Qwen3. No se introduce ninguna modificacion arquitectonica: se conserva la estructura del modelo base y se congelan los embeddings durante el entrenamiento. El entrenamiento usa AdamW con autocast en bf16 sobre 4 nucleos de CPU, lo que da una idea del bajo coste computacional de la tarea.

Los datos de entrenamiento son los 4.520 tableros no terminales alcanzables en el tres en raya. Para cada tablero, el objetivo es el conjunto de movimientos que preservan el valor del juego segun el solucionador minimax (el profesor). La funcion de perdida es −log P(cualquier casilla optima), calculada sobre el vocabulario completo, lo que permite que el modelo aprenda a asignar probabilidad a cualquiera de las jugadas validas sin forzar una unica respuesta. El entrenamiento se divide en dos fases: la fase A (3.000 pasos × 32, aproximadamente 6 horas) sin los tableros reservados para evaluacion, y la fase B (1.500 pasos × 32, 3.5 horas) sobre todos los tableros, deteniendose cuando cada tablero se respondio correctamente dos veces seguidas. La innovacion destacable es la evaluacion exhaustiva: se comprobaron todas las lineas de oponente posibles (619 lineas) tanto jugando como X como como O, con 0 derrotas.

## Capacidades

- Juego optimo del tres en raya: selecciona una casilla optima en el 100% de los 4.520 tableros alcanzables y en el 96.8% de 719 tableros no vistos durante una fase de entrenamiento separada.
- Generacion de un unico digito como respuesta: el modelo esta disenado para completar la jugada con un solo token (la casilla 1-9), sin plantilla de chat.
- Robustez frente a oponentes: 0 derrotas en 619 lineas de oponente comprobadas de forma exhaustiva y 0 derrotas en 1.000 partidas contra un jugador perfecto.
- Rendimiento contra jugador aleatorio: 93% de victorias y 0 derrotas en 1.000 partidas.
- Escritura de casillas legales en texto libre: 100% de acierto al generar una casilla valida.
- Sin soporte documentado de tool calling, function calling, agentes, razonamiento multi-paso, vision, audio ni modo thinking.
- Capacidades multilingues: no documentadas; el modelo esta especializado en un formato de prompt muy concreto en ingles.

## Casos de uso

- Demostracion de destilacion exacta: usar el modelo como referencia en articulos o clases para mostrar como un profesor determinista (minimax) puede transferirse a un modelo de 0.6B con acierto del 100% en un dominio enumerable.
- Evaluacion de tecnicas de ajuste fino: servir como banco de pruebas controlado para comparar estrategias de entrenamiento (congelacion de embeddings, funciones de perdida sobre conjuntos de acciones optimas, fases de entrenamiento) con una metrica objetiva y exhaustiva.
- Generacion de datos sinteticos de juego: integrar el modelo en un pipeline que genere trayectorias de tres en raya para entrenar otros modelos o para validar solucionadores.
- Agente de juego en entornos de investigacion: incorporar el modelo como oponente o como oraculo en un entorno de RL o de planificacion, dado que su politica es optima en el conjunto completo de tableros.
- Prueba de concepto de inferencia en CPU: desplegar el modelo en hardware modesto (el entrenamiento se hizo en 4 nucleos de CPU) para validar pipelines de inferencia de un solo token en entornos sin GPU.
- Validacion de prompts y plantillas: usar el formato de prompt documentado (tablero con casillas numeradas y frase "You play X/O") como caso de prueba para sistemas de evaluacion de modelos que miden adherencia estricta a formato.
- Docencia sobre juegos resueltos: ilustrar la diferencia entre memorizacion de un espacio de estados finito y generalizacion a estados no vistos, usando la comparacion entre el 100% en tableros vistos y el 96.8% en tableros reservados.

## Benchmarks y rendimiento

Resultados publicados en la model card, con el mismo prompt y codigo para todos los modelos:

| Test | Qwen3-0.6B antes | Gemma 3 270M | SmolLM3-3B | Este modelo |
|---|---|---|---|---|
| Mejor movimiento, 4.520 tableros | 58.9% | 57.8% | 57.3% | 100% |
| Mejor movimiento, 719 tableros no vistos | 60.6% | 59.9% | 58.8% | 96.8% |
| Lineas de oponente perdidas (exhaustivo) | 560 / 1.023 | 458 / 901 | 603 / 1.112 | 0 / 619 |
| Derrotas contra jugador perfecto (1.000 partidas) | 971 | 1.000 | 992 | 0 |
| Victorias contra jugador aleatorio (1.000 partidas) | 56% | 62% | 49% | 93% (0 derrotas) |
| Escribe casilla legal (texto libre) | 71% | 89% | 11% | 100% |

Nota de la model card: un jugador aleatorio acierta el mejor movimiento el 58% de las veces. Los 719 tableros no vistos corresponden a un entrenamiento separado sin ese 15% de clases de simetria; el modelo publicado se entreno con todos los tableros.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo tiene 751.632.384 parametros; en bf16 requiere aproximadamente 1.5 GB de pesos, y en fp32 unos 3 GB. Con overhead de activaciones y cache, cabe holgadamente en cualquier GPU consumer con 4 GB o mas.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4060, RTX 4090) es suficiente; tambien funciona en CPU, dado que el entrenamiento se realizo en 4 nucleos de CPU.
- Cabe en GPU consumer: si, en practicamente todas las GPU con al menos 4 GB de VRAM.
- Opciones de despliegue: transformers (documentado en la model card con `AutoModelForCausalLM` y `generate` con `max_new_tokens=1`); no se documentan variantes GGUF, por lo que llama.cpp, Ollama o vLLM no estan verificados para este checkpoint concreto.
- Latencia y throughput: no disponibles. La generacion es de un unico token, por lo que la latencia por jugada deberia ser muy baja, pero no se publican mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Mejor movimiento (4.520 tableros) | Derrotas contra perfecto | Licencia |
|---|---|---|---|---|---|
| MAIN-Lab/qwen3-0.6b-tictactoe | 751.632.384 | no disponible | 100% | 0 / 1.000 | Apache-2.0 |
| Qwen/Qwen3-0.6B (base) | 0.6B | no disponible | 58.9% | 971 / 1.000 | Apache-2.0 |
| Gemma 3 270M | 270M | no disponible | 57.8% | 1.000 / 1.000 | no disponible en la informacion |
| SmolLM3-3B | 3B | no disponible | 57.3% | 992 / 1.000 | no disponible en la informacion |

La comparacion es valida solo en el dominio del tres en raya: los modelos generalistas no estan entrenados para esta tarea y su rendimiento refleja ausencia de especializacion, no inferioridad general.

## Limitaciones y advertencias

- Dominio extremadamente estrecho: el modelo solo sabe jugar al tres en raya en el formato de prompt documentado; no es un asistente conversacional ni un modelo de proposito general.
- Sesgo de evaluacion: el juego es finito y completamente enumerable, por lo que el modelo pudo ver todos los tableros durante el entrenamiento; el resultado no implica capacidad de generalizacion a dominios mas grandes, como reconoce la propia model card.
- Riesgo de alucinacion fuera de distribucion: ante prompts distintos al formato esperado, el modelo puede generar texto incoherente o casillas ilegales; no hay evaluacion publicada fuera del formato.
- Sin plantilla de chat: el uso esta pensado como completion plano; aplicar una plantilla de chat puede degradar el comportamiento.
- Idiomas: no se documenta soporte multilingue; el prompt de referencia esta en ingles.
- Licencia Apache-2.0: permite uso comercial, pero al derivar de Qwen3-0.6B conviene revisar las condiciones del modelo base.
- Sin datos de benchmarks generalistas (MMLU, HumanEval, GSM8K): no disponibles, y no serian representativos de este ajuste.
- Fecha de creacion en el repositorio (2026-11-24): conviene verificar la vigencia y posibles actualizaciones del checkpoint antes de usarlo en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/MAIN-Lab/qwen3-0.6b-tictactoe
- Modelo base: https://huggingface.co/Qwen/Qwen3-0.6B
- Repositorio de MAIN Lab (codigo en `tictac/`): no disponible como URL directa en la informacion proporcionada
- Paper, blog o demo adicionales: no disponibles en la informacion proporcionada
