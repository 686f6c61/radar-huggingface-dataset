# jrubiosainz/microduck-tug-r691-43825a1c

## Resumen

`jrubiosainz/microduck-tug-r691-43825a1c` es una policy neuronal para la competición Tug of War de Microduck Arena, un entorno de simulación robótica publicada en el Space `pollen-robotics/microduck-arena`. El repositorio lo publica el usuario jrubiosainz con librería propia (`microduck`), pipeline `robotics` y pesos en formato ONNX. No es un modelo de lenguaje: es un controlador de política para un agente simulado que tira de una cuerda, evaluado en centímetros de desplazamiento.

La policy es un *remix* construido mediante merge de 19 modelos base de la comunidad (alinalabaz, DenRakEiw, rumezhak, alexhegit y el propio jrubiosainz). En cada uno de los cinco *rating bouts* (semillas 1 a 5), el autor parte del mejor bout publicado para esa semilla y aplica una búsqueda propia que modifica un pequeño número de acciones cerca del final de la ronda, conservando el cambio solo si mejora la puntuación al reproducirlo con el código oficial de la Arena. Las primeras 26 acciones de cada bout no se tocan.

El resultado declarado es una media de 169,195572 cm en los cinco bouts de rating, con mejoras marginales en la mayoría de semillas (la mayor, +0,527585 cm en la semilla 1) y prácticamente nulas en otras (semilla 3, +0,000179 cm). Es relevante como muestra del ecosistema de *policies* comunitarias para benchmarks de robótica simulada, pero su uso está estrictamente limitado a la simulación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal de política (policy) para control robótico simulado; arquitectura interna no disponible |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible (no es un modelo de lenguaje; actúa sobre observaciones del entorno de la Arena) |
| Tipos de cuantizacion | no disponible; los pesos se distribuyen en ONNX |
| Idiomas soportados | no disponibles (modelo de control, no de lenguaje) |
| Licencia | no disponible en este repositorio; los modelos base mayoritariamente no declaran licencia (alexhegit es Apache-2.0) |
| Formato de pesos | ONNX (runtime verificado: ONNX Runtime 1.24.4) |

## Arquitectura y entrenamiento

No se detalla la arquitectura interna de la red (capas, dimensiones, tipo de entrada/salida). Lo que sí se documenta es el proceso de construcción: el modelo es un merge (`base_model_relation: merge`) de 19 policies previamente publicadas, entre ellas `jrubiosainz/microduck-tug-cup8-a66-g66-centre`, `alinalabaz/microduck-tug-rating-v7/v19/v20/v21/v22/v66/v88/v94`, `alinalabaz/microduck-tug-cup8`, `DenRakEiw/microduck-git-pull-force-v16/v17/v17zm/v2-rating`, `DenRakEiw/microduck-songkran-duck-tug14`, `rumezhak/microduck-tug-cup7-tug14-search-own`, `jrubiosainz/microduck-tug-cup7-rocm-2c9884b2/acf0caaa` y `alexhegit/microduck-tug-rocm`.

Sobre esa base se aplica una búsqueda iterativa que solo altera acciones en la parte final de cada bout y valida cada cambio con el código de la Arena: se reproduce el bout y se acepta la modificación si la puntuación en centímetros aumenta. El resto de bouts (los de copa) los juega la red de `microduck-tug-cup8-a66-g66-centre`, que a su vez deriva de un fine-tuning de alinalabaz sobre `rumezhak/microduck-tug-cup7-tug14-search-own`, construido sobre `DenRakEiw/microduck-songkran-duck-tug14`. No se reportan datos de entrenamiento en cuanto a número de episodios, tokens o técnicas de RL; el autor describe explícitamente que la búsqueda evalúa directamente contra el simulador.

## Capacidades

- Control de una política en el entorno simulado Tug of War de Microduck Arena (tirar de una cuerda para maximizar el desplazamiento en centímetros).
- Ejecución sobre ONNX Runtime, replicable en CPU (entorno Linux x86_64 con numpy 2.4.1, MuJoCo 3.10.0 y ONNX Runtime 1.24.4).
- Reproducibilidad verificada en dos procesos independientes con resultados idénticos y la misma traza (fichero `x86-replay-receipt.json`).
- Integración en el Space de la Arena para enfrentar la policy a otras submissions.
- No soporta tool calling, function calling, agentes, vision, audio ni generación de lenguaje: es un controlador de acción, no un LLM.

## Casos de uso

- Competición en Microduck Arena Tug of War: la policy puede enviarse directamente al Space `pollen-robotics/microduck-arena` como candidata en bouts de rating y copa, usando los pesos ONNX tal cual se distribuyen.
- Investigación sobre búsqueda en políticas neuronales: sirve como punto de partida para estudiar cómo pequeñas mutaciones al final del episodio (aquí las primeras 26 acciones se mantienen intactas) impactan en la puntuación de un simulador físico.
- Reproducción de experimentos de merge de modelos pequeños: el autor ofrece un ejemplo real de merge de 19 policies con trazabilidad de revisiones en `NOTICE` y SHA-256 del artefacto.
- Evaluación de robustez de políticas: los cinco seeds (1 a 5) con las métricas por seed permiten comparar la varianza de la policy frente a otras submissions de la misma competición.
- Verificación de integridad de artefactos de ML: el par SHA-256 (`43825a1c...`) y el recibo de replay sirven como caso de estudio para pipelines de reproducción determinista.
- Benchmarking reproductivo en CPU: al ser ONNX de tamaño reducido (repo de 0 GB), puede ejecutarse en CPU x86_64 sin GPU, lo que lo hace útil como prueba de humo de MuJoCo + ONNX Runtime.

## Benchmarks y rendimiento

Resultados publicados en la model card (desplazamiento en centímetros por seed en los rating bouts):

| Seed | Bout base (cm) | Bout de este repo (cm) | Mejora (cm) | Origen del bout base |
|---|---|---|---|---|
| 1 | 169,19082 | 169,71841 | +0,527585 | alinalabaz `tug-rating-v88` |
| 2 | 169,13251 | 169,23262 | +0,100112 | alinalabaz `tug-rating-v66` |
| 3 | 168,93774 | 168,93792 | +0,000179 | alinalabaz `tug-rating-v88` |
| 4 | 169,46935 | 169,47361 | +0,004262 | DenRakEiw `git-pull-force-v17zm-169009` |
| 5 | 168,55829 | 168,61530 | +0,057012 | alinalabaz `tug-rating-v94` |
| **Media** | — | **169,195572** | — | — |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la información disponible; no aplican a un modelo de control robótico.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El repositorio ocupa 0,0 GB, lo que sugiere pesos muy pequeños, pero el dato exacto de memoria no se especifica.
- GPU recomendadas: no disponible. La validación se hizo en CPU Linux x86_64 (dos procesos independientes en el runner 5 de la Arena).
- Compatibilidad con GPU de consumo: no disponible como dato explícito; por el tamaño del repositorio y el uso de ONNX Runtime debería ser viable en CPU y en cualquier GPU con soporte ONNX Runtime.
- Opciones de despliegue: ONNX Runtime 1.24.4 (versión usada en la verificación); MuJoCo 3.10.0 como simulador; numpy 2.4.1. No se documenta compatibilidad con vLLM, llama.cpp, Ollama o TGI (no aplican a este tipo de modelo).
- Latencia y throughput: no disponible; la reproducción se realizó con dos procesos separados que produjeron los mismos resultados, pero sin métricas de tiempo.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Rendimiento publicado | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| `jrubiosainz/microduck-tug-r691-43825a1c` | Policy ONNX (Microduck Tug) | no disponible | n/a | Media 169,195572 cm (5 seeds) | no disponible | Hugging Face |
| `jrubiosainz/microduck-tug-cup8-a66-g66-centre` | Policy ONNX (Microduck Tug) | no disponible | n/a | no disponible en esta ficha | no disponible | Hugging Face |
| `alinalabaz/microduck-tug-rating-v88` | Policy ONNX (Microduck Tug) | no disponible | n/a | Bout base de seeds 1 y 3 (169,19082 y 168,93774 cm) | no disponible | Hugging Face |
| `DenRakEiw/microduck-git-pull-force-v17zm-169009` | Policy ONNX (Microduck Tug) | no disponible | n/a | Bout base seed 4 (169,46935 cm) | no disponible | Hugging Face |

No hay comparativas con modelos de otra familia en la información disponible; todas las alternativas pertenecen al mismo ecosistema Microduck Arena.

## Limitaciones y advertencias

- Solo simulación: el autor indica explícitamente que no es un controlador para un robot real.
- Licencia: este repositorio no declara licencia, y la mayoría de los modelos base tampoco. Solo alexhegit declara Apache-2.0. El propio autor advierte de que no se relicencia el trabajo de otros y de que no pidió permiso a los autores antes de publicar; si algún autor objeta, pide abrir una discusión en el repositorio.
- Trazabilidad parcial: las mejoras son marginales (entre +0,000179 cm y +0,527585 cm), y el autor declara no haber alterado las primeras 26 acciones de cada bout; la mayor ganancia proviene de una búsqueda localizada.
- Alcance de la evaluación: solo se publican métricas de cinco seeds en rating bouts; no hay evaluación en cup bouts propia de este modelo (esos los juega la red de `cup8-a66-g66-centre`).
- Riesgo de alucinación: no aplica como modelo de lenguaje, pero el rendimiento está acoplado a la versión del simulador (MuJoCo 3.10.0) y del runtime (ONNX Runtime 1.24.4); cambios de versión podrían alterar los resultados.
- No se documentan sesgos, cobertura multilingüe ni longitudinal de contexto por no tratarse de un modelo de lenguaje.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/jrubiosainz/microduck-tug-r691-43825a1c
- Space de Microduck Arena: https://huggingface.co/spaces/pollen-robotics/microduck-arena
- Modelo base principal (cup8): https://huggingface.co/jrubiosainz/microduck-tug-cup8-a66-g66-centre
- Base de rating: https://huggingface.co/alinalabaz/microduck-tug-rating-v88
- Otro modelo base relevante: https://huggingface.co/DenRakEiw/microduck-git-pull-force-v17zm-169009
- Base de la policy de copa: https://huggingface.co/rumezhak/microduck-tug-cup7-tug14-search-own
- Modelo con licencia Apache-2.0 entre las bases: https://huggingface.co/alexhegit/microduck-tug-rocm
