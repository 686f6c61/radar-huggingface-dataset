# local-inference-lab/hyperflare-offload-predictors

## Resumen

Hyperflare Offload Predictors es un paquete de pesos auxiliares (no un modelo de lenguaje en si) publicado por local-inference-lab bajo licencia Apache 2.0. Contiene predictores entrenados de tipo `ShadowRecurDepthAttn` junto con particiones knapsack no uniformes por capa, disenados para decidir que expertos de un modelo Mixture-of-Experts (MoE) deben precargarse desde RAM a VRAM (DMA) y desde NVMe a RAM (staging) antes de que el router los solicite. El objetivo es reducir los fallos de cache en despliegues MoE con offloading en tres niveles (VRAM / RAM del host / NVMe).

El repositorio incluye cuatro subdirectorios, cada uno con un checkpoint autocontenido para un modelo objetivo distinto: GLM-5.3-Flash (42 capas x 288 expertos, H=4096, top-8), Qwen3.8-Flash-Next (48 x 512, H=2560, top-10), DeepSeek-V4.1-Flash (40 x 384, H=5120, top-6) y una variante TrellisMX de 2,35 bpw de DeepSeek-V4.1-Flash. Cada predictor tiene entre 56 y 116 millones de parametros aprendidos y pesa entre 107,5 y 221,2 MiB en safetensors BF16, dentro de un repo de 1,3 GB.

Su relevancia es practica: los modelos MoE de gran escala no caben en VRAM consumer ni en muchas GPUs de datacenter, y el offloading a RAM/NVMe introduce latencias de transferencia. Un predictor de lookahead permite solapar la transferencia con la ejecucion de capas anteriores, convirtiendo un cuello de botella de ancho de banda en un problema de prediccion con metricas medibles (recall, PR-AUC y cobertura de ventana especulativa).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | `ShadowRecurDepthAttn`: encoder compartido con adaptadores LoRA por capa, GRU recurrente entre capas, atencion causal en el eje de profundidad (4 cabezas, d_attn=256), trunk SwiGLU con modulacion FiLM y cabezas de scoring duales (DMA y NVMe) |
| Parametros totales | Entre 56,3 M y 115,9 M por subdirectorio (GLM-5.3: 112.576.864; Qwen3.8: 56.289.792; DeepSeek-V4.1: 96.643.712; DeepSeek-V4.1 TrellisMX: 115.920.334) |
| Parametros activos | No aplica (no es un MoE; es un predictor auxiliar para modelos MoE) |
| Longitud de contexto | No disponible (opera por capa sobre estados ocultos, no sobre secuencias de texto) |
| Tipos de cuantizacion | Pesos en BF16; metadatos de calibracion en FP32; no se documentan cuantizaciones alternativas |
| Idiomas soportados | No disponible (no procesa texto directamente) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (`model.safetensors`, `knapsack.safetensors`), mas `config.json`, `knapsack_profile.json` y `metrics.json` |

## Arquitectura y entrenamiento

El predictor `ShadowRecurDepthAttn` se ejecuta en un stream CUDA auxiliar durante la ejecucion de los expertos enrutados de la capa `l`, y puntua expertos futuros en dos horizontes: prefetch DMA de RAM a VRAM (`l + k_dma`, con clamp a `l + 1` en la ultima capa fuente) y staging de NVMe a RAM (`l + k_nvme` cuando `l + k_nvme < L`). La entrada combina una proyeccion canonica compartida del estado oculto (`shared.p_in`, `[D, H]`), adaptadores LoRA de bajo rango por capa (`L{l}.lora_a`, `L{l}.lora_b`), y embeddings de experto ponderados por el enrutamiento (`L{l}.e_emb`, `[E, E_dim]`) proyectados mediante `shared.e_up`. Un GRU compartido con Pre-RMSNorm mantiene un estado recurrente `s_l` a lo largo de la profundidad MoE, y una atencion causal de cuatro cabezas (`d_attn=256`, dimension de cabeza 64) opera sobre `[s_0, ..., s_l]`.

El trunk compartido consta de cuatro bloques SwiGLU con Pre-RMSNorm modulados por tensores FiLM por capa (`L{l}.film_g`, `L{l}.film_b` de forma `[4, D]`), mas un bloque FiLM-SwiGLU adicional para el horizonte NVMe (`shared.nv.*`). Las cabezas de scoring destilan el router denso y se pliegan algebraicamente en matrices `L{l}.q_dma_w/b` y `L{l}.q_nvme_w/b`, que se puntuan como residuales frente a los pesos congelados del router objetivo (`gamma * h_l @ W_tgt^T + feat @ Q^T + b`). Las puntuaciones se convierten en margenes top-k relativos a la fila (`score - 0.5 * (s_(k) + s_(k+1))`) y se calibran con Platt (`L{l}.meta`) para el gating de probabilidad de union sobre tokens de draft especulativos. Ademas, los Embed-Reshapers de capas tempranas (`embed_L0..L3`) son MLPs residuales SiLU de dos capas (`R=256`) que predicen las capas MoE 0..3 inmediatamente despues del lookup de embeddings. No se documenta en la informacion disponible el volumen de datos de entrenamiento, la composicion del dataset ni si se empleo RLHF o DPO.

## Capacidades

- Prediccion de expertos futuros en dos horizontes (DMA RAM-VRAM y staging NVMe-RAM) para modelos MoE.
- Scoring calibrado con margenes top-k y calibracion Platt para gating de union probabilistica.
- Soporte de ventana especulativa de draft de 4 tokens (`W=4 Cov`) para cobertura de fallos de VRAM.
- Particiones knapsack no uniformes por capa, con tablas de asignacion incluidas en los safetensors.
- Perfiles de reutilizacion empirica de expertos (`knapsack_profile.json`) y metricas por capa (`metrics.json`).
- Modo de despliegue alternativo: `--offload-predictor none` (solo demanda) o `--offload-predictor direct` (proyeccion directa con pesos cero).
- Integracion con `hyperflare-recipes` y el ABI `AsyncTransfer` v1 de Helios.
- No es un modelo generativo: no produce texto, codigo ni razonamiento; su salida son puntuaciones de probabilidad por experto.

## Casos de uso

- Inferencia MoE en GPU consumer con offloading: cargar un MoE grande (por ejemplo, DeepSeek-V4.1-Flash con 40 capas x 384 expertos) manteniendo solo una fraccion de expertos en VRAM y usando el predictor para precargar los expertos que el router solicitara en las siguientes capas, reduciendo la latencia de transferencia PCIe.
- Servidores con jerarquia VRAM/RAM/NVMe: emplear el horizonte `k_nvme=4` para preparar en RAM los expertos que se necesitaran cuatro capas mas adelante, evitando lecturas sincronas desde disco durante el decode.
- Decodificacion especulativa en modelos MoE: usar la calibracion Platt y el gating de union para cubrir los fallos de VRAM de una ventana de draft de 4 tokens con una tasa de falsos positivos controlada (5% o 10%).
- Ajuste de presupuesto de memoria por capa: aplicar las tablas knapsack no uniformes para asignar slots de VRAM de forma desigual segun la reutilizacion empirica de cada capa, en lugar de un reparto uniforme.
- Evaluacion comparativa de estrategias de offloading: usar `metrics.json` y `knapsack_profile.json` para comparar el predictor aprendido frente a la proyeccion directa del router (`h_l @ W_tgt^T`) en trayectorias de decode autoregresivo retenidas.
- Despliegue en modo demanda: cuando no se quiere coste de inferencia del predictor, usar `knapsack.safetensors` con `--offload-predictor none` para mantener las particiones y horizontes sin ejecutar la red neuronal.
- Investigacion sobre prediccion de routing en MoE: reutilizar la arquitectura `ShadowRecurDepthAttn` (GRU de profundidad + atencion causal en el eje de capas + FiLM) como base para estudiar lookahead de enrutamiento en otros modelos MoE.

## Benchmarks y rendimiento

Metricas de decode autoregresivo retenido en BF16 exacto, comparando `ShadowRecurDepthAttn` frente a la proyeccion directa del router sin parametros (`h_l @ W_tgt^T`). `W=4 Cov @ 5% / 10% FP` mide la cobertura de union de fallos de VRAM en una ventana especulativa de 4 tokens con un 5% y un 10% de sobrecoste por falsos positivos.

| Modelo y horizonte | Recall top-16 directo | Recall top-16 aprendido | PR-AUC fallo VRAM directo | PR-AUC fallo VRAM aprendido | Cov W=4 @ 5% / 10% FP directo | Cov W=4 @ 5% / 10% FP aprendido |
|---|---|---|---|---|---|---|
| GLM-5.3 DMA (`k=1`, 41 capas) | 0,8776 | 0,9245 | 0,7597 | 0,8280 | 0,4183 / 0,5401 | 0,4974 / 0,6343 |
| GLM-5.3 NVMe (`k=4`, 38 capas) | 0,6743 | 0,8155 | 0,4927 | 0,6654 | 0,2348 / 0,3147 | 0,3560 / 0,4683 |
| Qwen3.8 DMA (`k=2`, 47 capas) | 0,6741 | 0,9153 | 0,5063 | 0,8326 | 0,2074 / 0,2803 | 0,4812 / 0,5891 |
| Qwen3.8 NVMe (`k=4`, 44 capas) | No disponible | No disponible | No disponible | No disponible | No disponible | No disponible |

Los datos de DeepSeek-V4.1-Flash y de la variante TrellisMX no aparecen completos en la informacion proporcionada.

## Requisitos de hardware

- VRAM para el predictor: entre 107,5 y 221,2 MiB por checkpoint en BF16, segun el subdirectorio; es un coste adicional al de los expertos del modelo objetivo.
- Espacio en disco del repo: 1,3 GB en total para los cuatro checkpoints y sus ficheros auxiliares.
- GPU: el predictor se ejecuta en un stream CUDA auxiliar; se requiere una GPU NVIDIA con capacidad de streams concurrentes. No se especifican modelos concretos (A100, H100, RTX 4090) en la informacion disponible.
- GPU consumer: el predictor en si cabe en cualquier GPU con mas de 250 MiB libres de VRAM; el limite real lo impone el modelo MoE objetivo y su presupuesto de offloading.
- Despliegue: integrado en `hyperflare-recipes` con el ABI `AsyncTransfer` v1 de Helios; no se documentan soportes para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; las metricas publicadas son de calidad de prediccion (recall, PR-AUC, cobertura), no de velocidad de inferencia.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Hyperflare Offload Predictors | Predictor de enrutamiento para offloading MoE | 56,3 M - 115,9 M por checkpoint | No aplica | Recall top-16 hasta 0,9245 (GLM-5.3 DMA) | Apache 2.0 | Hugging Face, libreria `hyperflare` |
| Proyeccion directa del router (`h_l @ W_tgt^T`) | Baseline sin parametros | 0 | No aplica | Recall top-16 hasta 0,8776 (GLM-5.3 DMA) | No aplica | Incluida como modo `--offload-predictor direct` |
| No disponible | - | - | - | - | - | - |

No se han identificado en la informacion disponible otros predictores de offloading MoE comparables.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no genera texto, codigo ni respuestas; solo puntua expertos para planificacion de transferencias.
- Los predictores estan entrenados especificamente para la geometria MoE de cada modelo objetivo (numero de capas, expertos, dimension oculta y top-k); no son transferibles sin reentrenamiento a otras arquitecturas.
- El rendimiento depende de la calibracion Platt y de los umbrales de falsos positivos; las metricas publicadas se limitan a trayectorias de decode autoregresivo retenidas y no cubren todos los regimenes de carga.
- Los datos de benchmarks para DeepSeek-V4.1-Flash y la variante TrellisMX no estan completos en la informacion disponible.
- No se documentan sesgos, idiomas soportados ni riesgos de alucinacion porque el componente no procesa contenido linguistico.
- La licencia Apache 2.0 permite uso comercial, pero el despliegue real esta condicionado por las licencias de los modelos MoE objetivo (GLM-5.3-Flash, Qwen3.8-Flash-Next, DeepSeek-V4.1-Flash).
- Requiere GPU NVIDIA con soporte de streams CUDA concurrentes y el runtime `hyperflare-recipes` con el ABI `AsyncTransfer` v1; no hay soporte documentado para backends alternativos.
- El repo tiene 0 descargas y 4 likes en el momento de la consulta, lo que indica un componente muy reciente y con poca validacion externa.

## Enlaces

- Hugging Face: https://huggingface.co/local-inference-lab/hyperflare-offload-predictors
- Modelo objetivo GLM-5.3-Flash: https://huggingface.co/lukealonso/GLM-5.3-Flash-NVFP4
- Modelo objetivo Qwen3.8-Flash-Next: https://huggingface.co/local-inference-lab/Qwen3.8-Flash-Next-NVFP4
- Modelo objetivo DeepSeek-V4.1-Flash: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1017
- Variante TrellisMX 2.35 bpw: https://huggingface.co/local-inference-lab/DeepSeek-V4.1-Flash-1017-TrellisMX-2.35bpw-Offload-FLARE
