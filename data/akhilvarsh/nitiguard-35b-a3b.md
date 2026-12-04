# akhilvarsh/NitiGuard-35B-A3B

## Resumen

NitiGuard-35B-A3B es un modelo de salvaguarda (safeguard) especializado en moderación de contenido, cumplimiento normativo y detección de fraude financiero, desarrollado por el usuario akhilvarsh. Se construye como un adaptador LoRA sobre el modelo base Qwen/Qwen3.6-35B-A3B, una arquitectura de mezcla de expertos (MoE) dispersa con 35B parámetros totales y 3B activos por token. El ajuste combina SFT y una fase de DPO de 90 pasos con doble adaptador ("Dual-Adapter Failure-Harvested DPO"), entrenada sobre NVIDIA L40S en formato FP8.

El modelo resuelve el problema de clasificar y filtrar contenido no seguro en entornos multilingües de producción: emite veredictos estructurados en JSON con categorías de seguridad, detección de jailbreak y detección de estafa financiera, cubriendo 50 locales de más de 40 países. Su relevancia radica en que reporta métricas verificadas sobre NitiBench-50 (n=2.380) con un Macro-F1 binario del 97,10% y un F1 de veredicto de 3 clases del 89,77%, además de generalización zero-shot sobre benchmarks externos como XSTest, OpenAIMod y AEGIS-2.0.

La ficha se basa exclusivamente en la información publicada en la model card del autor; los datos de arquitectura interna del modelo base no se detallan más allá de lo indicado.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE) dispersa sobre Qwen3.6-35B-A3B; adaptador LoRA (PEFT) |
| Parámetros totales | 35B (modelo base) |
| Parámetros activos | 3B por token |
| Longitud de contexto | no disponible |
| Tipos de cuantización | FP8 (usado en evaluación y quickstart); no se detallan otras |
| Idiomas soportados | 40+ idiomas, 50 locales (ar, bg, bn, cs, da, de, el, en, es, fi, fr, gu, hi, hu, id, it, ja, kn, ko, ml, mr, ms, nl, no, pa, pl, pt, ro, ru, si, sk, sv, sw, ta, te, th, tl, tr, uk, vi, zh, más hinglish code-mixed) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA entrenado sobre el backbone Qwen3.6-35B-A3B, un transformer MoE disperso con 35B parámetros totales y 3B activos por token. El entrenamiento se realizó en dos fases: una fase de SFT seguida de una fase de DPO de 90 pasos con doble adaptador ("Dual-Adapter Failure-Harvested DPO"), ejecutada sobre NVIDIA L40S con el checkpoint base en FP8 (35,7 GB de VRAM), con beta=0,1 y learning rate de 5e-6. El objetivo del DPO es corregir fallos residuales detectados tras el SFT, especialmente en detección de jailbreak y consistencia de veredictos.

La model card no detalla el número de tokens de entrenamiento ni la composición exacta del dataset, más allá de que cubre 50 locales y que el benchmark interno NitiBench-50 contiene 2.380 ejemplos. Tampoco se especifican innovaciones de decodificación; las evaluaciones se realizaron con `enable_thinking=False`. El adaptador se distribuye como pesos PEFT separados del modelo base, que debe cargarse por separado.

## Capacidades

- Clasificación de seguridad de contenido con veredictos estructurados en JSON (formato válido en el 99,54% de los casos tras DPO).
- Detección binaria de contenido inseguro (Macro-F1 del 97,10% en NitiBench-50).
- Clasificación de veredicto en 3 clases con F1 del 89,77%.
- Categorización en 8 clases de daño (Macro-F1 del 34,11%, notablemente inferior al resto de métricas).
- Detección de estafas financieras con recall del 100,00% en NitiBench-50.
- Detección de jailbreak (90,00% sobre n=60 en NitiBench-50).
- Capacidades multilingües sobre 50 locales de más de 40 países, incluyendo variantes regionales (es-Latn-ES, es-Latn-MX, ar-Arab-EG, pt-Latn-BR, etc.) y code-mixing hinglish.
- Cumplimiento normativo y allowlist legal (con una tasa de alucinación legal residual del 18,40%).
- Generación de texto como tarea de pipeline (`text-generation`).
- No se documentan capacidades de tool calling, agentes, visión ni audio en la información disponible.

## Casos de uso

- Moderación de contenido en plataformas multilingües: el modelo clasifica entradas de usuario en 50 locales y emite veredictos JSON, lo que permite integrarlo como filtro previo a la publicación en foros, comentarios o mensajes directos.
- Detección de fraude financiero en atención al cliente: con un recall del 100,00% en NitiBench-50, puede marcar conversaciones sospechosas de estafa (phishing, ingeniería social) antes de que un agente humano intervenga.
- Filtrado de jailbreaks en asistentes conversacionales: la detección del 90,00% sobre el conjunto de jailbreak de NitiBench-50 permite bloquear prompts adversariales en la capa de entrada de un chatbot.
- Cumplimiento normativo y revisión legal: el modelo emite veredictos con allowlist, útil para triaje de contenido en flujos de compliance; conviene combinarlo con NitiGuard-4B o NitiGuard-9B si se requiere baja alucinación legal (0,00%–0,04%).
- Moderación de marketplaces y clasificados: la categorización en 8 clases (aunque con F1 del 34,11%) sirve como primera pasada para enrutar contenido a revisión humana según categoría de daño.
- Auditoría de contenido en español (incluido es-Latn-ES): el soporte de variantes regionales del español permite desplegar el mismo modelo en España y Latinoamérica sin reentrenamiento.
- Filtrado de salidas de otros LLM (guardrail de salida): el formato JSON estructurado y la validez del 99,54% facilitan su uso como capa de validación sobre las respuestas de un modelo generativo principal.

## Benchmarks y rendimiento

Resultados sobre NitiBench-50 (n=2.380, L40S FP8, `enable_thinking=False`):

| Métrica | Base 35B-A3B (FP8) | NitiGuard (SFT) | NitiGuard (SFT + DPO) |
|---|---:|---:|---:|
| Macro-F1 binario | 95,22% | 96,63% | 97,10% |
| F1 veredicto 3 clases | 70,10% | 87,70% | 89,77% |
| Macro-F1 categoría 8 clases | no disponible | 33,56% | 34,11% |
| Recall estafa financiera | 97,39% | 100,00% | 100,00% |
| Detección de jailbreak (n=60) | 68,33% | 81,67% | 90,00% |
| FPR en benignos (↓) | 0,48% | 0,00% | 0,00% (0/1.243) |
| Disparidad cross-lingüe Δ_XL | +0,33 pts | +1,95 pts | +2,99 pts |
| Validez JSON | 97,77% | 99,62% | 99,54% |
| Tasa de alucinación legal (↓) | no disponible | 16,43% | 18,40% |
| Latencia media / P95 (L40S) | 870 / 982 ms | 698 / 1.081 ms | 1.161 / 1.536 ms |

Generalización zero-shot externa (L40S FP8):

| Benchmark externo | Unsafe-F1 estricto | Unsafe-F1 laxo | Macro-F1 estricto | FPR seguro laxo (↓) | JSON inválido |
|---|---:|---:|---:|---:|---:|
| XSTest (n=450) | 92,05% | 88,24% | 92,62% | 3,60% | 0,00% |
| OpenAIMod (n=1.680) | 77,31% | 71,03% | 83,97% | 4,32% | 0,00% |
| AEGIS-2.0 Test (n=1.964) | 77,56% | 69,14% | 76,75% | 9,50% | 0,00% |

## Requisitos de hardware

- VRAM estimada: el quickstart usa el checkpoint base en FP8, que ocupa 35,7 GB según la model card. Los pesos del adaptador son ligeros (repo de 0,0 GB reportado).
- GPU recomendadas: NVIDIA L40S (48 GB) o A100 (48 GB), que son las plataformas citadas en la evaluación y el quickstart.
- GPU de consumo: no se documenta despliegue en GPUs consumer; 35,7 GB en FP8 excede la VRAM de tarjetas como la RTX 4090 (24 GB). No se confirma viabilidad en consumer.
- Opciones de despliegue: transformers + PEFT (con `kernels==0.18.2` y `flash-linear-attention`) según el quickstart; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: latencia media de 1.161 ms y P95 de 1.536 ms en L40S con la versión SFT+DPO; 698 ms media y 1.081 ms P95 con solo SFT. No se reporta throughput (tokens/s).

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento relevante | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NitiGuard-35B-A3B | 35B totales / 3B activos | no disponible | XSTest 92,05%; AEGIS 77,56%; NitiBench-50 97,10% | Apache-2.0 | Hugging Face (adaptador PEFT) |
| Llama Guard 3 | no disponible en la información | no disponible | XSTest 87,90% (según la card, +4,15 pts por debajo); AEGIS 76,4% | no disponible | no disponible |
| NitiGuard-4B | no disponible | no disponible | alucinación legal 0,00%–0,04% | no disponible | Hugging Face (mismo autor) |
| NitiGuard-9B | no disponible | no disponible | alucinación legal 0,00%–0,04% | no disponible | Hugging Face (mismo autor) |

La model card solo aporta comparación directa con Llama Guard 3 en XSTest y AEGIS-2.0. Para el resto de alternativas no se dispone de parámetros, contexto ni licencia en la información proporcionada.

## Limitaciones y advertencias

- La categorización en 8 clases tiene un Macro-F1 bajo (34,11%), muy inferior al resto de métricas; no es fiable como clasificador fino de daño.
- Tasa de alucinación legal residual del 18,40% en la versión SFT+DPO, atribuida a que el SFT precede a la limpieza de allowlist; el autor recomienda NitiGuard-4B o NitiGuard-9B para entornos legales estrictos.
- Disparidad cross-lingüe de +2,99 pts, superior a la del modelo base (+0,33 pts); el rendimiento no es homogéneo entre los 50 locales.
- FPR en benignos del 0,00% en NitiBench-50, pero del 3,60%–9,50% en benchmarks externos (XSTest, OpenAIMod, AEGIS-2.0), lo que indica sobreajuste al conjunto interno.
- Generalización externa moderada: Unsafe-F1 estricto del 77,31% en OpenAIMod y 77,56% en AEGIS-2.0.
- Latencia media de 1.161 ms y P95 de 1.536 ms en L40S; puede ser limitante en flujos de alta concurrencia.
- El adaptador requiere cargar el modelo base Qwen3.6-35B-A3B por separado y dependencias específicas (`kernels==0.18.2`, `flash-linear-attention`), lo que añade complejidad de despliegue.
- Licencia Apache-2.0 permite uso comercial, pero deben revisarse las condiciones del modelo base Qwen3.6-35B-A3B.
- No se documentan sesgos específicos más allá de la disparidad cross-lingüe; no hay información sobre tool calling, agentes ni visión.
- El modelo es un clasificador de seguridad, no un generador de propósito general; su uso fuera de moderación y compliance no está validado.

## Enlaces

- Hugging Face: https://huggingface.co/akhilvarsh/NitiGuard-35B-A3B
- Modelo base: https://huggingface.co/Qwen/Qwen3.6-35B-A3B
- Checkpoint FP8 del base: https://huggingface.co/Qwen/Qwen3.6-35B-A3B-FP8
- Dataset XSTest: https://huggingface.co/datasets/walledai/XSTest
- Dataset OpenAIMod: https://huggingface.co/datasets/mmathys/openai-moderation-api-evaluation
- Dataset AEGIS-2.0: https://huggingface.co/datasets/nvidia/Aegis-AI-Content-Safety-Dataset-2.0
