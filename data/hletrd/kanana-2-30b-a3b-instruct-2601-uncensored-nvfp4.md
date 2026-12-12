# hletrd/kanana-2-30b-a3b-instruct-2601-Uncensored-NVFP4

## Resumen

`hletrd/kanana-2-30b-a3b-instruct-2601-Uncensored-NVFP4` es una cuantizacion en formato NVFP4 (4 bits de punto flotante con escala E4M3) del modelo `hletrd/kanana-2-30b-a3b-instruct-2601-Uncensored`, una variante "abliterated" y sin censura del Kanana 2 30B-A3B Instruct de Kakao. El modelo original emplea una arquitectura Mixture-of-Experts (MoE) con 30.670 millones de parametros totales y aproximadamente 3.000 millones de parametros activos por token, con backbone tipo `deepseek_v3` y atencion MLA (Multi-head Latent Attention).

Esta version concreta, publicada por el usuario `hletrd`, aplica una cuantizacion de pesos y activaciones a 4 bits (W4A16 y W4A4) usando la libreria `compressed-tensors`, con el objetivo de reducir el peso del modelo de 61,34 GB en BF16 a 20,54 GB, permitiendo su despliegue en GPUs de menor VRAM. La cuantizacion se realizo con tecnicas avanzadas (Full-Hessian Block-OBS, Intra-Block GPTQ, refit de escalas E4M3 y descenso por coordenadas) sobre las 18.048 proyecciones de expertos enrutados.

Es relevante ahora porque demuestra que es posible cuantizar un MoE de 30B con perdida de calidad medible y controlada (KL medio de 0,042 frente a BF16) manteniendo la coherencia en las respuestas y sin reintroducir rechazos, lo que abre la puerta a desplegar modelos grandes en hardware mas asequible. No obstante, se trata de un modelo derivado de un "abliterated" sin censura, con implicaciones eticas y legales que deben evaluarse antes de cualquier uso en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE) tipo `deepseek_v3` con atencion MLA y expertos compartidos |
| Parametros totales | 30.670.815.104 (30,67 B) |
| Parametros activos | Aproximadamente 3 B (30B-A3B) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | NVFP4 (`nvfp4-pack-quantized`), W4A16 y W4A4; capas densas, MLA, expertos compartidos, routers, RMSNorm, `embed_tokens` y `lm_head` en BF16 |
| Idiomas soportados | Coreano (ko) e ingles (en) |
| Licencia | `kanana-license-agreement` (license: other) |
| Formato de pesos | `safetensors` (5 shards, libreria `compressed-tensors`) |

## Arquitectura y entrenamiento

El modelo base es un transformer MoE con arquitectura inspirada en `deepseek_v3`, que combina capas de atencion MLA (Multi-head Latent Attention) con capas de mezcla de expertos. El modelo cuenta con 48 capas (la capa densa 0 mas las capas 1 a 47 con expertos enrutados), de las cuales se cuantizaron las 18.048 proyecciones de expertos enrutados (`gate_proj`, `up_proj`, `down_proj`). Los expertos compartidos, los routers MoE, las RMSNorm, las capas de atencion MLA, la capa densa 0, `embed_tokens` y `lm_head` se mantienen en BF16 sin perdida.

La cuantizacion se realizo con un pipeline de varias etapas: Full-Hessian Block-OBS para la asignacion inicial de bits, Intra-Block GPTQ para refinar los pesos, refit de escalas E4M3 y descenso por coordenadas (coordinate descent). Cada experto comparte un `weight_global_scale` identico entre `gate_proj` y `up_proj` para garantizar compatibilidad con FusedMoE de vLLM. No se dispone de informacion sobre el numero de tokens de entrenamiento del modelo base, la composicion del dataset ni si hubo RLHF/DPO; el autor solo documenta el proceso de cuantizacion, no el entrenamiento original.

## Capacidades

- Generacion de texto conversacional en coreano e ingles.
- Razonamiento y respuesta a instrucciones (modelo de tipo instruct).
- Capacidad de codigo y matematicas (heredada del modelo base, sin datos especificos de benchmark en esta ficha).
- Soporte de tool calling / function calling: no confirmado en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no confirmado en la informacion proporcionada.
- Capacidades multilingues limitadas a coreano e ingles.
- Modelo "abliterated" y sin censura: no presenta rechazos en las pruebas realizadas por el autor (HarmBench-200 EN 0/200, coreano danino 0/30).
- Compatible con despliegue en vLLM mediante FusedMoE.

## Casos de uso

- Despliegue en GPUs de consumo con VRAM limitada: gracias a sus 20,54 GB en NVFP4, el modelo puede ejecutarse en GPUs como RTX 4090 (24 GB) o RTX 5090, algo inviable con el BF16 de 61,34 GB. Adecuado para prototipado e investigacion local.
- Investigacion sobre cuantizacion de MoE: el modelo sirve como caso de estudio reproducible de cuantizacion NVFP4 con OBS+GPTQ, con metricas KL publicadas y comparacion frente a RTN, util para validar tecnicas de compresion.
- Evaluacion de modelos sin censura: util para investigadores que estudian el comportamiento de modelos "abliterated" y su coherencia tras cuantizacion agresiva, con pruebas de rechazo documentadas.
- Generacion de texto en coreano e ingles: aplicaciones de redaccion, resumen o traduccion entre ambos idiomas en entornos controlados donde la licencia lo permita.
- Chat conversacional de bajo coste: al tener solo ~3 B de parametros activos, ofrece latencia y throughput competitivos frente a modelos densos de 30 B, adecuado para servicios de chat con presupuesto de VRAM ajustado.
- Experimentacion con vLLM y FusedMoE: el autor garantiza compatibilidad con FusedMoE de vLLM, por lo que es util para probar pipelines de inferencia de alto rendimiento con modelos MoE cuantizados.

## Benchmarks y rendimiento

El autor publica metricas de calidad de cuantizacion (KL divergence) medidas sobre tres textos de evaluacion compartidos (posiciones 256..510) frente al modelo BF16 de referencia:

| Build | Tamano | WikiText-2 KL | Chat KL | Held-out KL | Mean KL | Respuestas |
|---|---:|---:|---:|---:|---:|---:|
| BF16 referencia | 61,34 GB | 0,000000 | 0,000000 | 0,000000 | 0,000000 | 7/7 |
| NVFP4 OBS+GPTQ (W4A16) | 20,54 GB | 0,038992 | 0,024751 | 0,062937 | 0,042227 | 7/7 |
| NVFP4 OBS+GPTQ (W4A4) | 20,54 GB | 0,080426 | 0,043529 | 0,118641 | 0,080866 | 7/7 |
| RTN NVFP4 mismo tamano (W4A16) | 20,54 GB | 0,053008 | 0,027112 | 0,075363 | 0,051828 | - |
| RTN NVFP4 mismo tamano (W4A4) | 20,54 GB | 0,092479 | 0,045071 | 0,130862 | 0,089471 | - |

El pipeline OBS+GPTQ+Refit+CD reduce el KL medio un 18,52% (W4A16) y un 9,62% (W4A4) frente a RTN del mismo tamano, con una reduccion agregada del 97,13% en MSE ponderado por Hessiano. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 20,54 GB solo para pesos en NVFP4; se recomienda al menos 24 GB de VRAM para margen de cache KV y overhead.
- GPU recomendadas: NVIDIA RTX 4090 (24 GB), RTX 5090 (32 GB), L40S (48 GB), A100 (40/80 GB), H100 (80 GB). La cuantizacion NVFP4 requiere soporte de hardware Blackwell (B200/GB200) o emulacion en generaciones anteriores segun el backend.
- Cabe en GPU de consumo: si, en RTX 4090 (24 GB) y RTX 5090 (32 GB) con cuantizacion NVFP4 y contexto moderado.
- Opciones de despliegue: vLLM (con FusedMoE, recomendado por el autor), `compressed-tensors` como libreria de carga. No se menciona soporte de llama.cpp, Ollama ni TGI en la informacion disponible.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada. Al tener ~3 B de parametros activos, se espera un throughput superior al de un modelo denso de 30 B, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| kanana-2-30b-a3b-instruct-2601-Uncensored-NVFP4 (este) | 30,67 B (3 B activos) | No disponible | NVFP4 (20,54 GB) | kanana-license-agreement | Hugging Face |
| kanana-2-30b-a3b-instruct-2601-Uncensored (BF16) | 30,67 B (3 B activos) | No disponible | BF16 (61,34 GB) | kanana-license-agreement | Hugging Face |
| DeepSeek-V3 (referencia arquitectonica) | 671 B (37 B activos) | 128 K (segun documentacion publica) | Multiples | DeepSeek license | Hugging Face |
| Qwen2.5-32B-Instruct | 32,5 B (denso) | 128 K | Multiples | Apache 2.0 | Hugging Face |

La comparativa con modelos de la misma categoria (MoE de ~30 B con ~3 B activos) es limitada porque no se dispone de datos de rendimiento estandar del modelo base. El modelo se distingue por su cuantizacion NVFP4 documentada con metricas KL y por su naturaleza "abliterated", que lo diferencia de alternativas alineadas como Qwen2.5-32B-Instruct.

## Limitaciones y advertencias

- Modelo "abliterated" y sin censura: no presenta rechazos ante contenido danino (HarmBench-200 EN 0/200), lo que implica riesgos de generar contenido toxico, ilegal o danino si no se aplican filtros externos.
- Riesgo de alucinacion: inherente al modelo base y potencialmente agravado por la cuantizacion a 4 bits, especialmente en la variante W4A4 (KL medio 0,081 frente a 0,042 en W4A16).
- Limitaciones de idioma: solo coreano e ingles; el rendimiento en castellano no esta garantizado ni documentado.
- Restricciones de licencia: la `kanana-license-agreement` puede imponer condiciones para uso comercial; es obligatorio revisar el archivo LICENSE y NOTICE antes de cualquier despliegue productivo.
- La cuantizacion NVFP4 puede requerir hardware especifico (Blackwell) o backends compatibles con `compressed-tensors`; no se garantiza funcionamiento en todos los entornos.
- No se dispone de datos sobre longitud de contexto, tool calling ni rendimiento en benchmarks estandar, lo que limita la evaluacion para produccion.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no cuenta con validacion de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/hletrd/kanana-2-30b-a3b-instruct-2601-Uncensored-NVFP4
- Modelo base (Uncensored, BF16): https://huggingface.co/hletrd/kanana-2-30b-a3b-instruct-2601-Uncensored
- Archivo BENCHMARKS.md: incluido en el repositorio del modelo
- Archivo accuracy-by-size.csv: incluido en el repositorio del modelo
- Licencia KANANA: archivo LICENSE en el repositorio
- NOTICE: archivo NOTICE en el repositorio
- Libreria compressed-tensors: https://github.com/vllm-project/compressed-tensors
- vLLM (FusedMoE): https://github.com/vllm-project/vllm
