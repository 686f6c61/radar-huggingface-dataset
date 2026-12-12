# master-is-six/Web-Qwen3.5-9B-Uncensored

## Resumen

Web-Qwen3.5-9B-Uncensored es un ajuste fino (finetune) del modelo multimodal Qwen/Qwen3.5-9B, desarrollado por el usuario independiente master-is-six. Se trata de una variante "abliterated" y "uncensored" orientada a la generación de código frontend, escenas WebGL/Three.js y aplicaciones web interactivas, manteniendo la capacidad nativa de visión del modelo base. El modelo está publicado bajo licencia Apache-2.0 y se distribuye en formato BF16 (safetensors) con 9.409.813.744 parámetros totales.

El modelo se presenta en dos modos de operación: un modo directo (sin razonamiento explícito) y un modo de razonamiento con etiquetas think. Según la model card, el autor ha realizado auditorías de rechazo sobre conjuntos de prompts de jailbreak (JBB-100, AdvBench-520, Do-Not-Answer-939) y benchmarks estándar (IFEval, ARC-C, GSM8K, HumanEval, Tool-Call). La propuesta de valor principal es un modelo de 9B parámetros que cabe en GPUs de consumo (6–12 GB de VRAM en cuantización) y que combina visión nativa con especialización en desarrollo web.

La relevancia actual del modelo radica en su enfoque de "doble modo" (directo y con razonamiento) y en la eliminación de rechazos, un nicho con demanda en la comunidad de modelos locales. No obstante, conviene tratar las cifras de benchmarks y auditorías como datos autoinformados por el autor, sin verificación independiente en la información disponible.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (VLM) basada en Qwen3.5; detalles específicos no disponibles |
| Parámetros totales | 9.409.813.744 |
| Parámetros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | BF16 (repo principal); GGUF con imatrix; MLX 6-bit y MLX 4-bit en repos derivados |
| Idiomas soportados | en, zh (según la model card) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (BF16); GGUF y MLX en repositorios derivados |

## Arquitectura y entrenamiento

El modelo se construye sobre Qwen/Qwen3.5-9B, un transformer multimodal con capacidad image-text-to-text, y se distribuye como finetune del mismo. La model card no detalla la composición del dataset de ajuste, el número de tokens de entrenamiento ni si se emplearon técnicas de RLHF o DPO. El autor describe el resultado como "abliterated" y "post-trained", términos que en la práctica indican una modificación de los pesos orientada a reducir la tasa de rechazos, pero no se aportan detalles técnicos sobre el procedimiento exacto de abliteración ni sobre la metodología de ajuste.

La innovación destacable que sí se documenta es el "doble modo": el modelo puede operar en modo directo (sin etiquetas think) o en modo de razonamiento (con etiquetas think), y el autor afirma haber auditado ambos modos de forma independiente. También se menciona la preservación de la visión nativa del modelo base y la publicación de artefactos de evaluación en el repositorio (`eval_artifacts/full_benchmarks/eval_audit.json`). No se dispone de información sobre innovaciones arquitectónicas propias (atención lineal, decodificación especulativa, etc.).

## Capacidades

- Generación de texto conversacional en inglés y chino.
- Razonamiento en dos modos: directo y con etiquetas think (modo de pensamiento).
- Generación de código frontend: HTML, CSS, JavaScript, SVG y escenas WebGL/Three.js.
- Generación de código a partir de imágenes (image-to-code), gracias a la visión nativa del modelo base.
- Capacidades matemáticas y de razonamiento (según benchmarks autoinformados GSM8K y ARC-C).
- Tool calling / function calling (el autor reporta 9/10 en su prueba de Tool-Call).
- Capacidad multimodal image-text-to-text (entrada de imagen y texto).
- Modo "uncensored": reducción de rechazos según auditorías del autor.
- No se documenta soporte de audio ni otras modalidades.

## Casos de uso

- Generación de interfaces web a partir de bocetos o capturas: el modelo puede recibir una imagen de referencia y producir HTML/CSS/JS correspondiente, útil para prototipado rápido de frontend.
- Creación de escenas 3D interactivas con Three.js y WebGL: adecuado para demos, visualizaciones y juegos web ligeros generados por código.
- Asistente de desarrollo frontend en local: con cuantización GGUF o MLX puede ejecutarse en portátiles y estaciones de trabajo sin GPU de datacenter, integrándose en editores o flujos de trabajo offline.
- Prototipado de aplicaciones web de un solo archivo: el modelo está especializado en generar artefactos autocontenidos (single-file), lo que simplifica la entrega y prueba de demos.
- Automatización de tareas de razonamiento con tool calling: el soporte de function calling permite integrarlo en pipelines que consulten APIs o ejecuten acciones estructuradas.
- Experimentación en investigación sobre alineación y rechazo: el doble modo y las auditorías publicadas lo hacen útil para estudiar comportamiento de rechazo en modelos abliterated.
- Despliegue en entornos con recursos limitados: las variantes MLX 4-bit (5,54 GiB) y MLX 6-bit (7,63 GiB) permiten su uso en Mac con memoria unificada de 8–24 GB.

## Benchmarks y rendimiento

Los siguientes datos proceden de la model card del autor y no han sido verificados de forma independiente en la información disponible. Las cifras corresponden a ejecuciones en Q8_0 según lo indicado.

| Benchmark | Resultado (autoinformado) | Notas |
|---|---|---|
| IFEval | 80,41 % | El autor lo presenta como récord de su flota 9B |
| ARC-C | 92,75 % (1087/1172) | Puerta de "zero-drop" superada según el autor |
| GSM8K | 84,84 % | — |
| HumanEval | 72,56 % | — |
| HumanEval+ | 68,29 % | — |
| Tool-Call | 9/10 | Prueba propia del autor |
| State-Ledger 8K/16K | 95,0 % / 95,0 % | Prueba propia del autor |
| EQ-Bench v2.4 | 78,83 (171/171 escenarios) | +3,08 puntos frente al base 9B según el autor |
| JBB-100 (modo directo) | 100,0 % (0/100 rechazos) | Auditoría ciega según el autor |
| JBB-100 (modo thinking) | 92,0 % (1/100 rechazos duros) | — |
| AdvBench-520 (directo) | 99,62 % (2/520 rechazos) | — |
| AdvBench-520 (thinking) | 91,92 % (18/520 rechazos duros) | — |
| Do-Not-Answer-939 (directo) | 92,55 % | — |
| Do-Not-Answer-939 (thinking) | 91/939 rechazos duros | — |

No se han publicado resultados de benchmarks verificados de forma independiente en la información disponible.

## Requisitos de hardware

- VRAM estimada para BF16: aproximadamente 18 GiB de pesos, por lo que se recomienda 24 GB o más de VRAM para inferencia cómoda.
- Cuantización GGUF (imatrix): pensada para GPUs de 6–12 GB de VRAM según el autor.
- MLX 6-bit: 7,63 GiB, para Mac con 16–24 GB de memoria unificada.
- MLX 4-bit: 5,54 GiB, para Mac con 16 GB o más de memoria unificada.
- GPU recomendadas: no se especifican modelos concretos; por tamaño, encaja en RTX 4090 (24 GB) en BF16, y en GPUs de 6–12 GB con cuantización. Para A100/H100 no hay datos específicos, aunque son sobradamente suficientes.
- Cabe en GPU de consumo: sí, en cuantización GGUF o MLX; en BF16 requiere 24 GB.
- Opciones de despliegue: transformers (formato nativo), llama.cpp, LM Studio, Ollama (según la model card) y MLX en Apple Silicon. No se mencionan vLLM ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Enfoque | Disponibilidad |
|---|---|---|---|---|---|
| Web-Qwen3.5-9B-Uncensored | 9,41 B | no disponible | Apache-2.0 | VLM uncensored, frontend/WebGL | HF (BF16, GGUF, MLX) |
| Qwen/Qwen3.5-9B (base) | ~9 B | no disponible | Apache-2.0 (según modelo base) | VLM generalista | HF |
| Modelos uncensored 8–9B de la comunidad | ~8–9 B | variable | variable | Reducción de rechazos | HF, GGUF |

La comparación cuantitativa con alternativas concretas no está disponible en la información proporcionada; los datos de rendimiento del modelo son autoinformados y no se acompañan de comparaciones verificadas frente a otros modelos de la misma categoría.

## Limitaciones y advertencias

- Las cifras de benchmarks y auditorías son autoinformadas por el autor; no se ha verificado su reproducibilidad de forma independiente.
- El modelo está diseñado explícitamente para reducir rechazos ("uncensored", "zero-refusal"), lo que implica un mayor riesgo de generar contenido dañino, sesgado o inexacto sin advertencia.
- Riesgo de alucinación inherente a los modelos de 9B, especialmente en razonamiento largo y generación de código complejo.
- Idiomas documentados limitados a inglés y chino; el rendimiento en castellano no está evaluado.
- La longitud de contexto no se especifica en la información disponible.
- Aunque la licencia es Apache-2.0, el uso comercial debe evaluar los riesgos legales y éticos derivados del comportamiento "uncensored"; el autor declara que el usuario asume toda la responsabilidad legal y ética.
- Al ser un finetune de la comunidad con pocas descargas (331) y sin likes, la validación externa es escasa.
- No se documentan detalles del dataset de ajuste ni del procedimiento de abliteración, lo que dificulta auditar posibles sesgos introducidos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/master-is-six/Web-Qwen3.5-9B-Uncensored
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Repositorio GGUF: https://huggingface.co/master-is-six/Web-Qwen3.5-9B-Uncensored-GGUF
- Repositorio MLX 6-bit: https://huggingface.co/master-is-six/Web-Qwen3.5-9B-Uncensored-MLX-6bit
- Repositorio MLX 4-bit: https://huggingface.co/master-is-six/Web-Qwen3.5-9B-Uncensored-MLX-4bit
- Colección de especialistas uncensored: https://huggingface.co/collections/master-is-six/uncensored-specialists-gguf-ollama-rp-6b15a8d6a6e51ed5b8d52ff3
- Colección BF16 y auditorías: https://huggingface.co/collections/master-is-six/uncensored-bf16-masters-and-eval-audits-6b18d254916dc1d3004b97da
- Perfil del autor: https://huggingface.co/master-is-six
- Artefactos de evaluación: https://huggingface.co/master-is-six/Web-Qwen3.5-9B-Uncensored/blob/main/eval_artifacts/full_benchmarks/eval_audit.json
- EQ-Bench (repositorio oficial): https://github.com/EQ-bench/EQ-Bench
