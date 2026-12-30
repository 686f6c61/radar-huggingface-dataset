# GinDuck/microduck-sock-heist-6m-daily-1-ar

## Resumen

`sock-heist-6m-daily-1-ar` es una política de control robótico entrenada por GinDuck (usuario de Hugging Face) para el robot cuadrúpedo de código abierto microduck de Pollen Robotics. No es un modelo de lenguaje: es un fichero ONNX que mapea observaciones de 61 dimensiones a 14 acciones a 50 Hz, pensado para cargarse en un slot de política del demonio `robotctl` y ejecutarse en bucle indefinidamente sobre el robot físico o en simulador.

Corresponde a la tarea `Mjlab-SockHeist6m-MicroDuck` del repositorio `pollen-robotics/microduck-challenges`, concretamente al checkpoint 440 de la rama `daily-1` con semilla 3, entrenada con 4096 entornos paralelos y 600 iteraciones máximas del agente. La model card indica que la política resultante camina "a little further" con una nueva semilla, logrando aproximadamente 10 s para recorrer unos 6 m.

Su relevancia es limitada pero concreta: sirve como ejemplo reproducible de un pipeline de reinforcement learning con MJLab para un robot de bajo coste, con instrucciones exactas de entrenamiento (commit, `uv.lock`, seed) y un formato de distribución estandarizado (`policy.onnx` más `manifest.json` según el esquema 2 del manifiesto de microduck). El repo ocupa 0.0 GB, lo que es coherente con un MLP pequeño típico de políticas de locomoción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Política de reinforcement learning exportada a ONNX; arquitectura interna de la red no disponible (típicamente MLP en políticas de locomoción) |
| Parametros totales | No disponible |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica; ventana de observación de 61 dimensiones por paso, control a 50 Hz |
| Tipos de cuantizacion | No disponible (artefacto distribuido como ONNX) |
| Idiomas soportados | No aplica (modelo de robótica) |
| Licencia | No disponible |
| Formato de pesos | ONNX (`policy.onnx`) más `manifest.json` (esquema 2 del manifiesto de política de microduck) |

## Arquitectura y entrenamiento

La ficha no documenta la topología interna de la red neuronal más allá de su interfaz: 61 entradas de observación, 14 salidas de acción, frecuencia de control de 50 Hz. El normalizador de observaciones está embebido dentro de `policy.onnx`, de modo que el consumidor debe alimentar observaciones en bruto sin preprocesado. La política es "perpetua": no tiene condición de terminación propia, sino que se ejecuta hasta que el operador la descarga.

El entrenamiento se realizó en el marco de `microduck-challenges` (rama `daily-1`, commit `32c69bc64`) sobre `mjlab-microduck 0.1.0` en el commit `1efd853be`, con la tarea `Mjlab-SockHeist6m-MicroDuck`. Hiperparámetros declarados: 4096 entornos, 600 iteraciones máximas del agente, semilla 3, logger TensorBoard y nombre de ejecución `daily-1`. La model card advierte explícitamente de que el entrenamiento con RL sobre GPU no es bit-reproducible entre máquinas: repetir el comando produce una política comparable, no los mismos pesos. No se especifica el algoritmo de RL, la composición del dataset (generado por simulación) ni si hubo fases de ajuste posteriores.

## Capacidades

- Locomoción cuadrúpeda sobre el robot microduck según la tarea `SockHeist6m`, orientada a recorrer aproximadamente 6 m en unos 10 s.
- Control continuo a 50 Hz con observaciones de 61 dimensiones y 14 acciones.
- Ejecución perpetua: la política corre en bucle hasta que se descarga explícitamente del slot.
- Integración directa con el demonio del robot mediante `robotctl policy load <slot> GinDuck/microduck-sock-heist-6m-daily-1-ar`.
- Normalización de observaciones integrada en el grafo ONNX; no requiere capa de preprocesado por parte del usuario.
- Metadatos de entrenamiento trazables (tarea, commit, seed, checkpoint) que permiten reproducir el experimento.
- No soporta tool calling, agentes, razonamiento multi-paso, visión, audio ni capacidades multilingües.

## Casos de uso

- Demostración de locomoción en el robot microduck: cargar la política en un slot con `robotctl` y ejecutar la marcha en el robot físico para validar el pipeline de despliegue de extremo a extremo.
- Validación de la infraestructura `robotctl` y del formato de manifiesto de políticas: al cumplir el esquema 2, sirve como caso de prueba para comprobar la carga, descarga y conmutación de slots de política.
- Reproducción de experimentos de RL: clonar `microduck-challenges` en el commit `32c69bc64`, ejecutar `uv sync` y lanzar el comando de entrenamiento para obtener una política comparable y comparar curvas en TensorBoard.
- Benchmark interno de tasks de locomotion: usarlo como referencia base frente a checkpoints posteriores de la rama `daily-1` para medir si el entrenamiento adicional mejora el tiempo de recorrido de 6 m.
- Integración en el simulador MJLab: evaluar la política en entorno simulado antes de transferirla al robot físico, reduciendo el riesgo de dañar hardware en pruebas.
- Seguimiento de competiciones y demos: la propia model card enlaza la app QuackPack para seguir las carreras y copas de la Arena en iPhone, por lo que la política encaja como participante de demostraciones públicas de la plataforma.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La única métrica declarada en la model card es cualitativa y aproximada: la política del checkpoint 440 recorre "about 10 s over 6 m". No consta comparación con checkpoints anteriores ni con otras políticas de la misma tarea.

## Requisitos de hardware

- VRAM estimada: no disponible; el tamaño del repo es de 0.0 GB y se trata de una política de locomoción pequeña en ONNX, por lo que la inferencia cabe holgadamente en CPU.
- GPU recomendadas: no aplica para inferencia; el entrenamiento de referencia se ejecutó con RL sobre GPU, pero la model card no especifica modelo ni número de GPUs.
- Cabe en GPU de consumo: sí, probablemente en cualquier GPU por muy modesta que sea; también en el propio ordenador del robot, ya que la observación es de 61 dimensiones a 50 Hz.
- Opciones de despliegue: ONNX Runtime sobre el demonio `robotctl` del robot microduck; para el entrenamiento, `mjlab-microduck` con `uv` y TensorBoard.
- Latencia y throughput: no disponible; el único dato temporal es la tasa de control de 50 Hz y el tiempo aproximado de recorrido (unos 10 s para 6 m).

## Comparativa con modelos similares

| Modelo | Tipo | Interfaz | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| GinDuck/microduck-sock-heist-6m-daily-1-ar | Política RL en ONNX | 61 obs / 14 acciones a 50 Hz | Recorrer ~6 m en ~10 s | No disponible | Hugging Face, 0 descargas, 0 likes |
| Otros checkpoints de la rama `daily-1` de `microduck-challenges` | Política RL en ONNX | Idéntica | Misma task `Mjlab-SockHeist6m-MicroDuck` | No disponible | Repositorio de desafíos de Pollen Robotics |
| Políticas de locomoción de otros robots cuadrúpedos | Política RL | Interfaces distintas | Locomoción general | Variable | No disponible como comparativa directa |

No se dispone de datos de rendimiento de los checkpoints alternativos, por lo que la comparación se limita a la interfaz y la trazabilidad del experimento.

## Limitaciones y advertencias

- La licencia no está declarada en la model card ni en los metadatos de Hugging Face; debe consultarse con el autor antes de cualquier uso, especialmente comercial.
- No es un modelo de propósito general: solo controla la tarea concreta `Mjlab-SockHeist6m` sobre el robot microduck; no tiene capacidades de lenguaje, visión ni razonamiento.
- El entrenamiento no es bit-reproducible: la semilla y el commit garantizan una política comparable, no los mismos pesos, como advierte la model card.
- La métrica de rendimiento es aproximada ("about 10 s over 6 m") y no está respaldada por benchmarks formales ni por un protocolo de evaluación publicado.
- El repo aparece con 0 descargas y 0 likes y fue creado el mismo día de la consulta (30 de diciembre de 2026), por lo que no hay validación comunitaria ni evidencia de robustez en hardware real.
- Al ser una política perpetua sin condición de parada, el operador debe supervisar la ejecución y descargarla del slot cuando corresponda.
- No se documenta el comportamiento ante observaciones fuera de distribución ni la degradación con perturbaciones no vistas durante el entrenamiento.

## Enlaces

- Hugging Face: https://huggingface.co/GinDuck/microduck-sock-heist-6m-daily-1-ar
- Repositorio del robot microduck: https://github.com/pollen-robotics/microduck
- Repositorio de desafíos de entrenamiento: https://github.com/pollen-robotics/microduck-challenges
- Aplicación QuackPack (seguimiento de la Arena en iPhone): https://www.imundo.ch/quackpack/
