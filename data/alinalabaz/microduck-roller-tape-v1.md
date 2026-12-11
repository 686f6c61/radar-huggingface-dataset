# alinalabaz/microduck-roller-tape-v1

## Resumen

roller-tape-v1 es una política de control para el entorno de simulación Microduck Arena, concretamente para la prueba de 2 m Roller Sprint con ruedas montadas. Lo publica el usuario alinalabaz en Hugging Face y no es un modelo de lenguaje ni una red neuronal entrenada: es un artefacto de inferencia en formato ONNX que contiene cinco "cintas" de acciones en bucle abierto, una por cada semilla oficial del entorno. La política identifica la semilla a partir de los ángulos articulares de la pose inicial y reproduce la secuencia de acciones correspondiente, indexada por la acción emitida en el paso anterior.

El modelo es un remix construido a partir de dos políticas públicas: dashi/microduck-roller-remix-r900 y rumezhak/microduck-roller-composite-v1. Según la propia model card, no supera a la mejor entrada pública (0,887 s de media frente a 0,885 s de composite v1) y su interés es principalmente metodológico: demuestra cómo se pueden recombinar trayectorias publicadas por otros autores para construir una entrada competitiva en la arena.

Es relevante ahora porque ilustra las prácticas emergentes en torno a Microduck Arena, un espacio de evaluación de políticas robóticas en simulación, y porque ejemplifica un caso límite de "modelo" en Hugging Face: un archivo ONNX de 0 GB de tamaño de repo declarado, sin pesos neuronales, cuya utilidad está estrictamente acotada al simulador y a las semillas oficiales. No es un controlador para un robot real.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | No es una red neuronal; política de reproducción de cintas de acciones en bucle abierto (5 cintas, una por semilla) empaquetada en ONNX |
| Parámetros totales | No disponible (no hay parámetros aprendidos; el artefacto contiene tablas de acciones) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica; 61 observaciones de entrada y 14 acciones de salida por paso |
| Tipos de cuantización | No disponible (formato ONNX; no se documentan cuantizaciones) |
| Idiomas soportados | No disponible (no procesa lenguaje) |
| Licencia | No disponible |
| Formato de pesos | ONNX (un único archivo) |

## Arquitectura y entrenamiento

La política no contiene ninguna red neuronal. Su funcionamiento es determinista y basado en tablas: recibe 61 observaciones, reconoce la semilla del entorno a partir de los ángulos articulares de la pose inicial y emite 14 acciones reproducidas desde una cinta previamente grabada, seleccionando el siguiente elemento de la cinta en función de la acción que emitió en el paso anterior. Es, en la práctica, una máquina de estados finita sobre trayectorias grabadas.

Las cintas provienen de dos fuentes. La semilla 1 se grabó de dashi/microduck-roller-remix-r900 y las semillas 2 a 5 de rumezhak/microduck-roller-composite-v1. Para las semillas 2 y 4 se aplicó además una búsqueda estocástica local sobre la cinta usando una réplica exacta en x86-64 del evaluador de la Arena (versión 5 del runner); según el autor, el desplazamiento en el tiempo de cruce fue inferior a un milisegundo y no alteró el tick de 5 ms con el que la Arena mide, por lo que el crédito de esas semillas permanece en la fuente original.

## Capacidades

- Control de política en simulación para la prueba de 2 m Roller Sprint del Microduck Arena, con ruedas montadas.
- Reconocimiento de semilla a partir de la pose inicial (ángulos articulares).
- Reproducción en bucle abierto de cinco trayectorias de acción, una por semilla oficial.
- Inferencia en formato ONNX, apta para ejecutores compatibles con ONNX Runtime.
- No soporta tool calling ni function calling.
- No soporta razonamiento multi-paso ni comportamiento de agente.
- No tiene capacidades multilingües.
- No dispone de modo de razonamiento, visión ni audio.

## Casos de uso

- Evaluación en Microduck Arena: sirve como entrada de referencia para la prueba de 2 m Roller Sprint, permitiendo comparar tiempos de cruce con otras políticas públicas bajo el evaluador oficial.
- Estudio de recombinación de políticas: útil para investigar cómo se combinan trayectorias publicadas de distintos autores en un único artefacto de inferencia, con trazabilidad explícita de qué cinta proviene de qué fuente.
- Reproducibilidad de resultados: al ser un ONNX determinista y sin pesos neuronales, facilita la réplica exacta de los tiempos reportados (0,887 s de media, 5/5 finalizados) en Linux x86-64 con MuJoCo 3.10.0.
- Docencia y divulgación sobre evaluación en robótica simulada: ejemplo claro de política en bucle abierto y de sus límites frente a políticas con retroalimentación.
- Pruebas de integración de pipelines ONNX en entornos de simulación robótica: permite validar la carga del modelo, el mapeo de 61 observaciones a 14 acciones y la sincronización con el tick de 5 ms del evaluador.
- Análisis de robustez frente a cambios de semilla: al depender del reconocimiento de la pose inicial, sirve para estudiar qué ocurre cuando la semilla no coincide con ninguna de las cinco cintas almacenadas.
- Comparación de metodologías de búsqueda local: las semillas 2 y 4 incorporan búsqueda estocástica sobre la cinta; el artefacto permite analizar el impacto marginal de esa optimización (inferior a 1 ms en el tiempo de cruce).

## Benchmarks y rendimiento

| Métrica | roller-tape-v1 | rumezhak/microduck-roller-composite-v1 |
|---|---:|---:|
| Tiempo medio de cruce (s) | 0,887 | 0,885 |
| Semillas finalizadas | 5/5 | No disponible |
| Evaluador | arena.evaluate, x86-64 Linux, MuJoCo 3.10.0 | No disponible |

| Semilla | Tiempo (s) | Origen de la cinta |
|---|---:|---|
| 1 | 0,900 | dashi/microduck-roller-remix-r900 |
| 2 | 0,880 | rumezhak/microduck-roller-composite-v1 + búsqueda local (0,03 ms) |
| 3 | 0,880 | rumezhak/microduck-roller-composite-v1 |
| 4 | 0,895 | rumezhak/microduck-roller-composite-v1 + búsqueda local (0,05 ms) |
| 5 | 0,880 | rumezhak/microduck-roller-composite-v1 |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la información disponible, ya que el artefacto no es un modelo de lenguaje.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el repositorio declara 0,0 GB de tamaño y el artefacto es un ONNX sin pesos neuronales, por lo que la huella de memoria es mínima.
- GPU recomendadas: no se especifican; al no haber red neuronal, la inferencia puede ejecutarse en CPU.
- Compatibilidad con GPU de consumo: no aplica en el sentido habitual; cualquier equipo capaz de ejecutar ONNX Runtime y el simulador MuJoCo puede cargarlo.
- Opciones de despliegue: ONNX Runtime (formato nativo del artefacto) y el evaluador oficial de Microduck Arena (arena.evaluate) sobre MuJoCo 3.10.0 en Linux x86-64. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de artefacto.
- Latencia y throughput: no disponibles; el evaluador mide con un tick de 5 ms, pero no se publican cifras de latencia de inferencia del archivo ONNX.

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros | Contexto | Rendimiento (tiempo de cruce) | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| alinalabaz/microduck-roller-tape-v1 | Cintas de acciones en ONNX | No disponible (sin pesos) | No aplica (61 obs / 14 acciones) | 0,887 s de media, 5/5 | No disponible | Hugging Face |
| rumezhak/microduck-roller-composite-v1 | Política de Microduck | No disponible | No disponible | 0,885 s de media | No disponible | Hugging Face |
| dashi/microduck-roller-remix-r900 | Política de Microduck | No disponible | No disponible | 0,900 s (semilla 1, según la tabla del autor) | No disponible | Hugging Face |

No se dispone de datos suficientes para comparar con alternativas fuera del ecosistema Microduck.

## Limitaciones y advertencias

- Solo simulación: no es un controlador para un robot real, tal como advierte explícitamente la model card.
- No supera a la mejor entrada pública: 0,887 s frente a 0,885 s de composite v1.
- Política en bucle abierto: no hay retroalimentación ni red neuronal; cualquier desviación respecto a la trayectoria grabada no se corrige.
- Dependencia de la semilla: el reconocimiento se basa en los ángulos articulares de la pose inicial; fuera de las cinco semillas oficiales el comportamiento no está garantizado.
- Crédito compartido: las cintas provienen de otros autores y la model card lo explicita; conviene respetar la atribución en cualquier uso derivado.
- Licencia no disponible: no se puede confirmar si el uso comercial está permitido; conviene contactar con el autor antes de reutilizarlo.
- Idiomas no disponibles: el artefacto no procesa lenguaje, por lo que no aplica la evaluación multilingüe habitual.
- Riesgo de alucinación: no aplica en el sentido de los modelos de lenguaje, pero sí existe el riesgo de que el reconocimiento de semilla falle y se reproduzca una cinta incorrecta.
- Reproducibilidad ligada al entorno: los resultados se midieron con MuJoCo 3.10.0 y el runner versión 5 en x86-64 Linux; otras versiones pueden alterar los tiempos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/alinalabaz/microduck-roller-tape-v1
- Microduck Arena (Space): https://huggingface.co/spaces/pollen-robotics/microduck-arena
- Modelo base 1: https://huggingface.co/rumezhak/microduck-roller-composite-v1
- Modelo base 2: https://huggingface.co/dashi/microduck-roller-remix-r900
