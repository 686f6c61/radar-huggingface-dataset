# DenRakEiw/microduck-git-pull-force-v17zg-169008

## Resumen

`microduck-git-pull-force-v17zg-169008` es una política de control por refuerzo para el robot bípedo de bajo coste microduck (Pollen Robotics), distribuida en formato ONNX y pensada para ejecutarse a 50 Hz con observaciones de 61 dimensiones y 14 acciones. El autor, DenRakEiw, la describe como una política "perpetua" (mantiene la marcha hasta recibir orden de parada) que ha sido destilada en una red Tug of War entrenada por self-play, y que incorpora además cinco "rating bouts" fijos mejorados mediante búsqueda local sucesiva por parte de varios autores (jrubiosainz, alinalabaz y el propio DenRakEiw).

La ficha resulta relevante sobre todo como ejemplo de un ecosistema de *policy remixing* colaborativo en Hugging Face: cada versión cita explícitamente la cadena de ascendientes (hasta decenas de checkpoints y *bouts*) y documenta las puntuaciones en centímetros del entorno Tug of War. El modelo se declara **solo para simulación** ("Simulation only, not for a real robot"), por lo que no debe confundirse con una política lista para hardware físico ni con un modelo de lenguaje.

No se trata, por tanto, de un modelo de lenguaje con arquitectura Transformer ni de un modelo con parámetros de lenguaje: es un checkpoint de reinforcement learning orientado a robótica, con 0.0 GB de tamaño de repositorio reportado en la ficha de Hugging Face y metadatos que no incluyen número de parámetros ni longitud de contexto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (red neuronal de control exportada a ONNX; el autor la denomina "Tug of War network" en la descripción de los bouts, sin detallar capas) |
| Parametros totales | No disponible |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No aplica (política de control sin contexto de texto; ventana de observación de 61 dimensiones por paso a 50 Hz) |
| Tipos de cuantizacion | No disponible (el artefacto es `policy.onnx`; no se documentan variantes cuantizadas) |
| Idiomas soportados | No disponible (no es un modelo de lenguaje) |
| Licencia | No disponible (no declarada en la ficha de Hugging Face) |
| Formato de pesos | ONNX (`policy.onnx`) más `manifest.json` conforme al esquema 2 del manifiesto de políticas de microduck |

## Arquitectura y entrenamiento

El modelo es una política de reinforcement learning para microduck con entrada de 61 dimensiones, salida de 14 acciones y frecuencia de ejecución de 50 Hz. Internamente el autor distingue dos componentes empaquetados en un único archivo: (1) una red "Cup" propia de Tug of War, entrenada por self-play a partir de sus propios checkpoints y promediada, que juega todos los *cup bouts* igual que en las versiones v16 a v17zf; y (2) cinco *rating bouts* fijos, entendidos como "cintas de acciones" (action tapes) que no son redes propias, sino secuencias de acciones fijas obtenidas por búsqueda local sobre bouts anteriores de terceros.

El entrenamiento de la red principal se documenta en el repositorio `pollen-robotics/microduck_rl`, rama `denrakeiw-070`, commit `6c0b5d452`, y el autor advierte de que el export se hizo desde un checkout con cambios sin confirmar (*uncommitted changes*). La procedencia de las cintas de acciones es explícitamente trazable: la semilla 1 (169.06610 cm) parte de `jrubiosainz/microduck-tug-r157-d60acdcd` (169.06554 cm), que a su vez enlaza con `alinalabaz/microduck-tug-rating-v47` (169.05892 cm), y así hasta versiones antiguas de los mismos autores; la semilla 4 (169.46930 cm) parte de `jrubiosainz/microduck-tug-r153-5b274b23`; la semilla 5 (168.55799 cm) es el bout de `alinalabaz/microduck-tug-rating-v45` sin cambios; y las semillas 2 y 3 son bouts de `git-pull-force-v17v-169007` y `jrubiosainz/microduck-tug-r134-d7d8e28d`. El normalizador de observaciones va embebido en `policy.onnx`, de modo que el robot debe alimentar observaciones en bruto. No se documentan hiperparámetros, número de pasos de entrenamiento, composición del dataset de simulación ni uso de RLHF/DPO (no aplica).

## Capacidades

- Control de locomoción bípeda de microduck en simulación a 50 Hz, con política perpetua que mantiene la marcha hasta recibir una orden de parada.
- Carga directa como *policy* en el demonio del robot mediante `robotctl policy load <slot> DenRakEiw/microduck-git-pull-force-v17zg-169008`.
- Toma de observaciones en bruto: el normalizador está embebido en el ONNX, por lo que no requiere preprocesado adicional por parte del usuario.
- Reproducción de *bouts* del entorno Tug of War mediante cintas de acciones fijas: cinco bouts con marcas declaradas de 169.06610 cm, 169.12681 cm, 168.82381 cm, 169.46930 cm y 168.55799 cm.
- Empaquetado dual: red neuronal propia para los *cup bouts* y cintas deterministas para los *rating bouts*.
- No es un modelo de lenguaje: no hay generación de texto, razonamiento simbólico, código, matemáticas, visión, *tool calling*, capacidades de agente ni multilingüismo.
- La model card cita etiquetas `microduck`, `onnx`, `robotics` y `reinforcement-learning`, y un `pipeline_tag: robotics`.

## Casos de uso

- Evaluación de políticas bípedas en simulación: cargar el checkpoint en un entorno de simulación de microduck y medir la puntuación de los cinco *rating bouts* declarados (hasta 169.46930 cm en la semilla 4) para comprobar si la cifra reportada se reproduce en local.
- Investigación en *policy remixing* colaborativo: usar la estructura de dos componentes (red propia más cintas fijas) como plantilla para combinar una política entrenada por self-play con secuencias de acciones mejoradas por búsqueda local de otros autores.
- Trazabilidad de experimentos en RL robótico: el documento de la model card describe una cadena de ascendientes de decenas de checkpoints (`microduck-tug-r49`, `microduck-tug-r79`, `microduck-tug-r153`, `microduck-tug-rating-v45`, etc.), útil como caso de estudio de reproducibilidad y atribución de créditos en modelos pequeños.
- Benchmarking de Tug of War: comparar los resultados declarados en centímetros con otras versiones del mismo linaje (por ejemplo, `git-pull-force-v17v-169007` o `microduck-tug-r157-d60acdcd`) para medir el efecto marginal de la búsqueda local sobre las cintas fijas.
- Integración en un *daemon* de control robótico: verificar el formato `manifest.json` (esquema 2 de `docs/policy-manifest.md` en el repositorio del demonio) y el flujo `robotctl policy load` como prueba de compatibilidad con el sistema de slots de políticas de microduck.
- Docencia y divulgación sobre RL aplicado a robótica: el modelo es un ejemplo compacto (repositorio de 0.0 GB y un único ONNX) de entrenamiento por self-play y evaluación basada en bouts, apto para sesiones prácticas en simulación.
- Análisis de licencias y atribución en modelos derivados: la model card es un caso práctico de cadena de derivación explícita con petición de apertura de discusión en caso de objeción por parte de los autores originales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible en el sentido convencional (MMLU, HumanEval, GSM8K u otros). El único rendimiento reportado por el autor corresponde a las marcas en centímetros de los cinco *rating bouts* del entorno Tug of War:

| Semilla | Marca declarada (cm) | Origen del bout |
|---|---|---|
| 1 | 169.06610 | Parte de `jrubiosainz/microduck-tug-r157-d60acdcd` (169.06554 cm) y mejora por búsqueda local propia |
| 2 | 169.12681 | Bout de `git-pull-force-v17v-169007`, mejora ligera propia |
| 3 | 168.82381 | Bout de `jrubiosainz/microduck-tug-r134-d7d8e28d`, sin cambios |
| 4 | 169.46930 | Parte de `jrubiosainz/microduck-tug-r153-5b274b23` (169.46929 cm), mejora ligera propia |
| 5 | 168.55799 | Bout de `alinalabaz/microduck-tug-rating-v45`, sin cambios |

Se indica también la marca global de la versión en el nombre del artefacto: "169.00880 cm" (cifra que aparece en el título `git-pull-force-v17zg-169008`). No hay número de descargas ni *likes* (0 y 0 en el momento de la consulta).

## Requisitos de hardware

- Al no publicarse el número de parámetros, no puede estimarse la VRAM de inferencia de forma fiable; el repositorio reporta 0.0 GB de tamaño.
- Al ser un único archivo `policy.onnx` con observaciones de 61 dimensiones y 14 acciones a 50 Hz, la carga computacional esperable es baja, pero no hay datos confirmados por el autor.
- No se especifican GPU recomendadas ni mínimas (ni A100, ni H100, ni RTX 4090, ni alternativas consumer).
- Ejecución sobre robot/simulador microduck mediante el demonio `robotctl` con `policy load`; no se documentan *runtimes* alternativos como vLLM, llama.cpp, Ollama o TGI (no aplican a un modelo de control robótico basado en ONNX).
- Latencia y *throughput*: no disponibles.
- La model card advierte explícitamente que el modelo es "simulation only, not for a real robot", por lo que su uso no está indicado para hardware físico.

## Comparativa con modelos similares

No se dispone de datos suficientes para comparar parámetros y arquitectura frente a alternativas; sí se conocen versiones hermanas del mismo linaje derivado, con las marcas que se citan en la model card:

| Modelo | Relación | Marca citada (cm) | Licencia | Disponibilidad |
|---|---|---|---|---|
| `DenRakEiw/microduck-git-pull-force-v17zg-169008` | Este modelo | 169.00880 (marca de versión); bouts hasta 169.46930 | No disponible | Hugging Face, 2026-12-27 |
| `jrubiosainz/microduck-tug-r157-d60acdcd` | Modelo base del *finetune* | 169.06554 | No disponible | Hugging Face |
| `alinalabaz/microduck-tug-rating-v47` | Antecesor indirecto (vía r157) | 169.05892 | No disponible | Hugging Face |
| `jrubiosainz/microduck-tug-r153-5b274b23` | Origen de la semilla 4 | 169.46929 | No disponible | Hugging Face |
| `alinalabaz/microduck-tug-rating-v45` | Origen de la semilla 5 | 168.55799 | No disponible | Hugging Face |
| `DenRakEiw/git-pull-force-v17v-169007` | Versión anterior del mismo autor | 169.12681 (semilla 2) | No disponible | Hugging Face |

No hay comparativas con modelos de la misma categoría fuera de este ecosistema de *policies* para microduck.

## Limitaciones y advertencias

- El propio autor indica "Simulation only, not for a real robot": el modelo no está validado para su ejecución en hardware físico.
- Licencia no disponible: no consta permiso explícito para uso comercial ni para redistribución; cualquier uso en producción requeriría contactar con el autor.
- La model card solicita que los autores originales abran una discusión si tienen objeciones ("If any author objects, please open a discussion here"), lo que refleja que la cadena de derivación es material sensible en cuanto a atribución.
- Origen del entrenamiento no reproducible al detalle: el export se realizó "from a checkout with uncommitted changes" en la rama `denrakeiw-070`, commit `6c0b5d452`, por lo que puede haber diferencias entre el código publicado y el artefacto final.
- Mezcla de métodos: la mitad de los bouts son "action tapes" fijas, no redes entrenadas; confundir la puntuación conjunta con la capacidad general de la red es un error de interpretación probable.
- Cifras no verificadas de forma independiente: todas las marcas en centímetros proceden de la documentación del autor; no hay resultados de terceros ni replicaciones publicadas.
- No existen resultados de rendimiento en zonas del entorno no cubiertas por los cinco bouts citados; el modelo podría degradarse fuera de esas condiciones.
- No hay datos declarados de sesgo, alucinación, idioma o contexto en el sentido habitual porque no es un modelo de lenguaje; aplica la limitación de que no se ha publicado ninguna documentación sobre robustez fuera de simulación.
- Cero descargas y cero *likes* en el momento de la ficha: no hay evidencia pública de uso compartido ni soporte de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/DenRakEiw/microduck-git-pull-force-v17zg-169008
- Modelo base: https://huggingface.co/jrubiosainz/microduck-tug-r157-d60acdcd
- Repositorio del robot microduck: https://github.com/pollen-robotics/microduck
- Repositorio de entrenamiento RL (rama `denrakeiw-070`): `pollen-robotics/microduck_rl`
- Antecesor `alinalabaz/microduck-tug-rating-v47`: https://huggingface.co/alinalabaz/microduck-tug-rating-v47
- Antecesor `alinalabaz/microduck-tug-rating-v45`: https://huggingface.co/alinalabaz/microduck-tug-rating-v45
- Antecesor `jrubiosainz/microduck-tug-r153-5b274b23`: https://huggingface.co/jrubiosainz/microduck-tug-r153-5b274b23
- Documentación del manifiesto de políticas: `docs/policy-manifest.md` en el repositorio del demonio de microduck (referencia citada en la model card, sin URL directa disponible)
