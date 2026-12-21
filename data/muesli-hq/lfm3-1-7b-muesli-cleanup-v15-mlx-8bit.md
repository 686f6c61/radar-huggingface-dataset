# Muesli-HQ/lfm3-1.7b-muesli-cleanup-v15-mlx-8bit

## Resumen

`lfm3-1.7b-muesli-cleanup-v15-mlx-8bit` es un ajuste fino (full fine-tune) del modelo base `LiquidAI/LFM3-1.7B` desarrollado por Muesli-HQ para una tarea muy concreta: la limpieza de transcripciones de voz a texto (dictado) en la app macOS Muesli. Recibe la salida cruda de un ASR, opcionalmente acompañada de contexto de pantalla (aplicación enfocada, documento, texto OCR), y devuelve el texto que el hablante habría escrito: corrige errores claros de reconocimiento, elimina muletillas, aplica autocorrecciones explícitas e implícitas, y da formato a correos, listas, notas y mensajes.

El modelo se distribuye en formato MLX cuantizado a 8 bits (afín, grupo 64, 1,7 GB) y está pensado para inferencia local en Apple Silicon, no para servidores GPU. Su relevancia radica en que demuestra que un modelo de 1,7B parámetros puede resolver con alta precisión una tarea de post-procesado de voz muy sensible a la fidelidad, superando en sus propias métricas a alternativas de mayor tamaño como Qwen3.5 2B en la tarea de limpieza de dictado.

La ficha se limita a los datos publicados por el autor en la model card y en los metadatos de Hugging Face; cualquier aspecto no documentado se marca como no disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LFM3 (familia Liquid Foundation Model 3); detalles internos de la arquitectura no disponibles |
| Parametros totales | 1,7B (según nombre del modelo y base `LiquidAI/LFM3-1.7B`); recuento sin verificar |
| Parametros activos | No aplica / no disponible |
| Longitud de contexto | No disponible (entrenamiento con longitud máxima 2.048 tokens; generación limitada a 1.024 tokens nuevos) |
| Tipos de cuantizacion | 8-bit afín, group size 64 (MLX); existe versión bf16 de precisión completa |
| Idiomas soportados | Inglés (`en`) |
| Licencia | LFM Open License v1.0 (`other`, `lfm1.0`) |
| Formato de pesos | MLX safetensors (cuantizado 8-bit); versión bf16 en repo separado |

## Arquitectura y entrenamiento

El modelo parte de `LiquidAI/LFM3-1.7B`, un modelo de la familia LFM3 de LiquidAI. La model card no describe en detalle la arquitectura interna (si es transformer puro, híbrido o con atención lineal), por lo que ese dato queda como no disponible. El ajuste es un full fine-tune de todos los pesos con transformers 5.20, pesos maestros en fp32, optimizador AdamW, learning rate 1e-5 con 200 pasos de warmup, batch efectivo 16 y longitud máxima 2.048, con la pérdida calculada solo sobre la respuesta. Una época equivalió a 10.647 pasos en una A100 (4,2 horas). La pérdida final de evaluación fue 0,137, aunque el autor advierte que el split de evaluación conserva objetivos de estilo antiguo y no es comparable con las pérdidas de la versión v14.

El entrenamiento se realizó sobre `blend-v15`, un conjunto de 170.350 pares de limpieza que cubren correos, chat, documentos, prompts de agentes de IA, código, hojas de cálculo, presentaciones, cajas de búsqueda y dictados largos. Los pares fueron generados por modelos abiertos en Fireworks (DeepSeek, MiniMax) y Claude, y verificados por jueces de una familia distinta (GLM 5.3, Kimi K3/K3.1). `blend-v15` es una revisión de `blend-v14` con una especificación escrita revisada: unos 18.000 objetivos de v14 se reescribieron y re-verificaron, y se añadieron 15.354 filas nuevas para las reglas nuevas (listas en correos y prompts de IA, diseño de correos, párrafos para dictados largos, aperturas discursivas conservadas, autocorrecciones implícitas, eliminación de "like" aproximativo, formatos de moneda/ID/teléfono/términos técnicos y reparación de ciertos errores de ASR). No se usó ningún clip ni texto de Voice Arena para el entrenamiento.

## Capacidades

- Limpieza de transcripciones ASR: corrección de errores claros de reconocimiento, eliminación de muletillas ("um", "uh", "like") y aplicación de autocorrecciones explícitas e implícitas ("diez peticiones por minuto, mejor cinco" → "5 peticiones por minuto").
- Formato de correos: línea de saludo, párrafos y despedida.
- Conversión de 3 o más tareas o elementos separados en listas, en notas, correos, prompts de IA y chat de trabajo.
- Conservación de mensajes personales como prosa, sin forzar listas.
- Escritura de números, importes, identificadores, teléfonos y términos técnicos tal como se teclearían ("PR #4821", "$2,400", "(312) 555-0147", "v5").
- Uso opcional de contexto de pantalla (`<APP-CONTEXT>`) para resolver errores obvios, nombres, acrónimos e intención de formato, sin copiar ese contexto a la salida.
- Generación de texto conversacional en inglés; modo de razonamiento desactivado mediante etiquetas think vacías en el prompt de entrenamiento.
- No dispone de tool calling, function calling, capacidades de agente multi-paso, visión, audio ni multilingüismo más allá del inglés, según la información disponible.

## Casos de uso

- Dictado en macOS: integración en la app Muesli para convertir la salida cruda del ASR (por ejemplo, Parakeet) en texto listo para pegar en el campo activo, con corrección de errores y formato automático según el tipo de contenido.
- Redacción de correos por voz: el modelo detecta la intención de correo, aplica saludo, párrafos y despedida, y convierte enumeraciones dictadas en listas, reduciendo la edición manual posterior.
- Notas y listas de tareas: al dictar tres o más elementos separados, el modelo los presenta como lista en notas o chat de trabajo, manteniendo la prosa cuando el contenido es un mensaje personal.
- Prompts para agentes de IA: el modelo aplica formato de lista y corrige términos técnicos en prompts dictados, lo que resulta útil para usuarios que redactan instrucciones a asistentes por voz.
- Contexto de pantalla para desambiguación: en un editor de código o en un navegador, el bloque `<APP-CONTEXT>` permite corregir nombres de variables, acrónimos o referencias visibles sin que el modelo copie texto no dictado.
- Eliminación de muletillas en grabaciones: para transcripciones de reuniones o entrevistas en inglés, el modelo limpia repeticiones y aperturas discursivas aproximativas, manteniendo el fraseo original del hablante.
- Normalización de datos sensibles dictados: importes, números de teléfono, identificadores y versiones se escriben en el formato tecleado, lo que simplifica su uso en formularios y sistemas de gestión.

## Benchmarks y rendimiento

| Modelo | v15 held-out (258): WER % / exact % | Mediana s/fila | Voice Arena (151 clips): ZER % / AMEND % |
|---|---|---|---|
| **este modelo (v15)** | **1,02 / 47,7** | 1,04 | **67,5 / 0,61** |
| Qwen3.5 2B v14 (release anterior) | 3,38 / 19,0 | 1,53 | 64,2 / 0,92 |
| Qwen3.5 0.8B v14 (release anterior) | 4,00 / 17,8 | 0,71 | 57,6 / 1,42 |
| Raw ASR, sin limpieza | - | - | 54,3 / 1,23 |

Notas del autor sobre la evaluación: el conjunto v15 held-out tiene 258 filas en 11 categorías, escritas por Kimi K3.1 Pro, aceptadas por GLM 5.3 y filtradas por una revisión estricta de Claude (258 de 417); no son dictados reales de usuarios. Voice Arena Dictation Bench usa solo el split público (151 de 761 clips, no es un envío al leaderboard), con transcripciones de Parakeet unified ASR y sin contexto de pantalla, evaluado con un único juez Claude Opus 5.5 (el leaderboard usa mayoría 3 de 5). ZER es el porcentaje de clips que no requieren ninguna edición; AMEND es la proporción de caracteres editados por el juez. Los intervalos de confianza del 95 % agrupados por hablante son de aproximadamente ±7 puntos de ZER. La velocidad se midió con MLX Swift 8-bit en un Apple M5 Mac con prompts de v15 held-out (~550 tokens).

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: el repo ocupa 1,9 GB y el autor indica 1,7 GB para los pesos MLX 8-bit; el consumo real de memoria en tiempo de ejecución no está documentado.
- GPU recomendadas: el modelo está en formato MLX y se ejecuta en Apple Silicon (medido en un Apple M5 Mac); no hay datos de ejecución en GPU NVIDIA.
- Cabe en GPU de consumo: no aplica en el sentido habitual, ya que MLX está orientado a Apple Silicon; en Mac con memoria unificada de 8 GB o superior debería caber, aunque el autor no publica requisitos mínimos.
- Opciones de despliegue: MLX Swift con `mlx-swift-lm` 3.33.0 o superior (soporte LFM3, ml-explore/mlx-swift-lm#750/#756, requiere mlx-swift 0.33) y `swift-transformers` 1.4.0 o superior (BPE `ignore_merges`, #397). La versión publicada de `mlx-lm` para Python (0.32.2) todavía no carga `lfm3`.
- Latencia y throughput: mediana de 1,04 s por fila en Apple M5 Mac con prompts de ~550 tokens y una petición cada vez; no hay datos de throughput por lotes.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en limpieza de dictado (v15 held-out) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| **lfm3-1.7b-muesli-cleanup-v15-mlx-8bit** | 1,7B | No disponible (entrenamiento a 2.048) | WER 1,02 % / exact 47,7 %; Voice Arena ZER 67,5 % | LFM Open License v1.0 | Hugging Face, formato MLX 8-bit y bf16 |
| Qwen3.5 2B v14 (release anterior de Muesli) | 2B (aprox.) | No disponible | WER 3,38 % / exact 19,0 %; ZER 64,2 % | No disponible | No disponible en la información proporcionada |
| Qwen3.5 0.8B v14 (release anterior de Muesli) | 0,8B (aprox.) | No disponible | WER 4,00 % / exact 17,8 %; ZER 57,6 % | No disponible | No disponible en la información proporcionada |

La comparativa se limita a las versiones anteriores del mismo producto que el autor incluye en su tabla de resultados; no se dispone de datos de otros modelos de limpieza de dictado en la información proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados por el autor; el modelo se entrenó con pares generados por modelos (DeepSeek, MiniMax, Claude) y verificados por GLM y Kimi, lo que puede introducir sesgos de estilo de esos modelos.
- Riesgo de alucinación: el prompt de entrenamiento prohíbe parafrasear, añadir palabras o cambiar el significado, pero no hay evaluación independiente de fidelidad semántica fuera del conjunto v15 held-out.
- Limitaciones de contexto e idioma: solo inglés; el prompt debe construirse manualmente con el formato exacto de entrenamiento (`<|startoftext|><|im_start|>user`, sin mensaje de sistema, decodificación greedy, temperatura 0, `top_k=1`, sin penalización de repetición, máximo 1.024 tokens nuevos, parada en `<|im_end|>`); el contexto de pantalla se recorta a 1.200 caracteres.
- Restricciones de licencia: LFM Open License v1.0; el uso comercial es gratuito solo para organizaciones con ingresos anuales inferiores a 10 millones de dólares (la model card se corta en ese punto, por lo que las condiciones completas deben consultarse en el archivo `LICENSE`).
- Compatibilidad de runtime: requiere `mlx-swift-lm` 3.33.0 o superior y `swift-transformers` 1.4.0 o superior; `mlx-lm` 0.32.2 de Python no carga `lfm3`, lo que limita el despliegue fuera de Swift/Apple.
- Evaluación: los conjuntos de evaluación no son dictados reales de usuarios, y el juez de Voice Arena es un único modelo (Claude Opus 5.5) frente a la mayoría 3 de 5 del leaderboard; los intervalos de confianza de ZER son de aproximadamente ±7 puntos.
- El recuento de parámetros de Hugging Face está sin verificar y no debe usarse para inferir tamaño de pesos ni VRAM.

## Enlaces

- Hugging Face: https://huggingface.co/Muesli-HQ/lfm3-1.7b-muesli-cleanup-v15-mlx-8bit
- Versión bf16: https://huggingface.co/Muesli-HQ/lfm3-1.7b-muesli-cleanup-v15-bf16
- Modelo base: https://huggingface.co/LiquidAI/LFM3-1.7B
- Blog del autor sobre el entrenamiento: https://muesli.works/blog/dictation-cleanup-models/
- Repositorio mlx-swift-lm: https://github.com/ml-explore/mlx-swift-lm (issues #750 y #756)
- Licencia LFM Open License v1.0: archivo `LICENSE` en el repositorio de Hugging Face
