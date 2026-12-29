# DenRakEiw/microduck-quacktum-leap-rollers-v7-own-policy-0855

## Resumen

`DenRakEiw/microduck-quacktum-leap-rollers-v7-own-policy-0855` es una politica de control por refuerzo para el robot educativo microduck de Pollen Robotics, especializada en desplazarse sobre ruedas (rollers) dentro de un entorno de simulacion denominado Arena. Lo publica el usuario DenRakEiw como una entrada de competicion con marca de 0,855 s, derivada por finetuning y PPO de la red de marcha de `a1rb4Ck/microduck-roller-2m`.

El artefacto no es un modelo de lenguaje: es un manifiesto de politica (`manifest.json`, esquema 2) con un `policy.onnx` que recibe observaciones de 61 dimensiones y emite 14 acciones a 50 Hz. La red entrenada (capas ocultas de 384 y 256, con entradas adicionales de velocidad, altura, distancia y giro de rueda) no se incluye en el repositorio: el fichero reproduce cinco trayectorias grabadas que se reconocen por la pose inicial, y para cualquier otra pose inicial se activa una red de caminata antigua no entrenada sobre rollers.

Su relevancia es acotada pero ilustrativa: muestra el flujo completo de entrenamiento con simulador fisico, destilacion de una politica docente y empaquetado en ONNX para un robot de bajo coste, ademas de las limitaciones de distribuir politicas cuando la plataforma de ejecucion no expone las mismas variables de observacion que el entrenamiento. El autor declara explicitamente que es solo simulacion y no apta para un robot real.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal fully-connected para control (capas ocultas de 384 y 256); politica de refuerzo, no transformer |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica; ventana de observacion de 61 dimensiones a 50 Hz |
| Tipos de cuantizacion | no disponible; exportacion en ONNX con normalizador de observaciones integrado |
| Idiomas soportados | no aplica (modelo de robotics, sin capacidades linguisticas) |
| Licencia | no disponible (el autor impone una regla informal de atribucion: renombrar el pato a "DenRakEiw's Unpaid Intern" si se editan o empalman sus trayectorias) |
| Formato de pesos | ONNX (`policy.onnx`) y manifiesto JSON (`manifest.json`, esquema 2) |

## Arquitectura y entrenamiento

La politica es una red densa con capas ocultas de 384 y 256 neuronas que, ademas de la observacion estandar de 61 dimensiones del microduck, consume velocidad, altura, distancia y giro de rueda. El entrenamiento se hizo en dos fases: primero aprendio a rodar imitando la red de marcha de `a1rb4Ck/microduck-roller-2m`, usada unicamente como profesora (sin emplear ninguna de las tablas grabadas de ese fichero); despues se optimizo la velocidad con PPO en una copia en GPU de la fisica de la Arena.

Durante parte del entrenamiento se uso como referencia de ritmo (distancia sobre tiempo) la entrada anterior `quacktum-leap-rollers-v1-0883`, que a su vez era un remix de ejecuciones publicas de jrubiosainz, rumezhak, GinDuck y alinalabaz; posteriormente esa referencia paso a ser `jrubiosainz/microduck-roller-d69-own-policy-4e8c00c8`. En ningun caso se reutilizan acciones grabadas de esas politicas, solo el ritmo agregado. Las cinco ejecuciones finales se grabaron sobre los cinco puntos de salida oficiales y se aceleraron con una busqueda propia. El codigo se desarrollo con agentes de IA sobre el repositorio `pollen-robotics/microduck_rl`, rama `denrakeiw-070`, commit `6c0b5d452`. La red entrenada no se distribuye porque la Arena no facilita a las entradas la velocidad, altura y distancia que necesita.

## Capacidades

- Generacion de una trayectoria de locomocion perpetua sobre rollers en un entorno simulado, a 50 Hz, con 61 dimensiones de observacion y 14 acciones.
- Reproduccion exacta de cinco ejecuciones grabadas, identificadas por la pose de salida, con un tiempo de 0,855 s.
- Activacion de una red de caminata de reserva (no entrenada sobre rollers) cuando la pose inicial no coincide con ninguna de las cinco reconocidas.
- Integracion en el robot via `robotctl policy load <slot>`, cargando la politica en una ranura de politica del daemon.
- Observaciones en crudo: el normalizador esta compilado dentro de `policy.onnx`.
- Capacidades linguisticas, de codigo, vision, audio, tool calling o razonamiento multi-paso: no disponibles, por tratarse de una politica de control.

## Casos de uso

- Benchmarking de locomocion sobre ruedas en simulacion: cargar la politica en la Arena para medir tiempos de salida en los cinco puntos oficiales y compararlos con otras entradas de la competicion.
- Politica docente para nuevos entrenamientos: usar el comportamiento del modelo como referencia de estilo de rodadura en una canalizacion de destilacion, tal como el autor permite sin restricciones como profesor.
- Base para PPO sobre fisica replicada: partir de una politica que ya rueda y afinarla con recompensas de velocidad en una copia en GPU del simulador.
- Validacion de la cadena de despliegue microduck: probar el esquema 2 de `manifest.json`, la carga de ranuras con `robotctl` y la inferencia ONNX con el normalizador integrado antes de llevar politicas propias al robot.
- Estudio de remezclas y atribucion en RL abierto: analizar como se combinan politicas derivadas de terceros usando solo referencias de ritmo y no acciones grabadas.
- Investigacion educativa sobre generalizacion limitada: comparar el comportamiento de la reproduccion memorizada frente a la red de reserva cuando la pose inicial se desplaza, para ilustrar el riesgo de sobreajuste a condiciones de salida fijas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El unico dato cuantitativo facilitado es el tiempo de la entrada en la Arena: 0,855 s sobre las cinco salidas oficiales (frente a los 0,883 s de la entrada anterior `quacktum-leap-rollers-v1-0883`).

## Requisitos de hardware

- VRAM estimada: minima; el artefacto es un ONNX de una politica de control con capas ocultas de 384 y 256, ejecutable en CPU sin GPU dedicada. El tamano del repositorio figura como 0,0 GB.
- GPU recomendadas: no disponible; no se requiere GPU para inferencia. El entrenamiento con PPO si se hizo sobre GPU, sin modelo concreto especificado.
- Cabe en cualquier GPU de consumo, y en el propio robot microduck; el cuello de botella es el ciclo de control de 50 Hz, no la capacidad de computo.
- Opciones de despliegue: runtime ONNX con `robotctl policy load <slot> <repo>` en el daemon del microduck; no hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto / observacion | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| microduck-quacktum-leap-rollers-v7-own-policy-0855 | Politica RL sobre rollers (ONNX) | no disponible | 61-D de observacion, 14 acciones, 50 Hz | 0,855 s en Arena | no disponible | Repo HF (0 descargas, 0 likes) |
| a1rb4Ck/microduck-roller-2m | Politica RL base/docente sobre rollers | no disponible | 61-D de observacion, 14 acciones, 50 Hz | no disponible | no disponible | Repo HF publico |
| quacktum-leap-rollers-v1-0883 | Politica RL previa del mismo autor (remix) | no disponible | 61-D de observacion, 14 acciones, 50 Hz | 0,883 s en Arena | no disponible | Repo HF |
| jrubiosainz/microduck-roller-d69-own-policy-4e8c00c8 | Politica RL usada como referencia de ritmo | no disponible | 61-D de observacion, 14 acciones, 50 Hz | no disponible | no disponible | Repo HF |

La comparativa se limita al ecosistema microduck; no se dispone de datos para establecer equivalencias con otros modelos de la misma categoria fuera de este entorno.

## Limitaciones y advertencias

- Simulacion unicamente: el autor indica explicitamente que no es apta para un robot real.
- La red entrenada no esta en el repositorio: solo se reproducen cinco trayectorias grabadas, reconocidas por la pose inicial. Fuera de esas cinco salidas se activa una red de caminata antigua no entrenada sobre rollers, con rendimiento previsiblemente inferior.
- Depende de que la Arena exponga velocidad, altura, distancia y giro de rueda; en plataformas que no ofrecen esas variables la politica entrenada no puede ejecutarse.
- Licencia no disponible: aunque el autor permite usar el modelo como profesor sin condiciones, el uso comercial de las trayectorias o del paquete no queda cubierto por un texto legal.
- Regla informal de atribucion: si solo se pule, edita o empalma las trayectorias grabadas, el autor pide por honor renombrar el pato a "DenRakEiw's Unpaid Intern".
- Entrenamiento heredado de politicas de terceros (a1rb4Ck, jrubiosainz, rumezhak, GinDuck, alinalabaz) mediante destilacion y referencias de ritmo; las condiciones de esas fuentes no se detallan.
- Repositorio con 0 descargas y 0 likes y exportado desde un checkout con cambios sin confirmar (commit `6c0b5d452`), lo que reduce la reproducibilidad del entrenamiento.
- No hay informacion sobre sesgos, robustez ante perturbaciones fisicas ni comportamiento fuera de las condiciones de simulacion descritas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/DenRakEiw/microduck-quacktum-leap-rollers-v7-own-policy-0855
- Modelo base: https://huggingface.co/a1rb4Ck/microduck-roller-2m
- Referencia de ritmo: https://huggingface.co/jrubiosainz/microduck-roller-d69-own-policy-4e8c00c8
- Proyecto microduck: https://github.com/pollen-robotics/microduck
- Repositorio de entrenamiento: `pollen-robotics/microduck_rl`, rama `denrakeiw-070`, commit `6c0b5d452` (sin URL directa en la informacion disponible)
- Documentacion del manifiesto de politicas: `docs/policy-manifest.md` en el repositorio del daemon (sin URL directa en la informacion disponible)
