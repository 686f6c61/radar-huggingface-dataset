# IteraCompute/MiniCPM5-2B-NVFP4

## Resumen

MiniCPM5-2B-NVFP4 es una cuantización en formato NVFP4 (W4A16) del modelo denso openbmb/MiniCPM5-2B, publicada por IteraCompute. Se trata de la primera cuantización NVFP4 basada en `compressed-tensors` de este modelo base en Hugging Face, según el autor. El artefacto reduce el peso en bfloat16 de 4,69 GiB a 2,04 GiB (-56,6 %), lo que permite desplegar el modelo en GPUs de borde o portátiles de 2 a 4 GB.

El modelo base es una arquitectura Transformer densa de 42 capas con GQA (16 cabezas de consulta y 2 de clave/valor), ventana de contexto nativa de 131.072 tokens, vocabulario de 130.560 tokens y embeddings no compartidos. Una de las dimensiones destacadas para el despliegue en producción es el soporte de tool calling y de contexto largo en un modelo de 2B, algo que se conserva tras la cuantización.

La relevancia práctica reside en la compatibilidad con los motores de inferencia que cargan cuantizaciones `compressed-tensors` NVFP4 (vLLM), lo que permite utilizarla en GPUs Ampere, Ada, Hopper y Blackwell. La cuantización protege en BF16 las matrices de embeddings, `lm_head` y las 85 funciones RMSNorm.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (LlamaForCausalLM, tipo `llama`) |
| Parametros totales | ~2B (tamaño nominal; sin dato exacto verificado en la ficha) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 131.072 tokens nativos |
| Tipos de cuantizacion | NVFP4 W4A16 (`compressed-tensors`, `nvfp4-pack-quantized`) |
| Idiomas soportados | inglés (en), chino (zh) |
| Licencia | Apache-2.0 (heredada del modelo base) |
| Formato de pesos | safetensors (1 shard, 2,2 GB de repo) |

Datos arquitectónicos adicionales: `hidden_size=2048`, `intermediate_size=6144`, 16 cabezas de query y 2 de clave/valor (`head_dim=128`), `rope_theta=5.000.000`, 42 capas y vocabulario de 130.560 tokens con embeddings no compartidos.

## Arquitectura y entrenamiento

El modelo base es una arquitectura Transformer densa tipo Llama (`LlamaForCausalLM`), con atención de grupos consulta (GQA) y 42 capas. La versión NVFP4 cuantiza 294 matrices lineales del decodificador (`q/k/v/o`, `gate/up/down`) distribuidas en las 42 capas, con un esquema de doble escala: cuantización E2M1 de grupo 16 con escala de bloque FP8 E4M3 y escala global FP32, y activaciones en 16 bits (W4A16). Los embeddings de entrada (130.560 tokens), `lm_head` y las 85 tensores RMSNorm se mantienen en BF16 nativo.

La cuantización preserva la alineación de escalas entre las proyecciones fusionadas QKV y gate/up, de modo que los cargadores de vLLM (`QKVParallelLinear` y `MergedColumnParallelLinear`) cargan los pesos sin avisos de desajuste de escalas. El autor informa de una SQNR media de reconstrucción de 20,478 dB (mínimo 20,42 dB, RMSE equivalente de 9,46 %) medida sobre 969 tensores de salida frente al modelo base en la revisión `d51d4c66`. No se documenta el proceso de entrenamiento del modelo base (número de tokens, composición del dataset, RLHF/DPO) en la información disponible.

## Capacidades

- Generación de texto en inglés y chino.
- Tool calling y function calling, integrable en pipelines con agentes.
- Ventana de contexto larga de hasta 131.072 tokens nativos.
- Capacidades de razonamiento, código y matemáticas de un modelo denso de 2B (sin benchmarks publicados que lo cuantifiquen).
- Ejecución orientada a borde (`edge-ai`, `on-device`) por su tamaño reducido.
- Compatible con el pipeline `text-generation` de transformers y con TGI/endpoints compatibles.
- No se documentan capacidades de visión, audio ni modo razonamiento (*thinking*).

## Casos de uso

- Asistente en portátil o dispositivo de borde: el modelo cabe en 2-4 GB de VRAM tras la cuantización, lo que permite modelos de chat con tool calling en GPUs como RTX 3050, 4050 o 4060 sin servidor externo.
- Atención al cliente multilingüe en inglés y chino: la ventana de 131.072 tokens permite mantener conversaciones extensas o inyectar documentación larga como contexto sin truncar.
- Generación de código en pipelines de CI/CD: el soporte de tool calling permite integrar el modelo en agentes que llaman a herramientas y ejecutan tareas de extracción o edición de código.
- Procesamiento de documentos largos en memoria: con el contexto nativo y el KV cache reducido, se pueden hacer resúmenes o consultas sobre ficheros extensos en una única pasada en una GPU de 8 GB.
- Prototipado de agentes multi-paso: el bajo coste de memoria permite experimentar con bucles de razonamiento y llamadas a herramientas en máquinas de desarrollo sin GPU de centro de datos.
- Despliegue con vLLM en producción: la cuantización `compressed-tensors` NVFP4 se carga con vLLM en Ampere, Ada, Hopper y Blackwell, facilitando la inferencia con alto throughput y ocupación de memoria reducida.
- Filtrado y clasificación de texto a gran volumen en servidores modestos: el footprint de 2 GB libera VRAM para lotes grandes en GPUs de gama media.

## Benchmarks y rendimiento

El autor no ha publicado resultados de benchmarks (el `model-index` está vacío). Solo se documenta la métrica de reconstrucción de pesos:

| Metrica | Valor |
|---|---|
| SQNR media de reconstruccion | 20,478 dB |
| SQNR minima | 20,42 dB |
| RMSE equivalente | 9,46 % |
| Tensores evaluados | 969 |

No se han publicado resultados de benchmarks (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM para inferencia del modelo: ~2,04 GiB de pesos en NVFP4 más overhead de activaciones y KV cache. Con contexto de 32.768 tokens el consumo total es notablemente menor que en BF16.
- GPU recomendadas: GPUs con soporte de quantización NVFP4 en vLLM (Ampere, Ada, Hopper, Blackwell). El autor indica GPU de borde o portátil de 2-4 GB como objetivo mínimo, y en GPUs de 8 GB hay margen para KV cache de 128K.
- Cabe en GPU de consumo: sí, en GPUs de 2-4 GB como RTX 3050/4050/4060 con el modelo cargado; requiere GPU compatible con el kernel NVFP4 de vLLM.
- Opciones de despliegue: vLLM (`vllm>=0.8.5`, `transformers>=4.53.0`, `compressed-tensors`), con pipeline `text-generation` de transformers. No se documenta soporte directo en llama.cpp ni Ollama para NVFP4.
- Latencia y throughput: no disponible (no hay datos publicados).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `IteraCompute/MiniCPM5-2B-NVFP4` | ~2B | 131.072 | NVFP4 W4A16 (compressed-tensors) | Apache-2.0 | Hugging Face (iteracompute) |
| `IteraCompute/MiniCPM5-2B-MXFP4` | ~2B | 131.072 | MXFP4 (compressed-tensors) | Apache-2.0 | Hugging Face |
| `openbmb/MiniCPM5-2B` (base) | ~2B | 131.072 | BF16 nativo | Apache-2.0 | Hugging Face (openbmb) |

No se dispone de datos de rendimiento comparativo entre estas variantes publicados por el autor, más allá de la SQNR de reconstrucción y del cociente de tamaño (2,04 GiB frente a 4,69 GiB en BF16). No hay comparativa numérica con modelos de otros desarrolladores en la información disponible.

## Limitaciones y advertencias

- Los resultados de benchmarks no están publicados; no se puede garantizar la degradación exacta por tarea tras la cuantización.
- La cuantización NVFP4 depende de kernels específicos en vLLM; el despliegue en otros motores (llama.cpp, Ollama) no está documentado.
- Solo se declaran idiomas inglés y chino; el rendimiento en castellano u otros idiomas no está garantizado.
- Riesgo de alucinación propio de un modelo de 2B en tareas abiertas unresoluble; en usos críticos conviene validación posterior.
- La licencia Apache-2.0 permite uso comercial, pero se deben cumplir las obligaciones de atribución y conservar el aviso de licencia.
- La SQNR de 20,48 dB indica una pérdida de precisión moderada; las tareas de precisión numérica (por ejemplo, matemáticas exactas) pueden verse más afectadas que la generación general.
- Los repositorios tienen 0 descargas y 0 likes en el momento de la ficha; el soporte de la comunidad y la evolución de esta variante son limitados.

## Enlaces

- Hugging Face: https://huggingface.co/IteraCompute/MiniCPM5-2B-NVFP4
- Modelo base: https://huggingface.co/openbmb/MiniCPM5-2B
- Colección NVFP4/MXFP4 de IteraCompute: https://huggingface.co/collections/IteraCompute/nvfp4-and-mxfp4-open-weight-quantizations-6b17b7402d966c3919ccd775
- Edición MXFP4: https://huggingface.co/IteraCompute/MiniCPM5-2B-MXFP4
- Repositorio compressed-tensors: https://github.com/vllm-project/compressed-tensors
- Sitio de IteraCompute: https://iteracompute.com/
- API de IteraCompute: https://iteracompute.com/models/
- Notebook de reproducion en Colab: https://colab.research.google.com/github/IteraCompute/qwen4-35b-a3b-quant/blob/main/notebooks/44_colab_minicpm5_2b_nvfp4_mxfp4.ipynb
