# Agorium/PhysJev

## Resumen

PhysJev es un modelo de 4B parámetros desarrollado por Agorium, afinado a partir de VideoJev-4B (construido sobre Qwen3.5-4B), orientado a la comprensión física del mundo a partir de vídeo. A diferencia de los modelos de vídeo-lenguaje convencionales que generan texto autoregresivamente, PhysJev adopta un enfoque de "System One": puntúa directamente en el espacio latente las respuestas candidatas y responde cada pregunta en un único forward pass, sin decodificación autoregresiva.

El modelo incorpora atención bidireccional completa en sus 8 capas de atención completa y etiquetas suaves sensibles a la distancia, y se ha entrenado sobre 313.000 preguntas de vídeo con fundamento físico. Es relevante porque propone una alternativa eficiente en latencia a los pipelines de razonamiento encadenado para tareas de razonamiento físico y grounding temporal, con licencia Apache-2.0.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer con 8 capas de atención completa bidireccional; base Qwen3.5-4B |
| Parámetros totales | 4.471.106.560 (aproximadamente 4,47B) |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (el ejemplo de inferencia usa `context=20480`) |
| Tipos de cuantización | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (con código personalizado `custom_code`) |

## Arquitectura y entrenamiento

PhysJev parte de VideoJev-4B, que a su vez se construye sobre Qwen3.5-4B. La innovación principal es la activación de atención bidireccional en las 8 capas de atención completa, lo que permite que el modelo puntúe opciones candidatas considerando la pregunta completa en lugar de hacerlo de forma causal. Esta máscara bidireccional no está almacenada en los pesos: es necesario cargar el modelo mediante `load_physjev()` o aplicar `physjev.apply_bidirectional(model)` tras la carga, ya que `AutoModel.from_pretrained` por sí solo ejecuta todas las capas de forma causal y produce resultados distintos.

El entrenamiento se realizó sobre 313.000 preguntas de vídeo con fundamento físico, utilizando etiquetas suaves sensibles a la distancia. El modelo se entrena con una pregunta por forward pass, de modo que la inferencia debe respetar esa misma restricción mediante `predict()`, que invoca `predict_video` una vez por pregunta. No se dispone de información sobre el número total de tokens de entrenamiento, la composición del dataset ni el uso de RLHF o DPO. El código de construcción de datos y de entrenamiento está anunciado como "coming soon".

## Capacidades

- Razonamiento físico sobre vídeo: detección de eventos físicamente imposibles y comprensión de dinámicas del mundo real.
- Puntuación de respuestas de opción múltiple mediante softmax sobre las opciones candidatas.
- Grounding temporal: localización de intervalos en segundos mediante probabilidades sigmoideas por fotograma.
- Acciones continuas: mediante `expected_action()`, calcula la expectativa sobre las probabilidades de opciones discretizadas (por ejemplo, para planificación condicionada a objetivos).
- Procesamiento de vídeo con muestreo configurable (fps y número máximo de fotogramas).
- Respuesta en un único forward pass por pregunta, sin generación autoregresiva.
- Soporte de tool calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponible.
- Modo "thinking": no disponible (el modelo no genera texto).

## Casos de uso

- Verificación de coherencia física en vídeo generado: el modelo puede evaluar si un clip contiene eventos físicamente imposibles mediante preguntas de opción múltiple, útil en pipelines de control de calidad de generación de vídeo.
- Grounding temporal de eventos: dada una descripción como "la pelota desaparece", devuelve un intervalo en segundos con probabilidades por fotograma, aplicable a anotación automática y búsqueda de eventos en archivos de vídeo.
- Planificación condicionada a objetivos en robótica o simulación: discretizando dimensiones de acción en opciones (por ejemplo, "Right 3 px") y tomando la expectativa, el modelo produce acciones continuas en un solo paso.
- Evaluación de modelos de vídeo-lenguaje: como juez eficiente de razonamiento físico sobre benchmarks de vídeo, al responder en un único forward pass con baja latencia.
- Detección de anomalías en vigilancia industrial: preguntas binarias sobre eventos imposibles o inesperados en secuencias de vídeo, con respuesta rápida y sin generación de texto.
- Sistemas de preguntas y respuestas sobre vídeo educativo: evaluación de comprensión física en materiales didácticos mediante preguntas de opción múltiple con probabilidades calibradas.
- Análisis de clips deportivos: grounding temporal de eventos concretos (desapariciones, colisiones, trayectorias) para indexación automática.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 4,47B parámetros en precisión completa (bf16) se sitúa en torno a 9 GB de pesos, más el coste de procesar hasta 64 fotogramas de vídeo y un contexto de hasta 20.480 tokens.
- GPU recomendadas: no disponible en la documentación; por tamaño, GPU con 24 GB o más (por ejemplo, RTX 4090, A100, H100) son las candidatas razonables.
- Cabe en GPU de consumo: previsiblemente en RTX 4090 (24 GB) en bf16; en GPUs de 16 GB requeriría cuantización, no documentada.
- Opciones de despliegue: carga mediante `physjev.load_physjev()` con el código personalizado del repositorio; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible; el diseño de un forward pass por pregunta reduce la latencia frente a decodificación autoregresiva, pero no se publican cifras.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| PhysJev | 4,47B | no disponible (ejemplo con 20.480) | System One, puntuación latente bidireccional | Apache-2.0 | Hugging Face (Agorium/PhysJev) |
| VideoJev-4B | 4B (base Qwen3.5-4B) | no disponible | Video-text-to-text generativo | no disponible | Hugging Face (ZhuYuhan/VideoJev-4B) |
| Qwen3.5-4B | 4B | no disponible | LLM base multimodal | Apache-2.0 | Hugging Face |

## Limitaciones y advertencias

- La máscara bidireccional no está en los pesos: cargar con `AutoModel.from_pretrained` sin aplicar `apply_bidirectional` produce resultados incorrectos.
- Debe usarse una pregunta por forward pass con `predict()`; empaquetar varias preguntas en una secuencia provoca contaminación entre ellas bajo atención bidireccional.
- El modelo no genera texto: solo puntúa opciones candidatas y realiza grounding; no sirve para respuestas abiertas.
- Riesgo de alucinación: no aplica en el sentido generativo, pero las probabilidades pueden estar mal calibradas en dominios fuera de la distribución de entrenamiento (313.000 preguntas físicas de vídeo).
- Sesgos conocidos: no disponible.
- Idiomas soportados: no disponible.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero debe respetarse el `NOTICE` del modelo base VideoJev-4B y Qwen3.5-4B.
- El código de entrenamiento y construcción de datos aún no está publicado ("coming soon"), lo que limita la reproducibilidad.
- El repositorio tiene 25 descargas y 0 likes en el momento de la consulta; es un modelo muy reciente y poco validado por la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/Agorium/PhysJev
- Modelo base: https://huggingface.co/ZhuYuhan/VideoJev-4B
