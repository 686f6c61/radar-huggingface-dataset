# alinalabaz/microduck-tug-rating-v81

## Resumen
`microduck-tug-rating-v81` es una política de control para robótica, publicada por el usuario alinalabaz, diseñada específicamente para la competición "Tug of War" de la Microduck Arena (Pollen Robotics). El modelo es una política de aprendizaje por refuerzo (RL) que controla un robot simulado "microduck" para tirar de una cuerda y arrastrar al oponente, un entorno de simulación muy acotado.
El modelo se distribuye como un único archivo ONNX con 61 observaciones de entrada y 14 acciones de salida. Su estrategia combina cinco "cintas de acciones" en bucle abierto (open-loop action tapes) para las cinco rondas de fase de rating y una red neuronal de cuatro capas, afinada mediante RL, para el resto de combates. Es relevante ahora porque la arena promueve competiciones donde los modelos compiten por una puntuación de rating (distancia de arrastre en cm), y esta versión v81 representa una iteración de un "remix" o fusión de múltiples políticas anteriores (principalmente de los autores jrubiosainz, DenRakEiw y rumezhak).
Es importante señalar que es una política de simulación pura: no está pensada ni es válida para controlar un robot físico real.

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal de 4 capas (ONNX) con memoria de acción anterior, para control de política |
| Parametros totales | no disponible (tamaño del repo: 0.0 GB) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (política de control basada en observaciones, no modelo de lenguaje) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | no disponible |
| Formato de pesos | ONNX |

## Arquitectura y entrenamiento
La arquitectura es una red neuronal muy pequeña de cuatro capas, exportada a ONNX, con 61 observaciones de entrada y 14 acciones de salida. El modelo funciona como una política de control que, en modo de fase de rating, reconoce determinadas poses iniciales de los ángulos articulares y reproduce una "cinta" pregrabada de acciones, claveada por la acción que dio el paso anterior. En el resto de combates (como los de copa), actúa la red neuronal afinada desde el primer paso. Ese finetuning se realizó mediante aprendizaje por refuerzo en siete ejecuciones consecutivas contra el campo de copa, partiendo de `rumezhak/microduck-tug-cup7-tug14-search-own`. El "remix" combina múltiples fuentes previas de los usuarios jrubiosainz, DenRakEiw y rumezhak. La normalización de las observaciones no fue modificada. El modelo se describe como "Simulation only", una entrada para la Microduck Arena, no un controlador para un robot real.

## Capacidades
- Control de políticas en simulación para el juego "Tug of War" de Microduck Arena.
- Capacidad de seguir tapes pregrabadas en fase de rating y ejecutar la política RL en las rondas de copa.
- Reconocimiento de la pose inicial de los ángulos articulares para distinguir el inicio de una ronda de rating.
- Memoria de la acción anterior para mantener la coherencia de la tape.
- No incluye capacidades de generación de texto, visión, audio, razonamiento lingüístico ni matemáticas.
- No soporta tool calling ni function calling.
- No está pensado como agente multiuso ni como asistente generalista.
- Su único cometido es generar secuencias de acciones de control para el robot microduck en el entorno de la simulación.

## Casos de uso
- Competición en la Microduck Arena: usar esta política como candidata en las rondas de Tug of War, donde su objetivo es maximizar la distancia de arrastre en centímetros (rating reportado de 169.046046 cm). Es adecuada porque ya está integrada en el formato y los requisitos de la arena.
- Benchmarking de políticas de RL: comparar su rendimiento frente a políticas previas de la misma serie (r424, v80, etc.) en las rondas de rating, como evaluacion cuantitativa.
- Investigación en control por refuerzo para robótica simulada: emplear el archivo ONNX como política base para estudiar transferencia y robustez de entrenamientos RL en un entorno de "tug of war".
- Desarrollo de pipelines de evaluación automatizada en simulación: cargar el ONNX y ejecutar simulaciones masivas para medir su comportamiento en diferentes semillas y condiciones.
- Punto de partida para crear nuevas variantes: desde este modello se puede re-entrenar o modificar el RL en futuras iteraciones de la arena.
- Análisis de esta técnica de "remix" de políticas (tapes + policy RL) para ver como se combinan diferentes fuentes de comportamiento en entornos competitivos.
- Pruebas de integración de la librería `microduck` con el formato ONNX en pipelines existentes de control de simulación.

## Benchmarks y rendimiento
La información disponible incluye una métrica específica de la arena: "Rating 169.046046 cm". Se indica que su versión anterior `tug-rating-v80` arroja un rating de 169.044461 cm, y que la política de jrubiosainz `tug-r424 search remix` registra 169.045597 cm; esta versión, al ser un remix, reproduce el mismo comportamiento en las rondas de copa que v80. Sin embargo, no hay resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) porque no es un modelo de lenguaje. En la información disponible no se han publicado tablas de benchmarks con magnitudes tipo MMLU o HumanEval.

| Métrica | Valor |
|---|---|
| Rating Arena (medido en cm) | 169.046046 |
| Rating Arena de su base `tug-rating-v80` | 169.044461 |
| Rating Arena de `jrubiosainz tug-r424 search remix` | 169.045597 |
| Benchmarks estándar (MMLU, HumanEval, etc.) | no disponible |

## Requisitos de hardware
- VRAM estimada: muy baja, al ser un modelo ONNX de 0.0 GB de tamaño de repo (probablemente decenas de KB/MB); el uso de memoria en inferencia es mínimo.
- GPU recomendadas: no requiere GPU dedicada. Cualquier CPU moderna puede ejecutarlo; GPU opcionales como A100, H100 o RTX 4090 no son necesarias.
- Cabe en cualquier consumer GPU e incluso en dispositivos muy limitados.
- Opciones de despliegue: inferencia directa con ONNX Runtime (Python/C++); no aplica vLLM, llama.cpp ni TGI, que son para modelos de lenguaje.
- Latencia y throughput: no disponibles explícitamente, pero dada su arquitectura de red pequeña, las inferencias en CPU serán de submilisegundo a milisegundo.

## Comparativa con modelos similares
| Modelo | Parámetros | Contexto | Rendimiento (rating) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| alinalabaz/microduck-tug-rating-v81 | no disponible | no disponible | 169.046046 cm | no disponible | Hugging Face |
| jrubiosainz/microduck-tug-r424-a78ac090 | no disponible | no disponible | 169.045597 cm (source of tapes) | no disponible | Hugging Face |
| alinalabaz/microduck-tug-rating-v80 | no disponible | no disponible | 169.044461 cm | no disponible | Hugging Face |
| rumezhak/microduck-tug-cup7-tug14-search-own | no disponible | no disponible | no disponible en la información | no disponible | Hugging Face |

## Limitaciones y advertencias
- Solo simulación: no es un controlador para un robot real; usarlo en hardware físico es inválido y potencialmente peligroso.
- Licencia no disponible: no está claro si se permite uso comercial; es un riesgo legal importante.
- Sesgos: al ser una política entrenada en un entorno de simulación específico, puede sobreajustarse a las condiciones particulares de la Microduck Arena.
- Riesgo de alucinación: no aplica en el sentido de modelos generativos, pero sí puede ejecutar acciones no deseadas si se le presentan observaciones fuera de distribución.
- Dependencia de la librería `microduck` y del formato de observaciones concreto (61 entradas); cualquier cambio de entorno invalida el modelo.
- Limitacion de idioma/contexto: no tiene capacidades lingüísticas.
- En fase de rating el modelo reproduce tapes en bucle abierto; su comportamiento puede diferir si se cambia el orden o la semilla de inicio.
- El modelo base es una mezcla de varias fuentes, lo que dificulta atribuir comportamiento específico y trazabilidad completa.

## Enlaces
- Hugging Face: https://huggingface.co/alinalabaz/microduck-tug-rating-v81
- Microduck Arena (Space): https://huggingface.co/spaces/pollen-robotics/microduck-arena
- Base rumezhak: https://huggingface.co/rumezhak/microduck-tug-cup7-tug14-search-own
- Base jrubiosainz: https://huggingface.co/jrubiosainz/microduck-tug-r424-a78ac090
- Base DenRakEiw (referida en la model card): https://huggingface.co/DenRakEiw/microduck-songkran-duck-tug14 (URL inferida a partir del nombre; no confirmada)
