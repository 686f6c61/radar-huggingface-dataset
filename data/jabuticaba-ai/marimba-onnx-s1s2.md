# jabuticaba-ai/Marimba-ONNX-S1S2

## Resumen

Marimba-ONNX-S1S2 es una compilación en formato ONNX del modelo Marimba de Charcot AI, construida sobre el encoder congelado de Qwen3-ASR-0.6B. Resuelve un problema muy concreto en el procesamiento de audio en tiempo real: responder preguntas tipadas (sí/no, recuento de hablantes, idioma, presencia de una palabra) sobre una ventana de audio de 8 segundos con una sola pasada del encoder, en lugar de ejecutar múltiples modelos independientes para detección de voz, turn-taking, diarización, identificación de idioma y keyword spotting.

La arquitectura combina un encoder de audio Qwen3-ASR-0.6B con cabezas de decisión ligeras (readouts lineales, un MLP pequeño y una cabeza de habla) que se aplican sobre capas intermedias concretas del encoder (capas 9, 12 y 18). El resultado es un modelo de clasificación de audio de aproximadamente 0,6 mil millones de parámetros en el encoder, con decodificador de texto cuantizado a int4 para las tareas que requieren generación (idioma y transcripción de términos).

Su relevancia actual radica en el despliegue en navegador y Node mediante la librería s1s2.js y ONNX Runtime WebGPU/WASM, con pesos publicados en ONNX y cuantización int4 para el decodificador. El modelo está orientado explícitamente al portugués y está pensado para pipelines de voz interactiva (turn-taking, VAD, diarización) donde la latencia y el tamaño de descarga importan.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder de audio Qwen3-ASR-0.6B (transformer) con cabezas de decisión ligeras (readouts lineales, MLP) sobre capas intermedias; decodificador de texto Qwen3-ASR cuantizado int4 |
| Parametros totales | No disponible de forma agregada; encoder de 0,6B (745,7 MB en float32) más decodificador int4 (0,35 GB WebGPU / 0,41 GB CPU) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | Ventana de audio fija de 8 segundos (800 frames mel); solo se leen los últimos 8 s |
| Tipos de cuantizacion | Decodificador en int4; embeddings en float16; encoder en float32 |
| Idiomas soportados | Portugués (pt); identificación de idioma entre 30 idiomas con probabilidades |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (audio_tower.onnx, vad_head.onnx, decoder/model.onnx, decoder/cpu/model.onnx), safetensors para readouts, bin float16 para embeddings |

## Arquitectura y entrenamiento

El modelo parte del encoder de Qwen3-ASR-0.6B congelado, que procesa una ventana fija de 8 segundos de audio a 16 kHz mono (800 frames mel) y expone representaciones en varias capas. Sobre esas representaciones se aplican cabezas específicas: la cabeza de habla de Marimba sobre la capa 9 para voice activity detection (umbral 0,225), un readout lineal sobre la capa 18 para turn_end, readouts lineales sobre la capa 12 para same_speaker y speaker_count, y un MLP pequeño sobre la capa 12 para speaker_change. Las cabezas de diarización y turn-taking requieren los 8 segundos completos de audio.

El decodificador de texto de Qwen3-ASR se incluye en dos compilaciones (WebGPU y CPU) cuantizadas a int4, y se usa para las preguntas de idioma y de término. La identificación de idioma emplea las puntuaciones propias del modelo Qwen3-ASR sobre un conjunto cerrado de 30 idiomas, y la detección de términos genera cinco hipótesis de transcripción (greedy y beam 4) con coincidencia de palabra completa. Según la model card, el comportamiento de las preguntas de idioma y palabra hablada es un port en JavaScript del paquete Python marimba-audio 0.1.2. No se detallan en la información proporcionada el número de tokens de entrenamiento ni la composición completa del dataset; se cita el dataset pipecat-ai/smart-turn-data-v3.2-train. El modelo base Marimba se describe en el paper arXiv:2611.18330.

## Capacidades

- Voice activity detection (VAD) con umbral calibrado de 0,225 sobre la capa 9 del encoder.
- Detección de fin de turno (turn_end) mediante readout lineal sobre la capa 18.
- Diarización: same_speaker (dos mitades de 4 s), speaker_change (MLP sobre capa 12) y speaker_count (0, 1, 2, 3+).
- Identificación de idioma entre 30 idiomas con probabilidades, con posibilidad de restringir a un subconjunto de códigos.
- Keyword spotting: detección de si se pronunció un término concreto, con fracción n/5 sobre cinco hipótesis (no calibrada).
- Respuestas con forma s1s2: probability, margin, rawMargin, decision, más las cinco hipótesis para términos.
- Una sola pasada del encoder responde cualquier número de preguntas.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y multi-step reasoning: no disponible como tal; el sistema dual (System 1 / System 2) permite generar texto desde los mismos pesos.
- Capacidades multilingües: portugués como idioma principal; identificación de 30 idiomas.
- Capacidad especial: arquitectura dual-system con cabezas de decisión tipadas y decodificador de texto opcional.

## Casos de uso

- Turn-taking en asistentes de voz: el modelo responde turn_end sobre los últimos 2 s de audio real, lo que permite a un agente conversacional decidir cuándo ceder la palabra sin ejecutar un modelo separado de detección de fin de turno.
- Detección de actividad de voz en pipelines de transcripción: la cabeza de habla con umbral 0,225 permite filtrar silencios antes de invocar un ASR completo, reduciendo coste computacional.
- Diarización ligera en reuniones: speaker_count y speaker_change sobre ventanas de 8 s permiten segmentar hablantes en grabaciones de pocos participantes sin un modelo de diarización dedicado.
- Enrutamiento por idioma en atención al cliente: la pregunta language devuelve una de 30 lenguas con probabilidades, útil para dirigir la llamada al agente o cola adecuada.
- Keyword spotting en comandos de voz: la pregunta de término detecta si se pronunció una palabra concreta (por ejemplo, un nombre de producto o una confirmación) con cinco hipótesis de transcripción.
- Procesamiento de audio en el navegador: al publicarse en ONNX con builds WebGPU y CPU, el modelo puede ejecutarse íntegramente en el cliente sin que el audio salga del dispositivo, útil para aplicaciones de privacidad.
- Transcripción de términos en Node: el build CPU del decodificador permite ejecutar la detección de términos en servidores sin GPU mediante onnxruntime-node.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card menciona una sección de paridad (Parity) frente al paquete Python marimba-audio 0.1.2, pero no se incluyen cifras numéricas en la información proporcionada.

## Requisitos de hardware

- Descarga sin decodificador: 0,76 GB (preguntas de idioma y término desactivadas).
- Descarga con decodificador WebGPU: 1,42 GB; añadir 0,41 GB si se descarga también el build CPU. Repositorio completo: 1,83 GB.
- VRAM estimada: no disponible de forma explícita; el encoder en float32 ocupa 745,7 MB y el decodificador int4 0,35-0,41 GB, por lo que el modelo cabe holgadamente en GPUs de consumo.
- GPU recomendadas: no se especifican; el diseño apunta a WebGPU en navegador y a CPU en Node.
- Cabe en GPU de consumo: sí, por el tamaño de los pesos (encoder float32 más decodificador int4).
- Opciones de despliegue: ONNX Runtime WebGPU (navegador), ONNX Runtime WASM (navegador), onnxruntime-node (CPU), librería @s1s2/web 0.2.0 o superior y s1s2.js.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Marimba-ONNX-S1S2 | Encoder 0,6B + cabezas ligeras | Ventana de audio de 8 s | Clasificación de audio tipada (VAD, turn-taking, diarización, idioma, keyword spotting) | Apache-2.0 | ONNX en Hugging Face, navegador y Node |
| Qwen3-ASR-0.6B | 0,6B | No disponible | Reconocimiento de voz | No disponible en la información | Hugging Face |
| Marimba (charcot-ai) | No disponible | Ventana de audio de 8 s | Clasificación de audio tipada | No disponible en la información | Hugging Face |

No se dispone de datos de rendimiento comparativo entre estos modelos en la información proporcionada.

## Limitaciones y advertencias

- Solo lee los últimos 8 segundos de audio; las preguntas de diarización (same_speaker, speaker_change, speaker_count) requieren los 8 s completos.
- La entrada debe ser 16 kHz mono; se comprueba pero no se convierte, por lo que audio con otra frecuencia o canales no es válido.
- La fracción n/5 de la detección de términos no está calibrada, según advierte la propia model card.
- El idioma principal es el portugués; la identificación de idioma cubre 30 lenguas, pero el resto de capacidades están orientadas al portugués.
- Riesgo de alucinación en las hipótesis de transcripción del decodificador, especialmente con audio ruidoso o términos poco frecuentes.
- Sesgos conocidos: no disponibles en la información proporcionada.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero se debe conservar el aviso de licencia y el NOTICE con créditos.
- El decodificador es opcional; si falla su carga, las cinco preguntas restantes siguen funcionando, pero las de idioma y término no están disponibles.
- Requiere la librería @s1s2/web 0.2.0 o superior (transcribe: 0.2.1) y verificación de sha256 de los archivos grandes.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/jabuticaba-ai/Marimba-ONNX-S1S2
- Publicación alternativa: https://huggingface.co/eduardoworrel/Marimba-ONNX-S1S2
- Modelo base Marimba: https://huggingface.co/charcot-ai/marimba
- Modelo base Qwen3-ASR-0.6B: https://huggingface.co/Qwen/Qwen3-ASR-0.6B
- Librería s1s2.js: https://github.com/eduardoworrel/s1s2.js
- Demo: https://webai.blog.br/demos/s1s2/marimba/
- Paper Marimba: https://arxiv.org/abs/2611.18330
- Paper citado: https://arxiv.org/abs/2601.21337
- Paper citado: https://arxiv.org/abs/2205.12446
- Dataset: https://huggingface.co/datasets/pipecat-ai/smart-turn-data-v3.2-train
