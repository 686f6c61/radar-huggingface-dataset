# Gab378/Raven

## Resumen

Raven es un agente de aprendizaje por refuerzo desarrollado por el usuario Gab378 (proyecto Daedalus) para jugar a un juego de tablero de laberinto móvil para cuatro jugadores, inspirado en Labyrinth. No es un modelo de lenguaje: es una red neuronal de política, valor y creencia entrenada con un esquema tipo AlphaZero, que se combina con una búsqueda MCTS sobre conjuntos de información (IS-MCTS) para decidir jugadas en un entorno de observabilidad parcial.

El modelo resuelve el problema de tomar decisiones secuenciales bajo información imperfecta: cada jugador solo ve su propia carta de objetivo y debe inferir los objetivos de los rivales. Para ello, la red incorpora una cabeza de creencia que predice el objetivo de cada oponente y que se muestrea durante la búsqueda. Es relevante como ejemplo reproducible de AlphaZero aplicado a juegos multijugador con azar y creencias, y como referencia para investigadores que trabajan en POMDP, self-play y búsqueda con información imperfecta.

El artefacto publicado es un único fichero de pesos en PyTorch (`raven.pt`, aproximadamente 0,1 GB) que contiene los pesos de la red y los argumentos de arquitectura. El código, el entorno y el artículo asociado están en el repositorio Daedalus de GitHub.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Torre convolucional residual con cuatro cabezas (shift, move, value, belief) y búsqueda IS-MCTS |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (entrada: codificación del tablero 7x7 más vector de características extra) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | PyTorch pickle (`raven.pt`) |

## Arquitectura y entrenamiento

La red recibe una codificación egocéntrica del tablero de 7x7, con planos para el tablero y un vector de características adicionales. La observabilidad es parcial conforme a las reglas oficiales: el agente solo ve su propia carta de objetivo. Sobre esa entrada opera una torre convolucional residual con cuatro cabezas: una cabeza `shift` de 48 logits, una cabeza `move` de 49 logits, una cabeza `value` que produce un valor por asiento y una cabeza `belief` que predice el tesoro objetivo de cada oponente.

La búsqueda es un IS-MCTS de observador único con respaldos max^n, en el que los objetivos de los rivales se muestrean a partir de la cabeza de creencia. La selección en la raíz usa PUCT o Gumbel.

El entrenamiento se realizó en tres fases: primero clonación de comportamiento a partir de un experto codicioso; después self-play tipo AlphaZero con oponentes codiciosos ocupando una parte de los asientos; y por último ajuste fino con un descuento de victoria por turno, seguido de una comprobación de aceptación (gating) frente a la red anterior.

## Capacidades

- Juego de tablero multijugador (cuatro jugadores) en un tablero de laberinto móvil de 7x7.
- Planificación bajo información imperfecta mediante IS-MCTS con información de creencias sobre los objetivos de los oponentes.
- Predicción del tesoro objetivo de cada oponente (cabeza de creencia).
- Evaluación de posiciones con un valor por asiento (cabeza de valor).
- Selección de acciones de desplazamiento y movimiento del tablero (cabezas shift y move).
- No es un modelo de lenguaje: no genera texto, no soporta tool calling, no tiene capacidades multilingües ni modo de razonamiento en lenguaje natural.

## Casos de uso

- Investigación en AlphaZero para juegos multijugador: el agente sirve como referencia reproducible para estudiar self-play con más de dos jugadores y respaldos max^n en lugar del respaldo min-max clásico.
- Estudio de POMDP e información imperfecta: la cabeza de creencia y el muestreo de objetivos rivales durante la búsqueda permiten analizar cómo se comporta un agente cuando no observa el estado completo.
- Evaluación de búsqueda con información imperfecta: el agente se puede usar como oponente fijo en experimentos que comparen PUCT frente a Gumbel en la selección de raíz.
- Desarrollo de entornos de juego: el repositorio Daedalus incluye el entorno, por lo que el agente sirve para validar reglas, recompensas y dinámicas de laberinto móvil antes de entrenar otras políticas.
- Benchmark de agentes de juego: con `python -m train.evaluate --agent mcts:raven.pt:128 --opponent greedy --games 200` se puede medir la tasa de victoria frente a un oponente codicioso en partidas de cuatro jugadores.
- Demostración interactiva: el comando `python -m labyrinth.hub --agent mcts:raven.pt:512` levanta un servidor local en `http://127.0.0.1:8000` para jugar contra el agente.
- Punto de partida para ajuste fino: los pesos pueden cargarse con `load_checkpoint("raven.pt")` y usarse como inicialización en experimentos propios, teniendo en cuenta que el fichero no incluye estado del optimizador.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica únicamente que cada evaluación enfrenta a un agente en un asiento rotatorio contra tres oponentes, que la tasa de victoria de paridad en un juego de cuatro jugadores es del 25 % y que, debido al componente de azar del juego, las diferencias pequeñas de tasa de victoria requieren muchas partidas para medirse.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el repositorio de pesos ocupa aproximadamente 0,1 GB, por lo que el modelo cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: no disponible; por el tamaño del artefacto, cualquier GPU con al menos unos pocos GB de memoria es suficiente.
- Cabe en GPU consumer: sí, con alta probabilidad en cualquier GPU consumer moderna, dado el tamaño del fichero.
- Opciones de despliegue: carga directa en PyTorch mediante `load_checkpoint`; servidor local de juego con `python -m labyrinth.hub`; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye modelos comparables de la misma categoría (agentes AlphaZero para juegos de tablero multijugador con información imperfecta).

## Limitaciones y advertencias

- El juego tiene mucho azar, por lo que las diferencias pequeñas de tasa de victoria requieren muchas partidas para medirse de forma fiable.
- El agente se entrenó y evaluó únicamente en la configuración de cuatro jugadores.
- Donde las reglas difieren del juego de caja, el fichero `RULES.md` del repositorio de código lista las diferencias.
- El fichero `raven.pt` es un pickle de PyTorch: debe cargarse solo desde fuentes de confianza.
- El fichero no contiene estado del optimizador, por lo que no está pensado para reanudar el entrenamiento.
- Proyecto de investigación independiente, no afiliado ni respaldado por Ravensburger; Labyrinth y Ravensburger son marcas de Ravensburger AG.
- Licencia MIT: permite uso comercial, pero conviene revisar las condiciones del repositorio de código asociado.
- No es un modelo de lenguaje: no debe esperarse generación de texto, soporte multilingüe ni capacidades de agente conversacional.

## Enlaces

- Hugging Face: https://huggingface.co/Gab378/Raven
- Repositorio de código, entorno y artículo: https://github.com/Arkadian378/Daedalus
