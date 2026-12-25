# alinalabaz/microduck-sock-heist-tape-v10

## Resumen

`microduck-sock-heist-tape-v10` es una política de control para robótica simulada publicada por el usuario alinalabaz en Hugging Face. Se trata de un fichero ONNX que implementa una política de lazo abierto (open-loop) para la tarea "Sock Heist" de la competición Microduck Arena, con una ventana de simulación de 6 metros. El modelo recibe 61 observaciones y emite 14 acciones, y no contiene ninguna red neuronal: almacena cinco cintas de acciones previamente grabadas, una por cada semilla oficial, y selecciona la cinta correspondiente identificando la semilla a partir de los ángulos articulares de la pose inicial.

Es un modelo derivado (finetune) de `DenRakEiw/microduck-sockrates-v4-4639`, cuyas cinco trayectorias se reutilizan: cuatro de ellas se reproducen sin cambios y la quinta (semilla 1) se refina con un ajuste local de tiempos que reduce el tiempo de finalización de 4.515 s a 4.510 s. El rendimiento medio medido en el evaluador oficial es de 4.638 s con 5/5 ejecuciones completadas, frente a 4.639 s del modelo base.

Su relevancia es acotada pero clara para la comunidad de robótica simulada y aprendizaje por refuerzo: muestra una técnica de destilación de políticas en cintas deterministas (behavioral cloning a nivel de acción) que permite desplegar un controlador extremadamente ligero (ONNX, sin inferencia neuronal) con rendimiento competitivo en el benchmark Microduck Arena. No está pensado para controlar un robot físico.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Politica de lazo abierto basada en cintas de acciones (sin red neuronal); inferencia sobre ONNX |
| Parametros totales | No disponible (el artefacto es un fichero ONNX de 61 entradas y 14 salidas; no se declara numero de parametros) |
| Parametros activos | No disponible (no es un modelo MoE) |
| Longitud de contexto | No aplica (no es un modelo de lenguaje; ventana de simulacion de 6 m en Microduck Arena) |
| Tipos de cuantizacion | No disponible (artefacto ONNX sin cuantizacion declarada) |
| Idiomas soportados | No disponible (no es un modelo de lenguaje) |
| Licencia | No declarada; el autor indica que no se declara licencia para las cintas upstream ni se concede ninguna |
| Formato de pesos | ONNX |

## Arquitectura y entrenamiento

La política no contiene una red neuronal. El fichero ONNX recibe un vector de 61 observaciones y devuelve 14 acciones. Internamente mantiene cinco cintas de acciones (una por cada semilla oficial de la competición), identifica la semilla a partir de los ángulos articulares de la pose inicial y reproduce la cinta correspondiente, indexándola por la acción emitida en el paso anterior. Es, por tanto, un controlador determinista de lazo abierto con conmutación por reconocimiento de estado inicial.

Las trayectorias provienen de `DenRakEiw/microduck-sockrates-v4-4639` (commit `1f53229e8fdee325716ed17c05b347687f203185`), obtenidas ejecutando la política publicada sobre un replica exacta x86-64 del evaluador de la Arena y almacenando las acciones emitidas. La cadena upstream incluye `rumezhak/microduck-sock-heist-composite-v19` (semillas 2 y 4) y `rumezhak/microduck-sock-heist-composite-v18` (semillas 1, 3 y 5). Para la semilla 1, este modelo aplica dos cambios: (1) reposicionar la espera durante la luz roja unos 5 mm más abajo en el carril y reajustar la primera parte de la cinta para seguir la trayectoria original desde esa posición, lo que aporta 1,8 ms; y (2) una búsqueda local sobre el tiempo de finalización modificando valores de acción individuales con la restricción de límite motor documentada por DenRakEiw, lo que aporta otros 1,5 ms. 185 de los 251 pasos de control difieren respecto a la cinta de v4, el primero en el paso 15.

## Capacidades

- Control de la tarea "Sock Heist" en la simulación Microduck Arena para las cinco semillas oficiales.
- Reconocimiento de semilla a partir de los ángulos articulares de la pose inicial.
- Reproducción determinista de cintas de acciones (lazo abierto, sin realimentación del estado).
- Inferencia sobre ONNX con 61 observaciones de entrada y 14 acciones de salida.
- No implementa generación de texto, razonamiento, código, matemáticas, visión, audio, tool calling ni capacidades multilingües: no es un modelo de lenguaje.

## Casos de uso

- Evaluacion de politicas en Microduck Arena: permite sustituir una politica neuronal por una cinta determinista para verificar tiempos de finalizacion en el evaluador oficial.
- Reproduccion de resultados de la competicion: las cinco semillas oficiales se reproducen con tiempos conocidos (4.510 s, 4.960 s, 4.545 s, 4.520 s y 4.655 s), lo que facilita la comparacion frente a otras entradas.
- Investigacion sobre destilacion de politicas en cintas: sirve como ejemplo de cómo convertir una politica neuronal entrenada en una tabla de acciones sin inferencia neuronal.
- Estudio de sensibilidad a la pose inicial: al basarse en reconocimiento de pose, permite analizar cómo pequeñas variaciones en la espera (5 mm en la semilla 1) afectan al tiempo final.
- Docencia en robótica simulada: ilustra el flujo completo de evaluación, grabación de trayectorias y ajuste local de parámetros en un entorno reproducible.
- Integracion como linea base (baseline) en pipelines de evaluación automatizada de la Arena, con despliegue ONNX ligero en CPU.

## Benchmarks y rendimiento

| Metrica | microduck-sock-heist-tape-v10 | DenRakEiw/microduck-sockrates-v4-4639 |
|---|---:|---:|
| Tiempo medio en evaluador oficial (`arena.evaluate`, x86-64 Linux) | 4.638 s | 4.639 s |
| Tiempo semilla 1 | 4.510 s (4.509644 s exactos) | 4.515 s (4.512911 s exactos) |
| Tiempo semilla 2 | 4.960 s | 4.960 s |
| Tiempo semilla 3 | 4.545 s | 4.545 s |
| Tiempo semilla 4 | 4.520 s | 4.520 s |
| Tiempo semilla 5 | 4.655 s | 4.655 s |
| Ejecuciones completadas | 5/5 | no disponible |

El autor advierte de que la medición es in-sample: solo se reproducen las cinco semillas oficiales y cualquier otra semilla no se evalúa. El modelo fue construido y medido por un asistente de IA, según el propio autor.

## Requisitos de hardware

- VRAM/RAM estimada: no disponible; al ser un fichero ONNX sin red neuronal, la huella es mínima y puede ejecutarse en CPU.
- GPU recomendadas: no disponible; no se requiere GPU por parte del artefacto.
- Ejecucion en GPU de consumo: no aplica; al no contener red neuronal, la ejecución es viable en CPU.
- Opciones de despliegue: ONNX Runtime (CPU o GPU); integración con el evaluador `arena.evaluate` de Microduck Arena; compatible con la libreria declarada `microduck`.
- Latencia y throughput: no disponibles en la información proporcionada; el modelo es determinista y el coste dominante es el del simulador.

## Comparativa con modelos similares

| Modelo | Tipo | Ventana/alcance | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| alinalabaz/microduck-sock-heist-tape-v10 | Cinta de acciones ONNX (lazo abierto) | 6 m, tarea Sock Heist | 4.638 s medio, 5/5 | No declarada | Hugging Face (0 descargas al publicarse) |
| DenRakEiw/microduck-sockrates-v4-4639 | Politica neuronal | 6 m, tarea Sock Heist | 4.639 s medio | No disponible | Hugging Face |
| rumezhak/microduck-sock-heist-composite-v19 | Politica base upstream (semillas 2 y 4) | 6 m, tarea Sock Heist | No disponible en la información | No disponible | Hugging Face |
| rumezhak/microduck-sock-heist-composite-v18 | Politica base upstream (semillas 1, 3 y 5) | 6 m, tarea Sock Heist | No disponible en la información | No disponible | Hugging Face |

## Limitaciones y advertencias

- Politica de lazo abierto: no reacciona a perturbaciones ni a estados distintos de los cinco seeds oficiales; cualquier otra semilla queda sin evaluar (in-sample).
- No es un controlador para un robot real, tal y como advierte el autor; es valida unicamente en simulacion.
- Licencia no declarada: el autor indica que no hay licencia para las cintas upstream y que no se concede ninguna; riesgo legal para uso comercial.
- Trazabilidad limitada: la mayor parte de las trayectorias proviene de terceros (DenRakEiw y rumezhak); solo la semilla 1 incorpora ajustes propios.
- Construida y medida con asistencia de IA según el propio autor; las mediciones se limitan al evaluador oficial x86-64.
- No es un modelo de lenguaje: no aplican contexto, idiomas, tool calling ni cuantizaciones; el artefacto está vacío por tamaño de repo (0.0 GB declarado).
- La mejora frente al modelo base es marginal (1 ms de media en el tiempo final) y se concentra únicamente en la semilla 1.
- No hay validacion cruzada ni generalizacion demostrada más alla de las cinco semillas oficiales.

## Enlaces

- [Hugging Face: alinalabaz/microduck-sock-heist-tape-v10](https://huggingface.co/alinalabaz/microduck-sock-heist-tape-v10)
- [Modelo base: DenRakEiw/microduck-sockrates-v4-4639](https://huggingface.co/DenRakEiw/microduck-sockrates-v4-4639)
- [Microduck Arena (Space)](https://huggingface.co/spaces/pollen-robotics/microduck-arena)
- [Upstream: rumezhak/microduck-sock-heist-composite-v19](https://huggingface.co/rumezhak/microduck-sock-heist-composite-v19)
- [Upstream: rumezhak/microduck-sock-heist-composite-v18](https://huggingface.co/rumezhak/microduck-sock-heist-composite-v18)
