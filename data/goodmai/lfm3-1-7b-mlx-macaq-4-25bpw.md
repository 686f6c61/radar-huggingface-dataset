# goodmai/LFM3-1.7B-MLX-MACaQ-4.25bpw

## Resumen

LFM3-1.7B-MLX-MACaQ-4.25bpw es un checkpoint cuantizado en formato MLX del modelo LFM3-1.7B de LiquidAI, preparado por el usuario goodmai como espejo no modificado del trabajo original de hermitdave. El modelo base es un transformer hibrido de 1.7B parametros con 24 capas que combinan convolucion, atencion deslizante y atencion completa, disenado por LiquidAI para generacion de texto conversacional.

La aportacion principal de este checkpoint es la aplicacion de la tecnica MACaQ (arXiv:2611.10649), que combina escalado per-channel D1 con una rotacion de Hadamard ortonormal por bloques de 32 y cuantizacion MXFP4 W4A16 sobre 153 capas lineales del decodificador, manteniendo embeddings y normalizaciones en BF16. El resultado es un peso medio de 4.25 bits por parametro que reduce el artefacto a 1.305 GB frente a los 3.458 GB del modelo BF16 original.

Es relevante ahora porque permite ejecutar un modelo de 1.7B en Apple Silicon con MLX a velocidades de decodificacion de 129-133 tokens por segundo en un M3 Max, con una fidelidad medida frente al BF16 del 97.16% de recuperacion media en tareas zero-shot, lo que lo hace practico para prototipado local y despliegue en portatiles con memoria unificada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | lfm3 (Lfm3ForCausalLM), transformer hibrido con 24 capas (conv / sliding attention / full attention) |
| Parametros totales | 1.7B (metadatos del Hub: 492.084.992 pesos en el checkpoint cuantizado) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | MXFP4 W4A16 con rotacion Hadamard de bloques de 32 y escala per-channel D1; 4.25 bpw medios; embeddings y normas en BF16 |
| Idiomas soportados | no disponible |
| Licencia | lfm1.0 (other) |
| Formato de pesos | MLX packed (mxfp4) con shim de runtime personalizado (`macaq_model.py`, requiere `trust_remote_code=True`) |

## Arquitectura y entrenamiento

El modelo base LFM3-1.7B de LiquidAI emplea una arquitectura hibrida con 24 capas que alternan mecanismos de convolucion, atencion deslizante y atencion completa, con un tamano oculto de 2048, tamano intermedio de 7680 y un vocabulario de 128.000 tokens. Esta combinacion busca reducir el coste computacional de la atencion completa en contextos largos manteniendo la capacidad expresiva de un transformer estandar.

Sobre el checkpoint BF16 original, este repositorio aplica cuantizacion MACaQ: 153 modulos lineales del decodificador se cuantizan con grupo de tamano 32, rotacion de Hadamard ortonormal por bloques de 32 y escala per-channel D1, mientras que los embeddings y las normalizaciones permanecen en BF16. No se dispone de informacion sobre el dataset de entrenamiento del modelo base, el numero de tokens utilizados ni si hubo fases de RLHF o DPO.

## Capacidades

- Generacion de texto conversacional en ingles (pipeline text-generation).
- Razonamiento y respuesta a preguntas de cultura general, segun los benchmarks zero-shot reportados (arc_challenge, arc_easy, hellaswag, winogrande, mmlu).
- Ejecucion en Apple Silicon mediante MLX y la libreria mlx-lm, con API Python y servidor Basalt (`basalt serve`).
- Soporte de cuantizacion de bajo bitwidth (4.25 bpw) con fidelidad medida frente al BF16.
- No se documentan capacidades de tool calling, function calling, agentes, vision, audio ni modo de razonamiento explicito en la informacion disponible.
- Capacidades multilingues: no disponibles (el campo de idiomas del Hub esta vacio).

## Casos de uso

- Prototipado local en portatiles Apple Silicon: el checkpoint ocupa 1.305 GB y alcanza 132.6 tok/s de decodificacion en un M3 Max con 4.41 GB de pico de memoria, lo que permite iterar sobre prompts y tareas conversacionales sin GPU dedicada.
- Servidor de inferencia ligero con Basalt: `basalt serve --model goodmai/LFM3-1.7B-MLX-MACaQ-4.25bpw` expone el modelo como endpoint local para aplicaciones de chat o asistentes personales en redes privadas.
- Evaluacion comparativa de tecnicas de cuantizacion: el repositorio incluye datos de perplejidad y zero-shot frente a BF16, DWQ y la version weight-only de MACaQ, util para investigadores que comparan metodos de cuantizacion en modelos pequenos.
- Generacion de texto en entornos con memoria unificada limitada: con un pico de 4.41 GB a contexto de ~1K y 4.95 GB a ~8K, cabe en equipos de 16 GB o superiores junto con el sistema operativo.
- Educacion y ensenanza de cuantizacion: el codigo `macaq_model.py` y la configuracion del checkpoint sirven como ejemplo practico de integracion de un esquema MXFP4 W4A16 con rotacion Hadamard en mlx-lm.
- Experimentos de fidelidad de cuantizacion: los scripts y datos de validacion (`validation/zero_shot_4way.json`) permiten reproducir las metricas de recuperacion por tarea y comparar variantes.

## Benchmarks y rendimiento

Perplejidad en WikiText-2 test (256 filas x 512 tokens, 130.816 tokens):

| Modelo | Perplejidad | vs BF16 |
|---|---:|---:|
| BF16 | 30.839 +/- 0.289 | — |
| MACaQ weight-only (historico) | 35.472 +/- 0.336 | +4.63 |
| DWQ de Liquid AI 4-bit | 29.382 +/- 0.262 | -1.46 |
| Este modelo (Hadamard) | 33.732 +/- 0.319 | +2.89 |

Segundo protocolo (8 filas compartidas x 256 tokens, fidelidad frente al profesor BF16):

| Modelo | PPL | KL(ref||q) | Top-1 agreement |
|---|---:|---:|---:|
| MACaQ weight-only | 47.184 | 0.2881 | 73.53% |
| DWQ | 37.049 | 0.1534 | 80.00% |
| Este modelo (Hadamard) | 39.597 | 0.1251 | 82.16% |

Zero-shot (5 tareas x 400 items identicos, intervalos Wilson 95%):

| Tarea | BF16 | Hadamard | Recuperacion |
|---|---:|---:|---:|
| arc_challenge | 0.2175 [0.180, 0.261] | 0.2100 [0.173, 0.253] | 0.9655 |
| arc_easy | 0.4175 [0.370, 0.466] | 0.3900 [0.343, 0.439] | 0.9341 |
| hellaswag | 0.3800 [0.334, 0.428] | 0.3700 [0.324, 0.418] | 0.9737 |
| winogrande | 0.4800 [0.431, 0.529] | 0.5050 [0.456, 0.554] | 1.0521 |
| mmlu | 0.2975 [0.255, 0.344] | 0.2775 [0.236, 0.323] | 0.9328 |
| Media | — | — | 0.9716 |

Rendimiento medido en M3 Max (64 GB) con mlx-lm Python API, 256 tokens generados, warmup de 8 tokens, una sola ejecucion por celda:

| Contexto | Modelo | Prompt tok/s | Decode tok/s | Pico GB |
|---|---|---:|---:|---:|
| ~1K | BF16 | 3244.7 | 79.0 | 4.41 |
| ~1K | MACaQ weight-only | 3245.5 | 167.6 | 4.41 |
| ~1K | DWQ | 3245.7 | 167.0 | 4.41 |
| ~1K | Este modelo (Hadamard) | 2900.6 | 132.6 | 4.41 |
| ~8K | BF16 | 3281.6 | 75.4 | 4.95 |
| ~8K | MACaQ weight-only | 3071.9 | 161.6 | 4.95 |
| ~8K | DWQ | 3162.7 | 156.5 | 4.95 |
| ~8K | Este modelo (Hadamard) | 2851.5 | 129.0 | 4.90 |

## Requisitos de hardware

- VRAM/memoria unificada estimada: pico de 4.41 GB a contexto de ~1K y 4.95 GB a ~8K en M3 Max con 64 GB, segun mediciones del autor.
- GPU recomendadas: Apple Silicon con MLX (M3 Max medido); no se documenta soporte en GPU NVIDIA ni AMD.
- Cabe en GPU consumer: si, en equipos Apple Silicon con 16 GB o mas de memoria unificada.
- Opciones de despliegue: mlx-lm (API Python), Basalt (`basalt run` y `basalt serve`).
- Nota importante: la CLI `mlx_lm.generate --trust-remote-code` falla con la configuracion hybrid rope de LFM3 (`KeyError: 'conv'`); debe usarse la API Python.
- Latencia y throughput: 132.6 tok/s de decodificacion a ~1K y 129.0 tok/s a ~8K en M3 Max; prompt 2900.6 y 2851.5 tok/s respectivamente. Son cifras indicativas de una sola ejecucion, no promedio de tres.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Perplejidad WikiText-2 | Licencia | Disponibilidad |
|---|---:|---|---:|---|---|
| Este modelo (Hadamard) | 1.7B | no disponible | 33.732 | lfm1.0 | MLX (Hub) |
| MACaQ weight-only (historico) | 1.7B | no disponible | 35.472 | lfm1.0 | MLX (Hub) |
| DWQ de Liquid AI 4-bit | 1.7B | no disponible | 29.382 | lfm1.0 | MLX (Hub) |
| LFM3-1.7B BF16 | 1.7B | no disponible | 30.839 | lfm1.0 | MLX (Hub) |

## Limitaciones y advertencias

- El checkpoint requiere `trust_remote_code=True` y un shim de runtime personalizado (`macaq_model.py`); cargarlo sin ese flag falla explicitamente.
- La CLI de mlx-lm 0.32.2 con `--trust-remote-code` se rompe con la configuracion hybrid rope de LFM3 (`KeyError: 'conv'`), lo que afecta a todos los checkpoints LFM3, no solo a este.
- No es estadisticamente "task-lossless" por la regla 0.99: la recuperacion media es 0.9716 y la prueba McNemar emparejada con Bonferroni alpha=0.01 no detecta degradacion significativa, pero el autor no lo declara sin perdida.
- La perplejidad empeora +2.89 frente al BF16 (33.732 vs 30.839); DWQ obtiene mejor perplejidad (-1.46) pero peor KL y top-1 agreement que este modelo.
- El artefacto es un 42% mas grande que el checkpoint weight-only previo (1.305 GB vs 0.919 GB) porque embeddings y normas permanecen en BF16.
- Los benchmarks zero-shot reportados son bajos en terminos absolutos (MMLU 0.2775, arc_challenge 0.2100), coherentes con un modelo de 1.7B; no debe esperarse rendimiento de modelos de mayor escala.
- No se dispone de informacion sobre sesgos, idiomas soportados, contexto maximo ni restricciones concretas de uso comercial mas alla de la licencia lfm1.0.
- Las cifras de rendimiento son de una sola ejecucion en M3 Max y el autor las califica de indicativas, no promedios.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/goodmai/LFM3-1.7B-MLX-MACaQ-4.25bpw
- Repositorio original espejado: https://huggingface.co/hermitdave/LFM3-1.7B-MLX-MACaQ-4.25bpw
- Modelo base: https://huggingface.co/LiquidAI/LFM3-1.7B
- Licencia: https://huggingface.co/LiquidAI/LFM3-1.7B/blob/main/LICENSE
- Paper MACaQ: https://arxiv.org/abs/2611.10649
- Repositorio MACaQ: https://github.com/huawei-csl/MACaQ
