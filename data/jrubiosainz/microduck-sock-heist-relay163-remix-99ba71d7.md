# jrubiosainz/microduck-sock-heist-relay163-remix-99ba71d7

## Resumen

`sock-heist-relay163-remix` es una política de control para robótica simulada publicada por `jrubiosainz` como participante en la competición Microduck Arena, prueba "6 m Sock Heist". No es un modelo de lenguaje ni un controlador para robots reales: es una red neuronal pequeña entrenada con aprendizaje por refuerzo (PPO) que genera acciones de locomoción en un simulador MuJoCo y se exporta en formato ONNX.

El modelo resulta de un "merge" o remix de tres políticas previas (`GinDuck/microduck-gin-sock-a01`, `dafrost22/microduck-rosscomp-sprint-get-your-own-policy` y `jrubiosainz/microduck-sock-heist-relay127-remix-1d15eb21`), aunque la mayor parte del recorrido de las seeds 2 a 5 proviene de una política propia entrenada por el autor: una red de dos capas ocultas de 256 unidades que observa altura, velocidad y distancia, además de las observaciones estándar del simulador.

Su relevancia es acotada pero útil para la comunidad de robótica simulada: documenta un flujo completo de entrenamiento por RL (caminar, esprintar en 2 m y ejecutar la secuencia completa de la prueba), con tiempos verificables y un recibo de reproducción (`x86-replay-receipt.json`) que permite auditar los resultados. El modelo ocupa 0.0 GB en el repositorio, tiene 0 descargas y 0 likes en el momento de la consulta, y su licencia no está declarada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal fully-connected con dos capas ocultas de 256 unidades (política de RL, PPO) |
| Parametros totales | No disponible (la model card solo indica "two hidden layers of 256") |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (política de control, no modelo de lenguaje) |
| Tipos de cuantizacion | No disponible (exportación en ONNX; no se documentan cuantizaciones) |
| Idiomas soportados | No disponibles (no es un modelo de texto) |
| Licencia | No disponible (los autores fuente no declaran licencia; no se relicencia) |
| Formato de pesos | ONNX (biblioteca `microduck`, pipeline `robotics`) |

## Arquitectura y entrenamiento

La política es una red feed-forward con dos capas ocultas de 256 unidades. A diferencia de las políticas base, añade a las observaciones del simulador la altura, la velocidad y la distancia, lo que explica su capacidad para regular la marcha y ajustar tiempos. El entrenamiento se realizó con PPO en una copia exacta del simulador de la Arena, sobre los cinco puntos de inicio oficiales.

El currículo de entrenamiento tuvo tres fases: primero imitación del comportamiento de la red incluida por `dafrost22` en `rosscomp-sprint-get-your-own-policy`; después optimización de velocidad en el Sprint plano de 2 m; y por último la secuencia completa de la prueba Sock Heist: carrera hasta la luz roja, parada, espera dentro del círculo y carrera hasta la meta. Posteriormente, las seeds 2 a 5 se grabaron y se aceleraron mediante una búsqueda propia del autor. La seed 1 procede de `GinDuck/microduck-gin-sock-a01` sin modificaciones. El autor declara explícitamente que no se ha usado ninguna carrera grabada de `dafrost22`, ni entera ni en parte.

## Capacidades

- Locomoción bípeda simulada en MuJoCo sobre los cinco puntos de inicio oficiales de la prueba Sock Heist.
- Ejecución de la secuencia completa de la prueba: esprintar, frenar en la luz roja, esperar en el círculo y volver a esprintar hasta la meta.
- Reproducción determinista de acciones grabadas ("replays recorded actions"), lo que permite verificar tiempos y trazas.
- Observación ampliada con altura, velocidad y distancia para regular la marcha.
- Exportación a ONNX para ejecución con ONNX Runtime (probado con la versión 1.24.4).
- Compatibilidad con el runner de la Arena versión 5 (numpy 2.4.1, MuJoCo 3.10.0).
- No es un caminante general: no se ha validado fuera de los cinco puntos de inicio oficiales ni en entornos distintos del simulador.

## Casos de uso

- Evaluación comparativa en la Microduck Arena: la política sirve como entrada reproducible para medir tiempos en la prueba Sock Heist, con un recibo JSON que fija el hash SHA-256 (`99ba71d7...`) y la versión exacta del runner.
- Reproducción de resultados de investigación: el recibo `x86-replay-receipt.json` y las instrucciones de entorno permiten a otro equipo replicar los 4.252 s de media en Linux x86_64 y auditar la variabilidad entre ejecuciones.
- Línea base para entrenamiento por RL: la red de dos capas de 256 unidades y el currículo descrito (caminar, esprintar, secuencia completa) sirven como punto de partida para quien quiera continuar el entrenamiento con PPO en el mismo simulador.
- Estudio de técnicas de "merge" de políticas: el repositorio documenta qué seeds provienen de qué autor y qué parte es trabajo propio, lo que lo convierte en un caso de trazabilidad de créditos en políticas fusionadas.
- Benchmark de exportación ONNX para control robótico: permite medir latencia de inferencia en ONNX Runtime con un modelo pequeño, útil para comparar backends de ejecución en simuladores.
- Docencia de aprendizaje por refuerzo aplicado a locomoción: el código y la descripción del currículo ilustran cómo pasar de imitación de una política existente a optimización de una tarea compuesta con fases de parada y espera.

## Benchmarks y rendimiento

Tiempos publicados por el autor para la prueba Sock Heist (medidos dos veces en Linux x86_64 con el runner 5 de la Arena: numpy 2.4.1, MuJoCo 3.10.0, ONNX Runtime 1.24.4):

| Seed | Tiempo (s) | Origen |
|---|---:|---|
| 1 | 4.135 | `GinDuck/microduck-gin-sock-a01` (sin cambios) |
| 2 | 4.560 | Política propia grabada y acelerada por búsqueda, incluida la salida |
| 3 | 4.145 | Política propia grabada y acelerada por búsqueda, incluida la salida |
| 4 | 4.185 | Política propia grabada y acelerada por búsqueda, incluida la salida |
| 5 | 4.235 | Política propia grabada y acelerada por búsqueda, incluida la salida |

Media: 4.252 s. No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la información disponible, y no aplican dado que no es un modelo de lenguaje.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; el repositorio ocupa 0.0 GB y la red (dos capas de 256 unidades) es de tamaño reducido, por lo que cabe en cualquier GPU consumer y probablemente en CPU.
- GPU recomendadas: no se especifican; el autor solo reporta ejecución en Linux x86_64 con ONNX Runtime 1.24.4 y MuJoCo 3.10.0.
- ¿Cabe en GPU consumer? Sí, por el tamaño declarado del repositorio y la arquitectura; no se indica un modelo de GPU concreto.
- Opciones de despliegue: ONNX Runtime (versión probada 1.24.4) con el runner 5 de la Arena; biblioteca `microduck`. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles. El único dato temporal es el tiempo de completar la prueba (4.135–4.560 s por seed, media 4.252 s), que incluye la simulación física y no solo la inferencia.
- Requisitos de software: numpy 2.4.1, MuJoCo 3.10.0 y ONNX Runtime 1.24.4, según el recibo de reproducción.

## Comparativa con modelos similares

| Modelo | Tipo | Tiempo en Sock Heist | Licencia | Disponibilidad |
|---|---|---|---|---|
| `jrubiosainz/microduck-sock-heist-relay163-remix-99ba71d7` | Política RL + replay, ONNX | 4.252 s de media (5 seeds) | No disponible | Hugging Face, 0 descargas |
| `GinDuck/microduck-gin-sock-a01` | Política base (seed 1 sin cambios) | 4.135 s en seed 1 | No disponible | Hugging Face |
| `dafrost22/microduck-rosscomp-sprint-get-your-own-policy` | Política base (red incluida, no usada como replay) | No disponible | No disponible (su card pide no copiar ni editar sus carreras) | Hugging Face |
| `jrubiosainz/microduck-sock-heist-relay127-remix-1d15eb21` | Remix previo del mismo autor | No disponible | No disponible | Hugging Face |

No se han encontrado otros modelos comparables con datos públicos de tiempos en la información proporcionada.

## Limitaciones y advertencias

- Solo simulación: el autor advierte explícitamente de que no es un controlador para un robot real.
- No es un caminante general: reproduce acciones grabadas en los cinco puntos de inicio oficiales de la prueba y no se ha validado en otros entornos ni perturbaciones.
- La seed 1 no es trabajo propio; proviene de `GinDuck/microduck-gin-sock-a01` y su crédito corresponde a sus autores.
- Licencias no declaradas: los modelos fuente no especifican licencia y el autor no relicencia su trabajo; el uso comercial queda, por tanto, sin cobertura legal clara y podría requerir contacto con los autores.
- El autor no pidió permiso a los autores de las políticas base antes de publicar el remix; si alguno objetara, el modelo podría retirarse.
- Riesgo de sobreajuste a las condiciones exactas del simulador y del runner 5 (numpy 2.4.1, MuJoCo 3.10.0, ONNX Runtime 1.24.4); cambios de versión podrían alterar los tiempos o invalidar los replays.
- Los tiempos se midieron dos veces en Linux x86_64; no hay datos de reproducibilidad en otras plataformas.
- Sesgos o riesgos de alucinación: no aplican en el sentido habitual, al no ser un modelo generativo de texto; el riesgo análogo es la dependencia excesiva de las condiciones de entrenamiento y de la búsqueda de aceleración sobre las seeds grabadas.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/jrubiosainz/microduck-sock-heist-relay163-remix-99ba71d7
- Modelo base 1: https://huggingface.co/GinDuck/microduck-gin-sock-a01
- Modelo base 2: https://huggingface.co/dafrost22/microduck-rosscomp-sprint-get-your-own-policy
- Modelo base 3: https://huggingface.co/jrubiosainz/microduck-sock-heist-relay127-remix-1d15eb21
- Referencia citada por el autor: https://huggingface.co/a1rb4Ck/microduck-heist
- Archivos mencionados en la model card (sin URL directa): `x86-replay-receipt.json`, `CREDITS`, `NOTICE`
