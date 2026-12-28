# alinalabaz/microduck-hill-own-v6

## Resumen

`alinalabaz/microduck-hill-own-v6` es una entrada para la competición Microduck Arena de Pollen Robotics, concretamente para la prueba de escalada de colina (Hill Climb) de 1,5 m. Lo publica el usuario alinalabaz y deriva por ajuste fino (*finetune*) de la política Sprint de `dafrost22/microduck-rosscomp-sprint-get-your-own-policy`, de la que solo se reutilizó la red neuronal (normalizador, cuatro capas y reloj), no sus carreras grabadas.

El resultado no es un modelo de lenguaje ni un controlador generalista: es un fichero ONNX con cinco pistas de acciones en lazo abierto (*action tapes*), una por cada semilla oficial, obtenidas entrenando con PPO (~38.650 iteraciones de 4.096 patos simulados en MuJoCo Warp) y refinadas con una búsqueda por estrategia evolutiva por semilla sobre una réplica exacta en CPU del evaluador de la Arena. La política identifica la semilla a partir de los ángulos articulares de la pose inicial y reproduce la pista correspondiente.

Su relevancia es acotada pero clara para quien trabaja en robótica simulada y políticas de control: documenta un flujo completo de entrenamiento PPO, búsqueda por semilla y destilación a una tabla de acciones, con una puntuación declarada de 0,709 s de media en la prueba. Es un artefacto de simulación, no válido para un robot real.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Política de control entrenada con PPO (red de 4 capas y normalizador) destilada a tabla de acciones en lazo abierto; el fichero ONNX final no contiene red neuronal |
| Parametros totales | No disponible |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | No aplica; interfaz de 61 observaciones de entrada y 14 acciones de salida |
| Tipos de cuantizacion | No disponible (fichero ONNX único, sin variantes cuantizadas) |
| Idiomas soportados | No disponible (no es un modelo de lenguaje) |
| Licencia | No disponible |
| Formato de pesos | ONNX (un solo fichero) |

## Arquitectura y entrenamiento

La política original es una red de cuatro capas con normalizador y reloj, tomada de la entrada Sprint de dafrost22 y ajustada para la prueba Hill Climb. El entrenamiento usó PPO sobre los cinco arranques oficiales con sus retrasos de servo oficiales, durante unas 38.650 iteraciones de 4.096 patos simulados en un port a GPU propio del bucle de carrera de la Arena (modelo compilado y modelo de servo sobre MuJoCo Warp). La función de recompensa es distancia recorrida cuesta arriba menos tiempo; el ruido de exploración se redujo de forma escalonada y se elevó varias veces cuando el progreso se estancaba. La política observa además su progreso, altura, velocidad, número de paso y cuál de los cinco arranques está usando.

Sobre esa política entrenada se ejecutó una búsqueda por semilla: en una réplica exacta en CPU del evaluador de la Arena, la política corrió en lazo cerrado sobre cada semilla oficial mientras una estrategia evolutiva aprendía una corrección pequeña y suave que se sumaba a sus acciones, conservando la carrera más rápida por semilla. Cada carrera conservada se reprodujo, se recortó en la meta y se almacenó como pista de acciones. El fichero ONNX final identifica la semilla a partir de los ángulos articulares de la pose inicial y reproduce esa pista encadenando la acción anterior como clave.

## Capacidades

- Control de locomoción simulado específico para la prueba Hill Climb de 1,5 m de Microduck Arena.
- Reconocimiento de semilla mediante los ángulos articulares de la pose inicial (cinco semillas oficiales).
- Reproducción en lazo abierto de 61 pasos de control por pista (25 de ellos antes de que arranque el reloj).
- Entrada de 61 observaciones y salida de 14 acciones.
- No dispone de generación de texto, razonamiento, código, matemáticas, visión, audio ni capacidades multilingües.
- No soporta *tool calling*, *function calling* ni uso como agente.

## Casos de uso

- Reproducción de la marca en el evaluador oficial: cargar el ONNX en Microduck Arena y lanzar las cinco semillas oficiales para verificar los tiempos declarados (0,705–0,710 s) frente al evaluador.
- Línea base para investigación en PPO aplicado a control: sirve como referencia reproducible de un flujo PPO + búsqueda por semilla antes de probar variantes de recompensa o de ruido de exploración.
- Estudio de destilación a tablas de acciones: permite analizar cuánto se gana al convertir una política entrenada en una pista en lazo abierto (la red sola promedia ~0,710 s en la réplica exacta, frente a 0,709 s con la búsqueda).
- Análisis de dependencia de semilla: útil para medir la fragilidad de políticas sobre-arranque, ya que el modelo deja de ser una política de marcha en cualquier arranque distinto de los cinco oficiales.
- Comparación de entradas de la Arena: punto de referencia para comparar tiempos y longitudes de pista con otras entradas de Hill Climb de la misma competición.
- Docencia y demostración de pipelines de evaluación: la réplica en CPU del evaluador y las pistas de 61 pasos permiten ilustrar verificación offline de políticas antes de subirlas a la Arena.

## Benchmarks y rendimiento

| Semilla | Tiempo declarado (s) | Meta exacta (s) | Longitud de pista (pasos de control) |
|---|---:|---:|---:|
| 1 | 0.710 | 0.708161 | 61 |
| 2 | 0.705 | 0.704607 | 61 |
| 3 | 0.710 | 0.705935 | 61 |
| 4 | 0.710 | 0.705244 | 61 |
| 5 | 0.710 | 0.705778 | 61 |

Puntuación declarada: 0,709 s (media de los cinco tiempos, cada uno redondeado al alza al escalón de 5 ms). La red entrenada sola, sin la búsqueda por semilla, promedia aproximadamente 0,710 s en la réplica exacta. No se han publicado resultados de otros benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible; el repositorio ocupa 0,0 GB y el artefacto es un único ONNX con 61 entradas y 14 salidas.
- GPU recomendadas: no disponible; la inferencia del fichero ONNX final es una tabla de acciones y no requiere GPU.
- GPU de consumo: cabe en cualquier GPU de consumo y también en CPU, dado el tamaño del artefacto.
- Opciones de despliegue: la librería `microduck` (según los metadatos de la model card) y el evaluador de Microduck Arena; no se documentan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de artefacto.
- Latencia y throughput: no disponibles más allá de los tiempos de carrera declarados (0,705–0,710 s por semilla).

## Comparativa con modelos similares

| Modelo | Tipo | Entrada/salida | Tiempo declarado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| alinalabaz/microduck-hill-own-v6 | Pista de acciones ONNX para Hill Climb | 61 observaciones / 14 acciones | 0,709 s (media, 5 semillas) | No disponible | Hugging Face |
| dafrost22/microduck-rosscomp-sprint-get-your-own-policy | Política Sprint de la Arena (modelo base declarado) | No disponible | No disponible | No disponible | Hugging Face |
| Microduck Arena (evaluador, Space de Pollen Robotics) | Entorno y evaluador de la competición | No disponible | No disponible | No disponible | Hugging Face Spaces |

No se ha encontrado información sobre otras entradas de Hill Climb comparables en la información disponible.

## Limitaciones y advertencias

- Está atado a las cinco semillas oficiales: en cualquier otro arranque no funciona como política de marcha.
- Solo simulación: nunca se ha ejecutado sobre un robot y no debe usarse como controlador de un robot real.
- El fichero ONNX no contiene red neuronal, solo cinco pistas en lazo abierto; no hay generalización fuera de los arranques memorizados.
- La licencia no está declarada en la información disponible, por lo que no puede asumirse permiso de uso comercial; conviene verificar la licencia del modelo base antes de cualquier reutilización.
- Sin datos de sesgos, alucinación o idioma por ser un artefacto de control robótico y no un modelo de lenguaje.
- Las marcas declaradas proceden del autor y se midieron en su réplica en CPU y en el evaluador oficial; no se han verificado de forma independiente en la información disponible.
- El repositorio aparece con 0 descargas y 0 likes, sin señales de adopción externa.

## Enlaces

- Hugging Face: https://huggingface.co/alinalabaz/microduck-hill-own-v6
- Microduck Arena (Space): https://huggingface.co/spaces/pollen-robotics/microduck-arena
- Modelo base (Sprint de dafrost22): `dafrost22/microduck-rosscomp-sprint-get-your-own-policy@b6f930cf` (referenciado en la model card, sin URL completa en la información disponible)
