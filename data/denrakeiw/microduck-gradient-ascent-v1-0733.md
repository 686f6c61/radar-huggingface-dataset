# DenRakEiw/microduck-gradient-ascent-v1-0733

## Resumen

Microduck Gradient Ascent v1 (0733) es una política de control para el robot bípedo microduck de Pollen Robotics, publicada por el usuario DenRakEiw el 27 de diciembre de 2026. No es un modelo de lenguaje, sino una red neuronal de refuerzo que genera una marcha perpetua a 50 Hz a partir de una observación de 61 dimensiones y 14 acciones.

El modelo deriva por fine-tuning de `dafrost22/microduck-rosscomp-hill-get-your-own-policy`. Sobre esa base, el autor entrenó una red nueva más pequeña (dos capas ocultas de 256 neuronas) que además observa altura, velocidad y distancia, y la optimizó para velocidad mediante PPO en una copia GPU de la física de la Arena. Los cinco recorridos de competición se grabaron sobre los cinco puntos de salida oficiales y se aceleraron mediante una búsqueda propia.

El artefacto publicado es un ONNX de reproducción que reconoce la pose inicial y reproduce los cinco recorridos grabados; no contiene la política entrenada completa. La relevancia es acotada: es una entrada de competición en simulación, no apta para un robot real, con un repositorio de 0,0 GB, 0 descargas y 0 likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal de política (perceptrón multicapa, dos capas ocultas de 256 neuronas); exportada como política de control con normalizador de observaciones integrado |
| Parametros totales | No disponible |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica; entrada fija de 61 dimensiones de observación, salida de 14 acciones a 50 Hz |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No aplica (modelo de robotics, sin capacidades lingüísticas) |
| Licencia | No disponible |
| Formato de pesos | ONNX (`policy.onnx`) y manifiesto JSON (`manifest.json`, esquema 2 del manifiesto de políticas de microduck) |

## Arquitectura y entrenamiento

La política original es una red de dos capas ocultas de 256 neuronas que recibe un vector de observación de 61 dimensiones (incluyendo altura, velocidad y distancia, según la model card) y emite 14 acciones a 50 Hz. Primero se entrenó para caminar imitando el comportamiento de la red incluida en `dafrost22/microduck-rosscomp-hill-get-your-own-policy`; después se afinó para maximizar velocidad con PPO (Proximal Policy Optimization) sobre una réplica GPU de la física de la Arena.

El entrenamiento se realizó desde el repositorio `pollen-robotics/microduck_rl`, rama `denrakeiw-070`, commit `6c0b5d452`, exportado desde un checkout con cambios sin confirmar. El autor declara que el código se escribió con agentes de IA y que no se utilizó ningún recorrido grabado de dafrost22. Es importante señalar que la red entrenada no está incluida en el archivo: la Arena no proporciona altura, velocidad ni distancia a las entradas, de modo que el ONNX publicado reenvía los cinco recorridos grabados identificándolos por la pose inicial; para cualquier otra pose de salida entra en juego una red más antigua del mismo autor (`songkran-duck_6027`).

## Capacidades

- Generación de una marcha perpetua para el robot microduck (sin parada explícita: corre hasta que se le indique lo contrario).
- Control reactivo a 50 Hz con 61 observaciones de entrada y 14 acciones de salida.
- Reconocimiento de pose inicial para reproducir cinco recorridos de Arena grabados y acelerados mediante búsqueda propia.
- Normalización de observaciones integrada en `policy.onnx` (acepta observaciones en bruto).
- Carga directa en un slot de política mediante `robotctl policy load`.
- Uso como profesor: la model card autoriza explícitamente entrenar políticas propias a partir de ella.
- No dispone de tool calling, razonamiento multilingüe, visión, audio ni ninguna capacidad fuera del ámbito robótico.

## Casos de uso

- Evaluación en la Arena de microduck: cargar la política en un slot y medir los tiempos de los cinco puntos de salida oficiales, aprovechando que los recorridos publicados ya están acelerados con búsqueda.
- Referencia de línea base en experimentos de RL: usar esta política como punto de partida para comparar variantes de PPO o de arquitectura sobre la misma física.
- Entrenamiento con profesor: iniciar políticas propias desde esta entrada, tal como la model card permite sin condiciones.
- Reproducción determinista de recorridos: validar un pipeline de simulación comprobando que, con la misma pose inicial, el ONNX reproduce el recorrido esperado.
- Pruebas de integración de `robotctl` y del esquema 2 de manifiestos: el paquete incluye `policy.onnx` y `manifest.json`, útiles como artefacto de prueba de daemon y carga de slots.
- Remezclado de trayectorias: editar o empalmar los cinco recorridos grabados para generar variantes de exhibición, con la única condición voluntaria de renombrar el resultado como "DenRakEiw's Unpaid Intern".

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

El único dato cuantitativo presente en la model card es el tiempo de 0,733 s asociado a la entrada `gradient-ascent-v1-0733`, correspondiente a las cinco salidas oficiales; no se proporcionan métricas de recompensa, velocidad media, distancia ni comparativas con otros participantes.

## Requisitos de hardware

- VRAM estimada: no disponible; la red descrita (dos capas ocultas de 256 neuronas) es minúscula y el ONNX de reproducción no requiere GPU para ejecutarse.
- GPU recomendadas: cualquier GPU o incluso CPU para la inferencia de la política; para el reentrenamiento con PPO en réplica GPU de la física se necesita GPU con aceleración de simulación, modelo no especificado.
- Cabe en cualquier GPU de consumo e integrada: el cuello de botella es el control del robot a 50 Hz, no la memoria.
- Opciones de despliegue: `robotctl policy load` en el robot o daemon de microduck; el ONNX puede ejecutarse con ONNX Runtime en un pipeline de simulación propio.
- Latencia y throughput: no disponibles, más allá de la frecuencia nominal de control de 50 Hz.

## Comparativa con modelos similares

| Modelo | Tipo | Entrada/salida | Licencia | Estado |
|---|---|---|---|---|
| DenRakEiw/microduck-gradient-ascent-v1-0733 | Política RL replays + red antigua | 61 obs / 14 acciones a 50 Hz | No disponible | Publicado, 0 descargas |
| dafrost22/microduck-rosscomp-hill-get-your-own-policy | Política RL base | 61 obs / 14 acciones | No disponible | Modelo base del fine-tuning |
| songkran-duck_6027 (red propia del autor) | Política RL de respaldo | 61 obs / 14 acciones | No disponible | Usada para poses distintas a las cinco oficiales |

No hay datos de rendimiento publicados para realizar una comparación cuantitativa; la diferencia principal entre las tres es la política de origen y el conjunto de recorridos grabados.

## Limitaciones y advertencias

- Exclusiva de simulación: la propia model card advierte "simulation only, not for a real robot".
- El paquete no contiene la red entrenada. Solo reproduce cinco recorridos reconocidos por la pose inicial; fuera de esas pose, la marcha depende de una red más antigua del autor.
- Dependencia del entorno de la Arena: la red entrenada necesita altura, velocidad y distancia, datos que la Arena no facilita a las entradas, lo que motiva el enfoque de reproducción.
- Licencia no especificada: las etiquetas de Hugging Face indican "region:us" y no hay licencia; debe tratarse como uso comercial no verificado.
- Repositorio de 0,0 GB y exportación desde un checkout con cambios sin confirmar: la reproducibilidad del entrenamiento no está garantizada.
- Código escrito con agentes de IA, según declara el autor: conviene auditar cualquier reutilización.
- Restricción por honor: si se pulen, editan o empalman los recorridos publicados, el autor pide renombrar el resultado como "DenRakEiw's Unpaid Intern" (no vinculante).
- Sin idiomas ni capacidades generativas: no es aplicable a tareas de texto, código o visión.

## Enlaces

- [DenRakEiw/microduck-gradient-ascent-v1-0733 en Hugging Face](https://huggingface.co/DenRakEiw/microduck-gradient-ascent-v1-0733)
- [Modelo base: dafrost22/microduck-rosscomp-hill-get-your-own-policy](https://huggingface.co/dafrost22/microduck-rosscomp-hill-get-your-own-policy)
- [microduck en GitHub (pollen-robotics)](https://github.com/pollen-robotics/microduck)
- [Entrenamiento: pollen-robotics/microduck_rl, rama denrakeiw-070, commit 6c0b5d452](https://github.com/pollen-robotics/microduck_rl/tree/denrakeiw-070)
