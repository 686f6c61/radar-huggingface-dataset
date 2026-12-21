# Muesli-HQ/qwen35-0.8b-muesli-cleanup-v15-mlx-8bit

## Resumen

`qwen35-0.8b-muesli-cleanup-v15-mlx-8bit` es un ajuste fino del modelo Qwen3.5-0.8B, desarrollado por Muesli-HQ, especializado en la limpieza de transcripciones de voz a texto para la aplicación de dictado Muesli en macOS. El modelo recibe la salida cruda de un sistema de reconocimiento automático del habla (ASR) y devuelve el texto tal como el hablante lo habría escrito: corrige errores evidentes de reconocimiento, elimina muletillas, aplica autocorrecciones explícitas e implícitas, da formato a correos electrónicos y listas, y normaliza números, importes, identificadores y términos técnicos.

Se trata de un modelo pequeño (0,8 mil millones de parámetros) cuantizado a 8 bits en formato MLX (afín, tamaño de grupo 64, 0,78 GB), pensado para ejecutarse en local en hardware Apple Silicon. Su relevancia radica en que aborda un problema muy concreto y poco cubierto por los modelos generalistas: transformar dictado informal en texto limpio sin parafrasear ni alterar el significado, con una latencia de 0,67 segundos por fila en un Apple M5.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3.5, variante de solo texto `qwen3_5_text`, sin torre de visión) |
| Parametros totales | 0,8 mil millones (según el nombre del modelo y el modelo base Qwen/Qwen3.5-0.8B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (longitud máxima de entrenamiento: 2.048 tokens; máximo de generación: 1.024 tokens nuevos) |
| Tipos de cuantizacion | 8 bits MLX (cuantización afín, tamaño de grupo 64); existe versión bf16 de precisión completa |
| Idiomas soportados | Inglés (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | MLX safetensors (0,78 GB); versión bf16 en repositorio separado |

## Arquitectura y entrenamiento

El modelo es un ajuste fino completo de todos los pesos de Qwen/Qwen3.5-0.8B, un transformer decoder-only de solo texto. El entrenamiento se realizó con transformers 5.20, pesos maestros en fp32, optimizador AdamW, tasa de aprendizaje 1e-5 con 200 pasos de calentamiento, tamaño de lote efectivo 16, longitud máxima de 2.048 y pérdida calculada únicamente sobre la respuesta. Una época equivale a 10.647 pasos en una A100 (3,7 horas), con una pérdida de evaluación final de 0,172.

Los datos de entrenamiento, denominados blend-v15, comprenden 170.350 pares de limpieza que cubren correo electrónico, chat, documentos, prompts para agentes de IA, código, hojas de cálculo, diapositivas, cuadros de búsqueda y dictados largos. Los pares fueron redactados por modelos abiertos (DeepSeek, MiniMax) y Claude, y verificados por jueces de una familia distinta (GLM 5.3, Kimi K3/K3.1). Respecto a blend-v14, se reescribieron y reverificaron unos 18.000 objetivos y se añadieron 15.354 filas nuevas para reglas como listas en correos y prompts, formato de correo, párrafos para dictados largos, autocorrecciones implícitas y formatos de moneda, identificadores, teléfonos y términos técnicos. No se empleó ningún clip ni texto de Voice Arena en el entrenamiento.

## Capacidades

- Limpieza de transcripciones ASR: corrección de errores evidentes de reconocimiento, eliminación de muletillas ("um", "uh", "like") y aplicación de borrados del tipo "scratch that".
- Autocorrecciones explícitas e implícitas: por ejemplo, "ten requests a minute, make that five" pasa a "5 requests a minute".
- Formato de correo electrónico: línea de saludo, párrafos y despedida.
- Conversión de enumeraciones en listas cuando se dictan tres o más tareas o elementos, en notas, correos, prompts de IA y chat de trabajo; los mensajes personales se mantienen en prosa.
- Normalización de números, importes, identificadores, teléfonos y términos técnicos tal como se escribirían ("PR #4821", "$2,400", "(312) 555-0147", "v5").
- Uso opcional de contexto de aplicación en pantalla (aplicación enfocada, documento, URL, texto seleccionado, texto OCR) para resolver errores de transcripción, nombres y acrónimos, sin copiar ese contexto a la salida.
- Generación de texto conversacional en inglés con decodificación voraz (temperatura 0, top_k=1, sin penalización de repetición) y etiquetas think vacías en el prompt.
- Soporte de tool calling y de agentes: no disponible.
- Capacidades multilingües: no disponible (solo inglés).
- Visión, audio y modo de razonamiento: no disponible (el modelo no es un reconocedor de voz ni incluye torre de visión).

## Casos de uso

- Limpieza de dictado en macOS: integración directa en la aplicación Muesli para transformar la salida cruda de Parakeet (ASR) en texto listo para pegar en la aplicación activa, con una latencia de 0,67 segundos por petición en un Apple M5.
- Redacción de correos por voz: el modelo detecta la intención de correo y aplica saludo, párrafos y despedida, además de convertir enumeraciones en listas, lo que permite dictar un correo completo sin edición posterior.
- Notas y prompts para IA generados por voz: convierte tres o más tareas o elementos dictados en listas con viñetas o numeradas, manteniendo la fraseología original del hablante.
- Mensajes de chat de trabajo: normaliza identificadores de incidencias, versiones y términos técnicos ("PR #4821", "v5") y elimina muletillas, manteniendo el mensaje como prosa.
- Dictado de datos sensibles a formato: importes ("$2,400"), números de teléfono ("(312) 555-0147") e identificadores se escriben con el formato tipográfico correcto, reduciendo errores en formularios y hojas de cálculo.
- Autocorrección durante el dictado: frases como "ten requests a minute, make that five" se resuelven a "5 requests a minute", útil en reuniones y toma de notas en tiempo real.
- Desambiguación con contexto de pantalla: al recibir el nombre de la aplicación, el documento enfocado o el texto OCR seleccionado, el modelo corrige nombres propios y acrónimos mal transcritos sin copiar ese contexto a la salida.

## Benchmarks y rendimiento

| Modelo | v15 held-out (258): WER % / exact % | Mediana s/fila | Voice Arena (151 clips): ZER % / AMEND % |
|---|---|---|---|
| Este modelo (v15) | 1,21 / 46,1 | 0,67 | 65,6 / 0,79 |
| Qwen3.5 2B v14 (versión anterior) | 3,38 / 19,0 | 1,53 | 64,2 / 0,92 |
| Qwen3.5 0.8B v14 (versión anterior) | 4,00 / 17,8 | 0,71 | 57,6 / 1,42 |
| ASR crudo, sin limpieza | no disponible | no disponible | 54,3 / 1,23 |

Notas sobre la evaluación: el conjunto v15 held-out consta de 258 filas en 11 categorías, escritas por Kimi K3.1 Pro, aceptadas por GLM 5.3 y filtradas por una revisión estricta de Claude (258 de 417); no son dictados reales de usuarios. Voice Arena Dictation Bench usa solo la partición pública (151 de 761 clips, no es un envío al leaderboard), con transcripciones de Parakeet y sin contexto de pantalla, evaluadas con el juez AMEND usando un único Claude Opus 5.5 (el leaderboard usa mayoría 3 de 5). ZER es el porcentaje de clips que no requieren ninguna edición; AMEND es la proporción de caracteres editados por el juez. Los intervalos de confianza del 95 % agrupados por hablante son de aproximadamente ±7 puntos de ZER. La velocidad se midió con MLX Swift 8 bits en un Apple M5 con prompts de aproximadamente 550 tokens.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,78 GB para los pesos en 8 bits MLX, más el espacio de trabajo del runtime y la caché KV (no cuantificada en la información disponible).
- GPU recomendadas: Apple Silicon (medición oficial en Apple M5); no se han publicado datos para GPU NVIDIA.
- ¿Cabe en GPU de consumo? Sí, en equipos Apple Silicon con memoria unificada; para GPU NVIDIA de consumo no hay datos publicados.
- Opciones de despliegue: MLX Swift (mlx-swift-lm 3.32.3 o superior, tipo de modelo `qwen3_5_text`). La versión publicada de mlx-lm para Python (0.32.2) no registra `qwen3_5_text`. Con swift-transformers <= 1.3.2 es necesario mapear `tokenizer_class` `Qwen3_5Tokenizer` a `Qwen2Tokenizer` (mismo BPE a nivel de byte). vLLM, llama.cpp, Ollama y TGI: no disponible.
- Latencia y throughput estimados: mediana de 0,67 segundos por fila en Apple M5 con MLX Swift 8 bits y prompts de aproximadamente 550 tokens, procesando una petición cada vez. No se ha publicado throughput agregado.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento (v15 held-out WER % / exact %) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este modelo (v15, 0.8B 8-bit MLX) | 0,8B | no disponible (entrenamiento 2.048) | 1,21 / 46,1 | Apache 2.0 | Hugging Face, formato MLX |
| Qwen3.5 0.8B v14 (versión anterior) | 0,8B | no disponible | 4,00 / 17,8 | Apache 2.0 | Hugging Face |
| Qwen3.5 2B v14 (versión anterior) | 2B | no disponible | 3,38 / 19,0 | Apache 2.0 | Hugging Face |
| ASR crudo sin limpieza | no aplica | no aplica | no disponible (Voice Arena ZER 54,3 %) | no aplica | no aplica |

La comparativa se limita a las versiones anteriores del mismo linaje, ya que no se han identificado en la información disponible otros modelos de limpieza de dictado comparables. El modelo v15 reduce el WER del 0.8B v14 de 4,00 % a 1,21 % y multiplica por más de dos el porcentaje de salidas exactas (de 17,8 % a 46,1 %), con una latencia ligeramente inferior (0,67 s frente a 0,71 s) y mejor ZER en Voice Arena que el modelo de 2B (65,6 % frente a 64,2 %).

## Limitaciones y advertencias

- Solo inglés: no se ha entrenado ni evaluado para otros idiomas.
- Es un modelo de limpieza, no un reconocedor de voz: requiere la salida de un sistema ASR como entrada.
- El prompt debe coincidir exactamente con el de entrenamiento (un turno de usuario, sin mensaje de sistema, decodificación voraz, máximo 1.024 tokens nuevos, parada en `<|im_end|>`); el autor recomienda construir la cadena manualmente en lugar de confiar en un motor de plantillas de chat.
- El conjunto de evaluación held-out no son dictados reales de usuarios, sino filas generadas por modelos y filtradas por jueces; los resultados pueden no trasladarse directamente a producción.
- Los resultados de Voice Arena corresponden a una partición pública de 151 clips y a un único juez, no a un envío oficial al leaderboard; los intervalos de confianza son de aproximadamente ±7 puntos de ZER.
- Riesgo de alucinación y de paráfrasis: el prompt prohíbe explícitamente reescribir o añadir palabras, pero no se han publicado tasas de fallo en ese aspecto.
- El autor recomienda una guarda en la aplicación: si la salida está vacía o alcanza el límite de tokens, debe gestionarse en el lado de la aplicación (la model card está truncada en ese punto).
- Restricciones de licencia: Apache 2.0 permite uso comercial con atribución y conservación del aviso de licencia.
- Compatibilidad de runtime limitada: requiere mlx-swift-lm 3.32.3 o superior; la versión publicada de mlx-lm para Python no soporta el tipo de modelo.
- No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Muesli-HQ/qwen35-0.8b-muesli-cleanup-v15-mlx-8bit
- Versión bf16 de precisión completa: https://huggingface.co/Muesli-HQ/qwen35-0.8b-muesli-cleanup-v15-bf16
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B
- Blog del autor sobre el entrenamiento: https://muesli.works/blog/dictation-cleanup-models/
- Resultados de búsqueda web: las búsquedas sobre "Muesli" devolvieron únicamente páginas sobre el alimento (Wikipedia, mymuesli, Marmiton, Top Santé), sin relación con el modelo; no se han encontrado otros enlaces relevantes.
