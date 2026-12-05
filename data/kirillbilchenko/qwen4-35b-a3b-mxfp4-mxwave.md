# kirillbilchenko/Qwen4-35B-A3B-MXFP4-MxWave

## Resumen

Qwen4-35B-A3B-MXFP4-MxWave es una conversión experimental cuantizada en MXFP4 (solo expertos enrutados) del modelo base `Qwen/Qwen4-35B-A3B`, publicada por el usuario kirillbilchenko en Hugging Face. El objetivo del proyecto es reducir el tamaño del checkpoint (de 113,65 GB en BF16 a 61,78 GiB de datos indexados) manteniendo la calidad, de modo que el modelo pueda ejecutarse en hardware compacto como el NVIDIA DGX Spark (GB10) usando vLLM sin kernels ni código personalizados.

La cuantización se ha realizado con la herramienta MxWave, aplicando MXFP4 E2M1 con escalas E8M0 en bloques de 32 únicamente a los pesos de los expertos enrutados de las 40 capas de lenguaje, mientras el resto de componentes (atención, Gated DeltaNet, embeddings, torre de visión, cabezal MTP) se conservan en BF16 exacto. El formato resultante es `compressed-tensors` `mxfp4-pack-quantized` (W4A16), ejecutable en la imagen oficial `vllm/vllm-openai:qwen4` con el backend Marlin para MoE.

Es relevante porque demuestra un flujo de cuantización MXFP4 sin calibración (búsqueda de escala por MSE) con calidad medida: 96,29 % en GSM8K con el conjunto completo y ~51 tok/s por flujo en un DGX Spark. No se trata de una publicación oficial de Qwen o Alibaba, sino de un trabajo comunitario en fase temprana. El modelo es multimodal (image-text-to-text), MoE con arquitectura `qwen4_moe` y licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (`qwen4_moe`), multimodal (image-text-to-text), con Gated DeltaNet, hiper-conexiones, QSA indexer y tabla de embeddings n-gram (PLE/Engram) |
| Parametros totales | 56.823.261.843 (dato real de safetensors) |
| Parametros activos | no disponible (el nombre sugiere ~3B activos, pero no esta confirmado en la informacion) |
| Longitud de contexto | no disponible (la receta de lanzamiento de ejemplo usa `--max-model-len 65536`) |
| Tipos de cuantizacion | MXFP4 (E2M1, escalas E8M0 bloque-32) en expertos enrutados; W4A16 via Marlin; resto en BF16; KV cache FP8 opcional en ejecucion |
| Idiomas soportados | no disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (compressed-tensors, mxfp4-pack-quantized) |

## Arquitectura y entrenamiento

El modelo base es Qwen4-35B-A3B, un MoE multimodal con 40 capas de lenguaje, 30.720 matrices de expertos enrutados logicos, expertos compartidos, atencion y Gated DeltaNet en BF16, hiper-conexiones, un indexador QSA, una tabla de embeddings n-gram ("PLE"/"Engram" de unos 41 GB en BF16) y un cabezal MTP (multi-token prediction) con sus propios expertos. Este fichero no altera la arquitectura: solo recuantiza los pesos.

La cuantizacion MXFP4 se aplica exclusivamente a `gate_proj`, `up_proj` y `down_proj` de los expertos enrutados, con activaciones BF16 (W4A16). En lugar de tomar la escala de cada bloque de su maximo, MxWave realiza una busqueda de escala por MSE de reconstruccion de pesos sin ponderar: para cada bloque prueba exponentes de escala en un rango alrededor de `floor(log2(p99.5 / 6))` y conserva el de menor error cuadratico medio. No se usa calibracion de activaciones, del enrutado ni de Hessian. El SQNR medio resultante es de 18,90 dB (minimo 17,39 dB) sobre las 30.720 matrices, aproximadamente un 11,35 % de error relativo de pesos. La conversion despliega los bancos fusionados de expertos al formato por-experto que espera el cargador compressed-tensors de vLLM y tardo unos 8 minutos en un DGX Spark. No hay informacion sobre el entrenamiento original del modelo base en la documentacion disponible.

## Capacidades

- Generacion de texto y razonamiento, con soporte de modo de razonamiento configurable (en las mediciones se desactivo con `reasoning_effort: none`); el parser de razonamiento de vLLM para Qwen4 esta soportado.
- Multimodalidad image-text-to-text: la torre de vision se conserva intacta en BF16, por lo que mantiene las capacidades de comprension de imagen y texto del modelo base.
- Tool calling / function calling: la receta de vLLM incluye `--enable-auto-tool-choice` y `--tool-call-parser qwen4`.
- Decodificacion especulativa mediante MTP (multi-token prediction), con el cabezal MTP preservado en BF16; aceptacion de borrador del 94 % con un token especulativo.
- Caché de prefijos y KV cache FP8 para servir multiples flujos de conversacion de forma eficiente.
- Arquitectura hibrida con Gated DeltaNet y tabla n-gram (Engram) que puede descargarse a disco, reduciendo la huella de memoria en runtime.
- Idiomas soportados: no disponible en la informacion proporcionada.

## Casos de uso

- Servir un modelo MoE grande en hardware compacto: gracias a la cuantizacion MXFP4 y a la descarga en disco de la tabla n-gram, el modelo reporta 23,8 GiB de pesos en GPU y hasta 47,4 GiB de KV cache (~2,65 M tokens) en un DGX Spark, lo que permite despliegues locales de alto rendimiento sin un cluster.
- Resolucion de problemas matematicos y razonamiento cuantitativo: con 96,29 % en GSM8K (conjunto completo, thinking desactivado), es adecuado para pipelines de verificacion de calculos, tutorias automatizadas o generacion de soluciones paso a paso.
- Agentes con llamadas a herramientas: el soporte nativo de tool calling en vLLM (parser `qwen4`) lo hace util para asistentes que consultan APIs, ejecutan funciones y encadenan pasos multi-turno.
- Comprension multimodal imagen-texto: al preservar la torre de vision en BF16 sin cuantizar, puede usarse para resumir documentos escaneados, responder preguntas sobre capturas o indexar contenido visual.
- Inferencia de alto caudal multi-stream: con ~159 tok/s agregados en 4 flujos simultaneos y MTP=1, es apropiado para servicios de generacion concurrente (chat multiusuario, procesamiento por lotes de prompts).
- Generacion de texto largo con contexto amplio: la configuracion de ejemplo permite hasta 65.536 tokens de longitud de modelo y un KV cache de ~2,65 M tokens, util para resumir o cuestionar documentos extensos.
- Experimentacion con cuantizacion MXFP4 sin calibracion: el manifiesto `mxwave-manifest.json` registra el SQNR por matriz, util como referencia para investigadores que evaluan metodos de cuantizacion de expertos MoE.

## Benchmarks y rendimiento

Mediciones publicadas por el autor (un DGX Spark GB10, temperatura 0, la receta de lanzamiento indicada):

GSM8K (1.319 preguntas, zero-shot, thinking desactivado, max 1.024 tokens de salida, MTP=1):

| Metrica | Resultado |
|---|---:|
| Respuesta numerica correcta | 1.270 / 1.319 (96,29 %) |
| Correcta y en el formato `#### <respuesta>` solicitado | 1.174 / 1.319 |
| Errores de API / respuestas truncadas | 0 / 2 |

Velocidad (thinking desactivado, salidas de 512 tokens, un prompt tipo ensayo; datos indicativos):

| Tokens especulativos MTP | Flujo unico | 4 flujos (agregado) | Aceptacion de borrador |
|---|---:|---:|---|
| 1 (recomendado) | 51,0–51,9 tok/s | 158,6 tok/s | 94 % (medido en GSM8K) |
| 3 | 40,7–42,6 tok/s | 134,4 tok/s | 70 % / 29 % / 8 % |

Calidad de cuantizacion: SQNR medio de 18,90 dB, minimo 17,39 dB, sobre las 30.720 matrices de expertos. No hay comparativas publicadas con otros benchmarks estandar (MMLU, HumanEval, etc.) ni con el checkpoint FP8 oficial de Qwen; el autor indica que esa comparacion en la misma maquina esta en curso.

## Requisitos de hardware

- VRAM de pesos: ~23,8 GiB en GPU con la configuracion publicada (MXFP4 W4A16 en expertos, resto BF16); el checkpoint completo ocupa 61,78 GiB en disco, de los cuales ~41 GB son la tabla n-gram en BF16.
- GPU probada: NVIDIA DGX Spark (GB10, compute capability 12.1 / SM121). Los kernels NVFP4 de K/V de la imagen usada no soportan SM121, por lo que se recomienda `--kv-cache-dtype fp8`.
- La tabla n-gram de 41 GB puede mantenerse en disco SSD (`--engram-config '{"disk_offload":true}'`); sin ello, se reserva en memoria de sistema y puede no quedar espacio para el KV cache.
- Con la configuracion publicada, el motor reporta 23,8 GiB de pesos en GPU y 47,4 GiB de KV cache (~2,65 M tokens), con arranque del servidor en unos 2 minutos.
- Runtime: vLLM (imagen oficial `vllm/vllm-openai:qwen4`) con backend MoE Marlin y MTP; no se menciona soporte verificado en llama.cpp, Ollama o TGI.
- Rendimiento medido: ~51 tok/s por flujo y ~159 tok/s agregados en 4 flujos con MTP=1.

## Comparativa con modelos similares

| Modelo | Parametros | Cuantizacion | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| kirillbilchenko/Qwen4-35B-A3B-MXFP4-MxWave | 56,8 B (safetensors) | MXFP4 expertos (W4A16), resto BF16 | safetensors compressed-tensors | Apache 2.0 | GSM8K 96,29 %; ~51 tok/s en DGX Spark; experimental, no oficial |
| Qwen/Qwen4-35B-A3B (base) | no disponible | BF16 (113,65 GB) | safetensors | no disponible | Checkpoint original; comparativa FP8 oficial en curso segun el autor |
| Qwen checkpoint FP8 oficial de Qwen4-35B-A3B | no disponible | FP8 | no disponible | no disponible | Referencia de calidad prevista por el autor; datos no publicados todavia |

No hay datos de rendimiento comparables publicados en la informacion disponible para llenar una comparativa de benchmarks.

## Limitaciones y advertencias

- Version temprana y experimental: no es una publicacion oficial de Qwen ni de Alibaba; la calidad depende de una conversion comunitaria sin calibracion de activaciones.
- Solo los expertos enrutados estan cuantizados; el error medio de pesos es de ~11,35 % (SQNR 18,90 dB), por lo que puede haber degradacion respecto al checkpoint BF16/FP8 original. La comparacion formal con el checkpoint oficial FP8 no se ha publicado aun.
- Las mediciones de velocidad provienen de un unico prompt tipo ensayo y se presentan como indicativas; el rendimiento de MTP depende del contenido.
- Las mediciones se han realizado en un solo hardware (DGX Spark GB10); el comportamiento en otras GPU (Ampere, Hopper, Blackwell de escritorio) no esta documentado.
- El KV cache en NVFP4 no funciona en SM121; debe usarse FP8.
- La tabla n-gram de 41 GB requiere descarga a disco o mucha memoria de sistema; sin ella la configuracion puede quedarse sin espacio para el KV cache.
- Idiomas soportados, longitud de contexto nativa y parametros activos: no disponibles en la informacion proporcionada.
- Riesgo de alucinacion y sesgos: no documentado en la model card; deben asumirse los inherentes al modelo base Qwen4-35B-A3B.
- Licencia Apache 2.0: permite uso comercial, pero al ser una derivacion de terceros conviene verificar la ficha del modelo base para condiciones adicionales.
- `inference: false` en la ficha: el modelo no ofrece inferencia serverless en Hugging Face; requiere despliegue propio.

## Enlaces

- Ficha del modelo cuantizado: https://huggingface.co/kirillbilchenko/Qwen4-35B-A3B-MXFP4-MxWave
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Herramienta de cuantizacion MxWave: https://github.com/kirillbilchenko/MxWave
- Receta comunitaria de despliegue en DGX Spark: https://github.com/tonyd2wild/Qwen4-35B-A3B-DGX-Spark
