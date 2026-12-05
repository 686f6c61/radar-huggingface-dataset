# edededdy/KediTherapist-nano-base

## Resumen

KediTherapist-nano-base es un modelo de lenguaje de tipo Llama, denso y entrenado desde cero por el autor independiente edededdy, orientado al modelado de lenguaje en el dominio de la psicología, la terapia, el consejo y las relaciones humanas. Cuenta con 25,17 millones de parámetros totales (12,59 millones excluyendo la tabla de embeddings) y fue preentrenado sobre 600 millones de tokens, lo que equivale a unos 48 tokens por parámetro no-embedding. Es la segunda escala de la familia KediTherapist, que comparte una única arquitectura Llama con grouped-query attention (GQA) y un tokenizador común, escalando desde variantes de prototipado en iGPU hasta modelos de varios miles de millones de parámetros.

Se trata de un modelo base puro, sin ajuste por instrucciones ni alineamiento: continúa texto, no sigue órdenes. Su relevancia es fundamentalmente investigadora y educativa, ya que demuestra que es posible entrenar un transformer funcional desde cero en una GPU integrada de portátil (AMD Radeon 890M con ROCm sobre Windows) en unas 34 horas, alcanzando una pérdida de validación retenida de 3,601 (perplejidad 36,6). No obstante, el propio autor advierte que inventa hechos con frecuencia y entra en bucles tras una o dos frases, por lo que no debe emplearse para consejo médico, de salud mental ni clínico.

La arquitectura es un transformer decoder-only denso con 8 capas, dimensión oculta 384, atención GQA con 6 cabezas de consulta y 2 de clave/valor, SwiGLU en la feed-forward y una ventana de contexto de 1.024 tokens. El modelo se distribuye bajo licencia Apache 2.0 y solo soporta inglés.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only denso estilo Llama (`llama_gqa`), pre-norm con RMSNorm |
| Parametros totales | 25.173.376 (25,17M) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 1.024 tokens (RoPE con theta 10.000; escalado YaRN disponible para contextos mayores) |
| Tipos de cuantizacion | No disponible (el repo solo contiene safetensors en bf16/fp32; no se documentan variantes GGUF ni cuantizaciones publicadas) |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only denso con nomenclatura `llama_gqa`. Consta de 8 capas con dimensión oculta 384 y pre-normalización mediante RMSNorm (epsilon 1e-06). La atención usa grouped-query attention con 6 cabezas de consulta que comparten 2 cabezas de clave/valor, dimensión de cabeza 64 y QK-norm. Las posiciones se codifican con RoPE (theta 10.000), con escalado YaRN disponible para extender el contexto. La feed-forward emplea SwiGLU con 1.024 unidades ocultas, los embeddings de entrada y la cabeza de salida están atados (tied), y la salida aplica un soft-cap de logits de 30 mediante `cap · tanh(logits / cap)`.

El entrenamiento se realizó sobre 600 millones de tokens con un tokenizador BPE a nivel de byte de 32.768 tokens, con separación individual de dígitos y tokens especiales para chat, razonamiento y llamadas a herramientas. Se ejecutaron 36.597 pasos con 16.384 tokens por paso (batch 4 × 1.024 × 4 de acumulación), optimizador AdamW (beta 0,9 y 0,95, epsilon 1e-8), weight decay 0,1 (no aplicado a las normas) y recorte de gradiente 1,0. El schedule de learning rate fue WSD: 1.469 pasos de calentamiento, 25.128 pasos constantes con pico 2,5e-3 y decaimiento coseno hasta el 5% del pico en los últimos 10.000 pasos. Se usó autocast en bf16 y el cómputo total ascendió a aproximadamente 4,5e16 FLOPs (6 × parámetros no-embedding × tokens). Todo el entrenamiento se llevó a cabo en una única AMD Radeon 890M (iGPU de portátil, ROCm sobre Windows) durante 34,0 horas a unos 5.000 tokens/s.

## Capacidades

- Generación de texto por continuación: el modelo completa prosa fluida dentro del dominio de psicología, terapia y consejo, sin seguir instrucciones.
- Modelado de lenguaje de dominio: entrenado específicamente sobre lenguaje psicológico y de relaciones humanas, con vocabulario y conceptos clínicos en las primeras frases.
- Razonamiento de sentido común limitado: obtiene un 40,7% de acc_norm en SocialIQA, por encima del azar (33%).
- Conocimiento psicológico básico: 57,2% de acc_norm en SciQ (porción de psicología) y 34,5% en MMLU High School Psychology.
- Capacidad gramatical: 61,4% de acc_norm en BLiMP, lo que indica cierto modelado de fenómenos sintácticos.
- Soporte de tool calling: el tokenizador incluye tokens especiales para llamadas a herramientas, aunque al ser un modelo base sin ajuste no ejecuta function calling de forma fiable.
- Capacidades multilingües: no disponibles; solo inglés.
- Modo thinking, visión o audio: no disponibles.

## Casos de uso

- Investigación sobre entrenamiento desde cero: el modelo sirve como referencia reproducible para estudiar el efecto del escalado de tokens por parámetro no-embedding (48 en este caso) en un presupuesto de cómputo muy reducido, ejecutable en una iGPU de portátil.
- Docencia y experimentación en arquitecturas Llama: permite analizar en un modelo pequeño el comportamiento de GQA, QK-norm, SwiGLU, embeddings atados y soft-cap de logits sin necesidad de infraestructura de GPU dedicada.
- Generación de texto sintético de dominio psicológico para aumento de datos: puede producir fragmentos de prosa terapéutica que, tras filtrado humano, sirvan para preentrenar o ajustar modelos mayores del mismo dominio.
- Evaluación de pipelines de benchmarks en formato cloze: su script `main.py --mode bench --prompt-style cloze` permite validar metodologías de evaluación por log-verosimilitud de continuación en tareas como BLiMP, MMLU o SocialIQA.
- Prototipado de interfaces de continuación de texto: útil para probar integraciones de generación de texto en local (por ejemplo, con transformers) antes de escalar a modelos mayores de la familia KediTherapist.
- Estudio de alineamiento y ajuste por instrucciones: al ser un modelo base puro, es un punto de partida controlado para experimentar con SFT, DPO o RLHF y medir su impacto en coherencia multi-frase y veracidad.
- Comparación de escalas dentro de una familia: permite contrastar métricas (pérdida de validación, gold_bpb, acc_norm) frente a `pico` para estudiar la curva de escalado dentro de la misma arquitectura y tokenizador.

## Benchmarks y rendimiento

| Tarea | acc_norm | acc | gold_bpb | Ítems | Split | Azar |
|---|---|---|---|---|---|---|
| BLiMP | 61,4% ± 1,5% | 68,9% | 2,138 | 1.000 | 1.000 pares estratificados (20 fenómenos) | 50% |
| SciQ (Psychology) | 57,2% ± 3,6% | 66,3% | 1,770 | 187 | validation + test (porción de psicología) | 25% |
| MMLU High School Psychology | 34,5% ± 1,9% | 37,7% | 1,345 | 605 | validation + test | 25% |
| MMLU Professional Psychology | 28,6% ± 1,7% | 26,3% | 1,272 | 681 | validation + test | 25% |
| SocialIQA | 40,7% ± 1,1% | 35,6% | 2,008 | 1.954 | validation | 33% |

Métricas de entrenamiento: pérdida de validación retenida de 3,601 nats/token (perplejidad 36,6). La pérdida de validación evolucionó de 10,46 (0M tokens) a 4,05 (106M), 3,99 (221M), 3,96 (328M), 3,93 (438M), 3,87 (492M), 3,71 (549M) y 3,60 (600M tokens). El método de evaluación puntúa cada opción por log-verosimilitud de continuación en formato cloze; acc_norm divide la log-verosimilitud por la longitud en bytes UTF-8 de la continuación, acc no lo hace, y gold_bpb son bits por byte sobre la continuación correcta (menor es mejor). El símbolo ± corresponde a un error estándar.

Comparación de escala con KediTherapist-pico-base:

| Métrica | KediTherapist-nano-base | KediTherapist-pico-base |
|---|---|---|
| Parámetros totales | 25,2M | 12,8M |
| Parámetros no-embedding | 12,6M | 4,4M |
| Tokens de entrenamiento | 600M | 410M |
| BLiMP (acc_norm) | 61,4% | 57,1% |
| SciQ Psychology (acc_norm) | 57,2% | 58,8% |
| MMLU High School Psychology (acc_norm) | 34,5% | 33,7% |
| MMLU Professional Psychology (acc_norm) | 28,6% | 27,8% |
| SocialIQA (acc_norm) | 40,7% | 40,0% |
| Pérdida de validación | 3,601 | 3,827 |

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en bf16 (25,17M parámetros × 2 bytes ≈ 50 MB de pesos, más overhead de activaciones y KV cache para 1.024 tokens); en fp32 rondaría los 100 MB de pesos.
- GPU recomendadas: cualquier GPU moderna con soporte bf16 o fp16; el propio autor entrenó el modelo en una AMD Radeon 890M (iGPU de portátil) con ROCm sobre Windows, lo que evidencia que la inferencia es viable en hardware muy modesto.
- Cabe en GPU de consumo: sí, en cualquier GPU de consumo actual e incluso en iGPU y CPU.
- Opciones de despliegue: transformers (formato safetensors nativo), llama.cpp/Ollama si se generan pesos GGUF (no publicados en el repo), y servidores compatibles con arquitectura Llama como vLLM o TGI (no verificados para esta escala).
- Latencia y throughput estimados: no disponibles para inferencia; el dato de entrenamiento es de ~5.000 tokens/s en una Radeon 890M.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| KediTherapist-nano-base | 25,2M (12,6M no-embedding) | 1.024 | BLiMP 61,4% acc_norm; pérdida validación 3,601 | Apache 2.0 | Hugging Face |
| KediTherapist-pico-base | 12,8M (4,4M no-embedding) | 1.024 | BLiMP 57,1% acc_norm; pérdida validación 3,827 | Apache 2.0 | Hugging Face |
| KediTherapist-micro | 45,0M (28,2M no-embedding) | 2.048 | No disponible | Apache 2.0 (según familia) | No disponible en la información proporcionada |
| KediTherapist-mini | 72,6M (51,6M no-embedding) | 2.048 | No disponible | Apache 2.0 (según familia) | No disponible en la información proporcionada |

No se dispone de datos de benchmarks de `micro` ni `mini` en la información proporcionada, por lo que la comparación cuantitativa se limita a `pico`.

## Limitaciones y advertencias

- Modelo base sin alineamiento: no sigue instrucciones; solo continúa texto. No es apto para uso conversacional directo sin ajuste posterior.
- Alucinación frecuente: el autor advierte explícitamente que inventa hechos con asiduidad.
- Coherencia multi-frase limitada: pierde coherencia tras una o dos frases y entra en bucles sobre definiciones abstractas, además de confundir conceptos adyacentes.
- Prohibido para uso clínico: no debe emplearse para consejo médico, de salud mental ni clínico bajo ninguna circunstancia.
- Contexto corto: 1.024 tokens, insuficiente para conversaciones multi-turno largas o documentos extensos.
- Solo inglés: no soporta castellano ni otros idiomas.
- Sesgos conocidos: no documentados en la información proporcionada; al entrenarse sobre datos de psicología y relaciones humanas, es previsible que herede sesgos de ese corpus, pero no se cuantifican.
- Licencia Apache 2.0: permite uso comercial, pero las limitaciones técnicas y la advertencia clínica hacen desaconsejable cualquier despliegue en producción orientado a usuarios finales.
- Sin cuantizaciones publicadas: no hay GGUF ni otros formatos optimizados en el repo, lo que obliga a generarlos para despliegue en llama.cpp u Ollama.

## Enlaces

- Hugging Face: https://huggingface.co/edededdy/KediTherapist-nano-base
- Repositorio del autor en Hugging Face: https://huggingface.co/edededdy
- No se han encontrado papers, blogs, repositorios de código ni demos adicionales en la información proporcionada.
