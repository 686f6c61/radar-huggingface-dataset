# jrubiosainz/microduck-roller-d47-own-policy-34b8d478

## Resumen

`microduck-roller-d47-own-policy-34b8d478` es un artefacto ONNX publicado por el usuario jrubiosainz para la competicion Microduck Arena 2 m Roller Sprint. No es un modelo de lenguaje: es una politica de control para un entorno simulado de robotica (runner de Microduck Arena) que reproduce, mediante una busqueda de vecino mas cercano sobre acciones grabadas, cinco trayectorias concretas correspondientes a las cinco salidas oficiales del circuito.

La politica subyacente fue entrenada por el autor con aprendizaje por refuerzo (PPO) sobre una copia exacta del simulador de la Arena, partiendo de la red de `a1rb4Ck/microduck-roller-2m` (Apache-2.0) y afinando despues por velocidad. La red tiene dos capas ocultas de 256 unidades y recibe como entrada altura, velocidad y distancia. El fichero publicado no contiene la politica, sino la reproduccion de sus acciones, porque la Arena no expone a las entradas las variables de velocidad y altura que la politica necesita.

Su relevancia es acotada: sirve como referencia reproducible de una politica propia (no derivada de acciones grabadas de terceros) con un tiempo medio declarado de 0,841 s en las cinco salidas oficiales. El repositorio tiene 0,0 GB declarados en Hugging Face, 0 descargas y 0 me gusta en el momento de la consulta, y no declara licencia ni idiomas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal de dos capas ocultas de 256 unidades (politica PPO), empaquetada como artefacto ONNX con reproduccion por busqueda de vecino mas cercano |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es un modelo MoE) |
| Longitud de contexto | no aplica (modelo de robotica, no de lenguaje) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | no disponible en la model card; el modelo base `a1rb4Ck/microduck-roller-2m` es Apache-2.0 |
| Formato de pesos | ONNX |

Datos adicionales declarados: pipeline `robotics`, libreria `microduck`, modelo base `a1rb4Ck/microduck-roller-2m` con relacion `finetune`, SHA-256 de la politica `34b8d478182348f137abe00787eb5ef6aaee3d9e996bca78b87f29b0d8bb8dfa`.

## Arquitectura y entrenamiento

La politica es una red pequena de dos capas ocultas de 256 neuronas entrenada con PPO en una copia exacta del simulador de Microduck Arena, sobre las cinco salidas oficiales. Segun la model card, primero se enseno a la red a patinar imitando el estilo de la red incluida en `microduck-roller-2m` de a1rb4Ck y despues se optimizo por velocidad. La red consume altura, velocidad y distancia, variables que la Arena no entrega a las entradas de la competicion; por ese motivo el fichero publicado no embebe la politica, sino las acciones grabadas que esta produjo, reejecutadas mediante busqueda de vecino mas cercano, idea que el autor atribuye a `a1rb4Ck/microduck-heist`.

No se detallan en la informacion disponible el numero de tokens, la composicion del dataset ni el numero de pasos de entrenamiento. Tampoco se describe el uso de RLHF o DPO, que no aplican a este tipo de modelo. El fichero `NOTICE` fija cada fuente a su revision exacta y el fichero `CREDITS` recoge las atribuciones; las fuentes distintas del modelo base no declaran licencia y no se relicensian.

## Capacidades

- Reejecucion de las acciones de la politica en las cinco salidas oficiales del circuito Roller Sprint de Microduck Arena 2 m.
- Tiempos declarados por semilla: 0,840 s (semilla 1), 0,845 s (2), 0,840 s (3), 0,845 s (4) y 0,835 s (5); media de 0,841 s.
- Ejecucion en simulacion con el runner 5 de la Arena (numpy 2.4.1, MuJoCo 3.10.0, ONNX Runtime 1.24.4) en Linux x86_64, con resultado reproducible en dos medidas y fichero de recibo `x86-replay-receipt.json`.
- Busqueda de vecino mas cercano sobre acciones grabadas para la reproduccion.
- No soporta llamadas a herramientas, razonamiento multi-paso, agentes ni capacidades multilingues.
- No incorpora la politica entrenada: no puede generalizar a nuevas condiciones de ejecucion distintas de las cinco salidas grabadas.

## Casos de uso

- Reproduccion de referencia en la Microduck Arena: el artefacto permite verificar de forma determinista los tiempos declarados en las cinco salidas oficiales usando el runner de la Arena.
- Validacion de pipelines de evaluacion: sirve como caso de prueba reproducible para comprobar versiones de MuJoCo, numpy y ONNX Runtime dentro de un flujo de evaluacion con recibo (`x86-replay-receipt.json`).
- Comparacion de politicas en competiciones simuladas: establece una linea base de 0,841 s de media para contrastar con otras entradas del Roller Sprint.
- Estudio de imitacion de estilo en robotica simulada: el autor documenta el entrenamiento en dos fases (imitacion del estilo de la red de `microduck-roller-2m` y refinamiento por velocidad) como referencia metodologica.
- Auditoria de trazabilidad y atribucion: los ficheros `NOTICE` y `CREDITS` y el SHA-256 de la politica permiten revisar procedencia y fijar revisiones de las fuentes.
- Aprendizaje de tecnicas de reejecucion por vecino mas cercano: ilustra como reproducir una politica que depende de observaciones no disponibles en el entorno de la competicion, mediante grabacion previa de acciones.
- Uso como ejemplo en cursos o talleres de RL aplicado a robotica simulada: la red de dos capas de 256 unidades y el flujo PPO, grabacion y busqueda son un caso compacto y verificable.

## Benchmarks y rendimiento

Resultados declarados en la model card para las cinco salidas oficiales:

| Semilla | Tiempo (s) | Fuente |
|---|---:|---|
| 1 | 0,840 | politica propia, grabada y acelerada por la busqueda del autor, inicio incluido |
| 2 | 0,845 | politica propia, grabada y acelerada por la busqueda del autor, inicio incluido |
| 3 | 0,840 | politica propia, grabada y acelerada por la busqueda del autor, inicio incluido |
| 4 | 0,845 | politica propia, grabada y acelerada por la busqueda del autor, inicio incluido |
| 5 | 0,835 | politica propia, grabada y acelerada por la busqueda del autor, inicio incluido |
| Media | 0,841 | medido dos veces en Linux x86_64 con el runner 5 de la Arena |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) porque el modelo no es de lenguaje ni de proposito general. No hay datos de comparacion con otras entradas de la Arena en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible. El repositorio declara 0,0 GB, lo que sugiere un artefacto muy pequeno, pero no se publica el tamano real de los pesos ONNX.
- GPU recomendadas: no disponible; la evaluacion declarada se ha hecho en Linux x86_64 con ONNX Runtime 1.24.4, sin especificar acelerador.
- Ejecucion en GPU de consumo: no confirmada en la informacion disponible. Con el tamano declarado del repositorio (0,0 GB) es esperable que quepa en cualquier GPU de consumo e incluso en CPU, pero no es un dato verificado.
- Opciones de despliegue: ONNX Runtime 1.24.4 como runtime declarado, junto con numpy 2.4.1 y MuJoCo 3.10.0; el runner 5 de la Arena se cita como entorno de ejecucion. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponible; solo se publican tiempos de recorrido en el simulador (0,835-0,845 s por salida).
- El artefacto esta marcado como solo simulacion: no es un controlador para un robot real.

## Comparativa con modelos similares

| Modelo | Tipo | Tamano | Contexto | Rendimiento declarado | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| `jrubiosainz/microduck-roller-d47-own-policy-34b8d478` | Politica de robotica simulada (reproduccion ONNX) | Red de 2 capas ocultas de 256; parametros totales no disponibles | No aplica | 0,841 s de media en 5 salidas | no disponible (base Apache-2.0) | Hugging Face, 0 descargas |
| `a1rb4Ck/microduck-roller-2m` | Modelo base de robotica simulada | no disponible | No aplica | no disponible | Apache-2.0 | Hugging Face |
| `a1rb4Ck/microduck-heist` | Modelo de robotica simulada (fuente de la idea de busqueda de vecino mas cercano) | no disponible | No aplica | no disponible | no disponible | Hugging Face |

No se dispone de comparativas con modelos de lenguaje u otros dominios, que no son comparables con este artefacto.

## Limitaciones y advertencias

- Solo simulacion: el autor indica explicitamente que no es un controlador para un robot real.
- Memorizacion de trayectorias: el fichero no contiene la politica, sino la reproduccion de acciones grabadas en las cinco salidas oficiales; no es un caminante general y no generaliza fuera de esas salidas.
- La politica entrenada no se distribuye en el repositorio, por lo que no es posible reejecutarla en condiciones distintas de las grabadas.
- Licencia no declarada para el artefacto. El modelo base es Apache-2.0, pero otras fuentes citadas en `CREDITS` no declaran licencia y no se relicensian; conviene revisar `NOTICE` antes de cualquier uso.
- Riesgo de atribucion: la model card pide abrir una discusion si algun autor objeta; el estado de esas posibles objeciones no se documenta.
- Sin datos de idiomas, cuantizaciones ni parametros totales; cualquier integracion en produccion exigiria verificar el tamano real de los ficheros ONNX.
- Trazabilidad limitada por el estado del repositorio en Hugging Face: 0,0 GB declarados, 0 descargas y 0 me gusta, sin evidencia publica de validacion independiente.
- Riesgo de alucinacion: no aplica como modelo generativo de texto; el riesgo relevante es de generalizacion nula fuera del conjunto grabado.

## Enlaces

- Hugging Face: https://huggingface.co/jrubiosainz/microduck-roller-d47-own-policy-34b8d478
- Modelo base: https://huggingface.co/a1rb4Ck/microduck-roller-2m
- Referencia de la tecnica de busqueda de vecino mas cercano: https://huggingface.co/a1rb4Ck/microduck-heist
- Ficheros citados en el repositorio: `x86-replay-receipt.json`, `NOTICE`, `CREDITS`
- Otros: no disponible
