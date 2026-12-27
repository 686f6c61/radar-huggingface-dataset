# jrubiosainz/microduck-tug-r61-12fafc8c

## Resumen

`microduck-tug-r61-12fafc8c` es una política de control para robótica simulada publicada por el usuario `jrubiosainz` en Hugging Face, orientada a la competición Tug of War de la Microduck Arena (un espacio de Hugging Face mantenido por Pollen Robotics). No es un modelo de lenguaje ni un controlador de un robot real: es una política entrenada y optimizada para una tarea concreta de simulación física, empaquetada en formato ONNX.

El modelo es un remix construido sobre una cadena larga de fusiones y ajustes de políticas previas de otros autores (DenRakEiw, alinalabaz, rumezhak, GinDuck y alexhegit). Para cada una de las cinco rondas de rating (semillas 1 a 5), la política parte de la mejor puntuación publicada por esa semilla y aplica una búsqueda propia que modifica un número muy reducido de acciones al final de la ronda, conservando el cambio solo si la puntuación mejora en el código oficial de la Arena. El resultado reportado es una media de 169,007015 cm.

Lo relevante de esta publicación es metodológico: documenta trazabilidad completa de fuentes (revisiones exactas en un fichero `NOTICE`), verificabilidad reproducible en dos procesos Linux x86_64 independientes con el mismo hash SHA-256 de la política y las mismas trazas, y transparencia sobre el alcance del cambio introducido (la búsqueda no toca las primeras 26 acciones de cada ronda). Es un ejemplo de ingeniería de evaluación rigurosa en competición simulada.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (política de control para robótica simulada, exportada a ONNX) |
| Parámetros totales | no disponible |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible (no aplica: no es un modelo de lenguaje) |
| Tipos de cuantización | no disponible |
| Idiomas soportados | no disponible (no aplica) |
| Licencia | no disponible; la obra de alexhegit incluida es Apache-2.0, el resto de fuentes no declaran licencia |
| Formato de pesos | ONNX |
| Librería | microduck |
| Pipeline | robotics |
| Hash de la política (SHA-256) | `12fafc8c1e2ff7d207053963e7c0c9d1cf12884d8b14c0fd10c503420c27feb7` |
| Semillas de rating | 5 |
| Puntuación media | 169,007015 cm |
| Relación con modelos base | merge (remix con trabajo propio) |

## Arquitectura y entrenamiento

No se detalla en la información disponible la arquitectura de la red (capas, número de parámetros, tipo de red neuronal). La model card indica que la política se exporta en ONNX y se ejecuta con ONNX Runtime 1.24.4 sobre MuJoCo 3.10.0 con numpy 2.4.1. El entrenamiento se describe únicamente como una búsqueda sobre políticas existentes: para cada semilla se parte de la mejor ronda publicada por otra fuente y se modifica un pequeño conjunto de valores de acción cerca del final de la ronda, validando el cambio contra el evaluador de la Arena.

La cadena de procedencia es explícita: los bouts de rating 1 a 5 parten respectivamente de `git-pull-force-v17m-169006` (DenRakEiw), `git-pull-force-v17b-169006` (DenRakEiw), `tug-rating-v23` (alinalabaz, sobre `git-pull-force-v16-169004`), `git-pull-force-v17i-169006` (DenRakEiw) y `tug-rating-v42` (alinalabaz). El resto de bouts (los de copa) se juegan con la red de `microduck-tug-cup8-a66-g66-centre`, fine-tuning de alinalabaz sobre `tug-cup7-tug14-search-own` de rumezhak, construido sobre `songkran-duck-tug14` de DenRakEiw. No se documentan datos de entrenamiento, número de tokens, ni procesos de RLHF/DPO (no aplica).

La innovación técnica destacable no es arquitectónica sino de búsqueda y evaluación: la búsqueda toca pocas acciones al final de cada ronda, no modifica las primeras 26 acciones, y el resultado se valida con replay sobre el código propio de la Arena. La reproducibilidad se comprueba ejecutando dos procesos Linux x86_64 separados en el runner 5 de la Arena (numpy 2.4.1, MuJoCo 3.10.0, ONNX Runtime 1.24.4), que producen los mismos cinco resultados y la misma traza (`x86-replay-receipt.json`).

## Capacidades

- Control de política para la tarea Tug of War en la Microduck Arena (simulación MuJoCo).
- Ejecución en formato ONNX mediante ONNX Runtime.
- Estrategia diferenciada por semilla: los bouts de rating usan remixes específicos por semilla; el resto de bouts (incluidos los de copa) usan la red de `microduck-tug-cup8-a66-g66-centre`.
- Búsqueda refinada de acciones al final de ronda, validada contra el evaluador de la Arena.
- Procedencia documentada con revisiones exactas de cada fuente en `NOTICE`.
- Verificación reproducible x86_64 con hash SHA-256 de la política y trazabilidad de traza.
- No dispone de capacidad de generación de texto, razonamiento, código, matemáticas, visión, audio, tool calling, agentes, multilingüismo ni modo thinking: no es un modelo de lenguaje.

## Casos de uso

- Participación en la Microduck Arena Tug of War: la política está concebida como entrada oficial para los bouts de esa competición simulada, ejecutándose con el código y el evaluador de la propia Arena.
- Reproducción y auditoría de resultados: el hash SHA-256 y el fichero `x86-replay-receipt.json` permiten que terceros reproduzcan los cinco resultados en un entorno equivalente y verifiquen la traza.
- Investigación sobre búsqueda local en políticas de control: el cambio mínimo (pocas acciones al final de ronda, primeras 26 acciones intactas) sirve como caso de estudio reproducible sobre qué margen queda en políticas ya optimizadas.
- Benchmarking de fusión de políticas: la cadena de merges y fine-tunings de DenRakEiw, alinalabaz, rumezhak y GinDuck permite estudiar cómo se propaga la mejora a través de múltiples remixes.
- Base para nuevos remixes: cualquier autor puede partir de estos bouts por semilla y aplicar su propia búsqueda, con trazabilidad clara de la fuente original.
- Desarrollo de infraestructura de evaluación reproducible: el protocolo de doble ejecución en procesos separados y comparación de resultados y trazas es directamente reutilizable como plantilla de CI para políticas simuladas.
- No es adecuado para despliegue en robots reales ni para tareas fuera de la simulación de la Arena.

## Benchmarks y rendimiento

Resultados de los cinco bouts de rating reportados en la model card (puntuación en centímetros, mayor es mejor):

| Semilla | Puntuación (cm) | Fuente de partida | Cambio añadido por la búsqueda |
|---|---|---|---|
| Seed 1 | 169,05832 | `git-pull-force-v17m-169006` (DenRakEiw), 169,05825 cm | +0,000072 cm |
| Seed 2 | 169,12675 | `git-pull-force-v17b-169006` (DenRakEiw), 169,12675 cm | misma puntuación; 146 valores de acción ajustados |
| Seed 3 | 168,82380 | `tug-rating-v23` (alinalabaz) sobre `git-pull-force-v16-169004` (DenRakEiw), 168,82331 cm | +0,000489 cm |
| Seed 4 | 169,46833 | `git-pull-force-v17i-169006` (DenRakEiw), 169,46826 cm | +0,000066 cm |
| Seed 5 | 168,55788 | `tug-rating-v42` (alinalabaz), 168,55788 cm | misma puntuación; 5 valores de acción ajustados |

| Métrica | Valor |
|---|---|
| Media de los 5 bouts de rating | 169,007015 cm |
| Política SHA-256 | `12fafc8c1e2ff7d207053963e7c0c9d1cf12884d8b14c0fd10c503420c27feb7` |
| Verificación | dos procesos Linux x86_64 separados en runner 5 con resultados y traza idénticos |

No se han publicado resultados de benchmarks de modelos de lenguaje (MMLU, HumanEval, GSM8K, etc.) en la información disponible, ni puntuaciones de los bouts de copa.

## Requisitos de hardware

- La model card no publica requisitos de VRAM ni de GPU. El tamaño del repositorio es de 0,0 GB, lo que sugiere artefactos muy pequeños.
- Ejecución de referencia documentada en CPU Linux x86_64 con numpy 2.4.1, MuJoCo 3.10.0 y ONNX Runtime 1.24.4 en el runner 5 de la Arena: no se requiere GPU para reproducir los resultados.
- No es necesaria una GPU dedicada; el modelo cabe holgadamente en cualquier máquina capaz de ejecutar MuJoCo y ONNX Runtime.
- Opciones de despliegue: el evaluador de la Microduck Arena (código propio de la Arena) y ONNX Runtime 1.24.4. No se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Puntuación seed | Licencia | Disponibilidad |
|---|---|---|---|---|
| `jrubiosainz/microduck-tug-r61-12fafc8c` | Política ONNX, remix | 169,05832 (seed 1) | no disponible | Hugging Face |
| `DenRakEiw/microduck-git-pull-force-v17m-169006` | Política ONNX | 169,05825 (seed 1) | no disponible | Hugging Face |
| `alinalabaz/microduck-tug-rating-v42` | Política ONNX | 168,55788 (seed 5) | no disponible | Hugging Face |
| `rumezhak/microduck-tug-cup7-tug14-search-own` | Política ONNX | no disponible | no disponible | Hugging Face |
| `alexhegit/microduck-tug-rocm` | Política ONNX | no disponible | Apache-2.0 | Hugging Face |

La comparativa es en la categoría de políticas de control para la Microduck Arena Tug of War. Las diferencias de puntuación entre estos modelos son del orden de 10⁻⁴ a 10⁻⁵ cm en los casos citados, lo que refleja que todos parten de bouts ya muy optimizados.

## Limitaciones y advertencias

- Solo simulación: la model card advierte explícitamente "Simulation only" y "Not a controller for a real robot". No debe usarse en un robot físico.
- Licencias sin resolver: salvo el trabajo de alexhegit (Apache-2.0, texto incluido), todas las fuentes declaran no tener licencia. La model card indica que no se ha relicenciado obra ajena y que no se pidió permiso a los autores antes de publicar; se remite a abrir una discusión si algún autor objeta. Restricciones de uso comercial: no disponibles y potencialmente problemáticas por la ausencia de licencias.
- Mejora marginal: los incrementos de la búsqueda son de hasta +0,000489 cm (seed 3) y nulos en puntuación en las semillas 2 y 5. La ganancia real frente a las políticas fuente es muy pequeña.
- Cambio acotado: la búsqueda solo modifica acciones cerca del final de cada ronda y no toca las primeras 26 acciones; no debe interpretarse como una mejora de la política base en todo su recorrido.
- Trazabilidad de bouts de copa: la model card no reporta la puntuación de los bouts de copa, solo indica qué red los juega.
- Riesgo de dependencia de versión: la reproducibilidad está atada a numpy 2.4.1, MuJoCo 3.10.0 y ONNX Runtime 1.24.4 en Linux x86_64; otras versiones podrían introducir diferencias numéricas.
- No es un modelo de lenguaje: no tiene utilidad para texto, código, visión, idiomas ni agentes.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/jrubiosainz/microduck-tug-r61-12fafc8c
- Microduck Arena (Space de Pollen Robotics): https://huggingface.co/spaces/pollen-robotics/microduck-arena
- Fichero de evidencia citado: `x86-replay-receipt.json` (en el repositorio del modelo)
- Fichero de créditos y licencias citado: `NOTICE` (en el repositorio del modelo)
