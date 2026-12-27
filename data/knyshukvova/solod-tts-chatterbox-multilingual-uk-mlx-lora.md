# knyshukvova/Solod-TTS-Chatterbox-Multilingual-UK-mlx-lora

## Resumen

Solod-TTS-Chatterbox-Multilingual-UK-mlx-lora es un adaptador LoRA en formato MLX para síntesis de voz (text-to-speech) en ucraniano, construido sobre el modelo base mlx-community/chatterbox-multilingual-v3. Lo desarrolla Volodymyr Knyshuk (usuario knyshukvova) como proyecto individual y se publica como Beta 1 de la línea Solod-TTS. El objetivo es ofrecer síntesis de voz ucraniana con etiquetas de emoción ejecutándose de forma local en hardware Apple Silicon mediante el framework MLX, sin dependencia de APIs en la nube.

El adaptador tiene rango 16 y alpha 16, y amplía el modelo base con un vocabulario de etiquetas de estilo (once emociones) más el código de idioma ucraniano. El entrenamiento se realizó sobre 39.868 clips y 51,43 horas de audio ucraniano procedente de tres fuentes, con 28 voces distintas. El modelo no es un modelo de lenguaje generalista: es un componente especializado de TTS que requiere un clip de referencia de voz y una etiqueta de estilo para generar audio.

Su relevancia actual radica en que cubre un hueco poco poblado, la síntesis de voz emocional en ucraniano con inferencia 100 % local, y lo hace con licencia Apache-2.0 sobre el adaptador, aunque los pesos subyacentes de Chatterbox mantienen su aviso MIT original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (rango 16, alpha 16) sobre el modelo TTS Chatterbox Multilingual v3 en formato MLX |
| Parametros totales | No disponible (no se indica el número de parámetros del adaptador ni del modelo base) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (el modelo consume un clip de referencia de voz de duración corta, sin longitud de tokens especificada) |
| Tipos de cuantizacion | No disponible (se distribuye en safetensors para MLX; existen tarjetas "fused MLX" separadas en knyshukvova/Solod-TTS-Chatterbox-Multilingual-UK-mlx) |
| Idiomas soportados | Ucraniano (código `uk`) |
| Licencia | Apache-2.0 en el adaptador; pesos upstream de Chatterbox bajo aviso MIT |
| Formato de pesos | safetensors (adaptador MLX), con archivo `tokenizer.json` incluido |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA que se aplica sobre mlx-community/chatterbox-multilingual-v3 (conversión MLX de ResembleAI/chatterbox Multilingual v3, licencia MIT). El procedimiento de carga descrito exige ampliar el embedding de texto y la cabeza de texto a 2.466 filas, aplicar el LoRA y cargar `adapter.safetensors`. El adaptador también almacena `text_emb.extra` para el código de idioma `[uk]` y para las once etiquetas de estilo, lo que permite condicionar la generación con prefijos como `[happy]` junto a `lang_code="uk"`. No se documenta la arquitectura interna del modelo base (transformer, difusión o híbrido) en la información disponible.

El entrenamiento utilizó tres fuentes de audio ucraniano: `knyshukvova/Solod-TTS-UK-OpenTTS-Voices-Emotions` (4 voces —Lada, Mykyta, Oleksa y Tetiana—, 8.000 clips emocionales, 8,06 horas), `knyshukvova/Solod-TTS-UK-Synthetic-Voices-Emotions` (24 voces sintéticas, 14.880 clips emocionales, 26,75 horas, de las cuales 12.158 clips y 23,10 horas entraron en el pool emocional) y lecturas de estudio de las mismas cuatro voces provenientes de `Yehor/opentts-uk` (17.870 clips únicos, 18,38 horas). La mezcla final cubre 28 voces, con una lista de entrenamiento de 39.868 clips y 51,43 horas divididas en 19.934 clips emocionales (30,78 horas) y 19.934 clips de estudio (20,65 horas). No se documenta el uso de RLHF, DPO ni datos de refuerzo por preferencias.

## Capacidades

- Síntesis de voz (TTS) en ucraniano con inferencia local sobre hardware Apple Silicon vía MLX.
- Control de emoción mediante once etiquetas de estilo: `neutral`, `happy`, `sad`, `angry`, `fearful`, `surprised`, `calm`, `excited`, `sarcastic`, `whispering` y `shouting`.
- Clonación de voz condicionada a un clip de referencia corto (el autor advierte de que solo debe usarse con voces propias o con permiso del hablante).
- Condicionamiento explícito de idioma mediante el código `lang_code="uk"` y el token `[uk]` incorporado al embedding de texto.
- Soporte de marcas de acento ucranianas (U+0301) para mejorar la pronunciación en nombres raros o stress no marcado.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso, visión, audio de entrada distinto de la referencia o generación de texto; el modelo es exclusivamente TTS.

## Casos de uso

- Audiolibros y narración en ucraniano: el modelo permite generar lectura con voces consistentes (28 voces disponibles en el corpus) y matices emocionales por capítulo o diálogo usando etiquetas como `[calm]` o `[sad]`, todo ejecutándose de forma local sin costes de API.
- Accesibilidad para personas con discapacidad visual de habla ucraniana: integrado en un lector de pantalla o aplicación de lectura de documentos, convierte texto ucraniano en audio con pronunciación ajustada mediante marcas de acento y un clip de referencia del usuario.
- Asistentes de voz y automatización de hogar en local: al ejecutarse en MLX sobre Apple Silicon sin llamadas remotas, se puede embeker en un asistente doméstico que responda en ucraniano con estado emocional coherente (`[neutral]`, `[happy]`, `[whispering]`) y latencia reducida.
- Producción de contenido educativo y divulgativo en ucraniano: generación de lecciones o pódcasts con alternancia de voces (masculinas y femeninas del corpus) y estilos diferenciados para segmentos expositivos, informativos y persuasivos.
- Prototipado de videojuegos y experiencias interactivas en ucraniano: NPCs con líneas de diálogo etiquetadas por emoción (`[angry]`, `[fearful]`, `[excited]`) generadas localmente durante el desarrollo, sin depender de servicios de terceros.
- Doblaje y locución de material interno: doblaje de vídeos de formación, tutoriales o demos para equipos ucranianos usando una voz autorizada como referencia y etiquetas de estilo para adaptar el tono al guion.
- Investigación en fonética y prosodia ucraniana: análisis controlado de la respuesta del modelo ante etiquetas emocionales y marcas de acento, útil para estudiar cómo un TTS multilingüe se adapta a un idioma de recursos limitados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- Al ser un adaptador LoRA en formato MLX sobre Chatterbox Multilingual v3, los requisitos reales vienen determinados por el modelo base. No se proporciona VRAM estimada en la información disponible.
- Requiere hardware compatible con MLX (Apple Silicon: chips M1, M2, M3, M4 y sus variantes Pro/Max/Ultra). No se documenta soporte en GPU NVIDIA ni en CPU x86.
- No se indica si cabe en GPU consumer específicas ni qué modelo concreto de chip Apple se ha utilizado como referencia.
- Opciones de despliegue: el uso documentado es cargar el modelo base con MLX, ampliar el embedding y la cabeza de texto a 2.466 filas, aplicar el LoRA y cargar `adapter.safetensors`. No se documenta integración con vLLM, llama.cpp, Ollama ni TGI (ninguno de ellos es compatible de forma estándar con MLX).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Idiomas | Licencia | Disponibilidad en MLX | Emociones |
|---|---|---|---|---|---|
| Solod-TTS-Chatterbox-Multilingual-UK-mlx-lora | Adaptador LoRA para TTS | Ucraniano | Apache-2.0 (adaptador) / MIT (base) | Sí | 11 etiquetas de estilo |
| mlx-community/chatterbox-multilingual-v3 | Modelo base TTS | Multilingüe | MIT | Sí | No documentadas en la información disponible |
| ResembleAI/chatterbox Multilingual v3 | Modelo base TTS | Multilingüe | MIT | Con versión MLX de la comunidad | No documentadas en la información disponible |
| Yehor/opentts-uk | Dataset (no modelo) | Ucraniano | Apache-2.0 | No aplica | No aplica |

La información disponible no incluye otros modelos TTS ucranianos comparables ni datos de rendimiento que permitan una comparación cuantitativa. La comparativa se limita al modelo base y a su conversión MLX.

## Limitaciones y advertencias

- La clonación de voz sin consentimiento del hablante está prohibida por el autor, así como la suplantación de personas reales, el fraude, el acoso o cualquier grabación ilícita.
- El modelo se publica como Beta 1; el autor no documenta evaluación de calidad subjetiva ni MOS.
- Un clip de referencia corto o con ruido debilita la identidad del hablante en la salida.
- Nombres poco frecuentes y stress no marcado pueden pronunciarse mal; se recomienda mantener las marcas de acento ucranianas (U+0301).
- Solo se soporta ucraniano; no hay evidencia de capacidad multilingüe en esta versión.
- No se documentan sesgos específicos conocidos ni tasas de alucinación, pero al ser un modelo generativo de audio existe riesgo de artefactos, prosodia anómala o pronunciación incorrecta en entradas fuera de distribución.
- La licencia Apache-2.0 se aplica al adaptador; los pesos upstream de Chatterbox conservan su aviso MIT original (ver `NOTICE` y `LICENSE` en el repositorio). Cualquier uso comercial debe cumplirse con ambas condiciones.
- El repositorio aparece con tamaño 0,0 GB y 0 descargas en el momento de la consulta, lo que sugiere una publicación reciente y poco validada por la comunidad.
- La ejecución está restringida a MLX (Apple Silicon); no se documenta ruta de despliegue en CUDA ni en CPU.
- El repo incluye un `tokenizer.json` que debe usarse; ignorarlo puede romper la extensión del vocabulario a 2.466 filas.

## Enlaces

- Hugging Face del modelo: https://huggingface.co/knyshukvova/Solod-TTS-Chatterbox-Multilingual-UK-mlx-lora
- Modelo base en MLX: https://huggingface.co/mlx-community/chatterbox-multilingual-v3
- Modelo base upstream: https://huggingface.co/ResembleAI/chatterbox
- Versión fusionada con ejemplos de audio: https://huggingface.co/knyshukvova/Solod-TTS-Chatterbox-Multilingual-UK-mlx
- Dataset de voces emocionales (4 voces): https://huggingface.co/datasets/knyshukvova/Solod-TTS-UK-OpenTTS-Voices-Emotions
- Dataset de voces sintéticas emocionales: https://huggingface.co/datasets/knyshukvova/Solod-TTS-UK-Synthetic-Voices-Emotions
- Dataset de lecturas de estudio: https://huggingface.co/datasets/Yehor/opentts-uk
