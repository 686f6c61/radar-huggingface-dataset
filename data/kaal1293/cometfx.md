# kaal1293/cometfx

## Resumen

CometFx es un modelo de control para simulacion de aterrizaje de cohetes desarrollado por el usuario kaal1293 (vinculado al repositorio de GitHub abmanraj/cometfx). No es un modelo de lenguaje: es una red neuronal pequena implementada con NumPy, de 9 entradas, 32 unidades ocultas y 3 salidas, que lee telemetria simulada de un cohete y decide la fuerza de los propulsores laterales y la fuerza de frenado para conseguir un aterrizaje controlado sobre una plataforma con viento variable.

El problema que resuelve es el control de aterrizaje en un simulador local: los propulsores laterales corrigen la posicion horizontal mientras una combustion de frenado independiente reduce la velocidad de caida hasta unos 3 m/s. El modelo esta pensado como software de simulacion offline y el propio autor advierte de que no debe cargarse en un ordenador de vuelo ni conectarse a hardware de propulsion.

Su relevancia es limitada fuera de la simulacion: se trata de un experimento de investigacion con pesos de 9x32, publicado sin licencia especificada, en un repositorio de 0.0 GB, con 0 descargas y 0 likes en el momento de la consulta. Su interes practico es el de un ejemplo reproducible de control neuronal de bajo coste con codigo de entrenamiento abierto en GitHub.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal densa (MLP) en NumPy: 9 entradas, 32 unidades ocultas, 3 salidas |
| Parametros totales | No disponible (pesos en `soft_model.npz`; capas `w1` de forma (9, 32) y escalado de entrada/salida) |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No disponible (no es un modelo de secuencia; entrada vectorial de 9 variables) |
| Tipos de cuantizacion | No disponible (pesos NumPy en punto flotante, sin cuantizaciones publicadas) |
| Idiomas soportados | No disponible (no procesa lenguaje natural; nombres de entrada/salida en `config.json`) |
| Licencia | No disponible |
| Formato de pesos | `soft_model.npz` (NumPy), mas `config.json`, `soft_train.json`, `size_sweep.json`, `comparison.json` y carpeta `results/` |

Entradas del modelo: east, north, sideways speeds, altitude, vertical speed, downward speed, needed braking y una bandera de proximidad al suelo (near-ground flag). Salidas: east force, north force y landing-burn force.

## Arquitectura y entrenamiento

La arquitectura es un perceptron multicapa (MLP) de tres capas con 9 entradas, 32 neuronas en la capa oculta y 3 salidas, implementado con la biblioteca NumPy y etiquetado como `cometfx-landing-mlp` en los tags de Hugging Face. Las tres salidas se interpretan como fuerzas de propulsores: dos laterales (este y norte) que desplazan la trayectoria de aterrizaje sin frenar la caida, y una combustion de frenado que actua hacia abajo hasta alcanzar aproximadamente 3 m/s de velocidad de contacto. La masa se mantiene fija durante cada combustion de frenado.

El entrenamiento se realizo sobre simulacion: 50 vuelos con rafagas aleatorias, de los cuales los 40 primeros se usaron para entrenar y los 10 ultimos solo para evaluar. El modelo guardado incluye tambien los factores de escalado de entrada y salida. No se reportan datos sobre tecnicas de optimizacion (entre las disponibles, `soft_train.json` actua como registro de puntuaciones locales), ni sobre dataset externo, RLHF o DPO, dado que no es un modelo de lenguaje. Existe un experimento separado de prevision de altitud y velocidad a 5 segundos comparado con registros publicos de webcasts de Falcon, que el autor aclara explicitamente que no forma parte de este modelo de aterrizaje.

## Capacidades

- Control de aterrizaje simulado: genera fuerzas de propulsores laterales (este y norte) y de frenado a partir de telemetria simulada.
- Correccion de trayectoria horizontal frente a viento variable en un simulador local.
- Frenado vertical hasta una velocidad de contacto de aproximadamente 3 m/s.
- Evaluacion de aterrizaje: se considera aterrizaje valido si el cohete termina a 10 m o menos de la plataforma y con velocidad de descenso entre 2 y 4 m/s.
- Generalizacion entre tamanos de cohete: el mismo criterio de aterrizaje se probo con tres tamanos (pequeno, mediano y grande).
- Inferencia ligera: pesos en formato `.npz` cargables con `numpy.load`; no requiere GPU, framework de deep learning ni servicio de inferencia.
- No dispone de generacion de texto, razonamiento simbolico, codigo, matematicas, vision, audio, tool calling ni capacidades de agente.

## Casos de uso

- Simulacion academica de control neuronal: cargar `soft_model.npz` con NumPy y reproducir los vuelos con rafagas aleatorias para estudiar como un MLP de 32 unidades resuelve un problema de control de dos ejes mas frenado.
- Prototipado de politicas de aterrizaje en un simulador propio: usar el modelo como linea base de referencia antes de entrenar controladores mas complejos, comparando la tasa de exito de 49/50 vuelos y el error medio de 2.3 m.
- Investigacion en robustez a perturbaciones: reentrenar con `soft_train.json` como registro de puntuaciones y variar la intensidad o direccion del viento para medir cuanto degrada el error de aterrizaje.
- Docencia en sistemas de control y machine learning de bajo nivel: el repositorio de GitHub contiene el codigo de entrenamiento y evaluacion, lo que permite explicar el flujo completo desde la simulacion hasta los pesos en NumPy.
- Estudio de generalizacion entre plataformas: repetir el barrido `size_sweep.json` con tres radio y masa distintos (0.06 m y 9.5 kg; 0.09 m y 21.4 kg; 0.12 m y 38.0 kg) para analizar el efecto del tamano en la tasa de aterrizaje (10/10, 9/10 y 9/10).
- Analisis de limites de modelos de control simples: comparar el rendimiento del MLP con heuristicas triviales, como el registro del propio autor en el que la prediccion constante "land" iguala 19 de 23 resultados en la tabla de aterrizajes de Falcon.

## Benchmarks y rendimiento

Resultados publicados por el autor en la model card (corresponden a su simulador local y a vuelos con rafagas aleatorias):

| Prueba | Resultado |
|---|---|
| Plan de aterrizaje en los 50 vuelos | 49 de 50 |
| Error medio en esos 50 vuelos | 2.3 m |
| Peor error en esos 50 vuelos | 4.8 m |
| Modelo entrenado en 10 vuelos no vistos | 9 de 10 |
| Error medio en esos 10 vuelos | 3.5 m |
| Peor error en esos 10 vuelos | 4.9 m |

Barrido por tamano de cohete (10 vuelos nuevos con rafagas aleatorias por tamano):

| Tamano | Radio | Masa de aterrizaje | Aterrizajes | Error medio | Peor error |
|---|---|---|---|---|---|
| Pequeno | 0.06 m | 9.5 kg | 10 de 10 | 2.3 m | 3.8 m |
| Mediano | 0.09 m | 21.4 kg | 9 de 10 | 2.3 m | 3.4 m |
| Grande | 0.12 m | 38.0 kg | 9 de 10 | 2.5 m | 4.8 m |

Prevision independiente a 5 segundos de altitud y velocidad frente a registros publicos de webcast de Falcon (el autor indica que no es este modelo de aterrizaje):

| Vuelo | Error de altitud | Error de velocidad |
|---|---|---|
| NROL-76 | 98 m | 9.4 m/s |
| CRS-11 | 27 m | 5.5 m/s |
| CRS-12 | 31 m | 8.0 m/s |
| ZUMA | 33 m | 9.0 m/s |

Comprobaciones mas debiles, incluidas por el propio autor:

| Prueba | Resultado |
|---|---|
| Tabla de aterrizajes de Falcon, 23 vuelos posteriores | 19 de 23 coinciden con el resultado real |
| Predecir siempre "land" en esos mismos vuelos | 19 de 23 |
| Telemetria NASA SMAP, puntuacion media de fallo | 0.23 |

No hay comparaciones con otros modelos de la misma categoria.

## Requisitos de hardware

- VRAM para inferencia: practicamente nula. La red tiene 9 entradas, 32 unidades ocultas y 3 salidas, con pesos almacenados en un unico archivo `.npz`; la inferencia se ejecuta con NumPy en CPU.
- GPU recomendada: no disponible; no es necesario acelerador. Cualquier CPU moderna sirve y el coste de calculo por inferencia es despreciable.
- GPU de consumo: no aplica, cabe en cualquier equipo sin GPU dedicada.
- Opciones de despliegue: ejecucion directa con `numpy.load("soft_model.npz")` y multiplicaciones matriciales; no requiere vLLM, llama.cpp, Ollama ni TGI, que no soportan este tipo de artefacto.
- Latencia y throughput: no publicados. Por el tamano de la red, cada inferencia se resuelve en una unica pasada de matriz 9x32 y 32x3.
- Advertencia de despliegue: el autor prohibe explicitamente cargar el modelo en un ordenador de vuelo o conectarlo a propulsores, motores o cualquier hardware de vehiculo.

## Comparativa con modelos similares

No disponible. No se han encontrado en la informacion proporcionada modelos comparables de la misma categoria (control de aterrizaje simulado mediante redes neuronales ligeras en NumPy) ni datos de terceros para establecer una comparativa de parametros, contexto o rendimiento.

## Limitaciones y advertencias

- Riesgo de alucinacion: no aplica en sentido linguistico, pero el modelo puede producir fuerzas de propulsion incorrectas ante entradas fuera de la distribucion de entrenamiento (vientos, masas o altitudes no simulados).
- Alcance limitado: la puntuacion de aterrizaje es valida solo para los modelos locales de cohete del simulador del autor; las condiciones de entrenamiento son 50 vuelos con rafagas aleatorias.
- Datos externos incompletos: los registros de webcast muestran altitud y velocidad, pero no el error lateral respecto a la plataforma ni la fuerza de los propulsores.
- Tabla de Falcon no concluyente: la prediccion coincide en 19 de 23 vuelos, exactamente lo mismo que predecir siempre "land", por lo que esa prueba no demuestra ventaja predictiva.
- Telemetria NASA SMAP: la puntuacion media de fallo de 0.23 se presenta como una comprobacion debil, sin comparativa.
- Generalizacion entre tamanos incompleta: en los tamanos mediano y grande se obtuvo 9 de 10 aterrizajes, con un error maximo de 4.8 m, cercano al limite de 10 m.
- Licencia no especificada: la model card no indica licencia, por lo que no hay autorizacion explicita de uso comercial y conviene contactar con el autor antes de reutilizarlo.
- Repositorio sin actividad observada: 0 descargas y 0 likes en la fecha de consulta, con un tamano de repo de 0.0 GB; los archivos auxiliares mencionados (SMAP, webcasts, tabla de Falcon) no se incluyen y hay que obtenerlos de sus fuentes publicas originales.
- Uso restringido por seguridad: es software de simulacion; el autor prohibe su uso en ordenadores de vuelo o conectado a hardware de propulsion.

## Enlaces

- Hugging Face: https://huggingface.co/kaal1293/cometfx
- Repositorio de codigo: https://github.com/abmanraj/cometfx
- Articulo tecnico: https://medium.com/@abmanraj/cometfx-landing-a-simulated-rocket-0ce115eb1bcb
