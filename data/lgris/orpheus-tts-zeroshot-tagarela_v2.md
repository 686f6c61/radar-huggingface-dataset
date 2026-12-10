# lgris/orpheus-tts-zeroshot-tagarela_v2

## Resumen

Orpheus-TTS Conditioned (checkpoint de 100k) es un modelo de síntesis de voz (text-to-speech) desarrollado por el usuario lgris a partir de la arquitectura Orpheus-TTS. Se trata de un ajuste fino (fine-tuning) en modo condicionado sobre el dataset `freds0/TAGARELA_v2`, orientado a la clonación de voz zero-shot en portugués. El modelo recibe un audio de referencia junto con la transcripción de lo que se dijo en él, más el nuevo texto a sintetizar, y produce una locución que imita el ritmo y el timbre de la voz original.

El modelo se distribuye en formato safetensors con arquitectura tipo Llama y un total de 3.300.867.072 parámetros (aproximadamente 3,3 mil millones). El repositorio ocupa 39,6 GB, lo que sugiere pesos en precisión alta (bf16/fp32) junto con posibles artefactos adicionales. Está etiquetado como `text-to-speech`, `orpheus-tts`, `zero-shot` y `voice-cloning`, y su único idioma declarado es el portugués.

Su relevancia radica en que demuestra la adaptación de un TTS basado en modelos de lenguaje (tokenización de audio mediante SNAC a 24 kHz) a un dominio e idioma concretos mediante fine-tuning, manteniendo estrictamente el formato de prompt del modelo preentrenado. Es un modelo de nicho, con pocas descargas (27) y un único like en el momento de la consulta, por lo que debe considerarse experimental.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo Llama (causal LM) para TTS, con tokenización de audio SNAC 24 kHz |
| Parametros totales | 3.300.867.072 (aprox. 3,3 mil millones) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; el script de inferencia usa bfloat16) |
| Idiomas soportados | portugués (pt) |
| Licencia | no disponible |
| Formato de pesos | safetensors (repo de 39,6 GB) |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura Orpheus-TTS: un modelo de lenguaje causal de tipo Llama que genera tokens de audio en lugar de (o además de) tokens de texto. La señal de audio se representa mediante el codec neuronal SNAC a 24 kHz, que produce 7 tokens por frame de audio organizados jerárquicamente en tres niveles (códigos 0, 1 y 2). El vocabulario incluye tokens especiales para delimitar turnos y segmentos de habla (`start_of_human`, `end_of_human`, `start_of_ai`, `start_of_speech`, `end_of_speech`, `start_of_text`, `end_of_text`) y los códigos de audio se desplazan con un offset base de 128266 más offsets por nivel.

El entrenamiento consistió en un fine-tuning en modo condicionado sobre el dataset `freds0/TAGARELA_v2`, manteniendo estrictamente el formato de prompt original del modelo preentrenado: se concatenan el texto de referencia y el texto objetivo, seguidos de los códigos del audio de referencia. El autor indica que solo se entrenó en modo zero-shot. No se especifican en la información disponible el número de tokens de entrenamiento, la composición del dataset, ni si hubo RLHF/DPO. El checkpoint publicado corresponde a 100k pasos (según el título de la model card).

## Capacidades

- Síntesis de voz (text-to-speech) en portugués a partir de texto.
- Clonación de voz zero-shot: imita timbre y ritmo de un audio de referencia de unos pocos segundos.
- Generación condicionada por referencia: requiere audio de referencia y su transcripción para producir la nueva locución.
- Salida de audio a 24 kHz mediante decodificación SNAC.
- Control de generación mediante parámetros de muestreo (temperatura, top-p, repetition penalty) y bucle de reintento para forzar la emisión del token de fin de habla.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: limitadas al portugués según la model card.
- Modo thinking, visión o audio de entrada como comprensión: no disponible (el audio de entrada solo se usa como referencia de estilo/timbre, no como comprensión semántica).

## Casos de uso

- Clonación de voz para doblaje y localización al portugués: dado un audio de referencia de un locutor y su transcripción, el modelo genera nuevas frases con el mismo timbre y ritmo, útil para doblar contenido manteniendo la identidad vocal.
- Audiolibros y narración personalizada: se puede clonar la voz de un narrador concreto y generar capítulos completos a partir de texto, manteniendo consistencia de estilo entre fragmentos.
- Asistentes de voz en portugués: integración en pipelines de TTS para aplicaciones de atención al cliente o interfaces conversacionales donde se requiera una voz concreta de marca.
- Accesibilidad: generación de voz personalizada para usuarios con discapacidad del habla, clonando una voz de referencia previamente grabada.
- Prototipado rápido de voces para videojuegos o contenido multimedia: permite generar líneas de diálogo con distintas voces de referencia sin entrenar un modelo por personaje.
- Investigación en clonación de voz y evaluación de robustez: al ser un fine-tuning de Orpheus sobre un dataset concreto, sirve como caso de estudio para medir degradación y estabilidad del TTS zero-shot en portugués.
- Generación de contenido educativo o podcasts: síntesis de guiones largos con una voz consistente, aunque requiere gestionar la longitud de contexto y los reintentos por fallos de terminación.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: con 3,3 mil millones de parámetros en bfloat16, los pesos ocupan aproximadamente 6,6 GB; sumando el codec SNAC y el contexto de generación, se recomienda al menos 10-12 GB de VRAM para inferencia cómoda.
- GPU recomendadas: NVIDIA A100, H100, L40S o RTX 4090 para producción; RTX 3090/4080 también son viables en bf16.
- Cabe en GPU de consumo: sí, en tarjetas con 12 GB o más (RTX 3060 12 GB, RTX 4070, RTX 4080, RTX 4090) usando bfloat16 o cuantización adicional.
- Opciones de despliegue: el script de la model card usa `transformers` (AutoModelForCausalLM), `torchaudio`, `soundfile` y `snac`. No se documentan integraciones con vLLM, llama.cpp, Ollama o TGI para este modelo concreto.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| lgris/orpheus-tts-zeroshot-tagarela_v2 | 3,3 mil millones | no disponible | pt | no disponible | Hugging Face (27 descargas) |
| Orpheus-TTS (modelo base) | no disponible en la informacion | no disponible | multilingue (segun version) | no disponible | Hugging Face |
| XTTS-v2 (Coqui) | no disponible en la informacion | no disponible | multilingue | no disponible | Hugging Face |
| Bark (Suno) | no disponible en la informacion | no disponible | multilingue | no disponible | Hugging Face |

No se dispone de datos de benchmarks ni de especificaciones detalladas de los modelos alternativos en la información proporcionada, por lo que la comparación cuantitativa no es posible.

## Limitaciones y advertencias

- Modelo de nicho y experimental: 27 descargas y 1 like en el momento de la consulta; no hay evidencia de validación extensa.
- Licencia no disponible: no se puede confirmar el uso comercial; es imprescindible contactar con el autor o revisar el repositorio antes de usarlo en producción.
- Entrenado únicamente en portugués: el rendimiento en otros idiomas no está garantizado y probablemente sea deficiente.
- Requiere audio de referencia y su transcripción exacta: errores en la transcripción degradan la calidad de la clonación.
- Fallos de terminación: el propio script del autor incluye un bucle de reintento con `repetition_penalty=1.2` para forzar la emisión del token de fin de habla, lo que indica inestabilidad en la generación.
- Riesgo de alucinación acústica: puede producir artefactos, silencios o repeticiones en la salida de audio.
- Sesgos: al derivar de un dataset concreto (`freds0/TAGARELA_v2`), puede heredar sesgos de habla, acento y estilo de dicho corpus; no se documentan análisis de sesgo.
- Longitud de contexto no documentada: no se especifica cuánto audio de referencia o texto objetivo admite; los textos largos pueden requerir fragmentación.
- Uso dual: la clonación de voz zero-shot plantea riesgos de suplantación de identidad y deepfakes; debe usarse con consentimiento explícito de la voz clonada y con medidas de verificación.
- Repositorio de 39,6 GB: requiere espacio en disco considerable y tiempos de descarga elevados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/lgris/orpheus-tts-zeroshot-tagarela_v2
- Dataset de entrenamiento: https://huggingface.co/datasets/freds0/TAGARELA_v2
- Codec SNAC 24 kHz: https://huggingface.co/hubertsiuzdak/snac_24khz
- Repositorio Orpheus-TTS (modelo base): no disponible en la informacion proporcionada
- Paper o blog del autor: no disponible en la informacion proporcionada
- Demo: no disponible en la informacion proporcionada
