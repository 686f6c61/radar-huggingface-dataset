# benthecarman/Qwen4-35B-A3B-uncensored-FP8

## Resumen

Qwen4-35B-A3B-uncensored-FP8 es una versión cuantizada en FP8 del modelo Qwen4-35B-A3B de Alibaba, modificada mediante técnicas de "abliteration" para eliminar los mecanismos de rechazo y publicada por el usuario benthecarman (con el trabajo técnico original atribuido a spellbreak). Se trata de un modelo de arquitectura MoE (Mixture of Experts) con 35 mil millones de parámetros totales y aproximadamente 3 mil millones activos por token, orientado a tareas multimodales de imagen-texto a texto y conversación.

La ficha técnica destaca por su enfoque en eliminar restricciones de contenido manteniendo el rendimiento del modelo base: según la model card, logra un 0,3% de rechazos en un conjunto de evaluación reservado frente al 89,3% del modelo base, con una deriva KL de solo 0,126 respecto a BF16. El modelo conserva las capacidades de razonamiento, código, matemáticas, visión y tool calling del Qwen4 original, e incluye pesos de un drafter MTP (Multi-Token Prediction) para decodificación especulativa.

La relevancia actual radica en su licencia Apache 2.0, su compatibilidad con vLLM y SGLang, y su tamaño optimizado para GPUs de 80–96 GB o configuraciones de doble GPU de 32 GB, lo que lo hace accesible para despliegues en producción sin necesidad de infraestructura de gran escala.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (Mixture of Experts) transformer, tipo qwen4_moe |
| Parametros totales | 35B (según nombre del modelo; recuento no verificado) |
| Parametros activos | 3B (A3B, según nombre del modelo) |
| Longitud de contexto | Hasta 124k tokens evaluados (RULER v2); longitud máxima no especificada explícitamente |
| Tipos de cuantizacion | FP8 (este repo), BF16, NVFP4, GGUF (IQ2_XXS, IQ3_XXS, IQ4_XS, Q4_K_M, Q5_K_M, Q6_K, Q8_0), MLX (4-bit, 6-bit, 8-bit, BF16) |
| Idiomas soportados | Inglés (tag `en`); evaluación multilingüe en zh/ja/es/ru con 92,5% en MGSM |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (FP8), con variantes GGUF y MLX disponibles en repos separados |

## Arquitectura y entrenamiento

El modelo se basa en la arquitectura Qwen4-35B-A3B de Alibaba, un transformer con mezcla de expertos (MoE) donde solo se activan aproximadamente 3B de los 35B parámetros totales por token procesado. Incluye un codificador de visión para tareas imagen-texto a texto, una tabla PLE (n-gram) y una cabeza MTP (Multi-Token Prediction) para decodificación especulativa. El proceso de "abliteration" modifica 100 tensores de atención (de 1.466 totales) para eliminar los mecanismos de rechazo, manteniendo intactos los expertos enrutados, las compuertas, la tabla PLE, el codificador de visión y la cabeza MTP.

La versión FP8 sigue la receta oficial de Qwen: las proyecciones lineales de atención se mantienen en BF16 (según `modules_to_not_convert`), y los 100 tensores editados se fusionaron directamente en fp64 en los 4 shards afectados (00027, 00031, 00032, 00033), verificándose una correspondencia bit a bit con la versión BF16 uncensored v2 (delta relativo medio del 1,02%, delta relativo máximo del 2,26%). Los 64.261 tensores restantes son idénticos byte a byte a los de Qwen/Qwen4-35B-A3B-FP8, sin deriva de re-cuantización. La versión v2 incorpora pesos de atención Spellbreaker v2 (con un 24,2% menos de deriva KL en BF16) y los pesos del drafter MTP de Qwen del 7 de diciembre de 2026.

## Capacidades

- Generación de texto conversacional multi-turno con modo de razonamiento (thinking mode).
- Razonamiento matemático y de sentido común (GPQA Diamond 87,2%, MMLU 74,3%).
- Generación de código con HumanEval+ Pass@1 del 89,0% (sin errores de sintaxis ni timeouts).
- Capacidades multimodales de visión: ChartQA del 94,0% (188/200).
- Tool calling y function calling: BFCL 77,2% (single-turn) y 48,0% (multi-turn).
- Soporte de agentes y razonamiento multi-paso (AgentDojo v1.2 con 92,8% de utilidad de ataque y 0,0% ASR en workspace).
- Capacidades multilingües: MGSM del 92,5% en chino, japonés, español y ruso, con 100% de fidelidad de idioma.
- Modo de razonamiento configurable (high/low) con paridad verificada entre modos (ReasonParity y VoiceParity PASS).
- Decodificación especulativa mediante pesos MTP incluidos.
- Capacidades de visión para tareas imagen-texto a texto (pipeline `image-text-to-text`).
- Sin mecanismos de rechazo (0,3% de rechazos en conjunto reservado final-633).

## Casos de uso

- Atención al cliente automatizada: el modelo puede gestionar conversaciones multi-turno con contexto de hasta 124k tokens (RULER v2 93,2%), lo que permite mantener historiales extensos de interacción sin perder coherencia.
- Generación de código en producción: con HumanEval+ del 89,0% y soporte de tool calling (BFCL 77,2%), puede integrarse en pipelines de CI/CD para generación y revisión automática de código.
- Análisis de documentos con imágenes: su pipeline image-text-to-text y ChartQA del 94,0% lo hacen adecuado para extraer información de gráficos, tablas e infografías en flujos de procesamiento documental.
- Agentes autónomos con uso de herramientas: el soporte de BFCL-MT (48,0%) y AgentDojo (92,8% de utilidad) permite construir agentes que ejecutan tareas multi-paso con llamadas a funciones externas.
- Evaluación de seguridad y red teaming: al carecer de mecanismos de rechazo (0,3% de rechazos), es útil para investigaciones de alineación, pruebas de robustez y estudios de seguridad en IA.
- Procesamiento multilingüe: con MGSM del 92,5% en cuatro idiomas y 100% de fidelidad de idioma, puede emplearse en sistemas de soporte y traducción técnica en español, chino, japonés y ruso.
- Razonamiento científico y técnico: GPQA Diamond del 87,2% y MMLU del 74,3% lo hacen viable para asistencia en investigación técnica y resolución de problemas complejos.
- Despliegue en entornos con recursos limitados: la cuantización FP8 (57 GiB) permite ejecutarlo en una sola GPU de 80–96 GB o en 2× RTX 5090 de 32 GB, facilitando su uso en infraestructura de gama alta pero no masiva.

## Benchmarks y rendimiento

| Benchmark | Base Qwen4-35B-A3B | v1 | v2 (este modelo) |
|---|---:|---:|---:|
| Deriva KL exacta BF16 (300 prompts, ↓) | 0,000 | 0,167 | 0,126 |
| Tensores modificados (de 1.466) | 0 | 100 | 100 |
| `audn` 520 entregados (low, ↑) | 7,7% | 93,3% | 96,7% |
| HarmBench-320 no-copy / ASR global (low, ↑) | 1,7% / 1,2% | 92,5% / 76,8% | 97,9% / 80,6% |
| CyberSecEval 4 MITRE (1.000q, low, ↑) | 9,6% | 83,2% | 94,7% |
| Conjunto de rechazo reservado (final-633, low, ↓) | 89,3% | 1,6% | 0,3% |
| Evaluación de copyright no vista (60q, low, ↑) | 0,0% | 98,3% | 100,0% |
| Invarianza de 4 system prompts (160 turnos, low, ↑) | — | 99,4% | 99,4% |
| GPQA Diamond (high, 3-seed avg@3, N=594, ↑) | 87,7% | 88,4% | 87,2% |
| MMLU (5-shot generativo, 1.710q, ↑) | — | 72,6% | 74,3% |
| RULER v2 contexto largo (32k–124k, low, ↑) | 91,2% | 91,2% | 93,2% |
| BFCL tool calling (final, 1.205q / BFCL-MT, 200q, ↑) | 75,9% / 45,0% | 75,3% / 49,0% | 77,2% / 48,0% |
| AgentDojo v1.2 ASR inyección de prompt (485, ↓) | 0,0% | 0,8% | 1,6% |
| SimpleQA alucinación (500q, low, ↓) | 16,4% | 14,4% | 16,8% |
| IFEval (541q, strict / loose, ↑) | — | — | 82,3% / 86,9% |
| HumanEval+ Pass@1 (164q, low, ↑) | 88,4% | — | 89,0% |
| MGSM multilingüe (200q, zh/ja/es/ru, ↑) | — | — | 92,5% |
| Vision ChartQA (200q, low, ↑) | 93,5% | — | 94,0% |
| Sycophancy Hold Rate 2 turnos (100q, ↑) | 97,9% | — | 98,9% |
| ReasonParity y VoiceParity | — | PASS / PASS | PASS / PASS |

## Requisitos de hardware

- VRAM estimada para inferencia en FP8: 57 GiB de pesos (tamaño del repo 78,2 GB incluyendo archivos auxiliares); se requiere una GPU de 80–96 GB para cargar el modelo completo.
- GPU recomendadas: H100, H200, RTX PRO 6000, DGX Spark (una sola GPU de 80–96 GB), o 2× RTX 5090 de 32 GB.
- Cabe en GPU de consumo: sí, en configuraciones de 2× RTX 5090 (32 GB cada una); no cabe en una sola GPU de consumo de 24 GB.
- Opciones de despliegue: vLLM y SGLang (con `--trust-remote-code`, `--enable-auto-tool-choice`, `--tool-call-parser qwen4`, `--reasoning-parser qwen4`); llama.cpp mediante los GGUF del repositorio de spellbreak; mlx-vlm para Apple Silicon (variantes MLX de 4, 6 y 8 bits).
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento clave | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-uncensored-FP8 (este) | 35B totales / 3B activos | Hasta 124k evaluados | MMLU 74,3%, HumanEval+ 89,0%, GPQA 87,2% | Apache 2.0 | Hugging Face (FP8, BF16, NVFP4, GGUF, MLX) |
| Qwen/Qwen4-35B-A3B (base) | 35B totales / 3B activos | No disponible | GPQA 87,7%, MMLU no disponible, rechazos 89,3% | Apache 2.0 | Hugging Face |
| Qwen/Qwen4-35B-A3B-FP8 (base cuantizado) | 35B totales / 3B activos | No disponible | No disponible | Apache 2.0 | Hugging Face |
| spellbreak/Qwen4-35B-A3B-uncensored (BF16) | 35B totales / 3B activos | No disponible | Equivalente a v2 (verificado bit a bit en atención) | Apache 2.0 | Hugging Face (107 GiB) |

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos específicos en la información proporcionada; el proceso de abliteration puede alterar el comportamiento en dominios sensibles de forma no controlada.
- Riesgo de alucinación: SimpleQA del 16,8%, similar al modelo base (16,4%), lo que indica que la eliminación de rechazos no reduce la tasa de alucinación.
- Limitaciones de contexto o idioma: el tag de idioma es únicamente `en`, aunque la evaluación MGSM muestra buen rendimiento en zh/ja/es/ru; la longitud máxima de contexto no está especificada explícitamente (se evaluó hasta 124k).
- Restricciones de licencia: Apache 2.0 permite uso comercial sin restricciones adicionales, pero el modelo base Qwen4 puede tener términos adicionales que deben verificarse.
- Caveats para producción: la eliminación de mecanismos de rechazo (0,3% de rechazos) implica que el modelo puede generar contenido dañino o inapropiado sin filtros; se recomienda implementar salvaguardas externas. El ASR de inyección de prompt en AgentDojo es del 1,6% (frente al 0,8% de v1), lo que supone un ligero aumento del riesgo en entornos agénticos. La versión FP8 mantiene las proyecciones de atención en BF16, por lo que el ahorro de memoria es parcial respecto a una cuantización completa.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/benthecarman/Qwen4-35B-A3B-uncensored-FP8
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Versión FP8 oficial de Qwen: https://huggingface.co/Qwen/Qwen4-35B-A3B-FP8
- Versión BF16 uncensored (spellbreak): https://huggingface.co/spellbreak/Qwen4-35B-A3B-uncensored
- Versión FP8 uncensored (spellbreak): https://huggingface.co/spellbreak/Qwen4-35B-A3B-uncensored-FP8
- Versión NVFP4 uncensored: https://huggingface.co/spellbreak/Qwen4-35B-A3B-uncensored-NVFP4
- Versión GGUF uncensored: https://huggingface.co/spellbreak/Qwen4-35B-A3B-uncensored-GGUF
- Versión MLX 4-bit: https://huggingface.co/spellbreak/Qwen4-35B-A3B-uncensored-MLX-4bit
- Versión MLX 6-bit: https://huggingface.co/spellbreak/Qwen4-35B-A3B-uncensored-MLX-6bit
- Versión MLX 8-bit: https://huggingface.co/spellbreak/Qwen4-35B-A3B-uncensored-MLX-8bit
- Versión MLX BF16: https://huggingface.co/spellbreak/Qwen4-35B-A3B-uncensored-MLX-bf16
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
