# knyshukvova/Solod-TTS-Chatterbox-Multilingual-UK-mlx

## Resumen

Solod-TTS-Chatterbox-Multilingual-UK-mlx es un modelo de síntesis de voz (text-to-speech) en ucraniano con control de emociones mediante etiquetas de estilo, publicado como conversión y ajuste fino (fine-tune) en formato MLX para Apple Silicon. Lo desarrolla Volodymyr Knyshuk (knyshukvova) y parte de Chatterbox Multilingual v3 de ResembleAI, convertido a MLX por la comunidad mlx-community. Su propósito es ejecutar síntesis de voz local en hardware propio, sin depender de APIs en la nube ni enviar datos fuera del dispositivo.

La versión publicada corresponde a la Beta 1 de la línea Solod-TTS. Los pesos MLX ya llevan fusionadas las actualizaciones LoRA y una tabla ampliada de tokens para el código de idioma `[uk]` y para las etiquetas de estilo. El modelo permite insertar varias etiquetas en una misma petición (por ejemplo `[happy]`, `[sad]`, `[angry]`, `[whispering]`), de modo que la emoción puede cambiar a lo largo de una frase, siempre con un clip de referencia de voz corto que condiciona el timbre del hablante.

El modelo tiene 693.256.959 parámetros en total y un repositorio de 2,8 GB. Se publica bajo licencia Apache-2.0 (los pesos originales de Chatterbox siguen bajo MIT) y está orientado a desarrolladores que quieran integrar TTS ucraniano emocional en aplicaciones locales sobre Mac con chip Apple Silicon.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible en detalle; derivada de Chatterbox Multilingual v3 (modelo TTS basado en transformer con tokenizer de texto ampliado) |
| Parametros totales | 693.256.959 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (el repositorio publica pesos MLX en safetensors; no se listan variantes cuantizadas) |
| Idiomas soportados | Ucraniano (uk); el modelo base es multilingüe |
| Licencia | Apache-2.0 (pesos base bajo MIT, Copyright (c) 2025 Resemble AI) |
| Formato de pesos | safetensors en formato MLX (`mlx` library) |

## Arquitectura y entrenamiento

El modelo es un fine-tune de tipo LoRA fusionado sobre Chatterbox Multilingual v3 de ResembleAI, convertido a MLX por mlx-community. El `tokenizer.json` incluido incorpora tokens adicionales, y `config.json` fija `vocab_size` y `text_tokens_dict_size` en 2466. El runtime antepone el token de idioma `[uk]` y admite etiquetas de estilo entre corchetes dentro del texto de entrada.

El conjunto de entrenamiento combina tres fuentes ucranianas: `knyshukvova/Solod-TTS-UK-OpenTTS-Voices-Emotions` (4 voces, 8.000 clips emocionales, 8,06 horas), `knyshukvova/Solod-TTS-UK-Synthetic-Voices-Emotions` (24 voces sintéticas, 14.880 clips emocionales, 26,75 horas; del grupo emocional se usaron 12.158 clips, 23,10 horas) y lecturas de estudio de Lada, Mykyta, Oleksa y Tetiana procedentes de `Yehor/opentts-uk` (17.870 clips únicos, 18,38 horas). En total son 28 voces y una lista de entrenamiento de 39.868 clips y 51,43 horas (19.934 clips emocionales, 30,78 horas, y 19.934 clips de estudio, 20,65 horas). No se detalla si hubo etapas de RLHF o DPO; no disponible.

## Capacidades

- Síntesis de voz en ucraniano a partir de texto, condicionada a un clip de referencia corto de la voz deseada.
- Control emocional mediante etiquetas de estilo: `neutral`, `happy`, `sad`, `angry`, `fearful`, `surprised`, `calm`, `excited`, `sarcastic`, `whispering`, `shouting`.
- Varias etiquetas en una misma petición, permitiendo cambios de emoción a lo largo de una locución.
- Soporte para marcas de acento ucraniano (U+0301) para mejorar la pronunciación.
- Ejecución local en Apple Silicon mediante la librería MLX (`mlx_audio.tts.generate`), sin llamadas a servicios en la nube.
- Voces de demostración asignadas a distintos hablantes (Mykyta, Tetiana, Oleksa, Lada, Oliver, Emily, Martina, Hugo); algunas referencias provienen de clips de Voice Design en inglés o español, pero la salida hablada es ucraniana.
- No dispone de capacidad de generación de texto, razonamiento, visión, tool calling ni agentes; es un modelo exclusivamente TTS.

## Casos de uso

- Narración de contenidos en ucraniano: lectura de artículos, audiolibros o newsletters con cambios de emoción marcados mediante etiquetas, pensado para productos que necesitan audio local sin subir textos a la nube.
- Asistentes de voz en aplicaciones macOS: integración en apps nativas de Apple Silicon usando MLX para responder al usuario con voz ucraniana expresiva y latencia baja al no depender de red.
- Doblaje y locución de material formativo: generar explicaciones con tono calmado o entusiasta según el segmento del curso, usando múltiples etiquetas en una misma locución.
- Prototipado de interfaces conversacionales: pruebas de UX con distintos hablantes (28 voces en el conjunto de entrenamiento) y estilo emocional sin coste de API externa.
- Accesibilidad: conversión de texto a voz para usuarios con discapacidad visual o lectora, con control de matiz (whispering, calmado) para mayor naturalidad.
- Producción de avisos y notificaciones habladas: mensajes breves en aplicaciones de escritorio o herramientas internas con tono sorpresa, alegría o urgencia según el evento.
- Investigación en fonética y prosodia ucraniana: experimentación con modelos locales que respetan acentos gráficos (U+0301) y variación emocional en un entorno reproducible.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Repositorio de pesos de 2,8 GB en safetensors MLX; la VRAM/unified memory estimada para inferencia no está publicada, pero el tamaño del repositorio da una referencia del pico de memoria necesaria en Apple Silicon.
- Diseñado para Apple Silicon (entorno MLX); no se indican GPUs NVIDIA recomendadas.
- No aplica directamente el despliegue en GPUs de consumo tipo RTX 4090, porque el formato de pesos es MLX, no GGUF ni safetensors de arquitectura estándar para vLLM.
- Opciones de despliegue: librería `mlx_audio.tts.generate` de MLX; llama.cpp, Ollama, vLLM o TGI no se mencionan como compatibles.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Solod-TTS-Chatterbox-Multilingual-UK-mlx | 693 M | No disponible | Apache-2.0 | Hugging Face (MLX) |
| ResembleAI/chatterbox (base, Multilingual v3) | No disponible | No disponible | MIT | Hugging Face |
| mlx-community/chatterbox-multilingual-v3 | No disponible | No disponible | Licencia del upstream (MIT) | Hugging Face (MLX) |

No se dispone de datos de rendimiento cuantitativo para comparar los tres modelos; la diferencia principal es que este modelo es un fine-tune con control emocional específico para ucraniano, mientras que los otros son la base multilingüe sin especialización ucraniana.

## Limitaciones y advertencias

- No clonar la voz de otra persona sin su consentimiento; el autor prohíbe explícitamente la suplantación de personas reales, el fraude, el acoso y cualquier grabación ilícita.
- Una referencia corta o ruidosa degrada la identidad del hablante.
- Los nombres poco frecuentes y los acentos no marcados pueden pronunciarse mal; se recomienda mantener las marcas de acento ucraniano (U+0301).
- El paquete se publica como Beta 1; puede contener inestabilidades o cambios.
- Está restringido en práctica al idioma ucraniano (aunque el base es multilingüe y hay referencias en inglés y español que producen salida ucraniana); no se garantiza calidad en otros idiomas de salida.
- Licencia Apache-2.0 con atribución obligatoria a los conjuntos de datos y al modelo base (MIT, Copyright (c) 2025 Resemble AI); revisar `LICENSE` y `NOTICE` antes de redistribuir.
- No apto para tareas distintas de TTS (no es un LLM ni está pensado para razonamiento, generación de texto o tool calling).
- Los clips de demostración del repositorio son voz sintética generada por este mismo fine-tune.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/knyshukvova/Solod-TTS-Chatterbox-Multilingual-UK-mlx
- Dataset emocional OpenTTS-Based: https://huggingface.co/datasets/knyshukvova/Solod-TTS-UK-OpenTTS-Voices-Emotions
- Dataset sintético emocional: https://huggingface.co/datasets/knyshukvova/Solod-TTS-UK-Synthetic-Voices-Emotions
- Dataset base OpenTTS-UK: https://huggingface.co/datasets/Yehor/opentts-uk
- Modelo base ResembleAI/chatterbox: https://huggingface.co/ResembleAI/chatterbox
- Conversión MLX de referencia: https://huggingface.co/mlx-community/chatterbox-multilingual-v3
