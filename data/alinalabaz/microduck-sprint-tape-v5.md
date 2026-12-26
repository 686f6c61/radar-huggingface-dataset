# alinalabaz/microduck-sprint-tape-v5

## Resumen

`alinalabaz/microduck-sprint-tape-v5` es una política de control para la prueba de 2 m Sprint de la Microduck Arena de Pollen Robotics, publicada como un único archivo ONNX. No contiene ninguna red neuronal: implementa cinco cintas de acciones en lazo abierto, una por cada semilla oficial, y reconoce la semilla a partir de los ángulos articulares de la pose inicial para reproducir la cinta correspondiente.

Es un remix de trayectorias ya publicadas: cuatro de las cinco cintas provienen sin cambios de `dafrost22/microduck-rosscomp-shuffle-v1` y la semilla 2 se ha modificado localmente para terminar en 0.789696 s frente a los 0.790753 s de la fuente. Según el autor, el resultado medio medido con el evaluador oficial es de 0.788 s con 5/5 finalizaciones.

Su relevancia es acotada: sirve como referencia para el banco de pruebas de la arena y como ejemplo de política tabular en lugar de neuronal. No es un controlador para un robot real, la evaluación es estrictamente en simulación y solo se replayed las cinco semillas oficiales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Tabla de búsqueda en lazo abierto (no neuronal), empaquetada en ONNX |
| Parametros totales | 0 (sin pesos neurales) |
| Parametros activos | No aplica |
| Longitud de contexto | No aplica; 61 observaciones de entrada y 14 acciones de salida |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible |
| Licencia | No disponible (el autor declara que no se otorga ni se afirma licencia sobre las cintas de origen) |
| Formato de pesos | ONNX |

## Arquitectura y entrenamiento

La política recibe 61 observaciones (pose inicial y estado del control) y devuelve 14 acciones. Internamente mantiene cinco cintas de acciones, una por semilla oficial, identifica la semilla a partir de los ángulos articulares de la pose de inicio y reproduce la cinta asociada usando como clave la acción emitida en el paso anterior. No hay red neuronal ni aprendizaje por refuerzo en tiempo de inferencia.

No hay datos de entrenamiento en el sentido habitual: las cintas se obtuvieron ejecutando políticas publicadas en una réplica exacta del evaluador de la Arena sobre x86-64 Linux y almacenando las acciones generadas. La modificación de la semilla 2 (de 0.790753 s a 0.789696 s, con 43 de los 65 pasos de control distintos respecto a la cinta fuente, el primero en el paso 18) se encontró mediante búsqueda local sobre el tiempo de finalización y un tracker que reajusta la ejecución a su propio movimiento, siempre sobre la misma réplica del evaluador.

## Capacidades

- Reproducción de cintas de acción en lazo abierto para las cinco semillas oficiales del 2 m Sprint.
- Identificación de semilla a partir de la pose inicial (ángulos articulares).
- Salida de 14 acciones por paso de control, con 61 entradas.
- Ejecución en ONNX, apta para inferencia CPU.
- Sin capacidades de generación de texto, código, visión, audio, tool calling ni agentes.
- Alcance estrictamente limitado al entorno simulado de la Microduck Arena.

## Casos de uso

- Evaluación en la Microduck Arena: sirve como entrada de referencia en el 2 m Sprint y permite comparar tiempos medios entre políticas.
- Benchmark de réplicas de evaluador: al ser determinista y sin red neuronal, permite validar que una réplica del evaluador reproduce exactamente los tiempos publicados.
- Línea base para métodos de búsqueda: la modificación de la semilla 2 documenta cómo una búsqueda local sobre valores de acción individuales mejora el tiempo de finalización.
- Estudio de políticas tabulares frente a redes neuronales: útil para analizar cuándo una tabla de acciones supera a un controlador aprendido en tareas deterministas.
- Docencia en robótica simulada: ejemplo sencillo de pipeline observación-acción con entrada de 61 valores y salida de 14, sin dependencias de aprendizaje profundo.
- Pruebas de integración de la librería `microduck`: el archivo ONNX sirve para validar carga, formatos de observación y emisión de acciones en el entorno de la Arena.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| Evaluador oficial (`arena.evaluate`, x86-64 Linux), media | 0.788 s |
| Tiempos por semilla | 0.79 / 0.79 / 0.785 / 0.79 / 0.785 s |
| Finalizaciones | 5/5 |
| Comparación con `dafrost22/microduck-rosscomp-shuffle-v1` | 0.788 s frente a 0.789 s |
| Semilla 2, fuente frente a versión actual | 0.790753 s frente a 0.789696 s |

No se han publicado resultados de benchmarks en la informacion disponible más allá de los tiempos anteriores.

## Requisitos de hardware

- VRAM estimada: no disponible; el modelo es un archivo ONNX sin pesos neurales y cabe en memoria RAM convencional.
- GPU recomendadas: innecesaria; la inferencia puede ejecutarse en CPU.
- Cabe en cualquier GPU de consumo y también en CPU.
- Opciones de despliegue: ONNX Runtime; el resto de opciones (vLLM, llama.cpp, Ollama, TGI) no aplican.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `alinalabaz/microduck-sprint-tape-v5` | 0 | No aplica | 0.788 s medios, 5/5 finalizaciones | No disponible | ONNX en Hugging Face |
| `dafrost22/microduck-rosscomp-shuffle-v1` | No disponible | No aplica | 0.789 s medios | No disponible | Hugging Face |
| Otras entradas de la Microduck Arena 2 m Sprint | No disponible | No aplica | No disponible | No disponible | Espacio `pollen-robotics/microduck-arena` |

## Limitaciones y advertencias

- Solo simulación: el autor declara explícitamente que no es un controlador para un robot real.
- Política en lazo abierto: no reacciona a desviaciones del estado durante la ejecución, solo reproduce cintas.
- Evaluación in-sample: únicamente se replayed las cinco semillas oficiales; cualquier otra condición no está evaluada.
- Dependencia fuerte de la réplica del evaluador: los tiempos se midieron en x86-64 Linux con `arena.evaluate`; otros entornos pueden divergir.
- Origen de las cintas: cuatro de los cinco replayed provienen de políticas de otros autores y pueden ser a su vez remixes; el autor no declara licencia sobre esos datos.
- Sin licencia declarada: no está claro el uso comercial permitido.
- Riesgo de sobreajuste al banco de pruebas: al construirse con búsqueda local sobre el propio evaluador, los tiempos pueden no generalizar a variaciones del entorno.
- Construcción asistida por IA en una ejecución no supervisada, según indica el propio autor.

## Enlaces

- Hugging Face: https://huggingface.co/alinalabaz/microduck-sprint-tape-v5
- Modelo base: https://huggingface.co/dafrost22/microduck-rosscomp-shuffle-v1
- Microduck Arena: https://huggingface.co/spaces/pollen-robotics/microduck-arena
