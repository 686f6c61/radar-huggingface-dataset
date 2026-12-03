# eduardoworrel/Marimba-ONNX-S1S2

## Resumen

Marimba-ONNX-S1S2 es un paquete de artefactos ONNX que implementa el modelo Marimba de Charcot sobre el codificador congelado de Qwen3-ASR-0.6B, empaquetado para su ejecución en navegador (WebGPU/WASM) y en Node. El modelo responde preguntas tipadas y cerradas sobre una ventana de audio de 8 segundos: actividad de voz, fin de turno, mismo hablante, cambio de hablante, número de hablantes, idioma y presencia de un término concreto. No es un modelo generativo de propósito general, sino una cabeza de decisión de doble sistema (system-1 / system-2) que reutiliza una única pasada del codificador para contestar cualquier número de preguntas.

La arquitectura combina un codificador transformer de audio de 0,6 mil millones de parámetros (Qwen3-ASR-0.6B, congelado) con cabezas ligeras de tipo linear readout y MLP entrenadas sobre capas intermedias (capas 9, 12 y 18). El decodificador de texto de Qwen3-ASR se incluye cuantizado en int4 para responder las preguntas de idioma y de término, y para transcripción opcional. Todo el conjunto pesa 1,83 GB, con descargas parciales de 0,76 GB sin decodificador.

Su relevancia práctica es que traslada un pipeline de turn-taking y diarización para agentes de voz directamente al cliente, sin enviar audio a un servidor. Está pensado para integración en aplicaciones de voz en tiempo real mediante la librería s1s2.js, con licencia Apache-2.0 y soporte declarado únicamente para portugués.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Codificador transformer de audio (Qwen3-ASR-0.6B congelado) + cabezas de decisión (linear readout y MLP) sobre capas 9, 12 y 18; decodificador de texto Qwen3-ASR int4 para idioma y término |
| Parametros totales | 0,6 mil millones en el codificador; cabezas de decisión de pocos MB; decodificador no especificado en detalle |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | ventana fija de 8 segundos de audio (800 frames mel); solo se leen los últimos 8 s |
| Tipos de cuantizacion | float32 en el codificador; int4 en el decodificador; float16 en los embeddings de tokens |
| Idiomas soportados | portugués (pt) declarado; el clasificador de idioma cubre un conjunto cerrado de 30 idiomas |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (audio_tower.onnx, vad_head.onnx, decoder/model.onnx), safetensors para readouts, bin para embeddings |

## Arquitectura y entrenamiento

El modelo es un ensamblaje de dos sistemas sobre los mismos pesos. El system-1 es el codificador de Qwen3-ASR-0.6B en float32 con ventana fija de 8 segundos, que expone las activaciones de las capas 9, 12 y 18 además de la salida final de 104 x 1024 vectores. Sobre esas activaciones se aplican cabezas ligeras: una cabeza de habla de Marimba para actividad de voz (umbral 0,225) sobre la capa 9, un readout lineal para fin de turno sobre la capa 18 con los últimos 2 s, y readouts lineales y un MLP pequeño para diarización sobre la capa 12 (mismo hablante, cambio de hablante y número de hablantes, requiriendo 8 s de audio).

El system-2 es el decodificador de texto de Qwen3-ASR, cuantizado en int4 y compilado en dos variantes (WebGPU y CPU), que lee la misma pasada del codificador para producir las puntuaciones de idioma (conjunto cerrado de 30 idiomas) y las cinco hipótesis de transcripción (greedy y beam 4) usadas para la detección de términos por coincidencia de palabra completa. El paquete se entrena sobre el dataset pipecat-ai/smart-turn-data-v3.2-train según los metadatos, aunque la model card no detalla el número de tokens ni la composición del dataset. Las cabezas de diarización y fin de turno se copian sin cambios desde Marimba (charcot-ai/marimba); las preguntas de idioma y término son un port en JavaScript del comportamiento del paquete Python marimba-audio 0.1.2, verificado contra él.

## Capacidades

- Detección de actividad de voz (VAD) con umbral calibrado de 0,225 sobre la capa 9.
- Predicción de fin de turno (turn_end) para sistemas de diálogo por voz.
- Diarización ligera: mismo hablante, cambio de hablante y recuento de hablantes (0, 1, 2, 3+).
- Identificación de idioma entre 30 lenguas con probabilidades, pudiendo restringir a un subconjunto de códigos.
- Detección de término hablado: devuelve sí/no y una fracción n/5 sobre cinco hipótesis de transcripción, con coincidencia de palabra completa.
- Transcripción de la ventana de 8 s mediante el decodificador (system-2), reutilizando la misma pasada del codificador.
- Respuestas con forma s1s2: probabilidad, margen, margen bruto, decisión y las cinco hipótesis para términos.
- Ejecución en navegador con WebGPU o WASM y en Node con onnxruntime-node, sin envío de audio al servidor.
- No soporta tool calling, function calling ni razonamiento multi-paso de agentes; es un clasificador de audio, no un LLM conversacional.

## Casos de uso

- Turn-taking en agentes de voz: el modelo decide si el usuario ha terminado de hablar (turn_end) con los últimos 2 s de audio, lo que permite cerrar el turno del asistente sin esperar silencios fijos y reducir la latencia percibida en conversaciones telefónicas o de atención al cliente.
- Detección de actividad de voz en el cliente: filtrar silencio antes de enviar audio a un servidor de ASR, ahorrando ancho de banda y coste de inferencia en aplicaciones web de dictado o reuniones.
- Diarización en reuniones y transcripciones: con 8 s de audio, el modelo indica si hay cambio de hablante y cuántos hablantes hay, útil para etiquetar turnos en notas de reunión o subtítulos automáticos sin infraestructura de diarización pesada.
- Enrutamiento multilingüe: la pregunta de idioma sobre 30 lenguas permite seleccionar el modelo de ASR o el idioma de respuesta adecuado antes de procesar el audio, útil en centralitas y asistentes con usuarios de distintos idiomas.
- Detección de palabras clave en atención al cliente: la pregunta de término (por ejemplo, "obrigado") permite activar flujos, confirmaciones o cierres de conversación cuando se pronuncia una palabra concreta, con la salvedad de que la fracción no está calibrada.
- Asistentes de voz en el navegador con privacidad: al ejecutarse en WebGPU/WASM con descarga de 0,76 GB sin decodificador, el audio no sale del dispositivo, lo que encaja en aplicaciones sanitarias, financieras o de menores con requisitos de privacidad.
- Preprocesado de pipelines de ASR: transcribir la ventana de 8 s con el decodificador int4 para obtener texto rápido en el cliente antes de un refinamiento en servidor, reutilizando la misma pasada del codificador.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card menciona una verificación de paridad del comportamiento de idioma y término contra el paquete Python marimba-audio 0.1.2, pero no incluye cifras de precisión, latencia ni throughput.

## Requisitos de hardware

- VRAM estimada: el codificador en float32 ocupa 745,7 MB; el decodificador WebGPU int4 unos 0,35 GB más 311 MB de embeddings fp16; el decodificador CPU int4 unos 0,41 GB. La descarga completa es de 1,83 GB.
- GPU recomendadas: cualquier GPU con soporte WebGPU en navegador (por ejemplo, RTX 4090, RTX 3080, Apple Silicon con WebGPU) para la variante WebGPU; en Node se ejecuta en CPU con onnxruntime-node.
- Cabe en GPU de consumo: sí, el paquete completo sin decodificador (0,76 GB) cabe en GPUs de 4 GB o más; con decodificador WebGPU se recomienda al menos 2-3 GB de VRAM libre.
- Opciones de despliegue: onnxruntime-web con WebGPU o WASM en navegador, onnxruntime-node en Node, a través de la librería @s1s2/web 0.2.0 o superior (transcribe requiere 0.2.1); no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la información proporcionada. La model card destaca que una sola pasada del codificador responde cualquier número de preguntas, lo que reduce el coste por consulta adicional.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Marimba-ONNX-S1S2 | 0,6 mil millones (codificador) | ventana fija de 8 s | Clasificación de audio y decisión de turno | Apache-2.0 | Hugging Face, navegador y Node |
| Qwen3-ASR-0.6B | 0,6 mil millones | no disponible | ASR y reconocimiento de idioma | no disponible en la información | Hugging Face |
| charcot-ai/marimba | no disponible | ventana de 8 s | Decisiones tipadas sobre audio | no disponible en la información | Hugging Face |
| Silero VAD | no disponible (modelo pequeño) | ventana corta | Detección de actividad de voz | MIT (según conocimiento general, no verificado aquí) | Repositorio público |

La comparación directa con alternativas de diarización o VAD no está documentada en la información disponible; los datos de Qwen3-ASR-0.6B y marimba se limitan a lo indicado en la model card.

## Limitaciones y advertencias

- Solo se procesan los últimos 8 segundos de audio; no hay contexto más allá de esa ventana.
- La entrada debe ser mono a 16 kHz; el modelo comprueba la tasa pero no convierte, por lo que hay que remuestrear antes.
- El idioma declarado es únicamente portugués; el clasificador cubre 30 idiomas, pero el resto de preguntas no está validado fuera de portugués.
- La fracción n/5 de la detección de término no está calibrada; no debe interpretarse como probabilidad.
- Las preguntas de mismo hablante, cambio de hablante y número de hablantes requieren los 8 s completos de audio.
- Riesgo de alucinación en la transcripción del decodificador int4 y en las hipótesis de término; la coincidencia es de palabra completa y depende de la calidad del audio.
- Licencia Apache-2.0 permite uso comercial, pero se deben conservar los avisos de LICENSE y NOTICE del repositorio.
- Dependencia de la librería @s1s2/web 0.2.0 o superior y de onnxruntime-web u onnxruntime-node; la variante WebGPU requiere soporte de WebGPU en el navegador.
- El paquete completo pesa 1,83 GB; en entornos con ancho de banda limitado conviene cargar solo el codificador (0,76 GB) y desactivar el decodificador.
- No es un modelo conversacional ni soporta agentes multi-paso; su uso está acotado a preguntas cerradas y transcripción de ventana corta.

## Enlaces

- Hugging Face: https://huggingface.co/eduardoworrel/Marimba-ONNX-S1S2
- Modelo base Qwen3-ASR-0.6B: https://huggingface.co/Qwen/Qwen3-ASR-0.6B
- Modelo base Marimba: https://huggingface.co/charcot-ai/marimba
- Librería s1s2.js: https://github.com/eduardoworrel/s1s2.js
- Demo en navegador: https://webai.blog.br/demos/s1s2/marimba/
- Paper de Marimba (Solano Amadori): https://arxiv.org/abs/2611.18330
- Paper adicional citado: https://arxiv.org/abs/2601.21337
- Paper adicional citado: https://arxiv.org/abs/2205.12446
- Dataset de entrenamiento: https://huggingface.co/datasets/pipecat-ai/smart-turn-data-v3.2-train
