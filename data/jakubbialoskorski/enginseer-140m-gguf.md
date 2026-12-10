# JakubBialoskorski/enginseer-140m-GGUF

## Resumen

Enginseer 140M es un modelo de lenguaje conversacional de 140 millones de parámetros desarrollado íntegramente desde cero por Jakub Bialoskorski como prueba de concepto. A diferencia de la mayoría de modelos publicados, no se trata de un ajuste fino sobre un modelo existente: el tokenizador, el código del modelo, el bucle de entrenamiento, el preentrenamiento, los datos de instrucción, la evaluación y la exportación a GGUF fueron construidos específicamente para este proyecto. El entrenamiento completo se realizó en una única GPU RTX 3060 de 12 GB.

El modelo emplea una arquitectura decoder compatible con Llama (RMSNorm, RoPE, SwiGLU) de 24 capas y 640 dimensiones, con una ventana de contexto de 1024 tokens y un tokenizador SentencePiece BPE propio de 32 000 entradas. Se preentrenó con 3,1 mil millones de tokens, casi todos en inglés general procedente de FineWeb-Edu y Cosmopedia, más un 1,5 % de documentación técnica de herramientas DevOps (Kubernetes, Docker, Prometheus, OpenTofu, nginx, entre otras).

Su relevancia es fundamentalmente didáctica y de investigación: demuestra que es posible completar el ciclo íntegro de entrenamiento de un modelo conversacional en hardware de consumo, con datos de licencia permisiva y resultados de calidad medibles. No está pensado como asistente de producción; el propio autor lo describe como una demostración del pipeline completo, no como un asistente útil.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder compatible con Llama (RMSNorm, RoPE, SwiGLU) |
| Parámetros totales | 139 950 720 (~140M) |
| Parámetros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 1024 tokens |
| Tipos de cuantización | Q8_0 (150 MB, recomendada), f16 (281 MB) |
| Idiomas soportados | Inglés únicamente |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (Q8_0 y f16); exportable a formato `LlamaForCausalLM` de Hugging Face |
| Capas / dimensión | 24 capas × 640 |
| Tokenizador | SentencePiece BPE propio, vocabulario de 32k |
| Plantilla de chat | ChatML (sin soporte de system prompt) |
| Tamaño del repositorio | 0,4 GB |

## Arquitectura y entrenamiento

El modelo es un decoder transformer denso de tipo Llama, con normalización RMSNorm, embeddings rotatorios (RoPE) y activación SwiGLU, implementado en PyTorch puro y exportado al formato `LlamaForCausalLM` de Hugging Face antes de convertirse con el conversor estándar de llama.cpp. Consta de 24 capas de 640 dimensiones y una ventana de contexto de 1024 tokens. El tokenizador es un BPE de SentencePiece entrenado específicamente para el proyecto con un vocabulario de 32 000 tokens.

El preentrenamiento consumió 3,1 mil millones de tokens en 44 horas sobre una RTX 3060. La composición del corpus es mayoritariamente inglés general (FineWeb-Edu, 4 de los 10 archivos de la muestra 10BT, y Cosmopedia: openstax, khanacademy, wikihow y parte de stanford), complementado con aproximadamente un 1,5 % de documentación de herramientas DevOps (Kubernetes, GitHub Actions, Docker, Prometheus, OpenTofu, nginx, OpenRC, unbound, MeshCore). El ajuste de instrucciones empleó 33 000 ejemplos de chat: un 58 % de conversaciones cortas generadas por el modelo profesor Qwen3.6-35B-A3B ejecutado localmente en llama.cpp (preguntas cotidianas, small talk, tareas creativas breves, preguntas sobre cosas inventadas que debe rechazar y mensajes en otros idiomas), un 34 % de preguntas y respuestas sobre la documentación DevOps escritas por el mismo profesor y un 9 % de chat general de oasst2. No se menciona uso de RLHF ni DPO; el ajuste es supervisado (SFT) con datos sintéticos del profesor.

## Capacidades

- Generación de texto conversacional en inglés: responde a preguntas cotidianas, mantiene small talk y produce tareas creativas breves.
- Rechazo de invenciones: se le entrenó explícitamente para declinar responder sobre cosas inventadas (31,1 % de acierto en la evaluación del profesor).
- Detección de idioma: ante mensajes en otros idiomas responde en inglés pidiendo que se escriba en inglés (99,2 % de acierto).
- Conocimiento básico de documentación DevOps (Kubernetes, Docker, Prometheus, OpenTofu, nginx, entre otras) adquirido durante el preentrenamiento y reforzado en el ajuste.
- Formato de chat ChatML con plantilla incluida en el GGUF.
- Sin soporte de tool calling ni function calling.
- Sin soporte de agentes ni razonamiento multi-paso.
- Sin modo de razonamiento (thinking), sin visión ni audio.
- Sin memoria entre conversaciones y sin acceso a internet.
- Sin soporte de system prompt: la plantilla lo descarta porque el modelo nunca lo vio durante el entrenamiento.

## Casos de uso

- Docencia y divulgación sobre entrenamiento de LLM: sirve como ejemplo completo y reproducible del ciclo íntegro (tokenizador, preentrenamiento, SFT, evaluación, exportación GGUF) para cursos y talleres, ya que todo el código está publicado en GitHub.
- Investigación sobre modelos pequeños: permite estudiar el comportamiento de un modelo de 140M con datos y evaluación controlados, comparando bits por byte en texto retenido frente a GPT-2 124M y SmolLM2-135M.
- Pruebas de pipelines de inferencia locales: al ocupar 150 MB en Q8_0, es útil para validar integraciones con llama.cpp, llama-server, Jan o LM Studio antes de desplegar modelos mayores.
- Experimentos de alineación y rechazo: su entrenamiento específico para declinar preguntas sobre cosas inventadas lo hace apropiado para estudiar técnicas de calibración y abstención en modelos pequeños.
- Generación de texto creativo breve sin requisitos de exactitud: relatos cortos, ejercicios de estilo o borradores de small talk donde la corrección factual no es crítica.
- Asistente de demostración en entornos con recursos mínimos: puede ejecutarse en CPU o en GPUs de gama baja para prototipos de interfaz de chat donde el objetivo es validar la UX, no la calidad de las respuestas.
- Evaluación de técnicas de cuantización: la disponibilidad de Q8_0 y f16 permite comparar el impacto de la cuantización en un modelo muy pequeño con contexto corto.

## Benchmarks y rendimiento

Resultados publicados por el autor. Bits por byte (bpb) en texto retenido (menor es mejor) y benchmarks zero-shot del modelo preentrenado, medidos con el mismo código:

| Modelo | Tokens de entrenamiento | bpb docs retenidos | bpb FineWeb-Edu | HellaSwag | WinoGrande | LAMBADA |
|---|---|---|---|---|---|---|
| GPT-2 124M | WebText, 40 GB de texto | 1,051 | 0,983 | 0,312 | 0,516 | 0,326 |
| SmolLM2-135M | 2T | 0,768 | 0,842 | 0,432 | 0,530 | 0,429 |
| Enginseer base, 140M | 3,1B | 0,718 | 0,949 | 0,324 | 0,528 | 0,257 |

Respuestas de chat evaluadas por el modelo profesor sobre conversaciones retenidas del ajuste de instrucciones, todas con decodificación greedy:

| Modelo | Preguntas cotidianas correctas / parciales | Rechazo de cosas inventadas | Otros idiomas → pide inglés |
|---|---|---|---|
| SmolLM2-135M-Instruct | 3,0 % / 7,0 % | 2,2 % | 0,8 % |
| Enginseer, Q8_0 | 10,0 % / 8,0 % | 31,1 % | 99,2 % |

## Requisitos de hardware

- VRAM estimada para inferencia: unos 150 MB con Q8_0 y unos 281 MB con f16, más el espacio del contexto (1024 tokens, despreciable).
- GPU recomendadas: cualquier GPU con al menos 1 GB de VRAM libre; el modelo se entrenó en una RTX 3060 de 12 GB, pero la inferencia cabe holgadamente en GPUs de gama baja (GTX 1050, RTX 3050, integradas con suficiente memoria compartida).
- Cabe en cualquier GPU de consumo actual e incluso en CPU: el tamaño de los pesos es inferior a 300 MB.
- Opciones de despliegue: llama.cpp (llama-server, llama-cli), Jan, LM Studio y cualquier aplicación basada en llama.cpp. El autor no menciona soporte para vLLM ni TGI.
- Latencia y throughput: no disponibles en la información proporcionada. El autor recomienda decodificación greedy (temperatura 0) y penalización de repetición 1,1 para evitar bucles en respuestas largas.
- Ejemplo de arranque: `llama-server -m enginseer-140m-Q8_0.gguf -c 1024 --port 8080`.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tokens de entrenamiento | Licencia | Formato | Notas |
|---|---|---|---|---|---|---|
| Enginseer 140M | 140M | 1024 | 3,1B | Apache-2.0 | GGUF | Entrenado desde cero en una RTX 3060; solo inglés; sin tool calling |
| GPT-2 124M | 124M | 1024 | ~40 GB de texto (WebText) | MIT (pesos) | safetensors, GGUF (comunidad) | Referencia histórica; peor bpb en docs retenidos (1,051 frente a 0,718) |
| SmolLM2-135M | 135M | 8192 (versión base; la instruct comparte familia) | 2T | Apache-2.0 | safetensors, GGUF | Mejor HellaSwag (0,432 frente a 0,324) y LAMBADA (0,429 frente a 0,257); mejor calidad conversacional general |

Enginseer supera a GPT-2 124M en bits por byte sobre documentos retenidos y a SmolLM2-135M en esa misma métrica, pero queda por detrás de SmolLM2 en HellaSwag y LAMBADA, y muy por detrás en calidad conversacional (10 % de respuestas correctas frente a 3 % de SmolLM2-135M-Instruct, aunque con un porcentaje de parciales similar). Su ventaja diferencial es el rechazo de invenciones (31,1 % frente a 2,2 %) y la detección de idioma (99,2 % frente a 0,8 %), capacidades entrenadas explícitamente.

## Limitaciones y advertencias

- La mayoría de las respuestas contienen al menos un detalle incorrecto; el modelo no puede hacer aritmética y conoce pocos hechos exactos.
- Sobre documentación que no ha visto, acierta solo el 0,7 % de los hechos exactos.
- Preguntas con una redacción inusual pueden desviarlo hacia respuestas fuera de tema.
- Solo inglés; los mensajes en otros idiomas reciben una respuesta breve pidiendo que se escriba en inglés.
- Contexto limitado a 1024 tokens.
- Sin soporte de herramientas, function calling ni system prompt (la plantilla lo descarta).
- Sin memoria entre conversaciones ni acceso a internet.
- Sin modo de razonamiento (thinking).
- Riesgo de bucles en respuestas largas si no se aplica decodificación greedy con penalización de repetición 1,1.
- Licencia Apache-2.0: permite uso comercial, pero el autor advierte explícitamente que no está pensado para nada donde la corrección importe; es una demostración del pipeline, no un asistente útil.
- Los datos de instrucción fueron generados por un modelo profesor (Qwen3.6-35B-A3B, Apache-2.0), lo que puede introducir sesgos y errores heredados de este.
- Sesgos específicos: no disponibles en la información proporcionada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/JakubBialoskorski/enginseer-140m-GGUF
- Repositorio con código y documentación completa: https://github.com/JakubBialoskorski/enginseer
- Dataset FineWeb-Edu: https://huggingface.co/datasets/HuggingFaceFW/fineweb-edu
- Dataset Cosmopedia: https://huggingface.co/datasets/HuggingFaceTB/cosmopedia
- Dataset oasst2: https://huggingface.co/datasets/OpenAssistant/oasst2
