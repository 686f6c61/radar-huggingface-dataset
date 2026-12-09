# Avifenesh/Nemotron-H-8B-Reasoning-128K-ZeroKV-v4

## Resumen

Nemotron-H-8B-Reasoning-128K-ZeroKV-v4 es un modelo *drafter* de decodificación especulativa, no un modelo generativo autónomo. Lo publica el usuario Avifenesh como artefacto para la competición White Circle Halo Post-Training (pista `ft-nemotron`) y se construye sobre `nvidia/Nemotron-H-8B-Reasoning-128K`, un modelo híbrido denso de 52 capas que combina Mamba-2, capas FFN y atención GQA con cuatro cabezas en las capas 7, 18, 29 y 40, y que no incluye cabecera MTP nativa.

El repositorio contiene un drafter de 4 capas y 92,7 millones de parámetros (176,24 MiB en BF16, 61 tensores) bajo la variante Zero-KV Target-GQA con Top-64 Token-Feedback (v4), más un *ablation* alternativo de 130,2 millones de parámetros (248,32 MiB, 81 tensores) con arquitectura Mamba-2 + GQA Dual-State. Ambos se entrenaron sobre 14.380 conversaciones on-policy disjuntas por SHA-256, con cero bytes de caché KV/SSM adicional.

La relevancia del artefacto es de ingeniería de inferencia: demuestra que es posible acelerar un modelo híbrido Mamba-2 sin cabecera MTP nativa mediante un drafter acoplado que reutiliza la GQA del objetivo, manteniendo el 97,8 % de los bloques KV paginados. No es un modelo para uso directo en generación: requiere el modelo base y un servidor vLLM con soporte de decodificación especulativa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Drafter de decodificación especulativa: 4 capas, Zero-KV Target-GQA + Top-64 Token-Feedback (v4); ablation Mamba-2 + GQA Dual-State |
| Parametros totales | 92.394.496 (drafter principal); 130,2 M (ablation) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 128K (heredada del modelo base Nemotron-H-8B-Reasoning-128K) |
| Tipos de cuantizacion | BF16 (pesos publicados en BF16); no se documentan otras |
| Idiomas soportados | no disponible |
| Licencia | nvidia-open-model-license |
| Formato de pesos | safetensors (`model.safetensors`, `arm2_dual_state_ssm_gqa_tf.safetensors`) |

## Arquitectura y entrenamiento

El modelo base es un transformer híbrido denso de 52 capas que intercala capas Mamba-2 con capas FFN densas y cuatro capas de atención GQA (en las posiciones 7, 18, 29 y 40). Al no disponer de cabecera MTP nativa, el drafter se entrena para predecir tokens futuros reutilizando la GQA del objetivo (Target-GQA) y un mecanismo de Top-64 Token-Feedback. El drafter principal tiene 4 capas y 92,7 M de parámetros; el ablation sustituye parte del diseño por un estado dual Mamba-2 + GQA. El diseño Zero-KV implica que el drafter no requiere caché KV/SSM propia adicional (0,00 bytes extra).

El entrenamiento se realizó sobre 14.380 conversaciones on-policy del dataset `Avifenesh/nemotron-zerokv-onpolicy-multidomain`, disjuntas por hash SHA-256. No se documentan en la información disponible el número total de tokens, la composición del dataset ni si hubo fases de RLHF o DPO. El pipeline de inferencia se validó con `vllm-0.32.0` (build `halo:vllm-0.32.0`) sobre una RTX PRO 6000 Blackwell de 96 GB.

## Capacidades

- Decodificación especulativa: acelera la generación del modelo base Nemotron-H-8B-Reasoning-128K prediciendo tokens candidatos que el modelo objetivo verifica.
- Reutilización de la GQA del objetivo: no requiere cabecera MTP nativa en el modelo base.
- Cero caché KV/SSM adicional: el drafter no consume memoria de caché extra (0,00 bytes).
- Integración con vLLM: se sirve mediante `scripts.inference.serve_vllm_zero_kv` con el modelo base y el drafter en paralelo.
- Scheduling dinámico por roofline: usa un esquema `1-16:3, 17-32:2, 33-128:0` ajustado al punto de saturación de los Tensor Cores BF16 (64-96 tokens) en las 24 capas FFN densas de 21.504 de ancho.
- Generación de texto: heredada del modelo base (razonamiento, código, matemáticas, contexto largo de 128K).
- Tool calling y agentes: no documentado específicamente para el drafter; depende del modelo base.
- Capacidades multilingües: no disponibles en la información proporcionada.

## Casos de uso

- Aceleración de inferencia en producción: desplegar el par modelo base + drafter en vLLM para reducir la latencia de generación en cargas interactivas, aprovechando el 1,399x de mejora a concurrencia 1.
- Servicio de razonamiento con contexto largo: usar el drafter sobre Nemotron-H-8B-Reasoning-128K en aplicaciones que requieran ventanas de 128K (análisis de documentos extensos, resúmenes de código), manteniendo el 97,8 % de los bloques KV paginados.
- Despliegue en GPU Blackwell: escenario validado sobre RTX PRO 6000 Blackwell de 96 GB, útil para entornos con esa generación de hardware.
- Investigación en decodificación especulativa: el ablation Mamba-2 + GQA Dual-State permite comparar estrategias de drafter sobre arquitecturas híbridas SSM/atención.
- Benchmarking de serving: la matriz de 116 celdas y el scheduling roofline sirven como referencia para calibrar configuraciones de vLLM en modelos híbridos.
- Evaluación de competiciones de post-training: reproduce el artefacto de la pista `ft-nemotron` de White Circle Halo para estudiar técnicas de destilación de drafters sin caché.
- Integración en pipelines de CI para serving: permite medir regresiones de throughput por concurrencia (C=1 a C>32) antes de desplegar cambios en el modelo base.

## Benchmarks y rendimiento

Resultados publicados en la model card, medidos con `halo:vllm-0.32.0` en una matriz de 116 celdas sobre 1x RTX PRO 6000 Blackwell 96 GB:

| Metrica | ZeroKV-v4 | vLLM plano | Mejora |
|---|---|---|---|
| Geomean throughput (116 celdas) | 477,94 tok/s | 409,57 tok/s | 1,1669x |
| Throughput a C=1 | no disponible | no disponible | 1,399x |
| Throughput en 96 celdas C<=32 | no disponible | no disponible | 1,2024x |
| Throughput en 20 celdas C>32 | no disponible | no disponible | 1,0107x |
| Celdas ganadas | 100 / 116 | — | — |
| Retención de caché KV | 4.179 / 4.273 bloques (97,8 %) | — | — |

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K) para el drafter en la información disponible.

## Requisitos de hardware

- VRAM del drafter: 176,24 MiB en BF16 para el modelo principal; 248,32 MiB para el ablation. Es despreciable frente al modelo base.
- VRAM total: dominada por Nemotron-H-8B-Reasoning-128K (8B parámetros) más la caché KV del objetivo; el drafter añade cero caché KV/SSM extra.
- GPU validadas: 1x RTX PRO 6000 Blackwell 96 GB (entorno de benchmark). No se documentan pruebas en A100, H100 ni RTX 4090.
- GPU de consumo: el drafter en sí cabe en cualquier GPU consumer; el modelo base de 8B requiere cuantización para caber en GPUs de 16-24 GB, pero no se documentan cuantizaciones del drafter.
- Despliegue: vLLM 0.32.0 con el script `scripts.inference.serve_vllm_zero_kv`; no se documentan integraciones con llama.cpp, Ollama ni TGI.
- Throughput: 477,94 tok/s de geomean en la matriz de 116 celdas; 1,399x a C=1.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Throughput | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Nemotron-H-8B-Reasoning-128K-ZeroKV-v4 (drafter) | 92,4 M | 128K (base) | 477,94 tok/s geomean | nvidia-open-model-license | Hugging Face |
| Ablation Mamba-2 + GQA Dual-State (mismo repo) | 130,2 M | 128K (base) | no disponible | nvidia-open-model-license | Hugging Face |
| vLLM plano sobre Nemotron-H-8B-Reasoning-128K | 8B (base) | 128K | 409,57 tok/s geomean | nvidia-open-model-license | Hugging Face / vLLM |

No se dispone de datos de otros drafters comparables (EAGLE, Medusa, Lookahead) sobre este modelo base en la información proporcionada.

## Limitaciones y advertencias

- No es un modelo generativo autónomo: requiere el modelo base `nvidia/Nemotron-H-8B-Reasoning-128K` y un servidor vLLM con decodificación especulativa.
- Solo se valida con `vllm-0.32.0` (build `halo:vllm-0.32.0`); otras versiones o backends no están documentados.
- El scheduling roofline (`1-16:3,17-32:2,33-128:0`) está calibrado para las 24 capas FFN de 21.504 de ancho y una RTX PRO 6000 Blackwell; su comportamiento en otro hardware no está verificado.
- La mejora a concurrencias altas (C>32) es marginal (1,0107x), por lo que el beneficio se concentra en cargas de baja concurrencia.
- No se documentan sesgos, tasas de alucinación ni evaluación multilingüe del par base+drafter.
- La licencia `nvidia-open-model-license` impone condiciones específicas de uso comercial; conviene revisar el acuerdo enlazado antes de producción.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; es un artefacto de competición sin validación comunitaria externa.
- El modelo base del que depende es un modelo híbrido Mamba-2 sin cabecera MTP nativa, lo que limita la portabilidad del drafter a otras arquitecturas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Avifenesh/Nemotron-H-8B-Reasoning-128K-ZeroKV-v4
- Modelo base: https://huggingface.co/nvidia/Nemotron-H-8B-Reasoning-128K
- Dataset de entrenamiento: https://huggingface.co/datasets/Avifenesh/nemotron-zerokv-onpolicy-multidomain
- Licencia NVIDIA Open Model License: https://www.nvidia.com/en-us/agreements/enterprise-software/nvidia-open-model-license/
- Repositorio vLLM: https://github.com/vllm-project/vllm
