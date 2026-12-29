# DenRakEiw/microduck-quacktum-leap-rollers-v20-own-policy-0832

## Resumen
`DenRakEiw/microduck-quacktum-leap-rollers-v20-own-policy-0832` es una política de control (policy) para el robot microduck de Pollen Robotics, entrenada mediante aprendizaje por refuerzo para desplazarse sobre ruedas (rollers) dentro de la Arena de simulación de microduck. Lo publica el usuario DenRakEiw como variante afinada (finetune) del modelo base `a1rb4Ck/microduck-roller-2m`, y su artefacto principal es un fichero `policy.onnx` acompañado de un `manifest.json` compatible con el esquema 2 del daemon de microduck.

El modelo resuelve el problema de generar una política de marcha perpetua sobre rollers que alcance un tiempo de 0,832 s en las cinco salidas oficiales de la Arena, con una velocidad (distancia/tiempo) superior a la de la entrada anterior del mismo autor, `quacktum-leap-rollers-v1-0883`. La red subyacente es un MLP de capas ocultas 384 y 256, inicializada por destilación de la red de marcha de `a1rb4Ck/microduck-roller-2m` y después optimizada con PPO en una copia GPU de la física de la Arena.

El detalle relevante para evaluadores es que el fichero publicado es, en la práctica, un reproductor de las cinco trayectorias grabadas: la red entrenada no se incluye porque la Arena no expone al agente la velocidad, la altura, la distancia y el giro de rueda que la red necesita como observación. Desde cualquier postura inicial distinta de las cinco oficiales, el sistema recurre a una red de caminata antigua no entrenada para rollers.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MLP (capas ocultas de 384 y 256 neuronas); fichero publicado = reproductor de cinco trayectorias grabadas con ONNX |
| Parametros totales | No disponible (el nombre del base sugiere ~2 M, no confirmado para este modelo) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (política de control a 50 Hz, observación de 61 dimensiones, 14 acciones) |
| Tipos de cuantizacion | No disponible (exportación ONNX con normalizador de observaciones embebido) |
| Idiomas soportados | No disponible (el modelo no procesa lenguaje natural) |
| Licencia | No disponible |
| Formato de pesos | ONNX (`policy.onnx`) + `manifest.json` (esquema 2 del manifiesto de políticas de microduck) |

## Arquitectura y entrenamiento
La red es un perceptrón multicapa con capas ocultas de 384 y 256 unidades que consume las 61 dimensiones de observación del microduck ampliadas con velocidad, altura, distancia y giro de rueda, y emite las 14 acciones del robot a 50 Hz. El entrenamiento se realizó en dos fases: primero, imitación de la red de marcha contenida en `a1rb4Ck/microduck-roller-2m` (sin usar las tablas grabadas de ese repositorio); después, optimización de velocidad con PPO en una réplica en GPU de la física de la Arena.

Como referencias de ritmo (distancia/tiempo) durante el entrenamiento se emplearon primero la entrada previa del propio autor, `quacktum-leap-rollers-v1-0883` (a su vez remezcla de ejecuciones públicas de jrubiosainz, rumezhak, GinDuck y alinalabaz), y más tarde `jrubiosainz/microduck-roller-d69-own-policy-4e8c00c8` y `jrubiosainz/microduck-roller-d80-own-policy-217a4b96`. En ningún caso se reutilizan sus acciones grabadas. Las cinco ejecuciones finales se grabaron en las cinco salidas oficiales y se aceleraron con una búsqueda propia. El código de entrenamiento reside en `pollen-robotics/microduck_rl`, rama `denrakeiw-070`, commit `6c0b5d452`, exportado desde un checkout con cambios sin confirmar.

## Capacidades
- Locomoción sobre rollers en las cinco posturas iniciales oficiales de la Arena, con un tiempo de 0,832 s.
- Política perpetua: se ejecuta de forma continua hasta recibir orden de parada, como una marcha cargada en un slot de política.
- Observación de 61 dimensiones y 14 acciones a 50 Hz, con el normalizador de observaciones integrado en `policy.onnx` (se alimentan observaciones en bruto).
- Selección por postura inicial: identifica las cinco salidas grabadas y reproduce la trayectoria correspondiente.
- No tiene capacidades de lenguaje, visión, audio, tool calling, agentes ni razonamiento multi-paso.
- No es un modelo generativo de texto: la etiqueta `pipeline: robotics` lo sitúa exclusivamente en el dominio de control robótico.

## Casos de uso
- Evaluación en la Arena de simulación de microduck: cargar la política con `sudo robotctl policy load <slot> DenRakEiw/microduck-quacktum-leap-rollers-v20-own-policy-0832` y comparar el tiempo de 0,832 s frente a otras entradas.
- Línea base para destilación (como docente): el autor permite explícitamente usarlo como profesor para entrenar políticas propias, útil para inicializar experimentos de RL sobre rollers.
- Referencia de ritmo en PPO: usar los tiempos registrados como objetivo de velocidad en réplicas de la física de la Arena.
- Prueba de integración del daemon de microduck: validar la carga de manifiestos en esquema 2 y el flujo de slots de política antes de desplegar políticas nuevas.
- Comparación de técnicas de aceleración de trayectorias (búsqueda propia frente a RL puro) sobre las cinco salidas oficiales.
- Estudio de metodologías de entrenamiento asistido por agentes de IA, dado que el autor documenta que el código se escribió con agentes.
- Exploración de política condicionada a estado (velocidad, altura, distancia, giro de rueda) en entornos que sí expongan esas variables al agente.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible. El único dato cuantitativo aportado por el autor es el tiempo de 0,832 s de la entrada, sin tabla comparativa ni métricas por salida.

## Requisitos de hardware
- Inferencia: el repo ocupa 0,0 GB y el artefacto es un ONNX de MLP con capas de 384 y 256 neuronas; la carga en CPU es trivial y se espera latencia muy inferior a los 20 ms de periodo de control a 50 Hz (estimación no medida).
- GPU: no se requieren GPU para la ejecución. Para el entrenamiento (PPO en réplica GPU de la física) no hay datos de GPU concretos; se asume cualquier acelerador CUDA convencional, sin cifra confirmada.
- GPU de consumo: cabe en CPU o en cualquier GPU de consumo; no se especifica modelo recomendado.
- Despliegue: `robotctl policy load <slot>` sobre el daemon de microduck, con `policy.onnx` y `manifest.json`. No se documentan despliegues con vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles de forma medida; el único requisito temporal es el ciclo de 50 Hz de microduck.

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros | Contexto / observación | Rendimiento declarado | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| DenRakEiw/microduck-quacktum-leap-rollers-v20-own-policy-0832 | Política RL sobre rollers (ONNX) | No disponible | 61-D obs, 14 acciones, 50 Hz | 0,832 s | No disponible | Hugging Face |
| a1rb4Ck/microduck-roller-2m | Política base (rollers) | ~2 M (por nombre) | No disponible | No disponible | No disponible | Hugging Face |
| DenRakEiw/...-v1-0883 (entrada previa del autor) | Política RL sobre rollers | No disponible | No disponible | 0,883 s (según nombre de la entrada) | No disponible | No disponible en la información |
| jrubiosainz/microduck-roller-d69-own-policy-4e8c00c8 | Política RL sobre rollers | No disponible | No disponible | No disponible | No disponible | Hugging Face |

## Limitaciones y advertencias
- Solo simulación: el autor indica explícitamente "simulation only, not for a real robot".
- El fichero publicado no contiene la red entrenada, sino las cinco trayectorias grabadas reproducidas a partir de la postura inicial; no generaliza a posturas distintas.
- Desde cualquier otra postura inicial actúa una red de caminata anterior no entrenada con rollers, con comportamiento no garantizado.
- La licencia no está declarada en el repositorio; no hay permiso claro para uso comercial más allá de la invitación informal del autor a usarlo como profesor.
- Existe una "regla de la casa" no vinculante: si se pule, edita o empalma las ejecuciones grabadas, la política resultante debe llamarse "DenRakEiw's Unpaid Intern"; conviene tenerlo en cuenta por atribución.
- El modelo se exportó desde un checkout con cambios sin confirmar (commit `6c0b5d452`), lo que reduce la reproducibilidad exacta del entrenamiento.
- Riesgo de alucinación no aplica (no es un modelo de lenguaje); el riesgo equivalente es la divergencia entre el reproductor y el comportamiento físico real.
- Sin IDs de modelo comparables ni datos de sesgo; no hay evaluación independiente publicada.
- 0 descargas y 0 likes en el momento de la consulta: no existe validación de terceros.

## Enlaces
- Hugging Face: https://huggingface.co/DenRakEiw/microduck-quacktum-leap-rollers-v20-own-policy-0832
- Modelo base: https://huggingface.co/a1rb4Ck/microduck-roller-2m
- Repositorio del robot microduck: https://github.com/pollen-robotics/microduck
- Repositorio de RL de microduck (rama `denrakeiw-070`, commit `6c0b5d452`): `pollen-robotics/microduck_rl`
- Referencia de ritmo: https://huggingface.co/jrubiosainz/microduck-roller-d69-own-policy-4e8c00c8
- Referencia de ritmo: https://huggingface.co/jrubiosainz/microduck-roller-d80-own-policy-217a4b96
