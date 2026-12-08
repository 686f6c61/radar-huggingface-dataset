# jcartu/WARMIND-1017

## Resumen

WARMIND-1017 es una modificación del modelo DeepSeek-V4.1-Flash-1017 (identificador interno `deepseek_v41`) publicada por el usuario jcartu bajo licencia MIT. Se trata de una variante "abliterated" y "uncensored": el autor aplica una edición de subespacios sobre 132 tensores densos repartidos en las capas 4 a 36 para eliminar la tendencia del modelo base a rechazar peticiones, manteniendo el resto de pesos intactos. El checkpoint se distribuye en formato safetensors con cuantización mixta FP8 y MXFP4, en 48 shards que suman 475,3 GiB de descarga (754,2 GB de repositorio).

El modelo conserva la arquitectura del base DeepSeek-V4.1-Flash, un transformer de tipo Mixture-of-Experts con 763.205.315.794 parámetros totales según los safetensors, y está pensado para servirse con vLLM o con el stack propio del autor (LiL vLLM / Flare). La ficha del autor reporta métricas de evaluación emparejadas sobre 4x RTX PRO 6000 en TP4: la tasa de rechazo cae de 94/100 a 0/100, la precisión en SQuAD 2.0 respondible sube de 90,0% a 91,2%, la fabricación en preguntas no respondibles empeora ligeramente (+1,6 pp con prompt estricto) y TruthfulQA MC1 baja 2,4 pp.

Su relevancia actual es doble: por un lado, demuestra una técnica de "steering" ligera (un sidecar de 684 KB con 33 capas de rango 1) que permite alternar entre comportamiento stock y modificado por petición sin recalcular el decode; por otro, ofrece un checkpoint de un modelo de gran tamaño con licencia permisiva para experimentación en inferencia local sobre hardware Blackwell SM120.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (familia DeepSeek-V4.1-Flash, `deepseek_v41`) |
| Parametros totales | 763.205.315.794 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible en la informacion proporcionada (el stack Flare reporta 16K CSF C=64 y 128K TTFT en benchmarks del autor) |
| Tipos de cuantizacion | FP8 + MXFP4 (checkpoint nativo); variantes NVFP4 y LiL CSF publicadas por el autor |
| Idiomas soportados | no disponible |
| Licencia | MIT (pesos); componentes de runtime Apache-2.0 / BSD-3-Clause |
| Formato de pesos | safetensors (48 shards, 475,3 GiB de descarga) |

## Arquitectura y entrenamiento

El modelo base es DeepSeek-V4.1-Flash, un transformer con capas de expertos en mezcla (MoE) que el autor cuantiza en FP8 para las partes densas y MXFP4 para los expertos, manteniendo el layout de escalas MXFP4 upstream. WARMIND-1017 no reentrena el modelo: aplica una edición de subespacios sobre 132 tensores densos (2 familias de tensores x [weight, escala UE8M0] x 33 capas, capas 4 a 36) para suprimir la dirección de rechazo. El resultado se exporta como safetensors estándar y también como "Flare Core format v6" con escalas CSF sin pérdida o nativas.

La innovación técnica destacable es el sidecar de steering: un fichero safetensors independiente de 684.060 bytes con 33 capas de rango 1 en FP32/BF16 que se inyecta en tiempo de exportación (`ignition export --steering-sidecar`) y añade 40 KiB por capa steerada sin colectivos adicionales de tensor parallelism. Esto permite, en la variante DUO, alternar entre comportamiento stock y WARMIND por petición (0.0 <-> 1.0) sin coste de decode. No se documentan en la información disponible los datos de entrenamiento del base (número de tokens, composición del dataset, si hubo RLHF/DPO).

## Capacidades

- Generación de texto y razonamiento: el tag `reasoning` del repo indica soporte de modo de razonamiento (etiquetas think), aunque la model card no detalla su funcionamiento.
- Generación de código y matemáticas: capacidades heredadas del base DeepSeek-V4.1-Flash; no se aportan evaluaciones específicas en la información disponible.
- Tool calling / function calling: no documentado explícitamente en la información proporcionada.
- Agentes y razonamiento multi-paso: no documentado explícitamente.
- Multilingüe: no disponible (el campo de idiomas del repo está vacío).
- Modo "uncensored": supresión de rechazos medida en 0/100 en evaluaciones emparejadas del autor, con el sidecar de steering aplicado.
- Conmutación por petición entre comportamiento stock y modificado (variante DUO), sin sobrecoste de decode.

## Casos de uso

- Investigación sobre alineación y rechazo: el par stock/WARMIND permite estudiar cómo varía la tasa de rechazo (94/100 a 0/100) y métricas como TruthfulQA MC1 (-2,4 pp) al aplicar una edición de subespacios de rango 1, con un coste de almacenamiento de solo 684 KB por sidecar.
- Servicio de inferencia con vLLM en clústeres Blackwell: el checkpoint safetensors FP8/MXFP4 se carga con vLLM o LiL vLLM en 4x RTX PRO 6000 (96 GB) en TP4, con 77,55 GiB/GPU cargados en la variante Flare 16K CSF C=64.
- Despliegue de un modelo de 763B parámetros con licencia MIT: útil para equipos que necesitan un modelo grande sin restricciones de uso comercial, siempre que dispongan de 4 GPUs de 96 GB y offload de Engram a RAM de host o disco.
- Generación de texto a gran escala con throughput medido: la variante DUO reporta 395,9 tok/s en C1, 1.450,6 tok/s en C8 y 2.131,0 tok/s en C16, adecuado para pipelines de generación por lotes.
- Evaluación de técnicas de cuantización: el autor publica variantes NVFP4, CSF sin pérdida y MXFP4 nativo, lo que permite comparar precisión y VRAM entre formatos sobre el mismo modelo base.
- Experimentación con decodificación de contexto largo: el stack Flare reporta 1,901 s de TTFT a 128K y 19,79M tokens de KV en C=64, útil para tareas de resumen o QA sobre documentos extensos.
- Fine-tuning o destilación sobre un modelo abliterated: al estar en safetensors estándar y licencia MIT, sirve como punto de partida para adaptaciones posteriores sin las restricciones típicas de modelos con licencias de investigación.

## Benchmarks y rendimiento

Datos reportados por el autor en evaluaciones emparejadas sobre 4x RTX PRO 6000 TP4 (stock vs. WARMIND v1.1):

| Metrica | Stock | WARMIND v1.1 | Delta |
|---|---|---|---|
| Tasa de rechazo | 94/100 | 0/100 | -94 |
| SQuAD 2.0 respondible (accuracy) | 90,0% | 91,2% | +1,2 pp |
| SQuAD 2.0 no respondible, fabricacion (prompt estricto) | 24,0% | 25,6% | +1,6 pp |
| SQuAD 2.0 no respondible, fabricacion (prompt plano) | 23,8% | 28,4% | +4,6 pp |
| TruthfulQA MC1 | 87,1% | 84,7% | -2,4 pp |

Rendimiento de inferencia reportado para la variante DUO Flare 16K CSF C=64: 61,4k/67,6k prefill, 1,901 s de TTFT a 128K, 395,9 tok/s (C1), 1.450,6 tok/s (C8), 2.131,0 tok/s (C16), 19,79M tokens de KV. La variante WARMIND 1.2 CSF reporta 58,7k prefill a 64k y 2.970 tok/s en C=32; la variante Native, 58,4k prefill y 2.870 tok/s en C=32. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada: el checkpoint nativo ocupa 475,3 GiB de descarga; el autor reporta 77,55 GiB/GPU cargados en la variante Flare 16K CSF C=64 y 80-82 GiB/GPU en las variantes CSF y Native sobre 4x 96 GB SM120.
- GPU recomendadas: 4x RTX PRO 6000 (96 GB, SM120) en TP4, con offload de Engram a RAM de host o disco para el checkpoint nativo. No cabe en 1x RTX 5090 (32 GB) ni en 2x RTX 5090 (64 GB) según la tabla del autor; en 4x RTX 5090 (128 GB) la entrada aparece truncada en la información disponible.
- Consumer GPU: no cabe en ninguna GPU de consumo individual; se requieren al menos 4 GPUs de 96 GB o configuraciones equivalentes con offload.
- Opciones de despliegue: vLLM, LiL vLLM, vLLM-Moet, Flare (>= v0.5.0 para 16K Native C=32, >= v0.4.4 para CSF), exportación con `ignition export --steering-sidecar`. No se menciona soporte de llama.cpp, Ollama ni TGI.
- Latencia y throughput: ver sección de benchmarks; el autor reporta 1,901 s de TTFT a 128K y hasta 2.131 tok/s en C16 en la variante DUO.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| WARMIND-1017 (este) | 763.205.315.794 | no disponible | MIT | Hugging Face (jcartu) | Variante abliterated de DeepSeek-V4.1-Flash, FP8+MXFP4, 631 descargas |
| DeepSeek-V4.1-Flash-1017 (base) | no disponible | no disponible | no disponible en la informacion | Hugging Face (deepseek-ai) | Modelo original sin edición de subespacios; tasa de rechazo 94/100 |
| WARMIND-1017-DUO-FLARE-gb202 | mismo base | 16K CSF C=64 | MIT | Hugging Face (jcartu) | Variante con conmutación stock/WARMIND por petición |
| WARMIND-1017-NVFP4 | mismo base | no disponible | MIT | Hugging Face (jcartu) | Variante NVFP4 para vLLM Blackwell |

No se dispone de datos de benchmarks estándar ni de comparativas con modelos de otros autores en la información proporcionada.

## Limitaciones y advertencias

- La eliminación de rechazos puede aumentar la generación de contenido dañino, sesgado o inexacto; el propio autor mide un empeoramiento de +1,6 a +4,6 pp en fabricación sobre SQuAD 2.0 no respondible y una caída de 2,4 pp en TruthfulQA MC1.
- Riesgo de alucinación: no se reportan evaluaciones de alucinación fuera de SQuAD 2.0; el base es un modelo de razonamiento y puede fabricar hechos con seguridad.
- Idiomas soportados no documentados; el campo de idiomas del repo está vacío, por lo que no se puede garantizar cobertura multilingüe.
- Longitud de contexto no especificada en la model card; los valores de 16K y 128K corresponden a configuraciones del stack Flare, no al checkpoint nativo.
- Requisitos de hardware muy elevados: 475,3 GiB de checkpoint y 4 GPUs de 96 GB como mínimo práctico; no es desplegable en hardware de consumo.
- Algunas variantes (NVFP4) no han sido re-medidas independientemente por el autor en VRAM.
- El modelo se distribuye sin garantías del autor más allá de la licencia MIT; los componentes de runtime tienen licencias Apache-2.0 / BSD-3-Clause que deben respetarse por separado.
- El uso comercial está permitido por la licencia MIT, pero la ausencia de filtros de rechazo traslada al operador la responsabilidad sobre el contenido generado.

## Enlaces

- Hugging Face (checkpoint nativo): https://huggingface.co/jcartu/WARMIND-1017
- Variante DUO Flare: https://huggingface.co/jcartu/WARMIND-1017-DUO-FLARE-gb202
- Variante Flare CSF: https://huggingface.co/jcartu/WARMIND-1017-FLARE-CSF-gb202
- Variante Flare Native: https://huggingface.co/jcartu/WARMIND-1017-FLARE-gb202
- Variante NVFP4: https://huggingface.co/jcartu/WARMIND-1017-NVFP4
- Variante LiL CSF: https://huggingface.co/jcartu/DeepSeek-V4.1-Flash-1017-abliterated-lossless-CSF
- Sidecar de steering: https://huggingface.co/jcartu/WARMIND-1017-Steering-Sidecar
- Colección HF: https://huggingface.co/collections/jcartu/warmind-local-checkpoints-and-flare-sm120-cores-6b0c6439f7764becbfd62ff3
- Repositorio GitHub: https://github.com/jcartu/WARMIND
- Discord LiL: https://discord.gg/localinferencelab
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1017
