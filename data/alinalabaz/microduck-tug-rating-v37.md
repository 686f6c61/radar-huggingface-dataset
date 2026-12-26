# alinalabaz/microduck-tug-rating-v37

## Resumen
`microduck-tug-rating-v37` es una política de control para robótica simulada publicada por el usuario `alinalabaz` en Hugging Face, diseñada específicamente como entrada para la competición Tug of War de la Microduck Arena. No es un modelo de lenguaje: es un único archivo ONNX que recibe 61 observaciones y emite 14 acciones, con una red de cuatro capas entrenada mediante aprendizaje por refuerzo para tirar de una cuerda en simulación.

El modelo es un remix con dos componentes: cinco "tapes" de acciones en bucle abierto para los cinco combates de rating (reformateados mediante búsqueda local sobre los registros de otros participantes como `DenRakEiw` y `jrubiosainz`) y una red neuronal afinada por RL en siete ejecuciones sucesivas a partir de `rumezhak/microduck-tug-cup7-tug14-search-own`. La competición valora la distancia de arrastre en centímetros; esta versión reporta una puntuación de rating de 169,006948 cm, la más alta de su autor hasta la fecha.

Es relevante ahora porque la Microduck Arena es un banco de pruebas abierto de políticas robóticas basadas en aprendizaje, donde diferentes autores iteran semanalmente sobre combinaciones de tapes y redes afines. Este archivo ilustra un patrón común en esa comunidad: reutilización de políticas base, ajuste fino ligero y optimización de formato para inferencia ONNX, más que entrenamiento desde cero.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal densa de 4 capas, exportada a ONNX (forma de salida 61 entradas / 14 salidas) |
| Parametros totales | No disponible en la informacion proporcionada |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (entrada fija de 61 observaciones) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No aplica (modelo de control robótico) |
| Licencia | No disponible |
| Formato de pesos | ONNX (un único archivo) |

## Arquitectura y entrenamiento
La política es una red neuronal densa de cuatro capas con 61 entradas (vector de observaciones del estado de la simulación) y 14 salidas (vector de acciones de las articulaciones del robot). El modelo se compone de dos comportamientos según la modalidad del combate: para los cinco combates de rating, la red reconoce el ángulo articular de la pose inicial y reproduce un "tape" de acciones en bucle abierto indexado por la última acción emitida; para el resto de combates, incluidos todos los de copa, ejecuta directamente la red afinada desde el primer paso.

El entrenamiento se realizó en dos fases. Primero, `rumezhak` partió de la red de `DenRakEiw/microduck-songkran-duck-tug14` y reajustó la capa final y el normalizador de observaciones. Después, `alinalabaz` ejecutó siete rondas consecutivas de aprendizaje por refuerzo contra el campo de la copa, con cambios en los pesos acotados: el mayor cambio individual fue de 0,088 y el típico de 0,01. El normalizador de observaciones permaneció intacto respecto al modelo base. No se documenta composición de dataset ni número de pasos de entrenamiento.

Los cinco tapes de rating provienen de combates grabados por otros participantes y se mejoraron mediante búsqueda local, con ganancias de entre 0,00000 y 0,00121 cm. El detalle de autoría y procedencia se tabula explícitamente en la model card.

## Capacidades
- Generación de acciones de control robótico continuo (14 dimensiones) en simulación.
- Reconocimiento de la pose inicial para seleccionar entre tapes en bucle abierto o la red de política en bucle cerrado.
- Ejecución de estrategia de "tirar de la cuerda" (Tug of War) contra campos de oponentes en la Microduck Arena.
- Inferencia en un único archivo ONNX, apta para ejecución determinista.
- No soporta tool calling, agentes, multi-step reasoning, capacidades multilingües, visión ni audio: su ámbito es exclusivamente la política de control en el simulador de la Microduck Arena.
- No es un controlador para un robot físico; la propia model card lo advierte.

## Casos de uso
- Evaluación de políticas robóticas en la Microduck Arena: servir como entrada en el espacio de la competición Tug of War para medir la distancia de arrastre en centímetros frente a otras políticas publicadas.
- Reproducción de experimentos de búsqueda local sobre tapes de acción: los cinco tapes documentados con sus ganancias permiten auditar el efecto de la optimización local sobre una línea base publicada.
- Estudio de aprendizaje por refuerzo de bajo presupuesto: el ajuste de siete rondas con cambios máximos de 0,088 por peso ejemplifica una metodología de RL ligera sobre políticas ya entrenadas por terceros.
- Inferencia embebida con ONNX Runtime: el único archivo ONNX con 61 entradas y 14 salidas es adecuado para pipelines de inferencia en tiempo real en simulación o para pruebas en CPU sin dependencias de frameworks grandes.
- Benchmark de reutilización de políticas: comparar los resultados reportados (169,006948 cm) con los de las políticas base permite estudiar cuánto valor añade el ajuste fino sucesivo frente al desarrollo desde cero.
- Enseñanza y divulgación en robótica simulada: el archivo y su documentación de autoría son un caso didáctico sobre colaboración entre participantes en un entorno competitivo abierto.

## Benchmarks y rendimiento
Los únicos datos de rendimiento publicados son las puntuaciones de los cinco combates de rating y la puntuación agregada, no benchmarks estandarizados de lenguaje o visión.

| Combate (seed) | Puntuacion (cm) | Fuente base |
|---|---|---|
| Seed 1 | 169,05816 | `DenRakEiw/microduck-git-pull-force-v17g-169006` + 0,00121 cm de búsqueda local |
| Seed 2 | 169,12675 | `DenRakEiw/microduck-git-pull-force-v17b-169006` + 0,00000 cm |
| Seed 3 | 168,82380 | `jrubiosainz/microduck-tug-r27-8ad6477d` + 0,00000 cm |
| Seed 4 | 169,46829 | `jrubiosainz/microduck-tug-r40-770a457e` + 0,00001 cm |
| Seed 5 | 168,55774 | `DenRakEiw/microduck-git-pull-force-v17f-169006` + 0,00007 cm |
| Rating agregado | 169,006948 | - |

Como referencia, la model card indica que `tug-rating-v36` del mismo autor puntúa 169,006946 y la entrada líder en el momento de la construcción, `tug-r41 search remix` de `jrubiosainz`, puntúa 169,006947.

## Requisitos de hardware
- VRAM estimada para inferencia: mínima; un único archivo ONNX de cuatro capas y 61/14 entradas/salidas cabe en cualquier GPU o incluso en CPU.
- GPU recomendadas: no se especifican; por tamaño, cualquier GPU consumer (GTX, RTX) es suficiente.
- Cabe en GPU consumer: sí, con amplio margen.
- Opciones de despliegue: ONNX Runtime; la librería declarada es `microduck`; no se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI (son herramientas de LLM y no aplican).
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Tipo | Puntuacion rating (cm) | Licencia | Disponibilidad |
|---|---|---|---|---|
| `alinalabaz/microduck-tug-rating-v37` (este) | Política ONNX (4 capas) | 169,006948 | No disponible | Hugging Face, 0 descargas |
| `alinalabaz/microduck-tug-rating-v36` | Política ONNX (4 capas) | 169,006946 | No disponible | Hugging Face |
| `jrubiosainz/microduck-tug-r41 search remix` | Política (formato no detallado) | 169,006947 | No disponible | Hugging Face |
| `rumezhak/microduck-tug-cup7-tug14-search-own` | Política base (4 capas) | No disponible | No disponible | Hugging Face |
| `DenRakEiw/microduck-songkran-duck-tug14` | Política base (4 capas) | No disponible | No disponible | Hugging Face |

## Limitaciones y advertencias
- Uso exclusivamente en simulación: la model card indica explícitamente "Simulation only. Not a controller for a real robot.".
- Rendimiento muy dependiente de la semilla del combate de copa; los tapes de rating solo se activan cuando la pose inicial coincide con la reconocida.
- Riesgo de sobreajuste a los cinco combates de rating documentados: la métrica agregada se construye a partir de esos cinco seeds concretos.
- Licencia no disponible: no se especifican términos de uso comercial, redistribución ni atribución.
- La puntuación de rating se muestra a seis decimales, con diferencias entre entradas de magnitud ~1e-6 cm; la separación práctica entre las tres primeras entradas es mínima y debe interpretarse con cautela.
- La autoría de los tapes es compartida y parcialmente reconstructiva: pueden existir discrepancias entre la procedencia declarada y el orden real de publicación.
- Sin información sobre sesgos, alucinación o multilingüismo, al no ser un modelo de lenguaje.
- Sin benchmarks estandarizados ni métricas de latencia/throughput publicadas.

## Enlaces
- Hugging Face: https://huggingface.co/alinalabaz/microduck-tug-rating-v37
- Microduck Arena (Space): https://huggingface.co/spaces/pollen-robotics/microduck-arena
- Modelo base de la red: https://huggingface.co/rumezhak/microduck-tug-cup7-tug14-search-own
- Modelo base de los hidden layers y normalizador: https://huggingface.co/DenRakEiw/microduck-songkran-duck-tug14
- Fuente de tapes de rating:
  - https://huggingface.co/DenRakEiw/microduck-git-pull-force-v17g-169006
  - https://huggingface.co/DenRakEiw/microduck-git-pull-force-v17b-169006
  - https://huggingface.co/DenRakEiw/microduck-git-pull-force-v17f-169006
  - https://huggingface.co/jrubiosainz/microduck-tug-r27-8ad6477d
  - https://huggingface.co/jrubiosainz/microduck-tug-r40-770a457e
