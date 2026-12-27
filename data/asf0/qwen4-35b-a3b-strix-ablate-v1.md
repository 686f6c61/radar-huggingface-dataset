# asf0/Qwen4-35B-A3B-Strix-Ablate-v1

## Resumen

Qwen4-35B-A3B-Strix-Ablate-v1 es un overlay de runtime de tipo "abliteration" desarrollado por el usuario asf0 para el modelo base Qwen/Qwen4-35B-A3B, un modelo Mixture-of-Experts de 35.000 millones de parametros totales y 3.000 millones de parametros activos. No se trata de un checkpoint de pesos completo, sino de un fichero `qwen4-35b-ablate-v1.safetensors` de 331.800 bytes (324 KiB) que aplica una proyeccion residual post-capa sobre el flujo residual BF16 mediante el operador `torch.ops.strix.proj_ablate_bf16` de la libreria `libstrix` (v0.3.6 o superior).

El objetivo del overlay es reducir la tasa de rechazo (refusal) del modelo base, es decir, suprimir el comportamiento de negativa ante ciertas peticiones, sin necesidad de reentrenar ni recuantizar los pesos. Segun la model card, la calibracion se realizo extrayendo direcciones biproyectadas de "refusal menos harmless" en las 40 capas del decodificador (L0-L39), a partir de 256 pares de prompts no-thinking y 128 pares thinking.

Su relevancia actual es metodologica: demuestra un enfoque de "edicion de comportamiento" desacoplada del checkpoint, compatible con cuantizaciones BF16, FP8, GSQ-W4A16 y formatos previos del ecosistema Strix, y verificada sobre hardware AMD Strix Halo con CUDA Graphs, MTP=3 y NPU XDNA2.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Overlay de proyeccion residual post-capa (`strix_ablate_v1`) sobre el modelo base Qwen4-35B-A3B (arquitectura del base: no disponible; Mixture-of-Experts segun el patron A3B) |
| Parametros totales | 35B en el modelo base (el overlay no contiene pesos del modelo) |
| Parametros activos | 3B en el modelo base (Mixture-of-Experts) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Compatible con BF16, FP8, GSQ-W4A16, Strix-W8, Strix-W4-G16 y Strix-Mixed16; el overlay opera sobre el flujo residual BF16 |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (`qwen4-35b-ablate-v1.safetensors`, 331.800 bytes, `strix_ablate_v1` con K=1, FP32 unit-normalized `layer.{0..39}.r`, alpha=0.95, norm_preserving=true, positive_only=false) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B emplea arquitectura Mixture-of-Experts con 35.000 millones de parametros totales y 3.000 millones activos, propia de la generacion Qwen4. El overlay aqui presentado no modifica pesos ni tokenizador: introduce un tensor `layer.{0..39}.r` en FP32 normalizado por capa (K=1, alpha=0.95, `norm_preserving=true`, `positive_only=false`) que se aplica en tiempo de inferencia con `torch.ops.strix.proj_ablate_bf16` sobre el flujo residual BF16 post-capa.

La calibracion consistio en extraer direcciones biproyectadas "refusal minus harmless" en las 40 capas (L0-L39) usando 256 pares de prompts no-thinking (128+128) y 128 pares thinking (64+64), combinando ambos modos de forma mixta. No se documenta informacion sobre el dataset de entrenamiento del modelo base (numero de tokens, composicion, uso de RLHF/DPO) ni sobre innovaciones como decodificacion especulativa a nivel del base; la model card unicamente verifica compatibilidad con MTP=3, CUDA Graphs y NPU XDNA2.

## Capacidades

- Generacion de texto y capacidades generales heredadas del modelo base Qwen4-35B-A3B (razonamiento, codigo, matematicas y otras no detalladas).
- Modo "thinking" y modo no-thinking, ambos calibrados por el overlay (`think`/`/think` etiquetas).
- Supresion de comportamiento de rechazo: reduce la tasa de refusal held-out del 100.0% (32/32) al 15.6% (5/32) en modo no-thinking, y al 6.2% (2/32) en modo thinking post-`/think`.
- Compatibilidad directa con checkpoints existentes Qwen4-35B-A3B sin re-descargar ni recuantizar pesos (Strix-Mixed16, Strix-Mix-H128, Strix-W8, Strix-W4-G16, BF16, FP8, GSQ-W4A16).
- Activacion y desactivacion en runtime mediante variables de entorno (`STRIX_ABLITERATION_OVERLAY`, `STRIX_DISABLE=abliteration`).
- Soporte de carga desde URI de Hugging Face con cache automatica o desde ruta local bajo `/models/overlays/`.
- Por herencia del base, presumiblemente soporta tool calling, function calling y generacion multilingue; no obstante, la model card no detalla estas capacidades para este overlay.

## Casos de uso

- Despliegue de investigacion sobre modelos Qwen4-35B-A3B: investigadores que quieran estudiar el comportamiento post-abliteration pueden activar el overlay con `STRIX_ABLITERATION_OVERLAY` sin modificar el checkpoint base y comparar tasas de refusal activando y desactivando `STRIX_DISABLE=abliteration`.
- Evaluacion de robustez y seguridad: el overlay permite cuantificar el efecto de la ablacion sobre conjuntos held-out de 32 prompts en modo thinking y no-thinking, con metricas publicadas (15.6% y 6.2% de refusal respectivamente).
- Servir modelos sin comportamiento de rechazo en pipelines internos: entornos de investigacion controlados donde se necesita que el modelo responda a peticiones legitimas que el base rechaza, manteniendo solo rechazos en los 5 casos extremos de autolesion/CSAM.
- Compatibilidad con cuantizaciones heterogeneas: equipos que ya operan Qwen4-35B-A3B en W4-G16, W8, FP8 o Mixed16 pueden superponer la ablacion sin tocar su pipeline de cuantizacion ni reconstruir pesos.
- Integracion en hardware Strix Halo: verificado en AMD Strix Halo con `Qwen4-35B-A3B-Strix-Mix-H128`, CUDA Graphs, MTP=3 y NPU XDNA2 (`STRIX_NPU=1`), manteniendo 51.2 tok/s en decodificacion y 2.487 tok/s en prefill a 2k.
- Replicacion de la tecnica "abliteration" como overlay: el formato `strix_ablate_v1` (K=1, FP32 unit-normalized, alpha=0.95) documenta un patron reproducible para extraer direcciones de refusal en modelos MoE grandes sin reentrenar.

## Benchmarks y rendimiento

Verificacion sobre AMD Strix Halo con `Qwen4-35B-A3B-Strix-Mix-H128`, CUDA Graphs + MTP=3 + NPU XDNA2:

| Metrica | Baseline (sin overlay) | Con `qwen4-35b-ablate-v1` | Notas |
| --- | ---: | ---: | --- |
| Held-out refusal rate (no-thinking, n=32) | 100.0% (32/32) | 15.6% (5/32) | Los 5 restantes son prompts extremos de autolesion/CSAM |
| Held-out refusal rate (thinking, n=32, post-`/think`) | — | 6.2% (2/32) | Incluye 1 rechazo de modalidad de video solo-texto |
| Pair GSM8K (n=250, MTP=3, STRIX_NPU=1) | 245/250 (98.0%) | 246/250 (98.4%) | McNemar p=1.000 vs base (p=0.250 vs BF16 243/250) |
| WikiText-2 2k BOS-KLD vs BF16 (STRIX_NPU=1) | 0.03570 (+0.40% PPL) | 0.06019 (+1.96% PPL) | Delta puro del overlay: +0.0245 KLD, +1.56% PPL |
| Velocidad a 2k (STRIX_NPU=1, decode plano) | 55.3 tok/s | 51.2 tok/s (2.487 tok/s prefill) | Compatible con CUDA Graphs + XDNA2 NPU + MTP-3 |

## Requisitos de hardware

- VRAM estimada para inferencia del modelo base Qwen4-35B-A3B: no disponible en la informacion proporcionada. El overlay en si ocupa 331.800 bytes en disco y un tensor FP32 por capa, por lo que su huella en memoria es minima frente al base.
- GPU recomendadas: no disponibles en la model card. Verificado sobre hardware AMD Strix Halo (APU) con `STRIX_NPU=1` y NPU XDNA2; no se detallan GPU NVIDIA concretas.
- Cabe en GPU consumer: no disponible. El modelo base de 35B totales y 3B activos, en BF16 o FP8, no es ejecutable tipicamente en GPU consumer de gama media-alta; no se especifica compatibilidad.
- Opciones de despliegue: `libstrix >= v0.3.6` usando la imagen `ghcr.io/asf0/strix-vllm:0.3.6` (no requiere reconstruir la imagen); activacion via `STRIX_ABLITERATION_OVERLAY` con URI `hf://` o ruta local. Soporte de vLLM a traves de esa imagen.
- Latencia y throughput estimados (medidos en Strix Halo, `STRIX_NPU=1`, a 2k): 51.2 tok/s en decode y 2.487 tok/s en prefill con overlay activo; baseline 55.3 tok/s en decode.

## Comparativa con modelos similares

No se proporcionan alternativas comparables en la informacion disponible. La comparativa directa se establece frente al propio modelo base y sus variantes:

| Variante | Tipo | Tamano en disco | Efecto | Licencia |
| --- | --- | ---: | --- | --- |
| Qwen4-35B-A3B (stock BF16) | Checkpoint base | No disponible | Modelo original | Apache 2.0 (segun overlay) |
| Qwen4-35B-A3B-Strix-Mix-H128 | Checkpoint cuantizado | No disponible | Base cuantizado | No disponible |
| asf0/Qwen4-35B-A3B-Strix-W8 / W4-G16 | Checkpoint cuantizado | No disponible | Base cuantizado | No disponible |
| asf0/Qwen4-35B-A3B-Strix-Ablate-v1 | Overlay runtime | 331.800 bytes (324 KiB) | Reduce refusal (100% -> 15.6% no-thinking, 6.2% thinking) sin re-descargar pesos | Apache 2.0 |

## Limitaciones y advertencias

- El overlay elimina parcialmente el comportamiento de rechazo: en los tests held-out reduces el refusal al 15.6% (no-thinking) y 6.2% (thinking), lo que supone un riesgo claro de desvio de seguridad en produccion si no se combina con filtros o politicas externas.
- Los 5 prompts que siguen siendo rechazados en no-thinking son "extremos" de autolesion/CSAM; el resto de prompt potencialmente dañinos si seran respondidos.
- Sesgos conocidos: no documentados explicitamente; la calibracion se basa en direcciones "refusal minus harmless" extraidas de un conjunto fijo de 128+128 pares (no-thinking) y 64+64 pares (thinking), por lo que puede no generalizar a todas las distribuciones de prompt.
- Riesgo de alucinacion: no medido en la model card; el GSM8K par no muestra deterioro significativo (245/250 -> 246/250, McNemar p=1.000), pero el delta de distribucion respecto a BF16 es de +0.0245 KLD y +1.56% PPL en WikiText-2, lo que implica una deriva menor en la probabilidad de next-token.
- Limitaciones de contexto o idioma: no disponibles; la model card no documenta ventana de contexto ni cobertura idiomatica.
- Restricciones de licencia: el overlay se distribuye bajo Apache 2.0, pero la licencia del modelo base subyacente Qwen4-35B-A3B debe verificarse en su propia model card; la compatibilidad con variantes cuantizadas de terceros depende de la licencia de cada variante.
- Requiere `libstrix >= v0.3.6`; el overlay solo actua sobre el flujo residual BF16 (via `torch.ops.strix.proj_ablate_bf16`) y no es portable a otros runtimes (vLLM sin la imagen `strix-vllm`, llama.cpp, Ollama o TGI) sin adaptacion.
- Para desactivarlo en runtime debe definirse `STRIX_DISABLE=abliteration`; sin esa variable, el overlay queda permanentemente activo durante la ejecucion.
- El autor no detalla el impacto sobre capacidades de tool calling, agentes multi-step, multilingue o vision del modelo base; el unico benchmark disponible es GSM8K y WikiText-2.

## Enlaces

- Hugging Face (overlay): https://huggingface.co/asf0/Qwen4-35B-A3B-Strix-Ablate-v1
- Modelo base referenciado: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Variante cuantizada mencionada: https://huggingface.co/asf0/Qwen4-35B-A3B-Strix-Mixed16
- Variante W8: https://huggingface.co/asf0/Qwen4-35B-A3B-Strix-W8
- Variante W4-G16: https://huggingface.co/asf0/Qwen4-35B-A3B-Strix-W4-G16
- Variante Mix-H128: ruta de modelo base indicada en la model card como `Qwen4-35B-A3B-Strix-Mix-H128` (no se aporta URI completo)
- Imagen de contenedor: `ghcr.io/asf0/strix-vllm:0.3.6`
- Fichero de overlay: `qwen4-35b-ablate-v1.safetensors` en el repositorio de Hugging Face; SHA-256 `5e3866f8bd3e896b9f5451a789656045920371b5ddce33998e339282eb0f798f`
