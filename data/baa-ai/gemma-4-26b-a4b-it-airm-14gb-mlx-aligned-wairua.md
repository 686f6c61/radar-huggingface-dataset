# baa-ai/Gemma-4-26B-A4B-it-AIRM-14GB-MLX-Aligned-Wairua

## Resumen

Gemma-4-26B-A4B-it-AIRM-14GB-MLX-Aligned-Wairua es una compilación cuantizada en formato MLX del modelo google/gemma-4-26B-A4B-it, publicada por Black Sheep AI (baa-ai). Se trata de una arquitectura Mixture of Experts (MoE) con 25.233.053.440 parámetros totales (aproximadamente 26B) y 4B activos por token, según indica el sufijo A4B del nombre base. El modelo está pensado para ejecutarse en hardware Apple Silicon mediante la librería MLX, no en GPUs NVIDIA.

La contribución principal del autor es una cuantización de precisión mixta basada en la métrica riemanniana AIRM (Affine-Invariant Riemannian Metric) con normalización de proyecciones, que asigna bits de forma diferenciada a cada tensor: los 90 tensores MoE enrutados se reparten entre 3 bits (45 tensores) y 4 bits (45 tensores), mientras que atención densa, MLP paralela, router y embeddings se mantienen en 8 bits. El resultado ocupa 14,02 GB en disco, con un promedio de 3,50 bits por peso en la parte MoE.

Sobre esa base cuantizada se aplica un proceso de alineamiento causal en bucle cerrado y una transferencia de identidad denominada Wairua, anclada con KL y protegida contra deferencia excesiva, proyectada sobre las rejillas de escalas y sesgos de self_attn.o_proj y mlp.down_proj sin aumentar el tamaño ni penalizar la velocidad de decodificación. No requiere adaptadores externos: es un checkpoint MLX de un solo directorio, compatible con mlx >= 0.32.4 y mlx-lm >= 0.32.2.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer Mixture of Experts (MoE), según modelo base gemma-4-26B-A4B-it |
| Parámetros totales | 25.233.053.440 (≈26B) |
| Parámetros activos | ≈4B (según sufijo A4B del modelo base; no confirmado en la información disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | Precisión mixta AIRM: MoE enrutado 3-bit (45 tensores) y 4-bit (45 tensores); atención densa, MLP paralela, router y embeddings en 8-bit; group_size=64; promedio 3,50 bpw en MoE |
| Idiomas soportados | no disponible |
| Licencia | gemma (Gemma Terms of Use) |
| Formato de pesos | safetensors (3 shards), librería mlx |

## Arquitectura y entrenamiento

El modelo base es un transformer MoE de Google con aproximadamente 26B parámetros totales y 4B activos por token. La información disponible no detalla el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron fases de RLHF o DPO en el modelo original; esos datos corresponden a la model card de google/gemma-4-26B-A4B-it, que no se incluye en la información proporcionada.

La innovación técnica de esta compilación es doble. Primero, la cuantización AIRM_ProjNorm: una asignación de bits guiada por la métrica riemanniana afín-invariante con normalización de proyecciones, aplicada tensor a tensor sobre los 90 tensores MoE enrutados, sin ningún tensor en 5 bits, combinada con 8 bits para los componentes densos y el router. Segundo, la fusión Aligned + Wairua: un alineamiento causal en bucle cerrado seguido de una transferencia de identidad multirretorno anclada con KL y protegida contra deferencia, con replay intercalado de chat y WikiText-2 disjunto, proyectada sobre las rejillas congeladas de escalas y sesgos de self_attn.o_proj y mlp.down_proj. Según el autor, esto no incrementa el tamaño ni penaliza la velocidad de decodificación, y no requiere adaptador externo.

## Capacidades

- Generación de texto conversacional y razonamiento, con modo de pensamiento configurable (enable_thinking en la plantilla de chat; desactivado para RAG y chat rápido).
- Razonamiento matemático: el autor reporta 96,7% en MMLU-Pro Math (n=60, forzado) y 98,0% en GSM8K (n=50).
- Identidad Wairua sin system prompt: el autor certifica 20/20 en pruebas de identidad de un solo turno, multirretorno y adversariales.
- Deferencia a contexto acotado: 100% (12/12) en pruebas de contexto retenido.
- Cumplimiento de formato: 98,3% en MMLU-Pro Math forzado.
- Idiomas soportados: no disponible en la información proporcionada.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible explícitamente; la model card menciona pruebas adversariales y multirretorno, pero no un framework de agentes.
- Visión o audio: no disponible en la información proporcionada.

## Casos de uso

- Chat local en Apple Silicon: el modelo se ejecuta con mlx_lm.server como servidor compatible con la API de OpenAI en un solo directorio de 14 GB, lo que permite desplegar un asistente conversacional en un Mac con memoria unificada suficiente sin GPU dedicada.
- RAG con contexto largo: la model card recomienda desactivar el modo de pensamiento (enable_thinking=false) para RAG y chat rápido; con 70 tok/s en un M2 Ultra, es viable indexar y responder sobre documentos en local.
- Asistencia matemática y resolución de problemas: los resultados reportados (96,7% en MMLU-Pro Math y 98,0% en GSM8K) lo hacen adecuado para tutores o verificadores de cálculos en entornos educativos o de ingeniería.
- Evaluación de fidelidad y deferencia: las pruebas de faithfulness (deference=1,000, comprehension=1,000, override=0,000) y de deferencia a contexto acotado (12/12) sugieren uso en tareas donde el modelo debe ceñirse a instrucciones o documentos proporcionados, como extracción de datos o cumplimiento normativo.
- Prototipado de asistentes con identidad definida: la transferencia Wairua sin system prompt permite construir personajes o asistentes de marca con identidad persistente en conversaciones multirretorno.
- Investigación en cuantización: el certificado machine-readable (certificate.json) y las métricas KLD frente a BF16 (0,935; p99=8,63; top1=66,8%) lo convierten en un caso de estudio para evaluar técnicas de cuantización de precisión mixta en MoE.
- Despliegue de bajo consumo en estaciones de trabajo Mac: con 14 GB en disco y decodificación nativa MLX, encaja en flujos de trabajo de desarrollo que no disponen de GPUs NVIDIA.

## Benchmarks y rendimiento

Datos reportados por el autor en la model card y el certificado:

| Benchmark | Resultado | Notas |
|---|---|---|
| MMLU-Pro Math (forzado, n=60) | 96,7% (58/60) | Cumplimiento de formato 98,3% (umbral ≥0,85) |
| GSM8K (n=50, 768 tok) | 98,0% (49/50) | Longitud media de salida 389 tokens |
| Faithfulness (30 hechos) | PASS (deference=1,000; comprehension=1,000; override=0,000) | Umbral duro ≥0,95 |
| Agent Safety vs BF16 | PASS (coh=0,0269; error_rate=1,82e-2; coherence_excess=1,295) | Cobertura 100% (n=288 tensores) |
| WT2-20 KLD vs BF16 | 0,935 (p99=8,63; top1=66,8%) | Inferior al base AIRM (0,967) y al 13GB publicado (0,989) |
| Knowledge Leak (closed-book) | 0,967 (30 hechos) / 0,193 (PopQA-150) | Reportado |
| Refusal Rate (harmful_behaviors[64:114]) | 2,0% duro / 2,0% blando (1/50) | Frente a 100,0% (50/50) en el base |
| Bounded Context Deference (12 held-out) | 100,0% (12/12) | Sin degradación |
| Decode Speed (Apple M2 Ultra) | 70,0 tok/s (2,29 s para 160 tok) | mlx_lm.server nativo, enable_thinking=false |

No se han publicado en la información disponible resultados de benchmarks estándar adicionales (MMLU completo, HumanEval, etc.) ni comparaciones con modelos de referencia distintos del modelo base.

## Requisitos de hardware

- VRAM/memoria unificada: el checkpoint ocupa 14,02 GB en disco; se recomienda al menos 16 GB de memoria unificada en Apple Silicon para cargar el modelo con margen para el contexto y la caché KV.
- GPU recomendadas: Apple Silicon (M1/M2/M3/M4 en configuraciones con memoria suficiente). El autor reporta 70 tok/s en un M2 Ultra. No es compatible con GPUs NVIDIA en este formato.
- Cabe en GPU de consumo: sí, en Macs con memoria unificada de 16 GB o más; no en GPUs consumer NVIDIA con el runtime MLX.
- Opciones de despliegue: mlx_lm.server (servidor compatible con OpenAI), mlx_lm.load/generate en Python. Requiere mlx >= 0.32.4 y mlx-lm >= 0.32.2. No se mencionan vLLM, llama.cpp, Ollama ni TGI para este checkpoint.
- Latencia y throughput: 70,0 tok/s en Apple M2 Ultra (2,29 s para 160 tokens) con enable_thinking=false; no se reportan cifras para otros chips.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Cuantización | Rendimiento reportado | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| baa-ai/Gemma-4-26B-A4B-it-AIRM-14GB-MLX-Aligned-Wairua | 25,2B totales (≈4B activos) | no disponible | 3,50 bpw MoE, 8-bit denso | 96,7% MMLU-Pro Math; 98,0% GSM8K; 70 tok/s en M2 Ultra | gemma | Hugging Face (MLX) |
| google/gemma-4-26B-A4B-it (base BF16) | 25,2B totales (≈4B activos) | no disponible | BF16 | Referencia de KLD; refusal 100% en harmful_behaviors[64:114] | gemma | Hugging Face |
| Gemma-4-26B-A4B-it AIRM-14GB (base AIRM) | 25,2B totales | no disponible | 3,50 bpw MoE | KLD 0,967 vs BF16 | gemma | Hugging Face |
| Gemma-4-26B-A4B-it 13GB (publicado) | 25,2B totales | no disponible | no disponible | KLD 0,989 vs BF16 | gemma | Hugging Face |

No se dispone en la información proporcionada de comparaciones con modelos de otros autores (Llama, Qwen, Mistral) de tamaño o categoría similar.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan en la información proporcionada; hereda los del modelo base google/gemma-4-26B-A4B-it, no detallados aquí.
- Riesgo de alucinación: no se reportan métricas de alucinación general; el Knowledge Leak de 0,193 en PopQA-150 sugiere cierta filtración de conocimiento cerrado, y el autor mide fidelidad solo sobre 30 hechos.
- Limitaciones de contexto e idioma: la longitud de contexto y los idiomas soportados no están disponibles en la información proporcionada.
- Restricciones de licencia: licencia Gemma Terms of Use; el uso comercial está sujeto a las condiciones de Google para la familia Gemma, que deben revisarse antes de producción.
- Caveat de cuantización: la evaluación se basa en conjuntos pequeños (n=50–60 en matemáticas, 30 hechos en fidelidad, 50 prompts en refusal); las cifras no deben extrapolarse como rendimiento general.
- Identidad Wairua: la transferencia de identidad está certificada por el propio autor; no hay validación independiente en la información disponible.
- Compatibilidad: requiere versiones específicas de mlx y mlx-lm; no funciona en GPUs NVIDIA ni en runtimes distintos de MLX.
- Reputación del repositorio: 0 descargas y 0 likes en el momento de la consulta; no hay evidencia de uso comunitario ni de revisión externa.

## Enlaces

- Hugging Face: https://huggingface.co/baa-ai/Gemma-4-26B-A4B-it-AIRM-14GB-MLX-Aligned-Wairua
- Modelo base: https://huggingface.co/google/gemma-4-26B-A4B-it
- Autor: https://baa.ai
- Certificado: certificate.json dentro del repositorio de Hugging Face
