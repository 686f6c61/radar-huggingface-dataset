# Muesli-HQ/qwen35-2b-muesli-cleanup-v15-bf16

## Resumen

qwen35-2b-muesli-cleanup-v15-bf16 es un ajuste fino completo del modelo base Qwen/Qwen3.5-2B desarrollado por Muesli-HQ, el equipo detrás de una aplicación de dictado para macOS. El modelo no es un reconocedor de voz: recibe la transcripción cruda de un sistema de speech-to-text (opcionalmente acompañada de contexto de pantalla) y devuelve el texto tal como el hablante lo habría escrito, corrigiendo errores evidentes de reconocimiento, eliminando muletillas, aplicando autocorrecciones explícitas e implícitas y dando formato a listas, correos y párrafos según la intención detectada.

Con 1.881.825.088 parámetros reales (bf16, 3,8 GB de repositorio), está pensado para ejecutarse en local dentro de la propia aplicación de dictado, no como servicio en la nube. La versión v15 se apoya en el conjunto de datos blend-v15, con 170.350 pares de limpieza, y se distribuye bajo licencia Apache 2.0, lo que permite uso comercial sin restricciones adicionales.

Su relevancia actual radica en que aborda una tarea muy concreta y medible (limpieza de transcripciones para dictado) con métricas publicadas sobre un conjunto held-out propio y sobre el banco público Voice Arena Dictation Bench, donde alcanza un 64,9 % de clips sin ninguna edición frente al 54,3 % del ASR crudo sin limpieza.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Qwen3.5, módulo de texto `qwen3_5_text`) |
| Parametros totales | 1.881.825.088 (1,88 B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada; el entrenamiento usa longitud máxima de 2.048 tokens y la generación se limita a 1.024 tokens nuevos |
| Tipos de cuantizacion | bf16 en este repositorio; existe una build MLX 8-bit publicada aparte |
| Idiomas soportados | inglés únicamente |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (bf16, 3,5 GB) |

## Arquitectura y entrenamiento

El modelo es un ajuste fino completo de todos los pesos de Qwen/Qwen3.5-2B, un transformer decoder-only de la familia Qwen3.5 orientado a texto. El entrenamiento se realizó con transformers 5.20, pesos maestros en fp32, optimizador AdamW, learning rate de 1e-5 con 200 pasos de warmup, batch efectivo de 16 y longitud máxima de 2.048 tokens, calculando la pérdida únicamente sobre la respuesta. Una época equivale a 10.647 pasos ejecutados en una sola A100 durante 4,6 horas, con una pérdida de evaluación final de 0,161.

El conjunto de datos, denominado blend-v15, contiene 170.350 pares de limpieza que cubren correo electrónico, chat, documentos, prompts para agentes de IA, código, hojas de cálculo y presentaciones, cuadros de búsqueda y dictados largos. Los datos fueron generados por modelos abiertos en Fireworks (DeepSeek, MiniMax) y por Claude, y verificados por jueces de una familia distinta (GLM 5.3, Kimi K3/K3.1). Respecto a blend-v14, se reescribieron y reverificaron unos 18.000 objetivos y se añadieron 15.354 filas nuevas para reglas revisadas: listas en correos y prompts de IA, maquetación de correos, párrafos para dictados largos, conservación de aperturas discursivas, autocorrecciones implícitas, eliminación del "like" aproximativo, formatos de moneda, identificadores, teléfonos y términos técnicos, y reparación de ciertos errores de ASR. No se utilizó ningún clip ni texto de Voice Arena para el entrenamiento.

Una innovación operativa destacable es el diseño del prompt: una única vuelta de usuario sin mensaje de sistema, con decodificación greedy (temperatura 0, `top_k=1`, sin penalización por repetición), parada en `<|im_end|>` y un bloque de contexto de aplicación opcional (`<APP-CONTEXT>`) limitado a 1.200 caracteres que el modelo debe usar solo para resolver errores evidentes, nunca para copiar contenido a la salida.

## Capacidades

- Limpieza de transcripciones de speech-to-text: corrección de errores claros de reconocimiento, eliminación de muletillas ("um", "uh", "like") y aplicación de borrados del tipo "scratch that".
- Autocorrecciones explícitas e implícitas: convierte "ten requests a minute, make that five" en "5 requests a minute".
- Formato de correo electrónico: línea de saludo, párrafos y despedida.
- Conversión de enumeraciones dictadas en listas con viñetas o numeradas cuando hay tres o más tareas o elementos, en notas, correos, prompts de IA y chat de trabajo.
- Conservación de mensajes personales como prosa, sin forzar formato de lista.
- Normalización de números, moneda, identificadores, teléfonos y términos técnicos al formato escrito ("PR #4821", "$2,400", "(312) 555-0147", "v5").
- Uso de contexto de pantalla (aplicación enfocada, campo activo, texto OCR) para resolver nombres, acrónimos y errores de transcripción evidentes.
- Generación de texto general y razonamiento heredados del modelo base Qwen3.5-2B.
- No soporta tool calling ni function calling de forma específica; no es un modelo de agentes ni de razonamiento multi-paso.
- Capacidad multilingüe limitada al inglés.

## Casos de uso

- Dictado en aplicaciones de escritorio macOS: el modelo se integra en el flujo de la app Muesli para convertir la salida cruda de Parakeet u otro ASR en texto listo para pegar en el campo activo, con una latencia mediana de 1,46 s por fila en una build MLX 8-bit sobre un Apple M5.
- Redacción de correos por voz: a partir de un dictado desordenado, el modelo aplica saludo, párrafos y despedida, y convierte enumeraciones en listas, lo que reduce la edición manual posterior.
- Notas y documentación técnica: normaliza identificadores, versiones y rutas de código ("v5", "PR #4821") y mantiene la formulación original del hablante sin parafrasear.
- Prompts para agentes de IA dictados: estructura listas de requisitos y conserva aperturas discursivas, adecuado para usuarios que redactan instrucciones complejas hablando.
- Chat de trabajo (Slack, Teams): convierte listas de tareas dictadas en elementos con viñetas, manteniendo los mensajes personales como prosa.
- Transcripción de reuniones y dictados largos: con contexto de hasta 2.048 tokens en entrenamiento, genera párrafos coherentes a partir de dictados extensos.
- Corrección posterior a ASR en pipelines propios: al ser Apache 2.0 y ejecutable en local, puede desplegarse como paso de postprocesado en cualquier sistema de reconocimiento de voz en inglés.

## Benchmarks y rendimiento

Resultados publicados por el autor sobre la build MLX 8-bit, una petición a la vez:

| Modelo | v15 held-out (258): WER % / exact % | Mediana s/fila | Voice Arena (151 clips): ZER % / AMEND % |
|---|---|---|---|
| Este modelo (v15) | 1,01 / 45,3 | 1,46 | 64,9 / 0,92 |
| Qwen3.5 2B v14 (release anterior) | 3,38 / 19,0 | 1,53 | 64,2 / 0,92 |
| Qwen3.5 0.8B v14 (release anterior) | 4,00 / 17,8 | 0,71 | 57,6 / 1,42 |
| ASR crudo, sin limpieza | no disponible | no disponible | 54,3 / 1,23 |

El conjunto v15 held-out consta de 258 filas en 11 categorías, escritas por Kimi K3.1 Pro, aceptadas por GLM 5.3 y filtradas por una revisión estricta de Claude (258 de 417 candidatas). No son dictados reales de usuarios. Voice Arena Dictation Bench usa solo la partición pública (151 de 761 clips), con transcripciones de Parakeet y puntuación mediante un juez único Claude Opus 5.5; los intervalos de confianza al 95 % agrupados por hablante son de aproximadamente ±7 puntos en ZER. ZER indica clips sin ninguna edición y AMEND la proporción de caracteres editados por el juez.

## Requisitos de hardware

- VRAM estimada en bf16: alrededor de 4 GB solo para pesos, más overhead de activaciones y caché KV; en la práctica, unos 6-8 GB para inferencia cómoda con contexto moderado.
- GPU recomendadas: A100 o H100 para entrenamiento o serving de alto throughput; RTX 4090, RTX 3090 o GPUs con 8 GB o más para inferencia en bf16.
- Cabe en GPU de consumo: sí, en tarjetas con al menos 8 GB de VRAM en bf16, y en menos memoria con cuantización de 8 o 4 bits.
- Opciones de despliegue: transformers 5.20 con `AutoModelForCausalLM` (requisito del autor), vLLM o TGI para serving, llama.cpp u Ollama si se generan pesos GGUF (no publicados en este repositorio), y MLX en Apple Silicon mediante la build `qwen35-2b-muesli-cleanup-v15-mlx-8bit`.
- Latencia y throughput: mediana de 1,46 s por fila en MLX Swift 8-bit sobre un Apple M5 con prompts de unos 550 tokens; no se han publicado cifras de throughput en GPU.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| qwen35-2b-muesli-cleanup-v15-bf16 | 1,88 B | no disponible (entrenamiento a 2.048) | Limpieza de dictado en inglés | Apache 2.0 | Hugging Face, safetensors bf16 y MLX 8-bit |
| Qwen3.5 2B v14 (Muesli) | 1,88 B (estimado) | no disponible | Limpieza de dictado en inglés | Apache 2.0 | Hugging Face |
| Qwen3.5 0.8B v14 (Muesli) | 0,8 B (aproximado) | no disponible | Limpieza de dictado en inglés | Apache 2.0 | Hugging Face |
| Qwen/Qwen3.5-2B (base) | 1,88 B | no disponible | Generación de texto general | no disponible en la información proporcionada | Hugging Face |

La comparación directa con el modelo base no es posible en la tarea de limpieza porque el base no ha sido ajustado para ella; los benchmarks publicados solo cubren las versiones v14 y v15 de Muesli.

## Limitaciones y advertencias

- Solo inglés: no soporta otros idiomas, lo que excluye su uso en dictado en castellano u otras lenguas.
- No es un reconocedor de voz: requiere una transcripción ASR previa; no procesa audio.
- Riesgo de alucinación y de paráfrasis: aunque el prompt prohíbe reescribir, el modelo puede añadir o alterar palabras; el autor recomienda una salvaguarda en la aplicación que pegue la transcripción cruda si la salida está vacía, alcanza el límite de tokens o supera tres veces la longitud de la entrada.
- El prompt debe coincidir exactamente con el de entrenamiento (una vuelta de usuario, sin mensaje de sistema, greedy, parada en `<|im_end|>`); usar una plantilla de chat por defecto degrada los resultados.
- En mlx-swift 0.33, el kernel de atención Metal `attention_nax_dsplit` falló al compilar con algunos prompts largos y detuvo el proceso; no se observó en las builds de 0.8B ni LFM3.
- v15 formatea más que v14 (listas, párrafos, dígitos), lo que puede ser indeseado en conjuntos de prueba antiguos escritos con las reglas previas.
- Los benchmarks del conjunto held-out no proceden de dictados reales de usuarios, y los de Voice Arena usan un solo juez en lugar de la mayoría 3 de 5 del leaderboard, por lo que las cifras no son directamente comparables con la clasificación pública.
- Licencia Apache 2.0: permite uso comercial y modificación, pero se recomienda conservar el aviso de licencia y verificar las condiciones del modelo base Qwen3.5-2B.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Muesli-HQ/qwen35-2b-muesli-cleanup-v15-bf16
- Build MLX 8-bit: https://huggingface.co/Muesli-HQ/qwen35-2b-muesli-cleanup-v15-mlx-8bit
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- No se han encontrado en la búsqueda web otros enlaces relevantes (paper, blog, repositorio o demo) sobre este modelo; los resultados obtenidos corresponden al alimento muesli y no guardan relación.
