# alinalabaz/microduck-sock-heist-tape-v4

## Resumen

sock-heist-tape-v4 es una política de control para el entorno de simulación Microduck Arena, concretamente para la prueba de 6 metros denominada Sock Heist. Lo publica el usuario alinalabaz como un "remix" de dos políticas previas: rumezhak/microduck-sock-heist-composite-v14 y GinDuck/microduck-gin-sock-d12. No es un modelo neuronal: es un único fichero ONNX que contiene cinco cintas de acciones en bucle abierto, una por cada semilla oficial del entorno.

La relevancia del artefacto es metodológica más que técnica. Cuatro de las cinco semillas reproducen sin cambios trayectorias ya publicadas por otros autores, y solo la quinta incorpora una búsqueda local iterada que mejora el tiempo de su fuente en dos ticks de 5 ms. El autor lo documenta de forma explícita en la model card, indicando qué parte es propia y qué parte es ajena.

El resultado medido con el evaluador oficial es de 4,754 s de media con 5/5 episodios completados, frente a 4,756 s de gin-sock-d12 y 4,757 s de composite v14. La diferencia con las alternativas públicas es, por tanto, de milisegundos. No debe confundirse con un controlador para un robot real: la propia model card lo restringe a simulación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Sin red neuronal; tabla de consulta determinista sobre fichero ONNX (reconoce la semilla por los ángulos articulares de la pose inicial y reproduce una cinta de acciones indexada por la acción previa) |
| Parametros totales | no disponible (no hay pesos entrenados; el artefacto son cinco cintas de acciones) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica; la política consume 61 observaciones por paso y emite 14 acciones |
| Tipos de cuantizacion | no disponible (formato ONNX; no se documentan variantes cuantizadas) |
| Idiomas soportados | no disponible (no procesa lenguaje) |
| Licencia | no disponible |
| Formato de pesos | ONNX (un único fichero) |
| Entradas / salidas | 61 observaciones de entrada, 14 acciones de salida |
| Semillas cubiertas | 5 (una cinta por semilla oficial) |
| Pasos de control | 264 por cinta (en la semilla 5) |
| Entorno | Microduck Arena, prueba Sock Heist de 6 m, MuJoCo 3.10.0 |
| Modelos base | rumezhak/microduck-sock-heist-composite-v14, GinDuck/microduck-gin-sock-d12 (relación: merge) |
| Tamaño del repositorio | 0,0 GB |

## Arquitectura y entrenamiento

No hay entrenamiento en el sentido habitual. El modelo es una política de imitación por reproducción: un fichero ONNX que, en el primer paso, identifica la semilla a partir de los ángulos articulares de la pose inicial y, a partir de ahí, selecciona la acción correspondiente de la cinta asociada a esa semilla, usando como índice la acción emitida en el paso anterior. No contiene capas, matrices de pesos ni mecanismo de atención; es una estructura de búsqueda en tabla.

La única componente generada mediante optimización es la cinta de la semilla 5. El autor partió de la trayectoria publicada por GinDuck (revisión 7140ff45cc16, 4,780 s) y aplicó una búsqueda local iterada que perturba unos pocos pasos antes del "dive" final —ruido aleatorio o mezcla hacia las acciones de la semilla 2 en el punto equivalente de su tramo—, repara el resto de la cinta con una búsqueda greedy corta y conserva el resultado si termina antes. De los 264 pasos de control, los primeros 221 son idénticos a la cinta de GinDuck y solo los últimos 43 difieren. Todo el proceso se ejecutó sobre una réplica exacta x86-64 del evaluador de la Arena (versión 5 del runner).

## Capacidades

- Reproducción determinista de cinco trayectorias de manipulación en el entorno Sock Heist de Microduck Arena.
- Identificación de semilla a partir de la pose inicial (ángulos articulares), sin necesidad de señal explícita de semilla.
- Control en bucle abierto con realimentación mínima: la acción previa actúa como índice de la cinta.
- Ejecución de una tarea de transporte y cruce con señalización luminosa (semáforo rojo) en un tramo de 6 m.
- Inferencia en ONNX, exportable a runtimes estándar (onnxruntime) sin dependencias de frameworks de deep learning.
- No soporta tool calling, function calling, razonamiento multi-paso, agentes, ni capacidades multilingües, de visión o de audio.

## Casos de uso

- Evaluación comparativa en Microduck Arena: sirve como entrada de referencia para medir la política frente a composite v14 y gin-sock-d12 con el evaluador oficial, dado que reproduce exactamente sus tiempos en cuatro semillas.
- Reproducibilidad de resultados publicados: al reutilizar cintas ajenas sin modificar, permite verificar que el pipeline de evaluación (MuJoCo 3.10.0, runner v5) produce los mismos tiempos que los autores originales.
- Estudio de búsqueda local sobre políticas de imitación: la semilla 5 documenta un caso concreto de optimización de los últimos 43 pasos de una cinta de 264, útil como ejemplo de refinamiento post-hoc de trayectorias.
- Baseline de latencia mínima en inferencia robótica simulada: al ser una tabla ONNX sin red, el coste por paso es despreciable y sirve para aislar el coste del simulador frente al del controlador.
- Docencia sobre evaluación en robótica: ilustra la diferencia entre una política aprendida y una política de reproducción, y por qué los tiempos en un benchmark de bucle abierto pueden no generalizar.
- Pruebas de integración de runners: útil para validar que una réplica del evaluador (por ejemplo, en x86-64 Linux con MuJoCo 3.10.0) coincide con los tiempos publicados antes de evaluar políticas propias.

## Benchmarks y rendimiento

Evaluador oficial (`arena.evaluate`), x86-64 Linux, MuJoCo 3.10.0:

| Política | Tiempo medio (s) | Episodios completados |
|---|---:|---:|
| sock-heist-tape-v4 (esta) | 4,754 | 5/5 |
| GinDuck/microduck-gin-sock-d12 | 4,756 | no disponible |
| rumezhak/microduck-sock-heist-composite-v14 | 4,757 | no disponible |
| sock-heist-tape-v3 (versión previa del mismo autor) | 4,755 | no disponible |

Desglose por semilla de esta política:

| Semilla | Tiempo (s) | Origen de la cinta |
|---|---:|---|
| 1 | 4,610 | composite v14, sin cambios |
| 2 | 5,065 | composite v14, sin cambios |
| 3 | 4,650 | composite v14, sin cambios |
| 4 | 4,675 | composite v14, sin cambios |
| 5 | 4,770 | gin-sock-d12, con búsqueda local (de 4,77995 s a 4,76897 s de tiempo de cruce) |

No se han publicado resultados de otros benchmarks (MMLU, HumanEval, GSM8K u otros) en la información disponible, y no aplican a este tipo de artefacto.

## Requisitos de hardware

- VRAM: no aplica; el artefacto es un fichero ONNX de tabla de consulta sin pesos de red. El consumo de memoria lo determina el simulador MuJoCo, no la política.
- GPU: no requiere GPU. La inferencia puede ejecutarse en CPU mediante onnxruntime.
- GPU de consumo: irrelevante para la política; cualquier GPU que acelere MuJoCo (por ejemplo, para renderizado) es independiente del controlador.
- Despliegue: onnxruntime (Python, C++, Rust), o cualquier runtime compatible con ONNX. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, que no aplican.
- Latencia y throughput: no disponibles de forma explícita; al tratarse de una búsqueda en tabla, el coste por paso es despreciable frente al coste de simulación. El autor no publica cifras de latencia del controlador.
- Requisito de reproducibilidad: el autor indica que toda la búsqueda se ejecutó sobre una réplica exacta x86-64 del evaluador de la Arena (runner versión 5) con MuJoCo 3.10.0; los tiempos pueden variar en otras plataformas.

## Comparativa con modelos similares

| Modelo | Tipo | Semillas cubiertas | Tiempo medio (s) | Licencia | Disponibilidad |
|---|---|---:|---:|---|---|
| alinalabaz/microduck-sock-heist-tape-v4 | Tabla ONNX en bucle abierto | 5 | 4,754 | no disponible | Hugging Face |
| GinDuck/microduck-gin-sock-d12 | Política de referencia (base de la semilla 5) | no disponible | 4,756 | no disponible | Hugging Face |
| rumezhak/microduck-sock-heist-composite-v14 | Política de referencia (base de las semillas 1-4) | no disponible | 4,757 | no disponible | Hugging Face |
| alinalabaz/microduck-sock-heist-tape-v3 | Tabla ONNX en bucle abierto (versión previa) | 5 | 4,755 | no disponible | Hugging Face |

La comparación relevante es de tiempos, no de parámetros ni de contexto, porque las tres alternativas son políticas del mismo entorno. La ventaja de esta entrada sobre las demás es de 1 a 3 ms, dentro del margen de variación que puede introducir la plataforma de ejecución.

## Limitaciones y advertencias

- Solo simulación: la model card indica explícitamente que no es un controlador para un robot real. No debe desplegarse en hardware físico.
- Naturaleza de remix: cuatro de las cinco cintas reproducen trayectorias ajenas sin cambios; la contribución propia se limita a 43 pasos de la semilla 5. Cualquier uso que presuponga originalidad debe tenerlo en cuenta.
- Dependencia de atribución: el autor pide que, si rumezhak o GinDuck objetan al uso, se abra una discusión en el repositorio. La licencia no está declarada, lo que impide confirmar condiciones de uso comercial o de redistribución.
- Bucle abierto: la política no reacciona a perturbaciones ni a cambios en el estado del entorno; reconoce la semilla por la pose inicial y reproduce una cinta. Cualquier desviación no prevista rompe la ejecución.
- Sensibilidad a la plataforma: los tiempos se midieron en una réplica x86-64 del evaluador con MuJoCo 3.10.0 y runner v5; otras versiones o arquitecturas pueden alterar los resultados y la reproducibilidad.
- Margen de mejora mínimo: la diferencia frente a las alternativas públicas es de milisegundos, por lo que no cabe esperar una ventaja robusta en condiciones distintas a las medidas.
- Sin datos de sesgo, alucinación o multilingüismo: no aplican a este artefacto, pero tampoco se documentan evaluaciones de robustez frente a variaciones del entorno.
- Cero descargas y cero likes en el momento de la ficha, lo que limita la validación externa independiente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/alinalabaz/microduck-sock-heist-tape-v4
- Versión previa del mismo autor: https://huggingface.co/alinalabaz/microduck-sock-heist-tape-v3
- Modelo base 1: https://huggingface.co/rumezhak/microduck-sock-heist-composite-v14
- Modelo base 2: https://huggingface.co/GinDuck/microduck-gin-sock-d12
- Microduck Arena (Space): https://huggingface.co/spaces/pollen-robotics/microduck-arena
