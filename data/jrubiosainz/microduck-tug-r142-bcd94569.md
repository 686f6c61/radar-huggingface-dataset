# jrubiosainz/microduck-tug-r142-bcd94569

## Resumen

`jrubiosainz/microduck-tug-r142-bcd94569` es una política para el problema de Tug of War de Microduck Arena, un entorno de simulación robótica de código abierto. El modelo no controla un robot real: está entrenado y evaluado exclusivamente en el simulador MuJoCo utilizado por la Arena, y su único objetivo es maximizar la distancia (en centímetros) que consigue el agente en cinco combates de referencia (*rating bouts*) fijados por semilla.

El autor, `jrubiosainz`, lo construye como un *remix* que fusiona («merge») veinte checkpoints publicados por otros participantes (alinalabaz, DenRakEiw, rumezhak, alexhegit, GinDuck y el propio jrubiosainz) y añade una búsqueda local sobre las acciones de la parte final de cada combate. La política se exporta en formato ONNX y se valida mediante dos procesos independientes en el runner 5 de la Arena (numpy 2.4.1, MuJoCo 3.10.0, ONNX Runtime 1.24.4).

Su relevancia es acotada pero concreta: documenta de forma verificable el techo actual del leaderboard de la Arena (media de 169,007330 cm en las cinco semillas) e ilustra un método reproducible de ensamblaje de políticas y búsqueda de acciones restringida a la cola del episodio, con huella SHA-256 del checkpoint.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (política neuronal exportada a ONNX; estructura interna no detallada en la model card) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no hay indicios de arquitectura Mixture-of-Experts) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (se distribuye como policy en ONNX) |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | no disponible (los pesos declarados por el autor y las fuentes no declaran licencia; el componente de `alexhegit` es Apache-2.0) |
| Formato de pesos | ONNX (librería `microduck`, pipeline `robotics`) |

## Arquitectura y entrenamiento

La model card no describe la arquitectura interna de la red: se limita a indicar que la política está empaquetada en ONNX y que se ejecuta en el runner de Microduck Arena con numpy 2.4.1, MuJoCo 3.10.0 y ONNX Runtime 1.24.4. El checkpoint es el resultado de una fusión (*merge*) de veinte modelos base, entre ellos `microduck-tug-cup8-a66-g66-centre`, las series `git-pull-force-v16/v17/v17i/v17v/v17za`, las series `tug-rating-v7/v19/v20/v21/v22/v23/v45`, `tug-cup8`, `songkran-duck-tug14`, `microduck-tug-rocm` (alexhegit) y dos checkpoints ROCm del propio autor.

El entrenamiento no es convencional: cada *rating bout* parte del mejor resultado publicado para esa semilla y se aplica una búsqueda local que ajusta únicamente acciones cerca del final del combate (las primeras 26 acciones no se tocan). La búsqueda se acepta solo si la puntuación mejora al reproducirse sobre el código de la Arena. Desglose de las cinco semillas: la semilla 1 conserva 169,05878 cm ajustando 36 valores de acción; la semilla 2 queda sin cambios en 169,12681 cm; la semilla 3 mejora 0,000495 cm sobre `tug-rating-v23`; la semilla 4 mejora 0,000995 cm sobre `git-pull-force-v17i-169006`; y la semilla 5 mantiene 168,55799 cm con 23 acciones ajustadas.

## Capacidades

- Generación de acciones de control para la tarea Tug of War del entorno simulado Microduck Arena.
- Evaluación determinista por semilla: los cinco combates de rating reproducen exactamente los mismos resultados entre ejecuciones.
- Fusión de políticas heterogéneas: el checkpoint integra conocimiento de una veintena de políticas previas mediante *merge*.
- Búsqueda local de acciones en la fase final del episodio, con reproducción exacta en el simulador de la Arena.
- Exportación ONNX lista para inferencia en CPU x86_64 vía ONNX Runtime.
- Sin soporte de lenguaje natural, visión, audio, tool calling ni razonamiento multi-paso: la tarjeta no declara ninguna de estas capacidades.

## Casos de uso

- Evaluación reproducible en Microduck Arena: sirve como referencia verificable con SHA-256 (`bcd94569...269bbc`) y receipt `x86-replay-receipt.json` para que otros equipos comparen sus propias políticas contra el techo actual de 169,007330 cm de media.
- Benchmark de ensamblaje de políticas: permite estudiar qué gana fusionar veinte checkpoints frente a entrenar uno solo, comparando las ganancias por semilla (de 0,000495 a 0,000995 cm en las mejoras del autor).
- Investigación en optimización local de trayectorias: el método restringe la búsqueda a las acciones tras la acción 26, lo que lo hace ideal para probar algoritmos de refinamiento de extremo de episodio sin alterar la fase inicial.
- Curso o tutorial de simulación robótica: el modelo y su receipt ilustran paso a paso cómo validar una política en MuJoCo 3.10 con dos procesos independientes.
- Comparación de robustez entre ejecuciones deterministas: útil para comprobar la estabilidad numérica de ONNX Runtime 1.24.4 y numpy 2.4.1 sobre la misma red.
- Base para nuevos *remixes*: al publicarse todos los *bouts* fuente y sus puntuaciones, otros participantes pueden continuar la búsqueda desde aquí y medir la mejora marginal.
- Documentación de créditos y cadena de revisiones: `NOTICE` lista cada fuente con su revisión exacta, un caso práctico de trazabilidad procedural, legal y técnica al mismo tiempo.

## Benchmarks y rendimiento

Los únicos resultados disponibles son las puntuaciones de las cinco semillas de rating, no benchmarks públicos de ML.

| Bout | Distancia (cm) | Origen y cambio del autor |
|---|---|---|
| Seed 1 | 169,05878 | Base: `git-pull-force-v17za-169007` de DenRakEiw; misma puntuación, 36 acciones ajustadas |
| Seed 2 | 169,12681 | Base: `git-pull-force-v17v-169007` de DenRakEiw; sin cambios |
| Seed 3 | 168,82381 | Base: `tug-rating-v23` sobre `git-pull-force-v16-169004`; mejora de 0,000495 cm |
| Seed 4 | 169,46926 | Base: `git-pull-force-v17i-169006` de DenRakEiw; mejora de 0,000995 cm |
| Seed 5 | 168,55799 | Base: `tug-rating-v45` de alinalabaz; misma puntuación, 23 acciones ajustadas |
| **Media** | **169,007330** | — |

## Requisitos de hardware

- Inferencia en CPU: validada en Linux x86_64 con ONNX Runtime 1.24.4, numpy 2.4.1 y MuJoCo 3.10.0 (runner 5 de la Arena). No se indica GPU requerida.
- El tamaño del repo es 0,0 GB (según Hugging Face), lo que sugiere pesos muy pequeños que caben en cualquier GPU consumidora y en CPU.
- GPU recomendadas: no disponibles; al ser una política ONNX de simulación, no parece requerir tensor cores ni VRAM significativa.
- Despliegue: el paquete es un checkpoint `microduck` en ONNX; no se mencionan integraciones con vLLM, llama.cpp, Ollama o TGI (no aplican a este tipo de política).
- Latencia y throughput estimados: no disponibles; el único throughput medido es cualitativo (dos procesos independientes producen las mismas trazas).

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rating Tug of War | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `jrubiosainz/microduck-tug-r142-bcd94569` | no disponible | no aplica | Media 169,007330 cm (5 semillas) | no declarada | Hugging Face |
| `alinalabaz/microduck-tug-rating-v45` | no disponible | no aplica | Seed 5 = 168,55799 cm | no declarada | Hugging Face |
| `DenRakEiw/microduck-git-pull-force-v17za-169007` | no disponible | no aplica | Seed 1 = 169,05878 cm | no declarada | Hugging Face |
| `alexhegit/microduck-tug-rocm` | no disponible | no aplica | no disponible | Apache-2.0 | Hugging Face |

El modelo actual solo supera a sus antecesores en dos de las cinco semillas (3 y 4, por menos de 0,001 cm); en el resto replica exactamente la puntuación de la fuente. No hay diferencia medible en parámetros, contexto ni licencia entre ellos, porque la model card de este checkpoint no los declara.

## Limitaciones y advertencias

- Es un modelo exclusivamente de simulación: la model card afirma de forma explícita «Not a controller for a real robot». No debe usarse en un robot físico.
- Sobreajuste a la Arena: cada semilla se ajusta contra las métricas concretas y las semillas fijas del entorno; la ganancia de 0,000995 cm en la semilla 4 es minúscula y puede no generalizar a otras condiciones.
- Licencia sin declarar: las fuentes (salvo `alexhegit`) no declaran licencia y el autor indica que no pidió permiso antes de publicar. Un uso comercial o de redistribución puede ser problemático y depende de aceptación de los autores y de los términos de Hugging Face.
- Trazabilidad parcial de la arquitectura: no se detallan capas, número de parámetros, ni el proceso de entrenamiento original; el usuario debe confiar en el receipt de reproducción y la huella SHA-256 para verificar la integridad.
- Riesgo de obsolescencia: es un récord de leaderboard, sujeto a ser superado por cualquier política posterior; su valor como benchmark decae rápidamente.
- Sin idiomas, contexto, tool calling ni explicaciones: no es un modelo de lenguaje y no puede sustituir a un LLM en tareas discursivas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/jrubiosainz/microduck-tug-r142-bcd94569
- Microduck Arena (Space): https://huggingface.co/spaces/pollen-robotics/microduck-arena
- Modelo base directo y referencia de fusión: https://huggingface.co/jrubiosainz/microduck-tug-cup8-a66-g66-centre
- Fuente de la semilla 1: https://huggingface.co/DenRakEiw/microduck-git-pull-force-v17za-169007
- Fuente de la semilla 3: https://huggingface.co/alinalabaz/microduck-tug-rating-v23
- Fuente de la semilla 5: https://huggingface.co/alinalabaz/microduck-tug-rating-v45
- Fuente con licencia Apache-2.0: https://huggingface.co/alexhegit/microduck-tug-rocm
- Evidencias de reproducción (citado en la model card): `x86-replay-receipt.json` y `NOTICE` en el propio repositorio de Hugging Face
