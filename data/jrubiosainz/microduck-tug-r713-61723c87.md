# jrubiosainz/microduck-tug-r713-61723c87

## Resumen

`microduck-tug-r713-61723c87` es una política de control para robótica simulada publicada por el usuario `jrubiosainz` en Hugging Face, etiquetada como `microduck-policy`, `microduck-arena` y `robotics`. Se trata de una entrada para la competición Tug of War de la Microduck Arena, un entorno de simulación gestionado por Pollen Robotics, y no de un controlador para un robot físico. El modelo se distribuye en formato ONNX y se ejecuta con la librería `microduck` sobre MuJoCo.

El modelo es el resultado de un *merge* de 19 políticas base publicadas por otros autores (alinalabaz, DenRakEiw, rumezhak, alexhegit y el propio jrubiosainz), sobre las que el autor aplica una búsqueda propia que modifica unas pocas acciones al final de cada combate de evaluación. La model card reporta una media de 169,195740 cm en cinco *rating bouts*, con mejoras marginales sobre las políticas de partida (entre 0,000179 cm y 0,528002 cm por semilla).

Su relevancia es acotada: es una entrada de competición con utilidad para investigar búsqueda de políticas y *policy merging* en entornos de simulación, no un modelo de propósito general. No hay información sobre arquitectura de red, número de parámetros ni contexto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (política de control en formato ONNX, librería `microduck`) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible (no aplica: política de control, no modelo de lenguaje) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (no aplica) |
| Licencia | no disponible (los orígenes declaran licencias dispares: Apache-2.0 para el trabajo de alexhegit; el resto sin licencia declarada) |
| Formato de pesos | ONNX |
| Pipeline | robotics |
| Libreria | microduck |
| Tamano del repositorio | 0,0 GB |
| SHA-256 de la política | `61723c878c8c56189ea1e16395abb534b17532b8dca2bbb7f8808a14a434e07a` |
| Modelo base (relación) | merge de 19 políticas |

## Arquitectura y entrenamiento

No se proporciona información sobre la arquitectura de la red neuronal subyacente (capas, tipo de red, dimensión de observaciones o acciones). El artefacto es una política en ONNX ejecutable con la librería `microduck`, evaluada sobre MuJoCo 3.10.0 con ONNX Runtime 1.24.4 y numpy 2.4.1 en Linux x86_64.

El proceso de construcción es un *merge* declarado (`base_model_relation: merge`) de 19 políticas publicadas en Hugging Face, incluyendo `alinalabaz/microduck-tug-rating-v7`, `v19`, `v20`, `v21`, `v22`, `v66`, `v88`, `v94`, `alinalabaz/microduck-tug-cup8`, `DenRakEiw/microduck-git-pull-force-v16-169004`, `v17-169005`, `v17zm-169009`, `rating-v2-169002`, `DenRakEiw/microduck-songkran-duck-tug14`, `rumezhak/microduck-tug-cup7-tug14-search-own`, `alexhegit/microduck-tug-rocm`, `jrubiosainz/microduck-tug-cup7-rocm-2c9884b2`, `jrubiosainz/microduck-tug-cup7-rocm-acf0caaa` y `jrubiosainz/microduck-tug-cup8-a66-g66-centre`. Sobre cada *rating bout* se parte del mejor resultado publicado para esa semilla y se aplica una búsqueda que altera unas pocas acciones cerca del final del combate; el cambio se conserva solo si la puntuación mejora al reproducirlo con el código de la Arena. Las primeras 26 acciones de cada combate no se tocan. El resto de combates (todos los de copa) los juega la red de `microduck-tug-cup8-a66-g66-centre`.

## Capacidades

- Control de política para la prueba Tug of War de la Microduck Arena en simulación (MuJoCo).
- Ejecución determinista: dos procesos Linux x86_64 independientes en el runner 5 de la Arena produjeron los mismos cinco resultados y la misma traza (ver `x86-replay-receipt.json`).
- Reproducibilidad verificable mediante hash SHA-256 de la política y fichero de recibo de reproducción.
- No soporta generación de texto, razonamiento, código, matemáticas, visión ni audio.
- No hay soporte declarado de *tool calling*, agentes ni capacidades multilingües (no aplica).
- No es un controlador para un robot real; el propio autor lo indica explícitamente.

## Casos de uso

- Evaluación de *policy merging* en robótica simulada: el modelo sirve como caso de estudio de cómo combinar 19 políticas existentes y cuantificar la ganancia de una búsqueda local sobre el mejor resultado previo por semilla (mejoras de 0,000179 cm a 0,528002 cm).
- Investigación en búsqueda de acciones terminales: el método descrito (modificar unas pocas acciones al final del combate y conservar el cambio si mejora la puntuación) es replicable sobre otros entornos de la Arena para estudiar la sensibilidad del resultado a las últimas decisiones de la política.
- Reproducción de resultados de competición: gracias al SHA-256 y al recibo de reproducción en x86_64, un tercero puede verificar que los cinco resultados reportados (169,71883; 169,23262; 168,93792; 169,47393; 168,61540 cm) se obtienen de forma determinista.
- Línea base para nuevas entradas en la Microduck Arena: al partir de las mejores políticas publicadas por semilla, cualquier participante puede comparar su búsqueda contra este punto de referencia.
- Integración en pipelines de evaluación con ONNX Runtime: el artefacto ONNX se carga con `microduck` sobre MuJoCo 3.10.0, lo que permite automatizar torneos y registrar trazas sin depender de un framework de aprendizaje profundo concreto.
- Estudio de linaje y atribución de políticas: la model card documenta la cadena de dependencias (`songkran-duck-tug14` → `tug-cup7-tug14-search-own` → `tug-cup8-a66-g66-centre` → esta entrada), útil para analizar cómo se propagan mejoras entre políticas derivadas.

## Benchmarks y rendimiento

Resultados reportados en la model card para los cinco *rating bouts* (unidades en centímetros):

| Rating bout | Resultado (cm) | Política de partida | Resultado de partida (cm) | Ganancia de la búsqueda (cm) |
|---|---|---|---|---|
| Seed 1 | 169,71883 | alinalabaz/`tug-rating-v88` | 169,19082 | 0,528002 |
| Seed 2 | 169,23262 | alinalabaz/`tug-rating-v66` | 169,13251 | 0,100112 |
| Seed 3 | 168,93792 | alinalabaz/`tug-rating-v88` | 168,93774 | 0,000179 |
| Seed 4 | 169,47393 | DenRakEiw/`git-pull-force-v17zm-169009` | 169,46935 | 0,004584 |
| Seed 5 | 168,61540 | alinalabaz/`tug-rating-v94` | 168,55829 | 0,057113 |
| Media | 169,195740 | — | — | — |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la información disponible; no aplican a este tipo de artefacto.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El tamaño del repositorio es de 0,0 GB, lo que sugiere un artefacto ONNX muy pequeño, pero no se publica el número de parámetros ni el consumo de memoria.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible; la evidencia de ejecución publicada corresponde a CPU en Linux x86_64 (dos procesos independientes en el runner 5 de la Arena).
- Opciones de despliegue: ONNX Runtime 1.24.4 con la librería `microduck`, sobre MuJoCo 3.10.0 y numpy 2.4.1. No se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Resultado reportado | Licencia | Disponibilidad |
|---|---|---|---|---|
| `jrubiosainz/microduck-tug-r713-61723c87` (este) | Política ONNX para Tug of War | Media 169,195740 cm en 5 rating bouts | No disponible | Hugging Face, 0 descargas, 0 likes |
| `alinalabaz/microduck-tug-rating-v88` | Política base | 169,19082 cm (seed 1) y 168,93774 cm (seed 3) según esta model card | No declarada | Hugging Face |
| `DenRakEiw/microduck-git-pull-force-v17zm-169009` | Política base | 169,46935 cm (seed 4) según esta model card | No declarada | Hugging Face |
| `alinalabaz/microduck-tug-rating-v94` | Política base | 168,55829 cm (seed 5) según esta model card | No declarada | Hugging Face |
| `alinalabaz/microduck-tug-rating-v66` | Política base | 169,13251 cm (seed 2) según esta model card | No declarada | Hugging Face |

No se dispone de comparativas con modelos de otras categorías; los únicos comparables son las políticas de la propia Microduck Arena, cuyos resultados aquí citados provienen de la model card de este repositorio.

## Limitaciones y advertencias

- Solo simulación: el autor indica explícitamente que no es un controlador para un robot real.
- Ganancia muy pequeña en varios *bouts*: en la semilla 3 la mejora es de 0,000179 cm y en la semilla 4 de 0,004584 cm, lo que está en el orden de la precisión de medida y no permite afirmar una mejora robusta.
- Evaluación limitada a cinco semillas de *rating*; el resto de combates (todos los de copa) los juega la red de `microduck-tug-cup8-a66-g66-centre`, por lo que el comportamiento del *merge* fuera de esas cinco trayectorias no está caracterizado.
- Licencias heterogéneas y no resueltas: solo el trabajo de alexhegit declara Apache-2.0; el resto de fuentes no declara licencia y el autor indica que no se relicencia nada y que no pidió permiso a los autores. Riesgo legal para uso comercial o redistribución.
- El autor invita a abrir una discusión si algún autor original objeta, lo que implica que la situación de derechos no está cerrada.
- Sin información sobre arquitectura, parámetros, cuantización ni requisitos de hardware, lo que dificulta estimar coste de despliegue o portabilidad.
- Sesgos conocidos y riesgo de alucinación: no aplican en el sentido habitual (no es un modelo generativo de lenguaje); no se reportan sesgos.
- Soporte de idiomas: no aplica.
- Cero descargas y cero likes en el momento de la consulta; no hay evidencia de uso independiente fuera del runner de la Arena.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/jrubiosainz/microduck-tug-r713-61723c87
- Microduck Arena (Space de Pollen Robotics): https://huggingface.co/spaces/pollen-robotics/microduck-arena
- Política base principal: https://huggingface.co/jrubiosainz/microduck-tug-cup8-a66-g66-centre
- Política base `alinalabaz/microduck-tug-rating-v88`: https://huggingface.co/alinalabaz/microduck-tug-rating-v88
- Política base `alinalabaz/microduck-tug-rating-v94`: https://huggingface.co/alinalabaz/microduck-tug-rating-v94
- Política base `DenRakEiw/microduck-git-pull-force-v17zm-169009`: https://huggingface.co/DenRakEiw/microduck-git-pull-force-v17zm-169009
- Política base `rumezhak/microduck-tug-cup7-tug14-search-own`: https://huggingface.co/rumezhak/microduck-tug-cup7-tug14-search-own
- Política base `DenRakEiw/microduck-songkran-duck-tug14`: https://huggingface.co/DenRakEiw/microduck-songkran-duck-tug14
- Política base `alexhegit/microduck-tug-rocm` (Apache-2.0): https://huggingface.co/alexhegit/microduck-tug-rocm
