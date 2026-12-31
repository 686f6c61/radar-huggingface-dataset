# FujitsuPolycom/BGE-Reranker-v2-M3-Jetson-Flare

## Resumen

BGE-Reranker-v2-M3-Jetson-Flare es una preparación nativa para el runtime `flare` de Hyperflare del cross-encoder multilingüe BAAI/bge-reranker-v2-m3, orientada específicamente a la GPU integrada de NVIDIA Jetson Orin (arquitectura SM87, `ga10b`). El modelo original, un XLM-RoBERTa de 24 capas con dimensión oculta 1024 y cabeza de atención de 64, se ha exportado y adaptado para ejecutarse sin dependencias de Python ni PyTorch y sin swap en un Jetson Orin Nano de 8 GB.

Su función es el reranking de documentos: dado un query y una lista de candidatos, devuelve una puntuación de relevancia para cada documento, lo que permite refinar los resultados de una primera fase de recuperación en sistemas RAG. El paquete incluye dos ramas: `ga10b` (pesos BF16 sin pérdida) y `q8` (cuantización híbrida W8A8 con `IMMA.16832` y SmoothQuant), que reduce el tamaño en disco a 754 MiB y la memoria GPU fija a 1.37 GiB manteniendo paridad exacta de ranking 8/8 frente a la implementación PyTorch BF16.

Es relevante porque lleva a hardware edge (Jetson Orin Nano) un reranker multilingüe con ventana de hasta 8192 tokens, con kernels FlashAttention nativos `FA2SM87` y soporte del endpoint stateless `POST /v1/rerank`, lo que facilita desplegar pipelines RAG completos en dispositivos embebidos sin runtime Python.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer cross-encoder XLM-RoBERTa (`XLMRobertaForSequenceClassification`), 24 capas, d=1024, HD=64 |
| Parametros totales | No disponible en la informacion proporcionada |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | Hasta 8192 tokens |
| Tipos de cuantizacion | Rama `q8`: híbrida Q8_PC `IMMA.16832` W8A8 + SmoothQuant en `w_fc1`, Q8_0 (grupo 32) en embeddings, BF16 en `w_qkv` y `w_fc2`. Rama `ga10b`: BF16 sin pérdida |
| Idiomas soportados | Multilingüe (heredado de BGE-Reranker-v2-M3); lista concreta no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | Formato nativo `flare` (ramas `ga10b` y `q8`); repo de 1.9 GB |

## Arquitectura y entrenamiento

La arquitectura subyacente es `XLMRobertaForSequenceClassification` de 24 capas con dimensión 1024 y dimensión de cabeza 64, heredada del modelo base BAAI/bge-reranker-v2-m3. La preparación reemplaza la inferencia PyTorch por kernels nativos para SM87: FlashAttention `FA2SM87` con `HEAD_DIM=64` sin spill, grafos CUDA precompilados (16 grafos, 44 kernels en `ga10b` y 48 en `q8`) y cero llamadas JIT a `nvcc`.

La rama `q8` aplica cuantización W8A8 por canal con `IMMA.16832.S8.S8` en `w_o` y SmoothQuant limitado a valores atípicos en `w_fc1`, manteniendo BF16 en las capas sensibles `w_qkv` y `w_fc2`, y embeddings Q8_0 con grupo 32. No se proporcionan datos sobre el entrenamiento del modelo base (tokens, composición del dataset, RLHF/DPO), ya que esta ficha corresponde a una reempaquetación cuantizada del original.

## Capacidades

- Ranking de documentos (text-ranking) mediante endpoint stateless `POST /v1/rerank`.
- Puntuación cross-encoder query-documento con ventana de hasta 8192 tokens.
- Procesamiento multilingüe (capacidad heredada del modelo base; idiomas concretos no disponibles).
- Ejecución nativa en `flare` sin Python ni PyTorch en tiempo de ejecución.
- Dos perfiles de precisión intercambiables (`ga10b` BF16 y `q8` híbrido) con paridad exacta de ranking.
- Funcionamiento sin swap en Jetson Orin Nano de 8 GB y también en AGX Orin de 32/64 GB.

## Casos de uso

- Refinamiento de resultados en RAG en dispositivos edge: tras una primera recuperación vectorial, el reranker reordena los candidatos con el endpoint `/v1/rerank` en un Jetson Orin Nano, manteniendo el pipeline completamente local.
- Asistentes de búsqueda documental multilingüe: la ventana de 8192 tokens permite puntuar pasajes largos o consultas extensas sin truncar.
- Ordenación de respuestas FAQ: con un throughput de 143.6 docs/s en lotes de 8 documentos (512 tokens), puede clasificar en tiempo real catálogos de preguntas frecuentes.
- Pipelines de búsqueda empresarial en infraestructura sin GPU de datacenter: la rama `q8` usa 1.37 GiB de GPU fija y 754 MiB en disco, apta para equipos embebidos.
- Filtrado de candidatos en sistemas de recomendación de contenido: puntuación de relevancia query-candidato en lotes pequeños con latencias de 11.60 a 55.69 ms según tamaño.
- Despliegue offline en robótica o vehículos: la ausencia de dependencias Python y de swap facilita imágenes de sistema mínimas (por ejemplo `jetson-orin-slim`).
- Evaluación de calidad de respuestas generadas: uso del cross-encoder como juez de relevancia para comparar salidas de un LLM en un entorno local.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks académicos (MMLU, HumanEval, GSM8K, etc.) en la información disponible. Sí se incluyen mediciones internas de rendimiento en Jetson Orin Nano Super 8 GB (SM87, 8 SMs, MAXN_SUPER, CUDA 13.2):

| Carga | `ga10b` (BF16) | `q8` (Q8_PC IMMA.16832) | Relación |
|---|---:|---:|---:|
| 1 documento (64t compacto / 128t) | — / 18.07 ms | 11.60 ms / 16.93 ms | 1.07x más rápido |
| 8 documentos (bucket 512t) | 62.14 ms (128.7 docs/s) | 55.69 ms (143.6 docs/s) | 1.12x más rápido |
| 8 documentos (4096t, query larga) | — | 423.57 ms (18.9 docs/s) | 1.76x frente a Q8_0 grupo 32 |
| VmRSS / VmSwap en vivo | 2602 MiB / 0 kB | 2265 MiB / 0 kB | -337 MiB RSS |
| Arranque en frío a HTTP 200 | 4.0 s | 3.5 s | -0.5 s |
| Paridad de ranking 8 docs vs HF BF16 | Exacta 8/8 (mean_abs 0.000103) | Exacta 8/8 (mean_abs 0.001931) | Paridad exacta |

## Requisitos de hardware

- VRAM/GPU fija: 1.71 GiB en `ga10b` y 1.37 GiB en `q8`.
- GPU objetivo: NVIDIA Jetson Orin Nano 8 GB (SM87 / `ga10b`); funciona también en AGX Orin de 32 GB y 64 GB sin cambios.
- Almacenamiento: NVMe local con 1.08 GiB (`ga10b`) o 754 MiB (`q8`) libres.
- No está pensado para GPUs de escritorio o datacenter (A100, H100, RTX 4090): el empaquetado es específico para SM87.
- Runtime: CLI nativo `flare` con soporte de `ENCODE` y `/v1/rerank`; sin Python ni PyTorch.
- Se recomienda perfil Orin Nano Super 25W `MAXN_SUPER`.
- Consumo de memoria del proceso: 2265 MiB de RSS en `q8` y 2602 MiB en `ga10b`, sin swap.
- Latencia medida: 11.60 ms por documento compacto y 55.69 ms para 8 documentos en bucket de 512 tokens (`q8`).

## Comparativa con modelos similares

| Modelo | Tipo | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---:|---|---|---|
| BGE-Reranker-v2-M3-Jetson-Flare (`q8`/`ga10b`) | Cross-encoder XLM-RoBERTa cuantizado para SM87 | 8192 | Apache-2.0 | Hugging Face, runtime `flare` | 754 MiB–1.08 GiB; paridad exacta con HF BF16 |
| BAAI/bge-reranker-v2-m3 | Cross-encoder XLM-RoBERTa original | 8192 | Apache-2.0 | Hugging Face, PyTorch | Requiere PyTorch; no optimizado para Jetson |
| BAAI/bge-reranker-base | Cross-encoder más pequeño | no disponible en esta información | MIT (según modelo base, no verificado aquí) | Hugging Face | Menor tamaño pero sin preparación para SM87 |
| Otros rerankers de la familia BGE | Cross-encoder | Variable | Variable | Hugging Face | Sin ramas native `flare` ni kernels `FA2SM87` |

## Limitaciones y advertencias

- Riesgo de alucinación no aplica en sentido generativo, pero el cross-encoder puede puntuar mal documentos ambiguos o fuera de dominio.
- La preparación es específica para SM87 (`ga10b`); no se garantiza ejecución en otras arquitecturas GPU.
- Es necesario indicar explícitamente `@q8` o `@ga10b` hasta que la autodetección NVML de Tegra llegue a `flare` estándar.
- La rama `q8` introduce un error medio absoluto de 0.001931 frente a PyTorch BF16; aunque mantiene paridad 8/8, puede afectar a decisiones de umbral muy ajustadas.
- La lista de idiomas soportados no está detallada en la información disponible; conviene validar el idioma objetivo antes de producción.
- No hay benchmarks académicos publicados; las métricas proceden solo de mediciones del autor en Jetson Orin Nano Super.
- La licencia Apache-2.0 permite uso comercial, pero debe respetarse la atribución a BAAI, NVIDIA (hyperflare) y FujitsuPolycom.
- El repo tiene 0 descargas y 0 likes en el momento de la consulta, lo que implica poca validación comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/FujitsuPolycom/BGE-Reranker-v2-M3-Jetson-Flare
- Modelo base: https://huggingface.co/BAAI/bge-reranker-v2-m3
- Runtime Hyperflare: https://github.com/NVIDIA/hyperflare-inference
- Imagen Jetson Orin slim: https://github.com/local-inference-lab/jetson-orin-slim
- Perfil del autor: https://huggingface.co/FujitsuPolycom
