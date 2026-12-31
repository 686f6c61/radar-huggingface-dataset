# digarcia33/parametro-golfo-stack4-deltanet

## Resumen

`digarcia33/parametro-golfo-stack4-deltanet` es un modelo de lenguaje causal entrenado desde cero por digarcia33 dentro del proyecto CervantesLabs / Parámetro golfo, en su etapa Minigolfo. Se trata de un modelo personal de 396.314.442 parámetros (aproximadamente 396 M) con una arquitectura denominada `stack4-deltanet`, implementada mediante código propio publicado en un repositorio de GitHub y cargada a través de `auto_map` de Hugging Face, lo que exige `trust_remote_code=True` para su uso.

El modelo está orientado a las lenguas de la península ibérica: castellano (es), catalán (ca), gallego (gl) y euskera (eu). Su evaluación oficial se realiza en bits por byte (BPB) sobre el conjunto held-out v1.2, donde el checkpoint final `ck_100` alcanza un BPB ponderado de 0,9842, con mejores resultados en castellano (0,8966) y los valores más altos en euskera (1,1214). El modelo se entrenó con 787.000.000 tokens y un presupuesto de cómputo de 2,9316e+17 FLOPs, el 97,72 % del presupuesto de la etapa Minigolfo.

Su relevancia es principalmente experimental y de investigación: documenta una receta completa de entrenamiento desde cero, con cinco checkpoints intermedios (`ck_010`, `ck_025`, `ck_050`, `ck_075`, `ck_100`), métricas de escalado por corte y una arquitectura propia. Con 0 descargas y 0 likes en Hugging Face y un repositorio de 7,9 GB, no debe considerarse un modelo listo para producción, sino una referencia reproducible para estudios de arquitectura y multilingüismo ibérico.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | `stack4-deltanet` (modelo de lenguaje causal con atención delta, implementación propia con `auto_map`) |
| Parametros totales | 396.314.442 |
| Parametros activos | No aplica (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (se distribuyen pesos en safetensors; no se documentan versiones cuantizadas) |
| Idiomas soportados | Castellano (es), catalán (ca), gallego (gl), euskera (eu) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, con código remoto vía `auto_map` (requiere `trust_remote_code=True`) |

## Arquitectura y entrenamiento

La arquitectura se identifica como `stack4-deltanet`, un diseño causal de pila con mecanismo de atención delta. El código de la arquitectura y del pipeline de entrenamiento está en el repositorio `https://github.com/DAG00DAG33/parametro-golfo/commit/2ce21fd37f1e49ff8fa4cf12a36857f4d64b59e1`, incluido en cada checkpoint mediante `auto_map` de Hugging Face. No se publican en la información disponible detalles sobre número de capas, dimensión del modelo, cabezas de atención, longitud de contexto máxima ni función de activación.

El entrenamiento parte de cero sobre el conjunto `rubenfb23/parametro-golfo-train` (commit `afaac338583a34e7437504a26f2bfb12f7424285`), con 787.000.000 tokens vistos y una semilla fija de 101. El cómputo acumulado, medido como 6ND, es de 2,9316e+17 FLOPs, equivalente al 97,72 % del presupuesto de la etapa Minigolfo (3×10¹⁷ FLOPs). Se utilizó una única NVIDIA GeForce RTX 5090 durante 4,391 horas GPU. La model card no indica si hubo alineación posterior (RLHF, DPO, SFT) ni detalla la composición del dataset más allá de los idiomas de evaluación. Se publican cinco checkpoints intermedios que permiten analizar la curva de aprendizaje por corte de entrenamiento.

## Capacidades

- Generación de texto causal en castellano, catalán, gallego y euskera, con calidad superior en castellano según las métricas BPB.
- Modelo base (no instruct): no se documenta ajuste de instrucciones, por lo que la capacidad de seguir indicaciones de forma fiable no está garantizada.
- Capacidad de modelado de secuencias largas no documentada: no se especifica la longitud de contexto.
- No se documentan tool calling, function calling, uso de agentes, razonamiento multi-paso, modo de razonamiento con etiquetas think, visión, audio ni otras capacidades especiales.
- No se documenta soporte multilingüe más allá de los cuatro idiomas declarados.

## Casos de uso

- Investigación sobre arquitecturas de atención delta: el modelo sirve como referencia reproducible de una arquitectura `stack4-deltanet` entrenada desde cero, con código, semilla y presupuesto de cómputo documentados.
- Estudio de escalado y curvas de aprendizaje: los cinco checkpoints (`ck_010` a `ck_100`) permiten analizar la evolución del BPB por idioma a lo largo del entrenamiento y validar hipótesis de scaling a escala pequeña.
- Evaluación de modelos para lenguas ibéricas de bajos recursos: los resultados por idioma (es, ca, gl, eu) permiten estudiar el comportamiento del modelo en catalán, gallego y euskera, con una brecha medible frente al castellano (1,1214 frente a 0,8966 en BPB en `ck_100`).
- Experimentos académicos de perplejidad y comparación de tokenizadores: el uso de BPB como métrica principal facilita comparar el modelo con otros de tamaño similar sobre corpus multilingües ibéricos.
- Prototipado en local de modelos pequeños: con 396 M parámetros y pesos en safetensors, puede cargarse en una GPU de consumo para pruebas de generación de texto y análisis de logits.
- Base para ajuste fino futuro: la licencia Apache 2.0 y los pesos abiertos permiten emplear el modelo como punto de partida para experimentos de fine-tuning en tareas específicas de las cuatro lenguas, aunque la ausencia de documentación de contexto limita su uso en aplicaciones reales sin evaluación previa.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks convencionales (MMLU, HumanEval, GSM8K) en la información disponible. La única evaluación publicada es la Official BPB Held-Out v1.2 (`prefix_token_id=1`):

| Corte | ES | CA | GL | EU | BPB ponderado |
|---|:---:|:---:|:---:|:---:|:---:|
| `ck_010` | 1,0894 | 1,2101 | 1,2669 | 1,4058 | 1,2123 |
| `ck_025` | 0,9928 | 1,0924 | 1,1536 | 1,2679 | 1,0999 |
| `ck_050` | 0,9452 | 1,0347 | 1,0962 | 1,1989 | 1,0440 |
| `ck_075` | 0,9225 | 1,0057 | 1,0668 | 1,1635 | 1,0162 |
| `ck_100` | 0,8966 | 0,9725 | 1,0337 | 1,1214 | 0,9842 |

El BPB desciende de forma monotónica en los cinco checkpoints y en los cuatro idiomas. La brecha entre castellano y euskera se mantiene prácticamente constante a lo largo del entrenamiento (0,3158 en `ck_010` y 0,2248 en `ck_100` en valores absolutos). No se proporcionan comparaciones con modelos de referencia.

## Requisitos de hardware

- VRAM estimada para inferencia en precisión completa (fp32): aproximadamente 1,6 GB solo para los pesos de 396 M parámetros, más el estado de la caché de atención y activaciones; no se documenta el contexto máximo, por lo que la VRAM adicional no puede estimarse.
- En fp16/bf16 los pesos ocupan en torno a 0,8 GB; en cuantización de 8 bits, unos 0,4 GB; en 4 bits, aproximadamente 0,2 GB (estimaciones a partir del número de parámetros; no se han publicado versiones cuantizadas).
- GPU de desarrollo: el propio autor entrenó el modelo en una NVIDIA GeForce RTX 5090 durante 4,391 horas GPU, lo que indica que encaja cómodamente en una GPU de consumo de gama alta.
- Cabe en GPU de consumo de gama media y alta (por ejemplo, RTX 3060 de 12 GB o superior) para inferencia en bf16 o cuantizado.
- Opciones de despliegue: no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI. Al requerir código remoto propio mediante `auto_map` y `trust_remote_code=True`, no es compatible de forma directa con motores que no ejecutan código Python arbitrario del repositorio.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

No se han publicado comparaciones con modelos de referencia en la información disponible. A modo de contexto, se comparan parámetros y licencia con modelos abiertos de tamaño cercano, pero sin datos de rendimiento del modelo evaluado:

| Modelo | Parámetros | Idiomas | Longitud de contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `digarcia33/parametro-golfo-stack4-deltanet` | 396.314.442 | es, ca, gl, eu | No disponible | Apache 2.0 | Hugging Face, requiere `trust_remote_code=True` |
| Modelos comparables de ~400 M | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Modelo base sin ajuste de instrucciones: no está demostrado que siga indicaciones, mantenga el formato de conversación ni responda de forma fiable a preguntas directas.
- Sesgos desconocidos: no se documenta análisis de sesgos, toxicidad ni evaluación de seguridad.
- Riesgo de alucinación: al ser un modelo de 396 M parámetros entrenado con 787 M tokens, la calidad factual es limitada; los datos de BPB indican una capacidad predictiva propia de un modelo pequeño.
- Mayor error en euskera y gallego que en castellano: en `ck_100`, el BPB es 0,8966 en castellano frente a 1,1214 en euskera y 1,0337 en gallego.
- Contexto no documentado: se desconoce la ventana máxima de entrenamiento e inferencia, lo que impide garantizar el comportamiento en secuencias largas.
- Riesgo de seguridad en la carga: requiere `trust_remote_code=True` para ejecutar código Python del autor incluido en el repositorio; conviene auditar el código antes de ejecutarlo.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el código remoto asociado debe revisarse por separado.
- Sin datos de producción: 0 descargas, 0 likes y una fecha de creación de 2026-12-31 indican que el modelo no ha sido validado por terceros ni probado en producción.
- No hay versiones cuantizadas ni integración con motores de inferencia estándar, lo que añade fricción al despliegue.

## Enlaces

- Hugging Face: https://huggingface.co/digarcia33/parametro-golfo-stack4-deltanet
- Repositorio del código y la arquitectura (commit): https://github.com/DAG00DAG33/parametro-golfo/commit/2ce21fd37f1e49ff8fa4cf12a36857f4d64b59e1
- Proyecto CervantesLabs / Parámetro golfo: https://github.com/cervanteslabs/parametro-golfo
- Conjunto de datos de entrenamiento: https://huggingface.co/datasets/rubenfb23/parametro-golfo-train (commit `afaac338583a34e7437504a26f2bfb12f7424285`)
