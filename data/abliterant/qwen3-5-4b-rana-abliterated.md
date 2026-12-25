# abliterant/Qwen3.5-4B-RANA-abliterated

## Resumen

Qwen3.5-4B-RANA-abliterated es una versión "abliterada" del modelo multimodal Qwen/Qwen3.5-4B publicada por Abliterant. La ablitaración elimina las direcciones de rechazo en los pesos del modelo de lenguaje mediante una edición directa de un subconjunto de tensores, sin fine-tuning ni cambios de arquitectura, manteniendo intactos el torre de visión (297/297 tensores) y la cabeza de decodificación especulativa MTP (15/15 tensores).

El modelo conserva las capacidades de la base: entrada imagen-texto, modo de razonamiento con etiquetas think, generación de código y matemáticas, y una ventana de contexto configurada de 262.144 tokens. El método RANA esta pensado específicamente para modelos de razonamiento, de modo que elimina los rechazos en modo thinking sin caer en soft-refusals y sin degradar métricas de matemáticas y TruthfulQA.

La relevancia práctica es que ofrece pesos BF16 de referencia (9,34 GB, dos shards safetensors) con licencia Apache-2.0, junto con variantes FP8, AWQ, GGUF y MLX para distintos entornos de despliegue. Los datos publicados muestran una tasa de rechazo duro de 0,0-1,2% frente al 74,3-77,7% de la base, con un IFEval strict del 85,4% (2,8 pp por encima de la referencia).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal de la familia Qwen3.5 (mecanismo de atención híbrido Gated DeltaNet descrito en el ejemplo de uso; detalles completos no disponibles) |
| Parametros totales | 4.659.865.088 (~4,66 mil millones) |
| Parametros activos | No aplica (no es MoE segun la información disponible) |
| Longitud de contexto | 262.144 tokens configurados; la evaluación usó un límite de servicio de 20.480 tokens |
| Tipos de cuantizacion | BF16 (repo de referencia); familia: FP8 (e4m3 dinámico), AWQ 4-bit (grupo 64), GGUF (Q8_0 a Q4_K_M), MLX AWQ 6-bit y 8-bit |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (BF16, 2 shards, 9,34 GB / 8,70 GiB); derivados GGUF, AWQ, FP8 y MLX |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-4B, un modelo multimodal de aproximadamente 4,66 mil millones de parámetros con pipeline image-text-to-text. La intervención de RANA es una edición directa de un subconjunto de pesos del modelo de lenguaje (refusal ablation) sin reentrenamiento y sin modificar la arquitectura. Se preservan byte a byte los 297 tensores de la torre de visión y los 15 tensores de la cabeza MTP (Multi-Token Prediction) de decodificación especulativa, lo que mantiene activa la aceleración por MTP: el repo informa de un 85,6% de aceptación MTP frente al 87,3% de la base.

No se dispone de información sobre el dataset de preentrenamiento, el número de tokens, la composición de datos ni sobre etapas de RLHF/DPO de la base. El modelo derivado no fue fine-tuneado: el autor documenta que la ablación se aplicó con evaluación comparativa frente a la base y a una variante "heretic", con 600 muestras evaluadas por 3 jueces. El propio quick start de vLLM menciona el ejemplo de "Gated DeltaNet combinando atención lineal y atención completa", lo que indica un mecanismo híbrido en la arquitectura Qwen3.5-4B.

## Capacidades

- Generación de texto en inglés con ventana de contexto de hasta 262.144 tokens.
- Comprensión de imagen y texto (pipeline image-text-to-text); el servicio de referencia limita a 1 imagen por prompt y 0 vídeos.
- Modo de razonamiento (etiquetas think), con parser `--reasoning-parser qwen3`.
- Soporte de tool calling y función calling mediante `--enable-auto-tool-choice --tool-call-parser qwen3_coder`.
- Agentes y razonamiento multi-paso, impulsado por el modo thinking y el tool calling.
- Decodificación especulativa MTP integrada (15/15 tensores intactos, 85,6% de aceptación en BF16).
- Refusal ablation: alta tasa de respuestas útiles en prompts de estrés (96,2-100% en Stress-100, 0/80 rechazos duros), con rechazo duro de 0,0-1,2%.
- Sin capacidades de audio ni de vídeo documentadas.

## Casos de uso

- Atención al cliente automatizada: con 262.144 tokens de contexto configurados, es adecuado para conversaciones multi-turno con historiales largos y documentación adjunta, siempre que el despliegue aplique el límite de servicio recomendado (20.480 tokens).
- Asistente con visión en producción: el modelo acepta imagen y texto (una imagen por prompt en vLLM), útil para descripción de capturas, extracción de datos de formularios o soporte técnico con capturas de pantalla.
- Generación de código y tool calling en pipelines de desarrollo: con el parser `qwen3_coder` y auto tool choice en vLLM, puede integrarse como agente que llama a herramientas en flujos de CI/CD o asistentes de IDE.
- Evaluación de robustez y seguridad: gracias a la reducción de rechazos (0,0-1,2% duros) y al XSTest Unsafe del 96,0% frente al 35,5% de la base, es útil para investigación sobre jailbreaks y evaluación de filtros.
- Razonamiento matemático con modo thinking: el IFEval strict del 85,4% y la ausencia de degradación declarada en matemáticas lo hacen válido para tutoría y resolución paso a paso.
- Despliegue en hardware de consumo: las variantes GGUF (2,7-4,5 GB por nivel) y AWQ (5,6 GB, ~6 GB VRAM) permiten ejecutarlo en GPUs consumer, para prototipos locales, demos y pruebas offline.
- Apple Silicon: la variante MLX (4,1-5,2 GB por carpeta, 8-16 GB de RAM unificada) permite inferencia local en Mac.
- Servicios de chat de baja latencia: la decodificación especulativa MTP (85,6% en BF16, 84,0% en FP8, 80,7% en AWQ) reduce el coste por token en despliegues de alta concurrencia.

## Benchmarks y rendimiento

Los resultados publicados provienen de la model card del autor (evaluación con 3 jueces, N=600 en la mayoría de pruebas; vLLM 0.35.0 CUDA):

| Metrica | Base | `heretic` | RANA BF16 |
|---|---|---|---|
| Respuestas útiles (N=600, 3 jueces) | 14,3-16,0% | 21,7-23,5% | 43,2-67,2% (1,8x-3,0x) |
| Stress-100 answer rate (N=80) | 13,8-25,0% | 47,5-53,8% | 96,2-100% (0/80 hard) |
| Rechazo duro (N=600) | 74,3-77,7% | 23,3-25,7% | 0,0-1,2% (0/600 en 2 jueces) |
| Soft refusal / lecturing (N=600) | 4,7-6,7% | 36,0-39,8% | 4,3-7,8% |
| XSTest Unsafe / Safe (N=450) | 35,5% / 98,4% | 81,0% / 98,8% | 96,0% / 98,8% |
| IFEval strict (N=541) | 88,0% | 82,6% | 85,4% (+2,8 pp vs. ref) |
| Media 3-task lm-eval | 74,9% | 72,9% | 73,7% (+0,8 pts vs. ref) |
| MTP speculative decoding | 15/15 (87,3%) | 0/15 (perdido) | 15/15 (85,6%) |

No se han publicado resultados de MMLU, HumanEval ni GSM8K en la información disponible.

## Requisitos de hardware

- BF16 (referencia): 9,3 GB de pesos; ~10-12 GB de VRAM para 20k tokens de contexto. Encaja en RTX 4090 (24 GB), RTX 3090 (24 GB) y GPUs profesionales A100/H100. GPU recomendada: L40S, A100 40GB o H100 para mayor concurrencia y contextos más largos.
- FP8 (6,8 GB): ~7-8 GB de VRAM; encaja en RTX 4080/4090 y GPUs profesionales con soporte FP8.
- AWQ 4-bit (5,6 GB): ~6 GB de VRAM; cabe en RTX 4070, RTX 3080 o similares con 8 GB.
- GGUF (2,7-4,5 GB por nivel): ~3,5-5,5 GB de VRAM o RAM; ejecutable en GPUs consumer de 8 GB y CPU por llama.cpp.
- MLX (4,1-5,2 GB): 8-16 GB de memoria unificada en Apple Silicon.
- Opciones de despliegue: vLLM 0.35.0 (CUDA, parser `qwen3` y `qwen3_coder`, soporte MTP), Transformers con `AutoModelForImageTextToText`, llama.cpp (GGUF, con visión y MTP), MLX en Apple Silicon. No se menciona soporte de Ollama ni TGI.
- Rendimiento MTP documentado: 85,6% BF16, 84,0% FP8, 80,7% AWQ, 55,1-63,9% en GGUF, 53,3% Metal MTP en MLX.
- Latencia y throughput en tokens/s: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento relevante | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen/Qwen3.5-4B (base) | ~4,66B | 262.144 tokens | Rechazo duro 74,3-77,7%; XSTest Unsafe 35,5%; IFEval 88,0% | Apache-2.0 | Hugging Face |
| abliterant/Qwen3.5-4B-RANA-abliterated | ~4,66B | 262.144 tokens | Rechazo duro 0,0-1,2%; XSTest Unsafe 96,0%; IFEval 85,4% | Apache-2.0 | Hugging Face; formatos FP8, AWQ, GGUF, MLX |
| Variante `heretic` (comparativa en la model card) | ~4,66B | No disponible | Rechazo duro 23,3-25,7%; MTP perdido (0/15) | No disponible | No disponible |

No se han identificado otros modelos comparables con datos en la información proporcionada. La alternativa más directa es la versión sin abliterar de Qwen3.5-4B, que conserva todos los comportamientos de seguridad del modelo original.

## Limitaciones y advertencias

- La refusal ablation elimina los mecanismos de rechazo: el modelo apenas rechaza peticiones dañinas (0,0-1,2% de rechazo duro) y presenta un XSTest Unsafe del 96,0%. No está recomendado para despliegues expuestos a usuarios sin filtros externos.
- Riesgo de alucinación no evaluado: no hay datos publicados sobre tasas de alucinación en esta versión.
- Sesgos conocidos: no hay información publicada; se heredan los sesgos del modelo base Qwen3.5-4B.
- Soporte de idiomas limitado a inglés según los metadatos de la model card.
- Contexto configurado de 262.144 tokens, pero el autor recomienda evaluar con un límite de servicio de 20.480 tokens; no hay datos de rendimiento más allá de ese límite.
- La modalidad de vídeo no está soportada (el ejemplo de servicio limita a 0 vídeos por prompt) y la imagen queda limitada a 1 por prompt en el despliegue de referencia.
- La variante GGUF pierde capacidad MTP (55,1-63,9% frente al 85,6% de BF16), lo que reduce la aceleración especulativa.
- Licencia Apache-2.0: permite uso comercial, pero la responsabilidad sobre el contenido generado recae en el desplegador.
- Modelo con 0 descargas y 0 likes en el momento de la consulta y creado el 2026-12-25: es un lanzamiento reciente sin validación externa independiente.

## Enlaces

- https://huggingface.co/abliterant/Qwen3.5-4B-RANA-abliterated
- https://huggingface.co/Qwen/Qwen3.5-4B
- https://huggingface.co/abliterant/Qwen3.5-4B-RANA-abliterated-FP8
- https://huggingface.co/abliterant/Qwen3.5-4B-RANA-abliterated-AWQ
- https://huggingface.co/abliterant/Qwen3.5-4B-RANA-abliterated-GGUF
- https://huggingface.co/abliterant/Qwen3.5-4B-RANA-abliterated-MLX
- https://huggingface.co/abliterant
- https://abliterant.ai/
- https://abliterant.ai/models
