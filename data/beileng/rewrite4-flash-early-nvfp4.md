# beileng/rewrite4-flash-early-nvfp4

## Resumen

rewrite4-flash-early-nvfp4 es un ajuste fino (SFT) del modelo base Qwen/Qwen4-35B-A3B, publicado por el usuario beileng en Hugging Face. Se trata de un modelo especializado en la reescritura de texto en chino para eliminar el llamado "sabor a IA" (去 AI 味) en novelas web, ficción china y textos de rol, es decir, transformar prosa con clichés y estructuras repetitivas típicas de modelos generativos en texto más natural y menos reconocible como generado por máquina.

El modelo parte de una arquitectura MoE (Mixture of Experts) de Qwen4 con aproximadamente 35B parámetros totales y unos 3B parámetros activos por token. El repositorio contiene un checkpoint temprano de SFT (v18, step 2742) cuantizado en NVFP4 mediante ModelOpt, con un tamaño total de unos 43,66 GiB repartidos en 33 shards de safetensors. Está orientado a despliegue en vLLM y SGLang sobre GPUs Blackwell, con soporte de decodificación especulativa MTP.

Su relevancia radica en que cubre una tarea muy concreta y poco atendida por los modelos generalistas: la reescritura estilística de ficción en chino con control de persona gramatical, coherencia de hablantes y eliminación de fórmulas repetitivas. No obstante, el propio autor indica que ya existe un checkpoint intermedio posterior (con GRM + BRPO) que supera a esta versión temprana, por lo que este repositorio debe considerarse un artefacto de investigación y no la versión recomendada para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (Qwen4) con Gated DeltaNet, QSA sparse attention, HyperConnections y MTP embebido |
| Parametros totales | ~35B (según nombre del modelo base; no verificado en la ficha) |
| Parametros activos | ~3B por token |
| Longitud de contexto | 14336 o 16384 recomendados en despliegue (no se indica el máximo nativo) |
| Tipos de cuantizacion | NVFP4 W4A4 (expertos enrutados, group_size=16), FP8 (PLE lookup table), BF16 (resto de componentes) |
| Idiomas soportados | Chino (zh) |
| Licencia | Apache-2.0 (sujeta a los términos de Qwen) |
| Formato de pesos | safetensors (33 shards, ~43,66 GiB) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura Qwen4 MoE del base Qwen/Qwen4-35B-A3B. Según la model card, incorpora capas Gated DeltaNet, atención dispersa QSA, HyperConnections y una cabeza de decodificación especulativa MTP embebida. De los 40 bloques de expertos enrutados (256 expertos por bloque), los pesos de los expertos están cuantizados en NVFP4 W4A4 con group_size=16, calibrados con 96 muestras de cuatro dominios de la versión v18. La tabla de búsqueda PLE de 20,5B parámetros permanece en FP8 nativo, mientras que el resto de componentes (Gated DeltaNet, QSA, HyperConnections, expertos compartidos y MTP) se mantienen en BF16.

El entrenamiento corresponde a una fase pura de SFT (supervised fine-tuning) sobre el modelo base, sin RLHF ni DPO en esta versión. El autor indica que la evolución del dataset entre las versiones v15 y v18, la receta de entrenamiento del MoE disperso y las evaluaciones se documentan en el TECHNICAL_REPORT.md del repositorio. Existe una versión posterior con alineamiento mediante GRM + BRPO (checkpoint intermedio) que, según el autor, supera a esta versión temprana en calidad de reescritura, consistencia de persona y hablante, estabilidad lógica y dominios marginales.

## Capacidades

- Generación y reescritura de texto en chino, orientada a prosa de ficción, novelas web y textos de rol.
- Eliminación de "sabor a IA": reducción de clichés, estructuras repetitivas y fórmulas de plantilla.
- Control de persona gramatical, género de pronombres y consistencia de hablantes (según las reglas de INSTRUCTION.txt del repositorio).
- Modo de razonamiento con etiquetas think (tokens especiales 248068 y 248069), que debe gestionarse con `--reasoning-parser qwen4` en vLLM.
- Decodificación especulativa mediante MTP embebido (k=2) para aumentar el throughput.
- Soporte de tool calling y agentes: no disponible en la información proporcionada.
- Capacidades multilingües: limitadas al chino según el campo `language: zh`.
- Capacidades de visión: no disponibles (el pipeline es text-generation, aunque el tag image-text-to-text aparece en los metadatos generales del repo).

## Casos de uso

- Reescritura de novelas web en chino: el modelo toma capítulos con prosa "de IA" y los transforma en texto más natural, controlando persona y hablante según las reglas de INSTRUCTION.txt. Es el caso de uso principal declarado por el autor.
- Edición de ficción para publicación: autores o editoriales pueden pasar borradores generados o asistidos por IA por el modelo para eliminar estructuras repetitivas antes de la revisión humana.
- Generación de texto de rol (roleplay): el modelo mantiene consistencia de hablantes y personas gramaticales, útil en plataformas de ficción interactiva en chino.
- Preprocesado en pipelines de contenido: integrado en vLLM con `--reasoning-parser qwen4` y decodificación especulativa MTP, puede servir como etapa de reescritura masiva de textos en un flujo de publicación.
- Evaluación comparativa de estilo: el autor menciona el uso de un modelo juez (jevnovel3 0.8B) para puntuar el grado de "sabor a IA", lo que permite construir pipelines de filtrado automático de contenido.
- Investigación sobre estilística generativa: como checkpoint SFT temprano, sirve para estudiar el efecto del SFT puro frente a versiones con RL (GRM + BRPO) en tareas de reescritura.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card menciona evaluaciones de doble ciego (同题双盲评测) y una comparativa de 13 benchmarks recogida en el TECHNICAL_REPORT.md, pero no se incluyen cifras en la información proporcionada.

## Requisitos de hardware

- VRAM estimada: el repositorio ocupa ~43,66 GiB en pesos; con overhead de KV cache y activaciones se recomienda al menos 48-80 GiB de VRAM para despliegue completo.
- GPUs recomendadas: el autor indica GPUs de arquitectura Blackwell para aprovechar NVFP4 y el MTP embebido. No se especifican modelos concretos (B200, RTX 5090, etc.) en la información disponible.
- Compatibilidad con GPU de consumo: no confirmada; el tamaño de pesos (~43,66 GiB) supera la VRAM de la mayoría de GPUs de consumo actuales. Existe una versión GGUF Q4_K_M del mismo checkpoint temprano para inferencia local.
- Opciones de despliegue: vLLM (con `--quantization modelopt_mixed`, `--reasoning-parser qwen4` y `--speculative-config '{"method":"mtp","num_speculative_tokens":2}'`), SGLang (mencionado como objetivo) y GGUF mediante llama.cpp/Ollama (versión Q4_K_M disponible).
- Latencia y throughput: no disponibles. El autor afirma que en Blackwell con MTP (k=2) se obtiene "alta concurrencia", sin cifras concretas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| rewrite4-flash-early-nvfp4 (este) | ~35B MoE (~3B activos) | 14336-16384 recomendado | Apache-2.0 | HF, NVFP4 | Checkpoint SFT temprano, solo chino |
| rewrite4-flash in-brpo-nvfp4 | ~35B MoE | no disponible | Apache-2.0 | HF, NVFP4 | Versión posterior con GRM + BRPO, recomendada por el autor |
| rewrite4-flash-early-q4km | ~35B MoE | no disponible | Apache-2.0 | HF, GGUF Q4_K_M | Mismo checkpoint temprano en formato GGUF para inferencia local |
| Qwen/Qwen4-35B-A3B (base) | ~35B MoE (~3B activos) | no disponible | Apache-2.0 | HF | Modelo base generalista sin ajuste de reescritura |

No se dispone de datos de rendimiento comparativo en la información proporcionada.

## Limitaciones y advertencias

- Es un checkpoint SFT temprano (v18, step 2742); el propio autor recomienda usar la versión intermedia con GRM + BRPO para despliegue diario.
- El modelo está especializado en reescritura de texto en chino; no es un modelo de creación o continuación de texto desde cero.
- Solo soporta chino (zh); no hay evidencia de capacidades multilingües.
- Riesgo de alucinación y de deriva semántica: la reescritura puede alterar el significado original, especialmente con temperaturas altas (0.98-1.05).
- Los tokens especiales think (248068, 248069) requieren gestión explícita; sin `--reasoning-parser qwen4` o `skip_special_tokens: false`, el razonamiento y el texto de salida pueden quedar concatenados.
- La licencia Apache-2.0 está sujeta a los términos de Qwen; el autor indica que el modelo es solo para investigación y no debe usarse para generación ilegal.
- El recuento de parámetros del repositorio no está verificado; el tamaño de pesos (~43,66 GiB) es el dato fiable.
- Requiere GPUs Blackwell para aprovechar NVFP4 y MTP; en otras arquitecturas el rendimiento puede degradarse o no ser compatible.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/beileng/rewrite4-flash-early-nvfp4
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Informe técnico: https://huggingface.co/beileng/rewrite4-flash-early-nvfp4/blob/main/TECHNICAL_REPORT.md
- Colección de checkpoints intermedios (GRM + BRPO): https://huggingface.co/collections/beileng/rewrite4-flashbrpo-6b266c8c240dc30859539fbe
- Colección de checkpoints tempranos: https://huggingface.co/collections/beileng/rewrite4-flash-6b1d6649badee1f4161b53bb
- Versión GGUF Q4_K_M (temprana): https://huggingface.co/beileng/rewrite4-flash-early-q4km
- Adaptador LoRA (temprano): https://huggingface.co/beileng/rewrite4-flash-early-lora
- Versión intermedia NVFP4: https://huggingface.co/beileng/rewrite4-flash-in-brpo-nvfp4
- Versión intermedia GGUF Q4_K_M: https://huggingface.co/beileng/rewrite4-flash-in-brpo-q4km
- Versión intermedia GGUF Q3_K_M: https://huggingface.co/beileng/rewrite4-flash-in-brpo-q3km
