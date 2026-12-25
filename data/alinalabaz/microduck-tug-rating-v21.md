# alinalabaz/microduck-tug-rating-v21

## Resumen

`microduck-tug-rating-v21` es una política de control para el torneo Tug of War de la Microduck Arena, un entorno de simulación en el que dos robots "microduck" compiten por arrastrar un marcador. Lo publica el usuario alinalabaz dentro de la comunidad de entradas de la arena, y se distribuye como un único archivo ONNX con 61 observaciones de entrada y 14 acciones de salida, etiquetado con el pipeline `robotics`.

El modelo combina dos comportamientos: para las cinco rondas de rating (semillas 1 a 5) reproduce cintas de acciones en lazo abierto, reconocidas a partir de los ángulos de las articulaciones de la pose inicial y encadenadas según la acción previa; para cualquier otra ronda, incluidas las de copa, ejecuta una red neuronal afinada con refuerzo que actúa desde el primer paso. Es relevante porque muestra un patrón de iteración colaborativa entre entradas de la arena: cada versión parte de las cintas o redes publicadas por otros participantes y añade mejoras marginales de búsqueda local.

No es un modelo de lenguaje ni un controlador para un robot físico: el autor indica explícitamente que es solo para simulación.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal de 4 capas exportada a ONNX (política de control) |
| Parametros totales | No disponible |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | No disponible (sin contexto textual; 61 observaciones de entrada y 14 acciones de salida) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponibles (no es un modelo de lenguaje) |
| Licencia | No disponible |
| Formato de pesos | ONNX |

## Arquitectura y entrenamiento

La política se compone de dos piezas en un único archivo ONNX. La primera son cinco cintas de acciones en lazo abierto correspondientes a las cinco rondas de rating: la política detecta el inicio de una ronda por los ángulos articulares de la pose de arranque y reproduce la cinta de esa semilla, encadenando cada acción con la anterior. La segunda es una red de cuatro capas que se activa en cualquier ronda distinta de las de rating (todas las de copa), desde el primer paso, para lo cual se parte de una semilla aleatoria secreta de modo que ninguna cinta puede dispararse.

El punto de partida de la red es `rumezhak/microduck-tug-cup7-tug14-search-own` (revisión `916771bdb7e9273f943ec581f8b6783e2aa2d125`), que a su vez reajustó la última capa de `DenRakEiw/microduck-songkran-duck-tug14`; el autor ejecutó siete rondas consecutivas de ajuste fino con aprendizaje por refuerzo (PPO) contra el campo de la copa, con un cambio máximo de 0.088 en cualquier peso (típico de 0.01) y sin tocar el normalizador de observaciones.

Las cintas de rating provienen de búsqueda local estocástica sobre las cintas registradas de entradas de DenRakEiw y jrubiosainz, con ganancias declaradas entre 0.00000 y 0.00014 cm. El autor cifra el resultado de esta versión en 169.004768 cm, frente a 169.004595 cm de su `tug-rating-v20` y 169.004730 cm de `DenRakEiw/microduck-git-pull-force-v17-169005`. El evaluador puntúa con un número de 32 bits, así que la resolución de los puntajes es de 0.000006 cm.

## Capacidades

- Control motor simulado de un robot microduck en el entorno Tug of War de la Microduck Arena.
- Ejecución de cintas de acciones en lazo abierto para las cinco rondas de rating, con reconocimiento de la semilla de arranque a partir de los ángulos articulares.
- Política reactiva de refuerzo (PPO) para rondas de copa con semilla secreta, actuando sobre 61 observaciones y emitiendo 14 acciones.
- Mejoras de búsqueda local sobre cintas heredadas de terceros, con incrementos declarados de hasta 0.00014 cm por ronda.
- No dispone de generación de texto, razonamiento lingüístico, código, tool calling, agentes, visión, audio ni capacidades multilingües.

## Casos de uso

- Participación en rondas de copa de la Microduck Arena: la red afinada actúa desde el primer paso frente a una semilla aleatoria secreta, que es el escenario para el que el autor la entrenó con PPO.
- Evaluación de políticas en las rondas de rating: reproduce las cintas de las semillas 1 a 5 y permite comparar el puntaje obtenido (169.004768 cm declarado) con entradas rivales.
- Investigación sobre búsqueda local aplicada a cintas de acciones: el autor detalla el procedimiento (cambio de unas pocas acciones cerca del final de la ronda y reejecución sobre el evaluador de la Arena), reutilizable como método de referencia.
- Comparación de pipelines de ajuste fino con refuerzo en dominios de control de baja dimensión: siete rondas de PPO sobre una red de cuatro capas con cambio máximo de peso de 0.088 sirven para estudiar cuánta mejora aporta cada ronda.
- Análisis de mezcla de políticas heterogéneas: la tabla de procedencias del autor desglosa qué parte de cada cinta proviene de DenRakEiw, jrubiosainz o rumezhak, útil para trazar linajes de entradas en la arena.
- Integración en simuladores basados en ONNX: al ser un único archivo ONNX con 61 entradas y 14 salidas, se puede cargar en un runtime ONNX sin dependencias específicas de framework.

## Benchmarks y rendimiento

La tarjeta del autor solo publica los puntajes de las cinco rondas de rating, sin comparativa formal con otros modelos. Los datos disponibles son:

| Ronda | Puntaje declarado | Origen de la cinta | Ganancia de búsqueda local |
|---|---|---|---|
| Semilla 1 | 169.05403 cm | `DenRakEiw/microduck-git-pull-force-v17-169005@4dbe6cac` | +0.00000 cm |
| Semilla 2 | 169.12583 cm | `DenRakEiw/microduck-git-pull-force-rating-v4-169004@274e3b75` | +0.00002 cm |
| Semilla 3 | 168.82327 cm | `DenRakEiw/microduck-git-pull-force-v16-169004@d9cf8190` | +0.00014 cm |
| Semilla 4 | 169.46395 cm | `DenRakEiw/microduck-git-pull-force-v16-169004@d9cf8190` | +0.00005 cm |
| Semilla 5 | 168.55677 cm | Propia `tug-cup8` | +0.00000 cm |
| Media | 169.004768 cm | — | — |

No se han publicado resultados de benchmarks en la información disponible para métricas estándar de modelos de lenguaje.

## Requisitos de hardware

- VRAM estimada: no disponible. El tamaño del repositorio es de 0.0 GB y el único artefacto es un archivo ONNX, por lo que la inferencia es previsiblemente ejecutable en CPU; el autor no publica cifras de memoria ni de latencia.
- GPU recomendadas: no disponibles.
- Ejecución en GPU de consumo: no confirmada por el autor; al ser una red ONNX de una sola política de control, no hay impedimento técnico declarado.
- Opciones de despliegue: runtime ONNX estándar (ONNX Runtime), dado el formato del archivo; no se documentan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Relación con esta entrada | Contexto / formato | Licencia | Disponibilidad |
|---|---|---|---|---|
| `alinalabaz/microduck-tug-rating-v20` | Versión anterior del mismo autor; misma red, puntaje de 169.004595 cm | ONNX | No disponible | Hugging Face |
| `DenRakEiw/microduck-git-pull-force-v17-169005` | Mejor entrada en el momento de la publicación; base de la cinta de la semilla 1; puntaje de 169.004730 cm | No disponible | No disponible | Hugging Face |
| `DenRakEiw/microduck-songkran-duck-tug14` | Origen de las capas ocultas y de la escala de observación de la red de copa | No disponible | No disponible | Hugging Face |
| `rumezhak/microduck-tug-cup7-tug14-search-own` | Punto de partida de la red afinada; reajustó la última capa y el normalizador | No disponible | No disponible | Hugging Face |

## Limitaciones y advertencias

- Solo simulación: el autor advierte explícitamente de que no es un controlador para un robot real.
- Las cinco cintas de rating son de lazo abierto y dependen de reconocer la pose inicial; no hay evidencia publicada de generalización ante variaciones de la pose de arranque o del entorno.
- Los puntajes dependen del evaluador y de la resolución de 0.000006 cm del número de 32 bits; las diferencias entre entradas de la comunidad son del orden de 0.0001 cm y las ganancias de búsqueda local son inferiores a 0.0002 cm, por lo que la ventaja frente a rivales es muy estrecha y sensible al entorno de evaluación.
- La red de copa hereda pesos de terceros (`songkran-duck-tug14` y `tug-cup7-tug14-search-own`); su comportamiento fuera de la arena no está caracterizado.
- Origen de algunas cintas no aclarado: el autor reconoce no saber si su copia de las cintas de `rocm-2c9884b2` precede o no a la entrada "Tug Norris" de GinDuck, que puntúa igual hasta cinco decimales.
- Licencia no disponible: no se declara permiso de uso comercial ni condiciones de redistribución.
- No hay datos de sesgos, alucinación ni de rendimiento en idiomas, porque el modelo no procesa lenguaje; no obstante, tampoco se publican métricas de robustez, latencia ni consumo de recursos.
- El repositorio muestra 0 descargas y 0 likes en el momento de la consulta, por lo que no existe validación externa publicada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/alinalabaz/microduck-tug-rating-v21
- Microduck Arena (Space): https://huggingface.co/spaces/pollen-robotics/microduck-arena
- Punto de partida de la red de copa: https://huggingface.co/rumezhak/microduck-tug-cup7-tug14-search-own
- Modelo base `DenRakEiw/microduck-songkran-duck-tug14`: https://huggingface.co/DenRakEiw/microduck-songkran-duck-tug14
- Modelo base `DenRakEiw/microduck-git-pull-force-v17-169005`: https://huggingface.co/DenRakEiw/microduck-git-pull-force-v17-169005
- Modelo base `jrubiosainz/microduck-tug-cup7-rocm-2c9884b2`: https://huggingface.co/jrubiosainz/microduck-tug-cup7-rocm-2c9884b2
