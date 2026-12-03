# Muesli-HQ/qwen35-2b-muesli-cleanup-v15-mlx-8bit

## Resumen

qwen35-2b-muesli-cleanup-v15-mlx-8bit es un ajuste fino especializado del modelo Qwen/Qwen3.5-2B desarrollado por Muesli-HQ para la limpieza de transcripciones de dictado en la aplicación macOS Muesli. El modelo recibe la salida cruda de un sistema de reconocimiento automático del habla (ASR) y, opcionalmente, contexto de la pantalla (aplicación enfocada, texto seleccionado, OCR), y devuelve el texto que el hablante habría escrito: corrige errores de reconocimiento, elimina muletillas, aplica autocorrecciones explícitas e implícitas, formatea correos y listas, y normaliza números, importes, identificadores y términos técnicos.

Se trata de un modelo de 1.881.825.088 parámetros (2B) basado en la arquitectura Qwen3.5 (decoder transformer de texto, sin torre de visión), convertido a formato MLX de 8 bits por grupos de 64 (afín) mediante `MLXLMCommon.convert` de mlx-swift-lm. El repositorio ocupa 2,0 GB y la licencia es Apache 2.0, lo que permite uso comercial. El modelo está pensado para ejecución local en dispositivos Apple (on-device), lo que resulta relevante para aplicaciones de dictado que requieren baja latencia y privacidad de datos.

La relevancia actual radica en su enfoque de producto: no es un modelo conversacional general, sino una tarea de transformación textual acotada con prompt fijo y decodificación greedy. Según la model card, alcanza un 1,01 % de WER y un 45,3 % de coincidencia exacta en su conjunto de prueba held-out de 258 filas, y un 64,9 % de clips sin ediciones en el split público de Voice Arena Dictation Bench.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder (Qwen3.5 text-only, tipo `qwen3_5_text`, sin vision tower) |
| Parametros totales | 1.881.825.088 (~2B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (entrenamiento con max length 2.048) |
| Tipos de cuantizacion | 8-bit afín, group size 64 (build MLX); pesos bf16 completos en repo separado |
| Idiomas soportados | en (solo ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (MLX, 8-bit); repo bf16 separado |

## Arquitectura y entrenamiento

El modelo es un decoder transformer de la familia Qwen3.5 en su variante solo texto (`qwen3_5_text`), es decir, sin torre de visión. Se ha convertido a MLX de 8 bits con cuantización afín y tamaño de grupo 64, generando un artefacto de 1,9 GB optimizado para mlx-swift-lm 3.32.3 o superior. El repositorio incluye también la referencia a los pesos en bf16 completos.

El entrenamiento consistió en un ajuste fino completo de todos los pesos desde Qwen/Qwen3.5-2B (transformers 5.20, pesos maestros en fp32, AdamW, lr 1e-5 con 200 pasos de calentamiento, batch efectivo 16, longitud máxima 2.048, pérdida solo sobre la respuesta). Una época equivale a 10.647 pasos en una A100 (4,6 h), con pérdida final de evaluación de 0,161. Los datos, denominados blend-v15, suman 170.350 pares de limpieza que cubren correo, chat, documentos, prompts de agentes de IA, código, hojas de cálculo y diapositivas, cajas de búsqueda y dictados largos. Fueron generados por modelos abiertos en Fireworks (DeepSeek, MiniMax) y Claude, y verificados por jueces de otra familia (GLM 5.3, Kimi K3/K3.1). Respecto a blend-v14, se reescribieron y reverificaron unos 18.000 objetivos y se añadieron 15.354 filas nuevas para las reglas revisadas. No se usaron clips ni texto de Voice Arena en el entrenamiento.

## Capacidades

- Limpieza de transcripciones ASR: corrección de errores evidentes de reconocimiento, eliminación de muletillas (um, uh, like) y aplicación de borrados tipo "scratch that".
- Aplicación de autocorrecciones explícitas e implícitas: por ejemplo, "ten requests a minute, make that five" pasa a "5 requests a minute".
- Formateo de correos: línea de saludo, párrafos y despedida.
- Conversión de enumeraciones en listas: cuando se dictan tres o más tareas o elementos separados, genera listas en notas, correos, prompts de IA y chat de trabajo; mantiene los mensajes personales en prosa.
- Normalización de números, importes, identificadores, teléfonos y términos técnicos con el formato escrito: "PR #4821", "$2,400", "(312) 555-0147", "v5".
- Uso de contexto de pantalla opcional (`<APP-CONTEXT>`: aplicación enfocada, campo de documento, texto OCR) para resolver errores de transcripción, nombres y acrónimos, sin copiar el contexto a la salida.
- Generación de texto y conversación en ingles dentro del pipeline `text-generation`.
- No soporta tool calling ni function calling de forma nativa según la informacion disponible; es una tarea de transformación textual con prompt fijo.

## Casos de uso

- Dictado en macOS: integración en la aplicación Muesli para convertir la salida cruda de ASR en texto listo para insertar en el campo activo, con latencia mediana de 1,46 s por fila en un Apple M5 con MLX 8-bit.
- Redacción de correos por voz: el modelo estructura saludo, párrafos y despedida a partir de un dictado desordenado, adecuado para usuarios que redactan correo hablando.
- Notas y listas de tareas: convierte enumeraciones dictadas en listas con viñetas cuando hay tres o más elementos, manteniendo prosa en mensajes personales.
- Prompts para agentes de IA: limpia y estructura dictados destinados a herramientas de IA, aplicando listas y formato cuando el usuario enumera requisitos.
- Chat de trabajo: normaliza identificadores técnicos, números de ticket y términos de código ("PR #4821", "v5") en conversaciones de equipo.
- Dictado largo en documentos: produce párrafos coherentes para dictados extensos, con corrección de muletillas y autocorrecciones sin parafrasear el contenido original.
- Transcripción asistida con contexto de pantalla: usa el texto OCR y el campo enfocado para resolver nombres propios o acrónimos mal reconocidos por el ASR, útil en aplicaciones con terminología específica.

## Benchmarks y rendimiento

| Modelo | v15 held-out (258): WER % / exact % | Mediana s/fila | Voice Arena (151 clips): ZER % / AMEND % |
|---|---|---|---|
| Este modelo (v15) | 1,01 / 45,3 | 1,46 | 64,9 / 0,92 |
| Qwen3.5 2B v14 (release anterior) | 3,38 / 19,0 | 1,53 | 64,2 / 0,92 |
| Qwen3.5 0.8B v14 (release anterior) | 4,00 / 17,8 | 0,71 | 57,6 / 1,42 |
| ASR crudo, sin limpieza | no disponible | no disponible | 54,3 / 1,23 |

Notas de la model card: el conjunto v15 held-out consta de 258 filas en 11 categorías, escritas por Kimi K3.1 Pro, aceptadas por GLM 5.3 y filtradas por una revisión estricta de Claude (258 de 417); no son dictados reales de usuarios. Voice Arena usa solo el split público (151 de 761 clips) con transcripciones Parakeet y un único juez Claude Opus 5.5, con intervalos del 95 % agrupados por hablante de aproximadamente ±7 puntos ZER. La velocidad se midió con MLX Swift 8-bit en un Apple M5 con prompts de ~550 tokens.

## Requisitos de hardware

- VRAM/espacio estimado: el artefacto MLX 8-bit ocupa 1,9 GB, por lo que la inferencia cabe holgadamente en memoria unificada de equipos Apple.
- GPU recomendadas: el formato es MLX, orientado a Apple Silicon (M-series); la model card cita un Apple M5 para las mediciones. Para GPUs NVIDIA no se proporciona build compatible en la informacion disponible.
- Cabe en GPU de consumo: si, en equipos Apple Silicon con al menos ~2-3 GB de memoria disponible para el modelo.
- Opciones de despliegue: mlx-swift-lm 3.32.3 o superior (tipo `qwen3_5_text`); el mlx-lm de Python publicado (0.32.2) no registra `qwen3_5_text`. Con swift-transformers <= 1.3.2 hay que mapear `tokenizer_class` `Qwen3_5Tokenizer` a `Qwen2Tokenizer`.
- Latencia y throughput: mediana de 1,46 s por fila en el conjunto held-out v15 (~550 tokens de prompt) con MLX Swift 8-bit en un Apple M5, una petición a la vez.
- Advertencia técnica: en mlx-swift 0.33 el kernel de atención Metal `attention_nax_dsplit` falló al compilar en algunos prompts largos (un bloque de 40 filas de un test de prompts largos de IA) y detuvo el proceso; no se observó con los builds de 0.8B ni LFM3.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | WER v15 held-out | ZER Voice Arena | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Este modelo (v15, MLX 8-bit) | ~2B | no disponible | 1,01 % | 64,9 % | apache-2.0 | Hugging Face (MLX) |
| Qwen3.5 2B v14 | ~2B | no disponible | 3,38 % | 64,2 % | apache-2.0 | Hugging Face |
| Qwen3.5 0.8B v14 | ~0,8B | no disponible | 4,00 % | 57,6 % | apache-2.0 | Hugging Face |
| ASR crudo sin limpieza | no aplica | no aplica | no disponible | 54,3 % | no aplica | no aplica |

La comparativa se limita a las versiones anteriores del mismo autor recogidas en la model card; no se dispone de datos de otros modelos de limpieza de dictado en la informacion proporcionada.

## Limitaciones y advertencias

- Solo ingles: el modelo no soporta otros idiomas.
- Tarea acotada: es exclusivamente limpieza de transcripciones, no un modelo conversacional general ni un sistema de reconocimiento del habla.
- Prompt estricto: requiere un único turno de usuario, sin mensaje de sistema, decodificación greedy (temperature 0 / top_k=1, sin penalización de repetición), máximo 1.024 tokens nuevos y parada en `<|im_end|>`; construir la cadena manualmente en lugar de confiar en un motor de plantillas de chat.
- Riesgo de alucinación: aunque el prompt prohíbe parafrasear o añadir palabras, el modelo podría introducir cambios no deseados en textos ambiguos; la model card no reporta tasas de alucinación específicas.
- Sesgos: no se documentan sesgos conocidos en la informacion proporcionada; los datos de entrenamiento provienen de modelos generadores (DeepSeek, MiniMax, Claude) y podrían heredar sesgos de estos.
- Dependencia de runtime: requiere mlx-swift-lm 3.32.3 o superior; el mlx-lm de Python publicado no lo soporta. El fallo del kernel Metal en mlx-swift 0.33 con prompts largos puede detener el proceso en producción.
- Licencia Apache 2.0: permite uso comercial, pero el modelo base Qwen3.5-2B debe verificarse por separado en cuanto a sus propios términos.
- Evaluación limitada: los conjuntos de prueba no son dictados reales de usuarios y el split de Voice Arena es parcial (151 de 761 clips), con intervalos de confianza amplios (±7 puntos ZER).

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Muesli-HQ/qwen35-2b-muesli-cleanup-v15-mlx-8bit
- Pesos bf16 completos: https://huggingface.co/Muesli-HQ/qwen35-2b-muesli-cleanup-v15-bf16
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Repositorio mlx-swift-lm: no disponible en la informacion proporcionada
- Paper o blog tecnico: no disponible en la informacion proporcionada
- Demo: no disponible en la informacion proporcionada
