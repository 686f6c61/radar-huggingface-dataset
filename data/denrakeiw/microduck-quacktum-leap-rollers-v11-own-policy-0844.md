# DenRakEiw/microduck-quacktum-leap-rollers-v11-own-policy-0844

## Resumen
`microduck-quacktum-leap-rollers-v11-own-policy-0844` es una política de control para el robot microduck de Pollen Robotics, orientada a desplazamiento sobre ruedas ("rollers") en el entorno de simulación Arena. Lo publica el usuario DenRakEiw como una entrada de competición y deriva por fine-tuning de la red de marcha de `a1rb4Ck/microduck-roller-2m`. No es un modelo de lenguaje: es una red neuronal de control que consume observaciones de 61 dimensiones y emite 14 acciones a 50 Hz.

El archivo distribuido no contiene la red entrenada, sino una reproducción de cinco trayectorias grabadas que se reconocen por la pose inicial; el paquete pesa 0,0 GB según los metadatos del repositorio y se exporta en ONNX con el normalizador de observaciones incorporado. La red propia (capas ocultas de 384 y 256 neuronas) se entrenó primero imitando la red de marcha de la base y después con PPO sobre una copia GPU de la física de Arena, incorporando velocidad, altura, distancia y giro de rueda como entradas.

Su relevancia es acotada: sirve como referencia técnica de políticas ligeras para robots de escritorio y como material de estudio de pipelines de RL (imitation learning seguido de PPO). No está destinada a un robot real y no se ha publicado evaluación de benchmarks ni licencia explícita.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal feedforward de política (capas ocultas de 384 y 256 neuronas); entrada de 61 dimensiones de observación, salida de 14 acciones a 50 Hz |
| Parametros totales | No disponible |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (no es un modelo de lenguaje) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible (modelo de control robótico, sin capacidades lingüísticas) |
| Licencia | No disponible |
| Formato de pesos | ONNX (`policy.onnx`) con normalizador de observaciones incorporado; manifiesto `manifest.json` (schema 2 de microduck) |

## Arquitectura y entrenamiento
La política es una red de control con dos capas ocultas de 384 y 256 unidades que recibe 61 parámetros de observación y produce 14 acciones discretas/continuas a 50 Hz. Además de la observación estándar de microduck, la red propia incorpora explícitamente velocidad, altura, distancia y giro de rueda. El archivo publicado no contiene esa red: incluye una reproducción de cinco trayectorias grabadas, seleccionadas por reconocimiento de la pose de inicio; desde cualquier otra pose de arranque, entra en juego una red de marcha antigua del mismo autor no entrenada sobre ruedas.

El entrenamiento se estructuró en dos fases: primero imitación de la red de marcha contenida en `a1rb4Ck/microduck-roller-2m` (usada únicamente como profesora, sin reutilizar sus tablas grabadas); después optimización con PPO en una copia GPU de la física de Arena. Como referencia de ritmo (distancia recorrida sobre tiempo) se utilizó inicialmente su entrada anterior `quacktum-leap-rollers-v1-0883` (remix de trayectorias públicas de jrubiosainz, rumezhak, GinDuck y alinalabaz) y más tarde la de `jrubiosainz/microduck-roller-d69-own-policy-4e8c00c8`, sin usar acciones grabadas de ninguna de ellas. Las cinco trayectorias se grabaron sobre los cinco arranques oficiales y se optimizaron con una búsqueda propia. El código se desarrolló con agentes de IA. El resultado publicado corresponde a una entrada de 0,844 s en el registro del autor.

## Capacidades
- Generación de una política de marcha perpetua sobre ruedas para microduck (61-D de observación, 14 acciones, 50 Hz).
- Reproducción determinista de cinco trayectorias concretas en los cinco arranques oficiales de Arena, reconocidas por la pose inicial.
- Fallback a una red de marcha antigua del autor si la pose inicial no coincide con ninguna de las cinco reconocidas.
- Inferencia en ONNX con normalización de observaciones integrada en `policy.onnx` (observaciones en bruto).
- Carga mediante `robotctl policy load <slot> DenRakEiw/microduck-quacktum-leap-rollers-v11-own-policy-0844`.
- No soporta tool calling, agentes, capacidades multilingües, visión, audio ni razonamiento simbólico.

## Casos de uso
- Evaluación de políticas RL para microduck en simulación: la entrada se puede ejecutar en Arena para reproducir cinco trayectorias y comparar ritmo y estabilidad con otras políticas públicas de ruedas, gracias a la detección por pose inicial y a la consistencia de las trayectorias grabadas.
- Línea base de referencia en competiciones de microduck: sirve como resultado de referencia (0,844 s) para medir mejoras de otras aproximaciones con PPO o imitación sobre el mismo entorno.
- Estudio de pipelines de imitación seguida de PPO: la descripción del proceso (profesora `a1rb4Ck/microduck-roller-2m`, después PPO sobre física GPU de Arena, referencia de ritmo de otras políticas) permite documentar y reproducir metodológicamente el flujo.
- Generación de material didáctico sobre RL robótico: al tener un modelo pequeño, sin lenguaje y con un formato ONNX de bajo coste, es adecuado para explicar integración de políticas en un daemon (`robotctl`) y formatos de manifiesto `schema 2`.
- Recolección de trayectorias de referencia para imitación: como las cinco grabaciones ya están optimizadas, pueden proponerse como datos de imitación inicial para nuevas políticas por parte de otros autores (la model card autoriza expresamente el uso como profesor).
- Pruebas de integración del daemon `pollen-robotics/microduck_rl` y del brazo `denrakeiw-070` (commit `6c0b5d452`): útil para validar la carga de políticas, la normalización integrada en ONNX y el flujo de `policy load` en un entorno reproducible.
- Comparativa de estrategias de locomoción: permite contrastar un enfoque de "permanecer erguido durante la carrera" frente a enfoques de agacharse, como inspira el comportamiento observado en `jrubiosainz/microduck-roller-d69-own-policy-4e8c00c8`.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible. El único dato de rendimiento es el tiempo declarado por el autor para la entrada en Arena: 0,844 s, sin comparación tabulada con otras políticas.

## Requisitos de hardware
- VRAM estimada para inferencia: no disponible con cifras; el repositorio mide 0,0 GB, lo que sugiere un artefacto de tamaño mínimo, pero no se publican parámetros del modelo ni del ONNX.
- GPU recomendadas: no disponible; por el tipo de carga (política pequeña sobre robot microduck y simulación de Arena) no se documentan requisitos específicos de GPU para inferencia.
- GPU de consumo: no disponible con confirmación; el tamaño de artefacto indica que probablemente puede ejecutarse en CPU y en cualquier GPU de consumo, pero no se ha verificado en la información disponible.
- Opciones de despliegue: `policy.onnx` con runtime ONNX, carga a través de `robotctl` (daemon de microduck); no se documenta soporte de vLLM, llama.cpp, Ollama ni TGI (no aplica a este tipo de modelo).
- Latencia y throughput: control a 50 Hz según la especificación de la política; no se publican latencias medidas.

## Comparativa con modelos similares

| Modelo | Tipo | Observacion/acciones | Entrenamiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| microduck-quacktum-leap-rollers-v11-own-policy-0844 (este) | Política de control sobre ruedas, ONNX | 61-D / 14 acciones a 50 Hz | Imitación de a1rb4Ck/microduck-roller-2m + PPO en Arena | No disponible | Hugging Face (DenRakEiw) |
| a1rb4Ck/microduck-roller-2m | Política base sobre ruedas, red de marcha | No disponible | No disponible | No disponible | Hugging Face |
| microduck-quacktum-leap-rollers-v1-0883 | Entrada anterior del mismo autor (remix) | No disponible | Remix de trayectorias de jrubiosainz, rumezhak, GinDuck y alinalabaz | No disponible | No disponible en la información |
| jrubiosainz/microduck-roller-d69-own-policy-4e8c00c8 | Política sobre ruedas, referencia de ritmo | No disponible | No disponible | No disponible | Hugging Face |

## Limitaciones y advertencias
- Solo simulación: la model card indica explícitamente "not for a real robot".
- No se distribuye la red entrenada: el archivo contiene una reproducción de cinco trayectorias; la política propia se ejecutará únicamente desde las cinco poses iniciales reconocidas.
- Fallback limitado: desde cualquier otra pose inicial, entra una red de marcha antigua no entrenada para ruedas, lo que puede degradar el comportamiento en Arena.
- Sin licencia declarada: no hay términos explícitos para uso comercial ni restricciones documentadas; la model card incluye una petición de "house rule" (nombrar el proyecto como "DenRakEiw's Unpaid Intern") si se edita o recorta el contenido, no verificable como obligación legal.
- Sin benchmarks públicos ni comparativas cuantitativas más allá del tiempo 0,844 s.
- Código y entrenamiento desarrollados con agentes de IA, sin auditoría publicada.
- Modelo sin capacidades de lenguaje, visión, audio ni tool calling; no sirve para tareas de NLP y cualquier uso fuera de control robótico no está soportado.
- El repositorio tiene 0 descargas y 0 "likes" en el momento de la consulta; el estado de mantenimiento es desconocido.
- Depende de la integración con el daemon de microduck (`pollen-robotics/microduck_rl`, `docs/policy-manifest.md` schema 2) y de la herramienta `robotctl`; versiones distintas pueden no aceptar el manifiesto.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/DenRakEiw/microduck-quacktum-leap-rollers-v11-own-policy-0844
- Modelo base: https://huggingface.co/a1rb4Ck/microduck-roller-2m
- Entrada de referencia de ritmo: https://huggingface.co/jrubiosainz/microduck-roller-d69-own-policy-4e8c00c8
- Repositorio de microduck: https://github.com/pollen-robotics/microduck
- Repositorio de entrenamiento RL: `pollen-robotics/microduck_rl` (rama `denrakeiw-070`, commit `6c0b5d452`)
- Documentación del manifiesto de política: `docs/policy-manifest.md` en el repositorio del daemon (no disponible como URL directa en la información proporcionada)
