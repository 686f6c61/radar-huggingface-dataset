# DenRakEiw/microduck-gradient-ascent-v5-own-policy-0713

## Resumen

`DenRakEiw/microduck-gradient-ascent-v5-own-policy-0713` es una política de control por aprendizaje por refuerzo para el robot bípedo microduck de Pollen Robotics, publicada por el usuario DenRakEiw. La subida corresponde a una entrada de Arena de simulación: el paquete no contiene la red neuronal entrenada, sino la repetición de cinco carreras grabadas sobre los cinco puntos de inicio oficiales del circuito, reconocidos por la pose inicial, y una política antigua de reserva (`songkran-duck_6027`) para cualquier otro punto de partida.

La red que generó las grabaciones es propia del autor: dos capas ocultas de 256 unidades, entrenada primero imitando la política de `dafrost22/microduck-rosscomp-hill-get-your-own-policy` y después optimizada para velocidad con PPO en una réplica en GPU de la física de la Arena. La red añade observaciones de altura, velocidad y distancia respecto a la política base, que la propia Arena no proporciona a las entradas. El marcador declarado es de 0,713 s en las cinco salidas grabadas. El modelo base está identificado por el autor como el de dafrost22, aunque el contenido no deriva de sus carreras grabadas.

El interés de la ficha es limitado pero concreto: sirve como referencia reproducible de una competición de RL aplicada a locomoción bípeda, y como ejemplo de cuándo una «política» en Hugging Face es en realidad una reproducción de trayectorias y no un modelo ejecutable. No está destinado a un robot real: el autor indica explícitamente que es solo simulación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal de política con 2 capas ocultas de 256 unidades (MLP), entrenada con PPO en RL para control de locomoción |
| Parametros totales | no disponible (el fichero publicado no incluye la red; el tamaño del repo es 0,0 GB) |
| Parametros activos | no aplica (no es un modelo MoE) |
| Longitud de contexto | no aplica (política de control; cada decisión es episódica a 50 Hz, sin ventana de contexto) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de robótica, sin capacidades de lenguaje) |
| Licencia | no disponible |
| Formato de pesos | ONNX (`policy.onnx`, normalizador de observaciones incluido) más `manifest.json` según el esquema 2 del manifiesto de políticas de microduck |
| Entrada / salida del controlador | 61 dimensiones de observación, 14 acciones, frecuencia de 50 Hz (política perpetua) |
| Pipeline | robotics |
| Libreria | microduck |
| Repositorio de entrenamiento | `pollen-robotics/microduck_rl`, rama `denrakeiw-070`, commit `6c0b5d452` (exportado con cambios sin confirmar) |

## Arquitectura y entrenamiento

La política entrenada es un perceptrón multicapa pequeño, con dos capas ocultas de 256 unidades, que mapea 61 dimensiones de observación a 14 acciones a 50 Hz. Respecto a la política base de dafrost22, la red descrita incorpora altura, velocidad y distancia como observaciones adicionales. El entrenamiento se hizo en dos fases: primero imitando el comportamiento de la política base incluida en `dafrost22/microduck-rosscomp-hill-get-your-own-policy`, y después optimizando velocidad mediante PPO en una copia en GPU de la física de la Arena. Como referencia de ritmo (distancia sobre tiempo) durante parte del entrenamiento se usó la de dos políticas de `jrubiosainz`, sin emplear ninguna acción grabada de ellas.

El fichero publicado no contiene esa red. Según el autor, la Arena no entrega a las entradas la altura, la velocidad y la distancia que la red necesita, de modo que el ONNX incluido reproduce las cinco carreras grabadas mediante detección de la pose inicial y cae a la política antigua `songkran-duck_6027` desde cualquier otro inicio. El código se desarrolló con agentes de IA. El autor declara que no se usa ninguna carrera grabada de dafrost22, ni entera ni en parte.

## Capacidades

- Control de locomoción bípeda del robot microduck en simulación: política perpetua (bucle abierto hasta nueva orden) cargable en una ranura de política mediante `robotctl policy load <slot> DenRakEiw/microduck-gradient-ascent-v5-own-policy-0713`.
- Reproducción identificada por pose inicial de cinco carreras grabadas en los cinco puntos de inicio oficiales de la Arena.
- Reserva de control mediante la red previa `songkran-duck_6027` cuando la pose de inicio no coincide con ninguna de las cinco registradas.
- Normalización de observaciones integrada en `policy.onnx`: acepta observaciones en bruto sin preprocesado adicional.
- Despliegue declarativo mediante `manifest.json` conforme al esquema 2 del manifiesto de políticas del demonio de microduck.
- Sin capacidades de lenguaje, visión, audio, razonamiento textual, tool calling ni agentes conversacionales.

## Casos de uso

- Evaluación reproducible de una entrada de Arena: el paquete permite a un organizador verificar el tiempo declarado de 0,713 s reproduciendo las cinco carreras y comprobando que la pose de inicio dispara la trayectoria esperada.
- Punto de partida para entrenamiento de nuevas políticas: el autor permite explícitamente usar el modelo como «profesor» sin condiciones y entrenar desde él, aunque el contenido publicado sean trayectorias y no pesos de la red.
- Análisis de locomoción bípeda: las cinco trayectorias grabadas sirven para inspeccionar marchas sobre colina o terreno irregular y comparar ritmos frente a las políticas de jrubiosainz que se usaron como referencia.
- Referencia metodológica de RL: documenta un flujo completo de imitación seguida de PPO en una réplica GPU de la física de un simulador de competición, con un MLP de dos capas de 256 como suficiente para la tarea.
- Banco de pruebas de la herramienta `robotctl`: la combinación de `policy.onnx` y `manifest.json` con esquema 2 valida la carga de políticas por nombre de repositorio en la ranura asignada.
- Estudios sobre remezclas y atribución en competiciones abiertas: la condición informal de llamar a la variante «DenRakEiw's Unpaid Intern» si solo se pule, edita o empalma las carreras es un caso práctico de regla de honor no impositiva por licencia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El único dato de rendimiento aportado por el autor es el tiempo de 0,713 s en las cinco salidas grabadas de la Arena. No hay resultados de comparación en tablas, ni métricas de recompensa, ni curvas de entrenamiento publicadas en la información disponible.

## Requisitos de hardware

- VRAM para inferencia: no disponible; el repo ocupa 0,0 GB y la red no está incluida. Por tamaño (38×61 + 38×38 + 38×14 + sesgos, en el orden de decenas de miles de parámetros) sería desplegable en CPU, aunque este dato es inferencia por arquitectura y no está confirmado en la ficha.
- GPU recomendadas: no disponibles. El entrenamiento descrito se ejecutó con PPO sobre una copia GPU de la física de la Arena, sin especificar modelo.
- Cabe en GPU de consumo: no disponible como dato publicado; por el tamaño declarado de la arquitectura, la inferencia sería viable en CPU o en cualquier GPU de consumo con runtime ONNX.
- Opciones de despliegue: `robotctl policy load <slot> DenRakEiw/microduck-gradient-ascent-v5-own-policy-0713` en el demonio de microduck; ejecución del ONNX con un runtime ONNX estándar. No hay soporte declarado en vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: la política base está parametrizada a 50 Hz (20 ms por ciclo); no se publican medidas de latencia real ni de throughput del paquete.

## Comparativa con modelos similares

| Modelo | Tipo | Contexto / control | Entrada / salida | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DenRakEiw/microduck-gradient-ascent-v5-own-policy-0713 | Política de RL (red 2×256) más repetición de carreras | 50 Hz, perpetua | 61 obs / 14 acciones | no disponible | HF, 0 descargas, 0 likes; solo simulación |
| dafrost22/microduck-rosscomp-hill-get-your-own-policy | Política de RL (modelo base) | 50 Hz | 61 obs / 14 acciones | no disponible | HF; invita a seguir entrenando desde ella |
| jrubiosainz/microduck-hill-d36-own-policy-64d902d3 | Política de RL, referencia de ritmo | 50 Hz | no disponible | no disponible | HF |
| jrubiosainz/microduck-hill-d46-own-policy-d22fe3a6 | Política de RL, referencia de ritmo | 50 Hz | no disponible | no disponible | HF |

No hay datos de rendimiento comparativos publicados en la información disponible; los cuatro modelos pertenecen a la misma familia de políticas para el mismo robot y la misma competición.

## Limitaciones y advertencias

- Solo simulación: el autor advierte explícitamente de que no se use en un robot real.
- El fichero no incluye la red explicada: solo reproduce cinco carreras a partir de la pose inicial. Su comportamiento fuera de esos cinco inicios es el de una política anterior (`songkran-duck_6027`), no el de la red v5.
- Dependencia de altura, velocidad y distancia: esas observaciones son necesarias para la red descrita y no las suministra la Arena, lo que explica el formato de repetición publicado.
- Licencia no disponible: se ignora la condición legal de reutilización; la regla de nombrar la variante «DenRakEiw's Unpaid Intern» es un acuerdo «on your honour», sin fuerza contractual.
- Entrenamiento con referencias de terceros: parte del entrenamiento usó el ritmo de dos modelos de jrubiosainz y arrancó de una política de dafrost22; la exportación se hizo desde un checkout con cambios sin confirmar y código escrito con agentes de IA, lo que complica la trazabilidad de los experimentos.
- Popularidad nula: 0 descargas y 0 likes en el momento de la consulta; sin validación independiente del tiempo declarado de 0,713 s.
- No hay idiomas, benchmarks, cuantizaciones ni datos de sesgo o alucinación aplicables: no es un modelo de lenguaje.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/DenRakEiw/microduck-gradient-ascent-v5-own-policy-0713
- Modelo base: https://huggingface.co/dafrost22/microduck-rosscomp-hill-get-your-own-policy
- Referencia de ritmo: https://huggingface.co/jrubiosainz/microduck-hill-d36-own-policy-64d902d3
- Referencia de ritmo: https://huggingface.co/jrubiosainz/microduck-hill-d46-own-policy-d22fe3a6
- Proyecto microduck: https://github.com/pollen-robotics/microduck
- Repositorio de entrenamiento: `pollen-robotics/microduck_rl`, rama `denrakeiw-070`, commit `6c0b5d452`
- Écificación del manifiesto: `docs/policy-manifest.md` en el repositorio del demonio de microduck
