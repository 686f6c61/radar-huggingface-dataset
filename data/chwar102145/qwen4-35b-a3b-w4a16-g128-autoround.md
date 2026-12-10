# chwar102145/Qwen4-35B-A3B-W4A16-G128-AutoRound

## Resumen

Qwen4-35B-A3B es un modelo de lenguaje multimodal con arquitectura Mixture-of-Experts (MoE) desarrollado por el equipo Qwen (Alibaba). Esta ficha describe la versión cuantizada publicada por el usuario chwar102145 en Hugging Face: `Qwen4-35B-A3B-W4A16-G128-AutoRound`, una cuantización selectiva INT4 del backbone MoE construida con Intel AutoRound, que mantiene en BF16 sin tocar la tabla de embeddings PLE (Per-Layer N-gram Embedding) de 20,48 mil millones de parámetros, así como las capas de visión, atención, routers, Gated Residual y MTP.

El problema que resuelve esta variante es el coste de servir un modelo MoE multimodal grande: al cuantizar únicamente los expertos enrutados a INT4 simétrico de 4 bits con grupo de 128 (W4A16-G128), el backbone GPU-residente baja a 23,28 GiB, mientras que la tabla PLE puede mantenerse en RAM de host o mmap desde NVMe en motores como vLLM o SGLang. Esto permite servir el modelo en GPUs de 32 GB con offloading de PLE, a costa de un footprint en disco de 61,44 GiB.

La relevancia actual radica en que conserva la precisión del modelo base BF16 con una degradación marginal (77,94 % frente a 78,07 % de precisión agregada según la auditoría del autor), y ofrece compatibilidad con vLLM (≥ 0.35), SGLang y Transformers (≥ 5.0), incluyendo soporte para Intel XPU y AMD MI300X. La licencia es Apache 2.0.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | MoE con Per-Layer N-gram Embedding (PLE), visión y MTP; transformer multimodal |
| Parámetros totales | 56,82B lógicos (35B MoE + 20,48B PLE + 0,86B MTP + 0,45B visión); safetensors reporta 28.920.654.483 elementos almacenados por el empaquetado int32 |
| Parámetros activos | 3B (según el sufijo A3B del nombre del modelo) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | W4A16-G128 (INT4 simétrico 4 bits, grupo 128) solo en expertos MoE enrutados; PLE, MTP, visión, atención, routers y Gated Residual en BF16 |
| Idiomas soportados | multilingüe (lista concreta no disponible) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (empaquetado GPTQ/AutoRound, `auto_round:auto_gptq`) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B combina una arquitectura Mixture-of-Experts con una tabla de embeddings PLE de 20,48 mil millones de parámetros (38,15 GiB en BF16), capas de visión para entrada image-text-to-text, un módulo MTP (Multi-Token Prediction) de 0,86B y 0,45B de parámetros de visión. Los expertos enrutados se cuantizan a INT4 simétrico con tamaño de grupo 128 mediante Intel AutoRound, con calibración, mientras que el resto de componentes permanece en BF16 sin comprimir. Los detalles sobre el número de tokens de entrenamiento, la composición del dataset y las técnicas de alineación (RLHF/DPO) del modelo base no están disponibles en la información proporcionada.

La innovación clave de esta variante es la cuantización selectiva: solo se cuantiza el backbone MoE (15,59 GiB de expertos INT4 + 5,26 GiB de capas densas/atención/Gated Residual), dejando intacta la tabla PLE, que por ser una operación de lookup puro puede residir en RAM de host o NVMe en lugar de VRAM. Según la auditoría del autor, la precisión agregada en 6.020 tareas es del 77,94 % frente al 78,07 % del BF16 base (diferencia de -0,13 pp, p = 0,7624), con MATH-500 en 98,20 % frente a 97,60 % y TriviaQA con -0,65 pp no significativo.

## Capacidades

- Generación de texto y razonamiento multilingüe.
- Comprensión de imágenes y texto (pipeline image-text-to-text).
- Razonamiento matemático (MATH-500 reportado en 98,20 %).
- Respuesta a preguntas factuales (TriviaQA, PopQA).
- Seguimiento de instrucciones (IFEval evaluado en la auditoría del autor).
- Capacidad de predicción multi-token (MTP) integrada.
- Soporte de tool calling / function calling: no disponible en la información.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información.
- Modo thinking (etiquetas think mencionadas en la auditoría con "Thinking OFF"): sí, existe un modo de razonamiento desactivable.

## Casos de uso

- Servicio de inferencia multimodal en GPUs de 32 GB: gracias al offloading de la tabla PLE a RAM de host o NVMe, el modelo puede servirse en una sola GPU consumer o profesional de 32 GB con vLLM o SGLang, manteniendo el backbone INT4 en VRAM.
- Despliegue en clústeres con Intel XPU: la variante incluye soporte específico para Intel XPU (PRs de vLLM y `auto-round-lib>=0.17.0`), adecuada para infraestructuras basadas en aceleradores Intel.
- Inferencia en AMD MI300X (gfx942): el autor indica esta variante como opción para MI300X con Transformers, aprovechando la PLE en BF16 sin pérdida.
- Razonamiento matemático y científico: con MATH-500 en 98,20 %, es adecuado para asistentes de resolución de problemas matemáticos y verificación de cálculos.
- Respuesta a preguntas factuales con contexto largo: el modelo mantiene precisión en TriviaQA y PopQA, útil para sistemas de QA sobre bases de conocimiento.
- Evaluación y benchmarking de cuantización: sirve como checkpoint de referencia para estudiar el impacto de la cuantización selectiva W4A16 en modelos MoE con tablas de embeddings grandes.
- Procesamiento de documentos con imágenes: al ser image-text-to-text, puede extraer información de capturas, diagramas o documentos escaneados en pipelines de automatización.

## Benchmarks y rendimiento

Datos de la auditoría del autor (6.020 tareas, tres jueces LLM con kappa de Cohen 0,931–0,947):

| Benchmark | Este checkpoint (BF16-PLE) | BF16 base | Diferencia |
|---|---|---|---|
| Precisión agregada (6.020 tareas) | 77,94 % | 78,07 % | -0,13 pp (p = 0,7624) |
| Precisión agregada (mayoría 3 jueces) | 78,21 % | 78,47 % | -0,26 pp |
| MATH-500 | 98,20 % | 97,60 % | +0,60 pp |
| TriviaQA | no disponible (solo delta) | no disponible | -0,65 pp (p = 0,275) |
| PopQA (N=1.000, C=32) | 49,50 % | 48,30 % | +1,20 pp (p = 0,2513) |
| PopQA Tier-1 (s_pop < 100) | 26,0 % | 24,0 % | +2,0 pp |

Throughput y latencia por topología no están disponibles en el texto proporcionado; el autor remite a su guía externa para benchmarks de hardware (TP=1/2/4) y telemetría energética.

## Requisitos de hardware

- VRAM estimada: 23,28 GiB de pesos GPU-residentes (15,59 GiB expertos INT4 + 5,26 GiB densas/atención/Gated Residual + 1,60 GiB MTP BF16 + 0,83 GiB visión BF16); reducible a 22,45 GiB en modo solo texto con MTP.
- La tabla PLE (38,15 GiB en BF16) se mantiene en RAM de host (≥ 64 GB en TP=1/2, ≥ 96 GB en TP=4 recomendado) o mmap desde NVMe (0 GiB de VRAM).
- GPU recomendadas: una GPU de 32 GB con offloading de PLE; AMD MI300X (gfx942) para Transformers; Intel XPU con PRs específicos y `--enforce-eager`.
- Cabe en GPU consumer de 32 GB (por ejemplo, RTX 5090 o similar) con offloading de PLE en host RAM; no cabe en GPUs de 24 GB sin offloading adicional.
- Opciones de despliegue: vLLM (≥ 0.35 / nightly con PR #71659), SGLang (PR #55220 más corrección del prefijo VL en `auto_round.py`), Transformers (≥ 5.0 con soporte Qwen4, `auto-round>=0.18.0`, `accelerate` y PR #51715 para offload de CPU en una sola GPU).
- Latencia y throughput: no disponibles en el texto proporcionado (el autor remite a su guía externa).

## Comparativa con modelos similares

| Modelo | Parámetros | Cuantización | Footprint | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este checkpoint (W4A16-G128, PLE BF16) | 56,82B lógicos (35B MoE) | INT4 expertos + PLE BF16 | 61,44 GiB disco; 23,28 GiB VRAM | apache-2.0 | Hugging Face |
| Qwen4-35B-A3B-W4A16-G128-AutoRound-FP8PLE | 56,82B lógicos | INT4 expertos + PLE FP8 | 42,37 GiB disco | apache-2.0 | Hugging Face |
| Qwen4-35B-A3B-W4A16-G128-AutoRound-INT4PLE-G32 | 56,82B lógicos | INT4 expertos + PLE INT4-G32 | 35,21 GiB disco; 2,98 GiB/card PLE en TP=4 | apache-2.0 | Hugging Face |
| Qwen/Qwen4-35B-A3B (base BF16) | 56,82B lógicos | BF16 | 105,84 GiB (según el autor) | apache-2.0 | Hugging Face |

Las tres variantes cuantizadas comparten el mismo backbone INT4 y difieren en el tratamiento de la PLE: BF16 (esta), FP8 (42,37 GiB) e INT4-G32 (35,21 GiB, requiere overlay Triton en SGLang). La variante INT4-G32 es la de menor footprint y mayor throughput en 4x B70 (1.467–1.642 tok/s según el autor).

## Limitaciones y advertencias

- La tabla PLE en BF16 exige 38,15 GiB adicionales en RAM de host o NVMe; sin offloading, cargar el modelo completo en una sola GPU provoca OOM.
- El footprint en disco es de 61,44 GiB, considerablemente mayor que las variantes FP8PLE e INT4PLE-G32.
- La auditoría del autor detecta sangrado de idioma/escritura extranjera del 0,23 %–0,30 % en prompts IFEval no ingleses con thinking desactivado; el fenómeno ya existe en el BF16 base (13/31 frente a 14/31).
- Riesgo de alucinación inherente a modelos de lenguaje; no hay datos específicos de tasa de alucinación en la información disponible.
- Requiere versiones concretas de software (vLLM ≥ 0.35, SGLang con PR #55220, Transformers ≥ 5.0) y parches específicos; la incompatibilidad de versiones puede impedir el despliegue.
- El soporte en Intel XPU requiere `--enforce-eager` y `auto-round-lib>=0.17.0`, con posibles limitaciones de rendimiento.
- Licencia Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base Qwen4-35B-A3B.
- Longitud de contexto no documentada en la información proporcionada; verificar antes de usos con ventanas largas.

## Enlaces

- Hugging Face (este checkpoint): https://huggingface.co/chwar102145/Qwen4-35B-A3B-W4A16-G128-AutoRound
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Variante FP8PLE: https://huggingface.co/chwar102145/Qwen4-35B-A3B-W4A16-G128-AutoRound-FP8PLE
- Variante INT4PLE-G32: https://huggingface.co/chwar102145/Qwen4-35B-A3B-W4A16-G128-AutoRound-INT4PLE-G32
- Guía del autor (benchmarks de hardware): https://xencorenexus.com/guides/qwen4-35b-a3b-int4-ple-g32-study-b70
- Benchmarks del autor: https://xencorenexus.com/benchmarks
