# digarcia33/parametro-golfo-stack2-base-500m

## Resumen

`parametro-golfo-stack2-base-500m` es un modelo de lenguaje causal (causal-lm) entrenado desde cero por el autor `digarcia33` dentro del proyecto CervantesLabs / Parámetro golfo, en su etapa Minigolfo. Aunque el identificador del repositorio indica "500m", el modelo tiene 97.418.431 parámetros totales según la model card; la cifra de 500 millones corresponde al número de tokens de entrenamiento (500.000.000), no al tamaño del modelo.

Se distribuye como una colección de cinco checkpoints (`ck_010`, `ck_025`, `ck_050`, `ck_075`, `ck_100`) que reflejan el progreso del entrenamiento al 10 %, 25 %, 50 %, 75 % y 100 %, permitiendo análisis de dinámica de entrenamiento y selección del punto de control. El modelo está orientado a las lenguas iberorromances peninsulares: español (es), catalán (ca), gallego (gl) y euskera (eu).

Su relevancia es de tipo reproducible y experimental: documenta el presupuesto de cómputo (2,9226e+17 FLOPs, el 97,42 % del presupuesto Minigolfo de 3×10¹⁷), la semilla (101), el hardware (una NVIDIA GeForce RTX 5090, 1,254 GPU-h) y una evaluación BPB retenida por idioma, lo que lo convierte en un caso de estudio trazable de preentrenamiento a pequeña escala en lenguas de bajo recursos relativos. El repositorio no registra descargas ni likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Causal LM (transformer causal, segun la etiqueta `causal-lm`; detalles internos solo en el codigo custom referenciado) |
| Parametros totales | 97.418.431 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | es, ca, gl, eu |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (tamano del repo: 1,9 GB) |

## Arquitectura y entrenamiento

El modelo es un causal-lm entrenado desde cero. La model card no describe en detalle la arquitectura (capas, dimensiones, mecanismo de atencion), y remite al código del proyecto en un commit concreto del repositorio `DAG00DAG33/parametro-golfo`; cada checkpoint incluye un `auto_map` de Hugging Face, por lo que su carga requiere `trust_remote_code=True`. El único dato de arquitectura explícito es el recuento de parámetros: 97.418.431.

El entrenamiento consumió 500.000.000 tokens del conjunto `rubenfb23/parametro-golfo-train` (revisión `afaac338583a34e7437504a26f2bfb12f7424285`), con semilla 101, sobre una NVIDIA GeForce RTX 5090 durante 1,254 GPU-h y un coste de 2,9226e+17 FLOPs (6ND), equivalente al 97,42 % del presupuesto Minigolfo de 3×10¹⁷. No se documenta composición del dataset por idioma, ni fases de ajuste fino, RLHF o DPO.

## Capacidades

- Generacion de texto autoregresiva en espanol, catalan, gallego y euskera.
- Modelado de lenguaje y puntuacion de secuencias (evaluado mediante BPB retenido por idioma).
- Produccion de checkpoints intermedios para analisis de curvas de aprendizaje (`ck_010` a `ck_100`).
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues fuera de es, ca, gl, eu: no disponible.
- Capacidades especiales (vision, audio, modo thinking): no disponible.

## Casos de uso

- Analisis academico de escalado y curvas de aprendizaje: los cinco checkpoints permiten medir la evolucion de la perplejidad (BPB) desde el 10 % hasta el 100 % del entrenamiento bajo un mismo presupuesto y semilla, util para estudiar leyes de escalado en lenguas ibericas.
- Investigacion en lenguas minorizadas: el modelo cubre gallego y euskera ademas de espanol y catalan, lo que permite evaluar cuantitativamente la degradacion por idioma (BPB de 0,9441 en es frente a 1,1877 en eu en `ck_100`) en condiciones controladas.
- Base para ajuste fino en tareas concretas: con 97,4 M de parametros y licencia Apache 2.0, sirve como punto de partida barato para tareas de generacion de texto en entornos con recursos muy limitados.
- Evaluacion de infraestructura de entrenamiento: el registro de 6ND FLOPs, GPU y horas-GPU permite reproducir y auditar el coste real de preentrenar un modelo de este tamano en una GPU de consumo.
- Banco de pruebas de tokenizadores y pipelines multilingues: al usar un tokenizador con `prefix_token_id=1` definido para la evaluacion oficial, el modelo permite comparar sistematicamente el efecto del prefijo de idioma en la puntuacion de secuencias.
- Generacion de texto experimental en entornos de desarrollo: desplegando los pesos safetensors con `transformers` y `trust_remote_code=True` se pueden ejecutar pruebas de continuacion de texto para validar el comportamiento del modelo antes de invertir en fine-tuning.
- Docencia y formacion en LLM: un modelo trazable, de 88 MB de parámetros efectivos en pesos de precisión estándar y con licencia permisiva, resulta adecuado para demostrar en clase el ciclo completo de preentrenamiento y evaluación.

## Benchmarks y rendimiento

La model card publica unicamente la evaluacion oficial **BPB Held-Out v1.2** (`prefix_token_id=1`), en bits por byte (menor es mejor):

| Corte | ES | CA | GL | EU | BPB ponderado |
|---|:---:|:---:|:---:|:---:|:---:|
| `ck_010` | 1,1356 | 1,2642 | 1,3236 | 1,4724 | 1,2663 |
| `ck_025` | 1,0391 | 1,1574 | 1,2120 | 1,3432 | 1,1582 |
| `ck_050` | 0,9958 | 1,0988 | 1,1557 | 1,2680 | 1,1028 |
| `ck_075` | 0,9735 | 1,0717 | 1,1320 | 1,2350 | 1,0771 |
| `ck_100` | 0,9441 | 1,0363 | 1,0921 | 1,1877 | 1,0409 |

El modelo mejora de forma monotona en los cuatro idiomas a lo largo del entrenamiento: el BPB ponderado baja de 1,2663 (`ck_010`) a 1,0409 (`ck_100`), una reduccion del 17,8 %. La brecha entre espanol (0,9441) y euskera (1,1877) en `ck_100` es de 0,2436 BPB, coherente con el mayor coste de modelado de una lengua no indoeuropea con 500 M de tokens.

No se han publicado resultados de benchmarks en la informacion disponible para tareas como MMLU, HumanEval o GSM8K.

## Requisitos de hardware

- Inferencia posible en CPU y en GPU de consumo: con 97,4 M de parametros, los pesos en FP32 ocupan aproximadamente 390 MB, en FP16/BF16 unos 195 MB y en INT8 unos 98 MB; a 4 bits la estimacion baja a unos 49 MB mas overhead.
- GPU recomendadas: cualquier GPU con al menos 1-2 GB de VRAM libre es suficiente; el propio entrenamiento se completo en una NVIDIA GeForce RTX 5090 con 1,254 GPU-h. Aceleradores de datacenter (A100, H100) no son necesarios.
- Cabe en tarjetas consumer desde modelos muy antiguos (GTX 1050 Ti, RTX 2060, RTX 3060, RTX 4090), asi como en Apple Silicon y en CPU con avx2.
- Opciones de despliegue: `transformers` con `trust_remote_code=True` es el camino documentado por el autor; vLLM, llama.cpp, Ollama o TGI no aparecen en la informacion disponible, y su compatibilidad dependeria de que el codigo custom se exporte a un formato estandar.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No hay en la informacion disponible datos de rendimiento de modelos comparables en el mismo benchmark (BPB Held-Out v1.2) ni de modelos de la misma familia publicados por otros autores, por lo que no disponible para la comparativa de rendimiento. A modo de referencia estructural, sin datos de rendimiento comparables:

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| `parametro-golfo-stack2-base-500m` | 97,4 M | no disponible | Apache 2.0 | HF, repo proprio |
| Alternativas comparables (mismo tamano) | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Modelo base sin fine-tuning instruccional documentado: no esta alineado para seguir instrucciones ni para conversar, y su uso esperado es generacion/continuacion de texto o como base para ajuste.
- El entrenamiento con solo 500 M de tokens limita la fluidez y la cobertura factual; es esperable un BPB alto y una calidad de generacion muy por debajo de modelos de varios miles de millones de parametros.
- Los peores resultados se dan en euskera (1,1877 BPB en `ck_100`), idioma con la mayor brecha respecto al espanol; la calidad del galego y del catalan tambien queda por debajo del espanol.
- La licencia Apache 2.0 permite uso comercial, modificacion y redistribucion con atribucion y aviso de cambios; no se declara ningun tipo de uso prohibido.
- Requiere `trust_remote_code=True`: los pesos se cargan con codigo custom del autor, lo que implica revisar y confiar en ese codigo antes de ejecutarlo en produccion.
- No se documenta longitud de contexto, tampoco si el tokenizador maneja adecuadamente secuencias por encima de la ventana de entrenamiento.
- No hay informacion sobre sesgos, filtros de contenido ni riesgo de alucinacion medido.
- El repositorio tiene 0 descargas y 0 likes y no hay pipeline declarado; el soporte y mantenimiento del modelo son reducidos.

## Enlaces

- Hugging Face: https://huggingface.co/digarcia33/parametro-golfo-stack2-base-500m
- Proyecto Parámetro golfo (CervantesLabs): https://github.com/cervanteslabs/parametro-golfo
- Codigo y arquitectura del checkpoint: https://github.com/DAG00DAG33/parametro-golfo/commit/a43f0a7fb53434c66f50ef02f9321f8ce2d051fb
- Dataset de entrenamiento: `rubenfb23/parametro-golfo-train` (revision `afaac338583a34e7437504a26f2bfb12f7424285`, sin URL incluida en la informacion disponible)
