# jrubiosainz/microduck-tug-r892-e006a355

## Resumen

`jrubiosainz/microduck-tug-r892-e006a355` es una política de control para robótica simulada publicada en Hugging Face por el usuario jrubiosainz. Su propósito concreto es competir en la prueba de Tug of War de la Microduck Arena, un entorno de simulación física (MuJoCo) donde dos agentes compiten tirando de una cuerda. No es un modelo de lenguaje ni un modelo generalista: es una política entrenada exclusivamente para una tarea de control motor en simulación.

El modelo es un *remix* construido a partir de 20 políticas base publicadas por otros autores (alinalabaz, DenRakEiw, rumezhak, alexhegit y el propio jrubiosainz), combinadas mediante fusión de pesos (`base_model_relation: merge`). El autor aplica además una búsqueda propia sobre las acciones finales de cada combate para mejorar la puntuación.

La relevancia es acotada: se trata de una entrada de comunidad en un ranking abierto de políticas robóticas simuladas, con evidencia de reproducibilidad (dos procesos Linux x86_64 dieron el mismo resultado) y un SHA-256 de política verificable. Su valor es como referencia de metodología de búsqueda y fusión de políticas en un benchmark de robótica sim, no como componente desplegable en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red de política para control robótico en simulación (detalles internos no disponibles) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (política de control, no modelo de secuencia) |
| Tipos de cuantizacion | ONNX como formato de exportación; cuantizaciones disponibles no especificadas |
| Idiomas soportados | no aplica (entrada/salida numérica de observaciones y acciones) |
| Licencia | no disponible (los fuentes declaran sin licencia; alexhegit es Apache-2.0) |
| Formato de pesos | ONNX |

## Arquitectura y entrenamiento

No se dispone de información detallada sobre la arquitectura interna de la red (capas, dimensión de observación, número de parámetros). Sí se sabe que el modelo se entrega en formato ONNX y que se ejecuta con ONNX Runtime 1.24.4 sobre MuJoCo 3.10.0 con numpy 2.4.1, según los datos de evidencia del autor.

El entrenamiento combina dos mecanismos. Primero, una fusión de pesos a partir de 20 políticas base procedentes de distintos autores, cada una con sus propios orígenes encadenados (por ejemplo, `microduck-tug-cup8-a66-g66-centre` parte de `tug-cup7-tug14-search-own` de rumezhak, que a su vez se apoya en `songkran-duck-tug14` de DenRakEiw). Segundo, una búsqueda propia del autor que modifica unas pocas acciones cerca del final de cada combate, re-ejecuta la simulación con el código de la Arena y conserva el cambio solo si la puntuación mejora. Las 26 primeras acciones de cada combate quedan intactas. No se menciona RLHF, DPO ni decodificación especulativa.

## Capacidades

- Control motor en simulación física (MuJoCo) para la tarea de Tug of War de la Microduck Arena.
- Política determinista orientada a maximizar la distancia de tracción (medida en centímetros) en una serie de semillas fijas.
- Ejecución mediante ONNX Runtime en entornos Linux x86_64.
- Reproducibilidad verificable: SHA-256 de política `e006a355e23ab0aa9b77270db0b92e613567b0a2f79a501da41e494096e56cb5`.
- No soporta generación de texto, código, matemáticas, visión, tool calling, agentes ni capacidades multilingües.
- No es un controlador válido para un robot físico: la model card declara explícitamente que su uso es solo en simulación.

## Casos de uso

- Benchmark de políticas en la Microduck Arena: el modelo se sube como entrada al ranking de Tug of War y se evalúa con el código propio de la Arena.
- Investigación en fusión de políticas: sirve como caso de estudio de *merge* de pesos entre 20 políticas de distintos autores con procedencias trazadas.
- Metodología de búsqueda local sobre trayectorias: la técnica de modificar solo las acciones finales y validar con re-ejecución es reproducible en otros benchmarks de control.
- Evaluación de reproducibilidad de simulaciones: el fichero `x86-replay-receipt.json` documenta dos procesos independientes con resultado idéntico, útil como plantilla de verificación.
- Análisis de cadena de procedencia de pesos: la model card incluye un registro de revisiones exactas de cada fuente en `NOTICE`, aplicable a estudios de atribución en modelos derivados.
- Docencia y divulgación sobre robótica simulada: ejemplo de pipeline mínimo (ONNX + MuJoCo + numpy) para ejecutar una política en un entorno físico simplificado.

## Benchmarks y rendimiento

Resultados de combates de la categoría *rating* declarados por el autor:

| Combate | Puntuación (cm) | Origen base | Mejora de la búsqueda (cm) |
|---|---|---|---|
| Seed 1 | 169.71931 | alinalabaz `tug-rating-v123` (169.71912) | 0.000197 |
| Seed 2 | 169.23400 | alinalabaz `tug-rating-v66` (169.13251) | 0.101489 |
| Seed 3 | 169.62746 | alinalabaz `tug-rating-v137` (169.62739) | 0.000077 |
| Seed 4 | 170.30467 | alinalabaz `tug-rating-v116` (169.47455) | 0.830126 |
| Seed 5 | 169.32173 | alinalabaz `tug-rating-v136` (169.32173) | 0.0 (5 valores de acción ajustados, misma puntuación) |
| Media | 169.641435 | — | — |

No se han publicado resultados para benchmarks estándar (MMLU, HumanEval, GSM8K u otros): no aplican a este tipo de modelo.

## Requisitos de hardware

- VRAM estimada: no disponible; el repositorio ocupa 0.0 GB y el modelo se carga en formato ONNX, sin cifras de tamaño de fichero desglosadas.
- GPU recomendadas: no disponibles; por el tamaño declarado (0.0 GB) la inferencia es viable en CPU.
- Cabe en GPU de consumo: con los datos disponibles, la inferencia es ligera y no requiere hardware específico; no hay requisitos publicados.
- Opciones de despliegue: ONNX Runtime 1.24.4 con numpy 2.4.1 y MuJoCo 3.10.0, en el entorno de la Microduck Arena. No se documenta soporte con vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de política.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Origen | Puntuación rating (cm) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `jrubiosainz/microduck-tug-r892-e006a355` | Política ONNX | Remix de 20 fuentes | Media 169.641435 | no disponible | Hugging Face |
| `alinalabaz/microduck-tug-r123` | Política | Publicado | 169.71912 (seed 1) | no disponible | Hugging Face |
| `jrubiosainz/microduck-tug-cup8-a66-g66-centre` | Política | Fine-tuning de rumezhak | no disponible | no disponible | Hugging Face |
| `alexhegit/microduck-tug-rocm` | Política | Publicado | no disponible | Apache-2.0 | Hugging Face |

No hay otras comparativas de modelos publicadas para esta tarea.

## Limitaciones y advertencias

- Uso exclusivamente en simulación: la model card indica que no es un controlador para un robot real.
- Licencia ambiguada: los autores de las políticas base no declaran licencia; alexhegit es Apache-2.0. El autor reconoce no haber re-licenciado trabajo ajeno ni consultado a los autores originales.
- Procedencia compleja: los pesos derivan de 20 modelos con genealogías encadenadas; cualquier uso comercial o redistribución requiere revisar la cadena completa en `NOTICE`.
- Alcance muy restringido: la política está especializada en una única tarea (Tug of War) y en un conjunto fijo de semillas; no generaliza a otras tareas de control.
- Sin datos de arquitectura ni tamaño de parámetros: no se puede estimar capacidad ni comportamiento fuera de la Arena.
- Dependencia de versiones exactas: los resultados se verificaron con numpy 2.4.1, MuJoCo 3.10.0 y ONNX Runtime 1.24.4; otras versiones pueden variar la puntuación.
- Riesgo de alucinación: no aplica, al no ser un modelo generativo.
- Sin soporte multilingüe ni de texto: no aplica entrada natural.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/jrubiosainz/microduck-tug-r892-e006a355
- Microduck Arena (Space): https://huggingface.co/spaces/pollen-robotics/microduck-arena
- Modelo base principal: https://huggingface.co/jrubiosainz/microduck-tug-cup8-a66-g66-centre
- Fuentes citadas: https://huggingface.co/alinalabaz/microduck-tug-rating-v123, https://huggingface.co/DenRakEiw/microduck-songkran-duck-tug14, https://huggingface.co/rumezhak/microduck-tug-cup7-tug14-search-own, https://huggingface.co/alexhegit/microduck-tug-rocm
