# digarcia33/parametro-golfo-stack3-moe-mtp

## Resumen

`digarcia33/parametro-golfo-stack3-moe-mtp` es un checkpoint de un modelo de lenguaje causal entrenado desde cero por el usuario digarcia33 en el marco del proyecto Parámetro golfo de CervantesLabs (etapa Minigolfo). Se trata de un modelo de arquitectura MoE (mixture of experts) con soporte de MTP (multi-token prediction) y un total de 191.558.184 parámetros, entrenado sobre 851 millones de tokens del dataset `rubenfb23/parametro-golfo-train`.

El modelo está orientado a las lenguas peninsulares del Estado español: castellano (es), catalán (ca), gallego (gl) y euskera (eu). Su relevancia radica en que documenta de forma reproducible el coste de entrenamiento (2,9396e+17 FLOPs, el 97,99 % del presupuesto de Minigolfo, 2,194 GPU-horas en una NVIDIA GeForce RTX 5090) y publica evaluaciones oficiales de BPB held-out para cinco checkpoints intermedios.

Se distribuye bajo licencia Apache 2.0 con pesos en safetensors y requiere `trust_remote_code=True` por incluir un `auto_map` personalizado. El repositorio ocupa 3,8 GB e incluye los checkpoints `ck_010`, `ck_025`, `ck_050`, `ck_075` y `ck_100`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE con MTP (causal-lm, implementacion personalizada via `auto_map`) |
| Parametros totales | 191.558.184 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors) |
| Idiomas soportados | es, ca, gl, eu |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un transformer causal de tipo mixture-of-experts con multi-token prediction (MTP), entrenado desde cero mediante código propio alojado en el repositorio `DAG00DAG33/parametro-golfo` (commit `1e946506dc1d1258193a4ae4902b3f9c6a2c7ae5`). Cada checkpoint incluye un `auto_map` de Hugging Face, por lo que es obligatorio cargarlo con `trust_remote_code=True`.

El entrenamiento consumió 851.000.000 tokens del dataset `rubenfb23/parametro-golfo-train` (revision `afaac338583a34e7437504a26f2bfb12f7424285`), con semilla 101 y un coste computacional de 2,9396e+17 FLOPs (6ND), equivalente al 97,99 % del presupuesto de la etapa Minigolfo (3e17 FLOPs). Se ejecutó en 2,194 GPU-horas sobre una NVIDIA GeForce RTX 5090. No se documenta en la informacion disponible si hubo fases de RLHF, DPO o ajuste por instrucciones.

## Capacidades

- Modelado de lenguaje causal y generacion de texto en castellano, catalan, gallego y euskera.
- Prediccion multi-token (MTP) como mecanismo de entrenamiento y, potencialmente, de decodificacion.
- Evaluacion de perplejidad/BPB por idioma publicada para cinco checkpoints intermedios.
- Soporte de tool calling, function calling y razonamiento agente multi-paso: no disponible en la informacion proporcionada.
- Capacidades de vision, audio o modo thinking: no disponible en la informacion proporcionada.

## Casos de uso

- Investigacion en modelado de lenguas minorizadas: el modelo permite medir BPB held-out especifico para catalan, gallego y euskera en un presupuesto de computo de menos de 3 GPU-horas, util para estudiar el impacto del tamano de datos y de la arquitectura MoE en lenguas de bajos recursos.
- Reproduccion de experimentos de escala Minigolfo: al documentar FLOPs, semilla, dataset y checkpoints intermedios, sirve como referencia para validar curvas de aprendizaje (BPB ponderado de 1,1954 en `ck_010` a 0,9967 en `ck_100`).
- Prototipado de completado de texto en aplicaciones en castellano: con 191 M de parametros cabe en una GPU de consumo y permite inferencia local en entornos de desarrollo.
- Base para fine-tuning ligero en tareas especificas del dominio linguistico peninsular (clasificacion, etiquetado, correccion ortografica), aprovechando su cobertura multilingue es/ca/gl/eu.
- Estudio de arquitecturas MoE con MTP a escala pequena: comparar el efecto de MTP frente a modelos densos de parametros equivalentes en la misma ventana de computo.
- Evaluacion comparativa de tokenizadores y datasets multilingues: los resultados por idioma permiten analizar el sesgo de representacion entre es, ca, gl y eu.

## Benchmarks y rendimiento

Evaluacion oficial BPB Held-Out v1.2 (`prefix_token_id=1`):

| Corte | ES | CA | GL | EU | BPB ponderado |
|---|:---:|:---:|:---:|:---:|:---:|
| `ck_010` | 1,0721 | 1,1960 | 1,2515 | 1,3849 | 1,1954 |
| `ck_025` | 0,9878 | 1,0928 | 1,1514 | 1,2595 | 1,0959 |
| `ck_050` | 0,9465 | 1,0445 | 1,1024 | 1,1999 | 1,0480 |
| `ck_075` | 0,9278 | 1,0199 | 1,0787 | 1,1755 | 1,0259 |
| `ck_100` | 0,9051 | 0,9895 | 1,0488 | 1,1352 | 0,9967 |

No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks estandar en la informacion disponible. No se dispone de comparativas con modelos similares en la model card.

## Requisitos de hardware

- Inferencia en FP16/BF16: aproximadamente 0,4 GB para 191,5 M de parametros mas el overhead de activaciones y KV cache.
- GPU de entrenamiento documentada: NVIDIA GeForce RTX 5090, 2,194 GPU-horas para 851 M de tokens.
- Cabe en cualquier GPU de consumo moderna (RTX 3060 en adelante) y en CPU con cuantizacion en GGUF si se convierte el checkpoint.
- Opciones de despliegue: carga via Hugging Face `transformers` con `trust_remote_code=True`. Soporte de vLLM, llama.cpp, Ollama o TGI: no disponible en la informacion proporcionada.
- Latencia y throughput estimados: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `digarcia33/parametro-golfo-stack3-moe-mtp` | 191.558.184 | no disponible | es, ca, gl, eu | Apache 2.0 | Hugging Face |
| Otros modelos comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de informacion sobre modelos comparables de la misma categoria o presupuesto de computo en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo entrenado sobre 851 M de tokens: es esperable una capacidad limitada de razonamiento y generacion de codigo en comparacion con modelos de miles de millones de parametros.
- Riesgo de alucinacion y de generacion incoherente en secuencias largas no evaluado formalmente.
- Las evaluaciones publicadas se limitan a BPB held-out; no hay benchmarks de tareas (MMLU, HumanEval, GSM8K) que permitan estimar rendimiento funcional.
- No se documenta la longitud de contexto soportada ni el tokenizador, lo que puede afectar a la integracion en produccion.
- Requiere `trust_remote_code=True` para cargar el checkpoint, lo que implica ejecutar codigo arbitrario del autor; conviene revisar el repositorio antes de usarlo.
- El uso comercial esta permitido por la licencia Apache 2.0, pero no hay garantias de calidad ni soporte del autor.
- Datos no disponibles sobre sesgos linguisticos, contaminacion del dataset de evaluacion o comportamiento en lenguas distintas de es, ca, gl y eu.

## Enlaces

- Hugging Face: https://huggingface.co/digarcia33/parametro-golfo-stack3-moe-mtp
- Codigo, arquitectura y `auto_map`: https://github.com/DAG00DAG33/parametro-golfo/commit/1e946506dc1d1258193a4ae4902b3f9c6a2c7ae5
- Proyecto Parámetro golfo (CervantesLabs): https://github.com/cervanteslabs/parametro-golfo
- Dataset de entrenamiento: `rubenfb23/parametro-golfo-train` (revision `afaac338583a34e7437504a26f2bfb12f7424285`)
