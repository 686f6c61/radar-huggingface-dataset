# jrubiosainz/microduck-tug-r31-42efc183

## Resumen

`microduck-tug-r31-42efc183` es una política neuronal para el juego Tug of War de la Microduck Arena del Space de Pollen Robotics en Hugging Face. Lo publica el usuario `jrubiosainz` como una entrada de arena, con librería `microduck`, pipeline `robotics` y pesos en formato ONNX. El modelo es un remix construido mediante fusion de veinte políticas publicadas por otros autores (alinalabaz, DenRakEiw, rumezhak, alexhegit y el propio autor) y su red está pensada para la simulación, no para controlar un robot físico.

Su relevancia radica en que documenta un proceso de búsqueda y validación reproducible: cada bout de rating parte de la mejor política publicada para esa semilla, se ajustan algunos valores de acción cerca del final del episodio y se conserva el cambio solo si el replay en el código oficial de la Arena mejora la puntuación. Con ello alcanza una media de 169,006639 cm en cinco semillas, con un incremento máximo documentado de 0,000489 cm frente a la política de partida.

La ficha se limita a la información disponible en Hugging Face; no hay model card con arquitectura, parámetros ni contexto, y el repositorio ocupa 0,0 GB en la fecha de consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (política neuronal para control en simulación; librería `microduck`, formato ONNX) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos ONNX; no se documentan variantes cuantizadas) |
| Idiomas soportados | no disponibles (modelo de robótica/política, no lingüístico) |
| Licencia | no disponible (el autor declara que las fuentes no tienen licencia salvo Apache-2.0 de alexhegit, cuyo texto se incluye) |
| Formato de pesos | ONNX (según tags y model card; tamaño del repo 0,0 GB) |

## Arquitectura y entrenamiento

La model card no especifica la arquitectura de la red (capas, dimensiones, función de activación ni tipo de entrada/salida), pero identifica los pesos como política neuronal en ONNX usada por la librería `microduck` en la Microduck Arena. El modelo se publica con la relación `base_model_relation: merge` y una lista de veinte modelos base, lo que indica que es un remix por fusión de políticas de distintos autores. La parte de rating hereda de `alinalabaz/microduck-tug-rating-v28`, `alinalabaz/microduck-tug-rating-v23`, `DenRakEiw/microduck-git-pull-force-v17b-169006`, `v17c` y `v17e`, entre otros; los bouts de copa los juega la red de `jrubiosainz/microduck-tug-cup8-a66-g66-centre`, basada en el fine-tuning de alinalabaz sobre `rumezhak/microduck-tug-cup7-tug14-search-own`, que a su vez parte de `DenRakEiw/microduck-songkran-duck-tug14`.

El procedimiento de entrenamiento/optimización descrito en la card es una búsqueda local sobre secuencias de acción: se modifica un pequeño subconjunto de acciones al final del episodio (no las 26 primeras acciones de cada bout), se replica el episodio con el código oficial de la Arena y se conserva el cambio solo si la puntuación en centímetros mejora. Las cifras documentadas de ajustes son 103 valores de acción modificados en la semilla 2, 8 en la semilla 5 y mejoras de 0,000489 cm y 0,000322 cm en las semillas 3 y 4, respectivamente. No se indican tokens, datasets, RLHF/DPO ni técnicas como decodificación especulativa; la verificación se realiza en dos procesos Linux x86_64 separados sobre el runner 5 con numpy 2.4.1, MuJoCo 3.10.0 y ONNX Runtime 1.24.4, con traza coincidente y hash SHA-256 de política `42efc183f632f59b78048490bc2394e8ea828c19bdd8c96b41f63231a3554ba3`.

## Capacidades

- Generación de acciones para el juego Tug of War de la Microduck Arena en simulación (MuJoCo).
- Política de control evaluada mediante replays en el código oficial de la Arena.
- Soporte de tool calling / function calling: no disponible (no aplica a este tipo de política).
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponibles (no es un modelo lingüístico).
- Capacidades especiales: documenta las etiquetas de metadatos `microduck`, `microduck-policy`, `microduck-arena`, `robotics` y `onnx`; no se indica modo pensamiento, visión, audio ni ventana de contexto.

## Casos de uso

- Investigación de fusion de políticas: el modelo sirve como ejemplo reproducible de combinación de pesos de veinte políticas base y de verificación de que la fusión no degrada el rendimiento respecto a cada fuente.
- Evaluación reproducibilidad en benchmarking: el autor publica un recibo de replay (`x86-replay-receipt.json`) y un hash de política para que terceros reproduzcan las cinco puntuaciones de rating.
- Búsqueda local sobre trayectorias de acción: el patrón de ajustar acciones tardías y revalidar en el entorno puede reutilizarse en otros problemas de control simulado de la Microduck Arena (por ejemplo, bouts de copa).
- Experimentación con simuladores MuJoCo y ONNX Runtime: la política puede ejecutarse con la pila indicada (numpy 2.4.1, MuJoCo 3.10.0, ONNX Runtime 1.24.4) sin GPU específica documentada.
- Análisis de herencia de políticas: sirve para estudiar cómo evoluciona una puntuación a lo largo de cadenas de remix como `songkran-duck-tug14` → `tug-cup7-tug14-search-own` → `tug-cup8` → `tug-rating` → este modelo.
- Competición en la Microduck Arena: como entrada del Space `pollen-robotics/microduck-arena` para medir slugs/rondas de Tug of War entre políticas.
- No debe usarse para control de robots reales: la propia card lo advierte de forma explícita ("Not a controller for a real robot").

## Benchmarks y rendimiento

Resultados de rating publicados en la model card (medida en centímetros, sobre cinco semillas):

| Semilla | Puntuación (cm) | Política de partida | Cambio aportado por la búsqueda |
|---|---|---|---|
| Seed 1 | 169,05676 | `alinalabaz/microduck-tug-rating-v28` | sin cambios |
| Seed 2 | 169,12675 | `DenRakEiw/microduck-git-pull-force-v17b-169006` | misma puntuación; 103 valores de acción ajustados |
| Seed 3 | 168,82380 | bout de `alinalabaz/microduck-tug-rating-v23` (168,82331 cm) | +0,000489 cm |
| Seed 4 | 169,46824 | `DenRakEiw/microduck-git-pull-force-v17c-169006` (169,46791 cm) | +0,000322 cm |
| Seed 5 | 168,55764 | `DenRakEiw/microduck-git-pull-force-v17e-169006` | misma puntuación; 8 valores de acción ajustados |
| Media | 169,006639 | | |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K, etc.) en la información disponible; no son aplicables a este tipo de política. Tampoco se documentan curvas de latencia ni throughput.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El tamaño del repositorio aparece como 0,0 GB en Hugging Face, lo que sugiere un modelo muy pequeño, pero no se publican cifras de parámetros ni de memoria.
- GPU recomendadas: no disponibles; la verificación del autor se realiza en Linux x86_64 con ONNX Runtime 1.24.4 y MuJoCo 3.10.0, sobre el runner 5 de la Arena, sin especificar GPU.
- Cabeza en GPU consumer: no disponible / no confirmado. Por el formato ONNX y el tamaño del repo es plausible ejecutarlo en CPU, pero no hay confirmación explícita.
- Opciones de despliegue: librería `microduck` con ONNX Runtime; integrado en el Space `pollen-robotics/microduck-arena`. No se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplica).
- Latencia y throughput estimados: no disponibles. Se documenta únicamente la consistencia de dos ejecuciones separadas en el runner 5 con traza coincidente.

## Comparativa con modelos similares

| Modelo | Relación | Parámetros | Contexto | Rating (cm) | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| `jrubiosainz/microduck-tug-r31-42efc183` (este) | Este modelo | no disponible | no disponible | 169,006639 (media 5 semillas) | no disponible | Hugging Face, ONNX, 0 descargas, 0 likes |
| `alinalabaz/microduck-tug-rating-v28` | Base de rating (Seed 1) | no disponible | no disponible | 169,05676 (Seed 1) | no disponible | Hugging Face |
| `DenRakEiw/microduck-git-pull-force-v17b-169006` | Base de rating (Seed 2) | no disponible | no disponible | 169,12675 (Seed 2) | no disponible | Hugging Face |
| `DenRakEiw/microduck-git-pull-force-v17c-169006` | Base de rating (Seed 4) | no disponible | no disponible | 169,46791 (Seed 4) | no disponible | Hugging Face |
| `DenRakEiw/microduck-git-pull-force-v17e-169006` | Base de rating (Seed 5) | no disponible | no disponible | 168,55764 (Seed 5) | no disponible | Hugging Face |
| `jrubiosainz/microduck-tug-cup8-a66-g66-centre` | Red usada en bouts de copa | no disponible | no disponible | no disponible | no disponible | Hugging Face |

Observación: en las semillas 1 y 2 este modelo no supera ligeramente a sus bases (en la semilla 2 iguala la puntuación), así que la mejora medible se concentra en las semillas 3 y 4 y es inferior a 0,001 cm. La comparativa con modelos de propósito general (LLM) no aplica.

## Limitaciones y advertencias

- Simulación únicamente: la card declara explícitamente "Simulation only" y "Not a controller for a real robot"; no debe trasladarse a hardware físico.
- Herencia sin licencias: salvo alexhegit (Apache-2.0), las políticas base no declaran licencia; el autor no relicencia el trabajo de terceros y no pidió permiso previo. Cualquier uso comercial requiere aclarar la cadena de derechos o pedir permiso a los autores (la propia card invita a abrir una discusión si alguien se opone).
- Mejora marginal: los incrementos documentados de la búsqueda son de 0,000489 cm y 0,000322 cm; en las semillas 1 y 2 no hay ganancia (empate exacto en el Seed 2). La media de 169,006639 cm depende de las cinco semillas elegidas.
- Número de semillas reducido: los resultados se limitan a cinco seed de rating; no hay batería amplia ni evaluación estadística.
- Sin datos de arquitectura ni de parámetros: no se puede estimar memoria, latencia ni robustez fuera de las condiciones del runner 5.
- Riesgo de alucinación: no aplica en el sentido lingüístico, pero sí hay riesgo de sobreajuste a los episodios concretos; las acciones solo se ajustan al final del episodio y las 26 primeras quedan intactas.
- Sesgos y multilingüe: no disponibles; el modelo no procesa lenguaje natural.
- Trazabilidad de los bouts de copa: el autor indica que los bouts de copa usan la red de `tug-cup8-a66-g66-centre`, que a su vez depende de fine-tuning de terceros; cualquier fallo en esa cadena afecta a la reproducibilidad.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: soporte de la comunidad muy bajo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/jrubiosainz/microduck-tug-r31-42efc183
- Space de la Arena: https://huggingface.co/spaces/pollen-robotics/microduck-arena
- Model cards de bases citadas (ejemplos): https://huggingface.co/alinalabaz/microduck-tug-rating-v28, https://huggingface.co/alinalabaz/microduck-tug-rating-v23, https://huggingface.co/DenRakEiw/microduck-git-pull-force-v17b-169006, https://huggingface.co/DenRakEiw/microduck-git-pull-force-v17c-169006, https://huggingface.co/DenRakEiw/microduck-git-pull-force-v17e-169006, https://huggingface.co/jrubiosainz/microduck-tug-cup8-a66-g66-centre
- Paper, blog o demo: no disponibles en la información proporcionada.
