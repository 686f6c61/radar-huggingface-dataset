# IteraCompute/MiMo-V2.6-Distill-Qwen-9B-NVFP4

## Resumen

MiMo-V2.6-Distill-Qwen-9B-NVFP4 es una version cuantizada en NVFP4 (formato de 4 bits de punto flotante de NVIDIA) del modelo multimodal XiaomiMiMo/MiMo-V2.6-Distill-Qwen-9B, publicado por IteraCompute. Se trata de un modelo de 9.000 millones de parametros con capacidad de razonamiento de estilo o1 (modo thinking), ventana de contexto de 256K tokens y entrada image-text-to-text, destilado a partir de la familia Qwen. El autor original es Xiaomi (MiMo), mientras que IteraCompute firma esta redistribucion cuantizada.

El problema que resuelve esta variante es de despliegue: el checkpoint original en BF16 ocupa 17,53 GiB (4 shards), lo que exige una GPU de 24 GB. La cuantizacion NVFP4 reduce el artefacto a 8,27 GiB (-52,8%), permitiendo ejecutarlo en una unica GPU de 12 GB (RTX 3060/4070) o 16 GB (RTX 4060 Ti/5070). La cuantizacion se aplica solo a 200 matrices lineales del decodificador, manteniendo en BF16 el codificador visual, las puertas de estado Gated DeltaNet, los embeddings de 248K y el lm_head.

Es relevante porque combina tres elementos poco frecuentes en un modelo de 9B: razonamiento test-time, contexto largo de 256K y multimodalidad, todo bajo licencia MIT y en un formato (compressed-tensors W4A16) compatible con vLLM y kernels Marlin de Ampere, Ada, Hopper y Blackwell.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer hibrido: 32 capas con mezcla de Gated DeltaNet y atencion completa, mas torre de vision de 27 bloques |
| Parametros totales | 9B (segun el nombre del modelo; el recuento de parametros del repo no esta verificado) |
| Parametros activos | No es MoE; no aplica |
| Longitud de contexto | 256K tokens (maximo del modelo base); el ejemplo de despliegue usa 32768 |
| Tipos de cuantizacion | NVFP4 W4A16 (E2M1, grupo 16, escala de bloque FP8 E4M3 + escala global FP32); pesos lineales cuantizados, resto en BF16 |
| Idiomas soportados | Ingles y chino (en, zh) |
| Licencia | MIT (heredada del modelo base) |
| Formato de pesos | safetensors (compressed-tensors, nvfp4-pack-quantized), 2 shards, 8,27 GiB |
| Pipeline | image-text-to-text |
| Libreria | transformers (ejemplo de servicio con vLLM >= 0.8.5) |
| Revision upstream fijada | 4ebd5043501b335f24e4968767f3995ab43e60a4 |

## Arquitectura y entrenamiento

El modelo base es un transformer hibrido de 32 capas que alterna capas Gated DeltaNet (una variante de atencion lineal con estado recurrente) y capas de atencion completa, lo que permite sostener un contexto de 256K tokens con coste subcuadratico en la mayoria de capas. Incluye un codificador visual de 27 bloques (`model.visual.*`), un vocabulario de 248K tokens y 24 puertas de estado Gated DeltaNet con parametros propios (`A_log`, `dt_bias`, `conv1d`, `in_proj_a`, `in_proj_b`). El modelo procede de un proceso de destilacion sobre la familia Qwen (etiqueta `qwen3_5`) con entrenamiento orientado a razonamiento test-time de estilo o1.

La cuantizacion de IteraCompute aplica NVFP4 de dos niveles a 200 matrices lineales del decodificador (3,62 GiB empaquetados), preservando en BF16 4,65 GiB de tensores criticos: la torre de vision completa, las puertas DeltaNet, los embeddings y el lm_head, las QK-norms y las LayerNorms. La reconstruccion de pesos medida da una SQNR media de 20,469 dB (minimo 20,44 dB, RMSE equivalente del 9,47%) sobre 1.160 tensores de salida, verificada con SHA256SUMS y sin valores NaN o Inf. No se dispone de datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se emplearon RLHF o DPO.

## Capacidades

- Generacion de texto con modo de razonamiento extendido (thinking, estilo o1), con etiquetas think en la salida.
- Entrada multimodal image-text-to-text: comprension de imagenes junto con texto mediante la torre de vision de 27 bloques.
- Razonamiento multi-paso y cadenas de pensamiento largas, con ventana de hasta 256K tokens.
- Generacion de codigo y matematicas (capacidad heredada del linaje Qwen, sin benchmarks publicados en esta ficha).
- Conversacion multi-turno en ingles y chino.
- No se documenta soporte explicito de tool calling, function calling ni uso como agente en la informacion disponible.
- No se documentan capacidades de audio ni de salida de imagen.

## Casos de uso

- Razonamiento sobre documentos largos: el contexto de 256K permite analizar contratos, informes o bases de codigo completas en una sola pasada, con el modo thinking para tareas de analisis juridico o financiero.
- Analisis de imagenes en local: al caber en una GPU de 12 GB, permite procesar capturas, diagramas o documentos escaneados en estaciones de trabajo sin conexion a la nube.
- Asistente de programacion en escritorio: el modelo puede integrarse en un IDE o asistente local (el propio autor distribuye IteraBot Desktop) para explicar codigo, revisar parches y razonar sobre errores en repositorios extensos.
- Atencion al cliente bilingue en ingles y chino: conversaciones multi-turno con contexto largo para historiales de cliente, en despliegues con vLLM sobre una sola GPU.
- Generacion de codigo en pipelines internos: servir el modelo con vLLM y exponer una API compatible con OpenAI para tareas de generacion y revision de codigo en CI/CD; el soporte de tool calling no esta documentado, por lo que la integracion con herramientas requeriria validacion previa.
- Prototipado e investigacion en razonamiento test-time: el checkpoint cuantizado permite experimentar con cadenas de pensamiento y decodificacion especulativa en hardware consumer, a coste de una perdida de fidelidad de pesos del 9,47% en RMSE.
- Despliegue en el borde o en portatiles con GPU: el tamano de 8,27 GiB cabe en GPUs de 12 GB, habilitando demos y evaluaciones offline sin infraestructura de datacenter.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El model-index del autor declara una lista de resultados vacia. El unico dato cuantitativo publicado es la fidelidad de la cuantizacion: SQNR media de 20,469 dB (minimo 20,44 dB, RMSE equivalente 9,47%) medida sobre 1.160 tensores de salida frente al checkpoint BF16 original.

## Requisitos de hardware

- VRAM estimada para inferencia: el artefacto de pesos ocupa 8,27 GiB; con cache KV y overhead de runtime, el autor indica como objetivo minimo una GPU de 12 GB (RTX 3060/4070) o 16 GB (RTX 4060 Ti/5070). El modelo BF16 original requiere 24 GB (RTX 4090/L4).
- GPU recomendadas: RTX 3060 12 GB, RTX 4070, RTX 4060 Ti 16 GB, RTX 5070; en datacenter, A100, H100 y GPUs Blackwell, con kernels Marlin para Ampere, Ada, Hopper y Blackwell.
- Cabe en GPU consumer: si, en cualquier GPU con 12 GB o mas de VRAM.
- Opciones de despliegue: vLLM >= 0.8.5 con transformers >= 4.51.0 y compressed-tensors; el formato nvfp4-pack-quantized W4A16 esta pensado para vLLM. No se documenta compatibilidad con llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles. El ejemplo de servicio usa `--max-model-len 32768 --gpu-memory-utilization 0.90 --dtype bfloat16`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Modalidad | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MiMo-V2.6-Distill-Qwen-9B-NVFP4 (este) | 9B | 256K | Texto + imagen | MIT | Hugging Face, 8,27 GiB, vLLM |
| XiaomiMiMo/MiMo-V2.6-Distill-Qwen-9B (BF16) | 9B | 256K | Texto + imagen | MIT | Hugging Face, 17,53 GiB, requiere 24 GB |
| IteraCompute/MiMo-V2.6-Distill-Qwen-9B-MXFP4 | 9B | 256K | Texto + imagen | MIT | Hugging Face (edicion OCP MXFP4) |

No se dispone de datos de rendimiento comparado entre estas variantes ni frente a otros modelos de 9B, por lo que la comparativa se limita a tamano, formato y requisitos de hardware.

## Limitaciones y advertencias

- La cuantizacion NVFP4 introduce una perdida de fidelidad de pesos medible (SQNR 20,469 dB, RMSE 9,47%); el impacto en tareas de razonamiento largo no esta evaluado con benchmarks.
- Riesgo de alucinacion propio de los modelos de razonamiento con cadenas de pensamiento extensas; no se han publicado evaluaciones de fiabilidad.
- Soporte de idiomas limitado a ingles y chino; el rendimiento en castellano no esta documentado.
- El contexto maximo de 256K requiere VRAM adicional para la cache KV; el ejemplo de despliegue lo limita a 32768 tokens.
- No se documenta soporte de tool calling ni de uso agente; validar antes de integrar en pipelines automatizados.
- La licencia MIT heredada permite uso comercial, pero el modelo base es de Xiaomi y esta cuantizacion es una redistribucion de terceros (IteraCompute) sin evaluacion independiente publicada.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; se trata de una publicacion reciente sin validacion de la comunidad.
- El recuento de parametros del repositorio no esta verificado; el tamano de 9B procede del nombre del modelo.
- El formato NVFP4 exige kernels y versiones concretas de vLLM; no hay soporte documentado en llama.cpp u Ollama.

## Enlaces

- Hugging Face: https://huggingface.co/IteraCompute/MiMo-V2.6-Distill-Qwen-9B-NVFP4
- Modelo base: https://huggingface.co/XiaomiMiMo/MiMo-V2.6-Distill-Qwen-9B
- Edicion MXFP4: https://huggingface.co/IteraCompute/MiMo-V2.6-Distill-Qwen-9B-MXFP4
- Coleccion NVFP4/MXFP4 de IteraCompute: https://huggingface.co/collections/IteraCompute/nvfp4-and-mxfp4-open-weight-quantizations-6b17b7402d966c3919ccd775
- Notebook de reproduccion en Colab: https://colab.research.google.com/github/IteraCompute/qwen4-35b-a3b-quant/blob/main/notebooks/38_colab_mimo_v2_6_distill_qwen_9b_nvfp4_mxfp4.ipynb
- Pagina de modelos de IteraCompute: https://iteracompute.com/models/
- IteraBot Desktop: https://iteracompute.com/harness/
- Repositorio compressed-tensors: https://github.com/vllm-project/compressed-tensors
- IteraBot en Microsoft Store: https://apps.microsoft.com/detail/9MT45W3LQC6N
