# jrubiosainz/microduck-tug-r1114-8a556feb

## Resumen

`microduck-tug-r1114-8a556feb` es una política neuronal para la competición Tug of War de Microduck Arena, un entorno de simulación de robótica publicado por Pollen Robotics. Lo desarrolla el usuario de Hugging Face `jrubiosainz` como un "search remix": una mezcla de políticas previas de otros autores (alinalabaz, DenRakEiw, rumezhak, alexhegit) sobre las que se ha aplicado una búsqueda local que modifica unas pocas acciones al final de cada combate.

El modelo no es un modelo de lenguaje ni un controlador para un robot real: es un artefacto de inferencia en formato ONNX que genera acciones de control dentro del simulador MuJoCo de la Arena. Su relevancia es acotada al ecosistema Microduck Arena, donde compite en la categoría Tug of War con una puntuación media de 169,723432 cm en los cinco combates de rating evaluados.

El repositorio tiene un tamaño de 0,0 GB, no declara licencia ni idiomas, y su model card incide en que se trata únicamente de una entrada de simulación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | política neuronal para control robótico (detalles de capas no disponibles) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (política de control, no modelo de lenguaje) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | no disponible (el autor declara que las fuentes no tienen licencia; alexhegit es Apache-2.0) |
| Formato de pesos | ONNX (según tags del repositorio) |
| Librería | microduck |
| Pipeline | robotics |
| SHA-256 de la política | `8a556feb559a9d4c8903aa516e2558a894b2a7594c544ef95d91ee85fae8113b` |
| Modelo base (merge) | 20 políticas de Microduck Tug (ver enlaces) |

## Arquitectura y entrenamiento

No se dispone de detalles de arquitectura interna (número de capas, dimensión de embeddings, tipo de red) en la información proporcionada. El modelo se distribuye como política ONNX y se ejecuta con ONNX Runtime 1.24.4 sobre MuJoCo 3.10.0 y numpy 2.4.1, según la evidencia de replay incluida en la model card.

El entrenamiento es un proceso de mezcla y búsqueda sobre políticas ya publicadas. Cada combate de rating parte del mejor combate publicado para esa semilla y se le aplica una búsqueda local que modifica unas pocas acciones cerca del final del combate; la modificación se conserva si la puntuación mejora al reproducirla con el código de la Arena. Las primeras 26 acciones de cada combate no se tocan. Los combates de copa (cup) se juegan con la red de `microduck-tug-cup8-a66-g66-centre`, un fine-tuning de alinalabaz sobre `tug-cup7-tug14-search-own` de rumezhak, construido a su vez sobre `songkran-duck-tug14` de DenRakEiw.

## Capacidades

- Generación de acciones de control para el entorno Tug of War de Microduck Arena en simulación.
- Ejecución determinista verificada: dos procesos Linux x86_64 independientes en el runner 5 de la Arena produjeron los mismos cinco resultados y la misma traza.
- Reproducibilidad mediante replay con el código oficial de la Arena (`x86-replay-receipt.json`).
- No es un modelo de lenguaje: no genera texto, no razona, no hace tool calling ni soporta agentes.
- No tiene capacidades multilingües, de visión ni de audio.
- No está destinado a controlar un robot físico.

## Casos de uso

- Competición en Microduck Arena (Tug of War): la política se sube como entrada al espacio de la Arena y compite en la categoría Tug of War con una puntuación media de 169,723432 cm en los cinco combates de rating.
- Investigación en búsqueda local sobre políticas: el método de modificar unas pocas acciones al final del combate y conservar el cambio si mejora la puntuación sirve como referencia para experimentos de optimización post-entrenamiento en entornos de simulación.
- Reproducción de resultados: el SHA-256 de la política y el recibo de replay permiten verificar de forma independiente que los cinco combates se reproducen con el mismo resultado en el runner de la Arena.
- Estudio de mezcla de políticas (model merging): el repositorio documenta la cadena de fusión de 20 políticas base, útil para analizar cómo se combinan políticas de distintos autores en un mismo entorno.
- Benchmarking de políticas de control en robótica simulada: los resultados por semilla (169,71931; 169,23400; 170,02000; 170,32208; 169,32176 cm) permiten comparar variantes dentro del mismo entorno y con las mismas condiciones de ejecución.
- Docencia y divulgación sobre evaluación reproducible en simulación: el par model card + recibo de replay es un ejemplo concreto de trazabilidad de resultados en un espacio de competición abierto.

## Benchmarks y rendimiento

Resultados de los cinco combates de rating publicados en la model card:

| Combate | Resultado (cm) | Origen del mejor combate previo | Aportación de la búsqueda |
|---|---|---|---|
| Seed 1 | 169,71931 | alinalabaz `tug-rating-v123` (169,71912 cm) | +0,000197 cm |
| Seed 2 | 169,23400 | jrubiosainz `tug-r806-21fea38e` (169,23400 cm) | sin cambios |
| Seed 3 | 170,02000 | alinalabaz `tug-rating-v167` (170,02000 cm) | sin cambios |
| Seed 4 | 170,32208 | alinalabaz `tug-rating-v157` (170,31189 cm) | +0,010192 cm |
| Seed 5 | 169,32176 | alinalabaz `tug-rating-v150` (169,32176 cm) | sin cambios |
| Media | 169,723432 | — | — |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la información disponible; no aplican a este tipo de política.

## Requisitos de hardware

- VRAM estimada: no disponible. El repositorio ocupa 0,0 GB y la política se ejecuta como ONNX, por lo que la huella de memoria es pequeña, pero no se publica una cifra concreta.
- GPU recomendadas: no disponible. La evidencia de replay se obtuvo en Linux x86_64 con ONNX Runtime 1.24.4, numpy 2.4.1 y MuJoCo 3.10.0, sin especificar GPU.
- Cabe en GPU de consumo: previsiblemente sí, dado el tamaño del artefacto, pero no se confirma en la información disponible.
- Opciones de despliegue: ONNX Runtime 1.24.4 dentro del runner de Microduck Arena; no se documentan vLLM, llama.cpp, Ollama ni TGI (no aplican a una política de control).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Resultado en Tug of War | Licencia | Disponibilidad |
|---|---|---|---|---|
| `jrubiosainz/microduck-tug-r1114-8a556feb` | Política ONNX (merge + búsqueda) | Media 169,723432 cm en 5 combates | no disponible | Hugging Face, 0 descargas, 0 likes |
| `alinalabaz/microduck-tug-rating-v167` | Política ONNX | 170,02000 cm (seed 3) | no disponible | Hugging Face |
| `alinalabaz/microduck-tug-rating-v157` | Política ONNX | 170,31189 cm (seed 4) | no disponible | Hugging Face |
| `jrubiosainz/microduck-tug-r806-21fea38e` | Política ONNX | 169,23400 cm (seed 2) | no disponible | Hugging Face |

La comparación se limita a los resultados por semilla que el propio autor cita como origen; no hay datos de parámetros, contexto ni rendimiento fuera de la Arena para estos modelos.

## Limitaciones y advertencias

- Solo simulación: la model card indica explícitamente que no es un controlador para un robot real.
- Licencias: las fuentes de las que deriva el modelo no declaran licencia salvo alexhegit (Apache-2.0). El autor no relicencia el trabajo de terceros y no pidió permiso previo a los autores; si algún autor objeta, pide abrir una discusión en el repositorio. Esto supone un riesgo legal para uso comercial o redistribución.
- Repositorio sin licencia declarada propia, sin idiomas declarados y con 0 descargas y 0 likes.
- La aportación de la búsqueda es marginal en dos de los cinco combates (+0,000197 cm y +0,010192 cm) y nula en los otros tres; la mejora sobre las políticas base es muy pequeña.
- El rendimiento solo está caracterizado en el entorno Tug of War de Microduck Arena; no hay evidencia de generalización a otras tareas ni a condiciones distintas de las del runner 5.
- Riesgo de alucinación: no aplica (no es un modelo generativo de texto).
- No se documentan sesgos, límites de contexto ni restricciones de idioma porque no son aplicables a este tipo de política.

## Enlaces

- Hugging Face: https://huggingface.co/jrubiosainz/microduck-tug-r1114-8a556feb
- Microduck Arena (Space): https://huggingface.co/spaces/pollen-robotics/microduck-arena
- Modelos base citados:
  - https://huggingface.co/jrubiosainz/microduck-tug-cup8-a66-g66-centre
  - https://huggingface.co/alinalabaz/microduck-tug-rating-v123
  - https://huggingface.co/jrubiosainz/microduck-tug-r806-21fea38e
  - https://huggingface.co/alinalabaz/microduck-tug-rating-v167
  - https://huggingface.co/alinalabaz/microduck-tug-rating-v157
  - https://huggingface.co/alinalabaz/microduck-tug-rating-v150
  - https://huggingface.co/alinalabaz/microduck-tug-rating-v22
  - https://huggingface.co/alinalabaz/microduck-tug-rating-v21
  - https://huggingface.co/alinalabaz/microduck-tug-rating-v20
  - https://huggingface.co/DenRakEiw/microduck-git-pull-force-v17-169005
  - https://huggingface.co/DenRakEiw/microduck-git-pull-force-v16-169004
  - https://huggingface.co/alinalabaz/microduck-tug-cup8
  - https://huggingface.co/DenRakEiw/microduck-git-pull-force-rating-v2-169002
  - https://huggingface.co/jrubiosainz/microduck-tug-cup7-rocm-2c9884b2
  - https://huggingface.co/alinalabaz/microduck-tug-rating-v19
  - https://huggingface.co/alinalabaz/microduck-tug-rating-v7
  - https://huggingface.co/rumezhak/microduck-tug-cup7-tug14-search-own
  - https://huggingface.co/DenRakEiw/microduck-songkran-duck-tug14
  - https://huggingface.co/jrubiosainz/microduck-tug-cup7-rocm-acf0caaa
  - https://huggingface.co/alexhegit/microduck-tug-rocm
