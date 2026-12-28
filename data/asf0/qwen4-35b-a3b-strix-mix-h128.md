# asf0/Qwen4-35B-A3B-Strix-Mix-H128

## Resumen

Qwen4-35B-A3B-Strix-Mix-H128 es una cuantizacion especializada del modelo MoE Qwen/Qwen4-35B-A3B, publicada por el usuario asf0 y orientada en exclusiva al hardware AMD Strix Halo (arquitectura gfx1151, via la libreria libstrix). Se trata de una mezcla de cuantizacion con rotacion Hadamard-128 en los expertos enrutados, capas MoE con valores atipicos promovidas a W8, proyecciones densas en W8-g32 con Hadamard y un cabezal MTP destilado a profundidad 5.

El modelo conserva el pipeline multimodal image-text-to-text del modelo base, con 30.751.468.179 parametros totales y un repositorio de 51,3 GB que ocupa 48,0 GiB en disco. La propuesta no es una version "universal" del modelo, sino una compilacion optimizada para ejecutarse con kernels especificos del stack strix-vllm sobre NPU/GPU integrada de Strix Halo, lo que la hace relevante para desarrolladores que quieren desplegar modelos MoE de gran tamano en equipos con memoria unificada AMD.

La licencia es Apache 2.0 y el formato de pesos es safetensors, compatible con transformers. Su principal valor diferencial es mostrar un ejemplo de cuantizacion agresiva con calibracion KL-QAD de 160 pasos que mantiene precision cercana al BF16 (0,03566 de KLD en WikiText-2 a 2k) mientras reduce el peso a menos de 50 GiB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (qwen4_moe) con expertos enrutados cuantizados y cabezal MTP destilado (profundidad 5) |
| Parametros totales | 30.751.468.179 (metadatos del Hub) |
| Parametros activos | No disponible (el nombre indica A3B; cifra exacta no publicada) |
| Longitud de contexto | No disponible (evaluado a 2k y 8k) |
| Tipos de cuantizacion | LUT16-g16 con Hadamard-128 en expertos enrutados; W8-g32+H128 en capas densas; W8 en 3 capas MoE con valores atipicos; FP8 en PLE; MTP destilado |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (strix_overlay.safetensors + pesos principales) |

## Arquitectura y entrenamiento

El modelo base es un transformer de mezcla de expertos (qwen4_moe) con capacidades multimodales image-text-to-text. La cuantizacion aplica rotacion Hadamard-128 ponderada por Hessiana sobre los expertos enrutados con formato LUT16-g16, y promueve a W8 tres capas MoE con valores atipicos. Las proyecciones densas se almacenan al 100% en W8-g32+H128 dentro de un overlay separado (strix_overlay.safetensors, version strix_overlay_v1 con hadamard128=true), y las capas PLE ( apprendizaje posicional embebido ) se mantienen en FP8. Ademas, se incluye un cabezal MTP (multi-token prediction) destilado a profundidad 5 compuesto por 26 tensores, compatible con el receta de reemplazo asf0/Qwen4-35B-A3B-Strix-Ablate-v1.

El proceso de calibracion es un KL-QAD de 160 pasos de extremo a extremo. No hay informacion sobre el numero de tokens de entrenamiento del modelo base en los datos proporcionados, ni sobre si se uso RLHF o DPO. La innovacion mas destacable es la combinacion de rotacion Hadamard para reducir valores atipicos con un formato LUT (lookup table) de 16 niveles por grupo de 16 elementos, lo que permite ejecuci0n de kernels fusionados en Strix Halo a traves de NPU XDNA2 para prefill y GPU para decode.

## Capacidades

- Generacion de texto multimodal image-text-to-text (entrada de imagenes y texto).
- Razonamiento y matematicas; el autor reporta 245/250 en GSM8K emparejado con BF16.
- Soporte para modo thinking desactivable (evaluacion GSM8K realizada con thinking off).
- Capacidad de prediccion multi-token (MTP) integrada para decodificacion especulativa.
- Answer generation con contexto de al menos 8k tokens (evaluado en prefill).
- No hay datos explicitos sobre tool calling o function calling en la informacion disponible.
- No hay datos explicitos sobre capacidades de audio en la informacion disponible.
- Multilingue: no disponible.

## Casos de uso

- Despliegue local en estaciones de trabajo con AMD Strix Halo: el modelo cabe en 48,0 GiB de disco y esta disenado para ejecutarse via Docker con strix-vllm, permitiendo inferencia multimodal (imagen + texto) sin GPU dedicada NVIDIA. Es adecuado por el uso de memoria unificada y kernels especificos para gfx1151.
- Protototipado de agentes multimodales sobre NPU XDNA2: el prefill acelerado en NPU (3.385 tok/s a 2k y 4.040 tok/s a 8k) permite procesar imagenes y documentos largos en entornos con recursos energeticos limitados.
- Evaluacion de cuantizacion para investigadores: la receta KL-QAD de 160 pasos, Hadamard-128 y LUT16-g16 sirve como referencia reproducible para estudiar perdida de precision en MoE de ~30B con 0,03566 de KLD respecto a BF16 a 2k.
- Generacion de codigo asistida en local con soporte de decodificacion MTP: el cabezal MTP destilado a profundidad 5 puede acelerar la generacion de tokens en tareas de autocompletado y respuesta a comandos dentro del IDE.
- Razonamiento matematico con GSM8K-friendly decoding: el modelo mantiene 98,0% de acierto en GSM8K emparejado (n=250) con thinking off, lo que lo hace apto para asistentes de resolucion de problemas escolares o tutors automatizados.
- Mcp/research sobre textos e imagenes largos: el prefill a 8k con 4.040 tok/s y un contexto evaluado de al menos 8k permite tareas de resumen de documentos con tablas e ilustraciones en pipelines batch.
- Benchmarking y validacion de referencia para optimizaciones strix_overlay_v1: util como modelo de prueba para validar nuevas versiones de libstrix y kernels Hadamard-128 antes de aplicar la tecnica a modelos mas grandes.

## Benchmarks y rendimiento

Datos proporcionados por el autor en Strix Halo (gfx1151, strix-vllm), WikiText-2 held-out depth=2048 y GSM8K emparejado con BF16 (n=250, thinking off):

| Metrica | Valor |
|---|---|
| BOS-KLD @ 2k (STRIX_NPU=1, vs BF16) | 0.03566 (p95 = 0.1548, 92.77% top-1, PPL 3.762 -> 3.777, +0.40%) |
| Paired GSM8K (n=250, vs BF16 243/250) | 245/250 (98.0%) (+5/-3, McNemar p = 0.7266) |
| XDNA2 NPU Prefill (banks3, had=1) | 3,385 tok/s (2k) / 4,040 tok/s (8k, +17.1% vs GPU) |
| Plain Decode @ 2k | 53.7-55.3 tok/s |

No hay resultados publicados de MMLU, HumanEval ni otros benchmarks en la informacion disponible.

## Requisitos de hardware

- Requiere AMD Strix Halo (gfx1151) con la libreria asf0/libstrix (imagen Docker strix-vllm) para kernels LUT16, W5 y Hadamard-128 fusionados, y carga de strix_overlay_v1.
- Tamano en disco: 48,0 GiB (repositorio 51,3 GB); se necesita memoria unificada o VRAM suficiente para cargar el modelo completo, aproximadamente 48 GiB mas overhead de activaciones y contexto.
- No cabe en GPUs consumer tipicas (RTX 4090 con 24 GB) sin re-cuantizacion adicional; la version proporcionada esta pensada para memoria unificada de Strix Halo.
- Despliegue recomendado: Docker compose con recipes/qwen4-35b-strix-mix.yaml del repositorio libstrix.
- Para GPUs NVIDIA/AMD con vLLM stock se debe usar la coleccion GSQ-RCO Universal W4A16 (vLLM) del mismo autor, no este modelo.
- Rendimiento reportado: prefill NPU 3,385 tok/s a 2k y 4,040 tok/s a 8k; decode 53,7-55,3 tok/s a 2k.
- Alternativas de despliegue estandar (llama.cpp, Ollama, TGI): no disponibles para este formato; el modelo depende de libstrix.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| asf0/Qwen4-35B-A3B-Strix-Mix-H128 | 30.751.468.179 totales | No disponible (evaluado a 8k) | KLD 0.03566 @2k, GSM8K 245/250 | Apache 2.0 | Hugging Face + libstrix |
| Qwen/Qwen4-35B-A3B (BF16 base) | No disponible | No disponible | Referencia BF16 de la comparacion | No disponible | Hugging Face |
| asf0/Qwen4-35B-A3B-Strix-Ablate-v1 | No disponible | No disponible | Compatible como reemplazo de MTP | No disponible | Hugging Face |
| asf0 GSQ-RCO Universal W4A16 (coleccion vLLM) | No disponible | No disponible | No disponible | No disponible | Hugging Face |

La comparativa detallada con otros modelos MoE de ~30B no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la informacion proporcionada; al derivar de Qwen4-35B-A3B hereda los sesgos del modelo base, no documentados aqui.
- Riesgo de alucinacion: no se han publicado tasas de alucinacion; la cuantizacion introduce un 7,23% de diferencia en top-1 respecto a BF16 a 2k, lo que puede afectar tareas sensibles.
- Limitacion de hardware: el modelo es exclusivo para AMD Strix Halo (gfx1151); no funciona con vLLM stock en NVIDIA/AMD sin la coleccion GSQ-RCO.
- Limitacion de licencia: Apache 2.0 permite uso comercial con atribucion, pero los pesos derivan de Qwen/Qwen4-35B-A3B, cuya licencia debe verificarse antes de redistribuir o usar en produccion.
- Compatibilidad: el overlay strix_overlay_v1 exige versiones especificas de libstrix; los cambios de version pueden romper la carga.
- La evaluacion se ha hecho con thinking off, depth=2048 y n=250 en GSM8K, por lo que la precision a contextos mucho mayores o con thinking activado no esta verificada.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta: es un artefacto reciente sin validacion comunitaria extensa.

## Enlaces

- Hugging Face: https://huggingface.co/asf0/Qwen4-35B-A3B-Strix-Mix-H128
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Repositorio libstrix: https://github.com/asf0/libstrix
- Receta Docker: https://github.com/asf0/libstrix/blob/main/docker/recipes/qwen4-35b-strix-mix.yaml
- Coleccion GSQ-RCO Universal W4A16 (vLLM): https://huggingface.co/collections/asf0/gsq-rco-universal-w4a16-vllm-6b2b65be55a93c00ea0d837c
- Modelo compatible Ablate: asf0/Qwen4-35B-A3B-Strix-Ablate-v1 (https://huggingface.co/asf0/Qwen4-35B-A3B-Strix-Ablate-v1)
