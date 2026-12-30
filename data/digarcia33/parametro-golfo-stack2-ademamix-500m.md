# digarcia33/parametro-golfo-stack2-ademamix-500m

## Resumen

`digarcia33/parametro-golfo-stack2-ademamix-500m` es una familia de checkpoints (`ck_010`, `ck_025`, `ck_050`, `ck_075` y `ck_100`) de un modelo de lenguaje causal entrenado desde cero con 97.418.431 parámetros por el usuario digarcia33 en el marco del proyecto CervantesLabs / Parámetro golfo, en su etapa Minigolfo. El entrenamiento cubre 500 millones de tokens del conjunto `rubenfb23/parametro-golfo-train` y consumió 2,9226e+17 FLOPs (el 97,42 % del presupuesto de 3e17 FLOPs definido para Minigolfo), ejecutado sobre una NVIDIA GeForce RTX 5090 en 1,246 GPU-horas con semilla 101.

El modelo está orientado a las lenguas peninsulares del Estado español: castellano (es), catalán (ca), gallego (gl) y euskera (eu). Su relevancia radica en que publica checkpoints intermedios con evaluación BPB (bits per byte) en un conjunto held-out oficial v1.2, lo que permite trazar la curva de aprendizaje y comparar el impacto del optimizador Adamix/AdEMAMix en un presupuesto de cómputo muy reducido y reproducible en una única GPU de consumo.

La arquitectura es personalizada y se distribuye mediante `auto_map` de Hugging Face, por lo que requiere `trust_remote_code=True` para cargar los pesos. La licencia es Apache 2.0 y los pesos están en formato safetensors, con un tamaño de repositorio de 1,9 GB para el conjunto de checkpoints.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal personalizada (definida en el repositorio de código del proyecto, cargada via `auto_map` de Hugging Face) |
| Parametros totales | 97.418.431 |
| Parametros activos | no disponible (no se indica que sea un modelo MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; no se documentan variantes GGUF ni cuantizaciones) |
| Idiomas soportados | es, ca, gl, eu |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un lenguaje causal (causal-lm) de 97,4 millones de parámetros entrenado desde cero, con una implementación de arquitectura propia alojada en el repositorio `DAG00DAG33/parametro-golfo` (commit `a43f0a7fb53434c66f50ef02f9321f8ce2d051fb`). Cada checkpoint incluye el mapeo `auto_map` de Hugging Face, de modo que la carga exige `trust_remote_code=True`. El nombre del checkpoint indica el uso del optimizador AdEMAMix (variante de Adam con múltiples EMA de momentos) dentro de la configuración `stack2`.

El entrenamiento se realizó sobre 500.000.000 tokens del dataset `rubenfb23/parametro-golfo-train` (revisión `afaac338583a34e7437504a26f2bfb12f7424285`), con semilla 101, en una NVIDIA GeForce RTX 5090 durante 1,246 GPU-horas, acumulando 2,9226e+17 FLOPs (6ND), lo que representa el 97,42 % del presupuesto de 3e17 FLOPs de la etapa Minigolfo. No se documentan en la información disponible detalles sobre composición del dataset, técnicas de alineación (RLHF, DPO) ni innovaciones de decodificación.

## Capacidades

- Generación de texto autoregresiva en castellano, catalán, gallego y euskera.
- Modelado de lenguaje causal con objetivos de tipo next-token prediction, evaluado mediante BPB (bits per byte) en los cuatro idiomas.
- Publicación de checkpoints intermedios (`ck_010`, `ck_025`, `ck_050`, `ck_075`, `ck_100`) que permiten analizar dinámicas de entrenamiento y seleccionar el punto de parada.
- No se documentan capacidades de tool calling, function calling, razonamiento multi-paso, agentes, visión, audio ni modo de pensamiento (etiquetas think) en la información disponible.

## Casos de uso

- Investigación sobre optimizadores en modelos pequeños: los cinco checkpoints permiten estudiar la trayectoria de la pérdida BPB de AdEMAMix a lo largo de 500 millones de tokens con un presupuesto de cómputo reproducible en una RTX 5090 (1,246 GPU-horas).
- Evaluación comparativa de lenguas peninsulares: el modelo sirve como línea base de BPB para es, ca, gl y eu, con valores publicados en el conjunto held-out v1.2 (por ejemplo, ck_100: 0,9408 en es, 1,0321 en ca, 1,0889 en gl y 1,1825 en eu).
- Prototipado de modelos de lenguaje de escala reducida en entornos académicos: al tener 97,4 millones de parámetros y pesos safetensors de ~1,9 GB en el repositorio completo, puede cargarse en GPUs de consumo para experimentos de ajuste fino y ablaciones.
- Docencia y formación en entrenamiento desde cero: el proyecto Parámetro golfo y sus checkpoints documentan el pipeline completo (dataset, semilla, GPU, FLOPs) para replicar experimentos de preentrenamiento de bajo coste.
- Estudio de multilingüismo de bajo recurso: la brecha de BPB entre castellano (0,9408) y euskera (1,1825) en ck_100 aporta una señal cuantitativa sobre la asimetría de representación de lenguas con menos datos.
- Base para experimentos de continuación del preentrenamiento: el checkpoint ck_100 puede servir como inicialización para ajustes adicionales con datos específicos de dominio en las cuatro lenguas soportadas.

## Benchmarks y rendimiento

Evaluación oficial BPB Held-Out v1.2 (`prefix_token_id=1`):

| Corte | ES | CA | GL | EU | BPB ponderado |
|---|:---:|:---:|:---:|:---:|:---:|
| ck_010 | 1,1385 | 1,2681 | 1,3271 | 1,4780 | 1,2701 |
| ck_025 | 1,0489 | 1,1689 | 1,2247 | 1,3577 | 1,1698 |
| ck_050 | 0,9955 | 1,0965 | 1,1548 | 1,2671 | 1,1019 |
| ck_075 | 0,9700 | 1,0667 | 1,1275 | 1,2294 | 1,0727 |
| ck_100 | 0,9408 | 1,0321 | 1,0889 | 1,1825 | 1,0370 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: ~0,4 GB en fp16/bf16 para los 97,4 millones de parámetros (sin margen para caché KV), lo que cabe holgadamente en cualquier GPU de consumo.
- GPU recomendadas: cualquier GPU con al menos ~2 GB de VRAM; la referencia de entrenamiento es NVIDIA GeForce RTX 5090 (1,246 GPU-horas para 500 millones de tokens).
- Cabe en GPU de consumo: sí (RTX 3060, RTX 4060, RTX 4090, RTX 5090, entre otras).
- Opciones de despliegue: no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI; la carga se realiza mediante Hugging Face Transformers con `auto_map` y `trust_remote_code=True`.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| parametro-golfo-stack2-ademamix-500m | 97.418.431 | no disponible | es, ca, gl, eu | apache-2.0 | Hugging Face (digarcia33) |
| Modelos similares de la misma categoría | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone en la información proporcionada de modelos comparables de la misma categoría con datos verificables.

## Limitaciones y advertencias

- Es un modelo de 97,4 millones de parámetros entrenado con 500 millones de tokens; su capacidad de razonamiento, generación de código y matemáticas será muy limitada frente a modelos de mayor escala.
- El valor de BPB ponderado de 1,0370 en ck_100 indica un modelado de lenguaje aún imperfecto, con mayor degradación en euskera (1,1825) y gallego (1,0889) que en castellano (0,9408).
- La arquitectura es personalizada y requiere `trust_remote_code=True`, lo que implica ejecutar código del autor al cargar el modelo; conviene auditar el repositorio antes de desplegarlo en producción.
- No se documentan longitudes de contexto soportadas ni comportamiento fuera de la ventana de entrenamiento.
- No se documentan sesgos, composición del dataset ni procesos de alineación (RLHF, DPO), por lo que el riesgo de alucinación y de contenido sesgado no está caracterizado.
- La licencia es Apache 2.0, que permite uso comercial, pero no hay documentación de garantías ni de evaluación de seguridad para aplicaciones en producción.
- No se han publicado integraciones con motores de inferencia optimizados (vLLM, llama.cpp, Ollama), por lo que el rendimiento en producción no está validado.

## Enlaces

- Hugging Face: https://huggingface.co/digarcia33/parametro-golfo-stack2-ademamix-500m
- Repositorio del proyecto Parámetro golfo (CervantesLabs): https://github.com/cervanteslabs/parametro-golfo
- Repositorio de código con la arquitectura: https://github.com/DAG00DAG33/parametro-golfo/commit/a43f0a7fb53434c66f50ef02f9321f8ce2d051fb
- Dataset de entrenamiento: `rubenfb23/parametro-golfo-train` (revisión `afaac338583a34e7437504a26f2bfb12f7424285`)
