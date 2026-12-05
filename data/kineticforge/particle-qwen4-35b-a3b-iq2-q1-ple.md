# kineticforge/Particle-Qwen4-35B-A3B-IQ2-Q1-PLE

## Resumen

Particle-Qwen4-35B-A3B-IQ2-Q1-PLE es una cuantizacion experimental del modelo Qwen4-35B-A3B publicada por kineticforge. No se trata de un modelo nuevo entrenado desde cero, sino de una recomposicion del cuerpo GGUF IQ2_M publicado por Unsloth, en la que se sustituye la tabla de embeddings por capa (PLE, per-layer embedding) por una version nativa cuantizada a Q1_0. El objetivo es reducir el peso en disco y en VRAM de un despliegue de Qwen4 de 35B (MoE con 3B activos) para que quepa en GPUs de consumo alto, como una RTX 5090.

El resultado son 17,97 GB en disco, un 49% menos que el build Q4_K_M publico, con un pico de unos 17 GiB de VRAM en una RTX 5090 durante pruebas con contexto de 65.536 tokens. El cuerpo principal (15,09 GB) permanece alojado en Unsloth y se descarga aparte; este repositorio solo aporta la tabla PLE en Q1_0 (2,88 GB) y los checksums.

La relevancia es practica: demuestra que es posible mantener buena parte de la calidad de un Q4 en un tamano cercano a IQ2_M mediante una cuantizacion agresiva selectiva de la PLE, usando llama.cpp estandar con el flag `--ple`. Es un artefacto experimental, sin entrenamiento adicional, orientado a despliegues de texto en Linux con CUDA.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (transformer), heredada de Qwen4-35B-A3B |
| Parametros totales | 20.480.458.752 (~20,5B segun safetensors del repo base) |
| Parametros activos | no disponible (el nombre indica 3B activos, pero no se confirma en la informacion) |
| Longitud de contexto | 65.536 tokens configurados en los benchmarks |
| Tipos de cuantizacion | Cuerpo IQ2_M (heredado de Unsloth) + PLE en Q1_0 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp) |
| Tamano en disco | 17,97 GB total (15,09 GB cuerpo + 2,88 GB PLE) |
| Pico de VRAM (RTX 5090) | ~17 GiB con contexto de 65.536 tokens |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura del Qwen4-35B-A3B, un transformer con mezcla de expertos (MoE). Este repositorio no entrena ni ajusta pesos: el cuerpo GGUF es byte a byte el del release fijado de Unsloth (UD-IQ2_M), y la unica modificacion es la cuantizacion de la tabla de embeddings por capa (PLE) a Q1_0, que almacena signos con escalas de bloque en FP16. No hay actualizaciones de entrenamiento, RLHF ni DPO en este artefacto.

La innovacion tecnica es el uso del parametro `--ple` de llama.cpp para sustituir la tabla PLE original por la version Q1_0, manteniendo el resto del cuerpo en IQ2_M. El despliegue de referencia coloca la PLE en CPU (`-ot per_layer_token_embd=CPU`), activa `--lazy-mode`, `--fit` con objetivo de 4096, atencion flash (`-fa on`) y plantilla Jinja con `reasoning_effort: high` y `preserve_thinking: true`. El build probado es llama.cpp b12977 CUDA.

## Capacidades

- Generacion de texto y razonamiento: el modelo base soporta modo de pensamiento alto (high thinking), activado en los benchmarks mediante la plantilla de chat.
- Razonamiento matematico basico y de varios pasos: se valido con preguntas tipo MMLU-Pro.
- Seguimiento de instrucciones: se evaluo con un subconjunto de 50 prompts IFEval en modo sin thinking.
- Codigo: capacidad heredada del modelo base; no validada especificamente en este build.
- Tool calling / function calling: no validado en este build segun la model card.
- Vision: no validada en este build.
- Capacidades de agente y multi-step: no validadas; la model card solo menciona el modo thinking.
- Multilingue: no disponible; los idiomas no estan declarados.
- Decodificacion especulativa: opcional mediante `--spec-type draft-mtp --spec-draft-n-max 3`, usando el cabezal draft embebido (solo para experimentos de velocidad).

## Casos de uso

- Despliegue en GPU de consumo con VRAM limitada: con ~17 GiB de pico en una RTX 5090 y contexto de 65.536 tokens, permite servir un Qwen4 de 35B en una unica GPU consumer de gama alta, donde el Q4_K_M (~25 GiB) no cabria con holgura.
- Evaluacion comparativa de cuantizaciones: util para investigadores que quieran medir la perdida de calidad de IQ2_M + PLE Q1_0 frente a Q4_K_M e IQ1_S en paneles MMLU-Pro e IFEval, con los scripts y checksums incluidos.
- Razonamiento con contexto largo en local: el contexto configurado de 65.536 tokens permite tareas de resumen o analisis de documentos extensos en una estacion de trabajo con una sola GPU.
- Servicio de chat compatible con OpenAI: el ejemplo usa `llama-server` con endpoint `/v1/chat/completions`, lo que facilita integrarlo en aplicaciones existentes que ya consumen la API de OpenAI.
- Prototipado de asistentes con modo thinking: la plantilla Jinja con `reasoning_effort: high` y `preserve_thinking` permite probar flujos de razonamiento explicito antes de invertir en hardware mayor.
- Experimentos de decodificacion especulativa: el cabezal MTP embebido permite medir ganancias de velocidad con `--spec-type draft-mtp` sin cambiar de modelo, util para optimizar throughput en produccion.

## Benchmarks y rendimiento

Resultados publicados en la model card (una semilla de generacion por panel):

| Prueba | Particle | Q4_K_M publico | Control compacto |
|---|---:|---:|---:|
| MMLU-Pro panel A (50 preguntas) | 38/50 | 39/50 | 40/50 (IQ2_M) |
| MMLU-Pro panel B (50 preguntas distintas) | 46/50 | 42/50 | 44/50 (IQ1_S) |
| IFEval (50 prompts, sin thinking) | 40/50 | 38/50 | 39/50 (IQ1_S) |

Datos de despliegue y eficiencia:

| Metrica | Particle | Referencia |
|---|---:|---:|
| Tamano en disco | 17,97 GB | Q4_K_M: ~35 GB (49% mayor) |
| Pico de VRAM (RTX 5090, 65.536 ctx) | ~17 GiB | Q4: ~25 GiB |
| Tiempo por respuesta correcta (panel B) | 28% menos que IQ1_S | IQ1_S como referencia |
| Tamano vs IQ1_S (panel B) | 15,5% menor en disco | — |

Segun la model card, Q4 fue mas rapido por respuesta correcta en ambos paneles MMLU-Pro. No se publican resultados de HumanEval, GSM8K ni otros benchmarks estandar en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: ~17 GiB en RTX 5090 con contexto de 65.536 tokens y PLE en CPU. El Q4_K_M comparable pico ~25 GiB.
- GPU recomendadas: RTX 5090 (validada). Otras GPU con >=24 GB de VRAM son candidatas razonables, pero no estan validadas en la model card.
- GPU consumer: si cabe en RTX 5090; el ajuste en Mac de 16 GB queda explicitamente sin validar.
- Almacenamiento: 17,97 GB en disco para el despliegue completo (cuerpo 15,09 GB + PLE 2,88 GB).
- Opciones de despliegue: llama.cpp b12977 build CUDA con `llama-server` y flag `--ple`. No se mencionan vLLM, TGI, Ollama ni MLX como soportados para este build.
- Latencia y throughput: no se publican cifras absolutas de tokens/s; solo comparativas relativas (Q4 mas rapido por respuesta correcta; Particle 28% menos tiempo por respuesta correcta que IQ1_S en el panel B).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Calidad (MMLU-Pro A/B) | Tamano en disco | Licencia |
|---|---|---:|---|---:|---|
| Particle-Qwen4-35B-A3B-IQ2-Q1-PLE | ~20,5B (MoE) | 65.536 | 38/50 · 46/50 | 17,97 GB | Apache 2.0 |
| Qwen4-35B-A3B Q4_K_M (publico) | ~20,5B (MoE) | 65.536 (configurado) | 39/50 · 42/50 | ~35 GB | Apache 2.0 |
| Qwen4-35B-A3B IQ2_M (Unsloth, control) | ~20,5B (MoE) | 65.536 (configurado) | 40/50 · no evaluado en B | no disponible | Apache 2.0 |
| Qwen4-35B-A3B IQ1_S (control) | ~20,5B (MoE) | 65.536 (configurado) | no evaluado en A · 44/50 | no disponible | Apache 2.0 |

La comparativa se limita a variantes de cuantizacion del mismo modelo base, que es lo que documenta la model card. No se aportan datos frente a otros modelos de la misma categoria.

## Limitaciones y advertencias

- Artefacto experimental: evaluado solo en Linux CUDA; vision, tools, MLX y ajuste en Mac de 16 GB quedan sin validar.
- El cuerpo no se aloja en este repositorio: hay que descargar el primer shard exacto de Unsloth (revision fijada) y verificar los SHA256; sin ese paso el despliegue no funciona.
- Requiere una version concreta de llama.cpp (b12977) y el flag `--ple`; no es compatible con runtimes que no soporten sustitucion de PLE.
- Los benchmarks usan paneles pequenos (50 preguntas) y una sola semilla de generacion por panel; la varianza puede ser alta y las diferencias de 1-4 puntos no son concluyentes.
- Q4_K_M fue mas rapido por respuesta correcta en ambos paneles; Particle prioriza memoria y disco sobre velocidad.
- Riesgo de alucinacion y sesgos: heredados del modelo base; no se documentan evaluaciones de sesgo ni de seguridad en este build.
- Idiomas soportados no declarados; no se garantiza cobertura multilingue mas alla de la del modelo base.
- Licencia Apache 2.0 permite uso comercial, pero conviene revisar LICENSE y NOTICE del repositorio y las condiciones del modelo base y del cuerpo de Unsloth.
- La model card y el informe de benchmarks fueron generados por un agente de IA a partir de resultados registrados, lo que anade un riesgo de error de transcripcion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/kineticforge/Particle-Qwen4-35B-A3B-IQ2-Q1-PLE
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Cuerpo GGUF de Unsloth: https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF
- Release de llama.cpp b12977: https://github.com/ggml-org/llama.cpp/releases/tag/b12977
- Repositorio de llama.cpp: https://github.com/ggml-org/llama.cpp
- Guia de CLI de Hugging Face: https://huggingface.co/docs/huggingface_hub/en/guides/cli
- Benchmarks y limitaciones (BENCHMARKS.md): no disponible como URL publica en la informacion proporcionada
- Resumen divulgativo (SOCIAL.md): no disponible como URL publica en la informacion proporcionada
