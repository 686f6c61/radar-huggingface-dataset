# BobClawblaw/DeepSeek-V4.1-Flash-1214-EXL3-3.0bpw-dense6bpw-mcg

## Resumen

DeepSeek-V4.1-Flash-1214-EXL3-3.0bpw-dense6bpw-mcg es una cuantizacion EXL3 de tercera generacion del modelo base deepseek-ai/DeepSeek-V4.1-Flash-1214, publicada por el usuario BobClawblaw. No es un modelo entrenado desde cero, sino un checkpoint cuantizado con EXL3 (ExLlamaV3) orientado especificamente a Apple Silicon de 256 GB y 512 GB (M3 Ultra / M5 Ultra) mediante el runtime TensorFold con backend Metal 4 NAX Wave 5. El objetivo es reducir un modelo nativo de 475,3 GiB (FP8 denso + FP4 en expertos enrutados) a unos 199,0 GiB de pesos residentes en memoria unificada, manteniendo una ventana de contexto de 1M (1.048.576) tokens.

La cuantizacion emplea un esquema mixto: 3,0 bpw EXL3 para los expertos MoE enrutados (384 expertos, top-6), 6,0 bpw EXL3 para las proyecciones densas y 8,0 bpw EXL3 para el LM head, dejando sin modificar embeddings, normas, routers, torre de vision y los cabezales DSpark mtp.0..2. El codebook mcg con halves=6 habilita kernels Metal 4 NAX alineados a 8 bytes sin sobrecarga ALU. Segun la model card, la perdida de fidelidad es muy baja: +0,815 % de Delta PPL global y -0,091 % en codigo frente al modelo nativo FP8+FP4.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con atencion densa y expertos enrutados (top-6 de 384), mas cabezales DSpark mtp.0..2 y torre de vision |
| Parametros totales | no disponible (el recuento de parametros del repo no esta verificado) |
| Parametros activos | no disponible |
| Longitud de contexto | 1.048.576 tokens (1M) con pool KV compartido (TF_DSV41_POOL_TOKENS=1048576) |
| Tipos de cuantizacion | EXL3 mixta: 3,0 bpw (expertos enrutados, halves=6, mcg_6), 6,0 bpw (proyecciones densas, halves=12, mcg_12), 8,0 bpw (lm_head, halves=16, mul1_16); embeddings, normas, routers, vision y DSpark en nativo |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (EXL3), con tablas Engram externas empaquetadas en SSD (model-00047/00048) |

## Arquitectura y entrenamiento

El modelo base DeepSeek-V4.1-Flash-1214 es un transformer MoE con 384 expertos enrutados y top-6 activos, proyecciones densas en atencion y shared_experts, y un modulo Engram con tablas externas L1 y L14. Incluye ademas una torre de vision (259 tensores consolidados en el shard 1), cabezales DSpark mtp.0..2 para decodificacion especulativa y un vocabulario de 129.280 tokens. El checkpoint upstream se distribuye en FP8 denso con escalas UE8M0 32x32 y FP4 en los expertos enrutados, con embeddings, normas, routers y torre de vision en BF16.

Esta ficha no entrena el modelo: aplica cuantizacion EXL3 con Hessianos completos en cascada sobre 256 muestras mixtas de prosa, codigo, matematicas y razonamiento. El codebook mcg_6 permite kernels Metal 4 NAX alineados a 8 bytes sin sobrecarga ALU. La residencia en memoria unificada se gestiona con iogpu.wired_limit_mb=235520, y las tablas Engram se mantienen en SSD sin ocupar RAM cableada. No se dispone de datos sobre el numero de tokens de entrenamiento del modelo base, la composicion del dataset ni si se aplico RLHF o DPO.

## Capacidades

- Generacion de texto y razonamiento en modo thinking on/off (la model card menciona etiquetas think).
- Generacion de codigo con fidelidad practicamente identica al modelo nativo (96,08 % Top-1 en el split Code).
- Razonamiento matematico: 50/50 en GSM8K-50 con thinking off segun la model card.
- Capacidades multimodales de vision: torre de vision nativa con soporte para hasta 64 imagenes.
- Decodificacion especulativa mediante cabezales DSpark (mtp.0..2).
- Contexto largo de hasta 1M tokens con pool KV compartido.
- Soporte de tool calling y agentes: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible.

## Casos de uso

- Analisis de repositorios completos en local: con 1M tokens de contexto, el modelo puede cargar arboles de codigo extensos y responder preguntas sobre arquitectura o dependencias sin trocear el contexto, todo en un Mac de 256 GB.
- Asistente de programacion offline en Apple Silicon: la fidelidad en codigo (-0,091 % Delta PPL, 96,08 % Top-1) permite usar el modelo como copiloto local sin depender de APIs externas.
- Procesamiento de documentacion tecnica extensa: el split Technical muestra +1,629 % Delta PPL, suficiente para resumen y extraccion sobre manuales largos.
- Razonamiento matematico asistido: GSM8K-50 al 100 % con thinking off lo hace apto para tutoria o verificacion de ejercicios en entornos educativos locales.
- Analisis de imagenes tecnicas: la torre de vision con hasta 64 imagenes permite revisar capturas de pantalla, diagramas o figuras de papers en un flujo multimodal.
- Evaluacion de modelos y benchmarking local: el checkpoint sirve para reproducir comparativas EXL3 frente a FP8+FP4 en hardware Apple, con dossiers y gates publicados por el autor.
- Despliegue en estaciones de trabajo con memoria unificada: 199,0 GiB de pesos mas 8,6 GiB de KV compartido y 8,1 GiB de DSpark caben en 221,1 GiB cableados en un M5 Ultra de 256 GB.

## Benchmarks y rendimiento

Evaluacion de logits en FP64 sobre 65.472 tokens y el vocabulario completo de 129.280 tokens, comparando la cuantizacion 3.0 bpw mcg con el modelo nativo 1214 FP8+FP4:

| Split | PPL nativo | PPL 3.0 bpw mcg | Delta PPL | KL FP64 | Top-1 | Top-5 |
|---|---:|---:|---:|---:|---:|---:|
| Overall | 7,204 | 7,262 | +0,815 % | 0,0462 | 92,23 % | 99,63 % |
| Code | 2,228 | 2,226 | -0,091 % | 0,0347 | 96,08 % | 99,74 % |
| Wiki | 7,148 | 7,190 | +0,584 % | 0,0526 | 91,10 % | 99,62 % |
| C4 | 13,507 | 13,662 | +1,144 % | 0,0501 | 90,90 % | 99,51 % |
| Technical | 12,515 | 12,719 | +1,629 % | 0,0477 | 90,85 % | 99,63 % |

Cualificacion en Apple M5 Ultra de 256 GB con contexto de 1M y DSpark activado:

- Logic Gate de 10 preguntas: 10/10 con thinking off (64,2 tok/s) y 10/10 con thinking on (58,6 tok/s).
- GSM8K-50 con thinking off: 50/50 (100 %).
- No se han publicado resultados de MMLU, HumanEval u otros benchmarks estandar en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM cableada estimada: 199,0 GiB de pesos mas 5,4 GiB de kernels NAX, 8,6 GiB de KV compartido (1M) y 8,1 GiB de DSpark, total 221,1 GiB en un Mac de 256 GB; en 512 GB con 8 pools de 1M, 27,1 GiB de KV.
- GPU recomendadas: Apple M3 Ultra o M5 Ultra con 256 GB o 512 GB de memoria unificada. No hay soporte documentado para GPU NVIDIA.
- GPU de consumo: no cabe en ninguna GPU consumer (RTX 4090, etc.) por el tamano de pesos.
- Opciones de despliegue: TensorFold con backend Metal 4 NAX Wave 5 (commit 8cf1d914ad), con variables TF_DSV41_POOL_TOKENS, TF_DSV41_ENGRAM_DIR y TF_DSV41_ASSETS; iogpu.wired_limit_mb=235520. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Throughput medido: 64,2 tok/s con thinking off y 58,6 tok/s con thinking on en M5 Ultra de 256 GB.
- Requisito adicional: empaquetar las tablas Engram 1214 (model-00047/00048) en SSD con el Engram packer de TensorFold.

## Comparativa con modelos similares

| Modelo | Tamano en disco | Contexto | Licencia | Hardware objetivo | Notas |
|---|---|---|---|---|---|
| DeepSeek-V4.1-Flash-1214 (nativo FP8+FP4) | 475,3 GiB | 1M | MIT | Servidores con GPU | Referencia de calidad; no cabe en Mac de 256 GB |
| DeepSeek-V4.1-Flash-1214-EXL3-3.0bpw-dense6bpw-mcg | 222,2 GB de repo; 199,0 GiB residentes | 1M | MIT | Apple Silicon 256/512 GB | Esta ficha; +0,815 % Delta PPL global |
| DeepSeek-V4.1-Flash-1214-EXL3-2.5bpw-dense6bpw-mcg | no disponible | 1M | MIT | Apple Silicon 256 GB con mas margen | Version de menor bpw para mas headroom de macOS |

No se dispone de datos sobre otros modelos comparables de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- Es una cuantizacion, no un modelo original: la calidad depende del modelo base y de la calibracion; el split Technical pierde +1,629 % de PPL frente al nativo.
- Requiere hardware Apple Silicon de gama alta (M3/M5 Ultra con 256 GB o mas); no es desplegable en GPU NVIDIA ni en equipos de consumo.
- Depende de una version concreta de TensorFold (commit 8cf1d914ad) y de variables de entorno especificas; cambios de version pueden romper la carga.
- Las tablas Engram 1214 son distintas de las de la version 1017 y deben empaquetarse aparte; usar tablas incorrectas degrada el modelo.
- El recuento de parametros del repo no esta verificado y no debe usarse para estimar VRAM.
- No hay informacion sobre sesgos, idiomas soportados ni riesgo de alucinacion especifico de esta cuantizacion.
- Licencia MIT: permite uso comercial, pero el modelo base y las dependencias (TensorFold) pueden tener sus propias condiciones.
- El checkpoint tiene 195 descargas y 0 likes; es un artefacto de nicho sin validacion comunitaria amplia.

## Enlaces

- Hugging Face: https://huggingface.co/BobClawblaw/DeepSeek-V4.1-Flash-1214-EXL3-3.0bpw-dense6bpw-mcg
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
- Version 2.5 bpw: https://huggingface.co/BobClawblaw/DeepSeek-V4.1-Flash-1214-EXL3-2.5bpw-dense6bpw-mcg
- Recipe turnkey: https://recipes.c21r.com/recipe/deepseek-v41-flash-1214-exl3-m5-ultra/
- Dossier 256 GB M5 Ultra: https://recipes.c21r.com/target/dsv41-1214-exl3-3bpw-mcg-m5/20261215-032352-quick/
- Gate de prefill 128K: https://recipes.c21r.com/target/dsv41-1214-exl3-3bpw-mcg-m5/20261215-032227-prefill/
- Logic Gate de 10 preguntas: https://recipes.c21r.com/logic/dsv41-1214-exl3-3bpw-mcg-m5/
- Dossier 512 GB: https://recipes.c21r.com/target/dsv41-1214-exl3-3bpw-mcg-m5-ultra/20261214-225417-quick/
- Repo de recetas: https://github.com/BobClawblaw/deepseek-v41-flash-1214-exl3-m5-ultra
- TensorFold PR #7717: https://github.com/ashhart/TensorFold/pull/7717
- Commit de TensorFold: https://github.com/BobClawblaw/TensorFold/commit/8cf1d914ad42f8560ef261d3cef69e86ce924db8
- Mirror de TensorFold: https://recipes.c21r.com/BobClawblaw/TensorFold/
