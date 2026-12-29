# DenRakEiw/microduck-quacktum-leap-rollers-v12-own-policy-0842

## Resumen

`DenRakEiw/microduck-quacktum-leap-rollers-v12-own-policy-0842` es una política de control por refuerzo (policy) para el robot educativo microduck de Pollen Robotics en su variante con ruedas ("rollers"). La publica el usuario DenRakEiw como entrada para la Arena de microduck, una competición de simulación donde se comparan políticas de locomoción.

El modelo parte de la red de marcha de `a1rb4Ck/microduck-roller-2m` como profesora (destilación) y después se optimiza con PPO en una copia en GPU de la física de la Arena para maximizar velocidad. Añade a la observación velocidad, altura, distancia y giro de rueda, con capas ocultas de 384 y 256 neuronas. Resuelve el problema de generar una marcha perpetua (sin condición de terminación) a 50 Hz sobre ruedas.

Es relevante ahora como ejemplo de flujo de trabajo completo de RL para robótica de bajo coste: destilación desde una política pública, entrenamiento PPO en simulador, búsqueda posterior sobre trayectorias y exportación a ONNX autocontenido para despliegue en el robot real.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal de política (MLP) con capas ocultas de 384 y 256 neuronas para la red entrenada; la tarjeta indica que la red entrenada no se incluye en el fichero y que se reproduce una red caminante antigua para arranques no reconocidos |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica; observación de 61 dimensiones a 50 Hz, acción de 14 dimensiones |
| Tipos de cuantizacion | no disponible (exportación en ONNX, sin cuantizaciones publicadas) |
| Idiomas soportados | no aplica (modelo de control robótico) |
| Licencia | no disponible (la tarjeta menciona una "house rule" no vinculante: si se editan o empalman sus trayectorias, el robot debe llamarse "DenRakEiw's Unpaid Intern") |
| Formato de pesos | ONNX (`policy.onnx`) con normalizador de observación embebido; `manifest.json` conforme al esquema 2 del manifiesto de políticas de microduck |

## Arquitectura y entrenamiento

La política es una red de tipo perceptrón multicapa que consume observaciones de 61 dimensiones y emite 14 acciones a 50 Hz. El autor indica que la red entrenada incluye información adicional (velocidad, altura, distancia y giro de rueda) además de lo que ve la red de marcha original. El entrenamiento consta de tres fases: primero destilación de la red de marcha de `a1rb4Ck/microduck-roller-2m` (del que no se usan las tablas de trayectorias grabadas, solo la red), después optimización con PPO en una réplica en GPU de la física de la Arena y finalmente una búsqueda propia sobre las cinco posiciones de salida oficiales para acelerar las trayectorias grabadas.

La red entrenada no se distribuye en el repositorio: el fichero reproduce cinco trayectorias grabadas que se reconocen por la pose inicial, y desde cualquier otra posición de arranque interviene una red caminante antigua del autor no entrenada sobre ruedas. Para parte del entrenamiento se usó como referencia de ritmo (distancia sobre tiempo) la entrada previa `quacktum-leap-rollers-v1-0883` y posteriormente `jrubiosainz/microduck-roller-d69-own-policy-4e8c00c8`, sin reutilizar acciones grabadas de ninguna. El autor contesta que el código se escribió con agentes de IA.

## Capacidades

- Locomoción perpetua sobre ruedas en simulación: contrato de observación de 61 dimensiones y acción de 14 dimensiones a 50 Hz, sin condición de terminación.
- Replay de cinco trayectorias oficiales de la Arena, reconocidas por pose inicial, con 0,842 s de tiempo registrado en la entrada.
- Generalización a arranques distintos: sustituye la política por una red caminante antigua, no entrenada con ruedas.
- Exportación a ONNX con normalizador de observación embebido, apta para carga directa con `robotctl policy load`.
- Soporte de tool calling / function calling: no aplica.
- Capacidades multilingües: no aplica.
- Modos especiales (thinking, visión, audio): no aplica; es una política de control motor.

## Casos de uso

- Docencia de RL aplicado a robótica: la entrada enseña el ciclo destilación, PPO, búsqueda y exportación ONNX sobre el robot microduck (61 entradas, 14 salidas, 50 Hz), adecuado para asignaturas con simuladores ligeros.
- Investigación en participación en Arenas competitivas: sirve como baseline o punto de partida para reglas de puntuación basadas en distancia sobre tiempo en las cinco salidas oficiales.
- Pruebas de herramientas de despliegue de políticas: el `manifest.json` conforme al esquema 2 y el normalizador embebido permiten validar pipelines de carga (`robotctl policy load <slot> ...`) en el demonio de microduck.
- Experimentos de destilación desde políticas públicas: el autor documenta que se puede usar como profesora sin restricciones ("no strings attached") para entrenar políticas propias.
- Comparación de estrategias de marcha: contraponer el enfoque de mantener el cuerpo erguido durante la carrera (idea tomada de `jrubiosainz/microduck-roller-d69-own-policy-4e8c00c8`) frente a la postura agachada de la red profesora.
- Remezcla de trayectorias: el autor permite editar o empalmar sus trayectorias grabadas (con la condición honoraria de renombrar el robot), útil como material de práctica para participantes en la Arena.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

| Metrica | Valor | Notas |
|---|---|---|
| Tiempo registrado | 0,842 s | Indicado en el nombre de la entrada y descrito como tiempo en las cinco salidas oficiales de la Arena |
| Benchmark comparativo (MMLU, HumanEval, GSM8K, etc.) | no disponible | No aplica a una política de control motor |
| Rendimiento frente a otras entradas de la Arena | no disponible | El autor cita referencias de ritmo de `quacktum-leap-rollers-v1-0883` y `jrubiosainz/microduck-roller-d69-own-policy-4e8c00c8`, pero sin cifras comparativas |

## Requisitos de hardware

- VRAM estimada para inferencia: mínima; red MLP de capas ocultas de 384 y 256 neuronas en formato ONNX, ejecutable en CPU.
- GPU recomendadas: no aplica para inferencia; el autor menciona una "GPU copy" del simulador para el entrenamiento PPO, sin especificar modelo de GPU.
- Cabida en GPU de consumo: sí, por el tamaño de la red; también en CPU integrada del robot.
- Opciones de despliegue: `robotctl policy load <slot> DenRakEiw/microduck-quacktum-leap-rollers-v12-own-policy-0842`; el artefacto es `policy.onnx` con normalizador de observación embebido (se alimenta con observaciones crudas). El repositorio de entrenamiento es `pollen-robotics/microduck_rl`, rama `denrakeiw-070`, commit `6c0b5d452`.
- Latencia y throughput estimados: no disponible; el bucle de control especifica 50 Hz y el repositorio publicado ocupa 0,0 GB.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto / observacion | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| DenRakEiw/microduck-quacktum-leap-rollers-v12-own-policy-0842 | Política RL para microduck con ruedas, ONNX | no disponible (capas 384/256) | 61-D obs / 14 acciones a 50 Hz | 0,842 s en cinco salidas oficiales; solo simulación | no disponible | Hugging Face, 0 descargas |
| a1rb4Ck/microduck-roller-2m | Red profesora de marcha para microduck con ruedas | no disponible | no disponible | no disponible | no disponible | Hugging Face; no usa trayectorias grabadas en esta finetune |
| quacktum-leap-rollers-v1-0883 | Entrada previa de la Arena (remezcla de trayectorias de jrubiosainz, rumezhak, GinDuck y alinalabaz) | no disponible | no disponible | 0,883 s según el nombre | no disponible | Referenciada en la model card |
| jrubiosainz/microduck-roller-d69-own-policy-4e8c00c8 | Política de rollers usada como referencia de ritmo | no disponible | no disponible | no disponible | no disponible | Referenciada en la model card |

## Limitaciones y advertencias

- Solo simulación: el autor indica explícitamente "not for a real robot" para esta entrada de la Arena; no debe desplegarse en hardware físico sin validación.
- La red entrenada no está en el fichero: el artefacto reproduce cinco trayectorias grabadas reconocidas por pose inicial. Fuera de esas cinco salidas, se activa una red caminante antigua no entrenada sobre ruedas, con comportamiento no verificado.
- Dependencia de la autoría: los tiempos registrados provienen de una búsqueda posterior sobre las cinco salidas oficiales, por lo que no representan una política generalizable.
- Licencia no disponible: la tarjeta no declara una licencia legal; la "house rule" sobre renombrar el robot a "DenRakEiw's Unpaid Intern" es una petición honoraria, no una cláusula de licencia en sentido jurídico. Revisar antes de usar en producción o distribución.
- Tareas de las que informa el autor: uso como profesora sin restricciones ("no strings attached") y permiso para editar o empalmar trayectorias bajo la condición honoraria citada.
- Buscador/benchmarks: no hay datos de rendimiento comparativo ni métricas reproducibles publicadas más allá del tiempo de 0,842 s.
- Repositorio con tamaño 0,0 GB y 0 descargas, 0 likes: la disponibilidad de pesos concretos en git LFS no está confirmada en la información disponible.
- Idiomas y capacidades textuales: no aplican; no confundir con un modelo de lenguaje.
- El código se escribió con agentes de IA, según el autor; conviene auditar el pipeline antes de reutilizarlo en entornos críticos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/DenRakEiw/microduck-quacktum-leap-rollers-v12-own-policy-0842
- Modelo base: https://huggingface.co/a1rb4Ck/microduck-roller-2m
- Referencia de ritmo previa: https://huggingface.co/jrubiosainz/microduck-roller-d69-own-policy-4e8c00c8
- Repositorio del robot microduck: https://github.com/pollen-robotics/microduck
- Repositorio de entrenamiento RL: `pollen-robotics/microduck_rl`, rama `denrakeiw-070`, commit `6c0b5d452`
- Esquema de manifiesto citado: `docs/policy-manifest.md` del repositorio del demonio
- Artículos, papers o demos adicionales: no disponible
