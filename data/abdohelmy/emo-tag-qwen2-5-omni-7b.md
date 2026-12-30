# abdohelmy/Emo-TAG-Qwen2.5-Omni-7B

## Resumen

Emo-TAG-Qwen2.5-Omni-7B es un adaptador LoRA sobre el modelo multimodal Qwen2.5-Omni-7B desarrollado por Abdelrahman Mohamed (usuario abdohelmy), junto con Lars Kai Hansen y Zheng-Hua Tan, que resuelve una tarea concreta de reconocimiento de emociones en audio con localización temporal: anotar cada emisión de un audio con su transcripción, marcas de inicio y fin, una descripción del tono del hablante y una etiqueta de emoción. El modelo se entrena con el método M-TAG (Masked Temporal Affective Grounding) descrito en el artículo arXiv 2609.32804 («Finding Emotions Where They Belong: Rethinking Audio Emotion Recognition through Masked Temporal Affective Grounding»).

El adaptador no modifica los pesos del modelo base más allá del LoRA y de un redimensionado de la matriz de embeddings para incorporar tokens de marca temporal (por ejemplo `<|0.00|>`, `<|0.25|>`), que permiten al modelo referenciar posiciones temporales dentro de una ventana de 0 a 30 segundos en incrementos de 0,25 segundos. El repositorio ocupa aproximadamente 0,2 GB y requiere cargar primero el procesador del adaptador, redimensionar los embeddings del modelo base y después acoplar el LoRA con PEFT.

Es relevante porque traslada el reconocimiento de emociones en audio desde la clasificación global de un clip hacia una anotación estructurada y temporizada por emisión, lo que facilita su uso en tareas de análisis de conversaciones, transcripción enriquecida y construcción de datasets afectivos con marcas de tiempo explícitas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre Qwen2.5-Omni-7B (modelo multimodal audio-texto), con embeddings redimensionados para tokens de marca temporal |
| Parametros totales | 7B en el modelo base; el tamaño del repositorio del adaptador es de 0,2 GB (número de parámetros del adaptador no disponible) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la información proporcionada |
| Tipos de cuantizacion | No disponible (la model card indica bfloat16 para la inferencia) |
| Idiomas soportados | Inglés (en) |
| Licencia | No disponible (la model card no especifica licencia; depende además de la del modelo base) |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA de PEFT acoplado a Qwen2.5-Omni-7B, concreto carga la clase `Qwen2_5OmniThinkerForConditionalGeneration` del modelo base. Antes de aplicar el adaptador se redimensiona la matriz de embeddings del modelo base al tamaño del tokenizador del procesador del adaptador, de modo que se añaden tokens de marca temporal con resolución de 0,25 segundos entre 0 y 30 segundos. El adaptador se entrenó con el método Masked Temporal Affective Grounding (M-TAG) descrito en el artículo asociado.

La decodificación debe hacerse con `skip_special_tokens=False` para que las marcas temporales permanezcan visibles en la salida, y sin muestreo (`do_sample=False`) según el ejemplo de la model card. No se proporcionan datos sobre el número de tokens de entrenamiento, la composición del dataset, el uso de RLHF/DPO ni hiperparámetros del LoRA (rango, alpha, módulos objetivo) en la información disponible.

## Capacidades

- Reconocimiento de emociones en audio con localización temporal: etiqueta cada emisión con transcripción, inicio y fin, descripción del tono y etiqueta de emoción.
- Anotación estructurada con marcas temporales en tokens especiales de 0,00 a 30,00 segundos en pasos de 0,25 segundos.
- Transcripción de habla (speech) dentro del audio de entrada, con identificación del hablante en la salida (`<speakerX>`).
- Descripción de características vocales audibles (tono, timbre, intensidad percibida) antes de asignar la etiqueta de emoción.
- Uso mediante chat template del procesador con entradas mixtas de audio y texto.
- Capacidades heredadas del modelo base Qwen2.5-Omni-7B no verificadas específicamente en este adaptador: no disponible.

## Casos de uso

- Anotación automática de datasets afectivos: procesar grabaciones WAV de hasta 30 segundos y generar anotaciones por emisión con transcripción, timestamps y etiqueta de emoción, listas para construir corpus de reconocimiento de emociones en habla.
- Análisis de llamadas de atención al cliente: transcribir y etiquetar el tono y la emoción de cada intervención con marcas de inicio y fin, para localizar momentos de frustración o satisfacción en la conversación.
- Búsqueda y recuperación por emoción en archivos de audio: generar índices temporizados por emisión que permitan consultar «dónde» aparece una emoción concreta dentro de una grabación de 30 segundos o inferiores.
- Investigación en grounding temporal afectivo: reproducir el protocolo M-TAG del artículo para comparar métodos de asignación de emociones en el eje temporal frente a clasificación global del clip.
- Enriquecimiento de transcripciones para subtitulado o accesibilidad: añadir descripciones de tono junto a cada segmento transcrito, con tiempos alineados a la rejilla de 0,25 s.
- Evaluación cualitativa de grabaciones cortas en entornos de investigación con GPU única: el adaptador de 0,2 GB sobre un modelo de 7B cabe en GPUs de gama alta con bfloat16, lo que permite ejecutar análisis sin infraestructura distribuida.
- Detección de cambios emocionales en interacciones de voz cortas (por ejemplo, entrevistas o encuestas de usuario), segmentando la grabación por emisión y comparando etiquetas a lo largo del tiempo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: el modelo base tiene 7B parámetros; en bfloat16 necesita aproximadamente 14-16 GB de VRAM solo para los pesos, más overhead de activaciones y del procesador de audio. No se proporciona una cifra oficial en la ficha.
- GPU recomendadas: la model card indica explícitamente que se use una GPU compatible con bfloat16. Por tamaño, encajan A100, H100, L40S y RTX 4090; en GPUs consumer de 24 GB (RTX 3090/4090) el margen es ajustado en bfloat16.
- Cabe en GPU consumer: sí, previsiblemente en RTX 3090, RTX 4090 y tarjetas con 24 GB o más en bfloat16; en GPUs de 16 GB habría que recurrir a cuantización, no documentada en la ficha.
- Opciones de despliegue: la model card documenta el flujo con `transformers==4.57.1`, `peft==0.18.1`, `accelerate`, `librosa`, `soundfile`, `pillow`, `torchvision` y PyTorch con CUDA. No se documentan instrucciones para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles. El ejemplo de la model card usa audio de hasta 30 segundos a 16 kHz mono, `max_new_tokens=256` y decodificación greedy (`do_sample=False`).
- El repositorio del adaptador ocupa 0,2 GB, por lo que el cuello de botella de memoria es el modelo base.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Emo-TAG-Qwen2.5-Omni-7B | 7B (base) + adaptador LoRA | No disponible | Reconocimiento de emociones en audio con localización temporal | No disponible | Hugging Face (abdohelmy) |
| Qwen2.5-Omni-7B (modelo base) | 7B | No disponible en esta ficha | Modelo multimodal audio-texto general | Se debe consultar la ficha del base | Hugging Face (Qwen) |
| Otros sistemas de reconocimiento de emociones en habla (por ejemplo clasificadores SER clásicos) | No disponible | No disponible | Clasificación global de emoción por clip | No disponible | No disponible |

No se dispone de resultados de benchmarks ni de comparativas cuantitativas con modelos como Qwen2-Audio, SALMONN o clasificadores SER específicos en la información proporcionada.

## Limitaciones y advertencias

- La salida es una interpretación perceptual: la model card advierte de que una etiqueta describe cómo puede sonar el habla a un oyente y no puede establecer cómo se siente realmente la persona.
- La ventana temporal está limitada a 0-30 segundos con resolución de 0,25 segundos; audios más largos requieren troceado.
- Puede omitir emisiones cortas, confundir hablantes solapados o asignar etiquetas incorrectas.
- El adaptador está entrenado y etiquetado solo en inglés («en»), por lo que el rendimiento en castellano u otros idiomas no está garantizado.
- La licencia no está declarada en la ficha del adaptador; el uso comercial depende tanto de la licencia del adaptador como de la de Qwen2.5-Omni-7B, que debe verificarse por separado.
- La carga exige el orden correcto: procesador del adaptador, redimensionado de embeddings del modelo base y después PEFT; omitir ese paso rompe los tokens de marca temporal.
- La decodificación debe mantener los tokens especiales (`skip_special_tokens=False`) para preservar los timestamps; si se filtran, la salida pierde la información temporal.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta y creado el 2026-12-30: es un artefacto muy reciente, sin validación comunitaria ni resultados reproducidos por terceros.
- No hay datos publicados de benchmarks ni de sesgos; se recomienda evaluar en el dominio objetivo antes de llevarlo a producción.
- Al ser un adaptador LoRA, su comportamiento depende del modelo base y de la versión de `transformers` y `peft` indicadas (4.57.1 y 0.18.1).

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/abdohelmy/Emo-TAG-Qwen2.5-Omni-7B
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-Omni-7B
- Paper (arXiv 2609.32804): https://arxiv.org/abs/2609.32804
- Página del proyecto: https://abdohelmy.github.io/projects/emo-tag/
- Prompts del proyecto: https://abdohelmy.github.io/projects/emo-tag/prompts.html#full-context
- Código: https://github.com/abdohelmy/Emo-TAG
- Documentación de PEFT: https://huggingface.co/docs/peft/index
