# IteraCompute/MiniCPM5-15B-A2.5B-NVFP4

## Resumen

MiniCPM5-15B-A2.5B-NVFP4 es una cuantizacion mixta de precision del modelo openbmb/MiniCPM5-15B-A2.5B, desarrollada por IteraCompute. El modelo base es un transformer de tipo Mixture-of-Experts (MoE) con 15.002.556.640 parametros totales y 2.500 millones de parametros activos por token, entrenado por OpenBMB y publicado bajo licencia Apache 2.0. Esta version cuantizada reduce el peso de los pesos de 27,95 GiB en BF16 a 9,69 GiB, lo que permite ejecutar el modelo en una unica GPU consumer de 16 GB o 24 GB.

El problema que resuelve esta cuantizacion es concreto: el checkpoint BF16 original no cabe en GPUs de 16 GB ni de 24 GB, lo que obligaba a usar hardware de 48 GB o superior. Al comprimir los pesos un 65,3%, el modelo pasa a ser desplegable en tarjetas como la RTX 5080, la RTX 5070 Ti o la RTX 5090, dejando ademas espacio para la cache KV y contextos largos de hasta 512K tokens.

La relevancia actual del modelo reside en su combinacion de razonamiento de competicion (se le atribuyen resultados de medalla de oro en IMO 2026 y CMO 2026), soporte de tool calling, generacion de codigo y una ventana de contexto de 512K tokens, todo ello en un formato cuantizado NVFP4 W4A16 compatible con vLLM y con las arquitecturas NVIDIA Blackwell. La cuantizacion preserva en BF16 nativo las capas de atencion con gating, los expertos compartidos, los routers MoE, los embeddings y el `lm_head`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (minicpm5_moe) con atencion gated y 28 capas |
| Parametros totales | 15.002.556.640 (15B) |
| Parametros activos | 2.500 millones (2.5B) por token |
| Longitud de contexto | 512K tokens (segun model card) |
| Tipos de cuantizacion | NVFP4 W4A16 (E2M1, group_size=16, escalas FP8-E4M3 por bloque); existe variante MXFP4 del mismo autor |
| Idiomas soportados | Ingles (en) y chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (compressed-tensors), 3 shards, 10,4 GB de repo |

## Arquitectura y entrenamiento

El modelo base es un transformer MoE con 28 capas de atencion gated (`use_gated_attention=true`) y 27 capas MoE. Cada capa MoE contiene 160 expertos enrutados con tres proyecciones cada una (gate_proj, up_proj, down_proj), ademas de un experto compartido por capa. La capa 0 es un MLP denso. El vocabulario y el `lm_head` tienen dimension 130.560 x 2.048. Los routers MoE (`mlp.gate`) incorporan un sesgo de correccion de puntuacion en FP32 (`e_score_correction_bias`) y estan entrenados con prefetch.

Esta version cuantizada, obra de IteraCompute, aplica NVFP4 E2M1 con `group_size=16` y escalas FP8-E4M3 por bloque a las 12.963 matrices FFN (MLP denso de la capa 0 mas 27 capas x 160 expertos x 3 proyecciones). El resto de tensores se mantiene en BF16 nativo byte a byte: las 28 capas de atencion gated (q, k, v, o), los 27 expertos compartidos, los routers MoE, los embeddings, el `lm_head` y las RMSNorm, sumando 2,54 GiB de tensores protegidos. La cuantizacion se construyo desde el commit fijado `7fb38b9e63b56bf2bf9558a961bccca65fc2d2b6` del modelo base, con sumas SHA256 y scripts abiertos en el repositorio de IteraCompute. No se dispone de informacion sobre el numero de tokens de entrenamiento ni sobre el proceso de RLHF/DPO del modelo base en la informacion proporcionada.

## Capacidades

- Generacion de texto y razonamiento de multiples pasos, con resultados de medalla de oro atribuidos en IMO 2026 y CMO 2026.
- Generacion y asistencia de codigo, con compatibilidad declarada con Codex, Claude Code y DeepSeek Harness.
- Tool calling y function calling.
- Razonamiento agentico multi-paso.
- Manejo de contextos largos de hasta 512K tokens gracias a la atencion gated preservada en BF16.
- Capacidades multilingues limitadas a ingles y chino.
- Despliegue en vLLM con `--trust-remote-code`, cache de prefijos y tensor parallelism 1.

## Casos de uso

- Razonamiento matematico y cientifico asistido: el modelo puede resolver problemas de competicion y cadenas de razonamiento largas, y su ventana de 512K permite incluir enunciados extensos, demostraciones parciales y contexto de referencia en una sola llamada.
- Generacion de codigo en produccion: al soportar tool calling y ser compatible con entornos tipo Codex o Claude Code, puede integrarse en pipelines de CI/CD para autocompletar, revisar y refactorizar codigo.
- Agentes autonomos multi-paso: los routers MoE preservados en BF16 mantienen la topologia de enrutamiento estable, lo que resulta adecuado para tareas agenticas que encadenan llamadas a herramientas y requieren coherencia a lo largo de muchas iteraciones.
- Analisis de documentos largos: con 512K tokens de contexto y atencion gated intacta, puede procesar informes, expedientes o bases de codigo completas sin truncar, manteniendo la recuperacion de informacion en posiciones lejanas.
- Despliegue en estaciones de trabajo con una sola GPU consumer: al ocupar 9,69 GiB de pesos, cabe en una RTX 5080 de 16 GB dejando unos 6 GiB para cache KV, lo que habilita prototipado e inferencia local sin hardware de datacenter.
- Atencion al cliente bilingue ingles-chino: el modelo puede gestionar conversaciones multi-turno en ambos idiomas con contexto largo, adecuado para soporte tecnico que requiera historial extenso.
- Servicio de inferencia con vLLM: la integracion nativa con `NVFP4A16` de vLLM y la cache de prefijos permiten montar un endpoint compatible con la API de OpenAI en una unica GPU Blackwell.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card unicamente reporta metricas de fidelidad de la cuantizacion:

| Metrica | Valor |
|---|---|
| SQNR medio de expertos (NVFP4) | 20,447 dB (RMSE aproximado 9,50%) |
| SQNR medio de expertos (MXFP4, variante) | 18,985 dB |
| Tamano de pesos BF16 (base) | 27,95 GiB |
| Tamano de pesos NVFP4 (esta version) | 9,69 GiB (-65,3%) |
| Tamano de pesos MXFP4 (variante) | 9,29 GiB (-66,8%) |
| Tensores protegidos en BF16/FP32 | 2,54 GiB |
| Tensores cuantizados NVFP4 + escalas | 7,15 GiB |

## Requisitos de hardware

- VRAM estimada para inferencia: 9,69 GiB de pesos mas cache KV; en GPUs de 16 GB quedan unos 6 GiB de margen y en GPUs de 24-32 GB quedan entre 14 y 22 GiB para contexto largo.
- GPU recomendadas: NVIDIA Blackwell, incluyendo RTX 5080, RTX 5070 Ti, RTX 5090, RTX PRO 6000 y B200. El formato NVFP4 requiere soporte de esta generacion.
- Cabe en GPU consumer: si, en RTX 5080 (16 GB), RTX 5070 Ti (16 GB) y RTX 5090 (24 GB). No cabe en el modelo base BF16 en 16 ni 24 GB.
- Opciones de despliegue: vLLM con `--trust-remote-code`, `--tensor-parallel-size 1` y `--enable-prefix-caching`. Para GPUs no Blackwell (RTX 3090, 4080, 4090, A100, H100 con Marlin W4A16, o AMD ROCm) el autor recomienda la variante MXFP4.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / tamano | Licencia | Hardware |
|---|---|---|---|---|---|
| MiniCPM5-15B-A2.5B-NVFP4 (este) | 15B totales / 2,5B activos | 512K | NVFP4 W4A16, 9,69 GiB | Apache 2.0 | 1x 16-32 GB Blackwell |
| MiniCPM5-15B-A2.5B-MXFP4 | 15B totales / 2,5B activos | 512K | MXFP4, 9,29 GiB | Apache 2.0 | 1x 12-16 GB+, Blackwell/Hopper/Ampere/ROCm |
| MiniCPM5-15B-A2.5B (BF16) | 15B totales / 2,5B activos | 512K | BF16, 27,95 GiB | Apache 2.0 | 1x 48 GB |

Las tres variantes comparten arquitectura y capacidades; difieren en el formato de cuantizacion, el tamano de pesos, la fidelidad (SQNR) y el rango de hardware compatible. No se dispone de datos de benchmarks comparativos con otros modelos de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- La cuantizacion NVFP4 introduce un error de reconstruccion en los pesos de los expertos (SQNR medio de 20,447 dB, RMSE aproximado del 9,50%), lo que puede degradar ligeramente tareas sensibles a la precision numerica frente al checkpoint BF16.
- El formato NVFP4 esta ligado a arquitecturas NVIDIA Blackwell; en GPUs Ampere, Hopper o AMD no es el formato recomendado y el autor sugiere la variante MXFP4.
- Idiomas soportados limitados a ingles y chino; el rendimiento en castellano no esta documentado y no deberia asumirse.
- Riesgo de alucinacion inherente a los modelos de lenguaje; no se documentan mitigaciones especificas en la model card.
- No se publican resultados de benchmarks de capacidades (MMLU, HumanEval, GSM8K) ni evaluaciones de sesgo en la informacion disponible.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta, por lo que no existe validacion comunitaria amplia.
- Aunque la licencia es Apache 2.0 y permite uso comercial, conviene verificar los terminos del modelo base y las dependencias de `--trust-remote-code` antes de desplegar en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/IteraCompute/MiniCPM5-15B-A2.5B-NVFP4
- Modelo base: https://huggingface.co/openbmb/MiniCPM5-15B-A2.5B
- Variante MXFP4: https://huggingface.co/IteraCompute/MiniCPM5-15B-A2.5B-MXFP4
- Repositorio de herramientas de cuantizacion: https://github.com/IteraCompute/qwen4-35b-a3b-quant
