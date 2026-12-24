# FoxLabbz/ZONOS3-Small

## Resumen

ZONOS3-Small es un modelo omni de audio y lenguaje de tipo Mixture-of-Experts (MoE) desarrollado por Zyphra, con 61.000 millones de parámetros totales y 3.900 millones activos. Combina en un único modelo tareas de síntesis de voz (TTS), reconocimiento automático del habla (ASR), comprensión general de audio (Omni), traducción de voz y generación de sonido, todo ello con soporte para más de 100 idiomas hablados y 195 idiomas de traducción.

Su relevancia inmediata radica en que unifica tareas que tradicionalmente requieren pipelines separados (TTS + ASR + clasificación de audio + traducción) en una sola red con backbone híbrido Gated DeltaNet + atención global sobre MoE latente, de 48 capas, acoplado al códec de audio Zyphra Audio Codec 1 (ZAC 1) a 44,1 kHz con 15 fps y 10 codebooks. Además, se distribuye con licencia Apache 2.0 y pesos en safetensors y GGUF, con datos de entrenamiento publicados de forma abierta.

Este repositorio recoge la variante Small del modelo. El propio autor recomienda ZONOS3-Mini con sus runtimes WebGPU y GGML para entornos de navegador, móvil o portátil, lo que sitúa a Small en el segmento de autoalojamiento con GPU dedicada.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE) híbrida Gated DeltaNet + atención global con MoE latente, 48 capas, acoplada al códec ZAC 1 |
| Parámetros totales | 61.000 millones |
| Parámetros activos | 3.900 millones |
| Longitud de contexto | No disponible |
| Tipos de cuantización | GGUF; otros formatos de cuantización no disponibles |
| Idiomas soportados | Más de 100 idiomas de habla y 195 idiomas de traducción (lista completa de 143 códigos ISO en la ficha) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors y GGUF |

## Arquitectura y entrenamiento

El backbone de ZONOS3-Small es un transformer híbrido que alterna capas Gated DeltaNet (estado y atención lineal) con capas de atención global sobre una estructura MoE latente, con 48 capas en total. El modelo se combina con Zyphra Audio Codec 1 (ZAC 1), un códec de audio a 44,1 kHz, 15 frames por segundo y 10 codebooks, que proporciona la representación discreta del audio sobre la que opera el modelo. Esta configuración permite unificar entradas y salidas de texto y audio en un único espacio de representación, de ahí la etiqueta any-to-any.

El entrenamiento utiliza dos conjuntos de datos publicados por Zyphra: ZONOS3-dataset (audio de habla y etiquetas de ASR) y ZONOS3-Omni-Atlas (etiquetas de tareas conversacionales). No se han publicado en la información disponible el número total de tokens procesados, la composición detallada del dataset ni si se aplicó RLHF o DPO. El modelo se controla mediante pretrained prompts naturales y etiquetas inline, no mediante cabezales específicos por tarea.

## Capacidades

- TTS controlable con clonación de voz zero-shot desde una o varias clips de referencia (hasta 240 segundos en total, con o sin transcripciones).
- Diseño de voz a partir de descripción escrita (voice design) y control de estilo y entorno mediante el system prompt o el campo `instructions`.
- Etiquetas inline en lenguaje natural: `[laughs]`, `[dog barking in the background]`, `[pause:x]`, más 65 eventos de sonido no verbal canónicos.
- Generación de diálogos y escenas con múltiples hablantes mediante etiquetas `[speaker:1]`, `[speaker:2]`, etc., cada uno con su propia clip de referencia o descripción.
- ASR controlado por prompt: transcripción limpia, turnos de hablante, marcado de cambio de idioma, salida estructurada YAML/JSON y ASR descriptivo enriquecido con anotaciones entre corchetes sobre hablante, emoción, respiraciones y sonido de fondo.
- Traducción de voz a 195 idiomas de destino.
- Comprensión de audio (Omni): preguntas abiertas y descripciones libres de eventos, hablantes y entorno de grabación.
- Tool calling y salidas estructuradas en formato OpenAI para uso de herramientas sobre audio.
- Generación de paisajes sonoros no verbales, continuación de audio en bruto y text completion.

## Casos de uso

- Doblaje y localización multilingüe: el modelo traduce voz entre 195 idiomas y clona la voz original con hasta 240 segundos de referencia, lo que permite generar doblajes preservando el timbre del hablante en un solo pase.
- Sistemas de atención al cliente con voz sintética personalizada: TTS con control de estilo y entorno (por ejemplo, "close miked delivery at full bandwidth in a professional recording studio") y 65 eventos de sonido no verbal permite respuestas más naturales que un TTS plano.
- Transcripción de reuniones y actas estructuradas: el ASR controlado por prompt puede emitir tarjetas de intervención en YAML/JSON con hablante, emoción y respiraciones, integrándose directamente en pipelines de resumen sin postprocesado.
- Accesibilidad y audiolibros: clonación de voz y diseño de voz permiten generar narraciones en 100+ idiomas con un timbre coherente a lo largo de horas de audio.
- Análisis forense o de contenido de audio: Omni describe eventos, hablantes y entorno de la grabación en respuesta a preguntas abiertas, útil para etiquetado masivo o moderación de contenido.
- Producción musical y diseño sonoro: generación de paisajes sonoros y sonidos no verbales desde texto, y continuación de clips de audio para previsualizaciones rápidas.
- Asistentes de agente con audio in/out: el soporte de tool calling en formato OpenAI y salidas estructuradas permite conectar el modelo a APIs externas controlando la decisión de qué herramienta invocar a partir de audio.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El autor indica que ZONOS3-Mini con sus runtimes WebGPU y GGML es la opción recomendada para navegadores, móviles y portátiles, lo que implica que ZONOS3-Small está pensado para GPU dedicada.
- GPU recomendadas: no disponibles en la información proporcionada.
- Compatibilidad con GPU de consumo: no confirmada en la información disponible; el tamaño del repositorio (499,4 GB) sugiere que la inferencia en GPU de consumo requerirá cuantización GGUF.
- Opciones de despliegue: motor nativo `zonos3-serve` incluido en el repositorio `github.com/Zyphra/ZONOS3-Small`, librería Python y Studio UI del mismo repositorio; pesos en GGUF disponibles; API alojada en Zyphra Inference Cloud. No se mencionan vLLM, TGI ni Ollama en la información disponible.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| ZONOS3-Small | 61.000 M totales / 3.900 M activos | No disponible | Apache 2.0 | Pesos safetensors y GGUF, API alojada | Omni de audio con TTS, ASR, traducción y comprensión |
| ZONOS3-Mini | No disponible | No disponible | No disponible | WebGPU y GGML, recomendado en móvil y portátil | Variante pequeña de la misma familia |
| Otros modelos omni de audio | No disponible | No disponible | No disponible | No disponible | No se han identificado alternativas en la información disponible |

## Limitaciones y advertencias

- No se han publicado evaluaciones de sesgo en la información disponible; el modelo está entrenado sobre 100+ idiomas de habla y 195 idiomas de traducción, por lo que cabe esperar diferencias de calidad entre idiomas de alta y baja representación.
- Como todo modelo de generación de audio y texto, existe riesgo de alucinación, especialmente en ASR descriptivo y en respuestas Omni a preguntas abiertas; las transcripciones y descripciones deben verificarse en usos críticos.
- El modelo incorpora clonación de voz zero-shot y voice design; su uso para suplantar identidades sin consentimiento puede tener implicaciones legales independientemente de la licencia Apache 2.0.
- La licencia Apache 2.0 permite uso comercial, modificación y redistribución sin restricciones adicionales, pero no se han documentado aquí condiciones específicas de la model card para la clonación de voz.
- La longitud de contexto no está documentada; no se puede garantizar el rendimiento en clips de audio largos sin pruebas previas.
- El tamaño del repositorio (499,4 GB) indica que el despliegue completo requiere almacenamiento considerable y, presumiblemente, hardware de gama alta; la cuantización GGUF existe pero no se han publicado cifras de degradación de calidad.
- El propio autor recomienda ZONOS3-Mini para navegadores, móviles y portátiles, lo que sugiere que Small no es adecuado para entornos con recursos limitados.

## Enlaces

- [Ficha de Hugging Face de FoxLabbz/ZONOS3-Small](https://huggingface.co/FoxLabbz/ZONOS3-Small)
- [Blog de Zyphra sobre ZONOS3-Small](https://www.zyphra.com/our-work/zonos3-small)
- [Repositorio GitHub de ZONOS3-Small (motor `zonos3-serve`, librería Python y Studio UI)](https://github.com/Zyphra/ZONOS3-Small)
- [Zyphra Inference Cloud (API alojada)](https://platform.zyphra.com/)
- [Dataset Zyphra/ZONOS3-dataset](https://huggingface.co/datasets/Zyphra/ZONOS3-dataset)
- [Dataset Zyphra/ZONOS3-Omni-Atlas](https://huggingface.co/datasets/Zyphra/ZONOS3-Omni-Atlas)
- [Discord de Zyphra](https://discord.gg/gTW9JwST8q)
