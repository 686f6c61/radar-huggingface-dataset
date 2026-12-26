# IteraCompute/GLM-4.1V-9B-Thinking-NVFP4

## Resumen

GLM-4.1V-9B-Thinking-NVFP4 es una cuantizacion en formato NVFP4 (W4A16) del modelo multimodal de razonamiento zai-org/GLM-4.1V-9B-Thinking, publicada por IteraCompute. El modelo base combina un Vision Transformer de 24 bloques con un backbone de lenguaje GLM-4-9B de 40 capas y 9.000 millones de parametros en configuracion de thinking, pensado para tareas de razonamiento sobre imagen y texto (image-text-to-text).

La relevancia practica de esta version reside en la reduccion de memoria: los pesos pasan de 19,17 GiB en BF16 a 8,25 GiB (8,86 GB, un 57,0 % menos) repartidos en dos shards, lo que permite cargar el modelo completo, incluido el codificador visual, en una GPU de consumo de 12-16 GB (RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070 o RTX 4080). Se distribuye como safetensors con `compressed-tensors` y esta orientada a despliegue con vLLM en arquitecturas Ampere, Ada, Hopper y Blackwell.

La cuantizacion es selectiva: solo se cuantizan las 240 matrices lineales del decodificador (4,27 GiB empaquetados en 40 capas), mientras que el Vision Encoder completo, el downsampler/merger, `embed_tokens`, `lm_head`, las LayerNorms y los sesgos de atencion se conservan en BF16 nativo. La licencia MIT se hereda del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VLM `Glm4vForConditionalGeneration` (`glm4v`): Vision Transformer de 24 bloques (`hidden_size=1536`, `out_hidden_size=4096`) + backbone de lenguaje GLM-4-9B de 40 capas (`hidden_size=4096`, `intermediate_size=13696`, `vocab_size=151.552`, GQA 32/2 cabezas) |
| Parametros totales | No disponible de forma verificada; el autor indica el recuento sin verificar y recomienda no inferir tamano de pesos a partir del identificador 9B |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | 32.768 tokens en la configuracion de ejemplo de vLLM (`--max-model-len 32768`) |
| Tipos de cuantizacion | NVFP4 (E2M1) de dos niveles, grupo 16, escala de bloque FP8 E4M3 y escala global FP32, esquema W4A16 Marlin/Blackwell; vision y modulos criticos en BF16 |
| Idiomas soportados | en, zh |
| Licencia | MIT |
| Formato de pesos | safetensors con `compressed-tensors` (`nvfp4-pack-quantized`), 2 shards, 8,9 GB de repositorio |

## Arquitectura y entrenamiento

La arquitectura es la del modelo upstream GLM-4.1V-9B-Thinking (arXiv:2507.01006), un vision-language model de tipo transformer con un codificador visual de 24 bloques y un decodificador de lenguaje GLM-4-9B de 40 capas, atencion GQA con 32 cabezas de consulta y 2 de clave/valor, y un vocabulario de 151.552 tokens. El pipeline combina el parcheado y la proyeccion de la imagen con un modulo de downsample y merger espacial antes de alimentar el backbone de lenguaje en modo thinking.

El trabajo de IteraCompute no modifica el entrenamiento, sino la representacion numerica: cuantiza 240 matrices lineales (`q_proj`, `k_proj`, `v_proj`, `o_proj`, `gate_up_proj` fusionado y `down_proj`) en NVFP4 con escala por grupo de 16 y escala global por tensor. `q_proj`, `k_proj` y `v_proj` comparten una unica `weight_global_scale` por capa para alinearse con `QKVParallelLinear` de vLLM; `gate_up_proj` se conserva tal cual viene fusionado del upstream. Las normas, sesgos, embeddings y el cabezal de salida permanecen en BF16. El autor reporta una SQNR de reconstruccion de pesos de 20,453 dB de media (minimo 20,37 dB, RMSE equivalente del 9,49 %) medida sobre 1.184 tensores de salida frente a la revision `3c1471e5` del modelo original, con comprobacion de ausencia de NaN/Inf y divisibilidad por grupo 16.

No hay informacion disponible sobre el dataset de entrenamiento, el numero de tokens, la composicion de datos ni si el modelo base uso RLHF o DPO.

## Capacidades

- Razonamiento multimodal sobre imagen y texto: graficos, capturas de interfaz, OCR y diagramas cientificos, con el codificador visual intacto en BF16.
- Modo thinking: el modelo genera una cadena de razonamiento antes de la respuesta final; la model card no detalla el manejo de las etiquetas think.
- Comprension y generacion de texto multilingue en ingles y chino.
- Descripcion de imagenes y respuesta a preguntas visuales en conversaciones multi-turno.
- Integracion con `transformers` (`pipeline: image-text-to-text`) y servicio con vLLM.
- No se documenta soporte explicito de tool calling, function calling, agentes multi-paso, audio o generacion de video.

## Casos de uso

- Atencion al cliente con soporte visual: el cliente envia una captura de un error o de un recibo y el modelo razona sobre la imagen con hasta 32.768 tokens de contexto mapeados al historial multi-turno.
- Extraccion de informacion de documentos: procesado de facturas, formularios e informes escaneados usando OCR y el merger espacial en BF16, con salida estructurada generada en texto.
- Analisis de graficos y cuadros de mando: interpretacion de series y etiquetas en imagenes para resumir tendencias en informes automaticos.
- Asistencia a desarrolladores sobre capturas de interfaz: diagnostico de errores en pantalla y sugerencia de correcciones a partir de la imagen y el contexto textual.
- Modelo local de vision para privacidad: despliegue en una RTX 3060 de 12 GB dentro de la red del usuario, sin enviar imagenes a APIs externas.
- Evaluacion comparativa de cuantizaciones: uso como referencia NVFP4 frente a la variante MXFP4 del mismo autor o al BF16 original para medir perdida de calidad en tareas de razonamiento visual.

## Benchmarks y rendimiento

El campo `model-index` de la model card declara una entrada para GLM-4.1V-9B-Thinking-NVFP4 con la lista de resultados vacia, y no se han publicado resultados de benchmarks en la informacion disponible.

La unica metrica publicada es la fidelidad de la cuantizacion, no el rendimiento en tareas:

| Metrica | Valor |
|---|---|
| SQNR de reconstruccion de pesos (media) | 20,453 dB |
| SQNR minimo | 20,37 dB |
| RMSE equivalente | 9,49 % |
| Tensores evaluados | 1.184 |
| Referencia | zai-org/GLM-4.1V-9B-Thinking @ 3c1471e5 (BF16) |

## Requisitos de hardware

- Peso en disco: 8,25 GiB (8,86 GB) frente a 19,17 GiB (20,59 GB) del BF16 upstream, una reduccion del 57,0 %.
- VRAM objetivo: el autor indica que encaja en una GPU de consumo de 12-16 GB; con `--gpu-memory-utilization 0.90` y `--max-model-len 32768` hay que dejar margen para la cache KV, cuya VRAM exacta no se documenta.
- GPU compatibles: familias Ampere, Ada, Hopper y Blackwell en vLLM por el soporte de W4A16 Marlin/NVFP4. En consumo, el autor cita RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070 y RTX 4080.
- Despliegue: vLLM >= 0.8.5 con `transformers >= 4.53.0` y `compressed-tensors`. No se confirma disponibilidad de GGUF ni soporte para llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponible.

Fragmento de arranque indicado por el autor:

```bash
pip install -U "vllm>=0.8.5" "transformers>=4.53.0" compressed-tensors

vllm serve IteraCompute/GLM-4.1V-9B-Thinking-NVFP4 \
  --dtype bfloat16 \
  --max-model-len 32768 \
  --gpu-memory-utilization 0.90
```

## Comparativa con modelos similares

| Modelo | Tipo | Contexto | Licencia | Formato | Observaciones |
|---|---|---|---|---|---|
| GLM-4.1V-9B-Thinking-NVFP4 (esta ficha) | VLM de razonamiento, 9B | 32.768 tokens (configuracion de ejemplo) | MIT | safetensors NVFP4 W4A16 | 8,25 GiB; vision en BF16; orientado a vLLM |
| zai-org/GLM-4.1V-9B-Thinking (upstream) | VLM de razonamiento, 9B | 32.768 tokens (configuracion de ejemplo) | MIT | safetensors BF16 | 19,17 GiB; requiere GPU de 24 GB |
| zai-org/GLM-4-9B-0414 (backbone) | LLM de texto, 9B | no disponible | MIT | safetensors BF16 | Sin capacidad visual |
| IteraCompute/GLM-4.1V-9B-Thinking-MXFP4 | VLM de razonamiento, 9B | no disponible | MIT | safetensors MXFP4 | Alternativa OCP MXFP4 del mismo autor |

No hay datos publicados de benchmarks para comparar el rendimiento efectivo entre el NVFP4 y el BF16 original.

## Limitaciones y advertencias

- No existe evaluacion publicada de tareas (MMLU, HumanEval, GSM8K u otras) para esta cuantizacion; la unica garantia documentada es la SQNR de reconstruccion de pesos (20,45 dB), que no implica equivalencia funcional con el BF16.
- La cuantizacion W4A16 exige kernels compatibles en vLLM; no se documenta funcionamiento en otros motores de inferencia, por lo que no es desplegable en llama.cpp, Ollama o TGI segun la informacion disponible.
- Cobertura de idiomas limitada a ingles y chino; no se garantiza calidad en castellano.
- El recuento de parametros es no verificado y el autor del repositorio advierte de que no debe inferirse el tamano de los pesos ni la VRAM a partir del identificador del modelo.
- Sesgos conocidos: no disponible.
- Riesgo de alucinacion: no disponible de forma especifica, si bien el modo thinking no elimina las alucinaciones propias de los modelos de lenguaje.
- Licencia MIT heredada: permisiva para uso comercial, pero hereda las condiciones del modelo upstream.
- La longitud de contexto de 32.768 tokens corresponde a la configuracion de ejemplo de vLLM; el contexto maximo nativo del modelo base no se detalla en la informacion disponible.
- Repositorio recien creado (0 descargas, 0 me gusta en el momento de la consulta); soporte comunitario no contrastado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/IteraCompute/GLM-4.1V-9B-Thinking-NVFP4
- Modelo base upstream: https://huggingface.co/zai-org/GLM-4.1V-9B-Thinking
- Backbone de texto: https://huggingface.co/zai-org/GLM-4-9B-0414
- Variante MXFP4 del mismo autor: https://huggingface.co/IteraCompute/GLM-4.1V-9B-Thinking-MXFP4
- Coleccion de cuantizaciones FP4/FP8 de IteraCompute: https://huggingface.co/collections/IteraCompute/nvfp4-and-mxfp4-open-weight-quantizations-6b17b7402d966c3919ccd775
- Pagina de modelos de IteraCompute: https://iteracompute.com/models/
- Repositorio de compressed-tensors: https://github.com/vllm-project/compressed-tensors
- Paper de referencia (arXiv:2507.01006): https://arxiv.org/abs/2507.01006
- Notebook de reproduccion en Colab: https://colab.research.google.com/github/IteraCompute/qwen4-35b-a3b-quant/blob/main/notebooks/42_colab_glm_4_1v_9b_thinking_nvfp4_mxfp4.ipynb
