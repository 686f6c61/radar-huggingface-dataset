# local-inference-lab/hyperflare-offload-predictors

## Resumen

Hyperflare MoE Offload Predictors es un paquete de pesos auxiliares, no un modelo de lenguaje generativo. Lo publica el colectivo local-inference-lab y contiene predictores entrenados que anticipan que expertos de una red Mixture-of-Experts (MoE) se van a activar en capas futuras, junto con particiones no uniformes de tipo knapsack para descargar pesos de expertos en una jerarquia de tres niveles: VRAM, RAM del host y NVMe. El objetivo es reducir las penalizaciones de latencia de los sistemas de offloading de expertos en inferencia local, prefetching los expertos correctos antes de que el router real los demande.

El repositorio incluye dos paquetes independientes: uno para GLM-5.3-Flash (42 capas, 288 expertos, hidden 4096, top-8) y otro para Qwen3.8-Flash-Next (48 capas, 512 expertos, hidden 2560, top-10). Cada paquete contiene pesos del predictor `ShadowRecurDepthAttn` en BF16, metadatos de calibracion por capa, Embed-Reshapers para las cuatro primeras capas y tablas de asignacion knapsack. El tamano total del repo es de 0,3 GB, con 214,8 MiB para GLM-5.3 y 107,5 MiB para Qwen3.8.

Es relevante para quienes despliegan modelos MoE de gran tamano en hardware con VRAM limitada: los predictores mejoran de forma medible la cobertura de aciertos de VRAM frente a la proyeccion directa del router, sin modificar el modelo base. La libreria asociada es `hyperflare`, con ABI `AsyncTransfer` v1 de Helios y recetas de `hyperflare-recipes`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | `ShadowRecurDepthAttn` (GRU recurrente entre capas, atencion causal en eje de profundidad, tronco SwiGLU con modulacion FiLM, cabezas de scoring duales) |
| Parametros totales | 112.576.864 (paquete glm53) y 56.289.792 (paquete qwen38) |
| Parametros activos | No aplica (predictor denso, no MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Pesos del predictor en BF16; metadatos de calibracion por capa en FP32; no se documentan otras cuantizaciones |
| Idiomas soportados | No disponible (no es un modelo linguistico) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (`model.safetensors`, `knapsack.safetensors`) + JSON de configuracion y metricas |

## Arquitectura y entrenamiento

El predictor `ShadowRecurDepthAttn` se ejecuta en un stream CUDA auxiliar concurrentemente con la ejecucion de expertos enrutados de la capa `l`, y puntua expertos futuros en dos horizontes: prefetch DMA de RAM a VRAM en `l + k_dma` (con clamp a `l + 1` en la ultima capa fuente) y staging en caliente de NVMe a RAM en `l + k_nvme` cuando `l + k_nvme < L`. La arquitectura combina un encoder compartido de hidden states con adaptadores de bajo rango por capa (`lora_a`, `lora_b`) y embeddings de experto ponderados por routing; un estado recurrente GRU con Pre-RMSNorm compartido a lo largo de la profundidad MoE; atencion causal de cuatro cabezas (dimension 256, cabeza 64) sobre la secuencia de estados `[s_0, ..., s_l]`; y un tronco de cuatro bloques SwiGLU compartidos modulados por FiLM con escala y desplazamiento por capa, mas un bloque adicional para el horizonte NVMe.

Las cabezas de scoring se obtienen plegando algebraicamente cabezas de destilacion de hidden states densos en matrices `q_dma` y `q_nvme` por capa, y se puntuan como residuos contra los pesos congelados del router objetivo (`gamma * h_l @ W_tgt^T + feat @ Q^T + b`). Las puntuaciones se convierten en margenes top-k relativos a la fila y se calibran con Platt (`L{l}.meta`) para el gating de probabilidad de union sobre tokens draft especulativos. Las Embed-Reshapers de capas tempranas (`embed_L0..L3`) son MLP residuales SiLU de dos capas en BF16 (rango 256) que predicen las capas MoE 0 a 3 inmediatamente tras el lookup de embeddings. Los horizontes configurados son `k_dma=1`, `k_nvme=4` para GLM-5.3 y `k_dma=2`, `k_nvme=4` para Qwen3.8; el router de GLM usa sigmoide con bias y el de Qwen softmax. No se documenta el volumen de datos de entrenamiento ni si hubo RLHF/DPO.

## Capacidades

- Prediccion de activacion futura de expertos MoE en dos horizontes (DMA RAM-VRAM y staging NVMe-RAM).
- Scoring calibrado con probabilidades de union para ventanas especulativas de 4 tokens draft.
- Particionado knapsack no uniforme por capa para asignacion de slots de experto entre los tres niveles de memoria.
- Perfil empirico de reutilizacion de expertos por capa (`knapsack_profile.json`) para despliegues con `--offload-predictor none` o `direct`.
- Integracion con `ignition export` de la libreria `hyperflare` y ABI `AsyncTransfer` v1 de Helios.
- Soporte de dos geometrias MoE concretas: GLM-5.3-Flash y Qwen3.8-Flash-Next.
- No genera texto, no razona, no hace tool calling ni soporta agentes; es infraestructura de inferencia.

## Casos de uso

- Despliegue de GLM-5.3-Flash en una GPU consumer con VRAM insuficiente para todos los expertos: el predictor `glm53` prefetcha a VRAM los expertos de la capa `l+1` mientras se ejecuta la capa `l`, reduciendo misses de VRAM frente a la proyeccion directa del router (recall top-16 de 0,9245 frente a 0,8776 en el horizonte DMA).
- Servicio de inferencia de Qwen3.8-Flash-Next con jerarquia VRAM/RAM/NVMe: el paquete `qwen38` eleva el recall top-16 de 0,6741 a 0,9153 en el horizonte DMA y de 0,6029 a 0,8811 en NVMe, lo que se traduce en menos transferencias fallidas por token.
- Decodificacion especulativa con ventana de 4 tokens: el gating de union calibrado con Platt permite cubrir los expertos de varios tokens draft con un presupuesto de falsos positivos controlado (5 % o 10 %), util en pipelines de baja latencia.
- Ajuste de la asignacion de memoria en nodos con NVMe rapido: las tablas knapsack no uniformes por capa permiten dimensionar cuantos slots de experto residen en VRAM, RAM y disco segun el perfil de reutilizacion medido.
- Evaluacion comparativa de estrategias de offloading: los ficheros `metrics.json` y `knapsack_profile.json` permiten reproducir la comparacion entre predictor aprendido y proyeccion directa antes de comprometer un despliegue.
- Investigacion sobre prefetching en MoE: el diseno recurrente en profundidad con atencion causal sobre estados de capa sirve como referencia para experimentos de prediccion de routing en otras geometrias.

## Benchmarks y rendimiento

Metricas de decodificacion autorregresiva held-out en BF16, comparando `ShadowRecurDepthAttn` con la proyeccion directa del router (`h_l @ W_tgt^T`). `W=4 Cov @ 5% / 10% FP` mide la cobertura de union de la ventana especulativa de 4 tokens con un 5 % y un 10 % de sobrecarga por falsos positivos.

| Modelo y horizonte | Recall top-16 directo | Recall top-16 aprendido | PR-AUC de miss VRAM directo | PR-AUC de miss VRAM aprendido | Cobertura W=4 @ 5 % / 10 % FP directa | Cobertura W=4 @ 5 % / 10 % FP aprendida |
|---|---|---|---|---|---|---|
| GLM-5.3 DMA (`k=1`, 41 capas) | 0,8776 | 0,9245 | 0,7597 | 0,8280 | 0,4183 / 0,5401 | 0,4974 / 0,6343 |
| GLM-5.3 NVMe (`k=4`, 38 capas) | 0,6743 | 0,8155 | 0,4927 | 0,6654 | 0,2348 / 0,3147 | 0,3560 / 0,4683 |
| Qwen3.8 DMA (`k=2`, 47 capas) | 0,6741 | 0,9153 | 0,5063 | 0,8326 | 0,2074 / 0,2803 | 0,4812 / 0,5891 |
| Qwen3.8 NVMe (`k=4`, 44 capas) | 0,6029 | 0,8811 | 0,4208 | 0,7775 | 0,1669 / 0,2282 | 0,4257 / 0,5320 |

Rendimiento held-out de las Embed-Reshapers de capas tempranas (recall top-16 / PR-AUC de miss VRAM):

| Capa | GLM-5.3 | Qwen3.8 |
|---|---|---|
| L00 | 0,6976 / 0,6165 | 0,8480 / 0,7200 |
| L01 | 0,4667 / 0,3770 | 0,6613 / 0,4268 |
| L02 | 0,3778 / 0,2322 | 0,6540 / 0,4711 |
| L03 | 0,4828 / 0,3455 | 0,5329 / 0,2651 |

No se publican datos de latencia ni throughput absolutos en la informacion disponible.

## Requisitos de hardware

- VRAM para los pesos del predictor: 214,8 MiB (glm53) y 107,5 MiB (qwen38) en BF16, adicionales a la VRAM del modelo base.
- Se requiere una GPU CUDA capaz de ejecutar un stream auxiliar concurrente con el stream principal de inferencia; no se especifica compute capability minima.
- El predictor se ejecuta en paralelo a la capa MoE, por lo que conviene reservar margen de SM y ancho de banda de memoria; no se documentan cifras de latencia anadida.
- Almacenamiento: repo de 0,3 GB; el despliegue completo necesita ademas el snapshot del modelo base (GLM-5.3-Flash-NVFP4 o Qwen3.8-Flash-Next-NVFP4) y espacio NVMe para el nivel de staging.
- Despliegue mediante la libreria `hyperflare` y el comando `ignition export`, con ABI `AsyncTransfer` v1 de Helios. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Modos alternativos sin predictor aprendido: `--offload-predictor none` (solo demanda, usando `knapsack.safetensors`) y `--offload-predictor direct` (proyeccion directa con pesos cero).
- GPU recomendadas: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

No se dispone de informacion sobre predictores de offloading comparables de otros autores. La unica comparacion documentada es interna, frente a la proyeccion directa del router del propio modelo base:

| Estrategia | Recall top-16 (GLM-5.3 DMA) | PR-AUC de miss VRAM (GLM-5.3 DMA) | Parametros aprendidos |
|---|---|---|---|
| Proyeccion directa del router | 0,8776 | 0,7597 | 0 |
| `ShadowRecurDepthAttn` (glm53) | 0,9245 | 0,8280 | 112.576.864 |
| Proyeccion directa del router | 0,6741 | 0,5063 | 0 |
| `ShadowRecurDepthAttn` (qwen38) | 0,9153 | 0,8326 | 56.289.792 |

## Limitaciones y advertencias

- No es un modelo de lenguaje: no genera texto ni responde a prompts; usarlo fuera de un pipeline `hyperflare` no tiene sentido.
- Solo cubre dos geometrias MoE concretas (GLM-5.3-Flash y Qwen3.8-Flash-Next); no hay garantia de que los predictores funcionen con otras variantes o versiones de esos modelos.
- Los resultados son de decodificacion autorregresiva held-out en BF16; el comportamiento con otros regimenes de cuantizacion del modelo base (por ejemplo NVFP4) no se documenta en las metricas.
- El rendimiento de las Embed-Reshapers decae rapidamente con la profundidad (L01-L03 por debajo de 0,67 de recall top-16 en ambos modelos), por lo que la prediccion temprana es menos fiable.
- Dependencia de la ABI `AsyncTransfer` v1 de Helios y de la libreria `hyperflare`; cambios de version pueden romper la compatibilidad.
- Riesgo de falsos positivos en el prefetch: la cobertura se mide con presupuestos del 5 % y 10 % de sobrecarga, y valores superiores degradarian el ancho de banda efectivo.
- Licencia Apache 2.0 permite uso comercial, pero el modelo base al que acompana cada predictor tiene su propia licencia, que debe verificarse por separado.
- Sin descargas ni likes en el momento de la consulta y con fecha de creacion en diciembre de 2026; la madurez y el soporte de la comunidad son limitados.
- No se documentan sesgos, idiomas ni riesgos de alucinacion porque el artefacto no procesa lenguaje de forma directa.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/local-inference-lab/hyperflare-offload-predictors
- Modelo base GLM-5.3-Flash-NVFP4: https://huggingface.co/lukealonso/GLM-5.3-Flash-NVFP4
- Modelo base Qwen3.8-Flash-Next-NVFP4: https://huggingface.co/local-inference-lab/Qwen3.8-Flash-Next-NVFP4
- Paper, blog, repositorio de codigo y demos: no disponibles en la informacion proporcionada.
