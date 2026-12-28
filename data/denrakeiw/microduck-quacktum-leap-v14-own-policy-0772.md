# DenRakEiw/microduck-quacktum-leap-v14-own-policy-0772

## Resumen

`DenRakEiw/microduck-quacktum-leap-v14-own-policy-0772` es una política de control entrenada con aprendizaje por refuerzo para el robot cuadrúpedo de código abierto microduck de Pollen Robotics. El autor, DenRakEiw, parte de la política `dafrost22/microduck-rosscomp-hill-get-your-own-policy` y la afina mediante PPO en una copia en GPU de la física de la Arena, buscando maximizar la velocidad de marcha.

El artefacto publicado no contiene la red neuronal entrenada, sino un conjunto de grabaciones en formato ONNX que se reproducen cuando la pose inicial coincide con uno de los cinco puntos de partida oficiales de la Arena. Para cualquier otra pose se delega en una política anterior del mismo autor, `songkran-duck_6027`. La entrada es un vector de observación de 61 dimensiones y la salida son 14 acciones a 50 Hz, con un normalizador integrado en `policy.onnx`.

El modelo es relevante como ejemplo de política de locomoción para robótica de bajo coste y de publicación de artefactos en el ecosistema microduck, aunque su alcance es estrictamente de simulación y de reproducción de trayectorias grabadas en un entorno concreto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal fully-connected con dos capas ocultas de 256 neuronas (política de RL); el archivo publicado contiene reproducción de trayectorias en ONNX, no la red entrenada |
| Parametros totales | No disponible (la model card indica dos capas ocultas de 256, sin detallar dimensión de entrada; la observación es de 61 dimensiones) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica; política perpetua de control a 50 Hz con observación de 61 dimensiones |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible (modelo de robótica, no lingüístico) |
| Licencia | No disponible (la model card menciona una "house rule" informal: si se edita la política, debe llamarse "DenRakEiw's Unpaid Intern") |
| Formato de pesos | ONNX (`policy.onnx`) con normalizador integrado y manifiesto `manifest.json` conforme al esquema 2 del microduck policy manifest |

## Arquitectura y entrenamiento

La política original es una red densa más pequeña que la de la política base: dos capas ocultas de 256 neuronas que reciben adicionalmente altura, velocidad y distancia, variables que la Arena no proporciona a las entradas oficiales. Primero se realizó un aprendizaje por imitación de la marcha de la política de `dafrost22` (que invita a continuar su entrenamiento) y después un ajuste fino con PPO en un entorno de física GPU que replica la Arena. Parte del entrenamiento usó como referencia de ritmo las políticas de `jrubiosainz` (`microduck-sprint-d60-own-policy-2d36c605` y `microduck-sprint-d61-own-policy-3c183e89`), sin emplear acciones grabadas de ellas ni carreras de `dafrost22`.

El entrenamiento se hizo en el repositorio `pollen-robotics/microduck_rl`, rama `denrakeiw-070`, commit `6c0b5d452`, exportado desde una copia con cambios sin confirmar. El código se escribió con agentes de IA. Como la red entrenada necesita observaciones (altura, velocidad y distancia) que la Arena no expone, el artefacto publicado omite la red y, en su lugar, reproduce cinco carreras grabadas desde las poses iniciales oficiales, reconocidas por la pose de partida. Para otras poses se recurre a la política `songkran-duck_6027`.

## Capacidades

- Generación de trayectorias de marcha para el robot microduck en simulación (no en robot real, según el autor).
- Reproducción exacta de cinco carreras grabadas desde las poses iniciales oficiales de la Arena, reconocidas a partir de la pose de inicio.
- Política perpetua: se ejecuta de forma continua hasta que se indique lo contrario, con observación de 61 dimensiones y salida de 14 acciones a 50 Hz.
- Normalizador de observaciones integrado en `policy.onnx`, de modo que se alimentan observaciones en bruto.
- Fallback a una política anterior (`songkran-duck_6027`) cuando la pose inicial no coincide con ninguno de los cinco arranques conocidos.
- No dispone de tool calling, capacidades de lenguaje, visión ni razonamiento multi-paso; es una política de control exclusivamente.

## Casos de uso

- Evaluación de locomoción en el entorno Arena: se carga la política con `robotctl policy load <slot> DenRakEiw/microduck-quacktum-leap-v14-own-policy-0772` y se comparan los tiempos de las cinco carreras grabadas (0,772 s) con los de otras entradas de la Arena.
- Reproducción de demostraciones para análisis de gaita y estabilidad: al cargar el ONNX desde las poses oficiales, el sistema reproduce trayectorias ya validadas, útil para depurar el daemon o el propio entorno de simulación sin depender de inferencia en tiempo real.
- Pruebas de integración del ecosistema microduck: el manifiesto `manifest.json` sigue el esquema 2 del microduck policy manifest, por lo que la política sirve como caso de prueba de carga de políticas en el daemon `robotctl`.
- Punto de partida para ajuste fino propio: la model card invita explícitamente a usar la política como base para entrenar nuevas políticas con PPO, útil para investigadores que quieran partir de una marcha ya funcional en la física de la Arena.
- Comparativa de técnicas de búsqueda y optimización de trayectorias: las cinco carreras se aceleraron con una búsqueda propia, lo que permite medir el impacto de la optimización sobre grabaciones ya válidas.
- Docencia en robótica con refuerzo: ejemplo compacto de pipeline completo (imitación de una política base, PPO en un simulador físico, exportación a ONNX con manifiesto) para ilustrar el ciclo de vida de una política de locomoción.
- No es adecuado para despliegue en un robot físico: el propio autor indica "simulation only, not for a real robot".

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El único dato cuantitativo reportado en la model card es un tiempo de 0,772 s para las cinco carreras grabadas en la Arena, sin comparativa formal frente a otras políticas.

## Requisitos de hardware

- Inferencia de la política original (red de 2x256): no se publican requisitos; por tamaño, es compatible con ejecución en CPU, aunque el archivo publicado no contiene la red entrenada.
- El artefacto publicado (`policy.onnx`) se limita a reproducción de trayectorias; los requisitos de cómputo son mínimos, no disponibles en la información proporcionada.
- GPU recomendadas: no disponibles.
- No hay datos sobre encaje en GPU de consumo, latencia ni throughput.
- Opciones de despliegue: carga mediante el daemon microduck con `robotctl policy load <slot> <repo>`, usando `manifest.json` y `policy.onnx`; no se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a este tipo de política).

## Comparativa con modelos similares

| Modelo | Familia | Relación | Contexto / observación | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DenRakEiw/microduck-quacktum-leap-v14-own-policy-0772 | Microduck (política RL) | Este modelo | 61-D obs, 14 acciones, 50 Hz | No disponible | Hugging Face |
| dafrost22/microduck-rosscomp-hill-get-your-own-policy | Microduck (política RL) | Base (finetune) | No disponible | No disponible | Hugging Face |
| jrubiosainz/microduck-sprint-d60-own-policy-2d36c605 | Microduck (política RL) | Referencia de ritmo | No disponible | No disponible | Hugging Face |
| jrubiosainz/microduck-sprint-d61-own-policy-3c183e89 | Microduck (política RL) | Referencia de ritmo | No disponible | No disponible | Hugging Face |

No hay datos de rendimiento comparado (tiempos de carrera, métricas de PPO, etc.) en la información proporcionada para establecer una comparativa numérica.

## Limitaciones y advertencias

- El autor declara explícitamente que es solo de simulación y no debe usarse en un robot real.
- El artefacto publicado no contiene la red entrenada; reproduce cinco carreras grabadas y solo funciona con las poses iniciales oficiales de la Arena. Para cualquier otro arranque usa la política anterior `songkran-duck_6027`, que no está incluida ni documentada en esta ficha.
- La licencia no está disponible, por lo que el uso comercial de la política y de las grabaciones no puede verificarse. La "house rule" del autor (renombrar la política editada a "DenRakEiw's Unpaid Intern") es una petición informal, no una licencia técnica.
- Sesgos y alucinaciones no aplican en el sentido lingüístico, pero sí hay riesgo de generalización nula fuera de las condiciones de la Arena (física, cronología y puntos de partida concretos).
- El código se generó con agentes de IA y se exportó desde una copia con cambios sin confirmar (`commit 6c0b5d452`), lo que dificulta la reproducibilidad exacta del entrenamiento.
- La dimensión exacta de entrada/salida de la red o su tamaño de parámetros no está detallada en la ficha más allá de "dos capas ocultas de 256".
- No se incluyen datos de benchmarks, latencia, throughput ni requisitos de hardware.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/DenRakEiw/microduck-quacktum-leap-v14-own-policy-0772
- Modelo base: https://huggingface.co/dafrost22/microduck-rosscomp-hill-get-your-own-policy
- Referencia de ritmo d60: https://huggingface.co/jrubiosainz/microduck-sprint-d60-own-policy-2d36c605
- Referencia de ritmo d61: https://huggingface.co/jrubiosainz/microduck-sprint-d61-own-policy-3c183e89
- Proyecto microduck: https://github.com/pollen-robotics/microduck
- Repositorio de entrenamiento RL: `pollen-robotics/microduck_rl`, rama `denrakeiw-070`, commit `6c0b5d452` (sin URL directa en la información proporcionada)
- Documentación del manifiesto de políticas: `docs/policy-manifest.md` en el repositorio del daemon (sin URL directa en la información proporcionada)
