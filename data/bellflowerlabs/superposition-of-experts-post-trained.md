# BellflowerLabs/superposition-of-experts-post-trained

## Resumen

Superposition of Experts post-trained (`bellflower-soe-v2`) es un conjunto de overlays de expertos dispersos publicados por BellflowerLabs sobre el modelo base congelado Qwen/Qwen3.5-4B. No es un modelo completo: el repositorio distribuye únicamente máscaras y pesos aditivos de expertos (182,3–326,0 MiB) que se acoplan en tiempo de ejecución a los 32 bloques MLP SwiGLU del modelo base, cuyos 426 tensores de backbone textual permanecen congelados al 100% (`max_bit_drift == 0`). El objetivo es demostrar que es posible identificar expertos solapados dentro de un LLM ya post-entrenado cuando tanto el número de neuronas por experto ($k_e$) como el número de expertos activos por token ($N$) se aprenden a partir de los datos.

La relevancia práctica reside en dos palancas: un "dial" de cómputo en inferencia sin reentrenamiento (desplazando un único escalar de sesgo del router se barre la anchura MLP activa entre el 22,0% y el 81,1%) y una aceleración medida de decodificación sparse-only con kernel matching del 12,0%–28,5% en latencia (1,14×–1,40× de throughput, hasta 1,43× en generación real de 128 tokens) sobre una NVIDIA RTX A6000. Se publican 16 overlays per-neuron (rejilla 4×4: $E \in \{128, 256, 512, 1024\} \times u^* \in \{60\%, 50\%, 40\%, 30\%\}$) más variantes block-aligned con $b \in \{16, 32\}$, junto con kernels Triton + CUDA-Graph, el paper compilado y recibos JSON de evaluación y temporización.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer con MLP SwiGLU (Qwen/Qwen3.5-4B congelado) + overlays de expertos dispersos solapados (Superposition of Experts) |
| Parámetros totales | No disponible (el repositorio no redistribuye pesos del modelo base; solo overlays de 182,3–326,0 MiB) |
| Parámetros activos | No disponible (se barre entre 22,0% y 81,1% de anchura MLP activa mediante el dial $\Delta b$) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | No disponible |
| Idiomas soportados | Inglés (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | PyTorch; overlays aditivos en el repo (4,3 GB de tamaño total del repositorio), más kernels Triton y CUDA-Graph en `dense_to_soe/` |

## Arquitectura y entrenamiento

El modelo base es Qwen/Qwen3.5-4B, un transformer con 32 capas MLP SwiGLU que suman 294.912 neuronas. Sobre ese backbone congelado, BellflowerLabs identifica expertos solapados mediante máscaras por neurona y routers aprendidos: cada overlay fija un número de expertos $E$ y una fracción objetivo de neuronas activas $u^*$, y el router decide qué expertos se activan por token. La innovación central respecto al trabajo previo (Paper 1, SoE from scratch, DOI 10.5281/zenodo.24729989) es que aquí los expertos se descubren dentro de un modelo ya post-entrenado en lugar de entrenarse desde cero, y que tanto $k_e$ como $N$ se aprenden en vez de fijarse manualmente.

El repositorio incluye kernels de inferencia sparse SwiGLU en Triton con CUDA-Graph (`dense_to_soe/`) y una evaluación con kernel matching: se aplican las mismas optimizaciones Triton DeltaNet, RMSNorm, SwiGLU y CUDA-Graph tanto al modelo denso como al SoE para aislar el efecto de saltar neuronas MLP. Los datasets citados en la model card son HuggingFaceFW/fineweb-edu, HuggingFaceTB/smol-smoltalk, meta-math/MetaMathQA y m-a-p/CodeFeedback-Filtered-Instruction. No se detalla en la información disponible el número de tokens de entrenamiento, la composición exacta del dataset ni si hubo RLHF o DPO sobre los overlays.

## Capacidades

- Generación de texto en inglés sobre el backbone Qwen/Qwen3.5-4B congelado.
- Razonamiento y matemáticas: evaluación sobre GSM8K con CoT greedy (1.319 ítems) y MMLU (57 materias, 14.042 ítems).
- Conocimiento multidisciplinar evaluado en MC8 (8 benchmarks zero-shot de opción múltiple, 21.686 ítems).
- Modo thinking: los overlays comprimen trazas de razonamiento en chat con thinking habilitado (`E512_U50` reduce de 4.406 a 1.168 tokens medianos en borradores de problemas matemáticos abiertos y de 2.509 a 388 en traducción), preservando la aritmética multi-paso de longitud completa.
- Dial de cómputo en inferencia ($\Delta b$): un único escalar de sesgo del router permite ajustar la anchura MLP activa entre el 22,0% y el 81,1% sin reentrenamiento.
- Ejecución sparse con kernels Triton + CUDA-Graph para decodificación batch-1 y evaluación block-aligned ($b \in \{16, 32\}$) para prefill y batched.
- No se documenta soporte de tool calling, function calling, agentes multi-paso, visión ni audio en la información disponible.

## Casos de uso

- Hosting de un solo usuario en GPU de gama media: con overlays de 182,3–326,0 MiB acoplados a Qwen/Qwen3.5-4B, se obtiene hasta 1,37× de throughput en decodificación batch-1 (10,18 ms frente a 13,94 ms del denso en RTX A6000) saltando el 70% de neuronas MLP, adecuado para asistentes locales en dispositivos edge.
- Despliegue en edge devices y estaciones de trabajo con VRAM limitada: el dial $\Delta b$ permite reducir la anchura MLP activa al 22,0% en picos de carga y recuperar hasta el 81,1% cuando hay margen, sin reentrenar ni recargar pesos.
- Razonamiento matemático con presupuesto de tokens ajustado: `E512_U50` mantiene 66,79% en GSM8K (frente a 67,40% del denso) mientras recorta las trazas de meta-planificación redundante, útil en pipelines de generación de problemas matemáticos donde el coste por token domina.
- Servicio de chat con thinking comprimido: para tareas de traducción o redacción abierta, el overlay reduce la mediana de tokens de 2.509 a 388, lo que abarata la factura de inferencia en conversaciones multi-turno con thinking habilitado.
- Evaluación comparativa de técnicas de sparsity en investigación: los 16 overlays per-neuron y los 12 block-aligned, junto con los recibos JSON de evaluación y timing, permiten reproducir curvas de compromiso entre fracción activa ($u^*$), calidad (KL, NLL Δ, MC8/MMLU/GSM8K) y latencia.
- Prefill y serving batched en GPUs de centro de datos: la variante `b32_E512_U50` (227,0 MiB, máscaras estáticas de 0,56 MiB) reporta 1,10× en prefill y 1,20×–1,35× en MLPs batched sobre L40S, adecuada para servicios con lotes moderados.
- Integración en pipelines de inferencia personalizados: los kernels Triton sparse-decode y CUDA-Graph de `dense_to_soe/` permiten a equipos de infraestructura sustituir el MLP denso por el sparse sin modificar el resto del grafo del modelo base.

## Benchmarks y rendimiento

Evaluación ítem por ítem frente a Qwen/Qwen3.5-4B denso sobre 37.047 ítems de test (MC8: 21.686; MMLU: 14.042; GSM8K: 1.319), con temporización sparse-only kernel-matched en RTX A6000 (512 tokens):

| Overlay | Val U% | Val KL | NLL Δ | All-10 | MC8 | MMLU | GSM8K | Shuf Δ | Sparse-only (A6000) | Tamaño |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Dense (congelado) | 100,0% | 0,0000 | 0,00% | 70,04% | 69,84% | 74,36% | 67,40% | — | 1,00× (13,94 ms) | — |
| E512_U60 | 59,9% | 0,0925 | +1,55% | 67,34% | 67,33% | 70,16% | 64,52% | +30,6% | 1,15× (12,09 ms) | 243,9 MiB |
| E512_U50 | 50,1% | 0,1153 | +2,25% | 66,84% | 66,76% | 67,50% | 66,79% | +46,2% | 1,22× (11,45 ms) | 243,9 MiB |
| E256_U40 | 39,9% | 0,1627 | +4,37% | 65,14% | 65,30% | 66,03% | 62,93% | +57,9% | 1,30× (10,69 ms) | 202,8 MiB |
| E1024_U40 | 40,1% | 0,1482 | +3,62% | 65,03% | 64,87% | 64,34% | 66,94% | +62,4% | 1,28× (10,86 ms) | 326,0 MiB |
| E1024_U30 | 30,0% | 0,2029 | +5,54% | 63,35% | 64,08% | 61,05% | 59,74% | +84,3% | 1,37× (10,18 ms) | 326,0 MiB |
| b32_E512_U50 | 51,0% | 0,1628 | +4,18% | 65,79% | 65,34% | 68,17% | 67,02% | +41,0% | 1,09× dec / 1,10× pref (L40S) | 227,0 MiB |

Recibos adicionales de SFT con máscaras bloqueadas: `E512_U60 → 68,11%`, `E512_U50 → 68,03% / 68,46% GSM8K`, `E256_U40 → 66,29%`, `E1024_U30 → 64,84%`. No se han publicado en la información disponible resultados de HumanEval ni de benchmarks de código.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el modelo base Qwen/Qwen3.5-4B congelado debe cargarse al completo y los overlays añaden entre 182,3 y 326,0 MiB.
- GPU recomendadas: NVIDIA RTX A6000 (temporización de referencia, 13,94 ms denso frente a 10,18–12,09 ms sparse en 512 tokens) y NVIDIA L40S (recibos de serving, prefill y training con block-aligned).
- GPU consumer: no se documenta en la información disponible si cabe en GPUs consumer concretas (RTX 4090, etc.).
- Opciones de despliegue: kernels propios Triton + CUDA-Graph en `dense_to_soe/`; no se documenta integración con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: decodificación batch-1 en RTX A6000 con 512 tokens: 13,94 ms (denso) frente a 10,18 ms (`E1024_U30`), 11,45 ms (`E512_U50`) y 12,09 ms (`E512_U60`); throughput 1,14×–1,40×, hasta 1,43× en generación real de 128 tokens. En L40S, `b32_E512_U50` reporta 1,09× en decodificación, 1,10× en prefill y 1,20×–1,35× en MLPs batched.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| BellflowerLabs SoE post-trained (este) | Overlays de 182,3–326,0 MiB sobre Qwen/Qwen3.5-4B congelado | No disponible | All-10 63,35%–67,34%; MMLU 61,05%–70,16%; GSM8K 59,74%–67,02% | Apache 2.0 | Hugging Face |
| Qwen/Qwen3.5-4B (denso, base) | 4B (según nombre del modelo) | No disponible | All-10 70,04%; MMLU 74,36%; GSM8K 67,40% | No disponible en la información | Hugging Face |
| BellflowerLabs/superposition-of-experts (Paper 1, SoE from scratch) | No disponible | No disponible | No disponible | No disponible | Hugging Face |

La comparativa con otros modelos de la misma categoría (MoE dispersos post-entrenados) no está disponible en la información proporcionada.

## Limitaciones y advertencias

- El repositorio no redistribuye los pesos del modelo base: es obligatorio descargar Qwen/Qwen3.5-4B por separado y acoplar el overlay en tiempo de ejecución.
- Solo soporta inglés (`en`); no hay evidencia de capacidades multilingües.
- La evaluación se limita a MC8, MMLU y GSM8K; no hay datos de código, tool calling, agentes ni tareas de visión o audio.
- El compromiso calidad-latencia es explícito: reducir $u^*$ al 30% (`E1024_U30`) cuesta 6,69 puntos en All-10 y 13,31 puntos en MMLU frente al denso, con NLL Δ de +5,54%.
- Los overlays están diseñados para batch-1 y baja concurrencia; los propios autores confirman que el retrofit de expertos aprendidos sobre un modelo congelado sigue siendo más adecuado para hosting de un solo usuario y dispositivos edge que para serving de alta concurrencia.
- El campo Shuf Δ (hasta +84,3%) indica sensibilidad al orden de las neuronas en las máscaras; cualquier reordenación o fusión de pesos requiere recalcular las máscaras.
- Riesgo de alucinación: no se documenta una evaluación específica de factualidad o seguridad; el comportamiento de alucinación hereda el del modelo base.
- Sesgos conocidos: no disponibles en la información proporcionada.
- Restricciones de licencia: Apache 2.0 para el repositorio, pero el uso comercial depende también de la licencia de Qwen/Qwen3.5-4B, no detallada aquí.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta y fue creado en diciembre de 2026; es un artefacto de investigación con soporte comunitario limitado.

## Enlaces

- Hugging Face: https://huggingface.co/BellflowerLabs/superposition-of-experts-post-trained
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Paper (Zenodo): https://doi.org/10.5281/zenodo.25024105
- Paper PDF: `paper/superposition_of_experts_post_trained.pdf` (en el repositorio)
- Trabajo previo (Paper 1, SoE from scratch): https://doi.org/10.5281/zenodo.24729989
- Repositorio del trabajo previo: https://huggingface.co/BellflowerLabs/superposition-of-experts
- Datasets citados: https://huggingface.co/datasets/HuggingFaceFW/fineweb-edu, https://huggingface.co/datasets/HuggingFaceTB/smol-smoltalk, https://huggingface.co/datasets/meta-math/MetaMathQA, https://huggingface.co/datasets/m-a-p/CodeFeedback-Filtered-Instruction
