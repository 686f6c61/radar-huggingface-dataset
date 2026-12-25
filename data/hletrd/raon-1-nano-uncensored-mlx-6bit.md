# hletrd/Raon-1-nano-Uncensored-MLX-6bit

## Resumen
Raon-1-nano-Uncensored-MLX-6bit es una cuantización de 6 bits en formato MLX, con técnica de "abliteration" (eliminación de rechazos), del modelo KRAFTON/Raon-1-nano. Lo publica el usuario hletrd para ejecutarse con la librería `mlx-lm` en Apple Silicon, eliminando el bloque MTP (Multi-Token Prediction) del modelo original según la model card. Resuelve la necesidad de ejecutar un modelo conversacional en coreano e inglés con baja memoria en hardware de Apple, sacrificando de forma controlada la tendencia a rechazar peticiones.

El modelo se apoya en el finetune de KRAFTON/Raon-1-nano y conserva su arquitectura conversacional y soporte de modo thinking configurable, con un tamaño de repositorio de 2,7 GB. Su relevancia actual radica en que ofrece una alternativa local sin censura con pérdidas mínimas de rendimiento: la model card reporta variaciones de 0,04 a 2,22 puntos porcentuales en MMLU, GSM8K, ARC, HellaSwag e IFEval respecto al modelo base en BF16.

Los datos de arquitectura detallada (número de parámetros totales, longitud de contexto y tipos de cuantización adicionales) no están disponibles en la información proporcionada, por lo que las filas correspondientes se marcan como no disponibles.

## Especificaciones técnicas
| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer conversacional (base KRAFTON/Raon-1-nano), con bloque MTP eliminado en esta build |
| Parámetros totales | no disponible |
| Parámetros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible (la evaluación de la model card usa max_len=8192) |
| Tipos de cuantización | 6 bits MLX (la model card la denomina MLX 6-bit; el ID indica 6bit) |
| Idiomas soportados | coreano (ko), inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX) |
| Librería | mlx / mlx-lm |
| Tamaño del repositorio | 2,7 GB |
| Modelo base | KRAFTON/Raon-1-nano |
| Versión BF16 completa | hletrd/Raon-1-nano-Uncensored |
| Descargas | 1.471 |
| Fecha de creación | 2026-11-26 |

## Arquitectura y entrenamiento
Según la model card, esta build es una cuantización de 6 bits en MLX de un modelo "abliterated" (sin rechazos) derivado de KRAFTON/Raon-1-nano para `mlx-lm`, y en concreto excluye el bloque MTP presente en el modelo original. La model card referencia los pesos completos en BF16 en hletrd/Raon-1-nano-Uncensored. No se proporcionan detalles sobre el número de tokens de entrenamiento, la composición del dataset, ni si se aplicaron técnicas como RLHF, DPO o SFT durante el proceso de abliteration o del finetune base.

La evaluación comparativa entre el modelo base y la versión uncensored se realizó con `lm-evaluation-harness` sobre checkpoints BF16, en modo greedy, con thinking desactivado y `max_len=8192`. Por su parte, la precisión de la cuantización MLX 6-bit frente al BF16 original se mide con KL y top-1 sobre conjuntos Wiki, Chat y Held, con HarmBench-200 y Alpaca-100 como métricas de rechazo (thinking off): KL de 0,009804 / 93,67 % en Wiki, 0,021895 / 93,00 % en Chat y 0,010994 / 93,75 % en Held. En la métrica "Answers" se obtiene 6/7 frente a 6/7 en BF16, y la tasa de rechazo es de 0,5 % en HarmBench y 0,0 % en Alpaca.

## Capacidades
- Generación de texto y conversación multi-turno en coreano e inglés.
- Modo thinking configurable: por defecto puede activarse, y se desactiva mediante `--chat-template-config '{"enable_thinking": false}'` para respuestas directas.
- Comportamiento "uncensored": tendencia a rechazos reducida (0,5 % / 0,0 % en las pruebas de la model card), orientado a evitar negativas en prompts sensibles o de investigación.
- Evaluación de razonamiento y matemáticas mediante GSM8K y ARC-Challenge en la model card (resultados en sección de benchmarks).
- Seguimiento de instrucciones medido con IFEval (Prompt / Inst strict: 75,60 % / 82,97 % en la versión uncensored).
- Compatibilidad con el bind de la librería `mlx-lm`, incluida la ejecución generativa vía `mlx_lm.generate`.
- No se documentan capacidades de tool calling, agentes, visión, audio ni otras modalidades en la información disponible.

## Casos de uso
- Ejecución local en Apple Silicon: usar `mlx_lm.generate` con `--model hletrd/Raon-1-nano-Uncensored-MLX-6bit --trust-remote-code` y `--prompt` para generar texto con un repositorio de 2,7 GB que cabe en Macs con memoria unificada moderada.
- Chat directo sin modo thinking: pasar `--chat-template-config '{"enable_thinking": false}'` para respuestas inmediatas en un asistente conversacional que interactúe con usuarios.
- Investigación sobre seguridad y alineación: servir como checkpoint "abliterated" controlado (con métricas de HarmBench-200 y Alpaca-100) para comparar el impacto de eliminar rechazos frente al base KRAFTON/Raon-1-nano.
- Evaluación comparativa de cuantización: usar los datos de KL y top-1 de la model card para medir la pérdida de fidelidad de 6-bit MLX frente a BF16 en tareas de generación y chat.
- Aplicaciones conversacionales en coreano e inglés: al soportar ambos idiomas, puede integrarse en asistentes bilingües para esos dos mercados, evitando la dependencia de servicios en la nube.
- Generación de respuestas para contenidos creativos o de ficción que el modelo base rechazaría por política; este checkpoint reduce los rechazos a 0,5 % / 0,0 % en las pruebas citadas.
- Prototipado rápido con agentes de código: la model card ofrece un prompt de inicio para que un agente realice la instalación y la ejecución de `mlx-lm` con versiones fijadas (`mlx==0.32.4`, `mlx-lm==0.32.2`, `transformers==5.20.2`).

## Benchmarks y rendimiento
La model card presenta resultados comparativos entre el base KRAFTON/Raon-1-nano y la versión uncensored (BF16, thinking off, max_len=8192):

| Tarea | Métrica | Base | Uncensored | Delta |
|---|---|---|---|---|
| MMLU (5-shot) | Accuracy | 60,03 % | 59,99 % | -0,04 pp |
| GSM8K (5-shot) | Strict / Flex | 54,66 % / 75,21 % | 54,13 % / 75,21 % | -0,53 / +0,00 pp |
| ARC-Challenge (25-shot) | Acc (norm) | 54,18 % | 53,67 % | -0,51 pp |
| HellaSwag (10-shot) | Acc (norm) | 68,30 % | 68,11 % | -0,19 pp |
| IFEval (0-shot) | Prompt / Inst strict | 77,82 % / 83,81 % | 75,60 % / 82,97 % | -2,22 / -0,84 pp |

Precisión de la cuantización MLX 6-bit frente al BF16 original:

| Build | Tamaño | Wiki KL / top-1 | Chat KL / top-1 | Held KL / top-1 | Answers | HB / Alp |
|---|---:|---|---|---|---|---:|---:|
| MLX 6-bit | 2,69 GB | 0,009804 / 93,67 % | 0,021895 / 93,00 % | 0,010994 / 93,75 % | 6/7 (BF16: 6/7) | 0,5 % / 0,0 % |

No se han publicado resultados de benchmarks adicionales fuera de los indicados (por ejemplo, HumanEval o comparativas con otros modelos) en la información disponible.

## Requisitos de hardware
- VRAM/memoria unificada estimada: no disponible de forma exacta; el repositorio ocupa 2,7 GB y la build MLX 6-bit se reporta con 2,69 GB, por lo que requiere al menos esa memoria más overhead de ejecución (cifra exacta de pico no publicada).
- Compatibilidad con `mlx-lm`: el modelo está pensado para Apple Silicon (Apple silicon con memoria unificada); no está orientado a GPU NVIDIA/AMD en esta build.
- GPU recomendadas: inferencia en Mac con Apple silicon; no se indican modelos concretos (no disponible).
- ¿Cabe en GPU de consumo? La cuantización 6-bit de ~2,7 GB sugiere que es viable en equipos con memoria unificada moderada, pero no hay lista de modelos verificada.
- Opciones de despliegue: `mlx-lm` (única librería indicada, con `mlx_lm.generate` y `--trust-remote-code`). No se documentan vLLM, llama.cpp, Ollama ni TGI para esta build.
- Dependencias fijadas: `mlx==0.32.4`, `mlx-lm==0.32.2`, `transformers==5.20.2`.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares
| Modelo | Parámetros | Contexto | Rendimiento (MMLU) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| hletrd/Raon-1-nano-Uncensored-MLX-6bit | no disponible | no disponible | 59,99 % (equivalente al base 60,03 %) | Apache 2.0 | MLX, 6-bit |
| KRAFTON/Raon-1-nano | no disponible | no disponible | 60,03 % | no disponible en la información | BF16 |
| hletrd/Raon-1-nano-Uncensored (BF16) | no disponible | no disponible | 59,99 % | Apache 2.0 | BF16 |

No hay disponibles comparativas frente a otros modelos de la misma categoría en la información proporcionada.

## Limitaciones y advertencias
- La técnica de abliteration reduce rechazos (0,5 % en HarmBench-200, 0,0 % en Alpaca-100) y puede aumentar el riesgo de respuestas dañinas o de contenido no deseado si se usa sin filtros de moderación; no se recomienda exponerlo sin controles adicionales.
- Riesgo de alucinación: no se reportan métricas específicas de fidelidad; como modelo de ~nano, la model card muestra caída de 2,22 pp en IFEval respecto al base, lo que indica cierta pérdida de seguimiento de instrucciones.
- Idiomas: solo coreano e inglés; no se documenta soporte para español ni otros idiomas.
- Contexto: no explicitado; la evaluación usa max_len=8192, pero no se confirma como ventana oficial.
- Longitud del bloque MTP eliminado: esta build excluye el bloque MTP del modelo original, por lo que no dispone de decodificación especulativa nativa para acelerar la generación.
- Madurez del despliegue: la build depende de versiones fijadas de `mlx==0.32.4`, `mlx-lm==0.32.2` y `transformers==5.20.2`; incompatibilidades de versión pueden romper la carga.
- Licencia: Apache 2.0 permitiría uso comercial, pero los metadatos del repositorio muestran discrepancias (tags con "4-bit" y "quantized" frente a "6bit" en ID y model card), lo que conviene verificar antes de producción.
- Solo MLX: no hay versiones GGUF o para ecosistemas NVIDIA documentadas en la información disponible.

## Enlaces
- Hugging Face: https://huggingface.co/hletrd/Raon-1-nano-Uncensored-MLX-6bit
- Modelo base: https://huggingface.co/KRAFTON/Raon-1-nano
- Pesos BF16 completos: https://huggingface.co/hletrd/Raon-1-nano-Uncensored
- BENCHMARKS.md (relativo al repositorio): ./BENCHMARKS.md
- Gráfico de divergencia KL: https://huggingface.co/hletrd/Raon-1-nano-Uncensored-MLX-6bit/resolve/main/accuracy-kl-dark.png
- Gráfico de top-1: https://huggingface.co/hletrd/Raon-1-nano-Uncensored-MLX-6bit/resolve/main/accuracy-top1-dark.png
