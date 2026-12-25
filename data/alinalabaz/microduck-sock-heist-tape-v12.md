# alinalabaz/microduck-sock-heist-tape-v12

## Resumen

`alinalabaz/microduck-sock-heist-tape-v12` es una entrada para la competición **Microduck Arena** (modalidad 6 m Sock Heist), un entorno de simulación robótica mantenido por Pollen Robotics. No es un modelo de lenguaje ni una red neuronal entrenada: es un único fichero ONNX que contiene **cinco cintas de acciones en bucle abierto**, una por cada semilla oficial de la competición, y que se selecciona reconociendo la semilla a partir de los ángulos articulares de la pose inicial.

El modelo es un **remix** de políticas publicadas por otros participantes: cuatro de las cinco cintas son reproducciones sin cambios de `DenRakEiw/microduck-sockrates-v6-4617` y `rumezhak/microduck-sock-heist-composite-v20`, mientras que la cinta de la semilla 1 se ha modificado mediante búsqueda local sobre el evaluador oficial para reducir su tiempo de finalización en algo más de un milisegundo. La relevancia es doble: muestra hasta dónde puede llevarse la optimización de políticas en entornos de simulación con réplica exacta del evaluador, y plantea preguntas sobre atribución y licencias en políticas derivadas de terceros sin licencia declarada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No es una red neuronal: fichero ONNX con cinco cintas de acciones en bucle abierto y un selector de semilla por ángulos articulares |
| Parametros totales | No disponible (sin red neuronal; el repositorio ocupa 0.0 GB) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica; entrada de 61 observaciones y salida de 14 acciones por paso de control (250 pasos de control por episodio) |
| Tipos de cuantizacion | No disponible (formato ONNX) |
| Idiomas soportados | No disponible (no es un modelo de lenguaje) |
| Licencia | No disponible (el autor declara que no se declara ni se concede licencia sobre las cintas de origen) |
| Formato de pesos | ONNX (un único fichero) |

## Arquitectura y entrenamiento

La política no contiene red neuronal alguna. El fichero ONNX implementa un mecanismo de reproducción: recibe 61 observaciones, identifica la semilla oficial a partir de los ángulos articulares de la pose inicial y reproduce la cinta correspondiente, indexada por la acción emitida en el paso anterior. La salida son 14 acciones por paso de control, con 250 pasos por episodio.

No hay entrenamiento en el sentido habitual. Las cintas se obtuvieron ejecutando políticas publicadas por terceros sobre una réplica exacta x86-64 del evaluador de la Arena y almacenando las acciones emitidas. La única aportación nueva es la cinta de la semilla 1, obtenida mediante búsqueda local sobre el tiempo de finalización con cambios en valores de acción individuales, partiendo de la cinta original y usando un rastreador que reajusta la trayectoria a su propio movimiento (en Sock Heist, también desde un punto unos milímetros más adelantado dentro del círculo de inicio permitido). El resultado: 169 de los 250 pasos de control difieren de la cinta de origen, el primero en el paso 81, y el tiempo baja de 4.495312 s a 4.494135 s.

## Capacidades

- Reproducción de cinco trayectorias de política, una por semilla oficial de la modalidad 6 m Sock Heist.
- Selección automática de semilla a partir de los ángulos articulares de la pose inicial.
- Ejecución en bucle abierto: la acción siguiente depende únicamente de la acción anterior, sin realimentación del estado observado.
- Inferencia en un único fichero ONNX, sin dependencias de red neuronal.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües.
- Solo funciona en simulación: el autor indica explícitamente que no es un controlador para un robot real.

## Casos de uso

- Evaluación comparativa en Microduck Arena: la entrada sirve como referencia de rendimiento (4.616 s de media en el evaluador oficial) frente a la que medir otras políticas en la misma modalidad.
- Análisis de optimización de trayectorias: las 169 diferencias en la cinta de la semilla 1 permiten estudiar qué cambios locales en valores de acción producen ganancias de milisegundos en el tiempo de finalización.
- Estudio de atribución y derivación en políticas publicadas: el modelo documenta con precisión qué cinta procede de qué política y qué commit, lo que lo convierte en un caso práctico para discutir licencias y créditos en artefactos derivados.
- Reproducibilidad de evaluaciones: al incluir las cintas y sus commits de origen, permite replicar resultados en una réplica x86-64 del evaluador y verificar las cifras publicadas.
- Docencia sobre bucle abierto frente a políticas reactivas: contrasta una política sin realimentación con políticas entrenadas que sí observan el estado en cada paso.
- Pruebas de integración de la librería `microduck` y del pipeline `robotics`: un fichero ONNX pequeño y determinista sirve para validar el cargador y el bucle de control de la Arena.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| Evaluador oficial (`arena.evaluate`), x86-64 Linux | 4.616 s de media |
| Tiempos por semilla (s) | 4.495 / 4.935 / 4.505 / 4.490 / 4.655 |
| Episodios finalizados | 5/5 |
| Referencia: `DenRakEiw/microduck-sockrates-v6-4617` | 4.617 s de media |
| Semilla 1: cinta de origen frente a cinta modificada | 4.495312 s frente a 4.494135 s |

Los resultados son **in-sample**: solo se reproducen las cinco semillas oficiales y cualquier otra entrada no se evalúa. El autor indica que la entrada fue construida y medida por un asistente de IA en una ejecución desatendida.

## Requisitos de hardware

- VRAM estimada: no disponible; el repositorio ocupa 0.0 GB y el artefacto es un único fichero ONNX sin red neuronal, por lo que la huella de memoria es mínima.
- GPU recomendadas: no disponible; no se requiere GPU para la inferencia del fichero ONNX.
- Cabe en cualquier GPU de consumo y también en CPU; las mediciones se realizaron en Linux x86-64.
- Opciones de despliegue: runtime ONNX y la librería `microduck` dentro del entorno de la Microduck Arena; no se documentan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de artefacto.
- Latencia y throughput: no disponibles. Los tiempos publicados (4.616 s de media) son tiempos de finalización de la tarea en el simulador, no latencias de inferencia.

## Comparativa con modelos similares

| Modelo | Tipo | Tiempo medio (evaluador oficial) | Licencia | Disponibilidad |
|---|---|---|---|---|
| `alinalabaz/microduck-sock-heist-tape-v12` | Cintas en bucle abierto (ONNX) | 4.616 s | No disponible | Hugging Face |
| `DenRakEiw/microduck-sockrates-v6-4617` | Política publicada (origen de 4 cintas) | 4.617 s | No disponible | Hugging Face |
| `rumezhak/microduck-sock-heist-composite-v20` | Política publicada (origen de 1 cinta) | No disponible | No disponible | Hugging Face |

La comparación es limitada: no se dispone de datos de parámetros, contexto ni licencia de las alternativas en la información proporcionada, y las dos políticas de origen son a su vez remixes de otras entradas.

## Limitaciones y advertencias

- Solo funciona en las cinco semillas oficiales; no generaliza a poses iniciales ni semillas distintas.
- Es una política en bucle abierto: no reacciona a perturbaciones ni a cambios en la dinámica del entorno.
- Diseñada exclusivamente para simulación; el autor advierte que no debe usarse como controlador de un robot real.
- La mejora sobre la política de referencia es marginal: 4.616 s frente a 4.617 s de media, y la ganancia en la semilla 1 es de aproximadamente 1,2 ms.
- No se declara licencia para las cintas de origen y el autor no afirma ni concede licencia alguna sobre ellas; el uso comercial queda sin marco claro y el autor pide que se abra una discusión en el repositorio si algún autor original se opone.
- El artefacto fue construido y medido por un asistente de IA en una ejecución desatendida, lo que conviene tener en cuenta al auditar los resultados.
- Sin descargas ni likes en el momento de la consulta, y sin documentación de sesgos, alucinación o cobertura idiomática por no tratarse de un modelo de lenguaje.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/alinalabaz/microduck-sock-heist-tape-v12
- Microduck Arena (Space): https://huggingface.co/spaces/pollen-robotics/microduck-arena
- Política base 1: https://huggingface.co/DenRakEiw/microduck-sockrates-v6-4617
- Política base 2: https://huggingface.co/rumezhak/microduck-sock-heist-composite-v20
