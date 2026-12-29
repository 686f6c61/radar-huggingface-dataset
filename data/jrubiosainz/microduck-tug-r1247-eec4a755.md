# jrubiosainz/microduck-tug-r1247-eec4a755

## Resumen

`jrubiosainz/microduck-tug-r1247-eec4a755` es una política de control para el entorno de simulación Tug of War de Microduck, publicado dentro de la Microduck Arena gestionada por Pollen Robotics en Hugging Face. No es un modelo de lenguaje ni un controlador para un robot físico: se trata de un modelo de robótica en el sentido estricto de una política que mapea observaciones del simulador a acciones discretas, exportado en formato ONNX y asociado a la librería `microduck`.

El modelo es un remix (fusión y búsqueda de acciones) construido explícitamente sobre el trabajo de otros autores: 20 modelos base citados en los metadatos, entre ellos políticas de alinalabaz, DenRakEiw, rumezhak, alexhegit y el propio jrubiosainz. Para las rondas de rating de la arena, la política parte de las mejores rondas publicadas para cada semilla y aplica una búsqueda propia que modifica unas pocas acciones al final de cada ronda; el resto de rondas (incluidas las de copa) las juega la red del modelo base `microduck-tug-cup8-a66-g66-centre`.

Su relevancia es acotada pero específica: sirve como entrada reproducible y auditable en una arena de robótica simulada, con evidencia de reproductibilidad (mismo hash SHA-256 y misma traza en dos procesos Linux x86_64 distintos) y con resultados medidos en centímetros para cada semilla. Para desarrolladores e investigadores interesados en políticas de control simulado, fusiones de modelos pequeños y validación reproducible en entornos MuJoCo, es un caso de estudio útil; no lo es para tareas de NLP, visión ni despliegue en robots reales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Política de control simulada (red neuronal para el entorno Tug of War de Microduck); tipo de red exacto no disponible |
| Parametros totales | No disponible (el tamaño del repo es 0.0 GB, lo que sugiere ficheros muy pequeños o ausentes en el snapshot) |
| Parametros activos | No aplica (no consta como MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No aplica (política de robótica, no modelo de lenguaje) |
| Licencia | No disponible (los modelos base declaran ausencia de licencia, salvo alexhegit que es Apache-2.0) |
| Formato de pesos | ONNX (inferencia con ONNX Runtime 1.24.4) |

## Arquitectura y entrenamiento

La model card no documenta la arquitectura interna de la red (número de capas, dimensiones, activaciones ni tipo de observaciones), solo indica que es una política para el entorno Tug of War de Microduck y que se distribuye en ONNX. El entrenamiento que se describe es un proceso de búsqueda y fusión: cada ronda de rating parte de la mejor ronda publicada para esa semilla, se aplican cambios en unas pocas acciones cerca del final de la ronda, se reproduce la ronda con el código propio de la Arena y se conserva el cambio solo si la puntuación mejora. Las primeras 26 acciones de cada ronda no se modifican.

Las rondas de copa se juegan con la red de `microduck-tug-cup8-a66-g66-centre`, un fine-tuning de alinalabaz sobre `rumezhak/microduck-tug-cup7-tug14-search-own`, a su vez deriva de `DenRakEiw/microduck-songkran-duck-tug14`, con un ajuste propio menor. No se detallan hiperparámetros, número de episodios de entrenamiento, algoritmo de RL, composición del dataset ni procesos de RLHF/DPO (no aplican). El único dato de entrenamiento explícito es el número de acciones modificadas y los episodios concretos de búsqueda (5 rondas de rating).

## Capacidades

- Control de políticas en el entorno simulado Microduck Tug of War (arena de Pollen Robotics).
- Generación de acciones discretas para los episodios de la arena, con resultados medidos en centímetros de distancia.
- Búsqueda de acciones restringida a las últimas acciones de cada ronda (las 26 primeras no se tocan).
- Reproducibilidad: dos procesos Linux x86_64 independientes en el runner 5 de la Arena (numpy 2.4.1, MuJoCo 3.10.0, ONNX Runtime 1.24.4) obtuvieron los mismos cinco resultados y la misma traza.
- No soporta generación de texto, razonamiento, código, matemáticas, visión, audio, tool calling, agentes, capacidades multilingües ni modo de razonamiento (no es un modelo de lenguaje).
- No es un controlador para robots reales: el propio autor lo indica explícitamente.

## Casos de uso

- Investigación en robótica simulada: emplear esta política como entrada reproducible en la Microduck Arena para comparar rondas de rating contra otras políticas bajo las mismas semillas y el mismo runner.
- Validación de pipelines de fusión de modelos: reproducir el flujo de búsqueda sobre las últimas acciones de cada ronda y verificar con MuJoCo 3.10.0 y ONNX Runtime que las puntuaciones en centímetros coinciden con las declaradas.
- Auditoría de reproducibilidad: usar el hash SHA-256 (`eec4a755...`) y el fichero `x86-replay-receipt.json` para confirmar que el artefacto ONNX ejecutado coincide con el publicado antes de integrarlo en un banco de pruebas.
- Benchmarking de políticas de control de modelos pequeños: integrar la política como línea base en experimentos de comparación de redes de tamaño reducido ejecutadas en CPU o GPU de forma ligera.
- Estudio de licencias en ecosistemas comunitarios: el repositorio documenta los 20 modelos base y la ausencia de licencia en la mayoría, lo que sirve como caso práctico de trazabilidad de atribución en modelos derivados.
- Evaluación de agentes de control en entornos MuJoCo: usar la arena y la política como ejemplo de entorno con acciones discretas y métrica continua (centímetros) para probar métodos de búsqueda o RL de bajo presupuesto.
- Docencia en IA aplicada: mostrar el proceso completo de una entrada de arena (hash, réplica en dos procesos, tabla de rondas por semilla) como plantilla de protocolo experimental reproducible.

## Benchmarks y rendimiento

Resultados de rondas de rating en la Microduck Arena (distancia en centímetros), tal como figuran en la model card:

| Ronda | Resultado (cm) | Origen y aporte de esta entrada |
|---|---|---|
| Seed 1 | 169.71931 | Parte de la ronda de alinalabaz `tug-rating-v123` (169.71912 cm); la búsqueda añade 0.000197 cm |
| Seed 2 | 169.23400 | Parte de la ronda de jrubiosainz `tug-r806-21fea38e` (169.23400 cm); sin cambios |
| Seed 3 | 170.02007 | Parte de la ronda de alinalabaz `tug-rating-v176` (170.02007 cm); sin cambios |
| Seed 4 | 170.33801 | Parte de la ronda de alinalabaz `tug-rating-v157` (170.31189 cm); la búsqueda añade 0.026119 cm |
| Seed 5 | 169.32181 | Parte de la ronda de alinalabaz `tug-rating-v185` (169.32181 cm); sin cambios |
| Media | 169.726639 | Media de las cinco rondas anteriores |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros no aplican) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el tamaño del repo es 0.0 GB y el modelo se ejecuta con ONNX Runtime, lo que sugiere una política muy pequeña que probablemente cabe en memoria trivial, pero no hay datos concretos en la model card.
- GPU recomendadas: no especificadas. La evidencia de ejecución se corresponde con CPU sobre runner Linux x86_64 (numpy 2.4.1, MuJoCo 3.10.0, ONNX Runtime 1.24.4).
- Cabe en GPU de consumo: no disponible; dado el formato ONNX y el tamaño del entorno, es razonable asumirlo, pero el autor no lo documenta.
- Opciones de despliegue: ONNX Runtime (versión validada 1.24.4) junto con MuJoCo (versión validada 3.10.0) y numpy (2.4.1). No consta soporte de vLLM, llama.cpp, Ollama ni TGI, que no aplican a una política de robótica.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

Comparación con los modelos base declarados en la model card (según el origen de cada ronda de rating):

| Modelo | Ronda de rating de referencia | Resultado (cm) | Aporte de esta entrada | Licencia |
|---|---|---|---|---|
| `jrubiosainz/microduck-tug-r1247-eec4a755` | Seed 1 | 169.71931 | +0.000197 cm | No disponible |
| `alinalabaz/microduck-tug-rating-v123` | Seed 1 | 169.71912 | — | No disponible |
| `jrubiosainz/microduck-tug-r806-21fea38e` | Seed 2 | 169.23400 | 0 cm | No disponible |
| `alinalabaz/microduck-tug-rating-v176` | Seed 3 | 170.02007 | 0 cm | No disponible |
| `alinalabaz/microduck-tug-rating-v157` | Seed 4 | 170.31189 | +0.026119 cm | No disponible |
| `alinalabaz/microduck-tug-rating-v185` | Seed 5 | 169.32181 | 0 cm | No disponible |
| `jrubiosainz/microduck-tug-cup8-a66-g66-centre` | Rondas de copa | No disponible | Red base de las rondas de copa | No disponible |

Otros modelos comparables (mismos parámetros, mismo contexto o mismo rendimiento en otras arenas) no están disponibles en la información proporcionada.

## Limitaciones y advertencias

- No es un controlador válido para robots reales: está diseñado exclusivamente para la simulación Tug of War de la Microduck Arena.
- La mejora sobre los modelos base es marginal: +0.000197 cm en Seed 1 y +0.026119 cm en Seed 4, sin cambios en Seed 2, 3 y 5.
- Las primeras 26 acciones de cada ronda no se modifica; la búsqueda solo actúa al final de la ronda.
- Licencias: la mayoría de los modelos base no declaran licencia, y el autor advierte de que no ha renegociado ni pedido permiso; solo alexhegit dispone de Apache-2.0 (con texto incluido en el repositorio). Cualquier reutilización debe revisar el archivo `NOTICE` y las condiciones de Hugging Face Terms of Service.
- Riesgo de sobreajuste a las semillas de la arena: la política está optimizada por búsqueda sobre rondas concretas, por lo que su rendimiento fuera de esas condiciones no está documentado.
- Sin datos de sesgos: al no ser un modelo de lenguaje, la noción de sesgo en lenguaje no aplica, pero tampoco se caracterizan sesgos de comportamiento en el control simulado.
- No se documentan parámetros, arquitectura interna ni hiperparámetros de la red, por lo que la reproducibilidad se limita al artefacto ONNX y su hash.
- La inferencia depende de versiones concretas de las herramientas (numpy 2.4.1, MuJoCo 3.10.0, ONNX Runtime 1.24.4); cambios de versión podrían alterar las trazas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/jrubiosainz/microduck-tug-r1247-eec4a755
- Microduck Arena (Space de Pollen Robotics): https://huggingface.co/spaces/pollen-robotics/microduck-arena
- Modelo base principal de las rondas de copa: https://huggingface.co/jrubiosainz/microduck-tug-cup8-a66-g66-centre
- Modelo base utilizado en Seed 1: https://huggingface.co/alinalabaz/microduck-tug-rating-v123
- Modelo base utilizado en Seed 2: https://huggingface.co/jrubiosainz/microduck-tug-r806-21fea38e
- Modelo base utilizado en Seed 3: https://huggingface.co/alinalabaz/microduck-tug-rating-v176
- Modelo base utilizado en Seed 4: https://huggingface.co/alinalabaz/microduck-tug-rating-v157
- Modelo base utilizado en Seed 5: https://huggingface.co/alinalabaz/microduck-tug-rating-v185
- Modelo base de la cadena de copa (fine-tuning de alinalabaz): https://huggingface.co/alinalabaz/microduck-tug-cup8
- Modelo base previo de la cadena (rumezhak): https://huggingface.co/rumezhak/microduck-tug-cup7-tug14-search-own
- Modelo base previo de la cadena (DenRakEiw): https://huggingface.co/DenRakEiw/microduck-songkran-duck-tug14
- Modelo base con licencia Apache-2.0 (alexhegit): https://huggingface.co/alexhegit/microduck-tug-rocm
- Hash de la política SHA-256: `eec4a7554441c587eeb47e6fddc487c3c32ad78677d7095193f8ebf59ec4d594`
- Fichero de réplica: `x86-replay-receipt.json` (referenciado en la model card)
- Fichero de atribución y licencias: `NOTICE` (referenciado en la model card)
