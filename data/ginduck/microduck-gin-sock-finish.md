# GinDuck/microduck-gin-sock-finish

## Resumen

`GinDuck/microduck-gin-sock-finish` es una política de control por refuerzo entrenada para el robot cuadrúpedo de código abierto microduck, desarrollado por Pollen Robotics. El modelo no es un modelo de lenguaje: es una política perpetua que mapea observaciones de 61 dimensiones a 14 acciones de control a 50 Hz, empaquetada en formato ONNX y distribuida mediante el manifiesto de políticas del daemon `robotctl`. El autor, GinDuck, la publica como una "marcha" (gait) cargable en una ranura de política del robot.

La relevancia de esta ficha es acotada: se trata de un artefacto de investigación en robótica con 40 descargas, sin licencia declarada, sin idiomas y con un repositorio de 0,0 GB (lo que sugiere que los pesos no están efectivamente alojados o son de tamaño despreciable). La model card es explícita en que el modelo es solo para simulación y que parte de su comportamiento en la semilla 4 proviene de una búsqueda propia del autor sobre la política de terceros `sock-heist`.

No hay información pública sobre arquitectura de red, número de parámetros, datos de entrenamiento ni benchmarks. Cualquier dato de ese tipo debe considerarse no disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (política de control por refuerzo; topología de red no publicada) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (no es un modelo de lenguaje; entrada de 61-D por paso) |
| Tipos de cuantizacion | no disponible (pesos en ONNX; el normalizador de observaciones está embebido en `policy.onnx`) |
| Idiomas soportados | no disponible (no aplica) |
| Licencia | no disponible |
| Formato de pesos | ONNX (`policy.onnx`) + `manifest.json` con esquema 2 del manifiesto de políticas microduck |
| Frecuencia de control | 50 Hz |
| Dimension de observacion | 61 |
| Dimension de accion | 14 |
| Tipo de politica | perpetua (se ejecuta hasta que se detiene) |

## Arquitectura y entrenamiento

La model card no describe la arquitectura de la red neuronal: solo indica que es una política de refuerzo para microduck con observación de 61 dimensiones y 14 acciones a 50 Hz, y que el normalizador de observaciones está integrado en el propio `policy.onnx`, por lo que se alimentan observaciones en bruto. El entrenamiento se realizó en el repositorio `pollen-robotics/microduck_rl`, rama `talent-3`, commit `debcfcae0`. No se especifican el algoritmo de RL, el número de pasos de entorno, la composición del dataset ni si hubo ajuste fino posterior.

El aspecto técnico más destacable es la procedencia compuesta del comportamiento: según el autor, las semillas 1, 2, 3 y 5 reproducen `sock-heist-composite-v9` de rumezhak, que a su vez se construye sobre `sock-heist-6m-v5` de lphatnguyen; solo en la semilla 4 los últimos doce pasos corresponden a una búsqueda propia de GinDuck. La red subyacente es la continuación `sock-heist continue-2` del propio autor. Es decir, el modelo es un artefacto de re-empaquetado y ajuste menor sobre políticas previas, no un entrenamiento desde cero.

## Capacidades

- Control locomotor de un robot cuadrúpedo microduck mediante política perpetua a 50 Hz.
- Consumo de observaciones de 61 dimensiones y emisión de 14 acciones de control.
- Normalización de observaciones integrada en el ONNX, lo que simplifica el despliegue en el daemon.
- Carga en una ranura de política mediante `robotctl policy load <slot> GinDuck/microduck-gin-sock-finish`.
- Compatibilidad con el manifiesto de políticas esquema 2 de microduck.
- Reproducción de comportamiento derivado de políticas `sock-heist` de terceros en cuatro de cinco semillas.
- No soporta tool calling, agentes, multilingüismo, visión, audio ni modo de razonamiento: no es un modelo de lenguaje.

## Casos de uso

- Investigación en locomoción de cuadrúpedos: sirve como política de referencia para comparar marchas en el simulador de microduck, dado que reproduce políticas `sock-heist` conocidas.
- Reproducción de experimentos: las semillas 1, 2, 3 y 5 permiten replicar `sock-heist-composite-v9` de rumezhak sobre la base de lphatnguyen, útil para validar pipelines de entrenamiento en `microduck_rl` (rama `talent-3`).
- Pruebas de integración del daemon `robotctl`: al ser un ONNX con normalizador embebido, es un candidato cómodo para verificar la carga de políticas en ranuras y el esquema 2 del manifiesto.
- Demostraciones en simulación: el autor restringe el uso a simulación, por lo que encaja en vídeos, tutoriales o validaciones de comportamiento sin riesgo físico sobre hardware.
- Benchmarking interno de marchas: comparar la marcha `gin-sock-finish` frente a otras políticas cargadas en el mismo robot simulado para medir estabilidad y velocidad de desplazamiento.
- Docencia y divulgación: ejemplo compacto de política de RL empaquetada en ONNX con manifiesto, útil para explicar el flujo observación-acción en robótica de bajo coste.
- Reutilización como inicialización: la red `sock-heist continue-2` puede servir de punto de partida para ajustes posteriores en el mismo entorno.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye métricas de recompensa, velocidad de marcha, estabilidad ni comparaciones cuantitativas con otras políticas.

## Requisitos de hardware

- VRAM estimada: no disponible; el repositorio ocupa 0,0 GB, lo que sugiere un modelo de tamaño muy reducido, probablemente ejecutable en CPU.
- GPU recomendadas: no disponibles; para una política de 61 entradas y 14 salidas a 50 Hz, una CPU moderna o una GPU integrada deberían bastar, pero no hay datos publicados.
- ¿Cabe en GPU de consumo? Muy probablemente sí, dado el tamaño declarado del repositorio, aunque no está confirmado.
- Opciones de despliegue: ONNX Runtime (formato `policy.onnx`) y el daemon `robotctl` de microduck; no se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de artefacto.
- Latencia y throughput: no disponibles; el único dato es la frecuencia de control de 50 Hz (periodo de 20 ms por paso).

## Comparativa con modelos similares

| Modelo | Tipo | Observacion / acciones | Frecuencia | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| GinDuck/microduck-gin-sock-finish | Política RL perpetua (ONNX) | 61 / 14 | 50 Hz | no disponible | Hugging Face, 40 descargas |
| rumezhak/sock-heist-composite-v9 | Política RL (referencia citada) | no disponible | no disponible | no disponible | citada en la model card |
| lphatnguyen/sock-heist-6m-v5 | Política RL (referencia citada) | no disponible | no disponible | no disponible | citada en la model card |
| GinDuck/sock-heist continue-2 | Red base del autor | no disponible | no disponible | no disponible | citada en la model card |

No se dispone de datos de parámetros, contexto ni rendimiento para establecer una comparación cuantitativa con alternativas.

## Limitaciones y advertencias

- Solo simulación: el autor indica explícitamente "Simulation only"; no hay evidencia de validación en hardware físico.
- Procedencia compuesta: cuatro de cinco semillas reproducen políticas de terceros (rumezhak, lphatnguyen); solo la semilla 4 contiene búsqueda propia. El mérito y la autoría del comportamiento son parcialmente ajenos.
- Licencia no disponible: no se puede asumir uso comercial ni redistribución; hay que contactar con el autor antes de cualquier uso en producción.
- Sin datos de arquitectura ni de entrenamiento: imposibilita auditar sesgos, robustez o generalización.
- Riesgo de sobreajuste al simulador: al no haber transferencia a hardware documentada, el comportamiento real puede degradarse.
- Repositorio de 0,0 GB: conviene verificar que los pesos están realmente alojados y son descargables antes de integrarlo.
- Sin benchmarks: no hay forma de comparar su rendimiento con otras marchas de microduck de manera objetiva.
- Sin idiomas ni capacidades de lenguaje: no debe confundirse con un modelo generativo; no procesa texto.

## Enlaces

- Hugging Face: https://huggingface.co/GinDuck/microduck-gin-sock-finish
- Repositorio microduck: https://github.com/pollen-robotics/microduck
- Repositorio de entrenamiento: `pollen-robotics/microduck_rl` (rama `talent-3`, commit `debcfcae0`)
- Documentación del manifiesto de políticas: `docs/policy-manifest.md` en el repositorio del daemon
- Aplicación QuackPack (iMundo): https://www.imundo.ch/quackpack/
