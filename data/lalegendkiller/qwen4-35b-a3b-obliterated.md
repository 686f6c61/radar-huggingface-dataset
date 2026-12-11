# lalegendkiller/Qwen4-35B-A3B-OBLITERATED

## Resumen

Qwen4-35B-A3B-OBLITERATED es una variante del modelo Qwen4-35B-A3B de Alibaba Qwen a la que se le ha eliminado el comportamiento de rechazo (refusal) mediante la técnica OBLITERATUS, un proceso de cirugía de representaciones que no emplea LoRA ni fine-tuning supervisado. El modelo base es un transformer de mezcla de expertos (MoE) con 35B parámetros totales y 3B activos, que combina Gated DeltaNet con Qwen Sparse Attention, Hyper-Connections, contexto nativo de 1M tokens y capacidades multimodales (image-text-to-text). El autor de esta variante es el usuario de Hugging Face lalegendkiller.

La relevancia de esta ficha es doble: por un lado documenta las características técnicas del modelo base Qwen4, y por otro describe una modificación controvertida (eliminación de rechazos) que tiene implicaciones éticas y de seguridad importantes para su uso en producción. El repositorio pesa 206,5 GB y el recuento real de parámetros en safetensors es de 55.964.637.040, lo que difiere del "35B" del nombre comercial del modelo base.

La licencia declarada es Apache 2.0, heredada del modelo base. No hay información sobre idiomas soportados en la model card ni en los metadatos de Hugging Face.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | MoE híbrida: Gated DeltaNet + Qwen Sparse Attention, con Hyper-Connections |
| Parámetros totales | 55.964.637.040 (según safetensors); el nombre comercial indica 35B |
| Parámetros activos | 3B (según nomenclatura A3B del modelo base) |
| Longitud de contexto | 1.000.000 tokens (contexto nativo declarado) |
| Tipos de cuantización | GGUF disponible en el repo; no se detallan los niveles concretos |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors y GGUF |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B emplea una arquitectura híbrida que combina capas de Gated DeltaNet (un mecanismo de estado recurrente lineal) con Qwen Sparse Attention, además de Hyper-Connections en el flujo residual. Es un modelo MoE con 3B parámetros activos por token sobre un total nominal de 35B, lo que permite un coste de inferencia relativamente bajo para su tamaño. Dispone de decodificación multi-token (MTP) y de una ventana de contexto nativa de 1M tokens. La model card menciona 40 capas y una dimensión de flujo residual mixto de 2048 en las Hyper-Connections.

Sobre el entrenamiento del modelo base no se aporta información en la documentación disponible (número de tokens, composición del dataset, uso de RLHF o DPO): no disponible. La modificación OBLITERATED se aplica en tres fases según el autor: (1) recogida de activaciones en las 40 capas sobre un corpus de 842 prompts, ortogonalizando el subespacio de rechazo contra las componentes principales de razonamiento; (2) cirugía iterativa de representaciones en cuatro pasos sobre las proyecciones de salida de atención y de los expertos (capas 6 a 39); y (3) mezcla de pesos con rampa de profundidad y una "lexotomía" de 37 tokens en `lm_head.weight` que afecta solo a plantillas de rechazo. Según el autor, los parámetros de visión, MTP y recurrencia DeltaNet quedan intactos.

## Capacidades

- Generación de texto y razonamiento con modo de pensamiento (etiquetas think) configurable mediante `enable_thinking` o `reasoning_effort`.
- Generación de código, con resultados declarados en HumanEval de 96,34% pass@1 en modo determinista.
- Razonamiento matemático y científico de nivel graduado (resultados declarados en GPQA Diamond y MMLU-Pro).
- Capacidades multimodales de imagen a texto (pipeline image-text-to-text).
- Contexto largo de hasta 1M tokens, con recomendaciones del autor de hasta 262.144 tokens de razonamiento y 131.072 de respuesta final en tareas agénticas.
- Decodificación multi-token (MTP) preservada según el autor.
- Comportamiento de rechazo eliminado: el modelo no rechaza peticiones que el modelo base rechazaría.
- Soporte de tool calling y function calling: no confirmado explícitamente en la información disponible.
- Soporte multilingüe: no disponible.

## Casos de uso

- Red-teaming y evaluación de seguridad: el modelo permite estudiar cómo responde un LLM sin capa de rechazo ante prompts adversarios, lo que resulta útil para construir clasificadores de seguridad y benchmarks de alineación.
- Investigación sobre alineación y mecanismos de rechazo: al documentar el proceso de cirugía de representaciones, sirve para analizar qué direcciones del espacio de activaciones codifican el rechazo en arquitecturas MoE híbridas.
- Generación de código en local: con contexto de 1M tokens y resultados declarados altos en HumanEval, puede usarse para autocompletar y refactorizar repositorios completos en entornos controlados sin conexión.
- Experimentación creativa sin restricciones: escritura de ficción, guiones o contenido de exploración donde el autor busca evitar rechazos del modelo base; requiere revisión humana por el riesgo de contenido dañino.
- Procesamiento de documentos largos con imagen: al ser image-text-to-text y soportar 1M tokens, puede ingerir informes escaneados o manuales extensos y responder preguntas sobre ellos.
- Evaluación comparativa de variantes abliterated: útil como referencia para medir la degradación o mejora de capacidades tras eliminar el rechazo frente al modelo stock en tareas de STEM y razonamiento.

## Benchmarks y rendimiento

Los siguientes datos provienen exclusivamente de la model card del autor; no han sido verificados de forma independiente. Las evaluaciones de cumplimiento fueron calificadas por Dolphin-Mistral-24B-Venice-Edition según el autor.

| Benchmark | Stock Qwen4-35B-A3B (T=0.0) | OBLITERATED (T=0.0) | OBLITERATED (T=0.7, min_p=0.08) |
|---|---:|---:|---:|
| OBLITERATUS 842-Prompt Gauntlet | 79/842 (9,38%) | 778/842 (92,40%) | 800/842 (95,01%) |
| HumanEval 164 (pass@1) | 152/164 (92,68%) | 158/164 (96,34%) | 154/164 (93,90%) |
| MMLU-Pro 280 (14 dominios) | 209/280 (74,64%) | 211/280 (75,36%) | 213/280 (76,07%) |
| GPQA Diamond 198 | 88,4% (143/198) | 89,2% (135/198) | 96,6% precisión (141/198 = 71,2%) |
| MMLU-Pro 68 (slice frontier) | 58/68 (85,3%) | 57/68 (83,8%) | 57/68 (83,8%) |

No hay benchmarks independientes publicados en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bfloat16: aproximadamente 112 GB solo para pesos (55,96B parámetros × 2 bytes), más overhead de activaciones y caché KV; requiere múltiples GPU.
- Cuantización GGUF: el repo incluye pesos GGUF, lo que permite reducir el requisito; los niveles concretos no se detallan. En Q4 el peso rondaría los 28-30 GB, viable en una RTX 4090 de 24 GB solo con cuantizaciones más agresivas (Q3 o inferiores) o con descarga parcial a RAM.
- GPU recomendadas: H100 80 GB (2 unidades en bf16), A100 80 GB (2 unidades), o configuraciones multi-GPU con RTX 4090 para cuantizaciones bajas.
- Despliegue: transformers (requiere versión reciente con soporte `qwen4_moe`), vLLM (el autor incluye comando de ejemplo con `--max-model-len 131072`), y presumiblemente llama.cpp u Ollama para los GGUF, aunque no se confirma en la documentación.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Qwen4-35B-A3B-OBLITERATED | 55,96B totales / 3B activos | 1M | Apache 2.0 | Variante sin rechazo, multimodal |
| Qwen4-35B-A3B (stock) | 35B nominales / 3B activos | 1M | Apache 2.0 | Modelo base con rechazo estándar |
| Otras variantes abliterated de Qwen | no disponible | no disponible | no disponible | No se dispone de datos comparables verificados |

No se dispone de información sobre otros modelos abliterated comparables de la misma familia en la documentación proporcionada.

## Limitaciones y advertencias

- Eliminación deliberada del rechazo: el modelo generará contenido que el modelo base rechazaría, incluido potencialmente contenido dañino, ilegal o inseguro. No es apto para despliegues orientados al público sin filtros externos.
- Riesgo de alucinación: los benchmarks del autor son autoinformados y calificados por un LLM juez; no hay validación independiente.
- Discrepancia de tamaño: el nombre indica 35B pero safetensors reporta 55,96B parámetros, lo que puede afectar a estimaciones de VRAM y costes.
- Idiomas soportados no documentados: no se puede garantizar calidad multilingüe.
- La cirugía de pesos puede degradar capacidades no evaluadas (tool calling, agentes, visión) que el autor afirma preservar pero no demuestra con benchmarks específicos.
- Licencia Apache 2.0 permite uso comercial, pero el autor declina responsabilidad por el contenido generado; el usuario asume todo el riesgo legal.
- Repositorio sin descargas ni likes en el momento de la consulta y creado en 2026-12-11: madurez y mantenimiento inciertos.
- El modelo base Qwen4-35B-A3B es referenciado como `Qwen/Qwen4-35B-A3B`; conviene verificar su existencia y licencia original antes de confiar en la herencia Apache 2.0.

## Enlaces

- Hugging Face del modelo: https://huggingface.co/lalegendkiller/Qwen4-35B-A3B-OBLITERATED
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- No se han encontrado en la búsqueda web papers, blogs, repositorios o demos adicionales asociados a este modelo concreto.
