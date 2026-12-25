# alinalabaz/microduck-sock-heist-tape-v11

## Resumen

`microduck-sock-heist-tape-v11` es una entrada para la competición Microduck Arena (prueba Sock Heist de 6 m), desarrollada por el usuario alinalabaz. No es un modelo neuronal: es un único archivo ONNX que contiene cinco "cintas" de acciones en bucle abierto, una por cada semilla oficial del entorno. La política identifica la semilla a partir de los ángulos articulares de la pose inicial y reproduce la cinta correspondiente, sincronizada con la acción emitida en el paso anterior.

El archivo recibe 61 observaciones y emite 14 acciones. Cuatro de las cinco cintas proceden sin cambios de políticas publicadas por otros autores (`rumezhak/microduck-sock-heist-composite-v20` y `DenRakEiw/microduck-sockrates-v5-4635`), y la quinta (semilla 2) ha sido modificada mediante búsqueda local sobre un replicador exacto del evaluador de la Arena. El resultado medido es un tiempo medio de 4.618 s con 5/5 semillas completadas.

Es relevante como caso extremo de "modelo" de competición: demuestra que en un entorno determinista y de semillas fijas, una tabla de acciones pregrabada puede igualar o superar a políticas entrenadas, y plantea preguntas sobre la validez de las métricas y sobre la atribución de autoría en remixes de este tipo. El modelo es exclusivamente de simulación y no sirve como controlador de un robot real.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Tabla de acciones en bucle abierto empaquetada en ONNX con selector de semilla; sin red neuronal |
| Parametros totales | no disponible (no hay pesos neuronales; cinco cintas de acciones) |
| Parametros activos | no aplica |
| Longitud de contexto | no aplica (entrada de 61 observaciones por paso) |
| Tipos de cuantizacion | no disponible (formato ONNX, sin cuantización declarada) |
| Idiomas soportados | no disponibles (dominio robótico, sin texto) |
| Licencia | no disponible |
| Formato de pesos | ONNX (un único archivo) |

Datos adicionales del repositorio: pipeline `robotics`, librería `microduck`, tamaño de repositorio 0.0 GB, 0 descargas y 0 likes en el momento de redactar la ficha. La relación con los modelos base es `merge`, según las etiquetas.

## Arquitectura y entrenamiento

No existe arquitectura de red neuronal. El archivo ONNX implementa una lógica determinista: a partir de la pose inicial (ángulos articulares) detecta a cuál de las cinco semillas oficiales corresponde la ejecución, y a continuación indexa la cinta de acciones asociada utilizando como clave la acción enviada en el paso anterior. Cada cinta son 272 pasos de control; las 61 entradas de observación y las 14 salidas de acción corresponden al espacio de observación y acción de la prueba Sock Heist.

No hay entrenamiento en el sentido habitual ni datos de entrenamiento, RLHF o DPO. Las cintas se obtuvieron ejecutando políticas publicadas sobre una réplica exacta x86-64 del evaluador de la Arena y almacenando las acciones. La única aportación nueva es la semilla 2: partiendo de la cinta de `rumezhak/microduck-sock-heist-composite-v20` (4.935437 s), se aplicó búsqueda local sobre un replicador del evaluador, combinando un tracker que reajusta la trayectoria y, opcionalmente, un punto de inicio desplazado unos milímetros dentro del círculo permitido, más búsqueda local sobre valores individuales de acción para minimizar el tiempo de finalización. El resultado baja a 4.934836 s, con 35 de los 272 pasos de control distintos del original (el primero en el paso 236), una mejora de 5 ms o más frente a cualquier cinta publicada.

## Capacidades

- Reconocimiento de la semilla oficial a partir de la pose inicial (ángulos articulares).
- Reproducción de cinco trayectorias de acciones en bucle abierto, una por semilla oficial (1 a 5).
- Sincronización de la reproducción con la acción emitida en el paso anterior.
- Tiempos de ejecución de 4.495 a 4.935 s por semilla (media 4.618 s, 5/5 completadas).
- No dispone de capacidad de generación de texto, razonamiento, código, matemáticas, visión, audio ni multilingüismo.
- No soporta tool calling, function calling, agentes ni razonamiento en varios pasos.
- No generaliza: no es evaluado fuera de las cinco semillas oficiales.

## Casos de uso

- Participación en la Microduck Arena (Sock Heist): la entrada obtiene 4.618 s de media frente a los 4.619 s de `sock-heist-composite-v20` cuando se construyó, por lo que es adecuada como competidor directo en la tabla de clasificación.
- Línea base de comparación para políticas entrenadas: al ser una tabla determinista, sirve para medir cuánto margen queda por encima de un reproductor de cintas antes de atribuir mejoras a un modelo aprendido.
- Auditoría de evaluadores y réplicas: la entry describe una réplica exacta x86-64 del evaluador; puede usarse para validar que un replicador reproduce los tiempos oficiales.
- Estudio de ataques a métricas: permite analizar cómo un ajuste de 35 acciones y un desplazamiento de pocos milímetros del punto de inicio alteran la puntuación, útil en trabajos sobre robustez de benchmarks de robótica.
- Pruebas de integración de formato ONNX en la librería `microduck`: un archivo con entrada de 61 observaciones y salida de 14 acciones sirve como caso mínimo para verificar carga y ejecución del runtime.
- Análisis de procedencia y licencias en remixes: el repositorio documenta origen paso a paso de cada cinta, lo que lo convierte en un ejemplo de trazabilidad para discusión de atribución y licencias.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de modelos de lenguaje (MMLU, HumanEval, GSM8K) en la información disponible. Sí consta la evaluación oficial (`arena.evaluate`, x86-64 Linux):

| Metrica | Valor |
|---|---|
| Tiempo medio | 4.618 s |
| Tiempo semilla 1 | 4.500 s |
| Tiempo semilla 2 | 4.935 s (4.934836 s en la cinta) |
| Tiempo semilla 3 | 4.505 s |
| Tiempo semilla 4 | 4.495 s |
| Tiempo semilla 5 | 4.655 s |
| Semillas completadas | 5/5 |
| Referencia `rumezhak/microduck-sock-heist-composite-v20` | 4.619 s |
| Pasos de control por semilla | 272 |
| Pasos modificados en semilla 2 | 35 (primero en el paso 236) |
| Observaciones de entrada | 61 |
| Acciones de salida | 14 |

La medición es en muestra: solo se reproducen las cinco semillas oficiales, y cualquier otro escenario no ha sido evaluado.

## Requisitos de hardware

- VRAM: no aplica; el archivo ONNX contiene cinco tablas de 272 acciones, sin pesos de red neuronal. El tamaño del repositorio es 0.0 GB.
- GPU: no se requiere GPU; puede ejecutarse en CPU. No se especifican modelos recomendados.
- Cabe en cualquier equipo: la carga es inferior a cualquier modelo neuronal; el coste dominante es el simulador de la Arena, no la política.
- Opciones de despliegue: el autor solo cita la librería `microduck` y el formato ONNX; soporte en vLLM, llama.cpp, Ollama o TGI no aplica.
- Latencia y throughput: no disponibles; no se publican mediciones del propio ONNX, solo los tiempos de finalización de la tarea en el evaluador.

## Comparativa con modelos similares

| Modelo | Tipo | Tiempo medio (evaluador oficial) | Semillas | Contexto/entrada | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| `alinalabaz/microduck-sock-heist-tape-v11` | Tabla de acciones ONNX | 4.618 s | 5/5 | 61 obs., 14 acciones | no disponible | Hugging Face (0 descargas) |
| `rumezhak/microduck-sock-heist-composite-v20` | Política de la Arena (entrada) | 4.619 s | no disponible | no disponible | no disponible | Hugging Face |
| `DenRakEiw/microduck-sockrates-v5-4635` | Política de la Arena (entrada) | no disponible | no disponible | no disponible | no disponible | Hugging Face |

Los dos modelos base son la referencia natural de comparación, ya que las cintas de la entry provienen de ellos. La diferencia entre las tres entradas es de aproximadamente 1 ms en la métrica citada, muy por debajo de la variabilidad esperable si solo se cambian 35 acciones de 272.

## Limitaciones y advertencias

- Solo para simulación: el autor indica explícitamente que no es un controlador para un robot real.
- Sin red neuronal: la política no aprende ni generaliza; se limita a clasificar la semilla inicial y reproducir una tabla.
- Evaluación en muestra: solo se cubren las cinco semillas oficiales; no hay resultados en semillas nuevas ni perturbadas.
- Dependencia crítica del reconocimiento de pose inicial: si el emparejamiento de semilla falla, la cinta reproducida no será la correcta.
- Procedencia de datos y licencia: no se declara licencia para las cintas originales ni se afirma ni concede ninguna; el autor pide que cualquier autor afectado abra una discusión en el repositorio. Esta ausencia de licencia es un riesgo directo para cualquier uso comercial o redistribución.
- Metodología: el autor afirma que la entry fue construida y medida por un asistente de IA en una ejecución sin supervisión, lo que conviene tener en cuenta al auditar los resultados.
- Sesgos: no aplican los sesgos típicos de modelos de lenguaje, pero sí un sesgo de sobreajuste al evaluador y a las semillas fijas del benchmark.
- Riesgo de alucinación: no aplica; la política es determinista.
- Idiomas y contexto: no aplica ninguno de los dos conceptos en sentido LLM.
- Sin métricas de latencia ni de consumo de recursos del propio archivo ONNX.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/alinalabaz/microduck-sock-heist-tape-v11
- Modelo base 1: https://huggingface.co/rumezhak/microduck-sock-heist-composite-v20 (commit citado `876922b8db304ccf319caf6e1451fc834506d46e`)
- Modelo base 2: https://huggingface.co/DenRakEiw/microduck-sockrates-v5-4635 (commit citado `044f369a8b9ecabffe7cd1285b0e320d5a409a0d`)
- Microduck Arena: https://huggingface.co/spaces/pollen-robotics/microduck-arena
