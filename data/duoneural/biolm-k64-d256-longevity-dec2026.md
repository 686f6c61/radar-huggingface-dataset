# DuoNeural/biolm-k64-d256-longevity-dec2026

## Resumen

BioLM K=64 d=256 (longevity run, diciembre de 2026) es un modelo de lenguaje de investigación desarrollado por DuoNeural Lab (Archon, Aura y Jesse Caldwell). No es un transformer convencional: se trata de un modelo "morphogenetic" o "bioelectric" inspirado en patrones de reacción-difusión de Turing, con K=64 etapas de desarrollo, dimensión d=256, 16 canales y una longitud de secuencia de 256 tokens. Cuenta con aproximadamente 63 millones de parámetros y está entrenado sobre WikiText-2.

El objetivo del modelo no es la producción, sino el estudio empírico de la dinámica de entrenamiento. La model card documenta la confirmación de la "Odd Harmonic Series Law" (las fases de entrenamiento siguen modos armónicos impares 1→3→5→7) y caracteriza cuatro fases morfogenéticas a lo largo de 500.000 pasos. El mejor checkpoint se sitúa en torno al paso 320k, con una perplejidad de validación de 92,38 en WikiText-2.

Es relevante ahora como artefacto de investigación reproducible sobre dinámicas de learning rate y cristalización de fases en arquitecturas no estándar, no como modelo de propósito general. Su tamaño (0,2 GB en el repositorio) y su ventana de 256 tokens lo alejan de los casos de uso conversacionales habituales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BioelectricLM morphogenetic (reaction-diffusion, K=64 etapas, d=256, n_channels=16) |
| Parametros totales | ~63M |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 256 tokens (seq_len) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en (inglés) |
| Licencia | apache-2.0 |
| Formato de pesos | .pt (checkpoint PyTorch: biolm_v2_best.pt) |

## Arquitectura y entrenamiento

La arquitectura se describe como "morphogenetic" o "bioelectric", con K=64 etapas de desarrollo, dimensión de modelo d=256, 16 canales y longitud de secuencia de 256. El vocabulario es de 50.257 tokens. El modelo se inspira en patrones de reacción-difusión de Turing, lo que lo aleja de un transformer denso estándar; la model card no detalla la composición exacta de capas ni el mecanismo de atención, por lo que ese dato queda como no disponible.

El entrenamiento se realizó sobre WikiText-2 a lo largo de 500.000 pasos (la "longevity run"). La model card documenta cuatro fases morfogenéticas con valores de sc 1, 3, 5 y 7 (armónicos impares), un mecanismo de "LR-Threshold Rapid Phase" (LR>50% de la base produce fase caliente con sobreoscilación; LR<30% produce fase fría sin sobreoscilación), una "LR-Temperature Crystallization" con tasa ≈29 por cada 1k pasos, y una fase final de "n_act ratchet" que reduce los canales activos de 16 a 11 en cinco conversiones. El checkpoint final alcanza un rd (rest_div) de 1,134, estabilizado. La model card no menciona RLHF ni DPO.

## Capacidades

- Generación de texto autorregresiva sobre secuencias de hasta 256 tokens.
- Modelado de lenguaje a nivel de token con vocabulario GPT-2 (50.257).
- Reproducción de dinámicas de entrenamiento documentadas (fases, ratchet de canales).
- Soporte de tool calling: no disponible.
- Soporte de agentes o razonamiento multi-paso: no disponible.
- Capacidades multilingües: solo inglés.
- Capacidades especiales (modo thinking, visión, audio): no disponible.

## Casos de uso

- Investigación sobre dinámicas de entrenamiento: reproducir las cuatro fases morfogenéticas y la ley de armónicos impares documentadas en la model card, comparando curvas de perplejidad con las reportadas.
- Estudio de learning rate y cristalización: usar el modelo como banco de pruebas para la relación entre LR y temperatura de cristalización (tasa ≈29/1k pasos) en arquitecturas no transformer.
- Experimentos de reacción-difusión aplicada a NLP: analizar cómo los patrones de Turing influyen en la representación interna a lo largo de las K=64 etapas.
- Benchmark de perplejidad en WikiText-2: emplear el checkpoint (PPL 92,38) como referencia para comparar variantes de la familia BioLM.
- Docencia y divulgación: ejemplo compacto (63M parámetros, 0,2 GB) de arquitectura alternativa para explicar morfogénesis computacional.
- Reproducibilidad académica: validar la ley de series armónicas impares con réplicas del run de 500k pasos.

## Benchmarks y rendimiento

| Metrica | Valor | Contexto |
|---|---|---|
| Perplejidad validación (WikiText-2) | 92,38 | Mejor checkpoint (~320k pasos) |
| rd (rest_div) final | 1,134 | Estabilizado al final del run |
| n_act final | 11 | Reducido desde 16 mediante ratchet |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en fp32 (63M parámetros ≈ 252 MB de pesos); en fp16 ≈ 126 MB.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4090) es sobrada; también CPU.
- Cabe en cualquier GPU consumer e incluso en CPU para inferencia por lotes pequeños.
- Opciones de despliegue: el modelo requiere cargar el checkpoint con `scripts.biolm_v2_train.BioLMModel` del repositorio DuoNeural/biolm; no hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| BioLM K=64 d=256 | ~63M | 256 | Morphogenetic / reaction-diffusion | Apache-2.0 | Hugging Face (DuoNeural) |
| GPT-2 small | 124M | 1024 | Transformer denso | MIT | Hugging Face (OpenAI) |
| DistilGPT-2 | 82M | 1024 | Transformer destilado | Apache-2.0 | Hugging Face (Hugging Face) |

La comparación es aproximada: BioLM no compite en tareas de lenguaje general, sino en dinámica de entrenamiento. No se dispone de benchmarks comunes para una comparación cuantitativa directa.

## Limitaciones y advertencias

- Ventana de contexto muy corta (256 tokens), insuficiente para la mayoría de aplicaciones conversacionales o de documentos.
- Solo entrenado y evaluado en inglés.
- Perplejidad de 92,38 en WikiText-2, muy superior a la de transformers pequeños equivalentes; no apto para generación de calidad en producción.
- No hay evidencia de tool calling, agentes ni alineación (RLHF/DPO) en la model card.
- Requiere código específico del repositorio DuoNeural/biolm para cargar los pesos; no es compatible con pipelines estándar de transformers.
- Riesgo de alucinación no evaluado; sin datos de sesgos.
- Licencia Apache-2.0 permite uso comercial, pero el modelo es un artefacto de investigación sin garantías de robustez.
- La model card contiene afirmaciones teóricas (leyes de armónicos impares, cristalización) que no han sido validadas de forma independiente en la información disponible.

## Enlaces

- Hugging Face: https://huggingface.co/DuoNeural/biolm-k64-d256-longevity-dec2026
- Perfil del autor en Hugging Face: https://huggingface.co/DuoNeural
- GitHub del laboratorio: https://github.com/DuoNeural
- Dataset: WikiText-2 (referenciado en la model card; sin enlace directo en la información disponible)
