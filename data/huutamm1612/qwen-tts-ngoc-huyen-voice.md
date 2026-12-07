# huutamm1612/qwen-tts-ngoc-huyen-voice

## Resumen

Qwen-tts Ngoc Huyen voice es un modelo de síntesis de voz (text-to-speech) en vietnamita, resultado del ajuste fino de `g-group-ai-lab/gwen-tts-0.6B`, un modelo construido sobre la arquitectura Qwen3-TTS. Lo desarrolla el usuario de Hugging Face huutamm1612 y su propósito es reproducir una voz concreta, la de Ngọc Huyền, sin necesidad de audio de referencia en el momento de la inferencia. El paquete exportado incluye los pesos fusionados y un embedding de hablante (`ngoc_huyen`) que se invoca en modo CustomVoice.

El modelo resuelve un problema muy específico: disponer de una voz vietnamita consistente y reutilizable para doblaje, audiolibros, locución o asistentes conversacionales, sin depender de clonación zero-shot con audio de referencia. Con 905,8 millones de parámetros y un repositorio de 2,5 GB, está pensado para inferencia en una sola GPU, lo que lo hace accesible para prototipos y despliegues pequeños.

Es relevante ahora porque los modelos TTS multilingües de gran tamaño suelen carecer de voces vietnamitas de calidad o exigen clonación con muestras de audio. Este ajuste fino, entrenado sobre unas 90 horas de audio, ofrece una voz fija empaquetada y un flujo de uso sencillo mediante la librería `qwen-tts`. La licencia no está declarada en la información disponible, lo que condiciona su uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3-TTS (modelo base g-group-ai-lab/gwen-tts-0.6B), con módulo talker, code predictor y cabeza de salida |
| Parametros totales | 905.788.672 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; el ejemplo de uso emplea bfloat16) |
| Idiomas soportados | vietnamita (vi) |
| Licencia | no disponible |
| Formato de pesos | safetensors |
| Pipeline | text-to-speech |
| Voz incluida | ngoc_huyen (modo CustomVoice, sin audio de referencia) |
| Dataset de entrenamiento | huutamm1612/ngoc-huyen-voice-90h (unas 90 horas) |

## Arquitectura y entrenamiento

El modelo parte de `g-group-ai-lab/gwen-tts-0.6B`, un TTS de 0,6B parámetros basado en la arquitectura Qwen3-TTS. Esta arquitectura separa la generación en un módulo principal (talker) que produce tokens acústicos y un code predictor que refina la representación antes de la decodificación a audio. El paquete final contiene los pesos fusionados y un embedding de hablante derivado de audio de referencia, de modo que en inferencia basta con indicar `speaker="ngoc_huyen"`.

El ajuste fino se realizó sobre aproximadamente 90 horas de la voz de Ngọc Huyền, recopiladas mediante rastreo de YouTube y TikTok. El procedimiento descrito en la model card combina adaptación LoRA, fusión de adaptadores y refinamiento selectivo del talker y de la cabeza de salida, seguido de un refinamiento conjunto con el code predictor. El modelo final lo seleccionó el propio pipeline de entrenamiento. No se detallan el número de tokens de texto, la composición exacta del dataset ni si hubo etapas de RLHF o DPO; tampoco se documentan innovaciones de decodificación más allá del muestreo configurable (temperatura, top-k, top-p y penalización por repetición, con parámetros separados para el subtalker).

## Capacidades

- Síntesis de voz en vietnamita a partir de texto, con una voz fija preentrenada (`ngoc_huyen`).
- Modo CustomVoice: no requiere audio de referencia ni clonación en tiempo de inferencia.
- Control fino del muestreo: temperatura, top-k, top-p y penalización por repetición, tanto para el talker como para el subtalker.
- Generación de audio de duración variable mediante `max_new_tokens` (hasta 4096 en el ejemplo de la model card).
- Salida directa a array de audio con frecuencia de muestreo devuelta por la API, lista para guardar en WAV.
- No soporta tool calling, function calling ni razonamiento multi-step: es un modelo exclusivamente TTS.
- No tiene capacidades de visión, audio de entrada ni texto generativo.
- Capacidad multilingüe limitada al vietnamita; no se declaran otros idiomas.

## Casos de uso

- Locución para audiolibros y pódcast en vietnamita: el modelo genera voz consistente entre capítulos gracias al embedding de hablante fijo, sin necesidad de mantener muestras de referencia ni reentrenar por sesión.
- Doblaje de vídeo corto: para creadores que publican en YouTube o TikTok, la voz permite regenerar narraciones tras cambios de guion sin volver a grabar; conviene dividir el texto en frases y revisar nombres propios.
- Anuncios y avisos en transporte o comercio: el ejemplo de la model card (aviso de tren a Đà Nẵng) muestra su idoneidad para mensajes institucionales cortos, con texto normalizado previamente para que las horas y cifras se lean correctamente.
- Asistentes de voz y agentes conversacionales en vietnamita: integrado en un pipeline ASR-LLM-TTS, el modelo aporta la capa de salida hablada; su tamaño de 0,6B permite desplegarlo junto al LLM en la misma GPU.
- Accesibilidad y lectura de contenido: conversión de artículos, correos o documentación a audio para usuarios con discapacidad visual o para consumo en movilidad, troceando el texto por párrafos.
- Prototipado de productos de voz: al requerir solo una GPU y la librería `qwen-tts`, sirve para validar experiencias de voz antes de invertir en un modelo propietario o en grabaciones profesionales.
- Generación de material de aprendizaje de vietnamita: creación de ejercicios de escucha con pronunciación controlada, revisando previamente la salida para detectar errores en palabras extranjeras o términos técnicos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explícitamente que no se reportan métricas independientes de MOS ni de CER, y que las muestras de audio incluidas son ilustrativas y no constituyen una evaluación con valoración humana.

## Requisitos de hardware

- VRAM estimada: con 905,8 millones de parámetros en bfloat16, los pesos ocupan aproximadamente 1,8 GB; sumando cachés y buffers de decodificación de audio, un despliegue cómodo requiere del orden de 4-6 GB de VRAM (estimación a partir del tamaño, no publicada por el autor).
- GPU recomendadas: cualquier GPU con al menos 8 GB de VRAM para bfloat16; el ejemplo oficial usa `device_map="cuda:0"`. Para lotes grandes o textos largos conviene una A100, H100 o L40S.
- GPU de consumo: cabe en RTX 3060 de 12 GB, RTX 4060 Ti, RTX 4070, RTX 4080 y RTX 4090; en tarjetas de 8 GB puede requerir fp16 o control del tamaño de lote.
- Opciones de despliegue: la vía documentada es la librería `qwen-tts` con `transformers` y `soundfile`. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI; al ser un modelo TTS con decodificador acústico propio, estas herramientas no son aplicables directamente.
- Latencia y throughput: no disponibles. La model card solo indica que la velocidad de generación depende de la GPU, el tamaño de lote y la longitud de la entrada, y recomienda dividir textos largos en frases.

## Comparativa con modelos similares

| Modelo | Parametros | Idioma | Voz fija sin referencia | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| huutamm1612/qwen-tts-ngoc-huyen-voice | 905,8 M | Vietnamita | Sí (embedding `ngoc_huyen`) | no disponible | Hugging Face, 67 descargas |
| g-group-ai-lab/gwen-tts-0.6B (modelo base) | ~0,6 B | no disponible | no disponible | no disponible | Hugging Face |
| Otros TTS multilingües de la familia Qwen3-TTS | no disponible | varios | depende de la variante | no disponible | Hugging Face |

La comparación cuantitativa con alternativas (XTTS, Bark, VITS en vietnamita) no está disponible en la información proporcionada; no se han publicado métricas de calidad que permitan situar este modelo frente a ellos.

## Limitaciones y advertencias

- El modelo no interpreta de forma fiable formas numéricas crudas: fechas, horas, monedas, porcentajes, teléfonos y abreviaturas. Es obligatorio normalizar el texto antes de sintetizar; el autor emplea la librería `sea-g2p` para convertir números y patrones comunes al vietnamita hablado.
- Puede pronunciar mal nombres propios, palabras extranjeras y terminología especializada, y puede omitir o repetir palabras. Hay que revisar el audio antes de publicarlo.
- Rendimiento degradado en entradas largas: se recomienda dividir en frases o párrafos y mantener cada frase razonablemente corta.
- Sesgos: al entrenarse con audio rastreado de YouTube y TikTok de una única hablante, hereda las características de ese material (estilo, registro, posibles ruidos de fondo) y no cubre variedades dialectales del vietnamita distintas de la de la locutora.
- Riesgo de alucinación acústica: puede generar audio plausible pero incorrecto respecto al texto, especialmente con entradas ambiguas o mal normalizadas.
- Licencia no declarada: no se puede confirmar el uso comercial. Además, la disponibilidad del modelo no concede derechos sobre la voz de la persona representada; deben revisarse por separado los permisos y licencias aplicables.
- Uso responsable: prohibido para suplantación engañosa; debe identificarse claramente el audio sintético cuando corresponda.
- El modelo es solo TTS: no admite tool calling, agentes ni otras modalidades, y no debe evaluarse como modelo de lenguaje.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/huutamm1612/qwen-tts-ngoc-huyen-voice
- Modelo base: https://huggingface.co/g-group-ai-lab/gwen-tts-0.6B
- Dataset de entrenamiento: https://huggingface.co/datasets/huutamm1612/ngoc-huyen-voice-90h
- Muestras de audio: https://huggingface.co/huutamm1612/qwen-tts-ngoc-huyen-voice/tree/main/samples
- Muestra 1: https://huggingface.co/huutamm1612/qwen-tts-ngoc-huyen-voice/resolve/main/samples/01.wav
- Muestra 2: https://huggingface.co/huutamm1612/qwen-tts-ngoc-huyen-voice/resolve/main/samples/02.wav
- Muestra 3: https://huggingface.co/huutamm1612/qwen-tts-ngoc-huyen-voice/resolve/main/samples/03.wav
- Muestra 4: https://huggingface.co/huutamm1612/qwen-tts-ngoc-huyen-voice/resolve/main/samples/04.wav
- Librería de inferencia: https://pypi.org/project/qwen-tts/
- Normalización de texto vietnamita: https://pypi.org/project/sea-g2p/
