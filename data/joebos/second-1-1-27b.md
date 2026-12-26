# joebos/Second-1.1-27B

## Resumen

Second-1.1-27B es un adaptador LoRA de PEFT entrenado sobre el modelo base Qwen/Qwen3.5-27B por el autor joebos, orientado específicamente al análisis de partidas de ajedrez. Su función principal no es jugar, sino actuar como "profesor" (teacher adapter) para generar datos de destilación verificados que después se usan para entrenar los modelos estudiante más pequeños de la familia Second-1.1 (0.8B, 2B y 4B). El entrenamiento combina SFT y GRPO (Group Relative Policy Optimization) con recompensas verificables (Reward v3), un enfoque de RL que penaliza movimientos ilegales y no fundamentados.

El adaptador produjo 6.087 filas de destilación verificadas con una tasa de aprobación del 91,4% sobre los prompts y solo un 0,28% de movimientos ilegales, lo que lo convierte en la pieza central de la cadena de entrenamiento de la familia Second. El modelo está pensado para revisión post-partida y estudio, no para asistencia en vivo, y se distribuye bajo licencia Apache 2.0. Tiene 100 descargas y un tamaño de repositorio de 1,0 GB (solo el adaptador, no los pesos completos).

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre transformer Qwen3.5-27B |
| Parámetros totales | 27B (modelo base) + adaptador LoRA (tamaño exacto del adaptador no disponible) |
| Parámetros activos | No disponible (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | El modelo base admite AWQ 4-bit (se menciona cyankiwi/Qwen3.5-27B-AWQ-4bit); los estudiantes destilados se publican en GGUF (Q4_K_M) |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adapter_model.safetensors, PEFT) |

## Arquitectura y entrenamiento

Second-1.1-27B es un adaptador LoRA acoplado a Qwen/Qwen3.5-27B. El entrenamiento se realizó en una A100 de Colab mediante dos fases: primero SFT (supervised fine-tuning) y después GRPO con recompensas verificables (Reward v3). Las etiquetas del modelo incluyen también DAPO y verifiable-rewards, lo que indica el uso de técnicas de RL con recompensas programáticas comprobables, adecuadas para tareas con respuesta verificable como el ajedrez (legalidad de movimientos, evaluación, veredicto y mejor jugada).

El adaptador generó 6.087 filas de destilación verificadas (RFT) usando AWQ 4-bit y LoRA nativo sobre vLLM en una L4 de 24 GB, con una tasa de aprobación de prompts del 91,4% y un 0,28% de movimientos ilegales. En el devset de 160 ítems (Reward v3) obtuvo un 5,6% de fallos graves, 0,0% de movimientos ilegales, 0,0% de movimientos no fundamentados, una puntuación suave media de 0,9888, un 100% de precisión en el veredicto y un 100% de longitud dentro de banda. La innovación técnica clave es la verificación programática de las respuestas ajedrecísticas mediante Stockfish, que se usa como oráculo para evaluación, veredicto y mejor jugada.

## Capacidades

- Análisis de partidas de ajedrez en formato estructurado, con evaluación de posiciones, veredicto y propuesta de mejor jugada.
- Generación de explicaciones en lenguaje natural sobre la posición y las jugadas (con aviso explícito del autor de que los detalles pueden ser incorrectos).
- Verificación de legalidad de movimientos gracias al entrenamiento con recompensas verificables.
- Modelado de partidas de Lichess (etiquetas lichess y stockfish).
- Generación de texto conversacional en inglés.
- Actúa como modelo profesor para generar datos de destilación usados en los modelos estudiante Second-1.1 de 0.8B, 2B y 4B.
- No se menciona soporte de tool calling, agentes, visión, audio ni razonamiento multi-paso genérico fuera del ámbito ajedrecístico.
- Se menciona el uso de una plantilla "non-thinking" en la documentación del proyecto (docs/prompt_format.md).

## Casos de uso

- Generación de datos de destilación: el adaptador sirve como profesor para producir filas verificadas (6.087 ya generadas) con las que entrenar estudiantes de 0.8B, 2B y 4B más ligeros y desplegables en local.
- Revisión de partidas post-partida: un usuario carga una partida de Lichess junto con el análisis de Stockfish y el modelo explica los errores, evalúa posiciones y sugiere mejoras, tarea para la que fue entrenado con recompensas verificables.
- Estudio de ajedrez asistido: el modelo puede explicar por qué una jugada es mejor que otra en posiciones concretas, apoyándose en la evaluación de Stockfish que recibe como entrada.
- Integración en la extensión de navegador Second (Chrome/Edge): el modelo da soporte al panel de revisión en el separador de Lichess, que falla cerrado (fail closed) durante partidas en vivo y acertijos.
- Aplicaciones de coaching ajedrecístico: mediante la API de texto generación, un servicio puede pedir análisis estructurados de posición y recibir veredicto, evaluación y mejor jugada en el formato definido por el proyecto.
- Plataforma de evaluación comparativa: el devset reward v3 (160 ítems) permite medir el rendimiento de otros modelos en tareas de análisis ajedrecístico con métricas programáticas (movimientos ilegales, movimientos no fundamentados, precisión de veredicto).
- Fine-tuning posterior sobre el dominio del ajedrez: el adaptador LoRA puede reutilizarse como punto de partida para otros ajustes de ajedrez o de dominios con respuestas verificables similares (cadenas de pensamiento cortas, salidas estructuradas).

## Benchmarks y rendimiento

| Evaluación | Métrica | Valor |
|---|---|---|
| Devset Reward v3 (160 ítems) | Fallo grave | 5,6% |
| Devset Reward v3 (160 ítems) | Movimientos ilegales | 0,0% |
| Devset Reward v3 (160 ítems) | Movimientos no fundamentados | 0,0% |
| Devset Reward v3 (160 ítems) | Puntuación suave media | 0,9888 |
| Devset Reward v3 (160 ítems) | Precisión de veredicto | 100,0% |
| Devset Reward v3 (160 ítems) | Longitud dentro de banda | 100,0% |
| Destilación RFT | Filas verificadas generadas | 6.087 |
| Destilación RFT | Tasa de aprobación de prompts | 91,4% |
| Destilación RFT | Movimientos ilegales | 0,28% |

No hay datos publicados de benchmarks estándar como MMLU, HumanEval o GSM8K en la información disponible. El autor ofrece informes completos en el repositorio de GitHub (eval/reports/Second-1.1-27B-dev.md), pero no se reproducen en la model card.

## Requisitos de hardware

- Entrenamiento y generación de la destilación: el autor indica Colab A100 para el entrenamiento y una L4 de 24 GB con AWQ 4-bit + vLLM LoRA para la fase de destilación RFT.
- Inferencia del modelo base completo: los 27B requieren aproximadamente 54 GB en FP16 o 27 GB en 8-bit, con lo que no cabe en tarjetas de consumo de 24 GB en precisión alta.
- Opción práctica: usar cyankiwi/Qwen3.5-27B-AWQ-4bit (alrededor de 16-17 GB) con el adaptador LoRA, lo que permite ejecutarlo en una GPU de 24 GB (RTX 3090/4090, L4, A6000).
- GPUs recomendadas para el modelo base 27B sin cuantizar: A100 80 GB, H100 80 GB o A6000 48 GB.
- Estudiantes destilados: los GGUF de 2B (Q4_K_M, unos 1,2 GB) y 4B (Q4_K_M, unos 2,5 GB) se ejecutan en CPU y GPU de consumo con llama.cpp y contexto 1024.
- Motores de despliegue: vLLM (con --enable-lora), llama.cpp para los estudiantes GGUF. No se menciona soporte para Ollama ni TGI en la información disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No hay datos disponibles en la información proporcionada para comparar con modelos similares de análisis ajedrecístico, ni se mencionan otros modelos de la misma categoría. El único punto de comparación explícito en la model card es el propio Qwen/Qwen3.5-27B como modelo base, frente al que el adaptador añade entrenamiento específico de ajedrez con RL verificado.

| Modelo | Base | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|
| Second-1.1-27B | Qwen3.5-27B | Análisis de ajedrez (profesor LoRA) | Apache 2.0 | Hugging Face |
| Qwen3.5-27B | — | Modelo generalista | No disponible | Hugging Face |
| Second-1.1-0.8B / 2B / 4B | Destilados del anterior | Análisis de ajedrez (estudiantes) | No disponible | Hugging Face (GGUF) |

## Limitaciones y advertencias

- El propio autor advierte de que las explicaciones pueden contener detalles incorrectos; para evaluación, veredicto y mejor jugada debe confiarse en Stockfish, no en el modelo.
- Solo está entrenado y validado en inglés.
- Diseñado exclusivamente para revisión de partidas y estudio: el uso en partidas en vivo viola la intención del proyecto y la extensión bloquea (fail closed) su uso en partidas y acertijos en el separador de Lichess, aunque el bloqueo no comprueba otras pestañas o ventanas.
- Al ser un adaptador LoRA, no funciona solo: requiere cargar Qwen/Qwen3.5-27B o una versión cuantizada AWQ como base.
- No hay información sobre longitud de contexto, sesgos o alucinaciones más allá del aviso del autor.
- El devset de 160 ítems es pequeño, por lo que las métricas de 100% de precisión de veredicto pueden no generalizar a posiciones o aperturas no vistas.
- Aunque la licencia es Apache 2.0 y permite uso comercial, la condición de "fair play" del proyecto (solo estudio post-partida) es una restricción de uso del ecosistema, no de la licencia.
- Las extensiones de navegador no auditan otras pestañas o ventanas, lo que deja una puerta abierta a uso indebido en vivo si el usuario lo intenta.

## Enlaces

- Hugging Face del modelo: https://huggingface.co/joebos/Second-1.1-27B
- Demo web: https://huggingface.co/spaces/joebos/second-chess-demo
- Extensión Chrome/Edge: https://chromewebstore.google.com/detail/second-local-ai-chess-coa/ddckghabjikodlmagijjaljbdcebeglb
- Página de presentación: https://kleinebossie.github.io/second
- Estudiantes GGUF: https://huggingface.co/joebos/Second-1.1-2B-GGUF · https://huggingface.co/joebos/Second-1.1-0.8B-GGUF · https://huggingface.co/joebos/Second-1.1-4B-GGUF
- Dataset de benchmark y RL: https://huggingface.co/datasets/joebos/second-chess-bench-1.1
- Código fuente e informes de evaluación: https://github.com/kleinebossie/second
- Formato de prompt: https://github.com/kleinebossie/second/blob/main/docs/prompt_format.md
- Informe de evaluación del devset: https://github.com/kleinebossie/second/blob/main/eval/reports/Second-1.1-27B-dev.md
- Bloqueo en la extensión: https://github.com/kleinebossie/second/blob/main/extension/src/lock.ts

No se han encontrado papers, blogs ni demos adicionales en la información proporcionada.
