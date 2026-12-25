# alinalabaz/microduck-sock-heist-tape-v7

## Resumen

`alinalabaz/microduck-sock-heist-tape-v7` es una politica de control para robótica simulada publicada en Hugging Face por el usuario alinalabaz, pensada exclusivamente como entrada para la competición Microduck Arena 6 m Sock Heist. No es una red neuronal ni un controlador para un robot real: es un único fichero ONNX que almacena cinco cintas de acciones en bucle abierto (una por cada semilla oficial de la competición) y las reproduce identificando la semilla a partir de los ángulos articulares de la pose inicial.

El modelo es una remezcla declarada de artefactos previos de DenRakEiw (`microduck-sockrates-v2-4648` y `microduck-sockrates-v1-4660`), que a su vez parten de políticas de rumezhak y de los autores citados en sus fichas. Cuatro de las cinco trayectorias se reproducen sin cambios; la quinta (semilla 2) incorpora una búsqueda local sobre valores de acción individuales que mejora el tiempo de finalización de 4.965 s a 4.959 s en el simulador exacto.

Su relevancia es acotada: sirve como ejemplo de política "simbólica" basada en repetición de trayectorias, sin inferencia neuronal, que logra 4.647 s de media en el evaluador oficial con 5/5 finalizaciones, una mejora de 1 ms respecto a la política base. No hay datos de licencia, idiomas, parámetros ni cuantizaciones porque el artefacto no es un modelo de lenguaje.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No neuronal: fichero ONNX con cinco cintas de acciones en bucle abierto y lógica de selección por semilla; 61 observaciones de entrada, 14 acciones de salida |
| Parametros totales | no disponible (no es un modelo con pesos neurales; repo de 0.0 GB) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica; reproducción de cinta de 273 pasos de control maximo (segun descripcion de la semilla 2) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponibles (no es un modelo de lenguaje) |
| Licencia | no disponible; el autor declara que no se declara ni concede licencia sobre las cintas upstream |
| Formato de pesos | ONNX (fichero unico) |

## Arquitectura y entrenamiento

El artefacto no contiene ninguna red neuronal. Se trata de un fichero ONNX con 61 entradas de observacion y 14 salidas de accion que implementa una politica determinista: reconoce la semilla oficial a partir de los ángulos articulares de la pose inicial y reproduce la cinta de acciones correspondiente, indexada por la acción emitida en el paso anterior. Las cinco cintas cubren los cinco seeds oficiales de la competición Microduck Arena 6 m Sock Heist.

El "entrenamiento" consiste en grabación y ajuste: las cintas se obtuvieron ejecutando políticas publicadas de DenRakEiw sobre un replicador x86-64 exacto del evaluador de la Arena y almacenando las acciones resultantes. Para la semilla 2 se aplicó una búsqueda local sobre valores de acción individuales del tramo final, partiendo de la cinta de `sockrates-v1-4660` y validando en el simulador exacto; 43 de los 273 pasos de control difieren de la cinta v1, todos en los últimos 46 pasos, y todo lo anterior al paso 227 es la cinta original sin cambios. La mejora exacta en semilla 2 es de 4,965 s a 4,959 s (4,964701 s en v1, 4,961407 s en v2 y 4,959231 s en esta versión).

## Capacidades

- Control robótico en simulación para la tarea 6 m Sock Heist de Microduck Arena, con 5/5 finalizaciones en los cinco seeds oficiales.
- Reproducción determinista de cintas de acción en bucle abierto, sin inferencia neuronal.
- Identificación de semilla por ángulos articulares de la pose inicial.
- Entrada de 61 observaciones y salida de 14 acciones por paso de control.
- No dispone de generación de texto, razonamiento, código, matemáticas, visión, tool calling, agentes ni capacidades multilingües.
- No dispone de modo de razonamiento ni etiquetas think.
- Solo funciona con los cinco seeds oficiales; cualquier otra condición no está evaluada.

## Casos de uso

- Evaluación comparativa en Microduck Arena: sirve como línea base reproducible que reproduce cintas de DenRakEiw y permite medir el efecto de una búsqueda local sobre el tramo final de la semilla 2.
- Estudio de políticas sin red neuronal: permite analizar hasta qué punto una cinta en bucle abierto con selección por pose inicial iguala a una política entrenada en este entorno concreto.
- Replicación de experimentos de búsqueda local: la metodología descrita (búsqueda sobre valores de acción individuales validada en el simulador exacto) puede reutilizarse para afinar otras cintas en tareas de control cortas.
- Investigación sobre ajuste fino de trayectorias: documenta el efecto de tocar solo los últimos 46 pasos de control de una cinta de 273 pasos.
- Auditoría de atribución de autoría: la ficha detalla explícitamente qué cintas pertenecen a qué autor y qué cambios se hicieron, lo que sirve como caso de estudio de trazabilidad en artefactos derivados.
- Formato de referencia ONNX para políticas de arena: sirve como plantilla de entrada (61 observaciones) y salida (14 acciones) para otros participantes que quieran empaquetar políticas en ONNX.
- No es adecuado para control de robots reales ni como controlador fuera del simulador.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| Evaluador oficial (`arena.evaluate`), x86-64 Linux | 4,647 s de media en los cinco seeds: 4,530 / 4,960 / 4,545 / 4,525 / 4,675 s |
| Finalizaciones | 5/5 |
| Comparativa con `DenRakEiw/microduck-sockrates-v2-4648` | 4,648 s de media (diferencia de 1 ms) |
| Semilla 2 en `sockrates-v1-4660` | 4,964701 s |
| Semilla 2 en `sockrates-v2-4648` | 4,961407 s |
| Semilla 2 en esta versión | 4,959231 s |
| Evaluación fuera de muestra | No realizada; solo se reproducen los cinco seeds oficiales |

No hay otros benchmarks (MMLU, HumanEval, GSM8K u otros) porque el artefacto no es un modelo de lenguaje. Otras tablas de referencia: los autores de las cintas upstream reportan ganancias de 14 ms en el seed 1 y 44 ms en el seed 5 en `sockrates-v2-4648` respecto a versiones previas, no atribuibles a esta remezcla.

## Requisitos de hardware

- Inferencia: no requiere GPU. Es un fichero ONNX sin red neuronal; la carga y ejecución de la lógica de selección por semilla y reproducción de la cinta consumen memoria mínima. El repositorio ocupa 0.0 GB según la interfaz de Hugging Face.
- GPU recomendadas: no aplica.
- GPU de consumo (RTX 4090, etc.): cabe con enorme margen, pero no se aprovecha aceleración por hardware.
- Despliegue: runtime ONNX (ONNX Runtime o similar) en CPU x86-64. No aplican vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles. La evaluación oficial se ejecuta en réplica exacta del evaluador de la Arena en Linux x86-64; los tiempos reportados son de finalización de tarea, no de inferencia.
- El simulador y el evaluador oficiales determinan los requisitos reales del entorno de competición.

## Comparativa con modelos similares

| Modelo | Tipo | Tiempo medio (5 seeds) | Finalizaciones | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `alinalabaz/microduck-sock-heist-tape-v7` | Cinta ONNX en bucle abierto, 61 obs / 14 acciones | 4,647 s (semilla 2: 4,959 s) | 5/5 | No disponible (sin licencia declarada) | Hugging Face, repo de 0.0 GB |
| `DenRakEiw/microduck-sockrates-v2-4648` | Política de referencia upstream de las cintas 1, 3, 4 y 5 | 4,648 s (semilla 2: 4,961 s) | 5/5 | No disponible | Hugging Face |
| `DenRakEiw/microduck-sockrates-v1-4660` | Política de referencia upstream de la cinta 2 | Semilla 2: 4,965 s | No disponible | No disponible | Hugging Face |
| `rumezhak/microduck-sock-heist-composite-v19` / `v18` | Políticas compuestas previas usadas como origen en la cadena | No disponible | No disponible | No disponible | Hugging Face |

## Limitaciones y advertencias

- Solo simulación: el autor indica explícitamente que no es un controlador para un robot real.
- Únicamente válida para los cinco seeds oficiales de Microduck Arena 6 m Sock Heist; no hay evaluación fuera de muestra y cualquier otra condición no está cubierta.
- Sin red neuronal: no generaliza a perturbaciones, semillas nuevas ni cambios de entorno; el comportamiento depende por completo de las cintas grabadas.
- Mejora marginal: 1 ms de media frente a `sockrates-v2-4648`; la mayor parte del rendimiento procede de las cintas de DenRakEiw y de rumezhak.
- Riesgo de alucinación: no aplica (no es un modelo generativo).
- Idiomas: no aplica.
- Licencia: no declarada. El autor indica que las cintas upstream no tienen licencia declarada y que no se asume ni concede ninguna; el uso comercial no está autorizado de forma explícita.
- Restricción de atribución: el autor pide que, si algún autor original se opone al uso, se abra una discusión en el repositorio.
- Repositorio recién creado (25 de diciembre de 2026), con 0 descargas y 0 likes, sin documentación externa ni validación independiente.
- El simulador de la Arena puede cambiar; los tiempos están medidos en un replicador x86-64 concreto y podrían no coincidir en otras versiones.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/alinalabaz/microduck-sock-heist-tape-v7
- Microduck Arena (Space): https://huggingface.co/spaces/pollen-robotics/microduck-arena
- Modelo base 1: https://huggingface.co/DenRakEiw/microduck-sockrates-v2-4648
- Modelo base 2: https://huggingface.co/DenRakEiw/microduck-sockrates-v1-4660
- Política upstream citada: https://huggingface.co/rumezhak/microduck-sock-heist-composite-v19
- Política upstream citada: https://huggingface.co/rumezhak/microduck-sock-heist-composite-v18
- No se han encontrado papers, blogs ni demos adicionales en la información disponible.
