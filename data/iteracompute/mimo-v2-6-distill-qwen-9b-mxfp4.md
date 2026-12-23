# IteraCompute/MiMo-V2.6-Distill-Qwen-9B-MXFP4

## Resumen

MiMo-V2.6-Distill-Qwen-9B-MXFP4 es una cuantizacion OCP MXFP4 del modelo XiaomiMiMo/MiMo-V2.6-Distill-Qwen-9B, un modelo multimodal de 9B parametros con razonamiento de estilo o1 (test-time reasoning) y ventana de contexto de 256K. La cuantizacion la publica IteraCompute, que la presenta como la primera version abierta en formato `compressed-tensors` con escalado E8M0 por bloques de 32 elementos, obtenida mediante una busqueda MSE entre tres candidatos de escala.

El problema que resuelve es de despliegue: el checkpoint original en BF16 ocupa 17,53 GiB y exige al menos una GPU de 24 GB, mientras que esta version reduce el artefacto a 8,07 GiB (-53,9%), lo que permite ejecutarlo en una unica GPU consumer de 12 GB (RTX 3060/4070) o de 16 GB (RTX 4060 Ti/5070). La cuantizacion solo afecta a 200 matrices lineales del decodificador; los 27 bloques del codificador visual, las 24 capas DeltaNet con sus puertas y convoluciones, y los embeddings y `lm_head` de 248K entradas permanecen en BF16.

Es relevante porque combina tres cosas poco habituales en un mismo paquete: razonamiento extendido con etiquetas think, entrada multimodal de imagen y texto, y un formato FP4 compatible con aceleracion nativa W4A4 en Blackwell y con W4A16 Marlin en Ampere, Hopper y ROCm. La licencia MIT heredada del modelo base facilita el uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer hibrido con capas DeltaNet (Gated DeltaNet) y atencion completa; codificador visual de 27 bloques; arquitectura base `qwen3_5` |
| Parametros totales | 9B (denominacion del modelo base; el recuento de parametros del repo no esta verificado) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | 256K en el modelo base; el ejemplo de despliegue con vLLM usa `--max-model-len 32768` |
| Tipos de cuantizacion | OCP MXFP4 (E2M1, grupo de 32, escala E8M0 en `uint8` seleccionada por busqueda MSE de 3 candidatos), formato `compressed-tensors`; el repo se etiqueta como 8-bit en metadatos, con pesos empaquetados de 4 bits |
| Idiomas soportados | Ingles y chino (en, zh) |
| Licencia | MIT |
| Formato de pesos | Safetensors (2 shards, 8,67 GB en disco); compatible con `compressed-tensors` y vLLM |

## Arquitectura y entrenamiento

El modelo base es un transformer hibrido de 9B parametros con 32 capas que combinan DeltaNet (Gated DeltaNet, con estado y puertas convolucionales) y atencion completa. Incorpora un codificador visual de 27 bloques para entrada de imagen y texto, y una tabla de embeddings y `lm_head` de 248K entradas. El modelo esta destilado para razonamiento de tipo o1, con cadenas de pensamiento delimitadas por etiquetas think, y su arquitectura se etiqueta como `qwen3_5`.

Esta version concreta no es un reentrenamiento: es una cuantizacion post-entrenamiento. IteraCompute cuantiza 200 matrices lineales del decodificador (3,42 GiB empaquetados) y mantiene en BF16 4,65 GiB correspondientes al codificador visual, las puertas y convoluciones de las 24 capas DeltaNet, los embeddings, el `lm_head`, las QK-norms y las LayerNorms. La reconstruccion de pesos medida da un SQNR medio de 18,935 dB (minimo 18,22 dB, equivalente a un RMSE del 11,30%) sobre 960 tensores de salida, comparado contra la revision `4ebd5043` del modelo original. No se dispone de datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO en el modelo base.

## Capacidades

- Generacion de texto con razonamiento extendido de tipo o1 (test-time reasoning) mediante etiquetas think.
- Entrada multimodal imagen-texto (pipeline `image-text-to-text`), con codificador visual mantenido en BF16.
- Razonamiento multi-paso y descomposicion de problemas complejos.
- Capacidades de codigo y matematicas derivadas del modelo base Qwen 9B destilado; no hay benchmarks publicados que las cuantifiquen.
- Conversacion multi-turno con ventana de hasta 256K tokens en el modelo base.
- Soporte multilingue limitado a ingles y chino.
- Tool calling y function calling: no disponible en la informacion proporcionada.
- Capacidades de agente: no disponible en la informacion proporcionada.

## Casos de uso

- Razonamiento local en GPU consumer: el modelo cabe en 8,07 GiB de pesos, por lo que puede ejecutarse en una RTX 3060 o 4070 de 12 GB con cuantizacion MXFP4 y decodificacion W4A16 Marlin, algo inviable con el checkpoint BF16 de 17,53 GiB.
- Analisis de documentos e imagenes en local: el codificador visual en BF16 permite procesar capturas, diagramas o paginas escaneadas junto con texto, sin enviar datos a servicios externos.
- Asistencia de programacion con razonamiento: las etiquetas think permiten obtener trazas de razonamiento antes de la respuesta final, utiles para depuracion de codigo y explicacion de decisiones tecnicas.
- Procesamiento de contexto largo en servidor: con 256K tokens en el modelo base, es adecuado para resumen y preguntas sobre repositorios, contratos o expedientes extensos; en despliegues con poca VRAM se recomienda limitar `max-model-len` a 32K como en el ejemplo oficial.
- Despliegue en infraestructura AMD ROCm: el formato `compressed-tensors` con W4A16 Marlin es compatible con ROCm, lo que abre el uso en aceleradores AMD ademas de NVIDIA.
- Evaluacion de tecnicas de cuantizacion FP4: el repo publica SQNR medido, sumas SHA256 y auditoria de NaN/Inf, por lo que sirve como referencia reproducible para comparar MXFP4 frente a NVFP4 (existe una edicion NVFP4 del mismo modelo) y frente al BF16 original.
- Prototipado de agentes con razonamiento en estaciones de trabajo: al reducir el peso a la mitad, permite mantener el modelo residente en memoria junto con otros servicios en GPUs de 16 GB.

## Benchmarks y rendimiento

El `model-index` del autor declara una entrada sin resultados (`results: []`). No se han publicado resultados de benchmarks en la informacion disponible.

El unico dato cuantitativo de calidad publicado es la fidelidad de reconstruccion de pesos: SQNR medio de 18,935 dB (minimo 18,22 dB, RMSE equivalente del 11,30%) medido sobre 960 tensores de salida frente al modelo BF16.

## Requisitos de hardware

- VRAM para pesos: 8,07 GiB (8,67 GB) en MXFP4, frente a 17,53 GiB (18,82 GB, 4 shards) en BF16. Hay que sumar la cache KV y las activaciones, por lo que en 12 GB conviene limitar la longitud de contexto.
- GPU minimas: 1x 12 GB (RTX 3060, RTX 4070) o 1x 16 GB (RTX 4060 Ti, RTX 5070) segun el autor.
- Aceleracion: W4A4 nativo en Blackwell (SM100+ con FlashInfer) y W4A16 Marlin en Ampere y Hopper (SM80+); compatible con AMD ROCm.
- Opciones de despliegue: vLLM >= 0.8.5 con `transformers >= 4.51.0` y `compressed-tensors`; comando de ejemplo: `vllm serve IteraCompute/MiMo-V2.6-Distill-Qwen-9B-MXFP4 --dtype bfloat16 --max-model-len 32768 --gpu-memory-utilization 0.90`. No se documenta soporte para llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / cuantizacion | Licencia | Notas |
|---|---|---|---|---|---|
| MiMo-V2.6-Distill-Qwen-9B-MXFP4 (este) | 9B | 256K (base) | OCP MXFP4, `compressed-tensors`, 8,07 GiB | MIT | Multimodal, razonamiento o1, SQNR 18,935 dB |
| XiaomiMiMo/MiMo-V2.6-Distill-Qwen-9B (BF16) | 9B | 256K | BF16, 17,53 GiB | MIT | Modelo base sin cuantizar; requiere 24 GB |
| IteraCompute/MiMo-V2.6-Distill-Qwen-9B-NVFP4 | 9B | 256K (base) | NVFP4 | MIT | Edicion NVFP4 del mismo modelo, orientada a Blackwell |
| Modelos Qwen 9B de razonamiento | 9B | No disponible | No disponible | No disponible | No se dispone de datos comparativos en la informacion proporcionada |

## Limitaciones y advertencias

- La cuantizacion introduce un error de reconstruccion de pesos medido de 18,935 dB de SQNR (RMSE del 11,30%); no se han publicado evaluaciones de precision downstream (MMLU, HumanEval, GSM8K) que cuantifiquen el impacto real en tareas.
- El repo tiene 0 descargas y 0 likes en el momento de la consulta, y fue creado y actualizado el mismo dia, por lo que no existe validacion comunitaria independiente.
- El recuento de parametros aparece como no verificado en los metadatos; el tamano de 9B procede de la denominacion del modelo base.
- Idiomas limitados a ingles y chino; el rendimiento en castellano no esta documentado.
- Riesgo de alucinacion inherente a los modelos de razonamiento destilados; las trazas de etiquetas think no garantizan correccion factual.
- El ejemplo oficial limita el contexto a 32K aunque el modelo base soporte 256K; usar ventanas mayores exige mas VRAM para cache KV y no esta validado en el repo.
- El soporte de tool calling y de flujos de agente no esta documentado para esta version cuantizada.
- La licencia MIT se hereda del modelo base; conviene verificar los terminos del repositorio upstream antes de uso comercial.
- El despliegue depende de `compressed-tensors` y de kernels especificos (Marlin, FlashInfer); en GPUs anteriores a SM80 o en entornos sin estas librerias el modelo no es ejecutable.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/IteraCompute/MiMo-V2.6-Distill-Qwen-9B-MXFP4
- Modelo base: https://huggingface.co/XiaomiMiMo/MiMo-V2.6-Distill-Qwen-9B
- Edicion NVFP4: https://huggingface.co/IteraCompute/MiMo-V2.6-Distill-Qwen-9B-NVFP4
- Coleccion de cuantizaciones FP4 de IteraCompute: https://huggingface.co/collections/IteraCompute/nvfp4-and-mxfp4-open-weight-quantizations-6b17b7402d966c3919ccd775
- Notebook de reproduccion en Colab: https://colab.research.google.com/github/IteraCompute/qwen4-35b-a3b-quant/blob/main/notebooks/38_colab_mimo_v2_6_distill_qwen_9b_nvfp4_mxfp4.ipynb
- Libreria compressed-tensors: https://github.com/vllm-project/compressed-tensors
- Plataforma de IteraCompute: https://iteracompute.com/models/
- IteraBot Desktop: https://iteracompute.com/harness/
- IteraBot en Microsoft Store: https://apps.microsoft.com/detail/9MT45W3LQC6N
