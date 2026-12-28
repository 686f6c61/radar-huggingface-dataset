# jrubiosainz/microduck-tug-r806-21fea38e

## Resumen

`microduck-tug-r806-21fea38e` es una política de control para robótica simulada publicada por el usuario jrubiosainz en Hugging Face, etiquetada con el pipeline `robotics` y la librería `microduck`. No es un modelo de lenguaje: es una política entrenada para la prueba de Tug of War de la Microduck Arena, un entorno de simulación gestionado por Pollen Robotics. El autor advierte explícitamente de que se trata de un modelo solo para simulación y no de un controlador para un robot real.

El modelo es un merge de 19 políticas base publicadas por distintos autores (alinalabaz, DenRakEiw, rumezhak, alexhegit y el propio jrubiosainz) y se distribuye en formato ONNX. La model card documenta cinco bouts de rating con distancias entre 168,94 cm y 169,72 cm, con una media de 169,337561 cm, y describe un proceso de búsqueda que modifica unas pocas acciones al final de cada bout y conserva el cambio solo si la puntuación mejora al reproducirlo con el código de la Arena.

Su relevancia es acotada pero concreta: sirve como entrada reproducible y verificable en un benchmark comunitario de políticas robóticas simuladas, con evidencia de reproducibilidad (hash SHA-256 de la política y dos procesos Linux x86_64 independientes que obtienen los mismos cinco resultados).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (política de control en formato ONNX; no se detalla la topología de red) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (no es un modelo de lenguaje) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | no disponible (el autor declara que las fuentes no especifican licencia y no se relicencia su trabajo; alexhegit aporta Apache-2.0) |
| Formato de pesos | ONNX |
| Libreria | microduck |
| Pipeline | robotics |
| Tamano del repo | 0,0 GB |
| Modelo base | merge de 19 políticas (ver enlaces) |
| Relacion con el modelo base | merge |

## Arquitectura y entrenamiento

La información disponible no describe la arquitectura interna de la red: no se indica número de capas, tipo de red (MLP, transformer, política recurrente) ni dimensión de las observaciones o acciones. Lo que sí se documenta es el procedimiento de construcción: el modelo es un merge de 19 políticas publicadas por distintos autores, y la model card aclara que el resultado es "un remix con trabajo propio".

El método de ajuste descrito es una búsqueda local sobre trayectorias: cada bout de rating parte del mejor bout publicado para esa semilla, se modifican unas pocas acciones cerca del final del episodio, se reproduce el resultado con el código de la Arena y se conserva el cambio únicamente si la puntuación mejora. Las primeras 26 acciones de cada bout no se tocan. El autor indica que el resto de bouts (incluidos todos los de copa) los juega la red de `microduck-tug-cup8-a66-g66-centre`, que es un fine-tuning de alinalabaz sobre `tug-cup7-tug14-search-own` de rumezhak, construido a su vez sobre `songkran-duck-tug14` de DenRakEiw.

## Capacidades

- Control de política para la prueba de Tug of War en la Microduck Arena (simulación).
- Ejecución en formato ONNX, compatible con ONNX Runtime (verificado con ONNX Runtime 1.24.4).
- Reproducibilidad verificada: dos procesos Linux x86_64 independientes en el runner 5 de la Arena (numpy 2.4.1, MuJoCo 3.10.0) obtuvieron los mismos cinco resultados y la misma traza.
- Integración con el ecosistema `microduck` (librería declarada en la model card).
- No dispone de generación de texto, razonamiento, código, matemáticas, visión, tool calling, capacidades de agente ni soporte multilingüe: no es un modelo de lenguaje.

## Casos de uso

- Evaluación de políticas en la Microduck Arena: el modelo se carga como entrada en el espacio `pollen-robotics/microduck-arena` y se ejecuta en los cinco bouts de rating documentados, con resultados esperados entre 168,94 cm y 169,72 cm.
- Reproducción de resultados de benchmark: el hash SHA-256 de la política (`21fea38e...`) y el fichero `x86-replay-receipt.json` permiten a un tercero comprobar que obtiene las mismas cinco distancias en el mismo entorno (numpy 2.4.1, MuJoCo 3.10.0, ONNX Runtime 1.24.4).
- Punto de partida para búsqueda local de políticas: el método descrito (modificar unas pocas acciones al final del bout y conservar solo si mejora) se puede replicar sobre este modelo como línea base para generar nuevas entradas en la Arena.
- Estudio de merges de políticas: al ser un merge de 19 políticas de cinco autores distintos, sirve como caso de estudio de cómo se combinan políticas entrenadas de forma independiente en un mismo entorno simulado.
- Comparación entre autores en la Arena: las distancias por semilla permiten contrastar el rendimiento de esta entrada frente a las políticas de alinalabaz, DenRakEiw, rumezhak y alexhegit que aparecen como base.
- Verificación de pipelines ONNX en robótica simulada: el modelo permite probar cadenas de inferencia ONNX Runtime + MuJoCo en Linux x86_64 con versiones concretas de dependencias.

## Benchmarks y rendimiento

Resultados de rating documentados en la model card (distancia en cm por semilla):

| Bout | Distancia (cm) | Origen del bout | Aportación de la búsqueda |
|---|---|---|---|
| Seed 1 | 169,71921 | `jrubiosainz/microduck-tug-r790-5947e9f7` (169,71921 cm) | sin cambios |
| Seed 2 | 169,23400 | `alinalabaz/microduck-tug-rating-v66` (169,13251 cm) | +0,101489 cm |
| Seed 3 | 168,93792 | `jrubiosainz/microduck-tug-r613-89c70ab5` (168,93792 cm) | sin cambios |
| Seed 4 | 169,47539 | `alinalabaz/microduck-tug-rating-v126` (169,47539 cm) | sin cambios |
| Seed 5 | 169,32129 | `alinalabaz/microduck-tug-rating-v126` (169,32129 cm) | sin cambios |
| Media | 169,337561 | — | — |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la información disponible, ya que el modelo no es un modelo de lenguaje.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El tamaño del repositorio es de 0,0 GB y la política se distribuye en ONNX, lo que sugiere un modelo muy pequeño, pero no se publican cifras de memoria.
- GPU recomendadas: no disponible. La evidencia de reproducción se obtuvo en CPU (Linux x86_64, runner 5 de la Arena) con numpy 2.4.1, MuJoCo 3.10.0 y ONNX Runtime 1.24.4.
- Compatibilidad con GPU de consumo: no confirmada en la información disponible; el autor menciona políticas base con sufijo `rocm`, lo que indica que existen variantes ejecutadas sobre ROCm, pero no se detalla el hardware.
- Opciones de despliegue: ONNX Runtime (versión verificada 1.24.4) dentro del entorno de la Microduck Arena con MuJoCo 3.10.0. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros | Contexto | Rendimiento documentado | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| `jrubiosainz/microduck-tug-r806-21fea38e` | Política ONNX para Tug of War (merge) | no disponible | no aplica | Media 169,337561 cm en 5 bouts | no disponible | Hugging Face (0 descargas, 0 likes) |
| `alinalabaz/microduck-tug-rating-v66` | Política para Tug of War | no disponible | no aplica | 169,13251 cm en el bout usado como base | no disponible | Hugging Face |
| `jrubiosainz/microduck-tug-r790-5947e9f7` | Política para Tug of War | no disponible | no aplica | 169,71921 cm en el bout usado como base | no disponible | Hugging Face |
| `alinalabaz/microduck-tug-rating-v126` | Política para Tug of War | no disponible | no aplica | 169,47539 cm y 169,32129 cm en los bouts usados como base | no disponible | Hugging Face |

La comparación se limita a las políticas citadas como base en la model card; no hay datos de parámetros, contexto ni licencia para ninguna de ellas.

## Limitaciones y advertencias

- Solo simulación: el autor indica explícitamente que no es un controlador para un robot real.
- Licencias: las fuentes declaran que no tienen licencia y el autor no relicencia su trabajo; solo el trabajo de alexhegit es Apache-2.0 y su texto de licencia se incluye. El autor no pidió permiso a los demás autores antes de publicar la entrada y pide que se abra una discusión en el repositorio si algún autor se opone. Esto supone un riesgo para uso comercial o redistribución.
- Reproducibilidad dependiente del entorno: los resultados se verificaron con versiones concretas (numpy 2.4.1, MuJoCo 3.10.0, ONNX Runtime 1.24.4) en Linux x86_64; otras versiones o plataformas pueden dar resultados distintos.
- Mejora marginal: la búsqueda propia solo aporta +0,101489 cm en una de las cinco semillas; en las otras cuatro el resultado es idéntico al bout de partida.
- Alcance muy reducido: el modelo solo cubre la tarea Tug of War de la Microduck Arena; no tiene capacidades de lenguaje, visión ni razonamiento.
- Sin datos de arquitectura ni de parámetros: no se puede estimar su coste computacional ni su comportamiento fuera de la Arena a partir de la información publicada.
- Sin descargas ni likes en el momento de la consulta, lo que indica que no hay validación independiente por parte de la comunidad más allá de la evidencia del propio autor.

## Enlaces

- Hugging Face: https://huggingface.co/jrubiosainz/microduck-tug-r806-21fea38e
- Microduck Arena (Space de Pollen Robotics): https://huggingface.co/spaces/pollen-robotics/microduck-arena
- Políticas base citadas:
  - https://huggingface.co/jrubiosainz/microduck-tug-cup8-a66-g66-centre
  - https://huggingface.co/jrubiosainz/microduck-tug-r790-5947e9f7
  - https://huggingface.co/jrubiosainz/microduck-tug-r613-89c70ab5
  - https://huggingface.co/jrubiosainz/microduck-tug-cup7-rocm-2c9884b2
  - https://huggingface.co/jrubiosainz/microduck-tug-cup7-rocm-acf0caaa
  - https://huggingface.co/alinalabaz/microduck-tug-rating-v66
  - https://huggingface.co/alinalabaz/microduck-tug-rating-v126
  - https://huggingface.co/alinalabaz/microduck-tug-rating-v22
  - https://huggingface.co/alinalabaz/microduck-tug-rating-v21
  - https://huggingface.co/alinalabaz/microduck-tug-rating-v20
  - https://huggingface.co/alinalabaz/microduck-tug-rating-v19
  - https://huggingface.co/alinalabaz/microduck-tug-rating-v7
  - https://huggingface.co/alinalabaz/microduck-tug-cup8
  - https://huggingface.co/DenRakEiw/microduck-git-pull-force-v17-169005
  - https://huggingface.co/DenRakEiw/microduck-git-pull-force-v16-169004
  - https://huggingface.co/DenRakEiw/microduck-git-pull-force-rating-v2-169002
  - https://huggingface.co/DenRakEiw/microduck-songkran-duck-tug14
  - https://huggingface.co/rumezhak/microduck-tug-cup7-tug14-search-own
  - https://huggingface.co/alexhegit/microduck-tug-rocm
