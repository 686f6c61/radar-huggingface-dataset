# GargantuaLabs/Qwen4-35B-A3B-GQX

## Resumen

GargantuaLabs/Qwen4-35B-A3B-GQX es una cuantización de precisión mixta con detección de sensibilidad (NVFP4 + FP8) del modelo Qwen/Qwen4-35B-A3B, publicada por Gargantua Labs el 25 de diciembre de 2026. El objetivo es reducir la huella de memoria del modelo base sin degradar su calidad: el checkpoint completo ocupa 51,81 GB repartidos en cuatro shards de safetensors y cabe en una única GPU NVIDIA Blackwell de 96 GB, manteniendo el contexto nativo de 1.048.576 tokens.

La relevancia de esta ficha radica en que la cuantización emplea el formato estándar ModelOpt `MIXED_PRECISION`, por lo que es un reemplazo directo (drop-in) en vLLM sin kernels personalizados ni flags especiales de cuantización. Según los datos publicados por el autor, el modelo obtiene 66,96 en el Local AI Intelligence Index v0.1 de OpenEvals, frente a 65,15 del checkpoint NVFP4 uniforme de NVIDIA y 61,00 de la API oficial en FP8.

Se trata de una cuantización de solo-post-entrenamiento (PTQ) con calibración sobre 10,49 millones de tokens, orientada a despliegues de inferencia multimodal imagen-texto en entornos agénticos con contexto largo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE transformer (40 capas MoE) con soporte multimodal imagen-texto; cuantización mixta NVFP4 + FP8 |
| Parametros totales | 35B (según denominación del modelo base, sin recuento verificado) |
| Parametros activos | A3B (~3B activos, según denominación del modelo base) |
| Longitud de contexto | 1.048.576 tokens (1M nativo) |
| Tipos de cuantizacion | NVFP4 (W4A4, group size 16) en 26 capas MoE; FP8 E4M3 en las 14 capas MoE de mayor sensibilidad; formato ModelOpt MIXED_PRECISION |
| Idiomas soportados | No disponibles en la model card (la evaluación de fidelidad cubre dominios multilingüe y tailandés) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (4 shards, ModelOpt); 51,81 GB de checkpoint; 51,8 GB de tamaño de repositorio |

## Arquitectura y entrenamiento

El modelo base es un transformer Mixture-of-Experts multimodal con 40 capas MoE. La cuantización GQX aplica un esquema de precisión mixta guiado por sensibilidad: en lugar de aplicar PTQ uniforme a las 40 capas MoE, asigna NVFP4 (pesos y activaciones 4 bits, group size 16) a 26 capas de expertos y preserva en FP8 E4M3 las 14 capas de mayor sensibilidad. La calibración se realizó sobre 10,49 millones de tokens diversos (codificación, razonamiento, uso de herramientas, contexto largo y multilingüe), cubriendo el 99,96 % de los expertos.

No se detalla en la información disponible el número de tokens de entrenamiento del modelo base, la composición de su dataset ni si hubo etapas de RLHF o DPO. La versión publicada es exclusivamente PTQ de formato estándar; los pipelines QAT/QAD y el motor de inferencia de bajos bits propios de Gargantua no se incluyen en esta release. El formato se exporta como ModelOpt estándar para compatibilidad directa con vLLM upstream.

## Capacidades

- Generación de texto y razonamiento en múltiples pasos.
- Procesamiento multimodal imagen-texto (pipeline `image-text-to-text`).
- Generación de código y uso de herramientas/agentic workflows; la evaluación incluye tareas de DeepSWE y Terminal-Bench 2.1.
- Soporte de contexto largo: hasta 1.048.576 tokens nativos, con margen para KV cache en GPU de 96 GB.
- Capacidad multilingüe (se evalúan dominios multilingüe y tailandés con 0 errores UTF-8 `U+FFFD`).
- Compatibilidad con function calling / tool use implícita en los benchmarks agénticos.
- No se documentan modos `thinking` ni capacidades de audio en la información proporcionada.

## Casos de uso

- **Ingeniería de software agéntica**: el modelo está evaluado en Terminal-Bench 2.1 (75,00 %) y DeepSWE (58,93 %), por lo que es adecuado para pipelines de resolución automática de issues y tareas de terminal en entornos de CI/CD.
- **Análisis de repositorios completos**: el contexto de 1M tokens permite cargar codebases enteras o grandes volúmenes de documentación en una sola pasada para revisión, refactorización o búsqueda semántica.
- **Atención al cliente multi-turno con historial extenso**: el contexto nativo de 1M tokens evita truncar conversaciones largas y el soporte multimodal imagen-texto permite atender solicitudes con capturas o documentos escaneados.
- **Automatización de procesos con tool calling**: la evaluación en Tool/JSON (KL 0,03497 frente a 0,04405 en NVFP4 uniforme) indica fidelidad alta en salidas estructuradas, útil para agentes que invocan APIs y generan JSON.
- **Generación de código en producción**: la fidelidad de coding (KL 0,04285) y la compatibilidad con vLLM permiten desplegarlo como backend de asistencia de código en herramientas internas.
- **Despliegue en una sola GPU Blackwell**: al ocupar 51,81 GB, cabe en una RTX PRO 6000 96 GB o una B200/B300, lo que facilita servir el modelo en una única máquina para equipos pequeños.
- **Razonamiento multilingüe**: los resultados en el dominio tailandés (−31,0 % de KL frente a NVFP4 uniforme) sugieren mejor conservación de idiomas de bajos recursos, adecuado para aplicaciones multilingües sin pérdida evidente de UTF-8.

## Benchmarks y rendimiento

### Local AI Intelligence Index v0.1 (OpenEvals, pre-evaluación del autor)

| Modelo | Motor | Formato | Tamaño | DeepSWE (113 tareas) | Terminal-Bench 2.1 (88 tareas) | Index v0.1 |
|---|---|---|---:|---:|---:|---:|
| GargantuaLabs/Qwen4-35B-A3B-GQX-PTQ | vLLM | ModelOpt NVFP4 + FP8 | 51,81 GB | 58,93 % (66/112)* | 75,00 % (66/88) | 66,96 |
| nvidia/Qwen4-35B-NVFP4 | vLLM | ModelOpt NVFP4 | 46,92 GB | 57,6 % | 72,7 % | 65,15 |
| Qwen4 ThinkingCap NVFP4 | vLLM | ModelOpt NVFP4 | ~47 GB | 53,2 % | 73,9 % | 63,55 |
| Qwen4 FP8 (API oficial) | API | FP8 | — | 53,8 % | 68,2 % | 61,00 |

*Se excluye un `VerifierTimeoutError` según la regla `unscored: drop`; el suelo estricto con las 201 tareas es 58,41 % en DeepSWE e Index 66,70. IC 95 % Wilson de DeepSWE: [49,7 %, 67,6 %]; de Terminal-Bench 2.1: [65,0 %, 82,9 %].*

### Fidelidad de logits frente a referencia BF16 (7.725 tokens puntuados)

| Modelo | KL global (↓) | Coding | Tool/JSON | Reasoning | Long Context | Thai | Multilingüe | Top-1 Agree (↑) | UTF-8 U+FFFD |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| GargantuaLabs/Qwen4-35B-A3B-GQX-PTQ | **0,08265** (−20,5 %) | 0,04285 | 0,03497 | 0,02680 | 0,06765 | 0,11607 | 0,12805 | 87,81 % | 0 |
| nvidia/Qwen4-35B-NVFP4 | 0,10397 | 0,06266 | 0,04405 | 0,04583 | 0,08485 | 0,16830 | 0,13082 | 86,17 % | 0 |

Los resultados son autoinformados por Gargantua Labs (Repeat 1, 201 tareas) antes de verificación oficial de OpenEvals; las puntuaciones de los competidores provienen del leaderboard de OpenEvals (`index.json`, 2026-12-25). El harness es Pi 1.10.0, con contexto de 262.144 tokens y `timeout_multiplier=2.5`.

## Requisitos de hardware

- VRAM estimada en inferencia: ~52 GB para pesos en formato ModelOpt NVFP4 + FP8, más KV cache adicional para el contexto utilizado.
- GPU recomendadas: NVIDIA Blackwell SM100, como RTX PRO 6000 96 GB, B200 o B300; el autor indica que cabe en una única GPU de 96 GB con margen de KV cache para 1M de contexto.
- No cabe en GPUs de consumo con menos de 48 GB de VRAM; no se documenta compatibilidad con cuantizaciones GGUF ni con hardware no Blackwell.
- Motor de despliegue: vLLM upstream con imagen `vllm/vllm-openai:qwen4`, sin flags especiales de cuantización ni kernels personalizados.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Cuantización | Resultado Index v0.1 | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| GargantuaLabs/Qwen4-35B-A3B-GQX-PTQ | 35B MoE (~3B activos) | 1.048.576 | NVFP4 + FP8 mixto | 66,96 (pre-evaluación) | Apache-2.0 | safetensors ModelOpt, vLLM |
| nvidia/Qwen4-35B-NVFP4 | 35B MoE (~3B activos) | no disponible en la información | NVFP4 uniforme | 65,15 | no disponible en la información | ModelOpt NVFP4, vLLM |
| Qwen4 ThinkingCap NVFP4 | 35B MoE (~3B activos) | no disponible en la información | NVFP4 uniforme | 63,55 | no disponible en la información | ModelOpt NVFP4, vLLM |
| Qwen4 FP8 (API oficial) | 35B MoE (~3B activos) | no disponible en la información | FP8 | 61,00 | no disponible en la información | API |

La ventaja diferencial de GQX-PTQ es combinar mayor fidelidad (KL global −20,5 % frente a NVFP4 uniforme) y mayor índice agéntico con un tamaño de 51,81 GB que sigue cabiendo en una GPU de 96 GB, manteniendo el formato estándar ModelOpt para uso sin modificaciones en vLLM.

## Limitaciones y advertencias

- Los resultados de benchmarks son pre-evaluaciones autoinformadas por el autor; pueden cambiar tras la verificación oficial de OpenEvals.
- El checkpoint está diseñado para NVIDIA Blackwell (SM100) con vLLM; no hay información sobre compatibilidad con otros backends (llama.cpp, Ollama, TGI) ni con cuantizaciones GGUF.
- No se especifican los idiomas soportados oficialmente ni el número de tokens de entrenamiento del modelo base.
- No se documentan sesgos conocidos ni tasas de alucinación; al tratarse de una cuantización, la degradación es inherente aunque reducida frente a NVFP4 uniforme.
- El tamaño de 51,81 GB implica necesariamente una GPU de clase datacenter (96 GB) para el contexto máximo; en contextos reducidos todavía se requiere aproximadamente 52 GB de VRAM para pesos.
- La release es solo PTQ; no incluye los pipelines QAT/QAD ni el motor de inferencia de bajos bits de Gargantua.
- Licencia Apache-2.0: permite uso comercial, pero conviene verificar las condiciones del modelo base Qwen/Qwen4-35B-A3B y de las dependencias de ModelOpt/NVIDIA.

## Enlaces

- Hugging Face: https://huggingface.co/GargantuaLabs/Qwen4-35B-A3B-GQX
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Perfil del autor: https://huggingface.co/GargantuaLabs
- vLLM: https://github.com/vllm-project/vllm
- NVIDIA Model Optimizer (ModelOpt): https://github.com/NVIDIA/Model-Optimizer
- Leaderboard de referencia: https://huggingface.co/spaces/OpenEvals/local-llm-leaderboard
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
