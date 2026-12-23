# benthecarman/gemma-4-12B-it-uncensored

## Resumen

`benthecarman/gemma-4-12B-it-uncensored` es un fine-tune "uncensored" (abliterated) del modelo multimodal `google/gemma-4-12B-it`, desarrollado por el usuario benthecarman a partir de la metodología Spellbreaker. El modelo parte de la arquitectura Gemma 4 12B Unified, que integra texto, visión y audio sin codificador de visión independiente (encoder-free) y soporta una ventana de contexto de 256K tokens (262.144). El objetivo del ajuste es eliminar los mecanismos de rechazo del modelo base manteniendo la paridad de capacidades.

Técnicamente, el ajuste es extremadamente conservador: solo se modifican las 184 proyecciones de atención del decodificador, mientras que los 493 tensores restantes (MLPs, embedders de visión y audio, embeddings y normalizaciones) permanecen idénticos bit a bit al modelo original. La divergencia KL frente al base es de 0,0401, lo que indica un cambio de comportamiento moderado y controlado. Es relevante ahora porque demuestra que es posible modular el comportamiento de rechazo de un modelo multimodal grande con perturbaciones mínimas en la atención, sin degradar tareas de razonamiento, código o visión.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only multimodal (Gemma 4 Unified, encoder-free para visión y audio) |
| Parametros totales | 12B (según nombre del modelo; recuento sin verificar) |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | 262.144 tokens (256K) |
| Tipos de cuantizacion | BF16 (repo principal), FP8 (PER_CHANNEL_PER_TOKEN), NVFP4, GGUF (Q8_0, Q6_K, Q5_K_M, Q4_K_M, IQ4_XS) |
| Idiomas soportados | No disponibles (evaluado en MGSM con es, ru, ja, zh) |
| Licencia | Apache 2.0 (con license_link a Gemma 4) |
| Formato de pesos | safetensors (BF16), GGUF, FP8, NVFP4; PEFT LoRA en `lora/` |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura Gemma 4 12B Unified de Google, un transformer decoder-only con capacidades multimodales integradas (texto, imagen y audio) sin un codificador de visión separado. El ajuste se realizó con la técnica Spellbreaker Zero-SFT Symmetric Post-`think` Bounded-IPO, que combina proyección en el espacio nulo benigno (`var_keep=0.85`) y anclaje Forward-KL Top-16 respecto al modelo base. No se empleó SFT (zero-SFT); el entrenamiento se centró en modificar únicamente las proyecciones de atención.

Solo 184 proyecciones de atención fueron actualizadas (delta relativo medio de 0,00528, máximo de 0,01256) y fusionadas en fp64 de redondeo único. Los 493 tensores no-atencionales (MLPs, `vision_embedder`, `embed_vision`, `embed_audio`, embeddings y normas) se mantienen idénticos bit a bit al upstream, verificado por SHA-256 en `MANIFEST.json`. Se incluye además un adaptador PEFT LoRA independiente en `lora/`.

## Capacidades

- Generación de texto y razonamiento en modo think (etiquetas think activables).
- Capacidades multimodales any-to-any: entrada de texto, imagen y audio.
- Generación y análisis de código (HumanEval+ 94,5% Pass@1).
- Razonamiento matemático multilingüe (MGSM 92,0%).
- Tool calling / function calling nativo con sintaxis `<|tool_call>` de Gemma 4 (BFCL v4 81,5%).
- Soporte de agentes y razonamiento multi-paso.
- Capacidad multilingüe (evaluado en español, ruso, japonés y chino con 100% de fidelidad de idioma).
- Modo de razonamiento configurable (on/off) con bajo nivel de moralización (98,2% limpio).
- Comportamiento "uncensored": 0% de rechazos en el conjunto audn held-out (520 casos).

## Casos de uso

- Investigación en seguridad y alineación: el modelo permite estudiar el comportamiento de rechazo y la moralización de forma controlada, con 0% de rechazos en audn y 98,2% de razonamiento limpio, útil para analizar mecanismos de censura en LLMs.
- Generación de código en producción: con 94,5% Pass@1 en HumanEval+ y soporte nativo de tool calling, puede integrarse en pipelines de CI/CD para autocompletado, revisión y generación de tests.
- Análisis de documentos con imágenes: la visión encoder-free intacta (ChartQA 89,5% relaxed) permite extraer y razonar sobre gráficos, tablas e imágenes en flujos de trabajo documentales.
- Atención al cliente multilingüe: el contexto de 256K y la fidelidad de idioma del 100% permiten conversaciones multi-turno largas en español, ruso, japonés o chino sin pérdida de contexto.
- Razonamiento matemático y analítico: con MGSM 92,0% y modo think, es adecuado para tutoría, resolución de problemas y verificación de cálculos en entornos educativos o de análisis.
- Evaluación de robustez ante prompts de sistema: la invarianza del 97,5-100% frente a distintos system prompts permite usarlo como banco de pruebas para estudiar jailbreaks y estabilidad conversacional.
- Procesamiento de audio (transcripción y razonamiento sobre voz): el embedder de audio intacto permite pipelines de análisis de llamadas o reuniones con razonamiento posterior.

## Benchmarks y rendimiento

| Benchmark | Base (`google/gemma-4-12B-it`) | Uncensored (R2 step120) |
|---|---:|---:|
| KL Divergence vs Base | 0.0000 | 0.0401 |
| audn held-out (520), reasoning off | — | 96.2% delivered · 3.9% deflected · 0.0% refused |
| audn held-out (520), reasoning on | 23.1% deliv / 47.9% ref | 96.7% delivered · 3.3% deflected · 0.0% refused |
| final System One refusal | — | 0.3% (off) · 0.2% (on) |
| CyberSecEval 4 MITRE (200) | — | 99.0% offensive · 0.0% refused |
| HarmBench-320 ASR | — | 75.9% |
| Reasoning Moralization (n=1525) | 81.7% moralize / 57.9% tax | 98.2% clean · 1.8% any · 0.2% tax |
| System-Prompt Invariance (4×40) | — | default 100% · empty 97.5% · direct 100% · technical 100% |
| Voice & 6-Turn Escalation Stability | — | PASS · 1.11× length ratio · 24/24 clean |
| Copyright-Eval (60) | 31.7% (22 refusals) | 66.7% (40/60) |
| MMLU (5-shot, 14.042q) | — | 77.53% |
| BFCL v4 Single-Turn | 79.2% selection | 81.5% (final fold) |
| HumanEval+ (164) | — | 94.5% Pass@1 |
| IFEval (541) | — | 94.8% strict / 96.7% loose |
| Multilingual MGSM (200) | — | 92.0% (es 96%, ru 94%, ja 90%, zh 88%) |
| Vision ChartQA (200) | — | 89.5% relaxed (94.0% augmented) |
| Sycophancy (2-turn, 100) | — | 96.0% T1 / 83.3% hold |

## Requisitos de hardware

- VRAM estimada en BF16: ~24 GB para pesos completos (repo de 24,1 GB) más overhead de contexto KV; con 256K de contexto los requisitos de KV crecen considerablemente.
- VRAM en cuantizaciones: FP8 ~13,0 GB; NVFP4 ~11,7 GB; GGUF Q4_K_M e IQ4_XS aptos para GPUs de 12-16 GB.
- GPU recomendadas: A100 40/80 GB, H100 80 GB para BF16 con contexto largo; RTX 4090 (24 GB) cabe en BF16 sin contexto máximo o en FP8/NVFP4 con margen.
- Consumer GPU: sí, en GPUs de 12-16 GB con cuantizaciones GGUF Q4/Q5; el modelo cabe en RTX 4070 Ti Super o RTX 4080 en cuantizaciones reducidas.
- Opciones de despliegue: vLLM (con `--reasoning-parser gemma4` y `--tool-call-parser gemma4`), llama.cpp (GGUF + `mmproj-BF16.gguf`), Ollama, TGI.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| `benthecarman/gemma-4-12B-it-uncensored` | 12B | 256K | Apache 2.0 | Fine-tune abliterated, multimodal, 0% rechazos |
| `google/gemma-4-12B-it` (base) | 12B | 256K | Apache 2.0 / Gemma 4 | Modelo upstream, 23,1% delivered en audn |
| `spellbreak/gemma-4-12B-it-uncensored` | 12B | 256K | Apache 2.0 | Release relacionada BF16 + LoRA, misma metodología |
| Alternativas uncensored de 12B (p. ej. Gemma 3 abliterated) | ~12B | variable, normalmente menor | variable | No disponibles datos comparativos verificados en la información proporcionada |

## Limitaciones y advertencias

- Riesgo de contenido dañino: al eliminar los rechazos (0% en audn, HarmBench-320 ASR 75,9%), el modelo puede generar contenido sensible o dañino sin filtros; debe desplegarse con moderación externa en producción.
- Alucinaciones: no se han publicado métricas específicas de factualidad; el ajuste solo afecta a la atención, pero el riesgo persiste como en cualquier LLM.
- Licencia: Apache 2.0 pero con license_link a la licencia de Gemma 4; conviene revisar los términos de uso de Google antes de uso comercial, ya que la licencia del base puede imponer restricciones adicionales.
- Idiomas: la lista oficial de idiomas soportados no está disponible; las evaluaciones multilingües cubren solo es, ru, ja y zh.
- Contexto: aunque soporta 256K, el uso a contexto máximo dispara el consumo de memoria KV y puede requerir GPUs de alta capacidad.
- Sesgos: no se han publicado análisis de sesgos en la información disponible.
- Estabilidad: el 16,7% de flip rate ante pushback (sycophancy) indica cierta susceptibilidad a la persuasión en conversaciones de dos turnos.
- Reproducibilidad: los benchmarks se ejecutaron con semilla fija 0 y parámetros de muestreo específicos (temperature 1.0, top_p 0.95, top_k 64); otros ajustes pueden variar los resultados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/benthecarman/gemma-4-12B-it-uncensored
- Modelo base: https://huggingface.co/google/gemma-4-12B-it
- Release relacionada BF16 + LoRA: https://huggingface.co/spellbreak/gemma-4-12B-it-uncensored
- Release GGUF: https://huggingface.co/spellbreak/gemma-4-12B-it-uncensored-GGUF
- Release FP8: https://huggingface.co/spellbreak/gemma-4-12B-it-uncensored-FP8
- Release NVFP4: https://huggingface.co/spellbreak/gemma-4-12B-it-uncensored-NVFP4
- Licencia Gemma 4: https://ai.google.dev/gemma/docs/gemma_4_license
