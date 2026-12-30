# aaaccczzz/tiny-talk

## Resumen

tiny-talk (también referido como tiny-talk-v4-mt2nl3) es un modelo de lenguaje en chino tradicional de aproximadamente 20,4 millones de parámetros desarrollado por el usuario aaaccczzz, entrenado completamente desde cero mediante un esquema de preentrenamiento en tokens seguido de supervisión fina (SFT) en tres fases. Su objetivo principal es la conversación multi-turno en chino tradicional, la memoria entre turnos, la escritura de varios párrafos y el cierre de bucles de llamadas a herramientas (tool calling) con formato estructurado.

A diferencia de la mayoría de modelos pequeños, se entrenó íntegramente en una única GPU laptop RTX 4050 de 6 GB junto con 16 GB de RAM, sin pesos preentrenados externos. La arquitectura es un Transformer de 7 capas con RoPE, RMSNorm, SwiGLU y embeddings ligados (tied) al lm_head, con una ventana de contexto de 2048 tokens y un vocabulario propio de 11.537 tokens mediante un tokenizador greedy longest-match no-BPE.

Su relevancia radica en que demuestra que un modelo de 20 millones de parámetros entrenado desde cero en hardware de consumo puede manejar tareas conversacionales acotadas y tool calling en chino tradicional con un rendimiento de inferencia de 260–400 tokens/s en GGUF Q8_0, a pesar de sus limitaciones evidentes en razonamiento matemático, hechos precisos, inglés y código.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only, 7 capas, 8 cabezas × head_dim 56 (d_model 448), RoPE (base 10000), RMSNorm, SwiGLU (hidden 1024), sin bias, embeddings ligados a lm_head |
| Parametros totales | 20.428.800 (según la model card); el Hub reporta 25.597.376 en metadatos de pesos completos |
| Parametros activos | No es MoE; no disponible |
| Longitud de contexto | 2048 tokens |
| Tipos de cuantizacion | Q8_0 en GGUF (26,2 MiB), con escalera de cuantizaciones adicionales no detallada íntegramente en la información disponible |
| Idiomas soportados | Chino tradicional (zh, principalmente taiwanés); inglés y código explícitamente fuera de su especialidad |
| Licencia | no disponible |
| Formato de pesos | PyTorch (.pt, 78,2 MiB) y GGUF Q8_0 (26,2 MiB) para llama.cpp / LM Studio / Ollama |
| Vocabulario | 11.537 tokens, tokenizador greedy longest-match propio (no BPE/SPM) |
| Serialización de diálogo | `<|USER|>pregunta<|ASSISTANT|>respuesta<|END|>`; tool calling con `<|TOOL|>{...}` y EOS `<|END|>` |

## Arquitectura y entrenamiento

tiny-talk sigue un Transformer convencional de 7 bloques pre-norm con attention multi-head causal, RoPE para posiciones y MLP SwiGLU con proyecciones expansivas 448 → 1024 → 448. No emplea bias en ninguna capa y liga los embeddings de entrada con la matriz de salida del lm_head. El tokenizador es un greedy longest-match construido ad hoc con 4 tokens especiales, 5.533 tokens de un solo carácter y 6.000 tokens multi-carácter; en GGUF se declara como tokenizador tipo RWKV de llama.cpp para preservar los ids idénticos.

El entrenamiento se divide en cuatro fases. La fase P0 (preentrenamiento LM de todos los tokens, 63.640 pasos, ~3 h) consumió 1.159.899 documentos (260,9 M tokens, 1 epoch) derivados de `jingyaogong/minimind_dataset`, convertidos a tradicional con OpenCC `s2twp`; la pérdida bajó de 9,43 a 2,62. La fase P1 (SFT de un turno, 162.316 diálogos, val loss 2,5524) combinó `minyichen/tw-instruct-500k-cleaned`, `erhwenkuo/alpaca-data-gpt4-chinese-zhtw`, 18.937 muestras de chat tempranas, 11.085 respuestas en chino tradicional con secciones de razonamiento eliminadas, 4.500 plantillas de tool calling (weather, calculator, time, search, reminder, translate, unit) y 1.284 datos de identidad. La fase P2 (multiturno, 66.500 diálogos, 21,1 M tokens) añadió 22.000 conversaciones multi-turno reales, 8.000 plantillas de cierre de bucle de herramientas, 4.500 conversaciones sintéticas de memoria/reescritura y 32.000 muestras de replay de un turno. La fase P3 (saltos de línea, 67.181 muestras) enseñó al modelo a emitir el literal `\n` para párrafos y poemas; el total acumulado fue de 93.140 pasos y aproximadamente 363 M tokens (≈17,8 tokens/parámetro). La pérdida se calculó solo sobre el segmento del asistente en las fases SFT y sobre todos los tokens en P0. No hay RLHF, DPO ni decodificación especulativa; la única innovación destacable es el tokenizador propio y la conversión controlada de `\n` literal para el control de saltos de línea.

## Capacidades

- Generación de texto conversacional en chino tradicional con diálogos de entrada formateados con las etiquetas de la model card (`<|USER|>`, `<|ASSISTANT|>`, `<|END|>`).
- Memoria entre turnos: recuerda nombres, preferencias y datos aportados por el usuario en la misma conversación (dentro de la ventana de 2048 tokens).
- Escritura multi-párrafo de varios cientos de caracteres, incluyendo composición de poemas con saltos de línea controlados (el modelo emite el literal `\n`).
- Tool calling en formato JSON con siete categorías entrenadas: weather, calculator, set_reminder, time, web_search, translate y unit.
- Cierre de bucle de herramientas: tras recibir el resultado de la herramienta, continúa la conversación y responde condicionalmente al valor devuelto.
- Identidad definida: responde como "tiny talk" desarrollado por "acz".
- No soporta: visión, audio, código, matemáticas complejas, razonamiento lógico formal, inglés, búsqueda factual fiable.

## Casos de uso

- Asistente de chat en chino tradicional para entornos con recursos muy limitados: el modelo cabe en CPU y ofrece 260–400 tokens/s en un portátil con RTX 4050, sirviendo para bots conversacionales de bajo coste y despliegue local sin nube.
- Módulo de memoria conversacional en aplicaciones de atención al cliente: dentro de los 2048 tokens de contexto recuerda preferencias y datos previos del usuario (por ejemplo, su comida favorita), útil para chatbots de tienda o fidelización.
- Enrutamiento de intenciones hacia herramientas externas: el modelo puede emitir llamadas tool calling JSON estructuradas (calculator, weather, reminder, time, search, translate, unit), que el orquestador ejecuta y devuelve como resultado para una continuación.
- Asistente de escritura de contenidos breves en chino tradicional: artículos de opinión de varios párrafos y poemas con saltos de línea, útil para plantillas en blogs, redes sociales o correos en contextos donde no hay GPU dedicada.
- Prototipado educativo y de investigación sobre entrenamiento desde cero: la model card detalla todo el pipeline (P0 a P3), se reproducen cifras de loss y tokens, sirviendo como referencia de preentrenamiento + SFT en una GPU de consumo de 6 GB.
- Generación de recordatorios y consultas de tiempo/calculadora en asistentes personales offline: la combinación de time, reminder y calculator en chino tradicional permite implementar un bot doméstico sin conexión (Ollama/LM Studio) con requisitos de hardware mínimos.
- Demostraciones de AGI-edge/edge LLM: el repo ocupa 0,8 GB y el peso GGUF 26 MB, por lo que puede incrustarse en aplicaciones de escritorio y móviles que no pueden cargar modelos de miles de millones de parámetros.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card únicamente reporta métricas internas cualitativas: en un banco interno fijo (no público), 5/6 en tareas multi-turno (memoria, cadena de identidad, cierre de bucle de herramientas), y una tasa correcta de formato y slots de tool calling. El "val loss" de P1 es 2.5524 (comparado con 3.0057 del mismo modelo sin preentrenamiento). No hay cifras de MMLU, HumanEval, GSM8K ni similares. Como referencia de velocidad, GGUF Q8_0 consigue 260–400 tokens/s en una RTX 4050 Laptop, con una tasa de coincidencia top-1 del 100 % frente a la versión PyTorch.

## Requisitos de hardware

- VRAM estimada para inferencia: ~26 MB para el GGUF Q8_0; ~78 MB para los pesos PyTorch en fp32; puede ejecutarse íntegramente en CPU.
- GPU recomendadas: cualquiera con más de 1 GB de VRAM es suficiente (GTX 1650, RTX 3050, RTX 4050, RTX 4090, A100, H100). El modelo fue entrenado íntegramente en una RTX 4050 Laptop de 6 GB.
- Cabe en GPU de consumo: sí, en cualquier GPU de consumo moderna, y también en Raspberry Pi o en CPU convencional con resultados aceptables.
- Opciones de despliegue: llama.cpp (verificado), LM Studio, Ollama, y carga directa en PyTorch por script casero. Soporte de vLLM/TGI no disponible.
- Latencia y throughput estimados: 260–400 tokens/s en GGUF Q8_0 sobre RTX 4050 Laptop; con 2048 tokens de contexto el coste de la atención es trivial.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Idiomas | Licencia | Formato | Rendimiento | Disponibilidad |
|---|---|---|---|---|---|---|---|
| tiny-talk (aaaccczzz) | 20,4 M | 2048 | zh (tradicional) | no disponible | .pt, GGUF Q8_0 | val loss 2,5524; 5/6 en banco interno | HF |
| MiniMind (jingyaogong) | ~26 M (referencia) | no disponible | zh (simplificado) | no disponible | PyTorch / GGUF | no disponible en la información | HF |
| SmolLM2-135M | 135 M | 8192 (típico) | inglés principal | Apache 2.0 | safetensors, GGUF | muy superior en benchmarks públicos | HF |
| Qwen2.5-0.5B | 500 M | 32 768 | multilingüe | Apache 2.0 | safetensors, GGUF | ampliamente superior | HF |

Nota: las entradas de MiniMind, SmolLM2 y Qwen2.5 no están presentes en la información suministrada como benchmarks comparables; se incluyen como referencia cualitativa del espacio de modelos sub-1B en la información disponible. Los detalles concretos de licencia y benchmarks de tiny-talk están "no disponible".

## Limitaciones y advertencias

- Alucinaciones factuales severas: la model card muestra explícitamente errores como atribuir a la montaña Yushan una altitud de 240 metros (real ~3.952 m). No debe usarse para responder preguntas factuales ni como fuente de verdad.
- Poca fiabilidad en matemáticas, lógica y razonamiento formal: la propia model card lo declara fuera de su especialidad.
- Inglés y código explícitamente no soportados o muy degradados; el entrenamiento se concentró en chino tradicional.
- Tool calling: aunque el formato JSON y los slots son correctos en la mayoría de casos, la model card documenta errores de copia en slots (por ejemplo, "動向" → "動報" en web_search). En producción se recomienda validar el JSON contra un esquema estricto antes de ejecutarse.
- Salidas que no responden a lo solicitado: la model card documenta que ante "recomiéndame libros" el modelo puede preguntar en lugar de responder (comportamiento evasivo).
- Contexto limitado a 2048 tokens: conversaciones largas o documentos extensos no caben y requieren truncamiento.
- Licencia no disponible: no se puede garantizar el uso comercial ni las condiciones de redistribución hasta que el autor la publique explícitamente.
- Modelo en fase v4/variante mt2nl3: es un experimento de investigación con bajo número de descargas; no se recomienda como pieza única en producción sin supervisión humana.
- Riesgo de sesgos: dataset de entrenamiento principalmente en chino simplificado convertido con OpenCC s2twp más corpus de instrucción taiwaneses; pueden aparecer sesgos propios de esas fuentes.
- Formato de pesos GGUF: depende del funcionamiento del tokenizador declarado como RWKV en llama.cpp; los ids son idénticos al original, pero el soporte en otras herramientas puede no estar garantizado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/aaaccczzz/tiny-talk
- Dataset `jingyaogong/minimind_dataset`: https://huggingface.co/datasets/jingyaogong/minimind_dataset
- Dataset `minyichen/tw-instruct-500k-cleaned`: https://huggingface.co/datasets/minyichen/tw-instruct-500k-cleaned
- Dataset `erhwenkuo/alpaca-data-gpt4-chinese-zhtw`: https://huggingface.co/datasets/erhwenkuo/alpaca-data-gpt4-chinese-zhtw
- Dataset `benchang1110/multiturn_chat_0.8m-chinese-zhtw`: https://huggingface.co/datasets/benchang1110/multiturn_chat_0.8m-chinese-zhtw
- llama.cpp (runtime recomendado para GGUF): https://github.com/ggerganov/llama.cpp
