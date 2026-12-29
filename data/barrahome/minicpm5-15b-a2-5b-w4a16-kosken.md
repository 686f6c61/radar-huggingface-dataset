# BarraHome/MiniCPM5-15B-A2.5B-W4A16-Kosken

## Resumen

MiniCPM5-15B-A2.5B-W4A16-Kosken es una version cuantizada del modelo MiniCPM5-15B-A2.5B de OpenBMB, publicada por BarraHome el 29 de diciembre de 2026. Se trata de un checkpoint mixto INT4/INT8 empaquetado en formato compressed-tensors (`pack-quantized`) y optimizado para servir en vLLM sobre GPUs AMD de arquitectura RDNA4 (gfx1201), con pruebas realizadas en una Radeon AI PRO R9700. La cuantizacion reduce el tamano en disco de 30,0 GB (BF16) a 8,7 GB, con una perdida media de NLL por token de solo el 1,5 % sobre textos que no forman parte del conjunto de calibracion.

El modelo base es un MoE de la familia MiniCPM5: 15B parametros totales con 2,5B activos por token y 27 capas de expertos enrutados. La relevancia de este checkpoint es practica: permite ejecutar un MoE de este tamano en una unica GPU consumer/prosumer de 32 GB (R9700) con vLLM y ROCm, dejando ademas margen de memoria para el contexto y el cache KV (el autor recomienda `--gpu-memory-utilization 0.5`). Incluye configuracion de tool calling (`--tool-call-parser minicpm5`) y de parser de razonamiento (`--reasoning-parser qwen3`).

No se han publicado evaluaciones de calidad mediante benchmarks estandar; el autor reporta unicamente perdida NLL, tamano, latencia y la configuracion exacta de vLLM utilizada. El uso comercial esta permitido bajo Apache-2.0, igual que el modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (mixture of experts) tipo transformer, `minicpm5_moe`; 27 capas con 160 expertos enrutados cada una, expertos compartidos, MLP denso en capa 0 |
| Parametros totales | 15B (segun nombre del modelo base; no verificado) |
| Parametros activos | 2,5B (segun nombre del modelo base; no verificado) |
| Longitud de contexto | No especificada para este checkpoint; la receta de despliegue del autor usa `--max-model-len 16384` |
| Tipos de cuantizacion | Mixta: expertos enrutados INT4 (group 128, simetrica, AutoRound, 200 iteraciones); atencion q/k/v/o, expertos compartidos, MLP denso de capa 0 y `lm_head` en INT8 por canal; routers, normas y embedding sin cuantizar. Formato compressed-tensors `pack-quantized` (etiqueta W4A16) |
| Idiomas soportados | Ingles y chino (etiquetados `en`, `zh`) |
| Licencia | Apache-2.0 (heredada del modelo base) |
| Formato de pesos | safetensors (compressed-tensors `pack-quantized`); libreria declarada: vLLM |

## Arquitectura y entrenamiento

El modelo base MiniCPM5-15B-A2.5B es un transformer MoE de 27 capas con 160 expertos enrutados por capa, expertos compartidos y un MLP denso en la capa 0, con un router para seleccion de expertos. Este checkpoint no modifica la arquitectura: aplica cuantizacion post-entrenamiento con AutoRound 0.17.0 (sobre transformers 5.27.0) partiendo de los pesos BF16 originales. La calibracion uso 128 muestras de 2048 tokens procedentes de NeelNanda/pile-10k, con 200 iteraciones y un tiempo de ejecucion de 55 minutos en una sola R9700.

La eleccion de precision es deliberada: los expertos enrutados, que solo movilizan 2,5B parametros activos, se cuantizan a INT4, mientras que las capas de atencion (q/k/v/o), los expertos compartidos, el MLP denso de la capa 0 y el `lm_head` se mantienen en INT8, elementos que se leen en cada token. Routers, normas y embedding conservan el formato original. Un script posterior (`finish_minicpm5.py`) verifica cada peso frente al original y corrige el nombre del `lm_head` en la configuracion de cuantizacion. No se dispone de informacion sobre el entrenamiento original del modelo base (tokens, composicion del dataset, RLHF/DPO), ya que no aparece en la documentacion proporcionada.

## Capacidades

- Generacion de texto conversacional en ingles y chino.
- Razonamiento con modo de pensamiento: la receta de vLLM incluye `--reasoning-parser qwen3`, lo que indica que el modelo emite etiquetas think procesables por el servidor.
- Soporte de tool calling y function calling: `--enable-auto-tool-choice` y `--tool-call-parser minicpm5`. El autor indica que esta funcionalidad no fue probada en este checkpoint.
- Uso como modelo de agentes y razonamiento multi-paso: compatible con decodificacion especulativa mediante el modelo borrador MiniCPM5-15B-A2.5B-DSpark (no probado).
- Capacidades multilingues limitadas a los idiomas etiquetados (en, zh); no hay soporte declarado de otros idiomas.
- No se documentan capacidades de vision, audio ni modalidades adicionales.

## Casos de uso

- Despliegue economico de un MoE de 15B en hardware AMD: el checkpoint cabe en una Radeon AI PRO R9700 (8,27 GiB en VRAM de pesos) con vLLM 0.36.0rc1.dev879 ROCm y `--gpu-memory-utilization 0.5`, lo que permite dedicar el 50 % restante al cache KV y al contexto.
- Asistente conversacional en ingles o chino: el modelo ha sido disenado para text-generation conversacional y mantiene baja perdida NLL en ingles (2,3291 en BF16, 2,3534 cuantizado) y chino/espanol (2,2809 y 2,3199), indicador de capacidad multilingue extendida mas alla de los idiomas declarados.
- Generacion y explicacion de codigo en Python y Go: el autor evalúa la perdida NLL sobre 6725 tokens de Python y 8154 de Go con degradacion minima (0,6416 a 0,6541 y 0,7766 a 0,7902 respectivamente), lo que justifica su uso en tareas de asistente de codigo.
- Integracion en pipelines con tool calling: aunque el autor no lo ha probado, la configuracion incluye el parser `minicpm5` de vLLM, lo que permite exponer el modelo detras de una API OpenAI-compatible con herramientas.
- Prototipado de agentes con decodificacion especulativa: combinado con MiniCPM5-15B-A2.5B-DSpark como modelo borrador, el checkpoint puede acelerar la generacion en entornos vLLM; el rendimiento real en esta configuracion no esta reportado.
- Razonamiento con trazo explicito: el parser de razonamiento `qwen3` permite extraer los pensamientos intermedios del modelo, util para depuracion o pipelines de verificacion.
- Evaluacion de cuantizacion en ROCm/RDNA4: los scripts `quantize_minicpm5.py` y `finish_minicpm5.py` y la configuracion exacta de vLLM sirven como receta reproducible para cuantizar otros MoE de la familia MiniCPM en GPUs AMD.

## Benchmarks y rendimiento

El autor no publica resultados de MMLU, HumanEval, GSM8K ni benchmarks estandar. La unica tabla cuantitativa disponible es la perdida NLL media por token sobre textos fuera del conjunto de calibracion:

| Metrica | BF16 original | Checkpoint cuantizado | Delta |
|---|---|---|---|
| NLL medio por token (26.956 tokens) | 1,4270 | 1,4486 | +1,5 % |
| Documentos en ingles (5.671 tokens) | 2,3291 | 2,3534 | +1,04 % |
| Documentos en espanol (6.406 tokens) | 2,2809 | 2,3199 | +1,71 % |
| Codigo Go (8.154 tokens) | 0,7766 | 0,7902 | +1,75 % |
| Codigo Python (6.725 tokens) | 0,6416 | 0,6541 | +1,95 % |
| Tamano en disco | 30,0 GB | 8,7 GB | -71 % |
| Peso en VRAM | – | 8,27 GiB | – |

Rendimiento medido: 55 tok/s por peticion en decodificacion, modo greedy, sin decodificacion especulativa, en una R9700. No hay datos de throughput con lotes, de tensor parallelism ni de GPUs NVIDIA.

Caveat del autor: el original BF16 se ejecutó en Transformers 5.27.0 con parte de las capas en RAM del sistema, ya que no cabia en vLLM en esa GPU; la comparacion de NLL es por tanto entre entornos de ejecucion distintos, aunque con el mismo numero de tokens.

## Requisitos de hardware

- VRAM para inferencia: 8,27 GiB unicamente para los pesos del checkpoint. La receta del autor reserva el 50 % de la memoria de la GPU (`--gpu-memory-utilization 0.5`), lo que en una R9700 de 32 GB deja aproximadamente 16 GB para cache KV y activaciones.
- GPU recomendadas: AMD Radeon AI PRO R9700 (gfx1201, RDNA4), unica GPU probada. No se han probado otras GPUs AMD ni NVIDIA.
- Cabe en GPU consumer/prosumer AMD RDNA4; no hay datos de compatibilidad con GPUs consumer NVIDIA (requeriria kernels compatibles con compressed-tensors INT4/INT8 y no esta verificado).
- Opciones de despliegue: vLLM 0.36.0rc1.dev879 en ROCm con las opciones `--enable-auto-tool-choice --tool-call-parser minicpm5 --reasoning-parser qwen3 --max-model-len 16384 --max-num-seqs 8`. Es imprescindible `TORCH_COMPILE_DISABLE=1` porque el compilador Triton para AMD se cuelga en la funcion `grouped_topk` (seleccion de expertos).
- Latencia y throughput: 55 tok/s en decodificacion greedy con una peticion concurrente. No hay medidas con batching, con decodificacion especulativa ni con tensor parallelism.
- No se reporta integracion con llama.cpp, Ollama ni TGI; el formato compressed-tensors `pack-quantized` y la libreria `vllm` apuntan a vLLM como unica via de despliegue documentada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento reportado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MiniCPM5-15B-A2.5B-W4A16-Kosken (este) | 15B totales / 2,5B activos | `--max-model-len 16384` en la receta | NLL medio 1,4486; 55 tok/s en R9700 | Apache-2.0 | Hugging Face, safetensors |
| MiniCPM5-15B-A2.5B (BF16 original) | 15B totales / 2,5B activos | no disponible | NLL medio 1,4270; no cabe en vLLM en una R9700 | Apache-2.0 | Hugging Face, 30,0 GB en disco |
| MiniCPM5-15B-A2.5B-DSpark | no disponible | no disponible | no disponible | no disponible | Hugging Face (modelo borrador para decodificacion especulativa) |

No se dispone de informacion sobre otros modelos cuantizados de la familia MiniCPM5 ni de alternativas comparables con datos medidos en la misma configuracion, por lo que la comparativa se limita al modelo base y al borrador oficial.

## Limitaciones y advertencias

- No hay resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros): la unica evidencia de calidad es la diferencia de NLL (+1,5 % media) frente al BF16.
- La cuantizacion es agresiva en los expertos enrutados (INT4 con grupo 128); el impacto en tareas de razonamiento, matematicas o codigo complejo no ha sido medido con metricas de tarea.
- Tool calling, decodificacion especulativa con DSpark, benchmarks de agentes, tensor parallelism y GPUs NVIDIA no estan probados.
- El despliegue en ROCm/RDNA4 requiere `TORCH_COMPILE_DISABLE=1` para evitar un cuelgue del compilador Triton en `grouped_topk`; sin esta variable vLLM no termina el arranque.
- Comparacion de NLL realizada en entornos mixtos (vLLM frente a Transformers 5.27.0 con parte de las capas en RAM), no estrictamente homogenea.
- Idiomas declarados: solo ingles y chino. Aunque hay NLL para documentos en espanol, no se documenta calidad de generacion ni de instrucciones en otros idiomas.
- Riesgo habitual de alucinacion en modelos generativos; no se han publicado evaluaciones al respecto.
- Licencia Apache-2.0 con atribucion a OpenBMB por el modelo base; el usuario debe revisar los terminos de vLLM y ROCm en el despliegue.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica ausencia de validacion por la comunidad.
- No se infiere un tamano de peso o VRAM distinto del reportado por el autor (8,7 GB en disco, 8,27 GiB en VRAM); el recuento de parametros de 15B/2,5B proviene solo del nombre del modelo base y no esta verificado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/BarraHome/MiniCPM5-15B-A2.5B-W4A16-Kosken
- Modelo base: https://huggingface.co/openbmb/MiniCPM5-15B-A2.5B
- Borrador para decodificacion especulativa: https://huggingface.co/openbmb/MiniCPM5-15B-A2.5B-DSpark
- Conjunto de calibracion: https://huggingface.co/datasets/NeelNanda/pile-10k
- Scripts de cuantizacion: carpeta `scripts/` del repositorio (`quantize_minicpm5.py`, `finish_minicpm5.py`)
- AutoRound (proyecto de cuantizacion): no disponible como enlace directo en la informacion proporcionada
- vLLM (documentacion de despliegue ROCm): no disponible como enlace directo en la informacion proporcionada
