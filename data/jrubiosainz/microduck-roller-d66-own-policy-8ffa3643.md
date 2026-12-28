# jrubiosainz/microduck-roller-d66-own-policy-8ffa3643

## Resumen

microduck-roller-d66-own-policy-8ffa3643 es un artefacto de política para robótica publicado por el usuario jrubiosainz en Hugging Face, etiquetado como `microduck-policy` y `microduck-arena`, y pensado exclusivamente como una inscripción para la prueba Microduck Arena 2 m Roller Sprint. No es un modelo de lenguaje ni una política general para un robot real: es una red neuronal pequeña que consume observaciones (incluidas altura, velocidad y distancia) y genera acciones motrices, con dos capas ocultas de 256 neuronas.

El autor la entrenó con aprendizaje por refuerzo (PPO) en una copia exacta del simulador de la Arena, sobre los cinco puntos de inicio oficiales del sprint. El entrenamiento se hizo en dos fases: primero la red aprendió a patinar imitando el estilo de la red lamada `microduck-roller-2m` de a1rb4Ck (licencia Apache-2.0), y después se optimizó la velocidad. El repositorio contiene no la política activa, sino las acciones grabadas por esa política en los cinco arranques oficiales, posteriormente optimizadas mediante una búsqueda propia que mejora también el arranque inicial.

Su relevancia radica en que ilustra un flujo de trabajo muy concreto de IA aplicada a robótica: entrenamiento RL en simulación (MuJoCo), empaquetado en ONNX para inferencia con ONNX Runtime y evaluación reproducible con un runner versionado (numpy 2.4.1, MuJoCo 3.10.0, ONNX Runtime 1.24.4). El tiempo medio reportado en los cinco arranques es de 0,830 s, verificado por el propio autor en Linux x86_64. El tamaño del repositorio es de 0,0 GB, consistente con un artefacto muy pequeño, y no se declara licencia ni idiomas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal feedforward para control de política (PPO), dos capas ocultas de 256 unidades; observaciones de estado con altura, velocidad y distancia |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible (no es un modelo de lenguaje; entrada basada en observaciones del simulador) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (pipeline de robótica, sin procesamiento de lenguaje) |
| Licencia | no disponible (la model card declara que las fuentes no están relicenciadas y que `microduck-roller-2m` de a1rb4Ck es Apache-2.0) |
| Formato de pesos | ONNX (biblioteca `microduck`, runtime ONNX Runtime 1.24.4) |

## Arquitectura y entrenamiento

La política es una red neuronal pequeña de dos capas ocultas con 256 neuronas cada una, entrenada mediante PPO en una réplica exacta del simulador de la Microduck Arena. La observación incluye no solo la cinemática típica de un controlador de patinaje, sino también altura, velocidad y distancia. El autor indica que el entrenamiento siguió dos fases: una primera fase en la que la red aprendió un estilo de patinaje similar al de la red incluida en `a1rb4Ck/microduck-roller-2m` (Apache-2.0), y una segunda fase centrada en maximizar la velocidad. No se detalla el número de pasos de entrenamiento, el tamaño del dataset ni la composición de las recompensas.

Hay que subrayar un matiz importante: el archivo publicado no incrusta la política. Según la model card, la política necesita velocidad y altura que la Arena no proporciona a las inscripciones, por lo que el repositorio reproduce acciones grabadas de la política en los cinco arranques oficiales, optimizadas a posteriori mediante una búsqueda propia que también mejora el inicio. El autor cita como inspiración la búsqueda de fila más cercana de `a1rb4Ck/microduck-heist` y registra un rigor de reproducibilidad inusual: SHA-256 de la política `8ffa36439560d94e64f1f22f17b433e240f63bc2e3da61b9b212545f18304f9b`, medición repetida en Linux x86_64 con el runner 5 de la Arena y un archivo `x86-replay-receipt.json`.

## Capacidades

- Control motriz en simulación: genera comandos de patinaje para el cuerpo roller de Microduck en los cinco puntos de inicio oficiales del sprint de 2 m.
- Percepción de estado ampliada: consume altura, velocidad y distancia, además de las observaciones estándar que la Arena expone a las entradas.
- Ejecución determinista reproducible: las acciones grabadas se reproducen con el runner y las versiones de biblioteca indicadas.
- Formato ONNX listo para ONNX Runtime, sin dependencias de frameworks de entrenamiento en inferencia.
- No incluye: generación de texto, razonamiento, código, matemáticas, visión, audio, tool calling, capacidades de agente, multilingüismo ni modo de razonamiento. Es un artefacto específico de una competición de robótica.
- No es un caminante ni un controlador general: la propia model card lo declara un reproductor de acciones grabadas en los cinco arranques oficiales.

## Casos de uso

- Reproducción de una inscripción en la Microduck Arena: sirve para que cualquier evaluador verifique el tiempo declarado de 0,830 s de media con el runner 5 y las versiones exactas de numpy, MuJoCo y ONNX Runtime, comparando trazas y tiempos contra `x86-replay-receipt.json`.
- Línea base de referencia en robótica con RL simulado: la red de dos capas de 256 unidades y el pipeline PPO sobre MuJoCo constituyen un ejemplo de coste computacional mínimo para comparar hiperparámetros y estrategias de recompensa en un simulador acotado.
- Estudio de imitación de estilo: el flujo incrementar de imitar a una red existente (`a1rb4Ck/microduck-roller-2m`) y después optimizar la velocidad es un caso didáctico de currículum de entrenamiento en RL aplicado a locomoción.
- Optimización post-entrenamiento de trayectorias grabadas: la técnica de búsqueda aplicada sobre las acciones de la política, que mejora incluso el arranque inicial, es aplicable como post-proceso a cualquier política de simulación cuyas acciones queden grabadas.
- Empaquetado ONNX para inferencia reproducible: el repositorio documenta versiones exactas de runtime, lo que lo convierte en un ejemplo de gestión de dependencias en artefactos de robótica.
- Benchmarking adversarial de redes neuronales pequeñas: con cinco tiempos entre 0,820 s y 0,840 s (semillas 1 a 5), el artefacto permite estudiar sensibilidad a la semilla inicial en políticas aprendidas.
- Auditoría de licencias y atribución en repositorios de terceros: la model card detalla los créditos y las revisiones pinneadas en `NOTICE`, lo que lo hace útil como ejemplo de trazabilidad de procedencia cuando se reutilizan redes ajenas.

## Benchmarks y rendimiento

| Semilla | Tiempo (s) | Origen |
|---|---:|---|
| 1 | 0,820 | política propia, grabada y mejorada por búsqueda propia (arranque incluido) |
| 2 | 0,825 | política propia, grabada y mejorada por búsqueda propia (arranque incluido) |
| 3 | 0,835 | política propia, grabada y mejorada por búsqueda propia (arranque incluido) |
| 4 | 0,840 | política propia, grabada y mejorada por búsqueda propia (arranque incluido) |
| 5 | 0,830 | política propia, grabada y mejorada por búsqueda propia (arranque incluido) |
| Media | 0,830 | medición repetida dos veces en Linux x86_64 con el runner 5 de la Arena |

No se han publicado resultados de benchmarks de modelos de lenguaje (MMLU, HumanEval, GSM8K u otros) en la información disponible, por tratarse de un artefacto de control robótico en simulación. Tampoco se declara una comparación medida frente a las inscripciones de las que procede la línea o frente a `microduck-roller-2m`.

## Requisitos de hardware

- VRAM estimada: no disponible en la documentación. Por la arquitectura declarada (dos capas ocultas de 256 unidades) y el tamaño de repositorio de 0,0 GB, el modelo es muy pequeño y cabe sobradamente en memoria de CPU y en cualquier GPU consumer.
- GPU recomendadas: no se especifica ninguna. La medición de referencia se realizó en Linux x86_64, sin indicar la GPU empleada; el stack declarado (numpy, MuJoCo, ONNX Runtime) funciona en CPU.
- GPU consumer: previsiblemente compatible con cualquier tarjeta que ejecute ONNX Runtime, pero no hay datos oficiales de VRAM ni de latencia por dispositivo.
- Opciones de despliegue: ONNX Runtime 1.24.4 con MuJoCo 3.10.0 y numpy 2.4.1 para la reproducción; la etiqueta de biblioteca es `microduck` y el pipeline `robotics`. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de artefacto.
- Latencia y throughput: no disponibles más allá del tiempo por episodio de la competición (media de 0,830 s en los cinco arranques medidos en Linux x86_64).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| jrubiosainz/microduck-roller-d66-own-policy-8ffa3643 | no disponible (dos capas ocultas de 256) | no aplica | Media 0,830 s en cinco arranques oficiales (simulación) | no disponible | Correos en Hugging Face, artilugio ONNX |
| a1rb4Ck/microduck-roller-2m | no disponible | no aplica | no disponible comparativa | Apache-2.0 | Hugging Face, modelo base del fine-tuning |
| a1rb4Ck/microduck-heist | no disponible | no aplica | no disponible | no disponible (declara no relicenciar terceros) | Hugging Face; citado como inspiración del enfoque de búsqueda por fila más cercana |

No se dispone de más modelos comparables en la información proporcionada. La comparación directa de rendimiento entre estas entradas no está publicada, por lo que no se puede afirmar cuál es más rápida.

## Limitaciones y advertencias

- Solo simulación: la model card es explícita en que este artefacto no es un controlador para un robot real y que está destinado únicamente al simulador de la Microduck Arena.
- No es un caminante general: solo reproduce acciones en los cinco arranques oficiales de la competición; fuera de ellos no hay garantía de comportamiento.
- No incrusta la política real: el archivo contiene acciones grabadas y optimizadas por búsqueda, porque la política requiere altura y velocidad que la Arena no facilita a las inscripciones. Cualquier uso fuera de este protocolo de reproducción invalida los tiempos declarados.
- Sensibilidad a la versión del runtime: los resultados (0,830 s de media) están medidos con numpy 2.4.1, MuJoCo 3.10.0 y ONNX Runtime 1.24.4; otras versiones pueden alterar tiempos y trazas.
- Licencia no especificada en el repositorio: aunque `microduck-roller-2m` de a1rb4Ck es Apache-2.0, el autor declara que las demás fuentes no tienen licencia y no se relicencian, por lo que el uso comercial del artefacto no está aclarado. Debe consultarse `NOTICE` y `CREDITS`.
- Reproducibilidad verificable pero de autor: las mediciones han sido realizadas y publicadas por el propio autor, sin proceso independiente de evaluación.
- Sin datos de sesgos, idiomas ni alucinación porque el artefacto no procesa texto y no hay componentes de lenguaje.
- Antes de cualquier uso derivado, el autor solicita abrir una discusión si algún autor de las fuentes originales manifesta objeción, lo que introduce una incertidumbre adicional sobre su estado legal.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/jrubiosainz/microduck-roller-d66-own-policy-8ffa3643
- Modelo base (a1rb4Ck/microduck-roller-2m): https://huggingface.co/a1rb4Ck/microduck-roller-2m
- Repositorio inspirador (a1rb4Ck/microduck-heist): https://huggingface.co/a1rb4Ck/microduck-heist
- Créditos y avisos del autor: archivos `CREDITS` y `NOTICE` en el repositorio del modelo
- Recibo de reproducción x86_64: `x86-replay-receipt.json` en el repositorio del modelo
- Grafo de cosas: no disponible
- Página de la Microduck Arena: no disponible
- Blog o paper: no disponible
