# alinalabaz/microduck-sock-heist-tape-v16

## Resumen

`sock-heist-tape-v16` es una entrada para la Microduck Arena de Pollen Robotics, una competición de simulación de robótica en la que los participantes publican políticas que controlan un robot en la tarea "6 m Sock Heist". El modelo lo publica el usuario alinalabaz como un fine-tune declarado de `DenRakEiw/microduck-sockrates-v14-4591`, aunque en realidad no contiene ninguna red neuronal: es un único archivo ONNX que almacena cinco cintas de acciones en bucle abierto, una por cada semilla oficial de la arena.

El artefacto recibe 61 observaciones y emite 14 acciones. La política identifica la semilla a partir de los ángulos articulares de la pose inicial y reproduce la cinta correspondiente, encadenando cada acción con la que dio en el paso anterior. Cuatro de las cinco cintas son grabaciones sin cambios de la política base `sockrates-v14-4591`; la cinta de la semilla 3 se ha reconstruido de forma parcialmente original, adelantando el cierre de la tarea de 4,484 s a 4,470 s.

Su relevancia es metodológica más que técnica: documenta con detalle cómo un asistente de IA construyó un remix completo (grabación de trayectorias, búsqueda aleatoria de poses de parada y empalme de tramos) sin intervención humana, midiendo sobre una réplica exacta del evaluador de la arena. El resultado medido es 4,588 s de media con 5/5 finalizadas, frente a los 4,591 s de la entrada de referencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Ninguna red neuronal; archivo ONNX con tabla de 5 cintas de acciones en bucle abierto y reconocimiento de semilla por ángulos articulares |
| Parametros totales | No disponible (el repo ocupa 0.0 GB y no se declaran pesos con parámetros) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible; la observación tiene 61 entradas y la acción 14 salidas |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponibles (no es un modelo de lenguaje) |
| Licencia | No disponible (el autor no declara licencia; tampoco declara ni concede licencia sobre las cintas de origen) |
| Formato de pesos | ONNX |
| Pipeline declarado | robotics |
| Libreria | microduck |
| Modelo base | DenRakEiw/microduck-sockrates-v14-4591 (relación: finetune) |
| Semillas cubiertas | 5 (semillas oficiales 1-5) |
| Latencia por paso | Orden de 5 ms según la propia model card (citas de "5 ms timing step") |

## Arquitectura y entrenamiento

No hay arquitectura de aprendizaje profundo. El archivo ONNX implementa un controlador discreto que, en cada paso, compara los ángulos articulares de la pose inicial con el patrón de cada semilla conocida, selecciona la cinta correspondiente y devuelve la siguiente acción indexada por la acción emitida en el paso anterior. Es, por tanto, una máquina de estados determinista sobre trayectorias precomputadas, con 251 pasos de control en la semilla 3 según la documentación del autor.

El "entrenamiento" se reduce a la grabación de trayectorias: se ejecutó la política publicada por DenRakEiw (`sockrates-v14-4591@ff67b097472c5b7ae238338107048e465554269d`) sobre cada semilla en una réplica x86-64 exacta del evaluador de la Arena y se almacenaron las acciones producidas. Cuatro de las cinco cintas se conservan tal cual. La semilla 3 se reconstruyó: los 49 primeros pasos siguen la moción de la ejecución de la semilla 2 de la misma entrada de origen (el arranque de agacharse y lanzarse), ajustados por un tracker; la parada ante el semáforo se encontró mediante búsqueda aleatoria que coincide paso a paso con la pose de espera original; el segundo tramo se reajusta desde una posición de parada 7,5 cm más adelante y el final se empalma de vuelta.

## Capacidades

- Control de un robot simulado en la tarea "6 m Sock Heist" de la Microduck Arena, exclusivamente para las cinco semillas oficiales.
- Reconocimiento de semilla a partir de la pose inicial (ángulos articulares), sin detección de estado en tiempo real fuera de esa comprobación.
- Reproducción determinista de cinco trayectorias en bucle abierto (14 accciones de salida por paso, 61 observaciones de entrada).
- No incluye razonamiento, generación de texto, código, matemáticas, visión, tool calling ni soporte de agentes.
- No es adaptable ni reentrenable con los datos publicados: no dispone de cabezales de política condicionados por observaciones más allá de la identificación de semilla.
- Funciona cualquier otro caso fuera de las cinco semillas oficiales queda fuera de la evaluación, según la propia model card ("in-sample: only the five official seeds are replayed").

## Casos de uso

- Evaluación comparativa en la Microduck Arena: sirve como entrada de referencia para medir tiempos de finalización de la tarea Sock Heist (4,588 s de media, 5/5 completadas) frente a otras políticas del leaderboard.
- Reproducción de resultados: permite replicar de forma determinista los tiempos de `sockrates-v14-4591` en las semillas 1, 2, 4 y 5 sin necesidad de cargar pesos de una red neuronal, útil para depurar el evaluador de la arena.
- Estudio de metodologías de remix automático: la model card describe completo el flujo de grabación, búsqueda aleatoria de poses de parada y empalme de tramos, y puede usarse como caso de estudio para validar pipelines de generación automática de políticas.
- Prueba de integración de la librería `microduck`: un entorno de inferencia ONNX mínimo (sin dependencias de marcos de deep learning) para verificar que el runtime del evaluador funciona correctamente en réplicas x86-64.
- Documentación de atribución y trazabilidad: el repositorio ejemplifica cómo registrar qué parte de una trayectoria procede de otro autor, con identificadores y hashes, algo útil en competiciones con remixes encadenados.
- Depuración de latencias de control: al ejecutar en bucle abierto con pasos de 5 ms, permite comprobar el comportamiento del bucle de simulación y la sincronización de las acciones sin la variabilidad de una red neuronal.

## Benchmarks y rendimiento

| Metrica | Valor | Referencia |
|---|---|---|
| Media (5 semillas oficiales) | 4.588 s | 4.591 s para `DenRakEiw/microduck-sockrates-v14-4591` |
| Semilla 1 | 4.455 s | cinta sin cambios de `sockrates-v14-4591` |
| Semilla 2 | 4.905 s | cinta sin cambios de `sockrates-v14-4591` |
| Semilla 3 | 4.470 s | 4.484 s en la entrada de origen; reconstruida aquí |
| Semilla 4 | 4.490 s | cinta sin cambios de `sockrates-v14-4591` |
| Semilla 5 | 4.620 s | cinta sin cambios de `sockrates-v14-4591` |
| Tasa de finalización | 5/5 | medido con `arena.evaluate` en x86-64 Linux |

No se han publicado resultados de benchmarks de MMLU, HumanEval, GSM8K ni similares, por ser un artefacto de robótica simulación-only. No hay datos de rendimiento fuera de las cinco semillas oficiales.

## Requisitos de hardware

- VRAM estimada: no disponible; el archivo ONNX ocupa 0.0 GB según el índice del repositorio, de modo que el consumo de memoria es despreciable incluso en CPU.
- GPU recomendadas: no aplica; al no contener red neuronal, no requiere GPU. El evaluador de la Arena original puede ejecutarse en una réplica x86-64 Linux, según la medición del autor.
- GPU de consumo: cabe en cualquier equipo, incluida CPU sin aceleración, dado el tamaño nulo del artefacto.
- Opciones de despliegue: runtime ONNX con la librería `microduck` (pipeline `robotics`); no aplican vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: la model card menciona pasos de control de 5 ms ("one 5 ms timing step or more faster"); no se publican medidas de throughput enlazadas a hardware concreto.

## Comparativa con modelos similares

| Modelo | Tipo | Semillas | Tiempo medio | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `alinalabaz/microduck-sock-heist-tape-v16` | Tabla ONNX de cintas en bucle abierto | 5 oficiales | 4.588 s | No disponible | Hugging Face, 0 descargas, 0 likes |
| `DenRakEiw/microduck-sockrates-v14-4591` | Política base (modelo de origen del fine-tune) | 5 oficiales | 4.591 s | No disponible | Hugging Face |
| Otras entradas de la Microduck Arena | Políticas o remixes publicados por participantes | No disponible | No disponible | No disponibles | Space `pollen-robotics/microduck-arena` |
| Políticas robóticas generalistas (p. ej. RT, Diffusion Policy) | Red neuronal de política visuomotora | No disponible | No disponibles | Diversas | No comparable directamente: otra tarea y otro evaluador |

No se dispone de datos de modelos comparables de red neuronal para la misma tarea Sock Heist en la información proporcionada.

## Limitaciones y advertencias

- El propio autor advierte: "Simulation only. Not a controller for a real robot". No debe usarse como controlador físico.
- Solo reacciona a las cinco semillas oficiales mediante reconocimiento de pose inicial; cualquier otra condición se deja sin evaluar y, a priori, falla.
- No es generalizable: no contiene red neuronal ni mecanismo de generalización; no se adapta a cambios del entorno, eliminatoria u obstáculos nuevos.
- Riesgo de sobreajuste severo ("in-sample"): la media de 4.588 s mide únicamente reproducción de trayectorias registradas sobre el mismo evaluador.
- Licencia no declarada y upstream sin licencia: las cintas de origen no tienen licencia declarada y el autor no concede ninguna; si algún autor se opone, pide abrir una discusión en el repositorio.
- Trazabilidad: la semilla 3 es un remix que mezcla movimientos de la semilla 2 del mismo origen, de modo que atribuir resultados a esta entrada puede ser controvertido en un leaderboard.
- Generado por un asistente de IA en una ejecución desatendida, según la propia model card: conviene verificar la medición de forma independiente antes de citarla.
- El repositorio no declara idiomas ni tipos de cuantización, y los datos técnicos disponibles proceden solo de la model card.
- Sin descargas ni likes en el momento de la ficha, lo que sugiere un artefacto recién publicado (creado el 2026-12-26) sin validación comunitaria.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/alinalabaz/microduck-sock-heist-tape-v16
- Modelo base: https://huggingface.co/DenRakEiw/microduck-sockrates-v14-4591
- Space de la Microduck Arena: https://huggingface.co/spaces/pollen-robotics/microduck-arena
- Paper: no disponible
- Blog: no disponible
- Repositorio de código: no disponible
- Demo: no disponible
