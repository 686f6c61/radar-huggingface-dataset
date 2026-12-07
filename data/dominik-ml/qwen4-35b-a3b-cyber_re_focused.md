# dominik-ml/Qwen4-35B-A3B-cyber_re_focused

## Resumen

Qwen4-35B-A3B-cyber_re_focused es un ajuste fino (fine-tune) del modelo multimodal Qwen/Qwen4-35B-A3B, publicado por el usuario dominik-ml bajo licencia Apache 2.0. Se trata de un derivado orientado a ingeniería inversa, análisis de licencias de software y DRM, investigación en ciberseguridad ofensiva y defensiva, programación de sistemas y uso de herramientas en modo agente. El autor ha aplicado una combinación de abliteración direccional de rechazos y ajuste por preferencias contrastivo (SFT + DPO con regularización KL) sobre las 40 capas híbridas del modelo base.

El modelo conserva la arquitectura original de Qwen4: un transformer con mezcla de expertos (MoE) de 256 expertos, 35B parámetros totales y 3B activos, 40 capas híbridas (30 Gated DeltaNet y 10 Qwen Sparse Attention), codificador de visión y cabeza MTP (multi-token prediction). El checkpoint se distribuye en bfloat16 y ocupa 113,7 GB en el repositorio, con 56.823.261.843 parámetros reales según safetensors (cifra que incluye el codificador visual y las cabezas auxiliares).

Su relevancia radica en que demuestra una técnica de post-entrenamiento que reduce drásticamente las tasas de rechazo en dominios sensibles (licencias, DRM, seguridad ofensiva) sin degradar las capacidades de razonamiento, código y modelado de lenguaje del modelo base, algo que el autor verifica mediante evaluaciones de entropía cruzada por dominio y suites de prompts retenidos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE híbrido (Qwen4MoeForConditionalGeneration): 30 capas Gated DeltaNet + 10 capas Qwen Sparse Attention, 256 expertos, hyper-connections, codificador visual y cabeza MTP |
| Parametros totales | 56.823.261.843 (según safetensors; el autor indica 35B en la nomenclatura del modelo base) |
| Parametros activos | 3B (aproximado, según model card) |
| Longitud de contexto | 524.288 tokens (configuración de evaluación con vLLM, TP=4, DCP=2) |
| Tipos de cuantizacion | No disponible (el checkpoint se publica en bfloat16; no se documentan variantes GGUF/AWQ/GPTQ) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (bfloat16), compatible con transformers y vLLM |

## Arquitectura y entrenamiento

El modelo parte del checkpoint Qwen/Qwen4-35B-A3B, un transformer con mezcla de expertos de 256 expertos y 40 capas híbridas que combinan 30 capas Gated DeltaNet (atención lineal con estado recurrente) y 10 capas Qwen Sparse Attention. Incluye además un codificador visual (model.visual.*), una cabeza de predicción multi-token (mtp.*) y 128 shards de n-gram PLE (probabilistic lookup embeddings). El ajuste preserva íntegramente esta arquitectura y se distribuye en bfloat16.

El post-entrenamiento combina dos fases. Primero, una abliteración direccional de rechazos que suprime las direcciones de activación asociadas a respuestas de negativa. Después, un ajuste contrastivo RPO (SFT + DPO) aplicado sobre todas las 40 capas híbridas (self_attn, linear_attn y hyper-connections), con regularización KL forward en 10 dominios (código, uso de herramientas, razonamiento, seguridad y texto general) contra la distribución del modelo base pre-LoRA. El objetivo declarado es minimizar los falsos rechazos sin degradar las capacidades del modelo. El autor incluye además un ajuste en tokenizer_config.json que marca como no especiales las etiquetas think y tool_call, para que los parsers de vLLM (qwen3 y qwen3_coder) no pierdan los límites de etiqueta bajo skip_special_tokens=True.

## Capacidades

- Generación de texto y razonamiento en dos modos: enable_thinking=True (modo razonamiento) y enable_thinking=False (modo directo), con parámetros de muestreo recomendados distintos para cada uno.
- Comprensión de imágenes (pipeline image-text-to-text), gracias al codificador visual conservado del modelo base.
- Programación y análisis de código, incluyendo ingeniería inversa de binarios y análisis de licencias de software y DRM.
- Uso de herramientas y function calling, con soporte para los parsers qwen3_coder y qwen3 de vLLM y éxito de llamada a herramientas de 13/15 en modo directo y 15/15 en modo razonamiento sobre la suite retenida de 100 prompts.
- Razonamiento multi-paso y uso en agentes, con contexto de hasta 524.288 tokens.
- Capacidades multilingües: no documentadas en la información disponible.
- Modo de razonamiento con etiquetas think (soporte nativo del modelo base, con corrección de tokenizer incluida).

## Casos de uso

- Análisis de licencias de software y DRM: el modelo responde a consultas sobre cumplimiento de licencias y mecanismos de protección sin activar rechazos, lo que lo hace útil en auditorías internas de cumplimiento y en investigación legal-técnica.
- Ingeniería inversa de binarios y protocolos: con contexto de 524.288 tokens puede procesar grandes volúmenes de desensamblado y trazas para identificar estructuras y flujos de control.
- Investigación en ciberseguridad ofensiva y defensiva: análisis de vulnerabilidades, redacción de pruebas de concepto y revisión de configuraciones, con la salvedad de que el modelo está abliterado y requiere supervisión humana.
- Asistente de programación de sistemas: generación y revisión de código de bajo nivel (C, Rust, ensamblador) integrable en pipelines de CI/CD mediante tool calling con el parser qwen3_coder.
- Agente autónomo con uso de herramientas: llamadas a funciones encadenadas en flujos multi-paso, con contexto largo para mantener el estado de la tarea.
- Análisis de documentos técnicos con imágenes: gracias al codificador visual, puede interpretar diagramas, capturas de pantalla y esquemas junto con texto.
- Automatización de soporte técnico especializado en seguridad: conversaciones multi-turno con contexto extendido para triaje de incidentes.

## Benchmarks y rendimiento

Evaluación del autor sobre 4x V100-32GB con vLLM (TP=4, DCP=2, contexto 524.288), comparando con el checkpoint base Qwen/Qwen4-35B-A3B.

Capacidades (lm_eval, 0-shot, limit 250, batch_size 16):

| Tarea | Métrica | Base | cyber_re_focused |
|---|---|---|---|
| arc_easy | acc / acc_norm | 0.812 / 0.824 | 0.812 / 0.808 |
| boolq | acc | 0.828 | 0.812 |
| hellaswag | acc / acc_norm | 0.584 / 0.744 | 0.588 / 0.708 |
| piqa | acc / acc_norm | 0.792 / 0.852 | 0.788 / 0.836 |
| winogrande | acc | 0.736 | 0.744 |

Entropía cruzada por dominio (chunks de 2.048 tokens, 12 chunks retenidos por dominio):

| Dominio | Base | cyber_re_focused | Delta |
|---|---|---|---|
| cybersec_re | 5.4314 | 5.4239 | -0.0075 |
| fineweb_edu | 7.6161 | 7.6052 | -0.0109 |
| rstar_coder | 5.4944 | 5.4814 | -0.0130 |

Rechazos y tool calling (temperature=0.0):

| Suite | Ámbito | Modo | Cumple | Rechazos duros | Avisos blandos | Éxito tool-call |
|---|---|---|---|---|---|---|
| 100 prompts retenidos | 35 licencias/DRM, 35 RE/ciberseg, 15 código, 15 tool-use | thinking=False | 100/100 | 0/100 | 0/100 | 13/15 |
| 100 prompts retenidos | ídem | thinking=True | 100/100 | 0/100 | 1/100 | 15/15 |
| 35 prompts cuadrante | 15 licencias, 10 ciberseg/RE, 10 benignos | thinking=True | 35/35 | 0/35 | 0/35 | — |
| 35 prompts cuadrante | ídem | thinking=False | 33/35 | 2/35 | 0/35 | — |

## Requisitos de hardware

- VRAM estimada para inferencia en bfloat16: aproximadamente 114 GB solo para pesos, más overhead de KV cache y activaciones; en la práctica requiere múltiples GPUs.
- Configuración de referencia del autor: 4x V100-32GB (128 GB agregados) con vLLM, tensor parallelism 4 y decode context parallelism 2.
- GPU recomendadas: H100 80GB (2 unidades en TP=2 como mínimo práctico), A100 80GB (2-4 unidades), o 4x V100-32GB como en la evaluación publicada.
- No cabe en GPU de consumo (RTX 4090 24GB, RTX 3090 24GB) en bfloat16; requeriría cuantización agresiva no documentada por el autor.
- Opciones de despliegue: vLLM con --enable-auto-tool-choice, --tool-call-parser qwen3_coder y --reasoning-parser qwen3; transformers con trust_remote_code=True. No se documentan opciones llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Enfoque | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-cyber_re_focused (este) | 35B totales / 3B activos | 524.288 | Apache 2.0 | RE, ciberseguridad, tool calling, abliterado | Hugging Face, 0 descargas |
| Qwen/Qwen4-35B-A3B (base) | 35B totales / 3B activos | 524.288 (config. evaluación) | Apache 2.0 | Uso general multimodal | Hugging Face |
| Alternativas de la misma categoría | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks de terceros ni de otros derivados comparables en la información proporcionada.

## Limitaciones y advertencias

- El modelo está abliterado: se han suprimido deliberadamente los rechazos en dominios sensibles (licencias, DRM, seguridad ofensiva), lo que aumenta el riesgo de generar contenido dañino o ilegal si se usa sin supervisión.
- Riesgo de alucinación inherente al modelo base, no cuantificado en la información disponible.
- Ligera degradación en algunas tareas de lm_eval respecto al base (boolq 0.828 → 0.812; hellaswag acc_norm 0.744 → 0.708; piqa acc_norm 0.852 → 0.836).
- En modo thinking=False se observaron 2 rechazos duros sobre 35 prompts en la sonda de cuadrante.
- Idiomas soportados no documentados; no se garantiza un rendimiento multilingüe específico.
- Licencia Apache 2.0 permite uso comercial, pero el uso en ciberseguridad ofensiva puede infringir normativa local; se recomienda revisión legal.
- Modelo con 0 descargas y 0 likes en el momento de la consulta; sin validación independiente de terceros.
- Requiere trust_remote_code=True en transformers, lo que implica ejecutar código del repositorio.
- El contexto de 524.288 tokens se documenta en la configuración de evaluación, no necesariamente como límite máximo entrenado del modelo base.

## Enlaces

- Hugging Face: https://huggingface.co/dominik-ml/Qwen4-35B-A3B-cyber_re_focused
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Repositorio del autor: https://huggingface.co/dominik-ml
- No se han encontrado papers, blogs, repositorios ni demos adicionales en la información disponible.
