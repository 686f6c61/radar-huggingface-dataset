# alinalabaz/microduck-hill-tape-v1

## Resumen

hill-tape-v1 es un artefacto ONNX publicado por el usuario alinalabaz como entrada para la Microduck Arena, una competición de simulación de robótica basada en MuJoCo y centrada en el reto de escalada de colinas de 1,5 m. A pesar de las etiquetas de Hugging Face (`microduck`, `microduck-policy`, `robotics`), el propio autor aclara que no contiene ninguna red neuronal: es un reproductor de cinco cintas de acciones en bucle abierto, una por cada semilla oficial del evaluador.

El modelo no resuelve un problema de aprendizaje sino de ingeniería de competición: reconoce la semilla a partir de los ángulos articulares de la pose inicial y reproduce la trayectoria pregrabada correspondiente, indexando la siguiente acción según la acción emitida en el paso anterior. Las cintas proceden de políticas publicadas por otros participantes (`a1rb4Ck/microduck-hill-1m5` y `jrubiosainz/microduck-hill-climb-1m5-hv3x-678af340`), por lo que se trata de un remix declarado.

Su relevancia es acotada y deliberadamente explícita: sirve como referencia reproducible de las mejores trayectorias públicas para el evaluador de la Arena (runner versión 5) y como ejemplo de política de imitación por tabla de consulta, no como controlador de un robot real ni como modelo de propósito general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Tabla de consulta determinista sobre ONNX; sin red neuronal (reproductor de cintas de acciones en bucle abierto) |
| Parametros totales | no disponible (sin pesos neuronales; el artefacto es una tabla de acciones) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica; entrada de 61 observaciones, salida de 14 acciones por paso |
| Tipos de cuantizacion | no disponible (formato ONNX; no se documentan variantes) |
| Idiomas soportados | no disponible (no procesa lenguaje) |
| Licencia | no disponible |
| Formato de pesos | ONNX (un único fichero) |

## Arquitectura y entrenamiento

No hay entrenamiento en el sentido habitual. El artefacto implementa una política de imitación por memorización: cinco cintas de acciones en bucle abierto, una por semilla oficial (1 a 5). En tiempo de inferencia, la política identifica la semilla a partir de los ángulos articulares de la pose inicial y, a partir de ahí, emite la acción correspondiente de la cinta seleccionada, usando como clave la acción entregada en el paso anterior. La entrada es un vector de 61 observaciones y la salida un vector de 14 acciones.

Las cintas se grabaron a partir de políticas ajenas publicadas: la semilla 1 proviene de `a1rb4Ck/microduck-hill-1m5` y las semillas 2 a 5 de `jrubiosainz/microduck-hill-climb-1m5-hv3x-678af340`. El autor menciona una búsqueda local estocástica sobre la cinta ejecutada en una réplica exacta x86-64 del evaluador de la Arena (runner versión 5); según su propia declaración, esa búsqueda movió el tiempo de cruce muy por debajo de un milisegundo y no alteró el tick de 5 ms con el que la Arena mide, por lo que atribuye el mérito de cada semilla a la fuente original.

## Capacidades

- Reproducción de trayectorias pregrabadas para las cinco semillas oficiales del reto Hill Climb de 1,5 m de Microduck Arena.
- Identificación de semilla mediante los ángulos articulares de la pose inicial.
- Emisión de acciones de 14 dimensiones a partir de 61 observaciones, con indexación secuencial por la acción previa.
- Ejecución en formato ONNX, apta para el evaluador de la Arena.
- No incluye generación de texto, razonamiento, código, matemáticas, visión, audio ni capacidades multilingües.
- No soporta tool calling, function calling ni razonamiento multi-paso más allá de la consulta secuencial de la tabla.
- No generaliza a poses iniciales, semillas o variantes del entorno distintas de las previstas.

## Casos de uso

- Referencia de competición en Microduck Arena: sirve para reproducir los tiempos de cruce publicados por las mejores entradas del reto Hill Climb y verificar el comportamiento del evaluador con una política determinista.
- Validación del evaluador (runner versión 5): al ser una tabla fija, permite comprobar la reproducibilidad del pipeline de evaluación y del tick de 5 ms sin la variabilidad de una política neuronal.
- Línea base para comparativas: cualquier política nueva puede medirse contra este artefacto para saber si supera las trayectorias públicas existentes.
- Estudio de imitación por memorización: útil en docencia o investigación para ilustrar los límites de una política de bucle abierto frente a una política reactiva o aprendida.
- Depuración de integraciones ONNX en robótica simulada: un artefacto pequeño y determinista facilita probar el cargador de modelos, el mapeo de observaciones y la interfaz de acciones del entorno.
- Análisis de atribución de mérito en remixes: la tabla de procedencia por semilla documenta qué autor aportó cada cinta, lo que resulta útil para estudiar prácticas de reutilización en competiciones abiertas.

## Benchmarks y rendimiento

| Metrica | hill-tape-v1 | jrubiosainz/microduck-hill-climb-1m5-hv3x-678af340 |
|---|---:|---:|
| Tiempo medio de cruce (evaluador oficial, x86-64 Linux, MuJoCo 3.10.0) | 0,739 s | 0,737 s |
| Semillas completadas | 5/5 | no disponible |

| Semilla | Tiempo (s) | Origen de la cinta |
|---|---:|---|
| 1 | 0,740 | `a1rb4Ck/microduck-hill-1m5` |
| 2 | 0,740 | `jrubiosainz/microduck-hill-climb-1m5-hv3x-678af340` |
| 3 | 0,740 | `jrubiosainz/microduck-hill-climb-1m5-hv3x-678af340` |
| 4 | 0,735 | `jrubiosainz/microduck-hill-climb-1m5-hv3x-678af340` |
| 5 | 0,740 | `jrubiosainz/microduck-hill-climb-1m5-hv3x-678af340` |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la información disponible, y no serían aplicables a este artefacto.

## Requisitos de hardware

- VRAM estimada: no disponible; el repositorio ocupa 0,0 GB y el artefacto es un único fichero ONNX con una tabla de acciones, por lo que la huella de memoria es mínima.
- GPU recomendadas: no se especifican; la inferencia puede ejecutarse en CPU x86-64, que es el entorno en el que el autor midió el rendimiento (Linux, MuJoCo 3.10.0).
- GPU de consumo: no aplica; no se requiere aceleración gráfica para ejecutar la tabla.
- Opciones de despliegue: ONNX Runtime dentro del evaluador de la Arena (`arena.evaluate`) y de la librería `microduck`; no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI, que no son pertinentes para este artefacto.
- Latencia y throughput: el autor reporta que la política no altera el tick de 5 ms con el que la Arena mide; no se publican cifras de latencia por paso ni de throughput.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Tiempo de cruce (media) | Licencia | Disponibilidad |
|---|---|---|---:|---:|---|---|
| alinalabaz/microduck-hill-tape-v1 | Tabla de acciones ONNX (bucle abierto) | no disponible (sin red neuronal) | no aplica (61 obs. / 14 acciones) | 0,739 s | no disponible | Hugging Face |
| jrubiosainz/microduck-hill-climb-1m5-hv3x-678af340 | Política Microduck (modelo base del remix) | no disponible | no disponible | 0,737 s | no disponible | Hugging Face |
| a1rb4Ck/microduck-hill-1m5 | Política Microduck (modelo base del remix) | no disponible | no disponible | no disponible | no disponible | Hugging Face |

No se dispone de datos de parámetros, contexto ni licencia de las alternativas en la información proporcionada.

## Limitaciones y advertencias

- Solo para simulación: el autor indica explícitamente que no es un controlador para un robot real.
- No supera a la mejor entrada pública: el propio autor declara que el remix no es más rápido que la mejor política publicada (0,739 s frente a 0,737 s de hv3x).
- Cero generalización: depende de reconocer la semilla por la pose inicial y de reproducir una cinta fija; cualquier variación de pose, semilla o dinámica del entorno invalida la política.
- Bucle abierto: no hay retroalimentación sensorial más allá de la consulta secuencial por la acción previa, por lo que no corrige desviaciones.
- Riesgo de sobreajuste al evaluador: la búsqueda local se realizó sobre una réplica exacta del evaluador (runner versión 5); cambios de versión pueden alterar el comportamiento.
- Atribución: el mérito de las trayectorias corresponde a los autores originales; el propio autor lo reconoce y documenta la procedencia por semilla.
- Licencia no disponible: no se especifican condiciones de uso comercial ni de redistribución, lo que supone un riesgo para cualquier uso fuera de la Arena.
- Idiomas no disponibles: el artefacto no procesa lenguaje, por lo que las etiquetas de idioma de la ficha no son significativas.
- Sesgos y alucinación: no aplican en el sentido de un modelo de lenguaje, pero sí existe el riesgo de que la política falle silenciosamente si la pose inicial no coincide exactamente con la esperada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/alinalabaz/microduck-hill-tape-v1
- Modelo base 1: https://huggingface.co/a1rb4Ck/microduck-hill-1m5
- Modelo base 2: https://huggingface.co/jrubiosainz/microduck-hill-climb-1m5-hv3x-678af340
- Microduck Arena (Space): https://huggingface.co/spaces/pollen-robotics/microduck-arena
