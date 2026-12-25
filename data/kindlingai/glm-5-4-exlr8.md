# kindlingai/glm-5.4-exlr8

## Resumen

`kindlingai/glm-5.4-exlr8` es una cuantización comunitaria del modelo `zai-org/GLM-5.4-BF16`, publicada por el usuario `kindlingai` el 25 de diciembre de 2026. El modelo base es un transformer de mezcla de expertos (MoE) con 75 capas MoE, 256 expertos enrutados y un experto compartido por capa, además de tres capas densas iniciales (L000-L002) y una capa MTP nativa (capa 78). La cuantización emplea el formato propietario `exlr8-v4` (`exlr8-e4m3-v2`) con codebook `pmul1x-f16` (V2 L20) y anchuras de almacenamiento variables (`K1P5`, `K2`, `K2P5`, `K3`, `K4P5`).

El problema que resuelve esta release es hacer viable la inferencia de un modelo de gran tamaño (el repo pesa 1279 GB en BF16) en configuraciones multi-DGX Spark con presupuestos de memoria de 221 a 411 GiB. Incluye ocho manifiestos predefinidos con distintos promedios de bits por peso (2,25 a 4,50 BPW) orientados a despliegues TP=3 (3x DGX Spark) y TP=4/TP=6.

Su relevancia inmediata es que permite ejecutar un modelo MoE de frontera en hardware de memoria unificada relativamente asequible, con verificación de integridad por checksums XXH64 por unidad y SHA256SUMS del repositorio. No se han publicado datos de benchmarks en la información disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con capas de mezcla de expertos (75 capas MoE, 256 expertos enrutados + 1 experto compartido por capa, SwiGLU de 3 matrices gate/up/down), 3 capas densas iniciales (L000-L002) y capa MTP nativa 78 |
| Parametros totales | No disponible (tamaño del repo cuantizado: 1279.0 GB) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible en la model card (los manifiestos recomiendan modos de KV para 256K, 512K y contexto "ultra-largo") |
| Tipos de cuantizacion | `exlr8-v4` (`exlr8-e4m3-v2`), codebook `pmul1x-f16` (V2 L20); anchuras routed `K1P5`, `K2`, `K2P5`, `K3`, `K4P5`; shared experts `K4.5`; promedios configurados 2,25 / 2,65 / 2,80 / 3,00 / 3,20 / 3,65 / 3,85 / 4,50 BPW |
| Idiomas soportados | No disponibles |
| Licencia | `other` (hereda la licencia upstream incluida en `LICENSE`) |
| Formato de pesos | Safetensors alineados a 64 KiB con checksums de integridad XXH64 por unidad y `SHA256SUMS` del repositorio (`set_id`: `3d26bc0008801c30`) |

## Arquitectura y entrenamiento

El modelo base es un transformer de mezcla de expertos con 75 capas MoE. Cada capa MoE contiene 256 expertos enrutados, cada uno con tres matrices (gate, up, down) de SwiGLU, con tamaño oculto 6144 y tamaño intermedio de experto 2048, más un experto compartido por capa. Las tres primeras capas (L000-L002) son densas y se conservan en BF16.

La cuantización se realizó sobre los pesos de los expertos enrutados y compartidos. Los pesos no expertos (atención, loop gates, router, embeddings, LM head, encoder de visión y la capa MTP nativa 78) se conservan verbatim desde el BF16 upstream. No hay datos en la información disponible sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF/DPO.

La innovación técnica destacable es el pipeline de cuantización communitaria orquestado en `campfire.kindlingai.dev` (job `glm54-pmul1x`), que repartió 19.275 slots de experto entre contribuyentes que donaron cómputo, con schemes de cuantización de precisión mixta por bandas (K1.5 a K4.5) y verificación de integridad por checksum.

## Capacidades

- Generación de texto y razonamiento complejo basado en el modelo base GLM-5.4.
- Capacidad de visión inferida por la presencia del encoder de visión (`dense/exlr8-extra-vision.safetensors`), conservado en BF16.
- Soporte de decodificación predictiva MTP (Multi-Token Prediction) mediante la capa nativa 78 (`dense/exlr8-mtp.safetensors`).
- Despliegue en configuraciones multi-GPU (TP=3, TP=4, TP=6) con modos de KV cache configurables (FP8, BF16, INT4 KV, MXFP8+FP8).
- Muestreo recomendado: `temperature=1.0`, `top_p=0.95` (de `generation_config.json` upstream).
- Capacidades multilingües: no disponibles en la información proporcionada.
- Soporte de tool calling, agentes y multi-step reasoning: no disponible en la información proporcionada.

## Casos de uso

- Inferencia de un modelo MoE de frontera en un clúster reducido de DGX Spark: el manifiesto `bit225-v1` (221,1 GiB) permite ejecutar el modelo en 3 nodos con KV FP8/BF16, habilitando contexto ultra-largo a un coste de memoria reducido.
- Despliegue de producción con presupuesto de memoria intermedio: el manifiesto `bit365-v1` (339,3 GiB, TP=4) ofrece un equilibrio entre fidelidad y consumo para contextos de 256K+ con KV FP8.
- Servicio de contexto largo (512K): el manifiesto `bit320-v1` (301,3 GiB) recomienda KV FP8 para 512K, útil para análisis de documentos extensos y repositorios de código completos.
- Fidelidad máxima cercana a BF16: el manifiesto `k4p5-v1` (411,0 GiB, TP=6) con KV BF16 a 256K o FP8 a 512K es adecuado para tareas de razonamiento o evaluación donde la degradación por cuantización debe minimizarse.
- Procesamiento multimodal: el encoder de visión conservado en BF16 permite tareas de captioning o VQA junto con el modelo de texto, aprovechando que ese componente no está cuantizado.
- Integración en entornos de investigación con verificación de artefactos: los checksums XXH64 por unidad y el `SHA256SUMS` permiten auditar la integridad de las descargas en entornos de CI, útil para pipelines reproducibles.
- Reparto comunitario de cómputo: el job de Campfire permite a contribuyentes donar GPU y montar réplicas en distintos tiers (TP=3/4/6) según el hardware disponible, uso realista para laboratorios y grupos de investigación sin presupuesto centralizado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card solo aporta datos de presupuesto de memoria por manifiesto:

| Manifiesto | BPW medio routed | Tier objetivo | Modo KV recomendado | Footprint texto estimado |
|---|---:|---|---|---:|
| `bit225-v1` | 2,25 | 3x DGX Spark (TP=3, ultra-long ctx) | FP8 / BF16 KV | 221,1 GiB |
| `bit265-v1` | 2,65 | 3x DGX Spark (TP=3 default) | FP8 KV (256K+) | 254,9 GiB |
| `bit280-v1` | 2,80 | 3x DGX Spark (TP=3 high-bit) | INT4 KV (256K+) / MXFP8+FP8 | 267,6 GiB |
| `k3-v1` | 3,00 | 4x DGX Spark (TP=4 uniform baseline) | FP8 / BF16 KV | 284,4 GiB |
| `bit320-v1` | 3,20 | 4x DGX Spark (TP=4 long-context) | FP8 KV (512K) / BF16 KV | 301,3 GiB |
| `bit365-v1` | 3,65 | 4x DGX Spark (TP=4 default) | FP8 KV (256K+) | 339,3 GiB |
| `bit385-v1` | 3,85 | 4x DGX Spark (TP=4 high-bit) | INT4 KV (256K+) / MXFP8+FP8 | 356,2 GiB |
| `k4p5-v1` | 4,50 | 6x DGX Spark (TP=6 flagship) | BF16 KV (256K) / FP8 KV (512K) | 411,0 GiB |

## Requisitos de hardware

- VRAM/memoria unificada estimada para inferencia: entre 221,1 GiB (`bit225-v1`) y 411,0 GiB (`k4p5-v1`) de footprint de texto, según manifiesto y modo KV.
- GPU/destino recomendado: DGX Spark en configuraciones TP=3 (3 nodos), TP=4 (4 nodos) y TP=6 (6 nodos) según manifiesto.
- ¿Cabe en GPU de consumo? No disponible. El material solo documenta despliegues multi-DGX Spark; no se indica viabilidad en RTX 4090, RTX 5090 ni similares.
- Opciones de despliegue: no se indican explícitamente engines compatibles. Los pesos son safetensors alineados a 64 KiB con codebook propietario `exlr8-v4`, lo que puede requerir integración específica del runtime; el repo no publica scripts de servicio.
- Latencia y throughput: no disponibles.
- Almacenamiento: 1279,0 GB de tamaño de repo (todos los manifiestos incluidos).

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `kindlingai/glm-5.4-exlr8` | No disponible (base MoE 75 capas / 256 expertos) | No disponible (manifiestos soportan 256K-512K según modo KV) | Sin benchmarks publicados | `other` (hereda upstream) | Hugging Face, 0 descargas |
| `zai-org/GLM-5.4-BF16` | No disponible | No disponible | Sin datos en la información disponible | No disponible en la información proporcionada | Hugging Face (upstream) |

No se han identificado otros modelos comparables en la información proporcionada; el resto de alternativas de la misma categoría (cuantizaciones comunitarias de GLM-5.4 en `exlr8-v4`) no aparecen documentadas.

## Limitaciones y advertencias

- Licencia `other`: las restricciones de uso comercial dependen de la licencia upstream incluida en `LICENSE` y no están resumidas en la model card; es obligatorio revisar ese fichero antes de uso en producción.
- Cuantización propietaria `exlr8-v4`: los pesos no están en formatos estándar (GGUF, AWQ, GPTQ, bitsandbytes) y requieren soporte software específico para cargar el codebook `pmul1x-f16` y las anchuras variables K1.5-K4.5.
- Riesgo de degradación por cuantización agresiva: los manifiestos de 2,25 y 2,65 BPW cuantizan los expertos enrutados a anchuras muy bajas; no hay benchmarks publicados que cuantifiquen la pérdida de calidad.
- Despliegue mínimo en 3x DGX Spark: los manifiestos publicados están pensados para TP=3/4/6; no hay constancia de viabilidad en GPU individuales o configuraciones de consumo.
- Riesgo de alucinación: no documentado en la model card; aplica el comportamiento heredado del modelo base.
- Idiomas y cobertura multilingüe: no disponibles.
- Contexto: los modos de KV (FP8/BF16/INT4) alteran el contexto máximo efectivo; la longitud de contexto nominal no se publica.
- Modelo sin tracción comunitaria: 0 descargas y 0 likes en el momento de la consulta; puede indicar que el formato `exlr8-v4` aún carece de integración amplia de runtimes.
- La capa MTP nativa 78 y el encoder de visión se conservan en BF16, lo que conviene tener en cuenta si se espera cuantización uniforme.

## Enlaces

- Hugging Face: https://huggingface.co/kindlingai/glm-5.4-exlr8
- Modelo base upstream: https://huggingface.co/zai-org/GLM-5.4-BF16
- Job de cuantización en Campfire: https://campfire.kindlingai.dev/jobs/glm54-pmul1x
- Campfire (plataforma): https://campfire.kindlingai.dev/
