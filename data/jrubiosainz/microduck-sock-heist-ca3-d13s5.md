# jrubiosainz/microduck-sock-heist-ca3-d13s5

## Resumen

microduck-sock-heist-ca3-d13s5 es una política de control para el entorno de simulación Microduck Arena, concretamente para la prueba "6 m Sock Heist". Lo publica el usuario jrubiosainz y no es un modelo neuronal: es un artefacto ONNX que implementa una búsqueda exacta sobre una tabla de observaciones y acciones grabadas previamente. Recibe 61 observaciones como entrada y devuelve 14 acciones, con una tabla interna de 2088 registros de observación (solo las dimensiones 0-47; las 13 dimensiones de comando 48-60 se ignoran). Cada llamada devuelve la acción asociada a la observación grabada más cercana según distancia L-infinity, sin mecanismo de respaldo.

El modelo es un remix de las políticas publicadas por otros participantes: los seeds 1-4 reproducen sin cambios las cintas de rumezhak/microduck-sock-heist-composite-v14, y el seed 5 reutiliza la cinta de alinalabaz/microduck-sock-heist-tape-v3 (construida a su vez sobre GinDuck/microduck-gin-sock-d12) con una búsqueda adicional de las últimas 60 filas de control. El resultado medido es una media de 4,753 s en el evaluador oficial, con los cinco seeds completados.

Es relevante como ejemplo de optimización de políticas por búsqueda directa sobre cintas registradas en lugar de entrenamiento neuronal, y como entrada en una competición de robótica simulada. No es un controlador para un robot real y no declara licencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Tabla de búsqueda exacta sobre observaciones grabadas, implementada como grafo ONNX (sin red neuronal) |
| Parametros totales | No aplica (sin pesos neuronales; tabla de 2088 observaciones de 48 dimensiones) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (entrada fija de 61 observaciones, salida de 14 acciones) |
| Tipos de cuantizacion | No disponible (no procede; el artefacto es un grafo ONNX determinista) |
| Idiomas soportados | No disponible (no es un modelo de lenguaje) |
| Licencia | No disponible (el autor no declara licencia y no otorga derechos sobre las cintas de terceros) |
| Formato de pesos | ONNX (policy.onnx), acompañado de x86-replay-receipt.json y policy.onnx.build.json |

## Arquitectura y entrenamiento

El artefacto no contiene red neuronal. El grafo ONNX, construido con onnx.helper por el propio autor, implementa una búsqueda de vecino más cercano en distancia L-infinity sobre una tabla de 2088 observaciones registradas (dimensiones 0-47) y devuelve la acción de cinta correspondiente a la observación más próxima. Las observaciones se obtuvieron reproduciendo las cinco cintas en bucle abierto a través del runner oficial de la Arena (versión 5) en x86-64, y repitiendo la reproducción en arm64 para que las ejecuciones locales en Mac sigan las cintas. No hay entrenamiento por gradiente, RLHF ni ajuste supervisado en el sentido habitual.

La innovación está en la construcción de las cintas. Los seeds 1-4 son copias literales de composite-v14 de rumezhak. El seed 5 parte de la cinta de tape-v3 de alinalabaz (264 filas): las filas 0-203 se mantienen, y las filas 204-263 se rebuscaron en dos rondas con CMA-ES separable sobre un réplica exacta del evaluador oficial. La primera ronda optimizó las filas 204-263 (12 nudos suaves, sigma inicial 0,008), bajando de 4,775 s a 4,770 s. La segunda optimizó directamente las 40 filas de control crudas 224-263 desde instantáneas x86 exactas (sigma inicial 0,001-0,006, con protección de postura: rotación al frente más cercano ≤ 14 grados y múltiples reinicios), bajando de 4,770 s a 4,765 s. Las filas 0-25 (el asentamiento) no se modifican en ningún seed y la cinta nunca se perturbó durante un semáforo en rojo.

## Capacidades

- Control de política en el entorno simulado Microduck Arena, prueba "6 m Sock Heist", con entrada de 61 observaciones y salida de 14 acciones.
- Reproducción determinista de cinco cintas en bucle abierto, con resultados bit-idénticos entre procesos separados.
- Búsqueda exacta por vecino más cercano (L-infinity) sobre 2088 observaciones grabadas, sin respaldo si la observación no coincide con la tabla.
- Funcionamiento en x86-64 y arm64 (replays registrados en ambas arquitecturas).
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni capacidades multilingües: no es un modelo de lenguaje.
- No dispone de modo thinking, visión ni audio.

## Casos de uso

- Evaluación de políticas en Microduck Arena: se carga policy.onnx con el runner oficial y se ejecuta arena.evaluate.evaluate(load_event('sock-heist-6m'), load_policy(policy.onnx)) para obtener la media de tiempo de los cinco seeds.
- Reproducción de resultados de competición: los ficheros x86-replay-receipt.json y policy.onnx.build.json permiten verificar que la media de 4,753 s es reproducible en dos procesos separados con resultados bit-idénticos.
- Estudio de optimización por búsqueda directa: sirve como referencia metodológica para aplicar CMA-ES separable sobre filas de control de una cinta, con protección de postura y reinicios múltiples.
- Comparación de arquitecturas de política: al no contener red neuronal, permite contrastar el rendimiento de una tabla de búsqueda exacta frente a políticas neuronales en el mismo entorno simulado.
- Validación cruzada x86-64/arm64: útil para comprobar que una política de cinta se comporta igual en Linux x86-64 y en Mac arm64 dentro del runner v5.
- Docencia sobre artefactos ONNX: el grafo construido con onnx.helper y la tabla de 2088×48 constituyen un ejemplo mínimo y auditable de un modelo ONNX determinista sin pesos entrenados.

## Benchmarks y rendimiento

Evaluador oficial, arena.evaluate.evaluate(load_event('sock-heist-6m'), load_policy(policy.onnx)), x86-64 Linux, runner v5, numpy 2.4.1, MuJoCo 3.10.0, onnxruntime 1.24.4, dos procesos separados, bit-idénticos:

| Metrica | Valor |
|---|---|
| Tiempo medio (5 seeds) | 4,753 s |
| Seed 1 | 4,610 s |
| Seed 2 | 5,065 s |
| Seed 3 | 4,650 s |
| Seed 4 | 4,675 s |
| Seed 5 | 4,765 s |
| Seeds completados | 5/5 |
| command_vx | 0,2 |

No se han publicado otros resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: no aplica; el artefacto es un grafo ONNX con una tabla de 2088×48 valores, de tamaño despreciable (el repositorio ocupa 0,0 GB).
- GPU recomendadas: no requiere GPU; la inferencia se ejecuta con onnxruntime sobre CPU.
- Cabe en cualquier GPU de consumo y en CPU sin problema, dado el tamaño mínimo del artefacto.
- Opciones de despliegue: onnxruntime (versión 1.24.4 en la medición oficial) junto con el runner oficial de microduck-arena (versión 5) y MuJoCo 3.10.0.
- Latencia y throughput: no se publican cifras de latencia; el coste dominante es la simulación MuJoCo del entorno, no la inferencia de la política.

## Comparativa con modelos similares

| Modelo | Tipo | Contexto/entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| microduck-sock-heist-ca3-d13s5 | Tabla de búsqueda ONNX | 61 observaciones → 14 acciones | 4,753 s de media (5 seeds) | No disponible | Hugging Face |
| rumezhak/microduck-sock-heist-composite-v14 | Política de cinta (fuente de seeds 1-4) | No disponible | No disponible en esta ficha | No disponible | Hugging Face |
| alinalabaz/microduck-sock-heist-tape-v3 | Política de cinta (fuente del seed 5) | No disponible | 4,775 s en seed 5 (4,770 s con tape-v4) | No disponible | Hugging Face |
| GinDuck/microduck-gin-sock-d12 | Política de cinta (base de tape-v3) | No disponible | No disponible en esta ficha | No disponible | Hugging Face |
| a1rb4Ck/microduck-heist | Política con búsqueda por vecino más cercano | No disponible | No disponible | Apache-2.0 | Hugging Face |

## Limitaciones y advertencias

- Solo simulación: no es un controlador para un robot real y no debe usarse fuera de Microduck Arena.
- Sin red neuronal ni generalización: la búsqueda exacta L-infinity no tiene respaldo; si la observación no está en la tabla, el comportamiento no está garantizado.
- Dependencia de las cintas de terceros: los seeds 1-4 son copias literales de composite-v14 de rumezhak y el seed 5 reutiliza la cinta de alinalabaz; el autor no declara licencia y no otorga derechos sobre estas cintas, por lo que el uso comercial queda sin base legal clara.
- Riesgo de retirada: el autor se compromete a retirar el repositorio si algún autor original objeta su uso.
- Dependencia de versiones: los resultados están medidos con runner v5, numpy 2.4.1, MuJoCo 3.10.0 y onnxruntime 1.24.4; otras versiones pueden alterar los tiempos.
- Diferencia mínima con la mejor entrada pública: la ventaja del seed 5 es de 5 ms (4,775 s a 4,765 s), un margen frágil ante cualquier cambio del evaluador.
- Sin datos de sesgos, alucinación o limitaciones idiomáticas: no aplican a un artefacto de control no lingüístico.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/jrubiosainz/microduck-sock-heist-ca3-d13s5
- Microduck Arena (Space): https://huggingface.co/spaces/pollen-robotics/microduck-arena
- rumezhak/microduck-sock-heist-composite-v14: https://huggingface.co/rumezhak/microduck-sock-heist-composite-v14
- alinalabaz/microduck-sock-heist-tape-v3: https://huggingface.co/alinalabaz/microduck-sock-heist-tape-v3
- GinDuck/microduck-gin-sock-d12: https://huggingface.co/GinDuck/microduck-gin-sock-d12
- a1rb4Ck/microduck-heist: https://huggingface.co/a1rb4Ck/microduck-heist
