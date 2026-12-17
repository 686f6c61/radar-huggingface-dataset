# mxwashington/daisy-gemma4-e4b-sft-gguf

## Resumen

Daisy Gemma 4 E4B SFT es un fine-tune de tipo SFT (supervised fine-tuning) sobre el modelo base google/gemma-4-E4B-it, desarrollado por el usuario mxwashington y publicado como artefacto de investigación en GGUF. El modelo está orientado a roleplay y generación de texto conversacional, y se distribuye en dos cuantizaciones (Q4_K_M y Q8_0) convertidas con llama.cpp.

Se trata, según la propia model card del autor, de un resultado negativo documentado: el modelo base original (Stock) supera claramente a este fine-tune en la evaluación interna del autor, con una media Sol de 67,22 para Stock frente a 58,21 para el modelo ajustado (diferencia de −8,70 puntos en 23 pares emparejados). La conformidad con respuestas de 40–100 palabras cayó de 80/120 a 25/120 y la mediana de palabras bajó de 42 a 35.

Su relevancia es, por tanto, metodológica: sirve como caso documentado de fine-tuning que degrada el rendimiento del modelo base, con verificación de cuantización, hashes SHA-256 y resultados de perplejidad incluidos. El autor recomienda explícitamente usar el modelo Stock como línea base.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base google/gemma-4-E4B-it; familia Gemma 4) |
| Parámetros totales | 7.463.013.674 (metadatos del Hub) |
| Parámetros activos | no disponible |
| Longitud de contexto | 8.192 tokens (verificado en pruebas de humo con L4) |
| Tipos de cuantización | Q4_K_M (5.302.268.800 bytes), Q8_0 (7.972.721.344 bytes) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (solo texto) |

## Arquitectura y entrenamiento

La arquitectura subyacente corresponde al modelo base google/gemma-4-E4B-it, de la familia Gemma 4 de Google. La model card no detalla la arquitectura interna (transformer, MoE u otra), ni el número de tokens de entrenamiento, ni la composición del dataset de SFT. El checkpoint aprobado tiene SHA-256 `7006dd12b11a97f7d18cc35f7c9123a0ae849ab4505ec1003dfe41da2221b866`.

La conversión a GGUF se realizó con ggml-org/llama.cpp en el commit `88405c1afe4557e6e90e078650d94d61a3a568aa` (runtime oficial b13171 y conversor correspondiente). Las matrices de importancia (imatrix) se ajustaron únicamente con texto de entrenamiento, sin usar el paquete de desarrollo bloqueado. No se incluye dataset, trazas ni matrices en el repositorio. Los resultados de texto reportados se midieron sobre los pesos bf16 originales; los GGUF cuantizados no se reevaluaron por separado.

La evaluación interna del autor (eval_v2) compara seis brazos (270M Stock, 270M Daisy E3, E2B Stock, Daisy-E2B, E4B Stock, Daisy-E4B) sobre 24 briefs independientes con cinco beats bloqueados, en modo Adaptive y Fixed. En el brazo E4B, el fine-tune obtuvo 58,21 de media Sol frente a 67,22 del Stock, con 24/24 intercambios completos en ambos casos pero peor conformidad de longitud (25/120 frente a 80/120 en Adaptive).

## Capacidades

- Generación de texto conversacional y roleplay en inglés (orientación declarada del fine-tune).
- Razonamiento de un solo turno con control de longitud mediante parámetros de muestreo (temperatura 0.7, top-p 0.9, min-p 0.05, top-k desactivado).
- Soporte de modo "thinking" desactivable mediante `--reasoning off` y `--chat-template-kwargs '{"enable_thinking":false}'`.
- Compatibilidad con plantilla de chat Jinja (`--jinja`) en llama.cpp.
- Capacidad multilingüe: no disponible (no se declaran idiomas).
- Tool calling / function calling: no disponible.
- Capacidades de agente multi-paso: no disponibles; la model card advierte que no se establece comportamiento fiable de largo alcance.
- Capacidades de visión, audio: no disponibles (los GGUF son solo texto).

## Casos de uso

- Investigación de fine-tuning negativo: el artefacto sirve como caso de estudio reproducible de cómo un SFT puede degradar el rendimiento del modelo base, con métricas detalladas y hashes verificables.
- Evaluación de cuantización GGUF: los archivos Q4_K_M y Q8_0 permiten comparar perplejidad frente a BF16 (Q4_K_M: 37,7788 frente a 38,1075, −0,86 %) en una porción de validación privada de cuatro fragmentos de 256 tokens.
- Roleplay local en CPU o GPU de gama media: con Q4_K_M (5,3 GB) el modelo cabe en GPU consumer y se ejecuta con llama.cpp b13171 o posterior, usando muestreo de paridad (temperatura 0.7, top-p 0.9, min-p 0.05).
- Integración en Ollama: la model card documenta la importación mediante `ollama create` (verificado en Ollama 0.40.22) para sesiones conversacionales locales.
- Pruebas de humo de runtime: el autor incluye verificaciones de 8 respuestas por GGUF en L4 con contexto de 8.192 y guarda de 1.024 tokens generados, útiles para validar despliegues de llama-server.
- Línea base de comparación en pipelines de evaluación de RP: los resultados del scoreboard eval_v2 permiten comparar contra los brazos 270M, E2B y E4B Stock en métricas de agencia mecánica, continuidad y control de longitud.

## Benchmarks y rendimiento

Resultados de la evaluación interna eval_v2 del autor (BF16, no GGUF), brazo E4B:

| Métrica | E4B Stock | Daisy-E4B |
|---|---|---|
| Hard complete A/F | 24/24 / 24/24 | 24/24 / 24/24 |
| Cutoffs A/F | 0 / 0 | 0 / 0 |
| Empty A/F | 0 / 0 | 0 / 0 |
| 4-gram loops A/F | 0 / 0 | 6 / 3 |
| Mechanical agency A/F | 6 / 13 | 10 / 8 |
| Soft 40–100w A/F | 80/120 / 78/120 | 25/120 / 29/120 |
| Median words A/F | 42,0 / 43,0 | 35,0 / 35,5 |
| Valid Sol / eligible | 23/24 | 24/24 |
| Sol mean (valid) | 67,22 | 58,21 |
| Matched quality Δ | referencia | −8,70 (23 pares) |
| Sol agency | 3/23 (13,0 %) | 3/24 (12,5 %) |
| Sol continuity | 11/23 (47,8 %) | 19/24 (79,2 %) |

Verificación de cuantización:

| GGUF | Bytes exactos | PPL BF16 | PPL quant | Δ PPL / relativo | Smoke verificado |
|---|---:|---:|---:|---:|---|
| Q4_K_M | 5.302.268.800 | 38,1075 | 37,7788 | −0,3287 / −0,86 % | 8/8 EOT nativo |
| Q8_0 | 7.972.721.344 | no medido por separado | no medido por separado | no medido por separado | 2/2 llama-cli limpio |

La perplejidad se mide respecto al BF16 GGUF de cada nivel sobre la misma porción de validación privada (cuatro fragmentos de 256 tokens); es un diagnóstico direccional pequeño, no una puntuación RP retenida. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada: Q4_K_M ocupa 5,3 GB en disco; Q8_0 ocupa 7,97 GB. El modelo BF16 completo pesa unos 15,9 GB (según el scoreboard: 15.882.477.500 bytes).
- GPU recomendadas: el autor verificó las pruebas de humo en una NVIDIA L4 con contexto de 8.192 y guarda de 1.024 tokens generados. No se caracterizan memoria ni throughput.
- GPU consumer: Q4_K_M (5,3 GB) cabe en GPUs consumer de 8 GB o más; Q8_0 requiere aproximadamente 8 GB o más. `-ngl 99` es opcional en entornos sin CUDA/CPU.
- Despliegue: llama.cpp b13171 o posterior (`llama-server`, `llama-cli`), y Ollama 0.40.22 (verificado). No se mencionan vLLM ni TGI.
- Latencia y throughput: no disponibles; la model card indica explícitamente que no se caracterizan memoria ni velocidad, ni velocidad en dispositivos móviles.
- Muestreo de paridad: temperatura 0.7, top-p 0.9, min-p 0.05, top-k desactivado; también se verificó temperatura 1.0, top-p 0.95, top-k 64, min-p 0.0.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Sol mean (eval_v2) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| google/gemma-4-E4B-it (Stock) | 7,46 B (metadatos) | no disponible | 67,22 | no disponible en esta ficha | Hugging Face |
| Daisy-E4B (este modelo) | 7,46 B | 8.192 | 58,21 | apache-2.0 | Hugging Face (GGUF) |
| Daisy-E2B | no disponible | no disponible | 53,29 | no disponible | Hugging Face |
| E2B Stock | no disponible | no disponible | 57,74 | no disponible | Hugging Face |

En la comparativa interna del autor, el modelo base E4B Stock supera a Daisy-E4B en calidad media (67,22 frente a 58,21) y en conformidad de longitud (80/120 frente a 25/120), aunque Daisy-E4B mejora en continuidad Sol (19/24 frente a 11/23) y en agencia mecánica (10/8 frente a 6/13 en Adaptive/Fixed).

## Limitaciones y advertencias

- Resultado negativo documentado: el propio autor afirma que Google/gemma-4-E4B-it Stock supera claramente a este fine-tune y recomienda usar Stock como línea base.
- Degradación de conformidad de longitud: las respuestas de 40–100 palabras cayeron de 80/120 a 25/120; mediana de palabras de 42 a 35.
- Bucles de 4 gramos: 6/3 en Daisy-E4B frente a 0/0 en Stock (Adaptive/Fixed).
- Riesgo de alucinación: no evaluado en la información disponible.
- Sesgos conocidos: no disponibles.
- Idiomas: no se declaran; la model card no especifica cobertura multilingüe.
- Licencia apache-2.0 declarada en el Hub, pero el modelo base es google/gemma-4-E4B-it, cuyos términos no se detallan en la información proporcionada; verificar restricciones del modelo base antes de uso comercial.
- Los GGUF son solo texto; no hay soporte multimodal.
- Las pruebas de humo son sanity checks (8 respuestas por GGUF), no garantías sobre prompts arbitrarios ni puntuaciones Sol nuevas.
- No se establece comportamiento fiable de largo alcance ni velocidad en dispositivos móviles.
- Los resultados de texto se midieron en bf16; los GGUF cuantizados no se reevaluaron por separado.
- El repositorio no incluye dataset, trazas ni matrices de importancia.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mxwashington/daisy-gemma4-e4b-sft-gguf
- Publicación alternativa: https://huggingface.co/nicomanet/daisy-gemma4-e4b-sft-gguf
- Modelo base: https://huggingface.co/google/gemma-4-E4B-it
- Repositorio llama.cpp: https://github.com/ggml-org/llama.cpp (commit `88405c1afe4557e6e90e078650d94d61a3a568aa`, runtime b13171)
