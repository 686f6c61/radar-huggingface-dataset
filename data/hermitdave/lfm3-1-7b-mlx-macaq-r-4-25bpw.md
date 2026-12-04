# hermitdave/LFM3-1.7B-MLX-MACaQ-R-4.25bpw

## Resumen

LFM3-1.7B-MLX-MACaQ-R-4.25bpw es una cuantizacion de 4 bits del modelo LiquidAI/LFM3-1.7B, publicada por el usuario hermitdave (no por Liquid AI). El checkpoint original en BF16 pesa 3,458 GB; esta version lo reduce a 1,305 GB mediante una tecnica propia llamada MACaQ con rotacion de Hadamard, orientada al runtime MLX de Apple. No es un modelo nuevo: es un artefacto de compresion para ejecutar LFM3 en hardware Apple Silicon con mlx-lm.

El modelo base LFM3-1.7B es un transformer hibrido de 24 capas (convolucion, atencion deslizante y atencion completa) con hidden size 2048, intermediate size 7680 y vocabulario de 128.000 tokens. La cuantizacion deja 153 capas lineales del decoder en MXFP4 W4A16 (4,25 bits por peso de media) mientras mantiene embeddings y normalizaciones en BF16.

La relevancia de esta ficha es practica: documenta el coste real de una cuantizacion agresiva en un modelo pequeno. Frente al BF16, la perplejidad en WikiText-2 sube de 30,839 a 33,732 (+2,89) y la tasa de decodificacion cae a 132,6 tok/s desde los 167,6 tok/s de una cuantizacion anterior sin rotacion. Requiere `trust_remote_code=True` y un shim de ejecucion propio (`macaq_model.py`).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | `lfm3` (`Lfm3ForCausalLM`), transformer hibrido: 24 capas con convolucion, atencion deslizante y atencion completa |
| Parametros totales | 1,7B (492.084.992 tensores reales en safetensors del repo) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (el modelo base LFM3-1.7B la define; esta ficha no la reproduce) |
| Tipos de cuantizacion | MXFP4 W4A16, 4,25 bpw medios; escala D1 por canal + Hadamard ortonormal de bloques de 32; group_size=32 |
| Idiomas soportados | no disponible |
| Licencia | `lfm1.0` (licencia propia de Liquid AI, marcada como "other") |
| Formato de pesos | safetensors empaquetado MLX (`mxfp4`), requiere shim de runtime personalizado |
| Hidden size | 2048 |
| Intermediate size | 7680 |
| Vocabulario | 128.000 tokens |
| Modulos cuantizados | 153 lineales del decoder; embeddings y normas en BF16 |
| Tamano del artefacto | 1,305 GB (frente a 3,458 GB en BF16 y 0,919 GB de la MACaQ anterior) |
| Libreria | mlx-lm (probado con 0.32.2) |

## Arquitectura y entrenamiento

El modelo base LFM3-1.7B emplea una arquitectura hibrida en la que cada bloque alterna entre convolucion, atencion deslizante y atencion completa, con configuracion de rope hibrida. Esta ficha no cubre el entrenamiento del modelo base (numero de tokens, composicion del dataset, RLHF/DPO); esa informacion no esta disponible en la documentacion proporcionada y debe consultarse en la model card de LiquidAI/LFM3-1.7B.

La innovacion tecnica de este checkpoint es el proceso de cuantizacion MACaQ con rotacion de Hadamard. Para cada una de las 153 capas lineales se captura el hessiano de activaciones sobre 200.000 tokens de entrenamiento de WikiText-2, se deriva una escala D1 por canal de entrada, se aplica una transformada de Walsh-Hadamard ortonormal de bloques de 32 tanto a pesos como a activaciones, se criban los exponentes de bloque MXFP4 y se ejecutan 256 barridos de Flip-Refinement ponderado por hessiano en la base rotada. El objetivo de capa rotada cae de 1,437e8 a 1,014e8 (−29,4%). En inferencia, el shim aplica la transformacion Hadamard en linea sobre las activaciones, lo que explica la perdida de throughput frente a la version sin rotacion.

## Capacidades

- Generacion de texto y conversacion multi-turno, heredadas del modelo base LFM3-1.7B.
- Razonamiento y respuesta a preguntas de cultura general (evaluado en arc_challenge, arc_easy, hellaswag, winogrande y mmlu).
- Capacidades multilingues: no disponible en la informacion proporcionada (el vocabulario de 128.000 tokens sugiere cobertura amplia, pero no se documenta).
- Tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades especiales (vision, audio, thinking mode): no disponible en la informacion proporcionada.
- Ejecucion en Apple Silicon via MLX con el shim `macaq_model.py`; requiere `trust_remote_code=True`.

## Casos de uso

- Prototipado local en Mac: ejecutar LFM3-1.7B en un Mac con Apple Silicon sin depender de la nube, con un artefacto de 1,3 GB y pico de memoria de 4,41 GB a contexto de 1K, segun las mediciones del autor en un M3 Max de 64 GB.
- Evaluacion de tecnicas de cuantizacion: el checkpoint sirve como referencia reproducible para comparar MACaQ con rotacion de Hadamard frente a cuantizacion weight-only y frente a DWQ, con protocolos de perplejidad y zero-shot documentados.
- Generacion de texto en lote sobre corpus: con 132,6 tok/s de decodificacion y 2.900 tok/s de procesamiento de prompt a contexto de 1K, es viable para tareas de completado y resumen sobre documentos moderados en un solo equipo.
- Investigacion sobre fidelidad de cuantizacion: los datos de KL(ref||q) de 0,1251 y acuerdo top-1 del 82,16% permiten estudiar el impacto de la rotacion ortogonal en la distribucion de salida del modelo.
- Educacion y demos offline: el tamano reducido y la licencia lfm1.0 permiten desplegar demos interactivas en portatiles Apple sin GPU dedicada.
- Base para ajuste fino ligero en MLX: al mantener embeddings y normas en BF16, el checkpoint conserva parte de la precision del modelo base para experimentos de adaptacion de bajo rango en hardware de consumo.

## Benchmarks y rendimiento

Perplejidad en WikiText-2 test, 256 filas x 512 tokens (130.816 tokens), mismo harness para todas las filas:

| Modelo | Perplejidad | Diferencia vs BF16 |
|---|---:|---:|
| BF16 | 30,839 +/- 0,289 | — |
| MACaQ weight-only (historico) | 35,472 +/- 0,336 | +4,63 |
| DWQ de la version 4-bit de Liquid AI | 29,382 +/- 0,262 | −1,46 |
| Este modelo (Hadamard) | 33,732 +/- 0,319 | +2,89 |

Segundo protocolo (8 filas compartidas x 256 tokens, no comparable con la tabla anterior):

| Modelo | PPL | KL(ref\|\|q) | Acuerdo top-1 |
|---|---:|---:|---:|
| MACaQ weight-only | 47,184 | 0,2881 | 73,53% |
| DWQ | 37,049 | 0,1534 | 80,00% |
| Este modelo (Hadamard) | 39,597 | 0,1251 | 82,16% |

Zero-shot, 5 tareas x 400 items identicos, intervalos Wilson 95%:

| Tarea | BF16 | Hadamard | Recuperacion |
|---|---:|---:|---:|
| arc_challenge | 0,2175 [0,180; 0,261] | 0,2100 [0,173; 0,253] | 0,9655 |
| arc_easy | 0,4175 [0,370; 0,466] | 0,3900 [0,343; 0,439] | 0,9341 |
| hellaswag | 0,3800 [0,334; 0,428] | 0,3700 [0,324; 0,418] | 0,9737 |
| winogrande | 0,4800 [0,431; 0,529] | 0,5050 [0,456; 0,554] | 1,0521 |
| mmlu | 0,2975 [0,255; 0,344] | 0,2775 [0,236; 0,323] | 0,9328 |
| Media | — | — | 0,9716 |

El autor indica que ninguna tarea muestra degradacion significativa bajo McNemar pareado exacto (Bonferroni alpha=0,01; p sin corregir mas pequena = 0,16), pero reconoce que el checkpoint no es estadisticamente lossless bajo la regla 0,99.

Rendimiento medido en M3 Max (64 GB), API Python de mlx-lm, 256 tokens generados, calentamiento de 8 tokens, una sola ejecucion por celda:

| Contexto | Modelo | Prompt tok/s | Decode tok/s | Pico GB |
|---|---|---:|---:|---:|
| ~1K | BF16 | 3244,7 | 79,0 | 4,41 |
| ~1K | MACaQ weight-only | 3245,5 | 167,6 | 4,41 |
| ~1K | DWQ | 3245,7 | 167,0 | 4,41 |
| ~1K | Este modelo (Hadamard) | 2900,6 | 132,6 | 4,41 |
| ~8K | BF16 | 3281,6 | 75,4 | 4,95 |
| ~8K | MACaQ weight-only | 3071,9 | 161,6 | 4,95 |
| ~8K | DWQ | 3162,7 | 156,5 | 4,95 |
| ~8K | Este modelo (Hadamard) | 2851,5 | 129,0 | 4,95 |

## Requisitos de hardware

- VRAM/memoria unificada estimada: pico de 4,41 GB a contexto de 1K y 4,95 GB a contexto de 8K, medidos en M3 Max con 64 GB.
- GPU recomendadas: Apple Silicon (M1, M2, M3, M4 y variantes Max/Ultra) con memoria unificada suficiente; el runtime es MLX, no CUDA.
- Cabe en GPU de consumo: si, en cualquier Mac con al menos 8 GB de memoria unificada; el autor no documenta pruebas en equipos de 8 GB.
- Opciones de despliegue: mlx-lm via API Python (unico camino funcional segun el autor); la CLI `mlx_lm.generate --trust-remote-code` falla con `KeyError: 'conv'` por la configuracion de rope hibrida de LFM3. No se documenta soporte en vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 132,6 tok/s de decodificacion y 2.900,6 tok/s de prompt a contexto de 1K; 129,0 tok/s y 2.851,5 tok/s a contexto de 8K. La transformacion en linea cuesta aproximadamente un 21% del throughput de decodificacion frente a la MACaQ weight-only.
- Carga obligatoria con `trust_remote_code=True`; sin ello la carga falla de forma explicita.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Perplejidad WikiText-2 | Licencia | Formato / runtime |
|---|---|---|---|---|---|
| Este modelo (LFM3-1.7B Hadamard MACaQ) | 1,7B | no disponible | 33,732 | lfm1.0 | MLX safetensors, shim propio |
| MACaQ weight-only (historico, mismo repo) | 1,7B | no disponible | 35,472 | lfm1.0 | MLX safetensors |
| DWQ de Liquid AI 4-bit | 1,7B | no disponible | 29,382 | lfm1.0 | MLX |
| LFM3-1.7B BF16 (base) | 1,7B | no disponible | 30,839 | lfm1.0 | safetensors BF16 |

La comparacion se limita a variantes del mismo modelo base porque la informacion proporcionada no incluye otros modelos de 1,7B comparables en la misma categoria.

## Limitaciones y advertencias

- Perdida de fidelidad medible: +2,89 de perplejidad frente a BF16 en WikiText-2 y recuperacion media de 0,9716 en zero-shot; el autor no lo considera estadisticamente lossless bajo la regla 0,99.
- Menor throughput que la cuantizacion weight-only anterior: 132,6 frente a 167,6 tok/s de decodificacion a contexto de 1K, por la transformacion Hadamard en linea.
- Artefacto un 42% mas grande que la MACaQ weight-only (1,305 GB frente a 0,919 GB) porque embeddings y normas permanecen en BF16.
- Requiere `trust_remote_code=True` y ejecuta codigo personalizado (`macaq_model.py`) del autor del checkpoint; implica riesgo de seguridad y de mantenimiento.
- La CLI de mlx-lm falla con LFM3 en la version probada (0.32.2) por la configuracion de rope hibrida; solo la API Python es funcional.
- Solo compatible con MLX; no hay pesos GGUF ni soporte documentado para vLLM, llama.cpp, Ollama o TGI.
- Licencia lfm1.0 de Liquid AI: revisar las condiciones de uso comercial en el enlace de licencia del modelo base antes de desplegar en produccion.
- Idiomas soportados no documentados; el comportamiento multilingue no esta verificado.
- Riesgo de alucinacion y sesgos: no documentados en la informacion proporcionada; se heredan del modelo base LFM3-1.7B.
- El repositorio cambio de contenido el 2026-11-30 manteniendo el mismo ID, lo que puede romper pipelines que descargaban la version anterior.

## Enlaces

- Checkpoint en Hugging Face: https://huggingface.co/hermitdave/LFM3-1.7B-MLX-MACaQ-R-4.25bpw
- Modelo base: https://huggingface.co/LiquidAI/LFM3-1.7B
- Licencia del modelo base: https://huggingface.co/LiquidAI/LFM3-1.7B/blob/main/LICENSE
- Paper referenciado en los tags: arxiv:2611.10649 (https://arxiv.org/abs/2611.10649)
- Datos de validacion citados en la model card: `validation/zero_shot_4way.json` y `validation/tps.json` (incluidos en el repositorio del checkpoint)
