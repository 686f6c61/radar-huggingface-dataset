# IteraCompute/gemma-4-E2B-NVFP4

## Resumen
`IteraCompute/gemma-4-E2B-NVFP4` es una cuantizacion NVFP4 en formato `compressed-tensors` (W4A16) del modelo multimodal `google/gemma-4-E2B`, publicada por IteraCompute. Se trata de un modelo *any-to-any* (`Gemma4ForConditionalGeneration`) que procesa texto, imagen y audio, y cuya arquitectura base es un transformer con torres de vision y audio y tablas PLE (Per-Layer Embeddings).

El objetivo de esta variante es reducir la huella de memoria del modelo BF16 original (`9.54 GiB`) hasta `7.06 GiB` (-26,0%), lo que permite ejecutarlo en una unica GPU de 6-8 GB de VRAM (RTX 3060, RTX 4060, GPU de portatil). Para ello cuantiza 245 matrices lineales del backbone de lenguaje a FP4 de dos niveles (E2M1, grupo 16, escala de bloque FP8 E4M3 y escala global FP32), manteniendo en BF16 nativo la torre de vision, la torre de audio, las tablas y proyecciones PLE, los embeddings y todas las normalizaciones (6,09 GiB protegidos).

Es relevante porque demuestra un caso de compresion de un modelo multimodal completo -no solo del backbone de texto- sin degradar las modalidades auxiliares, con compatibilidad directa con vLLM en arquitecturas Ampere, Ada, Hopper y Blackwell y licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal *any-to-any* (`Gemma4ForConditionalGeneration`) con torre de vision, torre de audio y tablas PLE |
| Parametros totales | No disponible (el autor no publica el recuento) |
| Parametros activos | No disponible |
| Longitud de contexto | 32.768 tokens (valor usado en el script de despliegue; no confirmado como limite maximo del modelo) |
| Tipos de cuantizacion | NVFP4 W4A16 (`compressed-tensors`, `nvfp4-pack-quantized`): E2M1 de dos niveles, grupo 16, escala de bloque FP8 E4M3 + escala global FP32; backbone en BF16 para torres, PLE, embeddings y normas |
| Idiomas soportados | Ingles, chino, multilingue |
| Licencia | Apache 2.0 (heredada de `google/gemma-4-E2B`) |
| Formato de pesos | `safetensors` en 3 shards (`7.06 GiB` / `7.58 GB`), formato `compressed-tensors`; repositorio de 7,6 GB |

## Arquitectura y entrenamiento
El modelo base es `google/gemma-4-E2B`, un modelo de la familia Gemma 4 con pipeline `any-to-any` y etiquetas que indican soporte de multimodalidad de imagen, audio y texto. Estructura verificable a partir de la informacion disponible: un backbone de lenguaje de tipo transformer con 245 matrices lineales cuantizables, mas una torre de vision, una torre de audio, tablas y proyecciones PLE, `embed_tokens`, `layer_scalar` y capas de normalizacion (6,09 GiB en BF16).

El trabajo de esta publicacion es exclusivamente de post-entrenamiento por cuantizacion: no se indica reentrenamiento ni cambio en los datos de entrenamiento. Se desconoce el numero de tokens de entrenamiento, la composicion del dataset y si hubo RLHF o DPO, ya que el README solo documenta el procedimiento de cuantizacion. La innovacion tecnica concreta es el esquema NVFP4 de dos niveles (grupo de 16, escala de bloque FP8 E4M3, escala global FP32) aplicado a 0,97 GiB de matrices lineales empaquetadas, con una reconstruccion medida de SQNR de 20,444 dB de media (minimo 20,15 dB, RMSE equivalente del 9,50%) sobre 2.501 tensores de salida frente a la revision `433813a6` del modelo upstream. Los pesos cuantizados se validan con divisibilidad por grupo de 16, formas de doble escala, ausencia de `NaN`/`Inf` y sumas SHA256 (`SHA256SUMS`).

## Capacidades
- Generacion de texto y razonamiento en modo multimodal *any-to-any* (entrada de texto, imagen y audio segun el pipeline declarado).
- Comprension de imagenes mediante la torre de vision conservada en BF16 (descripcion, VQA, extraccion de informacion de documentos y capturas).
- Procesamiento de audio mediante la torre de audio, tambien en BF16.
- Conversacion multilingue con soporte declarado de ingles, chino y multilingue.
- Capacidades de lenguaje propias del backbone Gemma 4 (razonamiento, codigo y matematicas se infieren del modelo base; el autor no publica evaluaciones especificas).
- Compatible con `transformers` y con el formato `compressed-tensors` para su uso en vLLM.
- Soporte de tool calling, funcionamiento como agente y modo *thinking*: no documentado en la informacion disponible.

## Casos de uso
- Asistentes multimodales en portatil o PC de gama media: con 7,06 GiB de pesos, el modelo entra en una RTX 3060 o RTX 4060 de 6-8 GB y permite IA local sin servidor, algo imposible con el BF16 original de 9,54 GiB.
- Analisis de documentos con imagenes en el *edge*: descripcion de capturas, facturas y formularios por la torre de vision en BF16, ejecutable en estaciones de trabajo con GPU unica.
- Transcripcion y consulta de audio local: la torre de audio preservada en BF16 permite tareas de audio-a-texto y preguntas sobre contenido hablado sin cuantizacion adicional en esa rama.
- Despliegue con vLLM en produccion ligera: el formato `compressed-tensors` `nvfp4-pack-quantized` se sirve directamente con `vllm serve` sobre Ampere, Ada, Hopper y Blackwell, con `--max-model-len 32768` y `--gpu-memory-utilization 0.90`.
- Prototipado de pipelines *any-to-any* en CI/entornos de integracion continua: el menor peso acelera la carga de shards (3 archivos) y reduce el coste de GPU en runners.
- Chat multilingue en ingles y chino: util para aplicaciones con usuarios de ambos idiomas que necesitan respuestas en contexto con hasta 32.768 tokens.
- Aplicaciones de privacidad por diseno: ejecutar el modelo completamente en local evita el envio de imagenes y audio a APIs externas.

## Benchmarks y rendimiento
El `model-index` del autor declara la entrada `gemma-4-E2B-NVFP4` con la lista de resultados vacia (`results: []`). No se han publicado resultados de benchmarks en la informacion disponible.

Metricas de cuantizacion publicadas por el autor (no son benchmarks de tareas):

| Metrica | BF16 upstream (`google/gemma-4-E2B`) | NVFP4 (`IteraCompute`) |
|---|---|---|
| Huella del artefacto | 9,54 GiB (1 shard) | 7,06 GiB (3 shards, -26,0%) |
| Matrices lineales cuantizadas | ninguna | 245 (0,97 GiB empaquetadas) |
| Precision BF16 protegida | modelo completo | 6,09 GiB (vision, audio, PLE, embeddings y normas) |
| SQNR de reconstruccion | referencia | 20,444 dB de media (min 20,15 dB; RMSE 9,50%) |
| GPU minima | 1 x 16 GB | 1 x 6-8 GB |

## Requisitos de hardware
- VRAM estimada para los pesos: 7,06 GiB en NVFP4; el BF16 original requiere 9,54 GiB, de modo que esta variante ahorra algo mas de 2,5 GiB.
- GPU recomendadas: segun el autor, 1 x 6-8 GB como minimo (RTX 3060, RTX 4060, GPU de portatil). El formato `compressed-tensors` NVFP4 es compatible con Ampere, Ada, Hopper y Blackwell; el texto menciona rutas Marlin / Blackwell para W4A16.
- Cabe en GPU de consumo: si, en tarjetas de 8 GB como RTX 3060 Ti, RTX 4060 y RTX 3070; en 6 GB depende del margen para KV cache y activaciones, no cuantificadas en la informacion disponible.
- Opciones de despliegue: vLLM (`>=0.8.5`, con `--dtype bfloat16`, `--max-model-len 32768`, `--gpu-memory-utilization 0.90`), libreria `transformers` (`>=4.51.0`) y `compressed-tensors`. No se indica soporte de llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles (no se publican mediciones).

## Comparativa con modelos similares

| Modelo | Formato / cuantizacion | Peso en disco | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `IteraCompute/gemma-4-E2B-NVFP4` | NVFP4 W4A16 (`compressed-tensors`) | 7,06 GiB | 32.768 tokens en el script de despliegue | Apache 2.0 | Hugging Face (0 descargas, 0 likes en el momento de la consulta) |
| `google/gemma-4-E2B` | BF16 nativo | 9,54 GiB | no disponible | Apache 2.0 | Hugging Face (upstream) |
| `IteraCompute/gemma-4-E2B-MXFP4` | MXFP4 (OCP) | no disponible | no disponible | Apache 2.0 | Hugging Face (mencionado en el README) |

No hay datos de benchmarks que permitan comparar rendimiento entre estas variantes ni con modelos de otra familia del mismo tamano; no disponible.

## Limitaciones y advertencias
- La cuantizacion introduce error numerico: el autor reporta un SQNR medio de 20,444 dB y un RMSE equivalente del 9,50% en la reconstruccion de pesos, con un minimo de 20,15 dB. No hay evaluaciones de tareas que cuantifiquen el impacto real en calidad; asumir perdida en tareas sensibles a precision (matematicas, extraccion literal, audio) hasta validarlo.
- El formato NVFP4 W4A16 depende de kernels y versiones recientes: se exigen `vllm>=0.8.5`, `transformers>=4.51.0` y el paquete `compressed-tensors`. En entornos sin soporte NVFP4 habra que recurrir al modelo BF16 upstream.
- La torre de vision, la de audio, las PLE, los embeddings y las normas permanecen en BF16, por lo que el ahorro de memoria es modesto (26%) frente a modelos solo de texto equivalentes.
- El contexto usado en el ejemplo de despliegue es de 32.768 tokens, no confirmado como maximo nativo; superarlo puede no estar soportado.
- Idiomas: solo se declaran ingles, chino y "multilingue" sin listado; el castellano no esta confirmado, por lo que su calidad no puede darse por garantizada.
- Riesgo de alucinacion inherente al modelo base: no se aportan tasas de error ni evaluaciones de fidelidad.
- Licencia Apache 2.0 heredada, sin restricciones adicionales declaradas por IteraCompute para uso comercial; conviene verificar los terminos del modelo upstream `google/gemma-4-E2B`.
- Modelo recien publicado (creado y actualizado el 2026-12-31) con 0 descargas y 0 likes: no existe validacion independiente de la comunidad ni informes de fallos.
- El repositorio incluye contenido promocional del ecosistema de IteraCompute (API, IteraBot, enlaces comerciales); no afecta a los pesos, pero no debe confundirse con documentacion tecnica verificada.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/IteraCompute/gemma-4-E2B-NVFP4
- Modelo base upstream: https://huggingface.co/google/gemma-4-E2B
- Variante MXFP4: https://huggingface.co/IteraCompute/gemma-4-E2B-MXFP4
- Perfil de IteraCompute en Hugging Face: https://huggingface.co/IteraCompute
- Coleccion de cuantizaciones FP4/FP8: https://huggingface.co/collections/IteraCompute/nvfp4-mxfp4-and-fp8-open-weight-quantizations-174-models-6b17b7402d966c3919ccd775
- Repositorio de `compressed-tensors`: https://github.com/vllm-project/compressed-tensors
- Notebook de reproduccion en Colab: https://colab.research.google.com/github/IteraCompute/qwen4-35b-a3b-quant/blob/main/notebooks/60_colab_gemma_4_e2b_nvfp4_mxfp4.ipynb
- Catalogo de modelos de IteraCompute: https://iteracompute.com/models/
- API de IteraCompute: https://iteracompute.com/ y https://iteracompute.com/docs.html
- IteraBot Desktop: https://iteracompute.com/harness/ y https://apps.microsoft.com/detail/9MT45W3LQC6N
