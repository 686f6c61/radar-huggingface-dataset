# fotorimus/caissa-octave

## Resumen

Caïssa-2 — OCTAVE es un proyecto de investigación sobre ajedrez por ordenador desarrollado por el usuario fotorimus, publicado en Hugging Face bajo el identificador `fotorimus/caissa-octave`. No se trata de un modelo de lenguaje al uso, sino de una arquitectura de red neuronal específica para ajedrez que sustituye el cuello de botella conceptual de su predecesor (Caïssa-1) por un tronco latente libre de 256 dimensiones, con una cabeza de conceptos auxiliar que actúa como medición y no como restricción de capacidad.

El proyecto plantea cuatro cambios de paradigma: abrir el tronco (de 8 a 256 dimensiones), buscar sobre el campo mediante PUCT/MCTS con prior y valor de red, destilar mediante auto-juego imitando al denominado "lattice player" en lugar de a humanos, y usar una memoria geométrica basada en un índice de conceptos de 9 flotantes con recuperación k-NN como prior de búsqueda. Todo el sistema está implementado en numpy y python-chess, sin GPU, sin motor externo y sin red, y cada número es reproducible a partir de una semilla.

La relevancia del proyecto es metodológica: propone una forma de separar capacidad de representación (tronco libre) de interpretabilidad (cabeza de conceptos como medición auxiliar) y de hacer explícitas las razones de descarte de la búsqueda en términos de ejes conceptuales. El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y un tamaño de 0.0 GB, lo que sugiere que los pesos no están publicados o el repositorio contiene únicamente código.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Red neuronal densa específica para ajedrez: tronco libre de 256 dimensiones con cabeza de conceptos auxiliar, búsqueda PUCT/MCTS con prior y valor de red, memoria de conceptos k-NN |
| Parámetros totales | no disponible |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (no es un modelo de lenguaje; la entrada es una codificación de tablero de 832 dimensiones) |
| Tipos de cuantización | no disponible |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | Apache-2.0 |
| Formato de pesos | no disponible (el repositorio indica 0.0 GB; el código es numpy + python-chess) |

## Arquitectura y entrenamiento

La arquitectura se articula en cuatro pasos documentados en el repositorio. Primero, el tronco: una capa `h = relu(Wt @ board)` que proyecta la codificación de tablero de 832 dimensiones a un espacio latente de 256 dimensiones, sobre el que la política lee directamente mediante `policy = softmax(Wp @ h)`. La cabeza de conceptos `concepts = tanh(Wc @ h + bc)` se mantiene como tarea auxiliar y mide ocho ejes conceptuales, pero ya no limita la capacidad del modelo como ocurría en Caïssa-1, donde el estado oculto era un vector de 8 dimensiones que actuaba de cuello de botella.

Segundo, la búsqueda: PUCT/MCTS que combina prior y valor de la red, con el guard actuando como corte y con explicaciones a nivel de eje para cada rama descartada. Tercero, el entrenamiento: destilación por auto-juego en la que la red imita al lattice player (el agente cuya política se compone de campo, búsqueda PUCT, guard basado en la derivada de la cabeza de conceptos y memoria de recuperación), no a partidas humanas. Cuarto, la memoria: un índice de conceptos de 9 flotantes con recuperación k-NN que alimenta un prior de búsqueda. No se especifican en la información disponible el número de tokens de entrenamiento ni la composición del dataset, más allá de que el señal de entrenamiento es el propio juego auto-generado.

## Capacidades

- Juego de ajedrez: selección de movimientos legales por construcción (tasa de legalidad 1.0 según la model card).
- Búsqueda con PUCT/MCTS que integra prior y valor de red.
- Explicabilidad de descartes: `LatticePlayer.explain(board)` devuelve el movimiento elegido, los conteos de visitas y, para cada rama descartada, una razón en términos de ejes conceptuales (por ejemplo, pérdida material según SEE o caída atípica de seguridad del rey con z-score).
- Medición de conceptos en ocho ejes mediante cabeza auxiliar, con error absoluto medio (concept MAE) frente a un extractor de referencia.
- Memoria geométrica: índice de conceptos de 9 flotantes con recuperación k-NN como prior de búsqueda.
- No soporta tool calling, function calling, agentes multi-paso, capacidades multilingües, visión ni audio: no es un modelo de lenguaje.

## Casos de uso

- Investigación en interpretabilidad de redes de ajedrez: la separación entre tronco libre y cabeza de conceptos permite estudiar cuánta capacidad se pierde al restringir el estado oculto a un vector conceptual, comparando ThroatNet (Caïssa-1) y OctaveNet (Caïssa-2) con el mismo contrato de entrada.
- Análisis de errores explicable: `LatticePlayer.explain` devuelve, para cada rama descartada, una razón en términos de ejes (material, seguridad del rey, etc.), lo que permite auditar por qué el sistema rechaza una jugada concreta en lugar de ofrecer solo una evaluación numérica.
- Reproducción de experimentos sin hardware especializado: al ser numpy + python-chess y reproducible por semilla, se puede ejecutar el pipeline completo (`python -m caissa2.eval.cli`) en CPU para validar resultados de investigación.
- Estudio de destilación por auto-juego: el bucle de self-play destila al lattice player en la red, lo que permite comparar la calidad de la imitación (top-1 frente al profesor) con la del profesor original.
- Evaluación de métricas tácticas: el corpus táctico retenido (posiciones donde al menos una jugada legal pierde material) permite medir blunder rate y top-1 en condiciones donde la métrica discrimina, a diferencia de posiciones tranquilas donde todos los modelos puntúan 0%.
- Docencia y experimentación con MCTS y PUCT: el código de búsqueda con cortes por guard y explicaciones por eje sirve como base didáctica para estudiar la integración de priors de red y heurísticas conceptuales en búsqueda de árbol.

## Benchmarks y rendimiento

La model card define cuatro métricas (blunder rate, top-1, concept MAE y legalidad) medidas sobre un corpus táctico retenido, pero no se han publicado resultados numéricos de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el proyecto se ejecuta en CPU con numpy, sin GPU según la model card.
- GPU recomendadas: no aplica según la información disponible (el autor indica explícitamente "No GPU").
- Cabe en GPU de consumo: no aplica; el diseño está pensado para ejecución en CPU.
- Opciones de despliegue: instalación como paquete Python (`pip install -e ".[dev]"`) y ejecución del CLI de evaluación (`python -m caissa2.eval.cli --out reports/octave.json`). No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Tronco / estado oculto | Búsqueda | Entrenamiento | Licencia |
|---|---|---|---|---|---|
| Caïssa-2 — OCTAVE | Red de ajedrez con conceptos auxiliares | 256 dimensiones libres | PUCT/MCTS con guard y memoria | Auto-juego destilando al lattice player | Apache-2.0 |
| Caïssa-1 | Red de ajedrez con cuello de botella conceptual | 8 dimensiones (el vector de conceptos es el estado oculto) | no disponible en la información | no disponible en la información | no disponible en la información |
| Otros motores de ajedrez neuronales (AlphaZero, Leela Chess Zero) | Red de ajedrez con MCTS | no disponible en la información | MCTS con prior y valor | Auto-juego | no disponible en la información |

La comparación con AlphaZero o Leela Chess Zero no puede cuantificarse con los datos disponibles; se incluyen solo como referencia de categoría.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no genera texto, no soporta tool calling ni agentes conversacionales; cualquier uso fuera del ajedrez queda fuera de su diseño.
- El repositorio presenta 0 descargas, 0 likes y un tamaño de 0.0 GB, lo que indica que no hay pesos publicados ni evidencia de uso por terceros; la disponibilidad práctica del modelo es incierta.
- No se han publicado resultados numéricos de benchmarks en la información disponible, por lo que no puede evaluarse su fuerza de juego relativa.
- Las métricas definidas (blunder rate, top-1, concept MAE) se miden sobre un corpus táctico; en posiciones tranquilas la model card reconoce que todos los modelos puntúan 0% y la métrica no discrimina.
- La licencia es Apache-2.0, lo que permite uso comercial del código, pero al no haber pesos publicados ni datos de entrenamiento detallados, la reproducibilidad completa depende de reentrenar desde cero.
- Riesgo de alucinación y sesgos: no aplica en el sentido habitual de modelos de lenguaje; el riesgo relevante es el error táctico (blunder) y la posible discrepancia entre la cabeza de conceptos y el extractor de referencia (concept MAE).
- El proyecto se declara separado de Caïssa-1 y depende de los contratos de este (codificación de 832 dimensiones, máscara de legalidad de 4096 dimensiones, ocho ejes conceptuales), por lo que cambios en esos contratos afectan a la compatibilidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/fotorimus/caissa-octave
- Proyecto Caïssa-1 (GitHub): https://github.com/feromirdanton-ui/caissa
- Documento de paradigma citado en la model card: `docs/PARADIGM.md` (ruta dentro del repositorio, sin URL pública disponible)
