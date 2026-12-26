# devansh0703/nemotron-dory2-4b-int4-fast

## Resumen

`devansh0703/nemotron-dory2-4b-int4-fast` es una recuantizacion a int4 uniforme y simetrico (tamano de grupo 32, aproximadamente 4,5 bits por peso) del modelo NVIDIA Nemotron-Dory2.0-4B, publicada por el usuario devansh0703. No se trata de un modelo nuevo, sino de pesos derivados de `maternion/Nemotron-Labs-Dory2.0-4B-GGUF` (variante Q4_K_M) y adaptados al formato que consume `dory2-fast`, un motor de inferencia propio basado en kernels Triton y orientado a GPU de consumo con poca VRAM.

Su relevancia es practica: el repositorio ocupa 0,8 GB y el propio autor declara un tamano de pesos de 2,31 GB en int4 con grupo 32, lo que permite ejecutar un modelo de 4B fuera de lo que requeriria su version fp16 o bf16. La model card reporta mejoras medibles frente a un fork de llama.cpp en las dos metricas que publica (prefill `pp512` y generacion pura `tg128`), aunque una caja concreto: NVIDIA GeForce RTX 4060 Laptop de 8 GB y `k=4` loops.

Es un artefacto con 0 descargas y 0 likes y la model card es inicial (seccion de benchmarks limitada a los numeros del motor). Cualquier evaluacion seria debe partir de que los datos de entrenamiento, idoneo y capacidad del modelo base no se detallan en la informacion disponible; solo se describe la capa de cuantizacion y el esquema de pesos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible en la informacion proporcionada (modelo base NVIDIA Nemotron-Dory2.0-4B) |
| Parametros totales | 4B (derivado del nombre del modelo base) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | int4 uniforme simetrico, grupo de 32 (aprox. 4,5 bpw); tensores no cuantizados en float32 |
| Idiomas soportados | no disponible |
| Licencia | nvidia-nemotron (license: other, ver enlace de licencia del modelo base); el codigo del motor `dory2-fast` es MIT |
| Formato de pesos | `.q4.npy` (uint8, int4 empaquetado en dos nibbles por byte), `.s.npy` (float16, escalas por grupo), `.npy` (float32 para tensores no cuantizados) |

## Arquitectura y entrenamiento

La informacion disponible solo describe el proceso de cuantizacion posterior: se parte de la conversion GGUF Q4_K_M de `maternion/Nemotron-Labs-Dory2.0-4B-GGUF` y se reempaqueta a int4 uniforme y simetrico con group size 32, equivalente a unos 4,5 bits por peso, empaquetado con la codificacion de nibbles `nibble ^ 8 - 8`. Las escalas por grupo se guardan en float16 y los tensores sensibles (normas, convoluciones, alpha, etc.) permanecen en float32 sin cuantizar.

No se detalla la arquitectura interna del modelo base (transformer, atencion, capas SSM o hibridas), ni el volumen de tokens de entrenamiento, ni si hubo RLHF/DPO. El motor asociado, `dory2-fast`, apunta a un diseno de inferencia con `k=4` loops y kernels Triton, lo que sugiere un modelo de la familia Nemotron; sin embargo, no hay en esta informacion confirmacion tecnica de su arquitectura ni detalles de datos.

## Capacidades

- Generacion de texto autoregresiva en el formato de pesos empaquetado que espera `dory2-fast`.
- Compresion de peso a int4 (grupo de 32) que reduce el footprint a aprox. 2,31 GB, con tensores criticos en float32.
- Ejecucion en GPU de consumo: el autor la valida sobre RTX 4060 Laptop 8 GB.
- Prefill y generacion medidos con `benchmark.py` del propio motor: `pp512` = 1337,8 tok/s y `tg128` = 41,9 tok/s.
- Uso como base para cuantizaciones adicionales o integracion en pipelines locales de baja VRAM.
- Capacidades de razonamiento, codigo, tool calling, agentes o modo de razonamiento no documentadas por el autor de la recuantizacion; dependen del modelo base, no evaluadas aqui.
- Capacidades multilingues no disponibles.

## Casos de uso

- **Pruebas de rendimiento en portatil**: usar `benchmark.py 4 4` sobre una RTX 4060 Laptop 8 GB para comparar throughput (prefill 1337,8 tok/s; generacion 41,9 tok/s) con llama.cpp y decidir la plataforma de ejecucion local. Es el caso medido directamente por el autor.
- **Inferencia local con VRAM ajustada**: sustituir un checkpoint fp16/bf16 de 4B por el trazado int4 unico que cabe en 8 GB junto con KV cache pequeno; util para desarrollar y depurar aplicaciones antes de llevarlas a un servidor grande.
- **Investigacion de cuantizacion**: usar los archivos `.q4.npy` y `.s.npy` como punto de partida para estudiar group size, estabilidad numerica o recalibracion de escalas en int4 uniforme frente a esquemas como Q4_K_M.
- **Desarrollo de kernels**: servir como carga real para desarrollar y validar kernels Triton (GEMM int4, dequant) dentro de un motor experimental, dado el formato documentado de pesos y el codigo MIT del motor.
- **Aplicaciones de chat o completado en local con presupuesto de espacio echado**: repositorios de 0,8 GB en disco facilitan distribuciones con el motor y los pesos juntos, pocas hasta llevar al usuario final un asistente local.
- **Evaluacion de riesgos de produccion**: reproducir y comparar salidas de int4 uniforme frente a GS GUF Q4_K_M para medir degradacion conocida de calidad en el modelo base antes de desplegarlo en produccion.

## Benchmarks y rendimiento

Unicos datos publicados por el autor (RTX 4060 Laptop 8 GB, `k=4` loops, mismo GGUF de origen):

| Motor | pp512 (tok/s) | tg128 (tok/s) |
|---|---:|---:|
| llama.cpp fork `nemotron-academia` | 1173.0 | 33.63 |
| **dory2-fast** | **1337.8** | **41.9** |

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- **VRAM estimada**: los pesos int4 con group size 32 ocupan aprox. 2,31 GB (la model card indica ese «2,31 GB»; el repo Hugging Face ocupa 0,8 GB); sumando KV cache y overhead de trazado a engage, cabe en GPUs de 4-8 GB con margen, aunque los propios numeros de benchmark son de una GPU de 8 GB.
- **GPU recomendadas**: NVIDIA GeForce RTX 4060 Laptop 8 GB (validada por el autor); por requisito de kernels Triton se orienta a NVIDIA, no se confirma funcionamiento en AMD/Apple (no disponible).
- **Cabe en GPU de consumo**: si, en el rango de 8 GB como maximo uso probado; con 4-6 GB no hay datos.
- **Opciones de despliegue**: `dory2-fast` (https://github.com/devansh0703/dory2-fast) mediante `git clone`, `pip install -r requirements.txt` y descarga con `hf download`; no se confirma compatibilidad con vLLM, llama.cpp, Ollama o TGI en ese formato `.q4.npy`/`.s.npy` (mismas los datos iniciales del GGUF de maternion, que si ejecutarian under llama.cpp forks).
- **Latencia y throughput estimados**: 1337,8 tok/s en prefill (pp512) y 41,9 tok/s generacion (tg128) en RTX 4060 Laptop; latencia por token no relevada.

## Comparativa con modelos similares

| Modelo | Parametros | Cuantizacion | Motor | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| `devansh0703/nemotron-dory2-4b-int4-fast` | 4B (base) | int4, g=32, aprox 4,5 bpw | dory2-fast (Triton) | no disponible | nvidia-nemotron | HF, 0 descargas |
| `maternion/Nemotron-Labs-Dory2.0-4B-GGUF` (Q4_K_M) | 4B (base) | GGUF Q4_K_M | llama.cpp | no disponible | nvidia-nemotron | HF (origen del recuantizado) |
| `nvidia/NVIDIA-Nemotron-Labs-Dory2.0-4B` | 4B | pesos originales (fp16/bf16, no disponible) | no disponible | no disponible | nvidia-nemotron | HF (modelo base oficial) |

No hay en la informacion disponible otros modelos comparables de otra familia (por ejemplo Llama-3.2-3B o Qwen2.5-3B en int4); se therefore indica: no disponible.

## Limitaciones y advertencias

- **Estado inicial del artefacto**: 0 descargas, 0 likes, creado y actualizado el mismo dia (26/12/2026). No es un lanzamiento avalado por la comunidad ni por NVIDIA.
- **Dependencia de un motor experimental**: el formato `.q4.npy`/`.s.npy` es propietario de `dory2-fast` (kernels Triton propios). No es portable a vLLM, llama.cpp ni TGI segun la informacion disponible.
- **Riesgo de alucinacion**: no evaluado; los benchmarks publicados mesuran velocidad, no calidad. Hay que asumir las limitaciones del modelo base de 4B.
- **Licencia restrictiva**: los pesos están bajo la NVIDIA Nemotron License (no es Apache ni MIT); verificar en el enlace de licencia del modelo base las restricciones de redistribucion y uso comercial. Solo el codigo del motor es MIT.
- **Idiomas no documentados**: ni el modelo base ni el recuantizado indican idiomas ni cobertura multilingue.
- **Degradacion por cuantizacion**: int4 uniforme con grupo 32 y conjuntos criticos en float32 puede degradar mas que Q4_K_M en ensayos no línea base (no hay datos de kvalitet/cualidade).
- **Enfoque exclusivo en GPU NVIDIA**: Triton requiere, segun la informacion proporcionada, entorno NVIDIA; no se documenta soporte alternativa.
- **Datos base desconocidos**: sin longitud de contexto, datos de entrenamiento o post-entrenamiento confirmados, todas las garantias de produccion del modelo base quedan pendientes de comprobacion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/devansh0703/nemotron-dory2-4b-int4-fast
- Modelo base: https://huggingface.co/nvidia/NVIDIA-Nemotron-Labs-Dory2.0-4B
- Repositorio GGUF de origen: https://huggingface.co/maternion/Nemotron-Labs-Dory2.0-4B-GGUF
- Motor dory2-fast: https://github.com/devansh0703/dory2-fast
- Licencia NVIDIA Nemotron: https://huggingface.co/nvidia/NVIDIA-Nemotron-Labs-Dory2.0-4B
