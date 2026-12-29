# DenRakEiw/microduck-quacktum-leap-rollers-v18-own-policy-0834

## Resumen

Microduck Quacktum Leap Rollers v18 es una política de control para el robot de código abierto microduck de Pollen Robotics, orientada a la locomoción sobre ruedas (rollers). Lo publica el usuario DenRakEiw como entrada de una competición ("Arena entry") denominada Quacktum Leap Rollers, con un tiempo registrado de 0,834 s en cinco arranques oficiales. Es un caso de ajuste fino por refuerzo (PPO) de una red de rollers propia, entrenada a partir de la red de marcha de a1rb4Ck/microduck-roller-2m como profesor en un entorno de simulación clonado de la física de la Arena.

Lo relevante técnicamente es que el fichero publicado **no contiene la política entrenada**, sino una reproducción de cinco trayectorias grabadas que se reconocen por la pose inicial; desde cualquier otra pose de partida se delega en una red de caminata antigua. Se trata, por tanto, de un artefacto de competición (simulación únicamente, no apto para un robot real) más que de un modelo exportable de propósito general. No se proporcionan datos de licencia, idiomas ni métricas de benchmarks.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal de política con capas ocultas de 384 y 256 neuronas (entrada de 61-D, 14 acciones); exportada a ONNX |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (no aplica: no es un modelo de lenguaje) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (no aplica: no es un modelo de lenguaje) |
| Licencia | no disponible |
| Formato de pesos | ONNX (`policy.onnx`, con normalizador de observaciones integrado) y `manifest.json` (esquema 2 del manifiesto de políticas microduck) |

## Arquitectura y entrenamiento

La red de política tiene capas ocultas de 384 y 256 neuronas y recibe 61 dimensiones de observación (incluyendo velocidad, altura, distancia y giro de rueda) para emitir 14 acciones a 50 Hz. Se entrenó en dos fases: primero imitando la red de marcha (gait network) de a1rb4Ck/microduck-roller-2m como profesor —usando solo esa red, no las tablas grabadas de ese repositorio— y después optimizándola para velocidad mediante PPO en una copia GPU de la física de la Arena. Durante parte del entrenamiento se empleó como referencia el ritmo (distancia sobre tiempo) de la entrada anterior quacktum-leap-rollers-v1-0883 y, más tarde, el de jrubiosainz/microduck-roller-d69-own-policy-4e8c00c8 y jrubiosainz/microduck-roller-d80-own-policy-217a4b96, sin reutilizar acciones grabadas de ninguno de ellos.

El fichero publicado, sin embargo, no incluye esa red entrenada: la Arena no facilita a las entradas la velocidad, altura y distancia que necesita, de modo que el artefacto reproduce cinco runs grabados (reconocidos por la pose inicial) que además se aceleraron con una búsqueda propia. Desde cualquier otra pose inicial actúa una red de marcha antigua del autor no entrenada sobre rollers. La propuesta conceptual de la entrada incluye permanecer erguido durante la carrera preliminar en lugar de agacharse. El código se desarrolló con agentes de IA (repo `pollen-robotics/microduck_rl`, rama `denrakeiw-070`, commit `6c0b5d452`, exportado desde un checkout con cambios sin confirmar).

## Capacidades

- Control de locomoción sobre ruedas para el robot microduck en simulación (61-D de observación, 14 acciones, 50 Hz).
- Política "perpetua": se ejecuta de forma continua hasta que se le indique lo contrario, cargada en un slot de política del demonio `robotctl`.
- Reproducción de cinco trayectorias grabadas identificadas por la pose de arranque, con un mejor tiempo registrado de 0,834 s.
- Observaciones brutas: el normalizador está integrado en `policy.onnx`.
- No es un modelo de lenguaje: no genera texto, código, razonamiento ni matemáticas.
- No dispone de tool calling, planificación multi-paso, capacidades multimodales ni multilingües.
- No tiene capacidad de generalización a poses de partida nuevas: fuera de las cinco oficiales recurre a una red de caminata antigua.

## Casos de uso

- Competición en simulación (Arena de microduck): comparar tiempos de recorrido en rollers frente a otras entradas mediante la carga del manifiesto en el daemon.
- Investigación sobre ajuste fino con PPO desde una política de marcha preentrenada: reproducir la receta (profesor de a1rb4Ck + PPO en réplica de física) como línea base.
- Estudio de visión de estado (speed, height, distance, wheel spin) en políticas de locomoción: analizar cómo afecta incorporar estas variables a una red de 384/256 neuronas.
- Referencia para ingeniería de recompensas y ritmo (distance over time) al diseñar objetivos de velocidad en rollers.
- Evaluación de herramientas de manifiesto y despliegue de políticas microduck (`robotctl policy load`, esquema 2 de `manifest.json`).
- Flujo de trabajo asistido por agentes de IA para escribir código de RL en robótica de bajo coste, tomando el repositorio `microduck_rl` como ejemplo reproducible.
- No se recomienda su uso en un robot físico: la propia model card indica "simulation only, not for a real robot".

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El único dato de rendimiento reportado en la model card es el tiempo de 0,834 s para las cinco salidas oficiales de la Arena (Quacktum Leap Rollers v18).

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; por el tamaño de las capas (384 y 256), es un modelo de muy pequeñas dimensiones desplegable en CPU.
- GPU recomendadas: no se especifican; la inferencia de la política ONNX no requiere GPU.
- Cabida en GPU de consumo: plausible (modelo de parámetros no declarados, arquitectura mínima), pero no confirmado en la información disponible.
- Opciones de despliegue: `robotctl policy load <slot> DenRakEiw/microduck-quacktum-leap-rollers-v18-own-policy-0834`; inferencia vía ONNX Runtime o el runtime `microduck` (librería declarada). No aplica vLLM/GGUF.
- Latencia y throughput: no disponibles; la interfaz opera a 50 Hz.

## Comparativa con modelos similares

| Modelo | Tipo | Arquitectura / datos | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DenRakEiw/microduck-quacktum-leap-rollers-v18-own-policy-0834 | Política de control en rollers (simulación) | Capas 384/256, imitación + PPO, 61-D obs / 14 acciones, 50 Hz | no aplica | no disponible | Hub HF, ONNX |
| a1rb4Ck/microduck-roller-2m | Política de control en rollers (modelo base) | Red de rollers 2M; profesor de la política anterior | no aplica | no disponible | Hub HF, ONNX |
| jrubiosainz/microduck-roller-d69-own-policy-4e8c00c8 | Política de control en rollers | Política propia; aportó referencia de ritmo | no aplica | no disponible | Hub HF |
| jrubiosainz/microduck-roller-d80-own-policy-217a4b96 | Política de control en rollers | Política propia; aportó referencia de ritmo | no aplica | no disponible | Hub HF |

## Limitaciones y advertencias

- Es una entrada de competición en simulación: "simulation only, not for a real robot"; no debe trasladarse sin validación a hardware físico.
- El fichero no contiene la red entrenada de rollers: reproduce cinco runs grabados reconocidos por pose inicial y, en cualquier otro arranque, cae a una red de caminata antigua no entrenada sobre rollers.
- No hay métricas generales ni evaluación fuera de las cinco salidas oficiales; el único dato cuantitativo es 0,834 s.
- Sesgos conocidos: no disponibles; la dependencia de referencias de ritmo procedentes de terceros (jrubiosainz, rumezhak, GinDuck, alinalabaz) se documenta en la model card.
- El paquete declara 0,0 GB de tamaño y 0 descargas/0 likes en el momento de la consulta; el contenido binario no es verificable desde los metadatos.
- Licencia no disponible: no debe asumirse permisividad comercial. La model card añade una "house rule" honorífica para quien refinase los runs grabados (llamar a su duck "DenRakEiw's Unpaid Intern"), sin valor legal especificado.
- El repositorio de entrenamiento se exportó con cambios sin confirmar, lo que reduce la reproducibilidad exacta.
- No es un modelo de lenguaje: no tiene capacidades de texto, código ni multilingües; su uso queda restringido a locomoción del robot microduck.

## Enlaces

- Hugging Face: https://huggingface.co/DenRakEiw/microduck-quacktum-leap-rollers-v18-own-policy-0834
- Modelo base: https://huggingface.co/a1rb4Ck/microduck-roller-2m
- Repositorio microduck: https://github.com/pollen-robotics/microduck
- Repositorio de entrenamiento: `pollen-robotics/microduck_rl` (rama `denrakeiw-070`, commit `6c0b5d452`)
- Referencias de terceros citadas en la model card: jrubiosainz/microduck-roller-d69-own-policy-4e8c00c8 y jrubiosainz/microduck-roller-d80-own-policy-217a4b96
- Documentación del manifiesto: `docs/policy-manifest.md` en el repositorio del daemon
- Paper, blog y demo: no disponibles
