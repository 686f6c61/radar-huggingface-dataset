# jrubiosainz/microduck-tug-r41-11df3c81

## Resumen

`jrubiosainz/microduck-tug-r41-11df3c81` es una política neuronal en formato ONNX para la competición Tug of War de la Microduck Arena, un entorno de simulación robótica gestionado por Pollen Robotics. El modelo no es un controlador de robot real: su único propósito declarado es participar en la arena simulada. Se trata de un "remix" que parte de las mejores políticas publicadas para cada semilla y aplica una búsqueda propia que ajusta un pequeño número de valores de acción cerca del final de cada combate.

Técnicamente es un modelo de política comprimido (SHA-256 `11df3c8109eebd5078b7e9cbe2923509354f8521d6965266c64cfa767d33b466`) que se ejecuta con ONNX Runtime sobre MuJoCo (versión 3.10.0) y NumPy 2.4.1. Combina pesos de 20 modelos base mediante relaciones de fusión (*merge*) y añade una capa de búsqueda local: reejecuta el combate sobre el código de la propia arena y conserva una modificación solo si mejora la puntuación.

Su relevancia es limitada fuera del ámbito de la competición: se trata de un experimento de optimización evolutiva aplicada a políticas robóticas ligeras. El modelo logra una media de 169,006947 cm en las cinco semillas de rating, con mejoras respecto a las políticas de partida que van desde 0,000024 cm hasta 0,000489 cm, o simplemente manteniendo la puntuación con varios valores de acción ajustados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Política neuronal en ONNX (arquitectura no especificada en la documentación) |
| Parametros totales | No disponible |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible (no aplica; es una política robótica, no un modelo de lenguaje) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No aplica (modelo de control robótico, no de lenguaje) |
| Licencia | No disponible para el modelo; las fuentes declaran Apache-2.0 (alexhegit) y sin licencia (el resto). No se relicencia nada |
| Formato de pesos | ONNX |
| Tamano del repositorio | 0,0 GB |
| Pipeline | robotics |
| Libreria | microduck |

## Arquitectura y entrenamiento

El modelo se presenta como una fusión (*merge*) de veinte modelos base, lo que sugiere una composición de políticas entrenadas por varios autores (alinalabaz, DenRakEiw, rumezhak, alexhegit, GinDuck y el propio jrubiosainz). No se documenta la arquitectura interna (número de capas, neuronas, si es un MLP o una red recurrente) ni el proceso de entrenamiento original de las políticas fuente.

La innovación principal es el procedimiento de búsqueda local: para cada una de las cinco semillas de rating, parte de la mejor política publicada y ajusta un pequeño conjunto de valores de acción en los últimos pasos del combate. Las primeras 26 acciones de cada combate no se modifican. Cada candidato se reejecuta sobre el código de la arena y solo se acepta si mejora la puntuación. El ajuste número de valores modificados varía entre semillas: 15, 107, 0 (sin cambios netos, solo 0,000489 cm añadidos en una), 0 (0,000024 cm añadidos) y 16. Para el resto de combates (todos los de copa) se utiliza la red de `microduck-tug-cup8-a66-g66-centre`, un fine-tuning de alinalabaz sobre `tug-cup7-tug14-search-own` de rumezhak, que a su vez deriva de `songkran-duck-tug14` de DenRakEiw.

La evidencia de reproducibilidad se aporta con dos procesos separados de Linux x86_64 ejecutados en el runner 5 de la arena (numpy 2.4.1, MuJoCo 3.10.0, ONNX Runtime 1.24.4), que produjeron las mismas cinco puntuaciones y el mismo trazado (`x86-replay-receipt.json`).

## Capacidades

- Control de política en simulación MuJoCo dentro de la Microduck Arena (Tug of War).
- Ejecución como política ONNX determinista, con SHA-256 verificable.
- Procedimiento de búsqueda local documentado que mejora puntuaciones de combate respecto a políticas de partida.
- Reproducibilidad entre procesos independientes (x86_64, numpy, MuJoCo, ONNX Runtime).
- Fusión de políticas provenientes de múltiples autores mediante relaciones de merge.
- No es un controlador para robots reales (así se indica explícitamente).
- No dispone de capacidades de lenguaje, visión, tool calling, agentes ni multilingüismo: el pipeline es `robotics`.

## Casos de uso

- Evaluación de políticas en la Microduck Arena: el modelo sirve como participante concreto en la competición Tug of War, con puntuaciones documentadas por semilla (169,05816; 169,12675; 168,82380; 169,46828; 168,55774 cm).
- Reproducción de experimentos de búsqueda evolutiva: las dos ejecuciones independientes documentadas (`x86-replay-receipt.json`) permiten validar el procedimiento de ajuste de acciones sobre código de arena.
- Estudio de técnicas de fusión de modelos de política: los 20 modelos base con relaciones de merge documentadas permiten estudiar cómo se combinan políticas entrenadas por distintos autores.
- Comparación de estrategias de optimización local: los ajustes de 15, 16 y 107 valores de acción demuestran que cambios mínimos near-terminales producen mejoras medibles, útil como caso de estudio en optimización de políticas.
- Benchmarking de entornos de simulación: la ficha proporciona una referencia concreta de puntuaciones (media 169,006947 cm) para calibrar réplicas de la arena en MuJoCo 3.10.0 y ONNX Runtime 1.24.4.
- Auditoría de atribución y licencias: el repositorio incluye un archivo `NOTICE` con las revisiones exactas de cada fuente y el texto de la licencia Apache-2.0 de alexhegit, útil como caso práctico de trazabilidad de licencias en modelos fusionados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

Los únicos datos de rendimiento son las puntuaciones de las cinco semillas de rating de la competición Tug of War:

| Semilla | Puntuacion (cm) | Política de partida |
|---|---|---|
| Seed 1 | 169,05816 | alinalabaz `tug-rating-v35` (misma puntuación; 15 acciones ajustadas) |
| Seed 2 | 169,12675 | DenRakEiw `git-pull-force-v17b-169006` (misma puntuación; 107 acciones ajustadas) |
| Seed 3 | 168,82380 | alinalabaz `tug-rating-v23` sobre `git-pull-force-v16-169004` (mejora de 0,000489 cm) |
| Seed 4 | 169,46828 | DenRakEiw `git-pull-force-v17i-169006` (mejora de 0,000024 cm) |
| Seed 5 | 168,55774 | alinalabaz `tug-rating-v36` (misma puntuación; 16 acciones ajustadas) |
| Media | 169,006947 | — |

## Requisitos de hardware

- VRAM estimada: no disponible; el tamaño del repositorio es de 0,0 GB (lo que sugiere un modelo muy pequeño, inferior a 100 MB, aunque no se confirma el número de parámetros).
- GPU recomendadas: no especificadas; el modelo se ha ejecutado y validado en CPU (dos procesos Linux x86_64 con numpy 2.4.1, MuJoCo 3.10.0 y ONNX Runtime 1.24.4 en el runner 5 de la arena).
- Cabe en cualquier GPU consumer y probablemente también en CPU, dado el tamaño cercano a cero y la ejecución documentada sin GPU.
- Opciones de despliegue: ONNX Runtime 1.24.4 sobre el código de la arena Microduck; no se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a una política robótica).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Puntuacion de referencia | Licencia | Disponibilidad |
|---|---|---|---|---|
| jrubiosainz/microduck-tug-r41-11df3c81 | Política ONNX (merge) | 169,006947 cm (media de 5 semillas) | No disponible (fuentes Apache-2.0 y sin licencia) | Hugging Face, 0 descargas |
| alinalabaz/microduck-tug-rating-v35 | Política de la que parte Seed 1 | 169,05816 cm (Seed 1) | No declarada | Hugging Face |
| alinalabaz/microduck-tug-rating-v36 | Política de la que parte Seed 5 | 168,55774 cm (Seed 5) | No declarada | Hugging Face |
| DenRakEiw/microduck-git-pull-force-v17i-169006 | Política de la que parte Seed 4 | 169,46826 cm (Seed 4) | No declarada | Hugging Face |
| rumezhak/microduck-tug-cup7-tug14-search-own | Política base de la red de cup8 | No disponible | No declarada | Hugging Face |

Las diferencias entre el remix y las políticas de partida son muy pequeñas (entre 0 y 0,000489 cm), dado que el procedimiento de búsqueda solo modifica acciones al final del combate.

## Limitaciones y advertencias

- Diseñado exclusivamente para simulación: no es un controlador para robot real (afirmación explícita de la model card).
- Restricciones de licencia: el modelo no tiene licencia declarada; las fuentes (salvo alexhegit, Apache-2.0) tampoco declaran licencia y no se relicencia ningún trabajo ajeno. El uso comercial no está autorizado explícitamente y podría estar sujeto a los Términos de Servicio de Hugging Face sobre el contenido de terceros.
- El autor indica que no pidió permiso a los autores originales para esta entrada; cualquier autor puede abrir una discusión en el repositorio para mostrar objeciones.
- Riesgo de atribución: depende de 20 modelos base; el archivo `NOTICE` lista cada fuente con su revisión exacta, pero la cadena de autoría es compleja y no todas las fuentes tienen licencia.
- Sesgo y alucinación: no aplican en el sentido de un modelo de lenguaje, pero no hay documentación sobre sesgos en la política ni sobre comportamientos anómalos en situaciones fuera de la arena.
- Idiomas y contexto: no aplicable (modelo de control, no de texto).
- Sin documentación de arquitectura interna ni de parámetros: dificulta la reutilización fuera del entorno de la arena.
- El tamaño del repositorio es de 0,0 GB redondeado, lo que no garantiza que se haya cargado correctamente el peso; verificar disponibilidad del archivo ONNX antes de su uso.

## Enlaces

- Hugging Face: https://huggingface.co/jrubiosainz/microduck-tug-r41-11df3c81
- Microduck Arena (Space): https://huggingface.co/spaces/pollen-robotics/microduck-arena
- Repositorio fuente citado en la model card: `x86-replay-receipt.json` y `NOTICE` (en el propio repositorio de Hugging Face)
- Modelo base principal: https://huggingface.co/jrubiosainz/microduck-tug-cup8-a66-g66-centre
- Modelos base adicionales: https://huggingface.co/alinalabaz/microduck-tug-rating-v35, https://huggingface.co/alinalabaz/microduck-tug-rating-v36, https://huggingface.co/DenRakEiw/microduck-git-pull-force-v17b-169006, https://huggingface.co/DenRakEiw/microduck-git-pull-force-v17i-169006, https://huggingface.co/rumezhak/microduck-tug-cup7-tug14-search-own, https://huggingface.co/alexhegit/microduck-tug-rocm, https://huggingface.co/DenRakEiw/microduck-songkran-duck-tug14
