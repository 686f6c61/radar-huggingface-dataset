# alinalabaz/microduck-tug-rating-v55

## Resumen

`alinalabaz/microduck-tug-rating-v55` es una politica de control para robots simulados publicada en Hugging Face, orientada específicamente a la competición Tug of War de la Microduck Arena. El modelo lo desarrolla el usuario `alinalabaz` sobre una cadena de fusiones y ajustes procedentes de trabajos anteriores de `jrubiosainz`, `DenRakEiw` y `rumezhak`, y se distribuye como un único archivo ONNX con 61 observaciones de entrada y 14 acciones de salida.

Resuelve un problema muy concreto: jugar a tirar de la cuerda en un entorno simulado con el mejor rendimiento posible bajo la métrica de distancia de la Arena. Combina dos mecanismos: cinco cintas de acciones en bucle abierto para los combates de rating (detectados por la pose inicial) y una red neuronal afinada mediante aprendizaje por refuerzo para cualquier otro combate, incluidos los de copa. La relevancia actual radica en que la versión `v55` refresca las cintas de rating con los últimos "remixes" publicados y mejora ligeramente la marca del autor (169.009781 cm frente a 169.009709 cm de `tug-rating-v54`).

No es un modelo de lenguaje ni un controlador para un robot real: el propio autor advierte que es únicamente para simulación.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal pequeña (4 capas según la model card) exportada a ONNX, con política de control para robótica |
| Parametros totales | No disponible |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica; entrada de 61 observaciones y salida de 14 acciones por paso |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No aplica (modelo de control robótico) |
| Licencia | No disponible |
| Formato de pesos | ONNX |
| Biblioteca | `microduck` |
| Pipeline | `robotics` |
| Librería / runtime | `microduck` |
| Relación con el modelo base | `merge` (fusión de múltiples modelos) |
| Tamaño del repositorio | 0.0 GB |

## Arquitectura y entrenamiento

El modelo es una política de control de dimensión reducida compuesta por cuatro capas que transforma un vector de 61 observaciones en un vector de 14 acciones. La card indica que el ajuste fino movió las cuatro capas "un poco" (ningún peso en más de 0.09) y que el normalizador de observaciones no se tocó. La arquitectura de capa oculta y la escala de observación provienen de `DenRakEiw/microduck-songkran-duck-tug14`, mientras que la última capa fue retocada por `rumezhak` en `microduck-tug-cup7-tug14-search-own`, punto de partida declarado de esta versión.

El entrenamiento declarado combina dos componentes. Para los cinco combates de rating, el modelo almacena cintas de acciones en bucle abierto: reconoce el inicio de un combate de rating a partir de los ángulos de articulación de la pose inicial y reproduce la cinta correspondiente, indexándola por la acción emitida en el paso anterior. Esas cintas provienen de modelos publicados por `jrubiosainz` (r79, r134, r178 y r179) y fueron refinadas por búsqueda local del autor, con ganancias de entre 0.00000 y 0.00014 cm. Para el resto de combates (todos los de copa) actúa la red neuronal desde el primer paso, afinada por el autor mediante aprendizaje por refuerzo contra el campo de la copa en siete ejecuciones consecutivas, partiendo de `rumezhak/microduck-tug-cup7-tug14-search-own`.

No se especifica el número de tokens, la composición del dataset, ni si hubo RLHF/DPO: la información de entrenamiento disponible es la descripción anterior, centrada en refinamiento por búsqueda local y RL contra la arena.

## Capacidades

- Control robótico en simulación: mapea un vector de 61 observaciones a 14 acciones continuas por paso de tiempo.
- Reconocimiento de poses iniciales de combate de rating y reproducción determinista de cintas en bucle abierto indexadas por la acción anterior.
- Política reactiva para combates de copa desde el primer paso, sin depender de cintas grabadas.
- Ejecución en un único archivo ONNX apto para inferencia en tiempo real.
- Fusión de conocimiento procedente de múltiples políticas (lnormalizador y capas ocultas heredadas, última capa retocada).
- Sin capacidades de generación de texto, visión, audio, tool calling ni agentes: no es un modelo de lenguaje.
- Sin capacidades multilingües: no aplica.

## Casos de uso

- Participación en la Microduck Arena Tug of War: el modelo se sube como participante a la arena de Hugging Face Spaces y compite en los combates de rating y de copa bajo la métrica de distancia de la Arena.
- Reproducción de las cintas de rating: para análisis de trayectorias, se puede ejecutar el modelo desde cada pose inicial de rating y verificar que reproduce las trayectorias declaradas (por ejemplo, 169.07082 cm en el seed 1).
- Base para refinamiento posterior: los datos del modelo (fuentes de cintas, puntos de partida de RL y versiones de revisión) permiten que otros autores continúen la búsqueda local sobre las cintas o sigan afinando la red.
- Validación de entornos de simulación de robótica: al ser una política acotada y determinista en una tarea concreta, sirve para testear pipelines de simulación y fittings de robótica (por ejemplo, el pipeline `microduck`).
- Estudio de transferencia entre políticas: compara cómo distintas fuentes (DenRakEiw, rumezhak, jrubiosainz) contribuyen al rendimiento final en los combates de copa frente a los de rating.
- Referencia para el desarrollo de políticas ONNX ligeras para robótica: el formato de un único archivo ONNX con 61 entradas y 14 salidas sirve de plantilla para desplegar políticas de dimensión reducida en runtimes embebidos.
- Evaluación de competiciones por emparejamiento: la lógica de reconocimiento de pose inicial y reproducción de cintas puede replicarse en otras competiciones de la arena.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La única métrica disponible es la distancia de la Arena en combates de rating, y se declara del propio autor:

| Métrica | Valor |
|---|---|
| Rating global (`tug-rating-v55`) | 169.009781 cm |
| Rating de referencia (`tug-rating-v54`) | 169.009709 cm |
| Rating de referencia (`jrubiosainz/microduck-tug-r179 search remix`) | 169.009753 cm |
| Cinta seed 1 | 169.07082 cm |
| Cinta seed 2 | 169.12692 cm |
| Cinta seed 3 | 168.82381 cm |
| Cinta seed 4 | 169.46934 cm |
| Cinta seed 5 | 168.55801 cm |

No hay datos de MMLU, HumanEval, GSM8K ni de otros benchmarks de NLP: no son aplicables a este tipo de modelo.

## Requisitos de hardware

- VRAM estimada: no disponible. El repositorio ocupa 0.0 GB y el modelo es un ONNX de tamaño muy reducido; la VRAM requerida es mínima en comparación con un modelo de lenguaje.
- GPU recomendadas: no aplicables de forma específica; la inferencia puede ejecutarse en CPU, y también en GPU (la cadena de modelos origen incluye entradas con "rocm", lo que sugiere compatibilidad con AMD ROCm).
- En consumer GPU: el modelo cabe con amplio margen, con la advertencia de que no hay datos publicados de memoria exacta; cualquier GPU con unos pocos cientos de MB disponibles debería bastar.
- Opciones de despliegue: ejecución con el runtime `microduck` (biblioteca declarada), o mediante ONNX Runtime de forma genérica. No se documenta vLLM, llama.cpp, Ollama ni TGI (no son aplicables).
- Latencia y throughput: no disponibles; al ser una red de 61 entradas y 14 salidas en ONNX, se espera latencia de milisegundos, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `alinalabaz/microduck-tug-rating-v55` | No disponible (red de 4 capas ONNX) | No aplica | 169.009781 cm (rating declarado) | No disponible | Hugging Face, 0 descargas |
| `jrubiosainz/microduck-tug-r179` | No disponible | No aplica | 169.009753 cm (rating declarado por alinalabaz) | No disponible | Hugging Face |
| `rumezhak/microduck-tug-cup7-tug14-search-own` | No disponible | No aplica | No disponible | No disponible | Hugging Face |
| `DenRakEiw/microduck-songkran-duck-tug14` | No disponible | No aplica | No disponible | No disponible | Hugging Face |

Todos los modelo comparados son políticas de la misma familia Microduck para la Microduck Arena. No es posible comparar parámetros, licencia ni cuantizaciones porque ninguno de los modelos proporciona esos datos en la información disponible.

## Limitaciones y advertencias

- El autor advierte explícitamente: "Simulation only. Not a controller for a real robot." No debe usarse como controlador de un robot físico.
- El comportamiento en combates de rating se basa en cintas grabadas en bucle abierto, no en aprendizaje reactivo: fuera de las poses iniciales conocidas puede no reproducirse la misma trayectoria.
- La red de capa de copa está afinada contra el campo de la copa concreto de la Microduck Arena; su rendimiento fuera de ese entorno es incierto.
- El modelo hereda el comportamiento y los sesgos de los modelos origen (`DenRakEiw`, `rumezhak`, `jrubiosainz`), incluidos los límites de las políticas anteriores; no hay información detallada del impacto de cada fusión.
- No se especifica la licencia, lo que impide confirmar si el uso comercial está permitido; conviene contactar con el autor antes de reutilizarlo fuera de la Arena.
- El repositorio declara 0.0 GB de tamaño y 0 descargas, lo que sugiere que el contenido se publicó en la misma fecha (2026-12-27) y no ha sido revisado de forma independiente.
- No hay documentación pública sobre la cuantización ni sobre el formato exacto de las observaciones; el uso requiere la biblioteca `microduck` o reproducir su esquema de observación/acción.
- No existen garantías de rendimiento fuera de la simulación de Microduck Arena; no es apto para tareas de robótica reales ni para aplicaciones de lenguaje.

## Enlaces

- Hugging Face: https://huggingface.co/alinalabaz/microduck-tug-rating-v55
- Microduck Arena (Hugging Face Spaces): https://huggingface.co/spaces/pollen-robotics/microduck-arena
- Modelo fuente de la última capa: https://huggingface.co/rumezhak/microduck-tug-cup7-tug14-search-own
- Modelo origen de capas ocultas: `DenRakEiw/microduck-songkran-duck-tug14` (referenciado en la model card)
- Modelo origen de la cinta seed 1 y seed 4: `jrubiosainz/microduck-tug-r179-645fe756` (referenciado en la model card)
- Modelo origen de la cinta seed 2: `jrubiosainz/microduck-tug-r178-d1f011d6` (referenciado en la model card)
- Modelo origen de la cinta seed 3: `jrubiosainz/microduck-tug-r134-d7d8e28d` (referenciado en la model card)
- Modelo origen de la cinta seed 5: `jrubiosainz/microduck-tug-r79-c0ff0158` (referenciado en la model card)
- Versión previa del propio autor: `alinalabaz/microduck-tug-rating-v54` (referenciado en la model card)
- No se han encontrado papers, blogs ni repositorios adicionales en la búsqueda web proporcionada.
