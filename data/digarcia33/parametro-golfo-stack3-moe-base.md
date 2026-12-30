# digarcia33/parametro-golfo-stack3-moe-base

## Resumen

`digarcia33/parametro-golfo-stack3-moe-base` es un modelo de lenguaje causal entrenado desde cero por el usuario digarcia33 dentro del proyecto Parámetro golfo (organización CervantesLabs), en su fase Minigolfo. Se trata de un transformer de arquitectura MoE (mezcla de expertos) con 188.281.382 parámetros totales y 48.821.798 parámetros activos por token, disenado específicamente para las lenguas del Estado espanol: castellano, catalan, gallego y eusquera.

El modelo se distribuye como cinco checkpoints intermedios (`ck_010`, `ck_025`, `ck_050`, `ck_075` y `ck_100`) y sigue una regla estricta de entrenamiento con 500.000 filas y 1.000 millones de tokens (dos epochs secuenciales exactas). Su relevancia reside en que es un modelo pequeno, de código abierto con licencia Apache 2.0, entrenado con un presupuesto de computo documentado (2,9293e+17 FLOPs, 97,64 % del presupuesto Minigolfo) y con evaluacion publica en bits por byte (BPB) sobre los cuatro idiomas.

No hay informacion sobre pipeline de inferencia ni resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal con MoE (12 capas, `d=512`, GQA 8Q/4KV, MoE-16 top-2 + 1 experto compartido) |
| Parametros totales | 188.281.382 |
| Parametros activos | 48.821.798 |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors) |
| Idiomas soportados | es, ca, gl, eu |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (con `auto_map` personalizado que requiere `trust_remote_code=True`) |

## Arquitectura y entrenamiento

El modelo es un transformer causal de tipo Mixture of Experts con 12 capas, dimension oculta de 512, atencion grouped-query con 8 cabezas de query y 4 de key/value, y una capa MoE con 16 expertos, seleccion top-2 mas un experto compartido. El codigo de arquitectura y el `auto_map` estan publicados en el repositorio de GitHub del autor (`DAG00DAG33/parametro-golfo`, commit `1e946506...`), por lo que la carga del modelo exige `trust_remote_code=True`.

El entrenamiento se realizo desde cero sobre el dataset `rubenfb23/parametro-golfo-train` (revision `afaac338583a34e7437504a26f2bfb12f7424285`), restringido a las primeras 500.000 filas con dos epochs secuenciales exactas (`filas_repetidas = 500.000`), totalizando 1.000.000.000 tokens. El computo declarado es de 2,9293e+17 FLOPs (6ND), equivalente al 97,64 % del presupuesto Minigolfo de 3×10^17. La semilla fue 101 y el entrenamiento se ejecuto en una NVIDIA GeForce RTX 5090 durante 2,033 GPU-horas. No consta el uso de RLHF, DPO ni SFT posterior.

## Capacidades

- Generacion de texto causal en castellano, catalan, gallego y eusquera.
- Modelado de lenguaje autorregresivo con evaluacion publica en BPB por idioma.
- Capacidad de inferencia requiere codigo remoto (`trust_remote_code=True`) por el `auto_map` personalizado.
- No se documenta soporte de tool calling, function calling ni agentes.
- No se documenta modo de razonamiento extendido ni etiquetas think.
- No se documenta capacidad multimodal (vision, audio) ni de codigo o matematicas especifica.

## Casos de uso

- Completado de texto en lenguas minoritarias del Estado espanol: el modelo puede usarse como base para tareas de continuacion de texto en gallego y eusquera, idiomas con menos recursos y donde los modelos grandes genericos suelen rendir peor.
- Experimentacion academica en arquitecturas MoE pequenas: con 188 M parametros totales y 48,8 M activos, es adecuado para estudiar el efecto de MoE-16 top-2 + 1 compartido en presupuestos de computo reducidos.
- Fine-tuning posterior sobre dominios concretos en catalan o gallego: el bajo numero de parametros activos permite ajustar el modelo en una sola GPU consumer.
- Evaluacion de tecnicas de cuantizacion y despliegue en 3,8 GB de repo: sirve como banco de pruebas para medir BPB tras cuantizar safetensors a formatos GGUF.
- Investigacion sobre reglas estrictas de repeticion de datos: los cinco checkpoints (`ck_010` a `ck_100`) permiten trazar curvas de perdida frente al numero de tokens vistos.
- Linaje de modelos base en el ecosistema Parámetro golfo: util como punto de partida documentado (semilla, FLOPs, GPU) para comparaciones reproducibles dentro del proyecto Minigolfo.

## Benchmarks y rendimiento

Evaluacion oficial BPB held-out v1.2 (`prefix_token_id=1`):

| Corte | ES | CA | GL | EU | BPB ponderado |
|---|:---:|:---:|:---:|:---:|:---:|
| `ck_010` | 1.0595 | 1.1803 | 1.2394 | 1.3682 | 1.1814 |
| `ck_025` | 0.9801 | 1.0836 | 1.1420 | 1.2482 | 1.0868 |
| `ck_050` | 0.9399 | 1.0341 | 1.0939 | 1.1908 | 1.0397 |
| `ck_075` | 0.9243 | 1.0121 | 1.0724 | 1.1617 | 1.0190 |
| `ck_100` | 0.9007 | 0.9842 | 1.0442 | 1.1280 | 0.9916 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. Se observa una mejora monotona del BPB ponderado de 1,1814 a 0,9916 entre `ck_010` y `ck_100`; el castellano es el idioma con menor BPB (0,9007 en `ck_100`) y el eusquera el de mayor (1,1280).

## Requisitos de hardware

- VRAM estimada para inferencia en fp16/bf16: aproximadamente 0,4 GB solo de pesos (188 M parametros), mas activaciones segun longitud de contexto (no disponible la ventana exacta).
- GPU recomendada segun el autor: el entrenamiento se realizo en una NVIDIA GeForce RTX 5090 durante 2,033 GPU-horas a 2,9293e+17 FLOPs.
- Cabe con holgura en cualquier GPU consumer con 4 GB o mas (RTX 3060, RTX 4060, RTX 4090, entre otras) para inferencia.
- Opciones de despliegue: no se documenta soporte en vLLM, llama.cpp, Ollama ni TGI; la carga requiere `trust_remote_code=True` con `auto_map` personalizado, por lo que la compatibilidad con runtimes genericos no esta garantizada.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de rendimiento (benchmarks estandar) ni de contexto de modelos comparables en la informacion proporcionada. Los modelos de referencia del mismo proyecto (Parámetro golfo / Minigolfo) comparten presupuesto de computo de 3×10^17 FLOPs, pero no se detallan sus especificaciones en la informacion disponible.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados; el modelo se entrena desde cero sobre un dataset de 500.000 filas, por lo que puede reflejar sesgos de esa fuente.
- Riesgo de alucinacion: alto en un modelo base de 188 M parametros totales sin instruccion ni alineacion (no consta RLHF/DPO/SFT).
- Limitaciones de idioma: el eusquera presenta el BPB mas alto (1,1280 en `ck_100`), indicando menor calidad relativa; el modelo no esta evaluado en otros idiomas.
- Restricciones de licencia: Apache 2.0 permite uso comercial, modificacion y redistribucion con atribucion.
- Caveat de produccion: la carga exige `trust_remote_code=True` y depende de un commit concreto del repositorio de GitHub del autor, lo que implica ejecutar codigo de terceros; conviene auditar el `auto_map` antes de desplegar.
- El repositorio pesa 3,8 GB para cinco checkpoints; cada checkpoint incluye codigo y pesos, no solo parametros.
- No se documenta la longitud de contexto, por lo que no es posible asumir ventanas superiores a las de entrenamiento.

## Enlaces

- Hugging Face: https://huggingface.co/digarcia33/parametro-golfo-stack3-moe-base
- Repositorio del proyecto: https://github.com/cervanteslabs/parametro-golfo
- Codigo de arquitectura (commit fijado): https://github.com/DAG00DAG33/parametro-golfo/commit/1e946506dc1d1258193a4ae4902b3f9c6a2c7ae5
- Dataset de entrenamiento: https://huggingface.co/datasets/rubenfb23/parametro-golfo-train (revision `afaac338583a34e7437504a26f2bfb12f7424285`)
