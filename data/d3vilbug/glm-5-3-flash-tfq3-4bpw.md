# d3vilbug/GLM-5.3-Flash-TFQ3-4bpw

## Resumen

GLM-5.3-Flash-TFQ3-4bpw es una cuantizacion de 4 bits por peso (4 bpw) del modelo Z.ai GLM-5.3-Flash, publicada por el usuario d3vilbug. No se trata de un modelo nuevo, sino de una distribucion de pesos comprimidos mediante el formato TFQ3 (TensorFold Quantization v3), desarrollado por ashhart. La particularidad principal es que TFQ3 es un metodo *data-free*: no utiliza texto de calibracion, a diferencia de las cuantizaciones tradicionales tipo GPTQ o EXL3, que dependen de un corpus para ajustar los pesos.

El modelo base es un transformer de tipo mezcla de expertos (MoE) con 288 expertos enrutados por capa en las capas 3 a 44, lo que da un total de 36.288 matrices cuantizadas. El resto de componentes (atencion, expertos compartidos, capas densas, router, embeddings, `lm_head`, capa MTP y torre de vision) se mantiene en el formato FP8 original. El repositorio ocupa 152,3 GB e incluye unicamente los expertos enrutados en 42 ficheros `.tffpw`.

La relevancia de esta ficha es doble: por un lado, documenta una tecnica de cuantizacion sin calibracion que alcanza una divergencia KL de 0,0579 frente al original FP8, con un 92,37% de acuerdo top-1; por otro, advierte de que el modelo no puede ejecutarse de forma autonoma, ya que requiere pesos no incluidos en el repositorio y un runtime especifico (TensorFold) con soporte para TFQ3.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mezcla de expertos) con torre de vision y capa MTP |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | TFQ3 a 4,001 bpw en expertos enrutados; FP8 (e4m3, escalas de bloque 128x128) en el resto |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | `.tffpw` (TFPW v3) para expertos; BF16, MLX 8-bit o `nonmoe.tffpw` para el resto |
| Repositorio | 152,3 GB, 42 ficheros de expertos de 3,376 GiB cada uno + `pw_v3_tables.bin` |
| Modelo base | zai-org/GLM-5.3-Flash, revision `46a050be` |
| Cuantizador | ashhart/TFQ, commit `c584f4a` |

## Arquitectura y entrenamiento

El modelo base GLM-5.3-Flash es un transformer MoE con 288 expertos enrutados por capa en las capas 3 a 44, ademas de expertos compartidos, capas densas, router, embeddings, `lm_head`, una capa MTP (multi-token prediction) y una torre de vision. La cuantizacion afecta exclusivamente a las proyecciones `gate_proj`, `up_proj` y `down_proj` de los expertos enrutados: 36.288 matrices en total, todas a 4,001 bpw sin asignacion mixta de 3/4/5 bits.

TFQ3 es un metodo de cuantizacion *data-free*: no emplea texto de calibracion. El comando utilizado fue `tfq3 <source> --family glm --glm-mode uniform4 --keep-nonmoe-bf16`, que preserva los pesos no-MoE en BF16 (aunque el repositorio solo incluye los expertos, por lo que el resto debe tomarse del modelo original). La inspeccion con `tfq3-inspect` reporta todas las capas como `OK`, con TFPW v3, 288 expertos a 4 bits y una relacion senal-ruido del codificador de 23,33 dB. El error relativo de Frobenius frente a los pesos FP8 es de 0,0681 en `gate_proj`/`up_proj` y 0,0682 en `down_proj`, estable en profundidad (rango 0,0679-0,0682). No se dispone de informacion sobre el entrenamiento original del modelo base (tokens, composicion del dataset, RLHF/DPO).

## Capacidades

- Generacion de texto y conversacion multi-turno (pipeline `text-generation`, tag `conversational`).
- Razonamiento y capacidades propias del modelo base GLM-5.3-Flash, no verificadas de forma independiente en esta cuantizacion.
- Vision: el modelo base incluye torre de vision, aunque esta no se cuantiza y no se incluye en el repositorio.
- Capacidad MoE con 288 expertos enrutados por capa en las capas 3-44.
- Capa MTP (multi-token prediction) presente en el modelo base, no incluida en el repositorio.
- Tool calling y tareas de agente: **no probadas** segun la model card.
- Capacidades multilingues: no disponible.
- Modo thinking: no disponible en la informacion proporcionada.

## Casos de uso

- Investigacion en cuantizacion: el modelo sirve como referencia para evaluar tecnicas *data-free* frente a metodos calibrados (EXL3, GPTQ), comparando KL, acuerdo top-1 y perplejidad sobre el mismo texto.
- Despliegue en Apple Silicon: TensorFold soporta TFQ3 GLM-5.3-Flash de forma nativa en Metal, lo que permite ejecutar el modelo en hardware de Apple con los expertos comprimidos a 4 bits.
- Inferencia en una sola GPU NVIDIA: desde TensorFold v1.3.6 (PR #4986) se puede ejecutar en una unica GPU con aproximadamente 170 GB de memoria, adecuado para nodos con H100 de 80 GB en configuracion multiple o GPUs de gran capacidad.
- Evaluacion de fidelidad de salida: util para reproducir el analisis de divergencia KL con `exllamav3` `eval/model_diff.py` sobre wikitext-2 y validar la calidad de la cuantizacion.
- Prototipado de pipelines MoE comprimidos: permite estudiar el comportamiento de un MoE de 288 expertos con pesos a 4 bits sin necesidad de calibracion.
- Benchmarking de formatos: comparacion directa entre TFQ3 y EXL3 4,0 bpw sobre el mismo checkpoint FP8 para decidir el formato de despliegue.
- No recomendado para produccion con tool calling o agentes hasta que el autor valide esas rutas.

## Benchmarks y rendimiento

Mediciones propias del autor contra el modelo FP8 original, sobre el mismo texto (25 ventanas de 2.048 tokens de wikitext-2 test, streaming capa por capa con `exllamav3` `eval/model_diff.py`):

| Metrica | GLM-5.3-Flash-TFQ3-4bpw | Referencia EXL3 4,0 bpw (mcg) |
|---|---|---|
| Divergencia KL (FP8 → TFQ3) | 0,0579 | 0,0540 |
| Divergencia KL (TFQ3 → FP8) | 0,0608 | no disponible |
| KL por token, mediana / p90 | 0,0119 / 0,1416 | no disponible |
| Acuerdo top-1 | 92,37% | 92,61% |
| Perplejidad TFQ3 / FP8 | 3,245 / 3,169 (+2,4%) | +2,3% |

| Error de pesos (Frobenius relativo) | `gate_proj` / `up_proj` | `down_proj` |
|---|---|---|
| GLM-5.3-Flash-TFQ3-4bpw | 0,0681 | 0,0682 |

Nota: la comparacion con EXL3 es aproximada, ya que ese quant proviene de una fuente FP8 distinta (`dealignai/GLM-5.3-Flash-UNCENSORED-FP8`). Segun el autor, TFQ3 *data-free* queda a un 7% de un quant EXL3 calibrado en esta medida. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: aproximadamente 170 GB de memoria de GPU para ejecucion en CUDA (dato del autor).
- GPU recomendadas: nodos con H100 de 80 GB en configuracion multiple; no se especifica el numero exacto de GPUs necesarias.
- Consumer GPU: no cabe en GPUs de consumo (RTX 4090 de 24 GB, etc.) en esta configuracion.
- Apple Silicon: soportado de forma nativa via TensorFold (Metal), sin cifra de memoria unificada especificada.
- Multi-GPU (TP): **no existe** ruta de tensor parallelism para TFQ3 GLM en la informacion disponible.
- Opciones de despliegue: TensorFold (runtime nativo), version v1.3.6 o superior para CUDA. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Calidad (KL / top-1) |
|---|---|---|---|---|---|
| GLM-5.3-Flash-TFQ3-4bpw | no disponible (MoE 288 expertos) | no disponible | TFQ3 4 bpw | MIT | 0,0579 / 92,37% |
| EXL3 4,0 bpw (mcg) sobre GLM-5.3-Flash | no disponible | no disponible | EXL3 4 bpw | MIT | 0,0540 / 92,61% |
| GLM-5.3-Flash FP8 (original) | no disponible | no disponible | FP8 e4m3 | MIT | referencia (perplejidad 3,169) |

No se dispone de datos de otros modelos comparables de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- El repositorio **solo contiene los expertos enrutados**; los pesos no-expertos (atencion, expertos compartidos, capas densas, router, embeddings, `lm_head`, MTP, torre de vision) deben tomarse del modelo base `zai-org/GLM-5.3-Flash` revision `46a050be` y convertirse a BF16, MLX 8-bit o `nonmoe.tffpw`.
- Requiere un build de TensorFold con soporte TFQ3; no funciona con runtimes estandar (vLLM, llama.cpp, etc.).
- Sin ruta de tensor parallelism: no escala a multi-GPU con TFQ3 GLM.
- Tool calling, tareas de agente y serving en vivo **no han sido probados** por el autor.
- La evaluacion de calidad se limita a fidelidad de salida frente al FP8; no hay benchmarks de tareas.
- La comparacion con EXL3 es aproximada por proceder de un checkpoint FP8 distinto.
- Riesgo de alucinacion y sesgos: no documentados de forma especifica en esta cuantizacion; se heredan del modelo base.
- El modelo es "stock", no uncensored ni abliterated: mantiene el comportamiento de seguridad por defecto de Z.ai.
- Licencia MIT heredada del modelo base, lo que permite uso comercial, pero la responsabilidad sobre el comportamiento del modelo base recae en el usuario.
- Idiomas soportados y longitud de contexto no disponibles en la informacion proporcionada.

## Enlaces

- Hugging Face: https://huggingface.co/d3vilbug/GLM-5.3-Flash-TFQ3-4bpw
- Modelo base: https://huggingface.co/zai-org/GLM-5.3-Flash
- Licencia del modelo base: https://huggingface.co/zai-org/GLM-5.3-Flash/blob/main/LICENSE
- Cuantizador TFQ: https://github.com/ashhart/TFQ
- Runtime TensorFold: https://github.com/ashhart/TensorFold
- PR de soporte CUDA: https://github.com/ashhart/TensorFold/pull/4986
- Evaluacion exllamav3: https://github.com/turboderp-org/exllamav3
