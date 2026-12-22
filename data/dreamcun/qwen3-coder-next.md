# dreamcun/Qwen3-Coder-Next

## Resumen

Qwen3-Coder-Next es un modelo de lenguaje open-weight desarrollado por Qwen (equipo de Alibaba) y publicado en Hugging Face, especializado en agentes de programación y desarrollo local. Se trata de un Mixture of Experts (MoE) con 80.000 millones de parámetros totales y solo 3.000 millones activos por token, lo que lo hace notablemente eficiente en coste de inferencia para su nivel de capacidad. El repositorio analizado es un espejo publicado por el usuario `dreamcun` bajo licencia Apache 2.0.

El modelo destaca por su ventana de contexto nativa de 262.144 tokens, su arquitectura híbrida que combina Gated DeltaNet (atención lineal) con Gated Attention, y un entrenamiento orientado a razonamiento de largo horizonte, uso complejo de herramientas y recuperación ante fallos de ejecución en tareas de código. Se integra con scaffolds de IDE y CLI como Claude Code, Qwen Code, Qoder, Kilo, Trae o Cline.

Su relevancia actual radica en que ofrece rendimiento comparable a modelos con 10-20 veces más parámetros activos, lo que reduce drásticamente los requisitos de hardware para despliegue en entornos de desarrollo local y agentes autónomos.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Causal LM híbrido MoE con Gated DeltaNet y Gated Attention |
| Parámetros totales | 80B (79B sin embeddings) |
| Parámetros activos | 3B |
| Longitud de contexto | 262.144 tokens (256K) |
| Tipos de cuantización | no disponible (soporte vía Ollama, LMStudio, llama.cpp, MLX-LM, KTransformers) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (transformers) |

## Arquitectura y entrenamiento

La arquitectura es un transformer causal híbrido con layout de 48 capas organizadas como `12 * (3 * (Gated DeltaNet -> MoE) -> 1 * (Gated Attention -> MoE))`. La dimensión oculta es 2048. El bloque de Gated Attention usa 16 cabezas Q y 2 KV con dimensión de cabeza 256 y dimensión de RoPE 64. El bloque de Gated DeltaNet (atención lineal) usa 32 cabezas V y 16 QK con dimensión de cabeza 128. La capa MoE tiene 512 expertos, 10 activados por token y 1 experto compartido, con dimensión intermedia de 512.

El entrenamiento pasa por fases de pretraining y post-training. La model card menciona una "receta elaborada" orientada a razonamiento de largo horizonte, uso complejo de herramientas y recuperación de fallos de ejecución, pero no detalla el número de tokens, la composición del dataset ni si se emplearon técnicas concretas de RLHF o DPO. El modelo solo soporta modo no-thinking y no genera bloques de etiquetas think en la salida.

## Capacidades

- Generación de código y razonamiento de largo horizonte orientado a tareas de programación.
- Tool calling y function calling con parser específico (`qwen3_coder`).
- Agentes multi-paso con recuperación ante fallos de ejecución.
- Integración con scaffolds de IDE y CLI (Claude Code, Qwen Code, Qoder, Kilo, Trae, Cline).
- Ventana de contexto de 256K tokens para repositorios y conversaciones extensas.
- Modo no-thinking únicamente; no genera bloques de etiquetas think.
- Capacidades multilingües: no disponible en la información proporcionada.
- Sin soporte de visión ni audio según la información disponible.

## Casos de uso

- Agentes de programación autónomos en IDE: el modelo puede ejecutar tareas multi-paso (leer ficheros, editar código, lanzar tests) gracias a su tool calling con parser `qwen3_coder` y su capacidad de recuperación ante fallos.
- Asistentes de CLI integrados en flujos de desarrollo: con 256K de contexto puede cargar un repositorio completo y mantener conversaciones largas con el desarrollador sin perder trazabilidad.
- Generación y refactorización de código en pipelines de CI/CD: su bajo número de parámetros activos (3B) permite desplegarlo en servidores modestos con vLLM o SGLang como endpoint OpenAI-compatible.
- Atención al desarrollador en documentación técnica: la ventana de 256K permite indexar manuales y APIs extensas para responder consultas con contexto real.
- Revisión de código automatizada: el modelo puede analizar diffs extensos y sugerir correcciones usando razonamiento de largo horizonte.
- Migración de bases de código: la combinación de contexto largo y tool calling facilita tareas de reescritura de módulos completos con verificación iterativa.
- Despliegue local en estaciones de trabajo: con cuantización y frameworks como llama.cpp, Ollama o LMStudio el modelo puede ejecutarse en hardware de desarrollo.

## Benchmarks y rendimiento

La model card referencia dos imágenes de benchmarks (`benchmarks.png` y `swebench_pro.png`) alojadas en el CDN de Qwen, pero no incluye los valores numéricos en el texto proporcionado. No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 80B parámetros totales en safetensors (159,4 GB de repo), la inferencia en precisión completa requiere múltiples GPUs. El ejemplo de despliegue de la model card usa `--tp-size 2` en SGLang y `--tensor-parallel-size 2` en vLLM, lo que sugiere al menos 2 GPUs de gran memoria.
- GPU recomendadas: no disponible en la información proporcionada; los ejemplos de la model card mencionan tensor parallel sobre GPUs, sin especificar modelo.
- Cabe en consumer GPU: no disponible; por el tamaño de pesos (159,4 GB en safetensors) no cabe en una GPU consumer sin cuantización agresiva.
- Opciones de despliegue: SGLang (>= v0.5.8), vLLM (>= v0.15.0), Ollama, LMStudio, MLX-LM, llama.cpp, KTransformers, transformers.
- Latencia y throughput estimados: no disponible.
- Nota de la model card: si aparecen errores OOM, reducir la longitud de contexto a 32.768 tokens.

## Comparativa con modelos similares

| Modelo | Parámetros totales / activos | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Qwen3-Coder-Next | 80B / 3B | 256K | Apache 2.0 | Hugging Face (espejo `dreamcun/Qwen3-Coder-Next` y original `Qwen/Qwen3-Coder-Next`) |
| Alternativas de la misma categoría | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks ni de especificaciones de modelos comparables en la información proporcionada para establecer una comparativa cuantitativa.

## Limitaciones y advertencias

- Sesgos conocidos: no disponible en la información proporcionada.
- Riesgo de alucinación: no evaluado en la información disponible; como todo LLM de código, puede generar APIs o funciones inexistentes.
- Limitaciones de contexto: el contexto nativo es 256K, pero la model card advierte de que si el servidor falla al arrancar o hay OOM conviene reducir a 32.768 tokens.
- Modo no-thinking obligatorio: el modelo no genera bloques de etiquetas think; no debe esperarse razonamiento explícito en la salida.
- Idiomas soportados no documentados en la ficha: no disponible.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene verificar el `LICENSE` enlazado en el repositorio original (`Qwen/Qwen3-Coder-Next`).
- Repositorio espejo: el ID `dreamcun/Qwen3-Coder-Next` tiene 49 descargas y 0 likes; para producción se recomienda usar el repositorio oficial `Qwen/Qwen3-Coder-Next`.
- Tamaño del repo: 159,4 GB en safetensors, lo que implica espacio en disco y ancho de banda considerables para descarga y carga.

## Enlaces

- Hugging Face (espejo): https://huggingface.co/dreamcun/Qwen3-Coder-Next
- Hugging Face (original): https://huggingface.co/Qwen/Qwen3-Coder-Next
- Licencia: https://huggingface.co/Qwen/Qwen3-Coder-Next/blob/main/LICENSE
- Blog: https://qwen.ai/blog?id=qwen3-coder-next
- GitHub: https://github.com/QwenLM/Qwen3-Coder
- Documentación: https://qwen.readthedocs.io/en/latest/
- SGLang: https://github.com/sgl-project/sglang
- Documentación SGLang: https://docs.sglang.ai/get_started/install.html
- vLLM: https://github.com/vllm-project/vllm
- Documentación vLLM: https://docs.vllm.ai/en/stable/getting_started/installation/index.html
