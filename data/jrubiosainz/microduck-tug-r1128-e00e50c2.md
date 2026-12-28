# jrubiosainz/microduck-tug-r1128-e00e50c2

## Resumen

`jrubiosainz/microduck-tug-r1128-e00e50c2` es una política neuronal entrenada para la competición Tug of War de la Microduck Arena, un entorno de simulación gestionado por Pollen Robotics en Hugging Face Spaces. El modelo no es un modelo de lenguaje ni un controlador para un robot físico: es un policy especializado en una tarea concreta de robótica simulada, exportado en formato ONNX y consumido mediante la librería `microduck`.

La política es un remix construido por el autor a partir de veinte políticas publicadas por otros participantes (alinalabaz, DenRakEiw, rumezhak, alexhegit y el propio jrubiosainz), combinadas mediante fusión de modelos (`base_model_relation: merge`). La model card documenta cinco bouts de evaluación ("rating bouts") con distancias medidas en centímetros, con una media de 169,723747 cm, y declara que la búsqueda propia del autor solo modifica unas pocas acciones cerca del final de cada bout, dejando intactas las primeras 26 acciones.

Su relevancia es acotada pero clara dentro de su nicho: sirve como referencia reproducible de una política de competición en simulación, con evidencia de replay verificable (SHA-256 de la política y dos procesos Linux x86_64 independientes que reproducen los mismos resultados) y con trazabilidad explícita de los créditos y licencias de cada modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (política neuronal exportada en ONNX; no se detalla la topología de red) |
| Parametros totales | No disponible |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | No disponible (no aplica: no es un modelo de lenguaje) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible (no aplica: política de control robótico) |
| Licencia | No disponible para la política propia; los modelos base declaran mayoritariamente "sin licencia", salvo el trabajo de alexhegit, que es Apache-2.0 |
| Formato de pesos | ONNX |
| Libreria | microduck |
| Pipeline | robotics |
| Tamano del repositorio | 0.0 GB |
| Hash de la politica | SHA-256 `e00e50c28895f90f3be64debe074e8e2685b373b4f19471140f35b596656adb2` |
| Descargas / likes | 0 / 0 |
| Fecha de creacion | 2026-12-28 |

## Arquitectura y entrenamiento

La información disponible no describe la arquitectura interna de la red (capas, número de parámetros, función de activación ni esquema de observación/acción). Lo que sí se documenta es el proceso de construcción: se trata de un **merge** de veinte políticas base, entre ellas `alinalabaz/microduck-tug-rating-v123`, `jrubiosainz/microduck-tug-r806-21fea38e`, `alinalabaz/microduck-tug-rating-v167`, `alinalabaz/microduck-tug-rating-v157`, `alinalabaz/microduck-tug-rating-v150`, `DenRakEiw/microduck-songkran-duck-tug14`, `rumezhak/microduck-tug-cup7-tug14-search-own` y `alexhegit/microduck-tug-rocm`, entre otras.

El procedimiento de ajuste es una búsqueda local sobre acciones: cada bout de rating parte del mejor bout publicado para esa semilla y el autor aplica una búsqueda que modifica únicamente unas pocas acciones cerca del final del episodio; el cambio se conserva solo si, al reproducirlo con el código propio de la Arena, la puntuación mejora. Las primeras 26 acciones de cada bout no se tocan. Los bouts de copa (cup bouts) se juegan con la red de `microduck-tug-cup8-a66-g66-centre`, que es un fine-tuning de alinalabaz sobre `rumezhak/microduck-tug-cup7-tug14-search-own` (a su vez construido sobre `DenRakEiw/microduck-songkran-duck-tug14`) con un pequeño ajuste del autor.

No se documentan datos de entrenamiento (número de tokens, composición del dataset, RLHF/DPO), ni innovaciones técnicas como decodificación especulativa o atención lineal, porque no aplican a este tipo de política.

## Capacidades

- Control de política para la tarea Tug of War en la Microduck Arena (simulación MuJoCo).
- Ejecución reproducible en ONNX Runtime 1.24.4 sobre Linux x86_64 con numpy 2.4.1 y MuJoCo 3.10.0.
- Comportamiento de competición en bouts de rating con semillas 1 a 5, con distancias registradas por episodio.
- Replay verificado: dos procesos independientes en el runner 5 de la Arena producen los mismos cinco resultados y la misma traza.
- No soporta generación de texto, razonamiento, código, matemáticas, visión, tool calling, agentes, capacidades multilingües ni modo de pensamiento: no es un modelo de lenguaje.
- No es un controlador para un robot real; la model card lo restringe explícitamente a simulación.

## Casos de uso

- Evaluación de políticas en la Microduck Arena: la política se carga como entrada ONNX y se ejecuta en el runner de la Arena para medir la distancia alcanzada en cada bout de rating, comparando contra las políticas base publicadas.
- Reproducción de resultados de competición: gracias al SHA-256 de la política y al fichero `x86-replay-receipt.json`, un tercero puede verificar que los cinco resultados y la traza se reproducen bit a bit en dos procesos Linux x86_64 independientes.
- Estudio de merges de políticas: sirve como caso práctico de fusión de veinte políticas base con trazabilidad de créditos, útil para analizar cómo se combinan políticas de distintos autores en un mismo entorno.
- Búsqueda local de acciones en robótica simulada: el método descrito (modificar unas pocas acciones finales y conservar el cambio solo si mejora la puntuación en replay) es replicable como técnica de ajuste fino de bajo coste sobre políticas existentes.
- Benchmarking interno de políticas Tug of War: la media de 169,723747 cm y los valores por semilla (169,71931, 169,23400, 170,02000, 170,32366 y 169,32176 cm) permiten fijar una línea base numérica para comparar nuevas políticas.
- Referencia de licencias y atribución en modelos derivados: el fichero `NOTICE` lista cada fuente con su revisión exacta, y el tratamiento de licencias (Apache-2.0 para alexhegit, sin licencia para el resto) sirve como ejemplo de gestión de atribución en merges.

## Benchmarks y rendimiento

La model card publica resultados de los cinco bouts de rating (distancias en centímetros):

| Bout (semilla) | Distancia (cm) | Origen del bout base | Cambio aportado por la busqueda propia |
|---|---|---|---|
| Seed 1 | 169,71931 | `alinalabaz/tug-rating-v123` (169,71912 cm) | +0,000197 cm |
| Seed 2 | 169,23400 | `jrubiosainz/tug-r806-21fea38e` (169,23400 cm) | sin cambios |
| Seed 3 | 170,02000 | `alinalabaz/tug-rating-v167` (170,02000 cm) | sin cambios |
| Seed 4 | 170,32366 | `alinalabaz/tug-rating-v157` (170,31189 cm) | +0,011766 cm |
| Seed 5 | 169,32176 | `alinalabaz/tug-rating-v150` (169,32176 cm) | sin cambios |
| Media | 169,723747 | — | — |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible, ya que no aplican a este tipo de modelo.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el repositorio ocupa 0.0 GB y la política se ejecuta como grafo ONNX, por lo que el consumo es mínimo.
- GPU recomendadas: no se especifican; el entorno de verificación documentado es CPU Linux x86_64 (dos procesos independientes en el runner 5 de la Arena).
- Cabe en GPU consumer: no disponible como dato explícito, pero por el tamaño del artefacto (0.0 GB) y el uso de ONNX Runtime es razonable esperar que quepa en cualquier GPU consumer; no se confirma en la información proporcionada.
- Opciones de despliegue: ONNX Runtime 1.24.4 con numpy 2.4.1 y MuJoCo 3.10.0, integrado en el runner de la Microduck Arena (Hugging Face Spaces). No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Rendimiento documentado | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| `jrubiosainz/microduck-tug-r1128-e00e50c2` | Política Tug of War (merge) | No disponible | No aplica | Media 169,723747 cm en 5 bouts | No disponible (bases sin licencia salvo Apache-2.0) | Hugging Face, 0 descargas |
| `alinalabaz/microduck-tug-rating-v123` | Política base | No disponible | No aplica | 169,71912 cm en Seed 1 | Sin licencia declarada | Hugging Face |
| `jrubiosainz/microduck-tug-r806-21fea38e` | Política base | No disponible | No aplica | 169,23400 cm en Seed 2 | No disponible | Hugging Face |
| `alinalabaz/microduck-tug-rating-v167` | Política base | No disponible | No aplica | 170,02000 cm en Seed 3 | Sin licencia declarada | Hugging Face |

La comparativa se limita a las políticas base citadas en la model card; no se dispone de datos de parámetros, contexto ni benchmarks estándar para ninguna de ellas.

## Limitaciones y advertencias

- Restricción de uso explícita: "Simulation only. Not a controller for a real robot." No debe emplearse para controlar un robot físico.
- Sesgos conocidos: no disponibles.
- Riesgo de alucinación: no aplica (no es un modelo generativo de lenguaje).
- Limitaciones de contexto o idioma: no aplican.
- Restricciones de licencia: la política propia no declara licencia; los modelos base, salvo el trabajo de alexhegit (Apache-2.0), declaran no tener licencia. La model card indica que no se relicencia el trabajo de terceros y que no se pidió permiso a los autores antes de publicar la entrada; si algún autor objeta, se pide abrir una discusión en el repositorio.
- Caveat para producción: el rendimiento está medido únicamente en cinco bouts de rating con semillas concretas y en el runner de la Arena; no hay garantía de generalización a otras semillas, configuraciones de entorno o versiones de MuJoCo/ONNX Runtime.
- La mejora aportada por la búsqueda propia es muy pequeña en dos de los cinco bouts (+0,000197 cm y +0,011766 cm) y nula en los otros tres, por lo que el valor añadido frente a las políticas base es marginal.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica ausencia de validación por parte de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/jrubiosainz/microduck-tug-r1128-e00e50c2
- Microduck Arena (Space de Pollen Robotics): https://huggingface.co/spaces/pollen-robotics/microduck-arena
- Política base `alinalabaz/microduck-tug-rating-v123`: https://huggingface.co/alinalabaz/microduck-tug-rating-v123
- Política base `jrubiosainz/microduck-tug-r806-21fea38e`: https://huggingface.co/jrubiosainz/microduck-tug-r806-21fea38e
- Política base `alinalabaz/microduck-tug-rating-v167`: https://huggingface.co/alinalabaz/microduck-tug-rating-v167
- Política base `alinalabaz/microduck-tug-rating-v157`: https://huggingface.co/alinalabaz/microduck-tug-rating-v157
- Política base `alinalabaz/microduck-tug-rating-v150`: https://huggingface.co/alinalabaz/microduck-tug-rating-v150
- Política base `DenRakEiw/microduck-songkran-duck-tug14`: https://huggingface.co/DenRakEiw/microduck-songkran-duck-tug14
- Política base `rumezhak/microduck-tug-cup7-tug14-search-own`: https://huggingface.co/rumezhak/microduck-tug-cup7-tug14-search-own
- Política base `alexhegit/microduck-tug-rocm`: https://huggingface.co/alexhegit/microduck-tug-rocm
- Fichero de evidencia citado en la model card: `x86-replay-receipt.json` (en el repositorio del modelo)
- Fichero de créditos citado en la model card: `NOTICE` (en el repositorio del modelo)
