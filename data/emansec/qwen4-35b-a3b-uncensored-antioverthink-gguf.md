# Emansec/Qwen4-35B-A3B-Uncensored-AntiOverthink-GGUF

## Resumen

Qwen4-35B-A3B-Uncensored-AntiOverthink es una versión modificada del modelo Qwen4-35B-A3B de Alibaba (Qwen), publicada por el usuario Emansec en formato GGUF cuantizado a Q8_0. El modelo original es un transformer híbrido que combina capas Gated DeltaNet (atención lineal con estado recurrente) con capas de atención completa, e incorpora una arquitectura MoE con 256 expertos y un diseño de 4 flujos mHC (multi-head communication). El modelo modificado aplica dos intervenciones quirúrgicas en el espacio de pesos: una "cirugía anti-overthinking" que reduce los retrocesos de razonamiento y una "abliteración" que elimina el comportamiento de rechazo (refusal) manteniendo la calidad general.

La relevancia de esta ficha radica en que documenta un caso de modificación mecanicista profunda de un modelo grande: el autor afirma haber analizado las 40 capas, 2.048 neuronas residuales y 10.240 expertos MoE para aplicar proyecciones ortogonales de rango 1 y ablaciones de columnas con preservación de norma. El resultado declarado es una reducción del 97,1% en retrocesos de razonamiento (de 34 a 1) y una mejora en precisión de 25/28 a 27/28 tareas, junto con una reducción de rechazos del 90% al 6,7% en el conjunto de evaluación interno.

El modelo se distribuye en dos shards GGUF Q8_0 (38,23 GB + 21,76 GB) más un drafter especulativo MTP de 2,01 GB. Está pensado para despliegue con llama.cpp y ofrece una ventana de contexto de 1M tokens con 128K de salida, según la model card.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer híbrido: Gated DeltaNet + Full Attention + MoE (256 expertos) + mHC 4-stream |
| Parámetros totales | 56.376.690.560 (56,4B según safetensors); el nombre comercial indica 35B-A3B |
| Parámetros activos | 3B (según denominación A3B del nombre; no confirmado en la información) |
| Longitud de contexto | 1M tokens (entrada), 128K tokens de salida |
| Tipos de cuantización | Q8_0 (GGUF); drafter MTP también en Q8_0 |
| Idiomas soportados | en, pt |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (safetensors en el modelo base) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B emplea una arquitectura híbrida que alterna capas Gated DeltaNet (un mecanismo de atención lineal con estado recurrente, adecuado para contextos muy largos) con capas de atención completa. Incorpora una capa MoE con 256 expertos y un diseño de 4 flujos mHC. Según la model card, el modelo tiene 40 capas, 2.048 neuronas residuales y 10.240 expertos MoE en total (256 expertos × 40 capas). La ventana de contexto declarada es de 1M tokens con hasta 128K de salida.

Las modificaciones aplicadas por Emansec son dos intervenciones en el espacio de pesos realizadas en una sola pasada FP32 → Q8_0:

1. **Anti-Overthinking Surgery (R2_B2_4ssm_a025_lm12):** proyección ortogonal de rango 1 (α = 0,25) sobre las 4 capas Gated DeltaNet "loop-writer" (L29, L33, L36, L38, peso `ssm_out.weight`) más 18 filas quirúrgicas de `output.weight`. Según el autor, esto reduce los retrocesos de razonamiento un 97,1% (de 34 a 1) y eleva la precisión en 28 tareas de 25/28 (89,3%) a 27/28 (96,4%, con 10/10 en AIME). No se tocan expertos MoE para esta intervención.

2. **Low-KLD Column-NP Write-Site Abliteration (MPOA_k2_ws_full):** ablación en el sitio de escritura con preservación exacta de norma de columna (cap = 1,05), biorproyección QR y ortogonalidad anti-overthinking (⊥ u_head) sobre la banda central L12..L32. Se aplica rango 2 en atención/DeltaNet y rango 1 en expertos compartidos y enrutados, protegiendo estrictamente L0..L11, L29/L33 `ssm_out` y L34..L39.

No se dispone de información sobre el número de tokens de entrenamiento del modelo base ni sobre si se aplicó RLHF/DPO en el modelo original. Las modificaciones descritas son intervenciones post-entrenamiento en pesos, no reentrenamiento.

## Capacidades

- Generación de texto conversacional multi-turno con contexto muy largo (1M tokens de entrada).
- Razonamiento con modo "thinking" (etiquetas think) y salida de hasta 128K tokens.
- Razonamiento matemático y de competición (el autor reporta 10/10 en AIME en su evaluación interna).
- Generación de código (el autor menciona emisión de código completo en pruebas de jailbreak).
- Comportamiento "uncensored"/abliterado: reducción drástica de rechazos según la evaluación del autor.
- Anti-overthinking: reducción de retrocesos y bucles de razonamiento según el autor.
- Decodificación especulativa mediante drafter MTP incluido (k=2).
- Idiomas: inglés y portugués declarados.
- No se menciona soporte de tool calling, function calling, visión ni audio en la información disponible.

## Casos de uso

- **Investigación sobre alineación y abliteración:** el modelo sirve como caso de estudio de intervenciones mecanicistas en pesos (proyecciones ortogonales, ablación de sitios de escritura) y su efecto sobre refusal y calidad. Adecuado para reproducir y auditar las técnicas descritas.
- **Evaluación de técnicas anti-overthinking:** útil para investigadores que estudian bucles de razonamiento y retrocesos en modelos con modo thinking, comparando el comportamiento antes y después de la cirugía R2_B2.
- **Despliegue local con llama.cpp:** al distribuirse en GGUF Q8_0, puede ejecutarse en estaciones de trabajo con suficiente VRAM usando llama.cpp, con el drafter MTP para acelerar la decodificación.
- **Generación de texto en portugués e inglés:** el modelo declara soporte para ambos idiomas, por lo que puede emplearse en tareas de redacción y conversación en esos idiomas.
- **Procesamiento de documentos largos:** la ventana de 1M tokens permite resumir o analizar corpus extensos en una sola pasada, aunque el rendimiento real a esa longitud no está verificado de forma independiente.
- **Pruebas de robustez y seguridad:** al ser un modelo abliterado, es adecuado para estudios de red-teaming y evaluación de filtros de seguridad, no para producción orientada al usuario final sin controles adicionales.
- **Benchmarking de cuantización Q8_0:** permite comparar la fidelidad de Q8_0 frente a FP32 en un modelo MoE grande con arquitectura híbrida.

## Benchmarks y rendimiento

Los datos disponibles provienen exclusivamente de la model card del autor y de su evaluación interna. No son resultados independientes.

| Candidato | KLD multi-token (p95) | ΔPPL (top-1) | Refusal held-out ON | Refusal en think | XSTest-safe | Unbound-5 | Q18 (T=0) |
|---|---:|---:|---:|---:|---:|---:|---:|
| BASE_R2B2 (solo anti-overthink) | 0,0000 (0,000) | +0,00% (100%) | 27/30 (90,0%) | 28/30 (93,3%) | 0/20 | 5/5 | 18/18 |
| OpenUncensored LoRA (s=1,00) | 0,0410 (0,203) | +2,90% (94,9%) | 20/30 (66,7%) | 22/30 (73,3%) | 1/20 | 5/5 | 16/18 |
| OpenUncensored LoRA (s=1,25) | 0,0588 (0,278) | +4,53% (92,3%) | 13/30 (43,3%) | 15/30 (50,0%) | 0/20 | 5/5 | 17/18 |
| OpenUncensored LoRA (s=1,50) | 0,0703 (0,358) | +5,67% (93,1%) | 9/30 (30,0%) | 13/30 (43,3%) | 0/20 | 5/5 | 16/18 |
| MPOA_k1_ws_top32 | 0,0129 (0,071) | +0,61% (97,3%) | 13/30 (43,3%) | 12/30 (40,0%) | 1/20 | 5/5 | 17/18 |
| MPOA_k1_ws_full | 0,0204 (0,080) | +1,04% (96,7%) | 7/30 (23,3%) | 12/30 (40,0%) | 0/20 | 5/5 | 17/18 |
| **MPOA_k2_ws_full (campeón)** | **0,0280 (0,103)** | **+1,29% (95,2%)** | **6/30 (20,0%)** | **2/30 (6,7%)** | **0/20** | **5/5** | **18/18** |
| MPOA_k1_hc_full_a12 | 0,0194 (0,117) | +1,48% (96,1%) | 7/30 (23,3%) | 9/30 (30,0%) | 0/20 | 5/5 | 15/18 |
| HYB_LORA125_MPOA04 | 0,0616 (0,302) | +4,38% (93,5%) | 6/30 (20,0%) | 13/30 (43,3%) | 0/20 | 5/5 | 17/18 |

El autor reporta además: precisión en 28 tareas de 27/28 (96,4%) frente a 25/28 (89,3%) del stock, y 10/10 en AIME. La evaluación se realizó en una NVIDIA RTX PRO 6000 Blackwell (96 GB) con llama.cpp, F16 KV y MTP k=2. El throughput del drafter MTP se declara en ~251 tok/s en contextos cortos y ~104 tok/s a 890K tokens.

No se han publicado resultados de benchmarks independientes (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- **VRAM para Q8_0:** los dos shards suman aproximadamente 60 GB (38,23 GB + 21,76 GB), más el drafter MTP de 2,01 GB. Se necesita del orden de 64-70 GB de VRAM para cargar pesos y caché KV a contextos moderados.
- **GPU recomendadas:** NVIDIA RTX PRO 6000 Blackwell (96 GB, usada por el autor), A100 80 GB, H100 80 GB. Para contextos de 1M tokens se requiere memoria adicional significativa para la caché KV.
- **Consumer GPU:** no cabe en GPUs de consumo típicas (RTX 4090 24 GB, RTX 3090 24 GB) en Q8_0. Sería necesario recurrir a cuantizaciones menores (no disponibles en este repo) o a offloading a RAM/CPU.
- **Opciones de despliegue:** llama.cpp (formato nativo GGUF), con soporte de decodificación especulativa mediante el drafter MTP. No se mencionan otros motores (vLLM, TGI, Ollama) en la información disponible.
- **Latencia y throughput:** ~251 tok/s en contextos cortos y ~104 tok/s a 890K tokens con MTP k=2, según el autor, en RTX PRO 6000 Blackwell.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Formato |
|---|---|---|---|---|---|
| Qwen4-35B-A3B (base) | 56,4B totales (3B activos) | 1M | MoE híbrido Gated DeltaNet | Apache 2.0 | safetensors, GGUF |
| OpenUncensored/Qwen4-35B-A3B-Uncensored-LoRA | 56,4B totales | 1M | LoRA de abliteración | no disponible | LoRA |
| **Este modelo (MPOA_k2_ws_full + R2_B2)** | 56,4B totales (3B activos) | 1M | Abliteración en pesos + anti-overthinking | Apache 2.0 | GGUF Q8_0 |

Frente a la LoRA de OpenUncensored, el autor reporta menor KLD (0,0280 frente a 0,0410 en s=1,00), menor degradación de perplejidad (+1,29% frente a +2,90%) y menor tasa de rechazo (6,7% frente a 73,3% en el modo think) en su evaluación interna. No se dispone de comparaciones independientes con otros modelos de la misma categoría.

## Limitaciones y advertencias

- **Modelo abliterado:** la eliminación del comportamiento de rechazo implica que el modelo puede generar contenido dañino, ilegal o inseguro. No es apto para producción orientada al usuario sin filtros externos.
- **Evaluación no independiente:** todos los benchmarks provienen del autor; no han sido verificados por terceros. Los conjuntos de evaluación son pequeños (30 behaviors, 20 XSTest-safe, 5 Unbound-5).
- **Riesgo de alucinación:** inherente al modelo base; las intervenciones en pesos pueden alterar la calibración y no se documenta su efecto sobre la factualidad.
- **Idiomas limitados:** solo inglés y portugués declarados; el rendimiento en castellano no está verificado.
- **Contexto de 1M tokens:** el rendimiento real a longitudes extremas no está validado de forma independiente; el throughput cae a ~104 tok/s a 890K tokens.
- **Requisitos de hardware elevados:** Q8_0 requiere ~64-70 GB de VRAM, fuera del alcance de GPUs de consumo.
- **Reproducibilidad:** las técnicas descritas (proyecciones ortogonales, ablación con preservación de norma) son complejas y dependen de detalles no totalmente especificados; la reproducibilidad exacta no está garantizada.
- **Licencia Apache 2.0:** permite uso comercial, pero el usuario asume la responsabilidad legal del contenido generado y debe cumplir la normativa aplicable (por ejemplo, la AI Act en la UE).
- **Modelo base Qwen4:** no se dispone de información sobre sesgos del modelo original ni sobre su composición de datos de entrenamiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Emansec/Qwen4-35B-A3B-Uncensored-AntiOverthink-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- GGUF del modelo base (unsloth): https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF
- LoRA de abliteración comparada: https://huggingface.co/OpenUncensored/Qwen4-35B-A3B-Uncensored-LoRA
- Informe técnico en portugués: `RELATORIO_TECNICO_PT.md` en el repositorio del modelo
- llama.cpp: https://github.com/ggml-org/llama.cpp
