# jrubiosainz/microduck-tug-r121-e6a4763f

## Resumen

`jrubiosainz/microduck-tug-r121-e6a4763f` es una política neuronal para la competición Tug of War de Microduck Arena, un entorno de simulación de robótica publicado en Hugging Face Spaces por Pollen Robotics. El modelo ha sido desarrollado por el usuario `jrubiosainz` como un "remix" de fusiones (merge) de políticas previas de varios autores (`DenRakEiw`, `alinalabaz`, `rumezhak`, `alexhegit` y `GinDuck`), y está etiquetado con los pipelines `robotics`, `microduck-policy`, `microduck-arena` y `onnx`.

La política se distribuye en formato ONNX y su propósito es generar secuencias de acciones para un robot simulado tipo Microduck en la prueba de "tirar de la cuerda" contra otra política. No es un modelo de lenguaje ni un controlador para un robot real: la propia model card advierte explícitamente que es solo para simulación y que su uso está restringido a la Arena.

Su relevancia radica en que documenta de forma transparente el proceso de optimización: parte de las cinco mejores puntuaciones publicadas para cada semilla y aplica una búsqueda local sobre las últimas acciones de cada episodio, obteniendo una media de 169,007254 cm en la prueba de rating. El repositorio pesa 0,0 GB, lo que indica que los pesos son de muy pequeño tamaño.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Política neuronal para control robótico simulado (arquitectura exacta no disponible) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no aplica (política de control, no modelo de lenguaje) |
| Tipos de cuantizacion | no disponible (pesos en ONNX) |
| Idiomas soportados | no aplica |
| Licencia | no disponible (el autor indica que las fuentes no declaran licencia y que el trabajo de alexhegit es Apache-2.0) |
| Formato de pesos | ONNX |

## Arquitectura y entrenamiento

La información disponible no describe la arquitectura interna de la red (número de capas, tipo de capas, función de activación, tamaño de la entrada/salida). Se sabe que la política se ejecuta mediante ONNX Runtime 1.24.4 sobre MuJoCo 3.10.0 y numpy 2.4.1, y que produce una secuencia de acciones en un entorno simulado. El modelo es el resultado de una fusión (`base_model_relation: merge`) de veinte políticas base, incluyendo `microduck-tug-cup8-a66-g66-centre`, `microduck-tug-rating-v45`, `microduck-tug-rating-v23`, `git-pull-force-v17za-169007`, entre otras.

El entrenamiento combina el trabajo previo de varios autores con una búsqueda local propia del autor. Cada episodio de rating parte de la mejor política publicada para esa semilla y aplica una búsqueda que modifica un número reducido de valores de acción cerca del final del episodio (las primeras 26 acciones permanecen intactas), validando cada cambio en el código de la Arena y conservándolo solo si mejora la puntuación. No se documenta el uso de RLHF, DPO ni datos de entrenamiento en el sentido habitual de modelos de lenguaje.

## Capacidades

- Generación de acciones de control para el robot simulado Microduck en la prueba de Tug of War.
- Ejecución determinista en CPU x86_64 con ONNX Runtime y MuJoCo (verificado en dos procesos separados con resultados idénticos).
- Comportamiento especializado por semilla: la política se evalúa en cinco semillas de rating con puntuaciones entre 168,55799 cm y 169,46888 cm.
- Reutilización de políticas base para los episodios de copa (cup bouts) mediante la red de `microduck-tug-cup8-a66-g66-centre`.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües, por no ser un modelo de lenguaje.
- No soporta visión, audio ni modo de razonamiento.

## Casos de uso

- Evaluación en Microduck Arena: la política está pensada para participar en la competición Tug of War del Space oficial de Pollen Robotics, donde se mide la distancia conseguida en centímetros.
- Reproducción de resultados: el repositorio incluye `x86-replay-receipt.json` y el SHA-256 de la política (`e6a4763f...`), lo que permite verificar de forma determinista las cinco puntuaciones en un entorno Linux x86_64.
- Investigación sobre búsqueda local en políticas: el método de ajustar un pequeño número de acciones al final del episodio y aceptar solo mejoras es un caso de estudio reproducible para técnicas de optimización sobre políticas ya entrenadas.
- Benchmarking de merge de políticas: las veinte políticas base listadas permiten estudiar cómo la fusión de pesos afecta al rendimiento en un entorno de control concreto.
- Enseñanza de robótica simulada: el modelo sirve como ejemplo didáctico de despliegue de políticas ONNX en MuJoCo sin necesidad de GPU.
- Desarrollo de entornos de competición: el repositorio documenta el formato de "bout", semillas y métricas que pueden reutilizarse para diseñar nuevos entornos de evaluación robótica.

## Benchmarks y rendimiento

El único rendimiento publicado es el de la prueba de rating en Microduck Arena (distancia en cm):

| Semilla | Distancia (cm) | Origen |
|---|---|---|
| Seed 1 | 169,05878 | `DenRakEiw/git-pull-force-v17za-169007` (sin cambios) |
| Seed 2 | 169,12681 | `DenRakEiw/git-pull-force-v17v-169007` (12 acciones ajustadas) |
| Seed 3 | 168,82380 | `alinalabaz/tug-rating-v23` (mejora de 0,000489 cm) |
| Seed 4 | 169,46888 | `DenRakEiw/git-pull-force-v17i-169006` (mejora de 0,000620 cm) |
| Seed 5 | 168,55799 | `alinalabaz/tug-rating-v45` (12 acciones ajustadas) |
| **Media** | **169,007254** | — |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible, ya que no corresponde a un modelo de lenguaje.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el modelo es de tamaño muy reducido (repositorio de 0,0 GB) y se ejecuta en CPU.
- GPU recomendadas: no se requiere GPU; la verificación publicada se hizo en Linux x86_64 con numpy 2.4.1, MuJoCo 3.10.0 y ONNX Runtime 1.24.4.
- Cabe en cualquier GPU de consumidor y en CPU convencional gracias al formato ONNX y al reducido tamaño.
- Opciones de despliegue: ONNX Runtime (versión 1.24.4 documentada) sobre MuJoCo 3.10.0; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI porque no aplican.
- Latencia y throughput: no disponibles; las pruebas se realizaron como replay determinista en dos procesos separados.

## Comparativa con modelos similares

| Modelo | Política | Media rating (cm) | Licencia | Disponibilidad |
|---|---|---|---|---|
| `jrubiosainz/microduck-tug-r121-e6a4763f` | merge + búsqueda local | 169,007254 | no disponible | Hugging Face (0 descargas, 0 likes) |
| `DenRakEiw/microduck-git-pull-force-v17za-169007` | base para Seed 1 | 169,05878 | no disponible | Hugging Face |
| `alinalabaz/microduck-tug-rating-v45` | base para Seed 5 | 168,55799 | no disponible | Hugging Face |
| `jrubiosainz/microduck-tug-cup8-a66-g66-centre` | fine-tuning de `tug-cup7-tug14-search-own` | no disponible | no disponible | Hugging Face |

## Limitaciones y advertencias

- Solo para simulación: la model card indica explícitamente que no es un controlador para un robot real.
- Uso restringido a Microduck Arena; fuera de ese entorno las métricas no son extrapolables.
- Licencia no declarada: el autor advierte que las fuentes no declaran licencia, que el trabajo de alexhegit es Apache-2.0 y que no se ha relicenciado el trabajo de terceros; los autores no fueron consultados antes de publicar. Cualquier uso comercial presenta incertidumbre legal.
- El rendimiento se mide únicamente en cinco semillas de rating; no hay evidencia publicada sobre otras semillas ni sobre episodios de copa más allá de lo indicado.
- Riesgo de sobreajuste a las semillas evaluadas: la búsqueda local ajusta acciones al final de cada episodio específico, lo que puede no generalizar.
- El modelo base de las competiciones de copa es `microduck-tug-cup8-a66-g66-centre`; el rendimiento en ese modo no se cuantifica en esta ficha.
- No apto para tareas de lenguaje, visión ni razonamiento general.

## Enlaces

- Hugging Face: https://huggingface.co/jrubiosainz/microduck-tug-r121-e6a4763f
- Microduck Arena (Space): https://huggingface.co/spaces/pollen-robotics/microduck-arena
- Políticas base citadas: `DenRakEiw/microduck-git-pull-force-v17za-169007`, `DenRakEiw/microduck-git-pull-force-v17v-169007`, `DenRakEiw/microduck-git-pull-force-v16-169004`, `DenRakEiw/microduck-git-pull-force-v17i-169006`, `DenRakEiw/microduck-git-pull-force-v17-169005`, `DenRakEiw/microduck-git-pull-force-rating-v2-169002`, `alinalabaz/microduck-tug-rating-v7`, `alinalabaz/microduck-tug-rating-v19`, `alinalabaz/microduck-tug-rating-v20`, `alinalabaz/microduck-tug-rating-v21`, `alinalabaz/microduck-tug-rating-v22`, `alinalabaz/microduck-tug-rating-v23`, `alinalabaz/microduck-tug-rating-v45`, `alinalabaz/microduck-tug-cup8`, `rumezhak/microduck-tug-cup7-tug14-search-own`, `DenRakEiw/microduck-songkran-duck-tug14`, `jrubiosainz/microduck-tug-cup7-rocm-2c9884b2`, `jrubiosainz/microduck-tug-cup7-rocm-acf0caaa`, `jrubiosainz/microduck-tug-cup8-a66-g66-centre`, `alexhegit/microduck-tug-rocm`
- SHA-256 de la política: `e6a4763f28f0eb96cb00362376c42575251c7a0b18568fcffc78a8c91d0b82be`
- Fichero de evidencia citado: `x86-replay-receipt.json` (en el repositorio)
