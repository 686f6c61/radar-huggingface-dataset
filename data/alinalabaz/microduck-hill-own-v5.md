# alinalabaz/microduck-hill-own-v5

## Resumen

`alinalabaz/microduck-hill-own-v5` es una entrada para la competición Microduck Arena de Pollen Robotics, concretamente para la prueba de escalada en pendiente de 1,5 m (Hill Climb). Lo publica el usuario alinalabaz como fine-tuning del modelo `dafrost22/microduck-rosscomp-sprint-get-your-own-policy`, una política de control para el robot bípedo simulado Microduck. El modelo resuelve un problema muy acotado: recorrer la rampa de la Arena en el menor tiempo posible sobre los cinco arranques oficiales.

Técnicamente no es una red neuronal desplegada: el archivo ONNX contiene cinco cintas de acciones en bucle abierto (una por semilla oficial) que el modelo selecciona reconociendo la semilla a partir de los ángulos articulares de la pose inicial, y reproduce encadenando cada acción con la anterior. Las cintas se obtuvieron entrenando con PPO la red Sprint de dafrost22 durante unas 27.400 iteraciones de 4.096 patos simulados en una versión GPU propia del bucle de la Arena sobre MuJoCo Warp, seguido de una búsqueda por semilla con estrategia evolutiva sobre un replicador exacto en CPU del evaluador oficial.

Su relevancia es limitada fuera de la competición: es un artefacto de simulación con marca de 0,713 s de media en las cinco semillas oficiales, sin uso como controlador de un robot real. El repositorio ocupa 0,0 GB y no declara licencia ni idiomas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Cintas de acciones en bucle abierto empaquetadas en un ONNX (sin red neuronal en el archivo); 61 observaciones de entrada, 14 acciones de salida |
| Parametros totales | no disponible (el archivo no contiene red neuronal; el repo ocupa 0,0 GB) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica; cinta de 61 pasos de control por semilla (25 de ellos antes de arrancar el reloj) |
| Tipos de cuantizacion | no disponible (archivo ONNX único) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | ONNX |
| Libreria | microduck |
| Pipeline | robotics |
| Modelo base | dafrost22/microduck-rosscomp-sprint-get-your-own-policy (finetune) |
| Semillas oficiales cubiertas | 5 |

## Arquitectura y entrenamiento

El archivo entregado no es una política neuronal sino un conmutador de cintas: recibe 61 observaciones, identifica la semilla oficial a partir de los ángulos articulares de la pose de inicio y reproduce la cinta correspondiente, indexada por la acción emitida en el paso anterior. Cada cinta tiene 61 pasos de control, de los cuales 25 transcurren antes de que empiece a contar el reloj.

El proceso de generación tuvo tres fases. Primero, entrenamiento con PPO de la red Sprint de dafrost22 (su normalizador, cuatro capas y reloj) sobre los cinco arranques oficiales con sus retrasos de servo oficiales, durante aproximadamente 27.400 iteraciones de 4.096 patos simulados, en un port GPU propio del bucle de carrera de la Arena (modelo compilado y modelo de servo sobre MuJoCo Warp). La recompensa es distancia recorrida en la rampa menos tiempo; el ruido de exploración se redujo por tramos, se elevó varias veces al estancarse el progreso y se volvió a reducir. La política observa además su progreso, altura, velocidad, número de paso y cuál de los cinco arranques es. Segundo, búsqueda por semilla con una estrategia evolutiva que aprendía una corrección suave superpuesta a las acciones, ejecutada en un replicador exacto en CPU del evaluador de la Arena, conservando la carrera más rápida por semilla. Tercero, grabación: cada carrera conservada se reprodujo, se recortó en la meta y se almacenó como cinta de acciones. Los tiempos se midieron en el replicador y después con el evaluador oficial al construir el archivo.

## Capacidades

- Control de locomoción bípeda simulada en la prueba Hill Climb de la Microduck Arena, exclusivamente en los cinco arranques oficiales.
- Reconocimiento de semilla a partir de la pose inicial (ángulos articulares) y selección de la cinta correspondiente.
- Reproducción en bucle abierto de 61 pasos de control por semilla, con realimentación únicamente de la acción anterior.
- Entrada de 61 observaciones y salida de 14 acciones compatible con el pipeline `robotics` y la librería `microduck`.
- No soporta tool calling, agentes, razonamiento multi-paso, visión, audio ni capacidades multilingües: es un artefacto de control numérico.

## Casos de uso

- Evaluación en la Microduck Arena (Hill Climb): el archivo se sube tal cual como entrada de la competición y el evaluador oficial lo ejecuta sobre las cinco semillas; su marca declarada es 0,713 s de media.
- Referencia de línea base para políticas de escalada: sirve para comparar tiempos de otros participantes en la misma prueba, con la advertencia de que solo es válido en las cinco semillas oficiales.
- Reproducción determinista de carreras: al ser cintas fijas, permite repetir exactamente una trayectoria para depurar el evaluador o el replicador en CPU del bucle de carrera.
- Estudio del efecto del retraso de servo: las cintas se generaron con los retrasos oficiales, por lo que sirven para analizar sensibilidad temporal en simulación sin reentrenar.
- Docencia sobre política frente a planificación: ilustra la diferencia entre una política entrenada con PPO (promedio aproximado de 0,714 s sin la búsqueda por semilla) y la cinta optimizada por semilla que finalmente se entrega.
- Semilla para nuevos fine-tunings en Microduck: el modelo base autoriza seguir entrenando desde su red, de modo que este archivo puede servir como referencia de arranque para variantes propias, siempre dentro del simulador.
- Validación de conversiones a ONNX en el ecosistema `microduck`: el repositorio es un ejemplo mínimo (un solo archivo ONNX, 0,0 GB) para probar el cargador de la librería.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card únicamente aporta los tiempos de la prueba Hill Climb sobre el replicador exacto y el evaluador oficial:

| Semilla | Tiempo redondeado (s) | Meta exacta (s) | Longitud de cinta (pasos) |
|---|---:|---:|---:|
| 1 | 0,720 | 0,715687 | 61 |
| 2 | 0,710 | 0,708372 | 61 |
| 3 | 0,715 | 0,711576 | 61 |
| 4 | 0,710 | 0,709721 | 61 |
| 5 | 0,710 | 0,709203 | 61 |
| Puntuación | 0,713 | — | — |

La puntuación es la media de los cinco tiempos, cada uno redondeado al alza al escalón de 5 ms. Sin la búsqueda por semilla, la red entrenada sola promedia unos 0,714 s en el replicador exacto. No hay comparativa con otras entradas de la Arena en la información disponible.

## Requisitos de hardware

- VRAM estimada: muy baja; el archivo es un ONNX de cintas de acciones y el repositorio ocupa 0,0 GB. No se publica cifra de memoria.
- GPU recomendadas: no disponible. El entrenamiento se realizó en un simulador GPU propio basado en MuJoCo Warp, pero no se especifica el hardware.
- GPU de consumo: no disponible; por tamaño, no hay impedimento aparente, aunque el cuello de botella es la ejecución del simulador, no la carga del ONNX.
- Opciones de despliegue: el evaluador oficial de la Microduck Arena y la librería `microduck`; el replicador en CPU del evaluador sirve para pruebas locales. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles. Los tiempos de carrera (0,708–0,720 s) son métricas de la prueba, no de inferencia.

## Comparativa con modelos similares

| Modelo | Tipo | Ámbito | Puntuación declarada | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| alinalabaz/microduck-hill-own-v5 | Cintas de acciones ONNX (5 semillas) | Hill Climb, simulación | 0,713 s de media | no disponible | Hugging Face |
| dafrost22/microduck-rosscomp-sprint-get-your-own-policy | Política neuronal entrenada (red base) | Sprint de la Rosscomp | no disponible en la información | permite seguir entrenando (según su card) | Hugging Face |
| Red Sprint de dafrost22 entrenada para Hill Climb sin búsqueda por semilla | Política neuronal | Hill Climb, simulación | ~0,714 s (replicador exacto) | heredada del modelo base | no publicada como artefacto separado |

## Limitaciones y advertencias

- Está ligado a las cinco semillas oficiales: en cualquier otro arranque no es una política de marcha y no caminará.
- Solo simulación; nunca se ha ejecutado en un robot y la model card advierte explícitamente de que no debe usarse en uno.
- No contiene red neuronal: no generaliza más allá de las cintas grabadas ni admite cambios en el entorno, el modelo físico o los retrasos de servo.
- El entrenamiento parte de la red de `dafrost22/microduck-rosscomp-sprint-get-your-own-policy@b6f930cf`; el autor declara que solo tomó la red (normalizador, cuatro capas y reloj) y no las carreras grabadas ni las entradas Hill Climb o Roller de dafrost22.
- La licencia no está declarada en el repositorio: antes de reutilizarlo conviene verificar los términos del modelo base.
- El repositorio tiene 0 descargas y 0 likes, sin señales de validación por terceros más allá de las cifras declaradas en la card.
- Los tiempos se midieron en un replicador propio y después con el evaluador oficial al construir el archivo; no hay verificación independiente publicada.
- Sin idiomas, sin cuantizaciones alternativas y sin datos de sesgos ni de alucinación porque no es un modelo de lenguaje.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/alinalabaz/microduck-hill-own-v5
- Modelo base: https://huggingface.co/dafrost22/microduck-rosscomp-sprint-get-your-own-policy (revisión citada: b6f930cf)
- Microduck Arena (Space de Pollen Robotics): https://huggingface.co/spaces/pollen-robotics/microduck-arena
- MuJoCo Warp: no se proporciona enlace en la información disponible.
