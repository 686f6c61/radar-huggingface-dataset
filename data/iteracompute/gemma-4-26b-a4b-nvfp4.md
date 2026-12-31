# IteraCompute/gemma-4-26B-A4B-NVFP4

## Resumen
IteraCompute/gemma-4-26B-A4B-NVFP4 es una cuantizacion NVFP4 (formato `compressed-tensors`, esquema W4A16) del modelo base google/gemma-4-26B-A4B, un modelo vision-lenguaje multimodal de tipo MoE disperso con 26.000 millones de parametros totales y 4.000 millones activos por token, distribuidos en 128 expertos. Lo publica IteraCompute, un proyecto independiente centrado en cuantizacion reproducible y despliegue eficiente de modelos abiertos.

El objetivo de esta version es reducir el peso del checkpoint original de 48,07 GiB en BF16 hasta 15,29 GiB (un 68,2 % menos), de modo que pueda ejecutarse en una unica GPU de 24 GB como RTX 3090, RTX 4090 o L4, en lugar de requerir una GPU de 80 GB. La cuantizacion afecta a 7.885 matrices lineales del decoder y de los expertos MoE, mientras que se preservan en BF16 nativo la torre de vision, la proyeccion de embeddings visuales, todos los routers MoE y las capas de normalizacion.

Es relevante ahora porque combina tres caracteristicas poco frecuentes en modelos abiertos de este tamano: arquitectura MoE con solo 4B activos, capacidad multimodal de entrada imagen-texto y un formato FP4 estandar de `compressed-tensors` compatible con vLLM en GPU Ampere, Ada, Hopper y Blackwell. La licencia Apache 2.0 heredada del modelo original facilita su uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE disperso (128 expertos, top-k) con torre de vision multimodal; formato NVFP4 W4A16 sobre `compressed-tensors` |
| Parametros totales | 26B (segun la nomenclatura del modelo base; recuento no verificado en este repositorio) |
| Parametros activos | 4B por token |
| Longitud de contexto | 32.768 tokens (valor empleado en el ejemplo de despliegue con vLLM; no se declara un maximo oficial) |
| Tipos de cuantizacion | NVFP4 dos niveles (E2M1, grupo 16, escala de bloque FP8 E4M3 y escala global FP32), esquema W4A16; pesos no cuantizados en BF16 |
| Idiomas soportados | Ingles, chino y multilingue |
| Licencia | Apache 2.0 (heredada de google/gemma-4-26B-A4B) |
| Formato de pesos | safetensors en 4 shards, formato `nvfp4-pack-quantized` de `compressed-tensors` |

## Arquitectura y entrenamiento
El modelo base es un transformer de mezcla de expertos (MoE) con 128 expertos y activacion top-k, en el que solo 4B de los 26B parametros se activan por token. Ademas incorpora una torre de vision (`model.vision_tower.*`) y una proyeccion de embeddings visuales (`model.embed_vision.embedding_projection`), lo que lo convierte en un modelo vision-lenguaje de entrada imagen-texto. El checkpoint cuantizado mantiene en BF16 nativo todos los pesos de la torre de vision, los routers MoE (`router.proj`, `router.scale`, `per_expert_scale`), el `layer_scalar`, los embeddings del vocabulario y todas las capas de normalizacion, lo que suma 2,46 GiB sin cuantizar.

No se dispone en la informacion proporcionada de detalles sobre el dataset de entrenamiento, el numero de tokens procesados, la composicion de los datos ni si se aplicaron fases de RLHF o DPO. La cuantizacion se aplico sobre la revision `24548b62aa021d562695c04aaf7758a1ea47990b` de google/gemma-4-26B-A4B y se valido con una auditoria de integridad offline que incluye sumas SHA256, comprobacion de divisibilidad de grupos, formas de las dobles escalas y ausencia de valores NaN o Inf. La calidad de reconstruccion de pesos se midio con una SQNR media de 20,467 dB sobre 1.543 tensores de salida, con un minimo de 19,83 dB, equivalente a un RMSE del 9,48 %.

## Capacidades
- Generacion de texto multimodal: procesa imagenes y texto de entrada y genera respuestas en formato texto.
- Razonamiento y comprension de imagenes: la torre de vision permanece en BF16 para preservar la calidad de representacion visual.
- Routing MoE de alta precision: los pesos de los routers se mantienen en BF16 para un despacho top-k limpio entre los 128 expertos.
- Capacidad multilingue: soporte declarado de ingles, chino y otros idiomas.
- Compatible con vLLM y con el ecosistema `compressed-tensors`, lo que habilita su integracion en servidores de inferencia estandar.
- No se declaran en la informacion disponible capacidades explicitas de tool calling, function calling, modo de razonamiento extendido (etiquetas think) ni audio.

## Casos de uso
- Analisis de imagenes en produccion: el modelo recibe imagenes y preguntas en lenguaje natural para describir, resumir o extraer informacion, con la ventaja de caber en una GPU de 24 GB y evitar el coste de una GPU de 80 GB.
- Atencion al cliente multimodal: un asistente que recibe capturas de pantalla, fotos de facturas o documentos escaneados y responde en ingles o chino; la ventana de 32K tokens permite conversaciones multi-turno con imagenes adjuntas.
- Extraccion de informacion de documentos: procesamiento de formularios y recibos en pipelines por lotes en una sola RTX 4090 o L4, aprovechando la baja huella de 15,29 GiB para desplegar varias instancias en un mismo servidor.
- Prototipado e investigacion academica: universidades y equipos pequenos pueden evaluar un MoE multimodal de 26B en hardware consumidor sin depender de clusters con A100 o H100.
- Despliegue en el borde o en estaciones de trabajo: integracion en aplicaciones de escritorio (por ejemplo, asistentes locales de IteraCompute) donde la VRAM disponible es de 24 GB o menos.
- Evaluacion comparativa de tecnicas de cuantizacion: sirve como referencia reproducible para investigar el impacto de NVFP4 frente a BF16 o MXFP4 en modelos MoE multimodales, dado que el autor publica tambien una edicion MXFP4 y un notebook de reproduccion en Colab.
- Servicio de inferencia autohospedado: con vLLM y el formato `nvfp4-pack-quantized` se puede expongo un endpoint compatible con OpenAI sobre GPU Ampere, Ada, Hopper o Blackwell.

## Benchmarks y rendimiento
La model card del autor publica un objeto `model-index` sin resultados (`results: []`). No constan resultados de MMLU, HumanEval, GSM8K, MMMU ni de ninguna otra tarea de evaluacion en la informacion disponible.

| Benchmark | gemma-4-26B-A4B-NVFP4 | Referencia |
|---|---|---|
| MMLU | no disponible | no disponible |
| HumanEval | no disponible | no disponible |
| GSM8K | no disponible | no disponible |
| SQNR de reconstruccion de pesos | 20,467 dB (min. 19,83 dB) | BF16 original (referencia) |

Nota: la SQNR de reconstruccion de pesos no es una medida de calidad de tarea y no debe interpretarse como equivalente a un benchmark de inferencia.

## Requisitos de hardware
- VRAM estimada para inferencia: alrededor de 16-17 GiB de pesos ef ectivos (15,29 GiB empaquetados mas 2,46 GiB en BF16) y margen adicional para cache KV y activaciones; el autor indica que cabe en 1x 24 GB.
- GPUs recomendadas: RTX 3090, RTX 4090, L4 o A10G como minimo; el modelo base en BF16 requeria 1x 80 GB (A100/H100).
- Compatibilidad de arquitecturas GPU: Ampere, Ada, Hopper y Blackwell, con soporte de kernels Marlin y Blackwell para FP4.
- Opciones de despliegue: vLLM (recomendado, a partir de vLLM >= 0.8.5, transformers >= 4.51.0 y `compressed-tensors`); el ejemplo del autor usa `--dtype bfloat16 --max-model-len 32768 --gpu-memory-utilization 0.90`.
- Latencia y throughput estimados: no disponible.
- No se indica soporte para llama.cpp, Ollama ni TGI, dado que el formato NVFP4 empaquetado es especifico de `compressed-tensors` y vLLM.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| IteraCompute/gemma-4-26B-A4B-NVFP4 | 26B | 4B | 32.768 (según ejemplo vLLM) | Apache 2.0 | Hugging Face, 0 descargas y 0 likes |
| google/gemma-4-26B-A4B (BF16) | 26B | 4B | no disponible | Apache 2.0 | Hugging Face, modelo oficial de Google |
| IteraCompute/gemma-4-26B-A4B-MXFP4 | 26B | 4B | no disponible | Apache 2.0 | Hugging Face (edicion MXFP4 del mismo autor) |

En rendimiento no se dispone de datos comparativos: ninguna de las fuentes publica resultados de benchmarks para este checkpoint. La ventaja diferencial de esta version es el menor requisito de VRAM (15,29 GiB frente a 48,07 GiB en BF16), a costa de una perdida medible de precision en las 7.885 matrices cuantizadas (SQNR media de 20,467 dB).

## Limitaciones y advertencias
- La cuantizacion introduce un error de reconstruccion medio de 20,467 dB de SQNR (RMSE equivalente del 9,48 %); no se ha publicado una evaluacion de calidad de tarea tras cuantizar.
- El modelo base y sus datos de entrenamiento no se describen en detalle en la informacion disponible, por lo que no se puede acreditar su comportamiento fuera de los idiomas declarados (ingles, chino y multilingue).
- Riesgo de alucinacion: no se dispone de mediciones; como cualquier modelo de lenguaje generativo, puede producir respuestas incorrectas, especialmente con imagenes ambiguas o contextos largos.
- La longitud de contexto de 32.768 tokens aparece solo como parametro de ejemplo en el comando de vLLM, no como limite oficial verificado.
- Restricciones de licencia: Apache 2.0 heredada, con uso comercial permitido, pero el modelo original procede de Google, por lo que conviene revisar los terminos aguas arriba.
- Advertencia de produccion: el soporte NVFP4 empaquetado (W4A16) es especifico de vLLM y `compressed-tensors`; otros runtimes como llama.cpp u Ollama no pueden cargar este formato.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta; no hay evidencia publica de uso en produccion.
- El recuento de parametros no esta verificado en el propio repositorio; los datos de tamano provienen de la nomenclatura del modelo base.

## Enlaces
- Repositorio en Hugging Face: https://huggingface.co/IteraCompute/gemma-4-26B-A4B-NVFP4
- Modelo base: https://huggingface.co/google/gemma-4-26B-A4B
- Edicion MXFP4: https://huggingface.co/IteraCompute/gemma-4-26B-A4B-MXFP4
- Coleccion de cuantizaciones NVFP4, MXFP4 y FP8 de IteraCompute: https://huggingface.co/collections/IteraCompute/nvfp4-mxfp4-and-fp8-open-weight-quantizations-174-models-6b17b7402d966c3919ccd775
- Perfil de IteraCompute en Hugging Face: https://huggingface.co/IteraCompute
- Notebook de reproduccion en Colab: https://colab.research.google.com/github/IteraCompute/qwen4-35b-a3b-quant/blob/main/notebooks/64_colab_gemma_4_26b_a4b_nvfp4_mxfp4.ipynb
- Sitio de IteraCompute: https://iteracompute.com/
- Catalogo de modelos de IteraCompute: https://iteracompute.com/models/
- Repositorio `compressed-tensors`: https://github.com/vllm-project/compressed-tensors
