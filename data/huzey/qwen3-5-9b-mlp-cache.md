# huzey/Qwen3.5-9B-MLP-Cache

## Resumen

MLP Cache para Qwen3.5-9B es un conjunto de routers entrenados y tablas de predictores que permiten sustituir parte de las llamadas a las capas MLP de un Transformer congelado por predictores locales ligeros. Lo publica el usuario huzey en Hugging Face como adaptador sobre el modelo base Qwen/Qwen3.5-9B, sin modificar los pesos originales del modelo. El problema que aborda es el coste computacional de la inferencia: si la entrada de una MLP cae en una region que la cache ya ha visto, un predictor responde en su lugar; en caso contrario, se ejecuta la MLP original.

El paquete incluye routers para las 32 capas del modelo base (con 64 routers compartidos), dos conjuntos de tablas con distintos presupuestos de error (cache_1gib con tau = 0.001 y cache_4gib con tau = 0.003) y el codigo instalable necesario para adjuntar la cache al modelo. Es relevante porque propone una via de aceleracion de inferencia sin reentrenamiento ni cambio de pesos, aplicable a un modelo multimodal de 9B parametros con pipeline image-text-to-text.

La informacion disponible no detalla la arquitectura interna del modelo base Qwen3.5-9B ni sus datos de entrenamiento; la ficha se centra en lo que documenta el autor sobre el mecanismo de cache y sus resultados reportados en el paper asociado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer congelado (Qwen3.5-9B) con cache de MLP basada en routers y predictores locales; 32 capas, 64 routers compartidos |
| Parametros totales | no disponible (modelo base de 9B segun su denominacion) |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Predictores almacenados en INT8; no se documentan otras cuantizaciones |
| Idiomas soportados | no disponible |
| Licencia | MIT (codigo, routers y tablas); el modelo base y los datasets mantienen sus propias licencias |
| Formato de pesos | payload.bin (predictores INT8), control.npz, manifest.json, routers por capa; bundle de codigo instalable en code/ |

## Arquitectura y entrenamiento

El mecanismo consiste en una cache adjunta a un Transformer congelado. Para cada capa cacheada, un router decide si la entrada de la MLP cae en una region conocida; si es asi, un predictor local (almacenado en INT8) genera la salida en lugar de la MLP, y si no, se ejecuta la MLP original. Los pesos del modelo base no se alteran. Cada conjunto de tablas cubre las 32 capas y comparte los mismos 64 routers. Por defecto, las capas 0, 1, 3 y 31 quedan sin cache, tal como se describe en el paper, y el usuario puede seleccionar otras capas con el parametro `--layers`.

Las tablas se construyeron para la revision del modelo base `c202236235762e1c871ad0ccb60c8ee5ba337b9a`. El paquete incluye dos presupuestos: cache_1gib (tau = 0.001, 17.77 GiB de memoria de predictores, 21.5 GiB de descarga) y cache_4gib (tau = 0.003, 96.36 GiB de memoria de predictores, 111.6 GiB de descarga). El codigo se probo con PyTorch 2.13 y Transformers 5.12; con versiones mas recientes (PyTorch 2.15 y Transformers 5.22) el recuento total de aciertos vario un 0.2% en 30 preguntas. La seleccion de capas del paper se realizo con una busqueda separada que no se incluye en el bundle.

## Capacidades

- Generacion de texto y respuesta a preguntas sobre imagenes (pipeline image-text-to-text) heredadas del modelo base Qwen3.5-9B.
- Aceleracion selectiva de inferencia mediante sustitucion de llamadas MLP por predictores locales cuando la entrada cae en regiones cacheadas.
- Control del presupuesto de error mediante el parametro tau, con dos tablas preconstruidas.
- Seleccion configurable de capas cacheadas mediante `--layers`.
- API de Python (`mlp_cache.attach`, `mlp_cache.models.generate`, `mlp_cache.models.load_model`) para integrar la cache en flujos propios.
- Estadisticas de aciertos por ejecucion (`handle.stats()["combined"]`).
- Construccion de nuevas caches con el bundle de codigo incluido en `code/`.
- Soporte de tool calling, agentes o modo de razonamiento: no disponible en la informacion proporcionada.

## Casos de uso

- Experimentacion en investigacion sobre eficiencia de inferencia: permite reproducir y medir la tasa de sustitucion de llamadas MLP en un modelo de 9B sin reentrenar, usando las tablas publicadas y las estadisticas de aciertos.
- Evaluacion de compromisos precision-velocidad: con cache_1gib y tau = 0.001 se puede medir el impacto en exactitud frente a cache_4gib y tau = 0.003 en tareas de vision-lenguaje como MME-Coarse y MMStar-Coarse.
- Despliegue de prototipos multimodales con memoria limitada: la tabla de 1 GiB por capa (17.77 GiB de predictores) permite adjuntar la cache en una GPU unica de gama alta para pruebas de respuesta a preguntas sobre imagenes.
- Analisis de capas del Transformer: mediante `--layers` se pueden comparar configuraciones con y sin cache en capas concretas para estudiar donde concentra el modelo su computo MLP.
- Validacion de pipelines de inferencia: la API de Python permite integrar la cache en scripts de evaluacion por lotes y comparar la salida con y sin cache sobre el mismo conjunto de preguntas.
- Desarrollo de nuevas caches: el bundle de `code/` documenta el formato de tabla (`docs/FORMAT.md`) y permite construir tablas para otras revisiones o presupuestos.

## Benchmarks y rendimiento

Resultados reportados en el paper, con 28 capas cacheadas, sobre MME-Coarse y MMStar-Coarse:

| Medida | tau = 0.001, 1 GiB/capa | tau = 0.003, 4 GiB/capa |
|---|---|---|
| Proporcion de llamadas MLP sustituidas | 8.48%, 7.39% | 27.67%, 24.09% |
| Cambio de exactitud (puntos) | 0.00, -1.87 | -2.22, -0.93 |
| Memoria de predictores | 17.77 GiB | 96.36 GiB |
| Velocidad de decodificacion en A100 | 1.04x | 1.10x |
| Velocidad de prefill en A100 | 0.91x | 0.89x |

No se han publicado otros resultados de benchmarks (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible para el modelo base; la cache anade 17.77 GiB (cache_1gib) o 96.36 GiB (cache_4gib) de memoria de predictores.
- GPU recomendadas: los tiempos del paper se midieron en A100; no se documentan otras GPU.
- Compatibilidad con GPU de consumo: no disponible; la memoria de predictores de la tabla de 1 GiB ya supera la VRAM de las GPU de consumo habituales.
- Opciones de despliegue: paquete `mlp-cache` instalable desde el repositorio (requiere Linux, Python 3.11 o superior y GPU), con comandos `mlp-cache download` y `mlp-cache run`, y API de Python. No se documenta integracion con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 1.04x de decodificacion y 0.91x de prefill en A100 con la tabla de 1 GiB; 1.10x y 0.89x con la de 4 GiB, segun el paper. El runtime del bundle no incluye el backend nativo ni los kernels optimizados del paper, por lo que puede ser mas lento que el modelo original.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MLP Cache para Qwen3.5-9B | no disponible (base de 9B) | no disponible | Cache de MLP con routers y predictores sobre modelo congelado | MIT (adaptador) | Hugging Face, 0 descargas |
| Qwen3.5-9B (modelo base) | 9B (segun denominacion) | no disponible | Transformer multimodal image-text-to-text | no disponible | Hugging Face |
| Alternativas de aceleracion por cache de MLP | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks comparativos con otros metodos de aceleracion en la informacion proporcionada.

## Limitaciones y advertencias

- La velocidad reportada en el paper se obtuvo con un backend nativo y kernels optimizados que no estan incluidos en el bundle de codigo; el runtime publicado sirve para comprobar salidas y tasas de acierto y puede ser mas lento que el modelo original.
- La busqueda de capas empleada en el paper no se incluye; por defecto se cachean 28 capas (se excluyen 0, 1, 3 y 31).
- Con tau = 0.003 se observa una perdida de exactitud de hasta 2.22 puntos en MMStar-Coarse; el presupuesto de error debe elegirse segun la tolerancia de la aplicacion.
- La tabla de 4 GiB requiere 96.36 GiB de memoria de predictores, lo que limita su uso a entornos con gran capacidad de memoria.
- Las tablas se construyeron para una revision concreta del modelo base (`c202236235762e1c871ad0ccb60c8ee5ba337b9a`); otras revisiones pueden no ser compatibles.
- Diferencias de version de PyTorch y Transformers pueden alterar ligeramente los resultados (0.2% en el recuento de aciertos en la prueba citada).
- Requiere Linux, Python 3.11 o superior y GPU; no se documenta soporte en otros entornos.
- La licencia MIT cubre codigo, routers y tablas, pero el modelo base y los datasets conservan sus propias licencias, que deben verificarse para uso comercial.
- No se documentan sesgos, riesgo de alucinacion ni limitaciones de idioma especificas en la informacion disponible.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay evidencia de uso en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/huzey/Qwen3.5-9B-MLP-Cache
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Bundle de codigo: https://huggingface.co/huzey/Qwen3.5-9B-MLP-Cache/resolve/v2/code/mlp-cache-0.3.0.zip
