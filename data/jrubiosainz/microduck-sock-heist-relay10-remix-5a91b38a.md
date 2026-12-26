# jrubiosainz/microduck-sock-heist-relay10-remix-5a91b38a

## Resumen

`microduck-sock-heist-relay10-remix-5a91b38a` es una política de control entrenada para la simulación Microduck Arena 6 m Sock Heist, publicada por el usuario jrubiosainz en Hugging Face bajo la librería `microduck` y el pipeline `robotics`. No es un modelo de lenguaje ni un controlador para robots físicos: es una política que reproduce acciones grabadas sobre los cinco arranques oficiales de la competición y que, según el propio autor, no tiene capacidad de caminar de forma general.

El modelo es un remix (fusión) de dos políticas preexistentes: `rumezhak/microduck-sock-heist-composite-v21` y `jrubiosainz/microduck-sock-heist-relay8-remix-5c16696a`. Su aportación propia consiste en una búsqueda que mejora en 5 ms los tiempos de los arranques 1 y 4 respecto a la política base, manteniendo tiempos idénticos en los arranques 2, 3 y 5. El resultado es un tiempo medio de 4,478 s.

Es relevante únicamente en el contexto de la Microduck Arena, un espacio de competición de políticas robóticas simuladas. El repositorio ocupa 0,0 GB, no tiene descargas ni likes, y no declara licencia ni idiomas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (política de acciones con búsqueda de vecino más cercano según la idea de a1rb4Ck/microduck-heist) |
| Parametros totales | No disponible |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos en ONNX) |
| Idiomas soportados | No disponible (no es un modelo de lenguaje) |
| Licencia | No disponible; el autor declara que las fuentes no declaran licencia y no se relicencia nada |
| Formato de pesos | ONNX (ejecutado con ONNX Runtime 1.24.4) |

## Arquitectura y entrenamiento

La model card no describe una arquitectura de red neuronal concreta. Sí indica que la política se ejecuta como grafo ONNX y que la idea de búsqueda por vecino más cercano («nearest-row lookup») sigue el enfoque de `a1rb4Ck/microduck-heist`. El archivo `NOTICE` fija cada fuente a su revisión exacta.

El entrenamiento o la optimización propia consiste en una búsqueda sobre los cinco arranques oficiales de la prueba Sock Heist. Los arranques 1 y 4 parten de `rumezhak/microduck-sock-heist-composite-v21` (que marcaba 4,305 s y 4,455 s respectivamente) y la búsqueda los reduce en 5 ms cada uno. Los arranques 2, 3 y 5 mantienen los tiempos de la fuente (4,785 s, 4,375 s y 4,480 s). No se documentan datos de entrenamiento, número de tokens, composición del dataset ni técnicas de RLHF o DPO, dado que no es un modelo de lenguaje.

## Capacidades

- Ejecución de una política de acciones sobre los cinco arranques oficiales de Microduck Arena 6 m Sock Heist.
- Reproducción determinista de acciones grabadas; el autor indica que repite los mismos tiempos y traza en ejecuciones repetidas.
- Inferencia en simulación mediante ONNX Runtime sobre Linux x86_64.
- No es un modelo de lenguaje: no genera texto, no hace razonamiento lingüístico, no soporta tool calling ni agentes.
- No tiene capacidad de visión, audio ni de caminar de forma general.
- No es un controlador válido para un robot real.

## Casos de uso

- Evaluación de políticas en la Microduck Arena: servir como entrada de referencia con tiempo medio verificado de 4,478 s en los cinco arranques oficiales, reproducible con el runner 5.
- Comparación de remixes: usar la tabla de tiempos por arranque de la model card para contrastar qué aporta cada búsqueda sobre la política base `sock-heist-composite-v21`.
- Reproducción de resultados de simulación: permitir a terceros validar el tiempo y la traza declarados con `x86-replay-receipt.json` y el SHA-256 de la política.
- Integración en pipelines de evaluación automática de la competición, ejecutando el ONNX con numpy 2.4.1, MuJoCo 3.10.0 y ONNX Runtime 1.24.4.
- Estudio de técnicas de búsqueda por vecino más cercano aplicadas a políticas de control, tomando esta entrada como caso concreto.
- Benchmark interno de infraestructura de simulación: comparar latencias y reproducibilidad entre máquinas Linux x86_64 usando los mismos arranques.
- No es adecuado para despliegue en robots reales, control de sistemas físicos ni tareas fuera de la simulación.

## Benchmarks y rendimiento

Resultados de la propia competición (tiempo por arranque, en segundos), medidos dos veces en Linux x86_64 con el runner 5 de la Arena (numpy 2.4.1, MuJoCo 3.10.0, ONNX Runtime 1.24.4):

| Arranque | Tiempo (s) | Origen |
|---|---:|---|
| 1 | 4,300 | Base `sock-heist-composite-v21` (4,305 s); búsqueda propia, 5 ms más rápido |
| 2 | 4,785 | Base `sock-heist-composite-v21`; mismo tiempo, cambiado por la búsqueda |
| 3 | 4,375 | Base `sock-heist-composite-v21`; mismo tiempo, cambiado por la búsqueda |
| 4 | 4,450 | Base `sock-heist-composite-v21` (4,455 s); búsqueda propia, 5 ms más rápido |
| 5 | 4,480 | Base `sock-heist-composite-v21`; mismo tiempo, cambiado por la búsqueda |
| **Media** | **4,478** | — |

No se han publicado resultados de benchmarks de propósito general (MMLU, HumanEval, GSM8K) porque el modelo no es de lenguaje. El SHA-256 de la política es `5a91b38a918c9ccdb9e83fab720e3d28fab80587ce6a76e1961d3bec3acdd8db`.

## Requisitos de hardware

- VRAM estimada: no disponible; el repositorio ocupa 0,0 GB y la ejecución es en CPU con ONNX Runtime.
- GPU recomendadas: no disponible; no se especifica requisito de aceleración.
- Compatibilidad con GPU de consumo: no disponible; el autor solo documenta ejecuciones en Linux x86_64 con numpy, MuJoCo y ONNX Runtime.
- Opciones de despliegue: ONNX Runtime 1.24.4 como backend de inferencia, con el runner 5 de la Arena.
- Latencia y throughput: no disponibles; la model card solo reporta tiempos de recorrido en segundos por arranque, no latencia por paso.

## Comparativa con modelos similares

| Modelo | Tipo | Tiempo medio (s) | Licencia | Disponibilidad |
|---|---|---:|---|---|
| `microduck-sock-heist-relay10-remix-5a91b38a` | Remix de políticas para Sock Heist | 4,478 | No disponible | Hugging Face, 0 descargas, 0 likes |
| `rumezhak/microduck-sock-heist-composite-v21` | Política base | No disponible en la información | No disponible | Hugging Face |
| `jrubiosainz/microduck-sock-heist-relay8-remix-5c16696a` | Remix previo de la misma serie | No disponible en la información | No disponible | Hugging Face |
| `a1rb4Ck/microduck-heist` | Idea de búsqueda por vecino más cercano | No disponible | No disponible | Hugging Face |

## Limitaciones y advertencias

- Solo simulación: el autor declara explícitamente que no es un controlador para un robot real.
- No es un caminante general: reproduce acciones grabadas en los cinco arranques oficiales y no generaliza a otros escenarios.
- Sin licencia declarada: la model card indica que las fuentes no declaran licencia, que no se relicencia trabajo ajeno (en referencia a los Hugging Face Terms of Service, «Your Content») y que no se consultó a los autores antes de publicar; si algún autor lo solicita, pide abrir una discusión.
- Sesgo de sobreajuste a la competición: los tiempos están medidos sobre los arranques oficiales, no sobre escenarios arbitrarios.
- No es un modelo de lenguaje: no tiene sesgos lingüísticos ni riesgo de alucinación textual, pero tampoco capacidades de texto, visión o razonamiento.
- Sin datos de parámetros, contexto ni cuantización, lo que limita evaluar costes de despliegue.
- Repositorio sin tracción (0 descargas, 0 likes) y con una sola página de documentación técnica; la validez depende de reproducir los resultados con el runner 5 y el SHA-256 indicado.
- El enlace de búsqueda web proporcionado (agregador de bridges de altcoins a Ethereum) no guarda relación con este modelo y no se usa como fuente.

## Enlaces

- Hugging Face: https://huggingface.co/jrubiosainz/microduck-sock-heist-relay10-remix-5a91b38a
- Modelo base 1: https://huggingface.co/rumezhak/microduck-sock-heist-composite-v21
- Modelo base 2: https://huggingface.co/jrubiosainz/microduck-sock-heist-relay8-remix-5c16696a
- Repositorio de referencia citado en la model card: https://huggingface.co/a1rb4Ck/microduck-heist
