# asf0/gemma-4-26B-A4B-it-GSQ-W4A16

## Resumen

`asf0/gemma-4-26B-A4B-it-GSQ-W4A16` es una cuantizacion mixta de precision del modelo multimodal `google/gemma-4-26B-A4B-it`, publicada por el usuario asf0 el 25 de diciembre de 2026. El modelo base es un transformer disperso de tipo Mixture-of-Experts con 26B de parametros totales y 4B activos por token, disenado para tareas de image-text-to-text (entrada de imagen y texto, salida de texto).

La cuantizacion emplea el metodo GSQ-RCO v4.5 sobre el formato estandar `compressed-tensors` `pack-quantized`: los expertos enrutados se cuantizan a W4A16 con granularidad de grupo 64, las proyecciones densas alineadas a 128 pasan a W8A16-g128 y el resto del backbone permanece en BF16. El resultado son 17,9 GiB de pesos en disco (54,8 GB de repositorio completo), lo que permite ejecutar el modelo en vLLM upstream sin kernels personalizados, con soporte para NVIDIA Marlin, AMD ROCm y GPUs de memoria unificada.

Su relevancia practica radica en que reduce el peso de un modelo MoE multimodal de 26B a un tamano manejable en hardware de consumo y en plataformas integradas como AMD Strix Halo, manteniendo, segun el autor, una precision equivalente al BF16 en GSM8K (240/250 en ambos casos, McNemar p = 1.0000).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (30 capas, 128 expertos enrutados + MLP denso), multimodal image-text-to-text |
| Parametros totales | 26B (segun nombre del modelo; recuento no verificado) |
| Parametros activos | 4B (A4B, segun nombre del modelo) |
| Longitud de contexto | No disponible en la model card (el ejemplo de despliegue usa `--max-model-len 131072`) |
| Tipos de cuantizacion | W4A16-g64 (expertos enrutados), W8A16-g128 (proyecciones densas alineadas a 128), BF16 (backbone no alineado, `mlp.down_proj` = 2112) |
| Idiomas soportados | No disponible |
| Licencia | gemma |
| Formato de pesos | safetensors, `compressed-tensors` `pack-quantized` (compatible con transformers y vLLM) |

## Arquitectura y entrenamiento

El modelo base `google/gemma-4-26B-A4B-it` es un transformer de 30 capas con 128 expertos enrutados y un MLP denso, con capacidades multimodales de entrada imagen y texto. La cuantizacion de asf0 se aplico en tres etapas documentadas en la model card: (1) GPTQ con correccion de degradacion sobre 512 secuencias x 1024 tokens de calibracion, con `--intra-actorder`, `--cd-passes 3` y `--swiglu-w-balance`; (2) normalizacion de varianza RCO, que promueve las 5 capas MoE con mayores valores atipicos a W8A16-g128; y (3) QAD (quantization-aware distillation) de 160 pasos con KL sobre 65 bins en cola, que alcanza `val_kl = 0.47045` y cuyos factores se pliegan en tensores BF16 `weight_scale` estandar.

El backbone denso se mantiene integramente en W8A16-g128 o BF16, de modo que el modelo resultante es un checkpoint `compressed-tensors` estandar, sin operadores ni kernels propios. El autor indica que funciona directamente en vLLM upstream, tanto en NVIDIA (Marlin) como en AMD ROCm y GPUs de memoria unificada.

## Capacidades

- Generacion de texto conversacional (etiqueta `conversational`).
- Comprension de imagen y texto combinados (pipeline `image-text-to-text`).
- Razonamiento con modo de pensamiento configurable mediante `--reasoning-parser gemma4` (no especifica el contenido de las etiquetas think).
- Llamada a herramientas y funciones con `--enable-auto-tool-choice --tool-call-parser gemma4`.
- Arquitectura MoE con 4B de parametros activos, que reduce el coste por token frente a un denso de 26B.
- Uso en agentes y razonamiento multi-paso mediante tool calling y parser de razonamiento.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Capacidades de audio: no disponibles en la informacion proporcionada.

## Casos de uso

- Atencion al cliente multimodal: el modelo acepta imagenes y texto, de modo que puede leer capturas, documentos o fotos del producto junto al historial conversacional y responder en un unico turno, apoyandose en tool calling para consultar sistemas internos.
- Analisis de documentos escaneados: extraccion de datos estructurados de facturas, albaranes o tickets a partir de imagenes, con salida JSON forzada por el parser de herramientas.
- Asistente de codigo con soporte de herramientas: integrado via vLLM en un IDE o pipeline de CI/CD, el modelo puede invocar funciones externas (ejecucion de tests, consulta de repositorio) usando `--tool-call-parser gemma4`.
- Agente de automatizacion de escritorio o navegador: al aceptar imagenes, el modelo puede interpretar capturas de pantalla del entorno y decidir la siguiente accion, aprovechando su arquitectura MoE para reducir latencia.
- Despliegue en hardware de consumo o integrado: con 17,9 GiB de pesos en disco, es viable en una GPU de 24 GB o en una plataforma de memoria unificada como AMD Strix Halo, para prototipado local de asistentes multimodales.
- Evaluacion de calidad de modelos cuantizados: investigadores que comparan cuantizaciones de un mismo base pueden reproducir las metricas declaradas (BOS-KLD y GSM8K) y usar este checkpoint como linea base de referencia.
- Orquestacion de agentes con razonamiento extendido: el modo thinking y el parser de razonamiento permiten separar la traza de razonamiento de la respuesta final en pipelines de agentes de varios pasos.

## Benchmarks y rendimiento

Evaluado por el autor en vLLM V1 sobre WikiText-2 held-out (`depth=2048` con BOS), GSM8K emparejado (`n=250`, greedy, thinking off):

| Metrica | Valor |
|---|---|
| `libstrix` BOS-KLD @ 2k | 0.42252 (78,50 % top-1) |
| Stock vLLM BOS-KLD @ 2k (`STRIX_DISABLE=all`) | 0.44616 (78,50 % top-1) |
| GSM8K emparejado frente a BF16 (240/250) | 240/250 (96,0 %), +2/-2, McNemar p = 1.0000 |

No se han publicado resultados de MMLU, HumanEval ni otros benchmarks estandar en la informacion disponible.

## Requisitos de hardware

- Peso en disco de los pesos cuantizados: 17,9 GiB en vLLM; la receta de Strix Halo indica 20,38 GiB de pesos y 76,14 GiB de KV cache para 2,40M tokens.
- VRAM estimada para inferencia: aproximadamente 20-24 GB de pesos mas la KV cache; con `--max-model-len 131072` la KV cache escapara a GPUs de 24 GB, por lo que conviene reducir `max-model-len` o usar cuantizacion de KV.
- GPU recomendadas: NVIDIA A100/H100 para produccion; RTX 4090 (24 GB) viable con contexto reducido; AMD ROCm y GPUs de memoria unificada (Strix Halo) soportadas.
- Cabe en GPU de consumo: si, en RTX 3090/4090 (24 GB) con contexto acotado y sin cuantizar el KV cache.
- Opciones de despliegue: vLLM upstream (NVIDIA Marlin, ROCm, memoria unificada), formato `compressed-tensors` compatible con transformers; no se menciona soporte para llama.cpp/Ollama porque GGUF no es el formato distribuido.
- Throughput declarado en AMD Strix Halo (2k): 2.120 tok/s de prefill y 43,1 tok/s de decode con `libstrix`; 957 tok/s de prefill y 26,6 tok/s de decode con vLLM estandar.

## Comparativa con modelos similares

| Modelo | Parametros totales / activos | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| `asf0/gemma-4-26B-A4B-it-GSQ-W4A16` | 26B / 4B (segun nombre) | 131.072 en el ejemplo de despliegue; no confirmado en model card | gemma | safetensors, compressed-tensors | Cuantizacion W4A16/W8A16 mixta, 17,9 GiB en disco |
| `google/gemma-4-26B-A4B-it` (base) | 26B / 4B | No disponible | gemma | safetensors BF16 | Modelo original sin cuantizar; mayor huella de memoria |
| GPTQ/AWQ W4A16 convencionales de gemma-4-26B-A4B-it | 26B / 4B | No disponible | gemma | safetensors | Cuantizacion uniforme, normalmente sin capas promovidas a W8 |
| Otros modelos de 26B MoE con vision (familia cerrada) | No disponible | No disponible | No disponible | No disponible | No se dispone de datos comparables en la informacion proporcionada |

No disponible: no se dispone de datos de benchmarks de los modelos comparables ni de sus cifras de contexto para una comparativa cuantitativa.

## Limitaciones y advertencias

- Licencia `gemma`: sujeta a la Gemma Terms of Use de Google, con clausulas de uso aceptable y obligaciones de atribucion; conviene revisarlas antes de uso comercial.
- Contribucion de terceros: el checkpoint no lo publica Google, sino un usuario comunitario (asf0), con 94 descargas y 0 likes, lo que indica una validacion externa limitada.
- Precision de la cuantizacion: los expertos enrutados en W4A16 pueden degradar tareas sensibles a la precision numerica, especialmente con contextos largos o entradas de imagen; el autor solo reporta BOS-KLD y GSM8K.
- Recuento de parametros sin verificar: el ID del modelo sugiere 26B totales y 4B activos, pero no hay verificacion formal en la informacion proporcionada.
- Contexto no documentado: aunque el ejemplo de despliegue usa `131072`, no se confirma en la model card la longitud de contexto soportada ni el comportamiento mas alla de 2k tokens en las metricas.
- Idiomas: no se especifican los idiomas soportados, por lo que no se puede garantizar calidad multilingue.
- Riesgo de alucinacion: no se han publicado tasas de alucinacion; como todo LLM de gran escala, requiere validacion en dominios sensibles.
- Rendimiento dependiente de hardware: las cifras de throughput de Strix Halo provienen de `libstrix`, que no es vLLM upstream; en vLLM estandar el decode baja a 26,6 tok/s.
- Riesgo de dependencias: la receta Strix Halo usa un Docker y un binario especificos; el despliegue estandar en vLLM es el camino recomendado para portabilidad.

## Enlaces

- Hugging Face: https://huggingface.co/asf0/gemma-4-26B-A4B-it-GSQ-W4A16
- Modelo base: https://huggingface.co/google/gemma-4-26B-A4B-it
- Terminos de la licencia Gemma: https://ai.google.dev/gemma/terms
- Repositorio y documentacion de vLLM: https://github.com/vllm-project/vllm
- Formato `compressed-tensors`: https://github.com/neuralmagic/compressed-tensors
- Paper de GPTQ (base del metodo de cuantizacion): https://arxiv.org/abs/2210.17323
