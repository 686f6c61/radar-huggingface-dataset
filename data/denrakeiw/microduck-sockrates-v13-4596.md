# DenRakEiw/microduck-sockrates-v13-4596

## Resumen

`microduck-sockrates-v13-4596` es una política de control para el robot bípedo microduck de Pollen Robotics, publicada por el usuario DenRakEiw el 26 de diciembre de 2026. No es un modelo de lenguaje: se trata de una política de aprendizaje por refuerzo que recibe observaciones de 61 dimensiones y emite 14 acciones a 50 Hz, exportada en formato ONNX para su carga directa en el demonio de control del robot (`robotctl`). Su pipeline en Hugging Face es `robotics`.

El modelo es un finetune de `alinalabaz/microduck-sock-heist-tape-v14` y resuelve una tarea muy concreta de una competición de simulación: completar el recorrido «sockrates» en el menor tiempo posible. Según la model card, el mejor tiempo registrado es de 4,596 s, y la política se construye como un remix de cinco «tapes» de acciones fijas, una por cada semilla oficial (1 a 5), con tiempos de 4,465 s, 4,910 s, 4,485 s, 4,490 s y 4,630 s respectivamente. Si el arranque no coincide con ninguna de esas poses, la política recurre a una red anterior del propio autor (`songkran-duck_6027`), que ejecuta una marcha. El autor indica explícitamente que se trata de una entrada de arena, solo para simulación y no para un robot real.

Su relevancia es limitada fuera del ecosistema microduck: el repositorio ocupa 0,0 GB, no tiene descargas ni «likes», y la información pública disponible se reduce a la model card. Aun así, documenta un patrón interesante de ingeniería colaborativa en RL robótico: cadenas de finetunes derivados unos de otros, con atribución explícita de autores y de trayectorias base.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Política de aprendizaje por refuerzo con observaciones de 61 dimensiones y 14 acciones a 50 Hz (arquitectura de red no detallada) |
| Parámetros totales | No disponible |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (política reactiva perpetua, sin contexto textual) |
| Tipos de cuantización | No disponible; se distribuye como ONNX sin cuantización documentada |
| Idiomas soportados | No disponibles (no es un modelo de lenguaje) |
| Licencia | No disponible |
| Formato de pesos | ONNX (`policy.onnx`), con normalizador de observaciones integrado; manifiesto en `manifest.json` (esquema 2) |
| Modelo base | `alinalabaz/microduck-sock-heist-tape-v14` (finetune) |
| Librería | `microduck` |
| Pipeline | `robotics` |
| Frecuencia de control | 50 Hz |
| Tamaño del repositorio | 0,0 GB |

## Arquitectura y entrenamiento

La model card no describe la topología de la red neuronal (número de capas, tipo de capas ni parámetros). Lo que sí se documenta es la interfaz de la política: 61 entradas de observación y 14 salidas de acción a 50 Hz, con un comportamiento «perpetuo», es decir, que se ejecuta de forma continua hasta que se le indique lo contrario. El normalizador de observaciones está embebido en `policy.onnx`, de modo que el consumidor debe alimentar observaciones en bruto.

El entrenamiento se realizó con el repositorio `pollen-robotics/microduck_rl`, rama `denrakeiw-070`, commit `6c0b5d452`, y el autor advierte de que la exportación procede de un checkout con cambios sin confirmar. La política resultante es un remix de cinco tapes de acciones fijas, reconocidas según la pose de arranque: las semillas 1, 2 y 5 incorporan una nueva primera pierna basada en el arranque en cuclillas profunda de `dafrost22/microduck-rosscomp-shuffle-v1` (entrada de esprint de 2 m, tomada de los runs de `alinalabaz/microduck-sprint-tape-v5`) y adaptada mediante búsqueda propia, con lo que el pato se detiene entre 7 y 8 cm más adelante en el semáforo en rojo. Las segundas piernas siguen los runs de Sockrates v9 y se mejoraron con búsqueda propia. Las semillas 3 y 4 proceden de runs propios de Sockrates v8, iniciados desde `rumezhak/microduck-sock-heist-composite-v20`.

La cadena de atribución incluye a `rumezhak`, `alinalabaz`, `jrubiosainz`, `dafrost22`, `bp-tsuji`, `HlibPlakhtii`, `lphatnguyen` y `a1rb4Ck`, y el autor invita a abrir una discusión si algún autor original objeta el uso de sus trayectorias. No se documentan detalles del algoritmo de RL, del número de pasos de entrenamiento ni de la composición del entorno de simulación.

## Capacidades

- Control locomotor bípedo del robot microduck en simulación, con observaciones de 61 dimensiones y 14 acciones a 50 Hz.
- Ejecución perpetua de una marcha cargada en una ranura de política (`robotctl policy load <slot>`).
- Reconocimiento de la pose de arranque para seleccionar uno de cinco tapes de acciones fijas, uno por semilla oficial.
- Finalización del recorrido «sockrates» con tiempos entre 4,465 s y 4,910 s según la semilla.
- Marcha de respaldo (`songkran-duck_6027`) cuando el arranque no corresponde a ninguna de las cinco poses reconocidas.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni capacidades multilingües, al no ser un modelo de lenguaje.
- No dispone de modo «thinking», visión ni audio.

## Casos de uso

- Evaluación de políticas en la arena de simulación de microduck: la política puede cargarse en una ranura con `robotctl policy load` y ejecutarse sobre las cinco semillas oficiales para reproducir los tiempos declarados (4,465 s en semilla 1, 4,910 s en semilla 2, 4,485 s en semilla 3, 4,490 s en semilla 4 y 4,630 s en semilla 5).
- Punto de partida para finetuning en RL: al ser un finetune de `alinalabaz/microduck-sock-heist-tape-v14` y estar asociado al repositorio `pollen-robotics/microduck_rl`, sirve como inicialización para búsquedas posteriores sobre las trayectorias ya optimizadas.
- Estudio de cadenas de derivación en RL robótico: permite analizar cómo se propagan mejoras entre políticas encadenadas (Sockrates v4, v5, v8, v9, v12, v13; tape-v11, v12, v13, v14; composite-v18, v19, v20) y qué gana cada eslabón.
- Validación de la interfaz `policy.onnx` y del manifiesto: útil para comprobar que la integración del normalizador de observaciones en el ONNX y el esquema 2 de `manifest.json` funcionan con el demonio de control.
- Baseline para comparar estrategias de arranque: la sustitución del arranque en cuclillas profunda por el arranque de esprint de 2 m con parada 7-8 cm más adelante en el semáforo ofrece una comparación directa frente a Sockrates v12.
- Docencia y divulgación sobre RL aplicado a robótica de bajo coste: el conjunto (microduck + repositorio público + manifiesto de política) permite mostrar el ciclo completo de entrenamiento en simulación y despliegue de una política en un robot real, siempre que no se use esta política en concreto en hardware por la advertencia del autor.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. Los únicos datos cuantitativos de rendimiento son los tiempos de recorrido por semilla declarados en la model card:

| Semilla | Tiempo (s) | Observaciones |
|---|---|---|
| 1 | 4,465 | 10 ms más rápido que en Sockrates v12; primera pierna nueva |
| 2 | 4,910 | 5 ms más rápido que en Sockrates v12; primera pierna nueva |
| 3 | 4,485 | Run propio de Sockrates v8 sobre composite-v20 |
| 4 | 4,490 | Run propio de Sockrates v8 sobre composite-v20 |
| 5 | 4,630 | Primera pierna nueva; segunda pierna de v9 mejorada |
| Mejor global | 4,596 | Valor que da nombre a la política (v13-4596) |

## Requisitos de hardware

- VRAM estimada: no disponible; el tamaño de la red no se documenta y el repositorio ocupa 0,0 GB, lo que sugiere un peso muy reducido.
- GPU recomendadas: no disponibles; al ser una política de control a 50 Hz con un `policy.onnx` de tamaño no publicado, lo previsible es que se ejecute en CPU del propio robot o en un SBC de bajo consumo, pero el dato no está confirmado.
- ¿Cabe en GPU de consumo? No hay información específica; la inferencia en tiempo real a 50 Hz hace verosímil que ni siquiera requiera GPU, si bien no se puede afirmar sin datos de la red.
- Opciones de despliegue: `robotctl` (demonio de control de microduck, comando `sudo robotctl policy load <slot> DenRakEiw/microduck-sockrates-v13-4596`) y cualquier runtime ONNX capaz de cargar `policy.onnx` con el normalizador integrado.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Base | Licencia | Estado | Contexto / interfaz | Rendimiento declarado |
|---|---|---|---|---|---|---|
| `DenRakEiw/microduck-sockrates-v13-4596` | Política RL (microduck) | `alinalabaz/microduck-sock-heist-tape-v14` | No disponible | Publicado 2026-12-26; 0 descargas, 0 likes | 61 obs / 14 act a 50 Hz | Mejor tiempo 4,596 s; semillas 4,465-4,910 s |
| `alinalabaz/microduck-sock-heist-tape-v14` | Política RL (microduck) | `alinalabaz` tape-v12 (según cadena de atribución) | No disponible | Disponible | No disponible | No disponible |
| `alinalabaz/microduck-sock-heist-tape-v11` | Política RL (microduck) | `rumezhak/microduck-sock-heist-composite-v20` | No disponible | Disponible | No disponible | No disponible |
| `dafrost22/microduck-rosscomp-shuffle-v1` | Política RL (microduck) | No disponible | No disponible | Disponible | No disponible | No disponible |
| `rumezhak/microduck-sock-heist-composite-v20` | Política RL (microduck) | No disponible | No disponible | Disponible | No disponible | No disponible |

Las alternativas listadas pertenecen exclusivamente a la cadena de derivación del propio modelo; no se dispone de datos públicos sobre parámetros, contexto ni rendimiento comparativo de ninguna de ellas. No se han encontrado modelos comparables fuera de la familia microduck.

## Limitaciones y advertencias

- El autor declara explícitamente «simulation only, not for a real robot»: la política está destinada a la arena de simulación y no debe utilizarse en un robot físico.
- Licencia no disponible: sin licencia explícita no hay autorización clara para uso comercial ni para redistribución, y la propia cadena de derivación de finetunes plantea dudas sobre los derechos de las trayectorias reutilizadas.
- La política es un remix de cinco tapes fijos reconocidos por la pose de arranque: cualquier arranque fuera de esas cinco poses activa la red de respaldo `songkran-duck_6027`, cuyo rendimiento no se cuantifica.
- Rendimiento altamente especializado: los tiempos de 4,465 a 4,910 s solo tienen sentido en el recorrido y las condiciones de la tarea «sockrates»; no se generaliza a otras tareas de locomoción.
- Entrenamiento no reproducible: la exportación procede de un checkout de `pollen-robotics/microduck_rl` (rama `denrakeiw-070`, commit `6c0b5d452`) con cambios sin confirmar.
- Dependencia de búsqueda manual y de trayectorias ajenas: las mejoras se atribuyen a búsqueda propia sobre runs de terceros, y el autor pide que otros autores abran una discusión si objetan el uso de sus trayectorias.
- Sesgos y riesgo de alucinación: no aplican en el sentido habitual al no ser un modelo de lenguaje; el riesgo equivalente es la degradación de la marcha ante poses de arranque o condiciones de simulación no contempladas.
- No hay información sobre robustez frente a perturbaciones, ruido en las observaciones ni variaciones de la dinámica del simulador.

## Enlaces

- Hugging Face: https://huggingface.co/DenRakEiw/microduck-sockrates-v13-4596
- Modelo base: https://huggingface.co/alinalabaz/microduck-sock-heist-tape-v14
- Repositorio del robot microduck (Pollen Robotics): https://github.com/pollen-robotics/microduck
- Repositorio de entrenamiento RL: `pollen-robotics/microduck_rl`, rama `denrakeiw-070`, commit `6c0b5d452` (sin URL directa proporcionada)
- Documentación del manifiesto de políticas: `docs/policy-manifest.md` en el repositorio del demonio (sin URL directa proporcionada)
- Modelos enlazados en la model card (sin URL directa proporcionada): `dafrost22/microduck-rosscomp-shuffle-v1`, `alinalabaz/microduck-sprint-tape-v5`, `alinalabaz/microduck-sock-heist-tape-v11`, `alinalabaz/microduck-sock-heist-tape-v12`, `alinalabaz/microduck-sock-heist-tape-v13`, `rumezhak/microduck-sock-heist-composite-v18`, `rumezhak/microduck-sock-heist-composite-v19`, `rumezhak/microduck-sock-heist-composite-v20`, `jrubiosainz/sock-heist-tide-fe6ff63f`, `jrubiosainz/sock-heist-tide2-815928ba`
