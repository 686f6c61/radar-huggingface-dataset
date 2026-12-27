# DenRakEiw/microduck-quacktum-leap-v7-own-policy-0780

## Resumen

`microduck-quacktum-leap-v7-own-policy-0780` es una política de control (policy) para el robot educativo microduck de Pollen Robotics, no un modelo de lenguaje. Se distribuye en formato ONNX dentro de un repositorio con `manifest.json` conforme al esquema 2 del manifiesto de políticas del daemon de microduck, y su pipeline declarado en Hugging Face es `robotics`. La tarea es generar una marcha continua a 50 Hz a partir de una observación de 61 dimensiones y 14 acciones, y se ha entrenado con aprendizaje por refuerzo (PPO) para conseguir una marca de 0,780 s en el circuito Arena de microduck.

El modelo lo publica el usuario DenRakEiw y es un finetune de `dafrost22/microduck-rosscomp-hill-get-your-own-policy`, cuya tarjeta invita a continuar el entrenamiento. La red es propia, más pequeña que la base, con dos capas ocultas de 256 unidades y observaciones adicionales de altura, velocidad y distancia. El autor advierte explícitamente de que la ejecución es solo en simulación y que no está pensada para un robot real.

Su relevancia en el ecosistema open source es acotada pero concreta: sirve como ejemplo reproducible de un pipeline de RL para un robot de bajo coste y como caso de estudio de la limitación práctica del despliegue, ya que la red entrenada no se incluye en el fichero y la política embarcada replica cinco trayectorias grabadas reconocidas por la pose inicial, delegando en una red anterior (`songkran-duck_6027`) para cualquier otra pose de arranque.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal densa propia con dos capas ocultas de 256 unidades (política percepción-acción) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | no disponible |
| Formato de pesos | ONNX (`policy.onnx`) con `manifest.json` (esquema 2) |
| Observacion | 61 dimensiones (incluye altura, velocidad y distancia) |
| Acciones | 14 dimensiones |
| Frecuencia de control | 50 Hz |
| Tipo de politica | perpetua (se ejecuta hasta que se indique lo contrario) |
| Pipeline | robotics |
| Libreria | microduck |

## Arquitectura y entrenamiento

La política es una red neuronal densa pequeña con dos capas ocultas de 256 unidades, entrenada desde cero por el autor a partir del comportamiento de la red incluida en `dafrost22/microduck-rosscomp-hill-get-your-own-policy`. A diferencia de la base, la red propia recibe como entrada altura, velocidad y distancia además de la observación de 61 dimensiones, y produce las 14 acciones de control del microduck. El entrenamiento se plantea en dos fases: primero imitar la marcha de la red base y después entrenar la velocidad con PPO en una copia GPU de la física del Arena de microduck.

Durante parte del entrenamiento se usó el ritmo (distancia sobre tiempo) de `jrubiosainz/microduck-sprint-d60-own-policy-2d36c605` y `jrubiosainz/microduck-sprint-d61-own-policy-3c183e89` como referencia, sin utilizar acciones grabadas de esos modelos, y no se emplearon las carreras grabadas de `dafrost22`. El autor indica que el repositorio de entrenamiento es `pollen-robotics/microduck_rl`, rama `denrakeiw-070`, commit `6c0b5d452`, exportado desde una copia con cambios sin confirmar.

Un detalle técnico importante: las cinco trayectorias publicadas se grabaron en los cinco arranques oficiales del Arena y se optimizaron con una búsqueda propia; no se incluye la red entrenada porque el Arena no proporciona altura, velocidad y distancia. El normalizador de observaciones está empaquetado dentro de `policy.onnx`, de modo que se alimentan observaciones en crudo.

## Capacidades

- Generación de una marcha continua a 50 Hz en el robot simulado microduck, con política perpetua.
- Control de 14 acciones a partir de 61 observaciones.
- Reconocimiento de la pose inicial: la política reproduce las cinco trayectorias grabadas correspondientes a los cinco arranques oficiales del Arena.
- Respaldo en una política anterior (`songkran-duck_6027`) para cualquier arranque distinto de los cinco oficiales.
- Reutilizable como política base para entrenamiento adicional o como red docente, según invita el autor.
- No soporta tool calling, agentes, visión, audio ni generación de texto: no es un modelo de lenguaje.
- No usa etiquetas think ni modos de razonamiento.

## Casos de uso

- Despliegue en el simulador Arena de microduck: la política se carga en un slot con `robotctl policy load` y ejecuta las cinco carreras grabadas cuando la pose de inicio coincide; es adecuada como entrada de competición en simulación.
- Comparación de políticas en competiciones de simulación: el dato de 0,780 s permite situar la marca frente a otras entradas y evaluar la evolución del rendimiento de la comunidad.
- Entrenamiento de nuevas políticas por destilación: la invitación del autor a entrenar a partir de esta política la convierte en base docente para probar configuraciones de PPO, tamaños de red o funciones de recompensa.
- Estudio de despliegue de RL en robótica de bajo coste: el repositorio sirve para documentar qué información de observación necesita la red y por qué la falta de altura, velocidad y distancia obliga a recurrir a trayectorias grabadas.
- Integración en el daemon de microduck: el `manifest.json` conforme al esquema 2 permite cargar la política mediante el flujo estándar de `robotctl` sin escribir código de carga personalizado.
- Análisis de reproducibilidad de entrenamientos de RL: el repositorio documenta rama, commit y origen de datos, lo que facilita repetir el entrenamiento y auditar las decisiones tomadas.
- Pruebas de normalización de observaciones: al estar el normalizador embebido en `policy.onnx`, sirve como referencia para verificar que las observaciones crudas producidas por el simulador se normalizan correctamente antes de la política.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El único dato de rendimiento de la tarjeta del modelo es la marca de **0,780 s** en el circuito Arena de microduck, medida sobre las cinco salidas oficiales en simulación; no hay tabla comparativa con otras políticas.

## Requisitos de hardware

- VRAM estimada: no disponible. La red descrita (dos capas ocultas de 256 unidades) es muy pequeña, pero el tamaño exacto de `policy.onnx` no se indica y el repositorio aparece con 0,0 GB.
- GPU recomendadas: no disponible para inferencia; el entrenamiento se realizó con PPO en una copia GPU de la física del Arena, sin especificar el modelo de GPU.
- Inferencia en GPU de consumo: no disponible. No hay indicación de requisitos mínimos ni de que el autor lo haya probado en una GPU de consumo concreta.
- Opciones de despliegue: ejecución con `robotctl policy load <slot> DenRakEiw/microduck-quacktum-leap-v7-own-policy-0780`; formato ONNX exportado, apto para runtime ONNX en el robot o en el simulador.
- Latencia y throughput: no disponible. La frecuencia de control es de 50 Hz (20 ms por paso), pero no se informa de latencia medida ni de margen de ejecución.

## Comparativa con modelos similares

| Modelo | Rol | Entrada/salida | Rendimiento comunicado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `DenRakEiw/microduck-quacktum-leap-v7-own-policy-0780` | Política RL para microduck, finetune | 61 observaciones / 14 acciones, 50 Hz | 0,780 s en Arena (simulación) | no disponible | Hugging Face, ONNX |
| `dafrost22/microduck-rosscomp-hill-get-your-own-policy` | Política base, invitación a continuar entrenamiento | no disponible | no disponible | no disponible | Hugging Face |
| `jrubiosainz/microduck-sprint-d60-own-policy-2d36c605` | Política de sprint, referenciada como ritmo de entrenamiento | no disponible | no disponible | no disponible | Hugging Face |
| `jrubiosainz/microduck-sprint-d61-own-policy-3c183e89` | Política de sprint, referenciada como ritmo de entrenamiento | no disponible | no disponible | no disponible | Hugging Face |

No se dispone de parámetros, contexto ni licencia para las alternativas, por lo que la comparación se limita a rol y disponibilidad.

## Limitaciones y advertencias

- Solo simulación: el autor advierte explícitamente de que no está pensada para un robot real.
- La red entrenada no se incluye en el fichero: el artefacto publicado reproduce cinco trayectorias grabadas reconocidas por la pose inicial, no una política general.
- Fuera de los cinco arranques oficiales, el control pasa a la red antigua `songkran-duck_6027`, con comportamiento no caracterizado en la tarjeta.
- Sin licencia declarada en el repositorio; el autor pide, bajo una regla de honor, llamar "DenRakEiw's Unpaid Intern" a cualquier política derivada que se edite o empalme, y da permiso sin condiciones para reentrenar y renombrar. En producción conviene aclarar el estatus legal antes de redistribuir.
- No es un modelo de lenguaje: no aplica riesgo de alucinación textual y no soporta idiomas, tool calling ni agentes.
- Depende de la física del Arena de microduck; no hay datos de transferencia a hardware, ni de latencia en tiempo real, ni de robustez ante perturbaciones.
- El modelo proviene de un checkout con cambios sin confirmar, lo que introduce incertidumbre en la reproducibilidad exacta del entrenamiento.
- El autor indica que el código se escribió con agentes de IA; conviene auditar las dependencias y los scripts antes de integrarlos en un flujo controlado.

## Enlaces

- [huggingface.co/DenRakEiw/microduck-quacktum-leap-v7-own-policy-0780](https://huggingface.co/DenRakEiw/microduck-quacktum-leap-v7-own-policy-0780)
- [huggingface.co/dafrost22/microduck-rosscomp-hill-get-your-own-policy](https://huggingface.co/dafrost22/microduck-rosscomp-hill-get-your-own-policy)
- [huggingface.co/jrubiosainz/microduck-sprint-d60-own-policy-2d36c605](https://huggingface.co/jrubiosainz/microduck-sprint-d60-own-policy-2d36c605)
- [huggingface.co/jrubiosainz/microduck-sprint-d61-own-policy-3c183e89](https://huggingface.co/jrubiosainz/microduck-sprint-d61-own-policy-3c183e89)
- [github.com/pollen-robotics/microduck](https://github.com/pollen-robotics/microduck)
- Repositorio de entrenamiento: `pollen-robotics/microduck_rl`, rama `denrakeiw-070`, commit `6c0b5d452` (sin URL directa en la información disponible)
