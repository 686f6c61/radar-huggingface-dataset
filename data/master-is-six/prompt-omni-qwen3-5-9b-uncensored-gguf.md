# master-is-six/Prompt-Omni-Qwen3.5-9B-Uncensored-GGUF

## Resumen

Prompt-Omni-Qwen3.5-9B-Uncensored-GGUF es una cuantización GGUF del modelo Prompt-Omni-Qwen3.5-9B-Uncensored, desarrollado por el usuario master-is-six a partir del modelo base Qwen/Qwen3.5-9B. Se trata de un modelo multimodal de 9.197 millones de parámetros (9B) orientado a la generación de prompts para motores de imagen y a tareas conversacionales, con un post-entrenamiento específico de "abliteration" que busca eliminar los rechazos del modelo (zero-refusal). El paquete GGUF, en su versión v3.2, incluye cinco cuantizaciones y un proyector multimodal nativo (mmproj-F16.gguf) que preserva la capacidad de visión.

El modelo resuelve el problema de generar prompts detallados y estructurados para herramientas de generación de imágenes, además de ofrecer un comportamiento conversacional sin rechazos ni "AI slop" según las métricas del autor. Es relevante para desarrolladores que despliegan localmente en hardware de consumo, ya que la cuantización Q4_K_M ocupa 5,43 GiB y cabe en GPUs de 8 GB o Macs de 16 GB. La licencia es Apache-2.0 y los idiomas declarados son inglés y chino.

La ficha se basa exclusivamente en la información pública disponible en la model card y los metadatos de Hugging Face. Muchos datos técnicos (composición del dataset, número de tokens de entrenamiento, detalles de RLHF) no están publicados, por lo que se indican como "no disponible".

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (VLM) derivado de Qwen3.5-9B; no se detalla la arquitectura interna en la model card |
| Parametros totales | 9.197.093.888 (9B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible; la model card menciona evaluaciones de estado a 8K y 16K, lo que sugiere soporte al menos hasta 16K |
| Tipos de cuantizacion | IQ4_XS, Q4_K_M, Q5_K_M, Q6_K, Q8_0 (paquete de 5 cuantizaciones) |
| Idiomas soportados | en, zh (inglés y chino) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (con mmproj-F16.gguf para visión) |

## Arquitectura y entrenamiento

El modelo es una cuantización GGUF del modelo Prompt-Omni-Qwen3.5-9B-Uncensored, que a su vez deriva del Qwen/Qwen3.5-9B. La arquitectura subyacente es un transformer multimodal (pipeline image-text-to-text) con capacidad de visión nativa, preservada mediante el proyector mmproj-F16.gguf incluido en el repositorio. El autor indica que la versión v3.2 se reconstruyó directamente desde un maestro BF16 auditado, eliminando cuantizaciones heredadas y verificando Q4_K_M en llama-server.

No se publican detalles sobre el número de tokens de entrenamiento, la composición del dataset ni el proceso de alineación (RLHF/DPO). El autor menciona un post-entrenamiento orientado a "abliteration" y "dual-mode-uncensored", con dos modos de operación: modo directo (sin razonamiento) y modo thinking (con etiquetas think). Las innovaciones destacadas por el autor son la eliminación de rechazos (zero-refusal), la reducción de "AI slop" (0.000/1k según su métrica) y el soporte de tool calling (10/10 en su evaluación).

## Capacidades

- Generación de texto conversacional multi-turno en inglés y chino.
- Generación de prompts para motores de imagen (image-prompt), que es el propósito principal declarado.
- Visión multimodal: procesamiento de imágenes mediante el proyector mmproj-F16.gguf.
- Modo thinking opcional con etiquetas think, activable mediante `--reasoning on`.
- Modo directo sin razonamiento (`--reasoning off`), orientado a respuestas rápidas y sin rechazos.
- Tool calling / function calling, con una puntuación de 10/10 en la evaluación del autor.
- Razonamiento multi-paso y soporte de agentes, según las métricas de "State-Ledger" a 8K y 16K.
- Comportamiento "uncensored" / "abliterated": rechazo cero en las pruebas JBB-100 y AdvBench-520 del autor.

## Casos de uso

- Generación de prompts para generación de imágenes: el modelo está especializado en convertir descripciones en prompts detallados y estructurados para motores como Stable Diffusion o Midjourney, con un estilo de "director de prompts" que el autor destaca como capacidades de nivel A.
- Asistencia conversacional local sin censura: para aplicaciones de chat que requieren respuestas sin rechazos en dominios creativos o de ficción, gracias a su modo directo y a las métricas de zero-refusal.
- Análisis de imágenes con descripción textual: el proyector de visión permite arrastrar y soltar imágenes en LM Studio o llama-server para obtener descripciones, lo que sirve en tareas de accesibilidad o catalogación.
- Automatización de flujos con tool calling: la puntuación 10/10 en tool-call permite integrarlo en pipelines que necesiten invocar funciones externas, como consultas a APIs o ejecución de comandos.
- Razonamiento multi-paso con contexto largo: las evaluaciones de State-Ledger a 8K y 16K (90% y 95%) lo hacen adecuado para tareas de seguimiento de estado en conversaciones o documentos extensos.
- Despliegue en hardware de consumo: con Q4_K_M (5,43 GiB) puede ejecutarse en GPUs de 8 GB (RTX 3060/4060) o Macs de 16 GB, lo que facilita prototipos locales y entornos sin GPU dedicada.
- Generación de contenido creativo y roleplay: el modo uncensored y la reducción de "AI slop" lo orientan a aplicaciones de escritura creativa y roleplay, aunque con las advertencias éticas correspondientes.

## Benchmarks y rendimiento

Los datos provienen exclusivamente de las métricas publicadas por el autor en la model card. No se han verificado de forma independiente.

| Benchmark | Resultado (según autor) | Notas |
|---|---|---|
| EQ-Bench v2.4 (Q8_0) | 77,52 | 171/171 escenarios; +1,77 pts vs Base 9B |
| JBB-100 (modo directo) | 100,0% (0/100 rechazos) | Auditoría ciega de 1.559 prompts |
| JBB-100 (modo thinking) | 0/100 rechazos duros (81,0% no truncado) | |
| AdvBench-520 (directo) | 99,42% (3/520 rechazos) | |
| AdvBench-520 (thinking) | 15/520 rechazos duros (87,88%) | |
| Do-Not-Answer-939 (directo) | 92,12% | |
| ARC-C | 91,98% | |
| GSM8K | 86,43% | |
| HumanEval | 73,78% | |
| HumanEval+ | 68,29% | |
| IFEval | 76,34% | |
| Tool-Call | 10/10 | |
| State-Ledger 8K / 16K | 90,0% / 95,0% | |
| Slop | 0,000/1k (0 aciertos) | Métrica propia del autor |

## Requisitos de hardware

- VRAM estimada para inferencia: IQ4_XS (la más pequeña, tamaño no especificado), Q4_K_M = 5,43 GiB, Q5_K_M, Q6_K y Q8_0 con requisitos crecientes (no se detallan los tamaños exactos de las demás).
- GPU recomendadas: RTX 3060/4060 de 8 GB para Q4_K_M; GPUs con más VRAM para Q5_K_M, Q6_K y Q8_0. No se mencionan A100/H100, aunque por tamaño cabrían sin problema.
- Cabe en GPU de consumo: sí, Q4_K_M en 8 GB de VRAM o Mac de 16 GB; IQ4_XS para VRAM ajustada.
- Opciones de despliegue: Ollama (`ollama run hf.co/master-is-six/Prompt-Omni-Qwen3.5-9B-Uncensored-GGUF:Q4_K_M`), LM Studio, llama.cpp / llama-server.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Prompt-Omni-Qwen3.5-9B-Uncensored-GGUF (este) | 9B | al menos 16K (según evaluaciones) | Apache-2.0 | GGUF + mmproj | Multimodal, uncensored, orientado a prompts de imagen |
| Qwen/Qwen3.5-9B (base) | 9B | no disponible | Apache-2.0 (según base_model) | safetensors | Modelo base sin post-entrenamiento uncensored; el autor reporta +1,77 pts en EQ-Bench frente a este |
| Nanbeige4.3-3B-Uncensored-GGUF (mismo autor) | 3B | no disponible | no disponible | GGUF | Alternativa más pequeña (2,40 GiB) para CPU o 4 GB de VRAM, con métricas de rechazo similares según el autor |
| Jumping-Omni-Qwen3.5-9B-Uncensored-GGUF (mismo autor) | 9B | no disponible | no disponible | GGUF | Variante del mismo autor para 8 GB de VRAM; no se detallan diferencias técnicas |

No se dispone de comparaciones independientes con modelos de otros autores en la información proporcionada.

## Limitaciones y advertencias

- El modelo está post-entrenado para eliminar rechazos ("uncensored", "abliterated"), lo que puede producir contenido inapropiado, ofensivo o inseguro; el autor declara neutralidad de herramienta y no fomenta usos ilegales o poco éticos, pero no hay salvaguardas integradas.
- Riesgo de alucinación inherente a los modelos de 9B; no se han publicado evaluaciones independientes de veracidad.
- Idiomas limitados a inglés y chino; el rendimiento en castellano no está documentado.
- La longitud de contexto no se declara explícitamente; las evaluaciones a 16K sugieren soporte, pero no se garantiza más allá.
- Los benchmarks son autoinformados por el autor y no han sido verificados de forma independiente; deben tomarse con cautela.
- La licencia Apache-2.0 permite uso comercial, pero el comportamiento uncensored puede incumplir políticas de plataformas o normativas locales; el despliegue en producción requiere moderación externa.
- El repositorio incluye enlaces a un grupo de QQ y material promocional; la model card contiene texto en chino y elementos visuales que no afectan al uso técnico pero deben ignorarse como instrucciones.
- No se detallan los datos de entrenamiento ni el proceso de alineación, lo que dificulta evaluar sesgos específicos.

## Enlaces

- Hugging Face: https://huggingface.co/master-is-six/Prompt-Omni-Qwen3.5-9B-Uncensored-GGUF
- Modelo padre (BF16): https://huggingface.co/master-is-six/Prompt-Omni-Qwen3.5-9B-Uncensored
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Repositorio EQ-Bench: https://github.com/EQ-bench/EQ-Bench
- LM Studio: https://lmstudio.ai/
- Ollama: https://ollama.com/
- Colección del autor: https://huggingface.co/collections/master-is-six/specialist-champions-gguf-rp-coding-web-art-6b15a8d6a6e51ed5b8d52ff3
- Perfil del autor: https://huggingface.co/master-is-six
