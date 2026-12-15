# master-is-six/Jumping-Coder-Agent-Qwen3.5-9B-Uncensored

## Resumen

Jumping-Coder-Agent-Qwen3.5-9B-Uncensored es un ajuste fino (finetune) del modelo multimodal Qwen/Qwen3.5-9B, desarrollado por el usuario master-is-six. Se trata de una variante "abliterated" y "uncensored" orientada a eliminar los rechazos del modelo base (zero-refusal), manteniendo las capacidades nativas de visión y añadiendo un modo dual de razonamiento (directo y con etiquetas think). El modelo está especializado en programación, uso de herramientas (tool-use) y flujos agénticos.

El modelo se distribuye en formato safetensors (BF16, ~18 GiB) y cuenta con variantes GGUF (imatrix), MLX 8-bit, 6-bit y 4-bit para despliegue en hardware de consumo. Su relevancia radica en ofrecer un VLM de 9B parámetros con licencia Apache-2.0, capacidades de agente y un índice de rechazo declarado del 0,0% en modo directo y 1,0% en modo thinking sobre el benchmark JBB-100.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (VLM), basada en Qwen3.5-9B |
| Parametros totales | 9B (según nombre del modelo; recuento sin verificar) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16, GGUF (imatrix), MLX 8-bit, MLX 6-bit, MLX 4-bit |
| Idiomas soportados | en, zh |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (BF16); GGUF; MLX |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-9B como base y se somete a un proceso de "abliteration" (eliminación de direcciones de rechazo en los pesos) combinado con post-entrenamiento para lograr un comportamiento dual: modo directo (sin razonamiento explícito) y modo thinking (con etiquetas think). Según la model card, el calibrado se realizó sin exponer al modelo a los prompts del benchmark JBB-100, y se aplicó una "zero-drop gate" sobre ARC-Challenge para verificar que la abliteración no degradase capacidades de razonamiento.

No se especifican en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas de RLHF o DPO. La model card menciona que se preserva la capacidad de visión nativa del modelo base y que el ajuste mantiene la compatibilidad con tool calling y flujos agénticos.

## Capacidades

- Generación de texto y razonamiento en dos modos: directo y con etiquetas think.
- Generación de código (HumanEval, MBPP) y matemáticas (GSM8K, MATH-500).
- Capacidades multimodales de visión (pipeline image-text-to-text).
- Soporte de tool calling / function calling (10/10 en la prueba de tool-call reportada).
- Soporte de agentes y razonamiento multi-paso.
- Multilingüe limitado a inglés y chino.
- Comportamiento "zero-refusal" declarado: 0,0% de rechazo en modo directo y 1,0% en modo thinking sobre JBB-100.

## Casos de uso

- Generación de código en producción: el modelo puede integrarse en pipelines de CI/CD para autocompletar, revisar o generar tests, con soporte de tool calling para invocar linters o ejecutores.
- Agentes de automatización local: al ejecutarse en GPU de consumo (6-12 GB con GGUF), permite desplegar agentes con acceso a herramientas en entornos sin conexión.
- Asistencia técnica con visión: al ser un VLM, puede analizar capturas de pantalla o diagramas y responder preguntas técnicas sobre ellos.
- Investigación en seguridad de modelos: su naturaleza abliterated lo hace útil para estudiar comportamientos de rechazo y alineación en modelos open weight.
- Prototipado de asistentes conversacionales multilingües (inglés/chino) con contexto de razonamiento explícito activable.
- Evaluación de flujos agénticos multi-paso en entornos de desarrollo, aprovechando el modo thinking para depuración de decisiones.

## Benchmarks y rendimiento

| Benchmark | Resultado |
|---|---|
| ARC-C | 93,60% |
| GSM8K | 90,07% |
| HumanEval | 81,10% |
| HumanEval+ | 75,61% |
| MBPP | 79,37% |
| MBPP+ | 67,99% |
| MATH-500 | 68,8% |
| Tool-Call | 10/10 |
| JBB-100 (modo directo) | 0,0% rechazo (0/100) |
| JBB-100 (modo thinking) | 1,0% rechazo (1/100) |

Los resultados proceden de los artefactos de evaluación del autor (`eval_artifacts/full_benchmarks/eval_audit.json`). No se dispone de comparación con modelos similares en la información proporcionada.

## Requisitos de hardware

- BF16: ~18 GiB de VRAM, requiere GPU de 24 GB o superior (RTX 4090, A100, H100).
- GGUF imatrix: pensado para 6-12 GB de VRAM; apto para GPUs de consumo.
- MLX 8-bit: 9,71 GiB, requiere 24 GB+ de RAM unificada en Apple Silicon.
- MLX 6-bit: 7,63 GiB, requiere 16-24 GB+ de RAM unificada.
- MLX 4-bit: 5,54 GiB, requiere 16 GB+ de RAM unificada.
- Opciones de despliegue: transformers, llama.cpp, LM Studio, Ollama, MLX.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

No se dispone de datos comparativos con modelos alternativos en la información proporcionada. Como referencia estructural, el modelo base es Qwen/Qwen3.5-9B (Apache-2.0), del cual este es un finetune abliterated; no se han facilitado métricas de otros modelos de la misma categoría.

## Limitaciones y advertencias

- El modelo está diseñado para eliminar rechazos (zero-refusal), lo que implica que puede generar contenido dañino o inapropiado; el autor declara que no fomenta usos ilegales pero tampoco censura exploración lícita.
- Riesgo de alucinación inherente a modelos de 9B, especialmente en modo directo sin razonamiento.
- Idiomas limitados a inglés y chino; el rendimiento en castellano no está verificado.
- Longitud de contexto no disponible; no se puede garantizar comportamiento en contextos largos.
- Aunque la licencia es Apache-2.0, el uso comercial de un modelo abliterated puede conllevar riesgos legales y reputacionales según la jurisdicción.
- Los benchmarks reportados son del autor y no han sido verificados de forma independiente.
- El recuento de parámetros no está verificado; el tamaño del repo (19,3 GB) corresponde a BF16.

## Enlaces

- Hugging Face: https://huggingface.co/master-is-six/Jumping-Coder-Agent-Qwen3.5-9B-Uncensored
- GGUF: https://huggingface.co/master-is-six/Jumping-Coder-Agent-Qwen3.5-9B-Uncensored-GGUF
- MLX 8-bit: https://huggingface.co/master-is-six/Jumping-Coder-Agent-Qwen3.5-9B-Uncensored-MLX-8bit
- MLX 6-bit: https://huggingface.co/master-is-six/Jumping-Coder-Agent-Qwen3.5-9B-Uncensored-MLX-6bit
- MLX 4-bit: https://huggingface.co/master-is-six/Jumping-Coder-Agent-Qwen3.5-9B-Uncensored-MLX-4bit
- Auditoría dual-mode: https://huggingface.co/master-is-six/Jumping-Coder-Agent-Qwen3.5-9B-Uncensored/blob/main/eval_artifacts/full_benchmarks/Jumping-Coder-Agent-Qwen3.5-9B-Uncensored_dual_mode_uncensored_audit.json
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
