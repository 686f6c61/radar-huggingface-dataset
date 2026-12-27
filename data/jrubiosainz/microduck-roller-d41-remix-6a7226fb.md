# jrubiosainz/microduck-roller-d41-remix-6a7226fb

## Resumen

`jrubiosainz/microduck-roller-d41-remix-6a7226fb`, publicado como roller-d41-remix, es una policy de control para el entorno de simulacion Microduck Arena 2 m Roller Sprint. Se distribuye como modelo ONNX (libreria `microduck`, pipeline `robotics`) y no es un controlador para un robot fisico: reproduce acciones grabadas sobre los cinco arranques oficiales de la Arena. El autor indica explicitamente que no es un caminante general.

Se trata de un remix construido sobre tres modelos base (`a1rb4Ck/microduck-roller-2m`, `DenRakEiw/microduck-quacktum-leap-rollers-v1-0883` y `jrubiosainz/microduck-sprint-d29-remix-0d8e9db5`) al que se anade trabajo propio: una red nueva mas pequena, de dos capas ocultas de 256 neuronas, entrenada con refuerzo (PPO) en una copia exacta del simulador de la Arena. La ficha muestra un tiempo medio de 0,871 s en los cinco arranques oficiales, medido dos veces en Linux x86_64 con el runner 5 de la Arena.

Su relevancia es acotada: se trata de una entrada experimental de competicion, con 0 descargas y 0 likes en el momento de la consulta, un repositorio de tamano 0.0 GB y una licencia no declarada, lo que limita mucho su utilidad fuera del contexto del benchmark.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal feedforward con dos capas ocultas de 256 neuronas (policy de control); asociada a la familia `microduck` |
| Parametros totales | No disponible de forma explicita; el modelo base se llama `microduck-roller-2m` y la policy propia es "una red nueva, mas pequena" de dos capas de 256 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (no es un modelo de lenguaje) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponibles |
| Licencia | No disponible (los modelos base no declaran licencia salvo `microduck-roller-2m`, bajo Apache-2.0) |
| Formato de pesos | ONNX; SHA-256 de la policy: `6a7226fb0183d1025ad575ee1b79372fc0ca388bf069a683510dc900a0754151` |

## Arquitectura y entrenamiento

La policy es una red neuronal profunda pequena con dos capas ocultas de 256 neuronas. La entrada incluye observaciones de la simulacion, ampliadas respecto a la red original con altura, velocidad y distancia. El entrenamiento se realizo con aprendizaje por refuerzo mediante PPO en una copia exacta del simulador de la Arena, sobre los cinco arranques oficiales. El autor describe dos fases: primero la imitacion del estilo de deslizamiento de la red de `microduck-roller-2m` de a1rb4Ck (licencia Apache-2.0), y despues la optimizacion de la velocidad.

Los tiempos por arranque publicados son: semilla 1 con 0,870 s (policy propia grabada y acelerada por busqueda propia), semilla 2 con 0,875 s (parte de `quacktum-leap-rollers-v1-0883` de DenRakEiw, con pequenos cambios propios), y semillas 3, 4 y 5 con 0,870 s cada una (policy propia). La idea de busqueda por vecino mas cercano procede de `a1rb4Ck/microduck-heist`. No se detalla el corpus de simulacion, ni si hubo RLHF o DPO (no aplica a este tipo de modelo).

## Capacidades

- Control por policy de movimiento (locomocion tipo skating) en un simulador de fisica (MuJoCo 3.10.0) para el entorno Microduck Arena 2 m Roller Sprint.
- Ejecucion en tiempo real mediante ONNX Runtime 1.24.4 con el runner 5 de la Arena (numpy 2.4.1).
- Reproduccion determinista de acciones grabadas sobre los cinco arranques oficiales, con trazas verificables (`x86-replay-receipt.json`).
- Entrada extendida con altura, velocidad y distancia del agente respecto a la red base.
- No dispone de generacion de texto, razonamiento, codigo, matematicas, vision, tool calling, agentes, capacidades multilingues ni modo think.

## Casos de uso

- Evaluacion de policies en la Microduck Arena: la policy sirve como entrada de referencia del benchmark de roller sprint a 2 m, con un tiempo medio reproducible de 0,871 s en los cinco arranques oficiales.
- Reproduccion de resultados en CI: el autor reporta dos ejecuciones identicas en Linux x86_64 con el runner 5 y deja un recibo JSON y un hash SHA-256 de la policy, lo que permite integrar una comprobacion de regresion en un pipeline que verifique cargas y tiempos.
- Investigacion en RL aplicado a control motor: la arquitectura PPO con dos capas de 256 es un caso de estudio pequeno y reproducible de como una policy aprende primero un estilo de locomocion y despues optimiza velocidad.
- Estudio de tecnicas de busqueda sobre politicas grabadas: la policy ilustra la combinacion de busqueda propia (vecino mas cercano, siguiendo `microduck-heist`) con optimizacion PPO para reducir tiempos sobre acciones ya registradas.
- Comparacion de baselines en entornos MuJoCo: su tamanos y formato ONNX facilitan correrla junto a otras policies de la familia microduck bajo un mismo runner y extraer metricas comparativas.
- Anotacion de trazas de simulacion: al estar entrenada sobre los cinco arranques oficiales, puede generar trazas utiles para analizar tiempos por semilla y estabilidad de la locomocion.
- Docencia sobre limits de los modelos de control: el propio autor advierte que no es un caminante general y que solo funciona en simulacion, por lo que resulta adecuado como ejemplo pedagogico de sobreajuste a un benchmark.

## Benchmarks y rendimiento

Solo se publica un benchmark de tiempo de recorrido en la Microduck Arena 2 m Roller Sprint. La tabla muestra los tiempos por semilla reportados por el autor:

| Semilla | Tiempo (s) | Origen |
|---|---:|---|
| 1 | 0.870 | Policy propia, grabada y acelerada por busqueda propia, arranque incluido |
| 2 | 0.875 | Parte de `DenRakEiw/microduck-quacktum-leap-rollers-v1-0883`, con cambios propios minimos |
| 3 | 0.870 | Policy propia, grabada y acelerada por busqueda propia, arranque incluido |
| 4 | 0.870 | Policy propia, grabada y acelerada por busqueda propia, arranque incluido |
| 5 | 0.870 | Policy propia, grabada y acelerada por busqueda propia, arranque incluido |
| Media | 0.871 | Medida dos veces en Linux x86_64 con runner 5 de la Arena |

No se han publicado resultados de benchmarks tipo MMLU, HumanEval, GSM8K u otros en la informacion disponible, ni comparativas numericas frente a otras entradas de la Arena.

## Requisitos de hardware

- VRAM estimada: no disponible; la policy es una red de dos capas de 256 y el repo ocupa 0.0 GB en disco.
- GPU recomendadas: no disponibles; el autor solo documenta ejecuciones en Linux x86_64, sin mencionar GPU.
- Consumo en GPU de consumo: no confirmado; por tamano y formato ONNX deberia caber en cualquier GPU consumer e incluso en CPU, pero no se ha publicado verificacion.
- Opciones de despliegue: ONNX Runtime 1.24.4 con numpy 2.4.1 y MuJoCo 3.10.0, mediante el runner 5 de la Arena de Microduck. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles. Los unicos tiempos publicados son los 0,870-0,875 s de recorrido por semilla, no de inferencia.

## Comparativa con modelos similares

| Modelo | Tipo | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `jrubiosainz/microduck-roller-d41-remix-6a7226fb` (este) | Policy de control, ONNX | No aplica | Media 0,871 s en 5 semillas | No disponible | Repo 0.0 GB, 0 descargas |
| `a1rb4Ck/microduck-roller-2m` | Policy de control, modelo base | No aplica | No disponible | Apache-2.0 | Publicada |
| `DenRakEiw/microduck-quacktum-leap-rollers-v1-0883` | Policy de control, modelo base | No aplica | Semilla 2 heredada: 0,875 s | No declarada | Publicada |
| `jrubiosainz/microduck-sprint-d29-remix-0d8e9db5` | Policy de control, modelo base | No aplica | No disponible | No disponible | Publicada |

No hay datos publicados de MMLU, HumanEval ni otros benchmarks de lenguaje en la informacion disponible; la comparativa se limita a los modelos base de la misma linea.

## Limitaciones y advertencias

- Solo simulacion: la model card afirma explicitamente que no es un controlador para un robot real.
- No es un caminante general: reproduce acciones sobre los cinco arranques oficiales; fuera de esos arranques no se garantiza comportamiento alguno.
- Sobreajuste al benchmark: el entrenamiento PPO se hizo en una copia exacta del simulador sobre esos cinco arranques, lo que limita la generalizacion.
- Riesgo de alucinacion: no aplica como modelo generativo; el riesgo equivalente es ejecutar una trayectoria por interpolacion (vecino mas cercano) cuando la observacion se aleja de las grabadas.
- Licencias: el propio autor indica que las fuentes salvo `microduck-roller-2m` (Apache-2.0) no declaran licencia y no se pide permiso a sus autores, por lo que el uso comercial no esta autorizado de forma clara; ante objeciones, el autor lo remite a una discusion en el repo.
- Soporte de idiomas: no disponibles, no aplica.
- Estado del repo: 0 descargas, 0 likes, creado y actualizado el 2026-12-27, sin licencia declarada y con peso 0.0 GB; conviene verificar que los ficheros de peso sean descargables.
- Reproducibilidad dependiente del entorno: los tiempos se midieron con versiones concretas de numpy, MuJoCo y ONNX Runtime y el runner 5 de la Arena; otros runners o versiones pueden variar resultados.
- Credito pendiente: la ficha cita a a1rb4Ck, DenRakEiw, jrubiosainz, suraj-phanindra, juicenv y namenu como origen de piezas reutilizadas, sin relicenciar.

## Enlaces

- Hugging Face: https://huggingface.co/jrubiosainz/microduck-roller-d41-remix-6a7226fb
- Modelo base: https://huggingface.co/a1rb4Ck/microduck-roller-2m
- Modelo base: https://huggingface.co/DenRakEiw/microduck-quacktum-leap-rollers-v1-0883
- Modelo base: https://huggingface.co/jrubiosainz/microduck-sprint-d29-remix-0d8e9db5
- Inspiracion (busqueda por vecino mas cercano): https://huggingface.co/a1rb4Ck/microduck-heist
- No se han encontrado otros enlaces en la informacion disponible.
