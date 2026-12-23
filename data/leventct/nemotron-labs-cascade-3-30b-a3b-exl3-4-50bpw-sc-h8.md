# leventct/Nemotron-Labs-Cascade-3-30B-A3B-EXL3-4.50bpw-SC-H8

## Resumen

Nemotron-Labs-Cascade-3-30B-A3B-EXL3-4.50bpw-SC-H8 es una cuantización de precisión mixta en formato EXL3 (ExLlamaV3) del modelo nvidia/Nemotron-Labs-Cascade-3-30B-A3B, publicada por el usuario leventct. El modelo base es un transformer híbrido MoE con capas Mamba-2 (arquitectura nemotron_h) de NVIDIA, con 30.000 millones de parámetros totales y aproximadamente 3.000 millones activos por token, orientado a razonamiento, coding agéntico y uso de herramientas.

La cuantización emplea 4,50 bits por peso (4,515 bpw en el tronco, 8,01 bpw en el lm_head, embeddings en BF16) con calibración sensible (sensitivity-calibrated) mediante trazas autogeneradas por el modelo BF16 y escalado LDLQ. El objetivo declarado es encajar el contexto completo de 1.048.576 tokens (1M) con caché KV en Q8 y concurrencia de 1 a 4 peticiones dentro de una única GPU de 24 GB (por ejemplo, RTX 4090), con un uso de VRAM medido de 20,85 GiB al arranque y picos de 21,07-21,36 GiB.

Es relevante porque demuestra que es posible mantener contexto de 1M tokens con pérdida de calidad mínima (KL media de 0,01189 y 96,58 % de acuerdo top-1 frente a BF16) en hardware de consumo, algo inédito para modelos de esta familia. Incluye además un drafter especulativo DFlash2 complementario que reporta una aceleración media de 1,57×.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer híbrido MoE con capas Mamba-2 (nemotron_h) |
| Parámetros totales | 30B (9.528.518.720 parámetros de pesos en metadatos del Hub para el checkpoint cuantizado) |
| Parámetros activos | ~3B (A3B, según nomenclatura del modelo base) |
| Longitud de contexto | 1.048.576 tokens (1M) |
| Tipos de cuantización | EXL3 4,50 bpw (4,515 bpw tronco, 8,01 bpw lm_head, embeddings BF16) |
| Idiomas soportados | no disponible |
| Licencia | openmdw-1.1 (etiquetada como "other" en el Hub) |
| Formato de pesos | safetensors (ExLlamaV3, custom_code) |

## Arquitectura y entrenamiento

El modelo base es un transformer híbrido que combina capas de atención con capas Mamba-2 (state space model) y un bloque MoE con 30B parámetros totales y ~3B activos por token. La etiqueta nemotron_h identifica esta familia de NVIDIA. La cuantización EXL3 transforma 6.005 de 6.005 tensores del tronco a formato .mul1 sin ningún fallback a BF16, manteniendo los embeddings en BF16 y el lm_head a 8,01 bpw para preservar la fidelidad de la distribución de salida.

El proceso de calibración se basa en una traza autogenerada por el propio modelo BF16 (sc_trace.py) de 217 × 2.048 filas empaquetadas (553.483 tokens, con thinking habilitado y -rs32), seguida de escalado LDLQ con sensibilidad por capa/dominio. La evaluación se realizó sobre un panel retenido de 110 filas y 11 dominios (136.352 tokens totales, 100.554 evaluados) sin solapamiento con las prompts de calibración, midiendo divergencia KL de vocabulario completo (131.072), acuerdo top-1 y deriva de perplejidad frente a logits BF16 de referencia. No se detalla la composición del dataset de entrenamiento original del modelo base.

## Capacidades

- Generación de texto conversacional y razonamiento (etiquetas think, con modo thinking habilitable).
- Coding agéntico: edición de código, agentes multi-paso y generación en pipelines (dominios code, code_edit, code_agentic evaluados).
- Tool calling y function calling, incluido paralelo (tools_parallel) y multi-paso (tools_multistep), y modo sin llamadas (tools_nocall).
- Razonamiento matemático (dominio math evaluado con 98,98 % de acuerdo top-1 frente a BF16).
- Capacidad multilingüe: no disponible en la información proporcionada.
- Contexto largo real de hasta 1M tokens con recuperación verificada (Needle-in-a-Haystack 25/25).
- Decodificación especulativa mediante drafter DFlash2 complementario (hasta 480,6 tok/s en matemáticas sobre RTX 4090).

## Casos de uso

- Atención al cliente automatizada con conversaciones multi-turno largas: la ventana de 1M tokens permite mantener historiales extensos y documentación de producto en contexto sin truncar, con la caché KV Q8 cabiendo en 24 GB.
- Asistentes de coding en IDE: el modelo soporta tool calling y edición de código (dominio code_edit con 97,61 % de acuerdo top-1), integrándose en flujos de autocompletado y refactorización.
- Agentes autónomos multi-paso: los dominios tools_multistep y code_agentic evaluados muestran que el modelo mantiene coherencia en cadenas de llamadas a herramientas, adecuado para orquestación de tareas.
- Análisis de repositorios completos: con 1M tokens de contexto puede cargar un repositorio mediano y responder preguntas sobre él sin RAG adicional.
- Generación de código en producción: la baja deriva de perplejidad (+0,82 % en código y herramientas) lo hace viable para pipelines de CI/CD donde la fidelidad respecto al modelo BF16 es crítica.
- Resolución de problemas matemáticos con razonamiento extendido: el modo thinking y la decodificación especulativa (480,6 tok/s en math) permiten iterar rápido en entornos de evaluación.
- Despliegue en estación de trabajo con GPU de 24 GB: perfil medido de 20,85 GiB al arranque deja margen para el drafter DFlash2 (0,58 GiB) y concurrencia de 1 a 4 peticiones.

## Benchmarks y rendimiento

Evaluación de fidelidad de la cuantización frente a BF16 (panel retenido de 110 filas, 11 dominios):

| Métrica | Code & Tools (7 dominios) | WikiText-2 (test) | Overall (11 dominios) |
|---|---|---|---|
| KL media vocabulario completo (stride=4) | 0,00851 | 0,02187 | 0,01189 |
| KL mediana | 0,00006 | 0,00953 | 0,00076 |
| Acuerdo top-1 (100.554 tokens, stride=1) | 97,66 % | 93,46 % | 96,58 % |
| Deriva de perplejidad (ΔPPL) | +0,82 % | +0,17 % | +0,69 % |
| Needle-in-a-Haystack (32K→1M, KV Q8) | — | — | 25/25 (100 %) |

Desglose por dominio (selección):

| Dominio | KL media | Top-1 | ΔPPL |
|---|---|---|---|
| tools | 0,00150 | 99,00 % | +0,15 % |
| tools_parallel | 0,00250 | 98,85 % | +0,30 % |
| tools_multistep | 0,00326 | 97,85 % | +0,44 % |
| code | 0,00779 | 98,05 % | +0,61 % |
| code_edit | 0,00945 | 97,61 % | +0,85 % |
| code_agentic | 0,00957 | 97,05 % | +1,18 % |
| math | 0,00373 | 98,98 % | +0,34 % |
| chat | 0,01752 | 95,95 % | +1,40 % |
| chat_multi | 0,01086 | 95,66 % | +0,81 % |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible; los datos anteriores miden fidelidad de cuantización, no capacidad absoluta del modelo.

## Requisitos de hardware

- VRAM estimada: 17,9 GiB de pesos; 20,85 GiB asignados al arranque con caché KV Q8 de 1M tokens (3,19 GiB) y 1-4 slots Mamba-2 en FP32 (0,18 GiB); pico medido de 21,07-21,36 GiB.
- GPU recomendadas: RTX 4090 (24 GB) como objetivo principal; GPUs NVIDIA sm_80+ y ROCm compatibles con ExLlamaV3.
- Cabe en GPU de consumo: sí, en RTX 4090 y cualquier GPU con 24 GB o más.
- Opciones de despliegue: ExLlamaV3 (1.7.5) y TabbyAPI; el formato EXL3 no es compatible con llama.cpp, Ollama ni vLLM.
- Latencia y throughput: 225 tok/s de media y 353,5 tok/s con el drafter DFlash2 (hasta 480,6 tok/s en matemáticas) sobre RTX 4090; el drafter aporta una aceleración media de 1,57×.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Nemotron-Labs-Cascade-3-30B-A3B-EXL3-4.50bpw-SC-H8 (este) | 30B totales / ~3B activos | 1M | EXL3 4,50 bpw | openmdw-1.1 | Hugging Face (184 descargas, 2 likes) |
| nvidia/Nemotron-Labs-Cascade-3-30B-A3B (base BF16) | 30B totales / ~3B activos | 1M | safetensors BF16 | openmdw-1.1 | Hugging Face (oficial NVIDIA) |
| Nemotron-Labs-Cascade-3-30B-A3B-DFlash2-EXL3-8.0bpw (drafter) | no disponible | no disponible | EXL3 8,0 bpw | no disponible | Hugging Face (0,58 GiB VRAM) |

No se dispone de datos de otros modelos comparables de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- La cuantización introduce una deriva de perplejidad de +0,69 % global y hasta +1,40 % en el dominio chat; en tareas sensibles a la fidelidad exacta conviene validar frente al modelo BF16.
- El acuerdo top-1 baja al 93,46 % en WikiText-2, el dominio con peor fidelidad del panel evaluado.
- La licencia openmdw-1.1 (etiquetada como "other" en el Hub) debe revisarse antes de uso comercial; no se detallan restricciones específicas en la información disponible.
- No se especifican los idiomas soportados; no hay garantía documentada de rendimiento multilingüe.
- El formato EXL3 requiere ExLlamaV3 y GPUs NVIDIA sm_80+ o ROCm compatibles; no es portable a llama.cpp, Ollama ni vLLM.
- El perfil de 24 GB exige caché KV en Q8 y estados Mamba-2 en FP32; configuraciones distintas pueden exceder la VRAM.
- Riesgo de alucinación inherente al modelo base; no se han publicado evaluaciones de seguridad o sesgos en la información disponible.
- Los benchmarks publicados miden fidelidad de cuantización, no capacidades absolutas (MMLU, HumanEval, GSM8K no disponibles).

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/leventct/Nemotron-Labs-Cascade-3-30B-A3B-EXL3-4.50bpw-SC-H8
- Modelo base: https://huggingface.co/nvidia/Nemotron-Labs-Cascade-3-30B-A3B
- Drafter especulativo DFlash2 EXL3 8.0bpw: https://huggingface.co/leventct/Nemotron-Labs-Cascade-3-30B-A3B-DFlash2-EXL3-8.0bpw
- Drafter DFlash2 BF16: https://huggingface.co/leventct/Nemotron-Labs-Cascade-3-30B-A3B-DFlash2
- Repositorio ExLlamaV3: https://github.com/turboderp-org/exllamav3
- Licencia openmdw-1.1: https://openmdw.ai/license/1-1/
