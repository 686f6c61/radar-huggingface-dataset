# donedynamics/Qwen3.8-27B-heretic-VL-MLX-4bit

## Resumen

Qwen3.8-27B-heretic-VL-MLX-4bit es una conversión cuantizada a 4 bits en formato MLX del modelo trohrbaugh/Qwen3.8-27B-heretic-ara, publicada por el usuario donedynamics para su ejecución en Apple Silicon. El modelo conserva el torre de visión intacto, por lo que es multimodal (image-text-to-text), y deriva en última instancia de Qwen/Qwen3.8-27B, al que se le ha practicado una eliminación quirúrgica del comportamiento de rechazo (técnica conocida como abliteration o "heretic"). El resultado es un modelo de 27.781 millones de parámetros que responde a peticiones que un modelo alineado convencionalmente declinaría.

La relevancia de esta ficha radica en dos aspectos. Por un lado, es una de las pocas conversiones MLX que mantienen el codificador visual funcional (333 de los 2180 tensores pertenecen a vision_tower), lo que permite inferencia multimodal local en equipos Mac con chip de la serie M. Por otro, incorpora la cabeza de predicción multi-token (MTP) de Qwen, que actúa como mecanismo de decodificación especulativa y multiplica el throughput de generación entre 2,3 y 6,2 veces según el escenario.

El modelo se distribuye bajo licencia Apache 2.0, ocupa 15,0 GB en disco (3 shards) y requiere la librería mlx-vlm, no mlx-lm, ya que esta última descartaría silenciosamente la torre de visión. Está pensado para desarrolladores que necesitan un modelo multimodal sin restricciones de contenido ejecutándose íntegramente en local sobre hardware Apple.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (Qwen3.5) con torre de visión y cabeza MTP; formato MLX |
| Parámetros totales | 27.781.427.952 (27,78 mil millones) |
| Parámetros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible (la model card menciona pruebas con prompts de 4K, 32K y 128K tokens) |
| Tipos de cuantización | 4 bits (4,695 bits/peso); existen builds de 6 bits, 8 bits y bf16 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX), 3 shards; incluye `model-mtp.safetensors` separado |

## Arquitectura y entrenamiento

La arquitectura subyacente es un transformer multimodal de la familia Qwen3.5, con una torre de visión dedicada (`vision_config` presente, 333 tensores en `vision_tower`) y una cabeza de predicción multi-token (MTP) compuesta por una capa densa y 15 tensores, tomada del repositorio fuente heretic. Esta cabeza MTP funciona como decodificador especulativo: propone varios tokens por adelantado y el modelo completo los verifica en una sola pasada forward, de modo que cada token sigue siendo una decisión del modelo principal, pero se aceptan varios por paso. La cabeza se distribuye en un shard independiente (`model-mtp.safetensors`).

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo etapas de RLHF o DPO en el modelo original. La modificación "heretic" consiste en la eliminación quirúrgica del comportamiento de rechazo del modelo base; esta conversión MLX no añade alineación ni la retira, solo cambia formato y precisión. La model card advierte que la cabeza MTP se entrenó sobre el modelo original y se mantiene tal cual se publicó, aunque las métricas de aceptación se midieron sobre este build. El proceso de cuantización a 4 bits se realizó con herramientas MLX y requiere mlx-lm 0.32.0 o superior y mlx-vlm; versiones anteriores de mlx-lm (0.31.x) interpretan la cabeza MTP como señal de checkpoint no convertido, desplazan los pesos de normalización y generan texto corrupto.

## Capacidades

- Generación de texto conversacional multi-turno.
- Comprensión de imágenes (image-text-to-text): descripción de contenido visual, lectura de texto en imágenes y localización de formas y colores; verificado con una imagen de prueba que contenía tres figuras geométricas y dos cadenas de texto.
- Razonamiento explícito mediante modo thinking, activado por defecto a través de la plantilla de chat, con parámetros `enable_thinking` y `reasoning_effort`.
- Decodificación especulativa mediante cabeza MTP, con aceleraciones de hasta 6,24x en tareas de edición de copia y aceptación de borradores del 76-100 %.
- Respuesta sin rechazos ante peticiones que un modelo alineado declinaría (comportamiento abliterated).
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible en la información proporcionada.

## Casos de uso

- Análisis de documentos escaneados en local: el modelo puede recibir una imagen de un documento y extraer texto y estructura, gracias a la torre de visión conservada y a la ventana de contexto que admite prompts de hasta 128K tokens según las pruebas del autor. Adecuado para flujos de digitalización en equipos Mac sin enviar datos a la nube.
- Asistencia técnica sobre capturas de pantalla: un desarrollador puede enviar una captura de un error o de una interfaz y obtener una explicación o un diagnóstico; la capacidad de lectura de texto en imágenes está verificada explícitamente en la model card.
- Generación de código y edición de fragmentos largos: con la cabeza MTP activada, las tareas de edición de copia alcanzan 238,7 tok/s con un 100 % de aceptación de borradores, lo que lo hace útil para refactorizaciones repetitivas o transformaciones de código sobre archivos extensos.
- Procesamiento por lotes de imágenes en un pipeline local: al ejecutarse con mlx-vlm sobre Apple Silicon, puede integrarse en scripts de Python que procesen carpetas de imágenes con prompts fijos, con un consumo de memoria pico de 19,2 GB que cabe en equipos con 32 GB o más de memoria unificada.
- Investigación sobre alineación y seguridad: al ser un modelo abliterated, sirve para estudiar el comportamiento de modelos sin rechazo, comparar respuestas frente a la versión alineada y evaluar mecanismos de filtrado externos.
- Despliegue de API compatible con OpenAI en local: mediante oMLX se puede servir el modelo como endpoint compatible con OpenAI, útil para prototipar aplicaciones que necesitan visión y texto sin depender de proveedores externos.
- Razonamiento con presupuesto de tokens controlado: el modo thinking permite ajustar `reasoning_effort` para tareas que requieren cadenas de razonamiento largas, con la advertencia de que un `max_tokens` pequeño puede devolver solo el razonamiento sin la respuesta final.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. La model card proporciona mediciones de throughput y aceptación de la decodificación especulativa realizadas en un Mac Studio M3 Ultra con 512 GB de memoria unificada, macOS 26.5.2 y mlx-vlm 0.6.13:

| Prompt | Thinking | MTP off (tok/s) | MTP on (tok/s) | Aceleración | Aceptación |
|---|---|---|---|---|---|
| 4K | off | 37,8 | 132,8 | 3,52x | 89 % |
| 4K | default | 36,6 | 111,6 | 3,05x | 83 % |
| 32K | off | 33,9 | 107,9 | 3,18x | 89 % |
| 32K | default | 34,0 | 77,5 | 2,28x | 76 % |
| 128K | off | 25,3 | 71,8 | 2,84x | 90 % |
| 128K | default | 25,4 | 63,3 | 2,49x | 81 % |
| copy edit | off | 38,3 | 238,7 | 6,24x | 100 % |

El preprocesamiento de prompt se mantuvo en 303-331 tok/s en los cuatro builds. Sin MTP, la generación ronda los 38,9 tok/s en el build de 4 bits con un prompt multimodal de 470 tokens. El autor advierte que son mediciones de una sola ejecución en una sola máquina y un solo prompt, por lo que deben tomarse como guía de orden de magnitud y no como benchmark reproducible.

## Requisitos de hardware

- VRAM/memoria unificada estimada: 19,2 GB de pico en el build de 4 bits (frente a 27,0 GB en 6 bits, 34,7 GB en 8 bits y 55,8 GB en bf16). El pico es 4-6 GB superior al del hermano solo-texto debido a la torre de visión y a las activaciones de parches de imagen.
- GPU recomendadas: Apple Silicon exclusivamente (mlx-vlm). El autor midió sobre un Mac Studio M3 Ultra con 512 GB de memoria unificada; no se proporcionan datos para GPUs NVIDIA.
- ¿Cabe en GPU de consumo? No aplica en el sentido habitual: requiere hardware Apple. En términos de memoria, 19,2 GB de pico encajan en equipos con 32 GB de memoria unificada o superior; no se especifican modelos concretos de Mac más allá del M3 Ultra.
- Opciones de despliegue: mlx-vlm (CLI y API de Python), oMLX (servidor con API compatible con OpenAI, requiere `brew install jundot/omlx/omlx`). No es compatible con vLLM, llama.cpp, Ollama ni TGI, que no soportan este formato.
- Latencia y throughput: 38,9 tok/s sin MTP y hasta 132,8 tok/s con MTP en prompts de 4K; 63,3-71,8 tok/s con MTP en 128K; prefill de 303-331 tok/s.
- Limitación conocida: `mlx_lm.server` en mlx-lm 0.32.2 y en `main` falla con `[metal::malloc] Resource limit (499000) exceeded` en respuestas largas dentro de una misma petición.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Cuantización | Licencia | Plataforma | Notas |
|---|---|---|---|---|---|---|
| Qwen3.8-27B-heretic-VL-MLX-4bit (este) | 27,78 B | no disponible | 4 bits (4,695 b/peso) | Apache 2.0 | Apple Silicon (MLX) | Visión + MTP; 38,9 tok/s sin MTP |
| Qwen3.8-27B-heretic-VL-MLX-6bit | 27,78 B | no disponible | 6 bits (6,661 b/peso) | Apache 2.0 | Apple Silicon (MLX) | Misma familia; 29,2 tok/s; 27,0 GB pico |
| Qwen3.8-27B-heretic-VL-MLX-8bit | 27,78 B | no disponible | 8 bits (8,627 b/peso) | Apache 2.0 | Apple Silicon (MLX) | Misma familia; 23,1 tok/s; 34,7 GB pico |
| Qwen3.8-27B-heretic-MLX-4bit (solo texto) | 27,78 B | no disponible | 4 bits | Apache 2.0 | Apple Silicon (MLX) | Sin torre de visión; 4-6 GB menos de pico |
| trohrbaugh/Qwen3.8-27B-heretic-ara (fuente) | 27,78 B | no disponible | bf16 original | Apache 2.0 | Multiplataforma | Modelo base heretic del que deriva esta conversión |

No se dispone de datos de benchmarks que permitan comparar el rendimiento en tareas (MMLU, HumanEval, GSM8K) con alternativas de otros fabricantes o familias. La comparación se limita a parámetros, cuantización, licencia y rendimiento de inferencia medido.

## Limitaciones y advertencias

- Modelo abliterated: se ha eliminado el comportamiento de rechazo, por lo que responderá a peticiones que un modelo alineado declinaría. Es responsabilidad del desplegador aplicar filtrado propio; no debe ponerse frente a usuarios finales sin evaluación previa.
- Riesgo de alucinación: no se han publicado evaluaciones de fidelidad factual; como todo modelo generativo, puede inventar contenido, especialmente en descripciones de imágenes ambiguas.
- Divergencia con MTP: con la cabeza activada, las respuestas no son idénticas a las generadas sin ella. En la prueba del autor, dos respuestas coincidieron solo en los primeros 584 de 1566 caracteres; la verificación de varios tokens en una pasada altera el orden de suma y puede inclinar empates entre tokens.
- Modo thinking activado por defecto: consume tokens antes de la respuesta, de modo que un `max_tokens` pequeño puede devolver únicamente el razonamiento. Es necesario ajustar el presupuesto o desactivar `enable_thinking`.
- Dependencia estricta de versiones: requiere mlx-lm 0.32.0 o superior; las versiones 0.31.x y anteriores generan texto corrupto al interpretar mal la cabeza MTP. Requiere mlx-vlm, no mlx-lm, para conservar la visión.
- Fallo conocido del servidor: `mlx_lm.server` en mlx-lm 0.32.2 y en `main` aborta con error de límite de recursos de Metal en respuestas largas.
- Plataforma restringida: solo Apple Silicon. No hay soporte para CUDA, ROCm ni CPU x86, lo que limita su uso en servidores convencionales.
- Idiomas no documentados: la model card no especifica la cobertura lingüística; no se puede asumir un rendimiento multilingüe sin evaluarlo.
- Contexto no documentado: aunque se prueban prompts de 4K, 32K y 128K, no se declara la longitud máxima de contexto soportada.
- Licencia Apache 2.0: permite uso comercial, pero la eliminación de rechazos puede incumplir políticas de plataformas de despliegue o normativas sectoriales; conviene revisar el contexto legal de uso.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/donedynamics/Qwen3.8-27B-heretic-VL-MLX-4bit
- Build de 6 bits: https://huggingface.co/donedynamics/Qwen3.8-27B-heretic-VL-MLX-6bit
- Build de 8 bits: https://huggingface.co/donedynamics/Qwen3.8-27B-heretic-VL-MLX-8bit
- Build bf16: https://huggingface.co/donedynamics/Qwen3.8-27B-heretic-VL-MLX-bf16
- Build solo texto de 4 bits: https://huggingface.co/donedynamics/Qwen3.8-27B-heretic-MLX-4bit
- Modelo base heretic: https://huggingface.co/trohrbaugh/Qwen3.8-27B-heretic-ara
- Modelo original de Qwen: https://huggingface.co/Qwen/Qwen3.8-27B
- oMLX (servidor compatible con OpenAI): https://github.com/jundot/omlx
- Librería mlx-vlm: no se proporciona URL en la información disponible
- Paper, blog o demo adicionales: no disponible
