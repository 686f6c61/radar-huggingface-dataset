# knyshukvova/Solod-TTS-Chatterbox-Multilingual-UK-mlx

## Resumen

Solod-TTS-Chatterbox-Multilingual-UK-mlx es un modelo de síntesis de voz (text-to-speech) en ucraniano, afinado sobre la versión multilingüe v3 de Chatterbox de ResembleAI y convertido a formato MLX para su ejecución local en hardware Apple Silicon. Lo desarrolla Volodymyr Knyshuk (usuario knyshukvova en Hugging Face) como un proyecto individual, y se publica en su primera versión Beta 1.

El modelo resuelve la generación de voz ucraniana con control emocional mediante etiquetas de estilo, sin depender de API en la nube: la inferencia se realiza enteramente en el dispositivo del usuario. Incorpora clonación de voz a partir de un clip de referencia corto y once estilos emocionales (`neutral`, `happy`, `sad`, `angry`, `fearful`, `surprised`, `calm`, `excited`, `sarcastic`, `whispering`, `shouting`).

Es relevante ahora porque cubre un nicho poco atendido —TTS ucraniano emocional local— y porque los pesos MLX fusionados (LoRA y tabla ampliada de tokens `[uk]`/estilo ya integrados) simplifican su uso en Macs con Apple Silicon mediante la librería `mlx_audio`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (fine-tune de Chatterbox Multilingual v3; pesos convertidos a MLX) |
| Parametros totales | 693.256.959 (según metadatos del Hub) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos MLX en safetensors; no se detallan variantes cuantizadas) |
| Idiomas soportados | ucraniano (`uk`) |
| Licencia | Apache-2.0 (nota MIT de los pesos originales de Chatterbox incluida en NOTICE) |
| Formato de pesos | safetensors (MLX) |

## Arquitectura y entrenamiento

No se detalla la arquitectura interna en la model card; se indica que el modelo parte de Chatterbox Multilingual v3 de ResembleAI (licencia MIT), convertido a MLX por `mlx-community/chatterbox-multilingual-v3`, y que sobre esa base se aplicó un afinado con actualizaciones LoRA y una tabla ampliada de tokens `[uk]` y de estilo, ya fusionadas en los pesos publicados. El `tokenizer.json` del repositorio incluye los tokens extra, y `config.json` fija `vocab_size` y `text_tokens_dict_size` en 2466.

El entrenamiento usó tres fuentes de audio en ucraniano: el conjunto `Solod-TTS-UK-OpenTTS-Voices-Emotions` (4 voces, 8.000 clips emocionales, 8,06 horas), el conjunto `Solod-TTS-UK-Synthetic-Voices-Emotions` (24 voces sintéticas, 14.880 clips emocionales, 26,75 horas, de las cuales el grupo emocional usó 12.158 clips y 23,10 horas) y lecturas de estudio de las voces Lada, Mykyta, Oleksa y Tetiana procedentes de `Yehor/opentts-uk` (17.870 clips únicos, 18,38 horas). La mezcla total abarca 28 voces, 39.868 clips y 51,43 horas, repartidas en 19.934 clips emocionales (30,78 horas) y 19.934 clips de estudio (20,65 horas). No se mencionan datos sobre RLHF, DPO ni número de pasos de entrenamiento.

## Capacidades

- Síntesis de voz en ucraniano a partir de texto, con prefijo de token de idioma `[uk]` aplicado por el runtime.
- Clonación de voz condicionada por un clip de referencia corto (`ref_audio`).
- Control emocional mediante once etiquetas de estilo: neutral, happy, sad, angry, fearful, surprised, calm, excited, sarcastic, whispering y shouting.
- Soporte de marcas de acento ucranianas (U+0301) para mejorar la pronunciación en nombres raros y estrés no marcado.
- Ejecución local en Apple Silicon mediante MLX, sin envío de datos a servicios externos.
- No se documentan capacidades de tool calling, agentes, visión, audio de entrada o razonamiento multi-paso.

## Casos de uso

- Audiolibros y narración en ucraniano: el modelo permite narrar capítulos largos con voces estables y alternar estilos emocionales según el pasaje, todo en local y sin coste por API.
- Asistentes de voz locales en Mac: integrar la generación con MLX en una aplicación de escritorio para leer notificaciones, correos o resúmenes en voz alta sin enviar contenido sensible a la nube.
- Prototipado de interfaces conversacionales en ucraniano: probar diálogos multi-etiqueta (por ejemplo, `[sad]` en una frase y `[excited]` en la siguiente) usando los audios de referencia del repositorio como base de evaluación.
- Doblaje y contenido para creadores: grabar locuciones con un clip de referencia propio y aplicar etiquetas de estilo para ajustar el tono entre escenas, manteniendo la identidad vocal en todo el proyecto.
- Accesibilidad: convertir texto de aplicaciones o documentos en ucraniano a voz con una voz personal autorizada, útil para usuarios con dificultades de lectura.
- Investigación en TTS y fonética ucraniana: el modelo sirve como punto de partida para experimentos de prosodia y manejo de acentos (U+0301), con pesos fusionados fáciles de cargar en MLX.
- Generación de diálogos y guiones: el repositorio incluye una muestra de diálogo con cambios de emoción (`samples/story/dialogue.wav`) que ilustra la composición de escenas con varias voces y estilos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Inferencia pensada para Apple Silicon con la librería MLX (`mlx_audio.tts.generate.generate_audio`); no se documentan soportes para GPU CUDA ni CPU genéricas.
- Tamaño del repositorio: 2,8 GB; los pesos suman 693.256.959 parámetros, de modo que la carga completa requiere del orden de 2,8 GB de memoria unificada en precisión de los pesos publicados, sin que la model card detalle cuantizaciones alternativas.
- No se indican GPU recomendadas concretas ni VRAM mínima; el uso está orientado a equipos Apple Silicon de memoria unificada.
- No hay datos de latencia ni throughput publicados.
- Opciones de despliegue: únicamente MLX (`mlx_audio`) según la documentación; no se mencionan vLLM, llama.cpp, Ollama ni TGI.

## Comparativa con modelos similares

| Modelo | Parametros | Idiomas | Control emocional | Licencia | Formato / despliegue |
|---|---|---|---|---|---|
| Solod-TTS-Chatterbox-Multilingual-UK-mlx | 693.256.959 | uk | 11 etiquetas de estilo | Apache-2.0 (base MIT) | MLX / safetensors |
| mlx-community/chatterbox-multilingual-v3 | no disponible | multilingúe | no documentado en la ficha | MIT (según la model card) | MLX |
| ResembleAI/chatterbox (Multilingual v3) | no disponible | multilingüe | no documentado en la ficha | MIT (según la model card) | no disponible |

La comparativa se limita a los eslabones de la cadena de origen, ya que no se han proporcionado datos de otros modelos TTS comparables en ucraniano. El diferencial de Solod-TTS es el ajuste al ucraniano con voces emocionales y la fusión de LoRA más la tabla de tokens extra en unos pesos MLX listos para usar.

## Limitaciones y advertencias

- No se debe clonar la voz de otra persona sin su consentimiento; tampoco usar el modelo para suplantar a una persona real ni para generar habla que engañe sobre quién habla.
- Prohibido el uso para fraude, acoso o cualquier grabación ilícita según la model card.
- Un clip de referencia corto o con ruido debilita la identidad del hablante.
- Los nombres raros y el estrés no marcado pueden pronunciarse mal; conviene conservar las marcas de acento ucraniano (U+0301).
- El modelo está en fase Beta 1 y no publica benchmarks ni métricas objetivas de calidad.
- Solo soporta ucraniano; las voces de referencia en inglés o español sirven para condicionar el timbre, pero la salida hablada es ucraniana.
- Riesgo de alucinación en TTS no cuantificado: no hay datos publicados sobre errores de pronunciación o artefactos.
- Uso comercial permitido por Apache-2.0, pero deben respetarse los avisos de atribución a `Yehor/opentts-uk` (Apache-2.0, copyright 2022 Yehor Smoliakov) y la nota MIT de los pesos originales de Chatterbox.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/knyshukvova/Solod-TTS-Chatterbox-Multilingual-UK-mlx
- Modelo base MLX: https://huggingface.co/mlx-community/chatterbox-multilingual-v3
- Dataset de voces emocionales: https://huggingface.co/datasets/knyshukvova/Solod-TTS-UK-OpenTTS-Voices-Emotions
- Dataset de voces sintéticas emocionales: https://huggingface.co/datasets/knyshukvova/Solod-TTS-UK-Synthetic-Voices-Emotions
- Dataset de referencia de estudio: https://huggingface.co/datasets/Yehor/opentts-uk
- Base original (ResembleAI/chatterbox Multilingual v3): no se proporciona el enlace en la información disponible
