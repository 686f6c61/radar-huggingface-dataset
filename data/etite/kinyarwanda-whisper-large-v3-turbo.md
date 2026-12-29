# etite/kinyarwanda-whisper-large-v3-turbo

## Resumen

El modelo `etite/kinyarwanda-whisper-large-v3-turbo` es un sistema de reconocimiento automático del habla (ASR) especializado exclusivamente en kinyarwanda, desarrollado por ETITE Ltd. y ofrecido a través de Yacu AI. Se trata de un ajuste fino (fine-tuning) del modelo `openai/whisper-large-v3-turbo` de OpenAI, entrenado sobre el conjunto de datos `DigitalUmuganda/Afrivoice_Kinyarwanda`, y produce transcripciones con mayúsculas y puntuación.

El modelo no está disponible como descarga libre: los archivos se distribuyen únicamente bajo un acuerdo de licencia comercial firmado con ETITE Ltd. (`etite-model-licence-agreement`), o bien mediante una API alojada en preparación. Es relevante para organizaciones que necesitan transcripción de audio en kinyarwanda con un rendimiento medido (WER entre 4,22 % y 19,78 % según el dominio), ya que el modelo base de Whisper tiene un soporte limitado para esta lengua de bajos recursos.

La arquitectura subyacente es la de Whisper large-v3-turbo (transformer encoder-decoder), con parámetros no especificados en la información disponible. El contexto de audio se procesa en fragmentos de hasta 30 segundos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (Whisper large-v3-turbo, fine-tuning) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | Fragmentos de audio de hasta 30 segundos; audio más largo se corta en silencios |
| Tipos de cuantizacion | float32 (Transformers safetensors), float16 (CTranslate2), int8 (CTranslate2) |
| Idiomas soportados | Kinyarwanda (rw) únicamente |
| Licencia | `etite-model-licence-agreement` (acuerdo comercial de ETITE Ltd.) |
| Formato de pesos | Safetensors (Transformers), CTranslate2 float16, CTranslate2 int8 |

## Arquitectura y entrenamiento

El modelo parte de `openai/whisper-large-v3-turbo` (licencia MIT) y se ha ajustado mediante fine-tuning supervisado sobre el conjunto `DigitalUmuganda/Afrivoice_Kinyarwanda`. Se ha entrenado con el token de idioma `sw` (suajili), ya que Whisper no dispone de token nativo para kinyarwanda. El modelo ha perdido las capacidades multilingües del original: ya no reconoce inglés ni francés.

Entre las innovaciones técnicas destacables, la model card documenta un ajuste en el proceso de decodificación: decodificación greedy con fallback de temperatura (ratio de compresión 2,4, log-probabilidad −1,0) y detección de voz activada (`vad_filter=True` en faster-whisper). La puntuación generada se evalúa con una métrica F1: en habla espontánea, los puntos F1 79–90 y las comas F1 61–70; en frases leídas la puntuación es más débil. No se mencionan datos de RLHF ni DPO.

## Capacidades

- Reconocimiento automático del habla en kinyarwanda exclusivamente.
- Transcripción con mayúsculas y puntuación (puntos y comas).
- Procesamiento de audio en fragmentos de hasta 30 segundos, ensamblados secuencialmente.
- Decodificación greedy con fallback de temperatura.
- Detección de voz (VAD) para evitar texto inventado en silencio o ruido.
- No soporta tool calling, function calling ni agentes.
- No soporta capacidades de visión ni audio multimodal.
- No proporciona timestamps por palabra, solo inicio y fin de cada fragmento.
- No soporta otros idiomas aparte del kinyarwanda.

## Casos de uso

- Transcripción de entrevistas y entrevistas a distancia en kinyarwanda: el modelo produce texto con puntuación lo que facilita la revisión, con un WER de 19,78 % en Common Voice (frases leídas).
- Atención al cliente en Rwanda: transcripción de llamadas y mensajes de voz mediante la API alojada (en preparación) de Yacu AI, con detección de voz activada para ignorar silencios.
- Documentación de reuniones gubernamentales o administrativas: el conjunto de pruebas de gobierno reporta un WER de 12,83 %.
- Testimony y registros sanitarios: el dominio sanidad reporta un WER de 5,25 %, adecuado para transcripción de consultas médicas en kinyarwanda.
- Contenido educativo y formación: WER de 4,22 % en el dominio educativo, útil para transcribir material de formación.
- Investigación lingüística y creación de corpus: generación de transcripciones de audio para construir datasets de kinyarwanda, aunque debe advertirse a los usuarios que las transcripciones son generadas por máquina.
- Asistencia a agricultores y servicios financieros: WER de 6,47 % en agricultura y 14,16 % en finanzas, con las advertencias oportunas sobre referencias mal asociadas en el dominio financiero.

## Benchmarks y rendimiento

Los resultados se midieron con la configuración recomendada: CTranslate2 float16 en GPU, decodificación greedy con fallback, `vad_filter=True` y fragmentos de hasta 30 segundos.

| Test set | WER, % [rango 95 %] |
|---|---|
| Common Voice 28.0 test (frases leídas) | 19,78 [18,24; 21,45] |
| Afrivoice agriculture test | 6,47 [4,31; 10,04] |
| Afrivoice education test | 4,22 [3,24; 5,66] |
| Afrivoice financial test | 14,16 [9,74; 18,59] |
| Afrivoice government test | 12,83 [7,63; 18,55] |
| Afrivoice health test | 5,25 [3,80; 6,62] |

La puntuación F1 de puntuación en habla espontánea es 79–90 para puntos y 61–70 para comas. En frases leídas la puntuación es más débil (sin valores numéricos en la información disponible). No se han publicado resultados comparativos con otros modelos en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no especificada en la información disponible; depende de la cuantización (float32 con Transformers, float16 o int8 con CTranslate2).
- GPU recomendadas: no disponibles en la información proporcionada.
- Cabe en GPU consumer: no disponible; el modelo base es Whisper large-v3-turbo y el modelo recomienda CTranslate2 int8 para CPU o GPU con menos memoria.
- Opciones de despliegue: Hugging Face Transformers (safetensors), faster-whisper (CTranslate2 float16 en GPU, int8 en CPU), API alojada de Yacu AI (en preparación), vLLM/llama.cpp/Ollama no mencionados.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| etite/kinyarwanda-whisper-large-v3-turbo | no disponible | Fragmentos de 30 s | etite-model-licence-agreement | Solo bajo orden comercial o API |
| openai/whisper-large-v3-turbo | no disponible | Fragmentos de 30 s | MIT | Descarga libre |
| DigitalUmuganda/Afrivoice_Kinyarwanda (dataset) | n/a | n/a | no disponible | Dataset público |

No se dispone de otros modelos ASR especializados en kinyarwanda en la información proporcionada para una comparativa numérica.

## Limitaciones y advertencias

- Solo funciona en kinyarwanda; ha perdido inglés y francés.
- Las transcripciones son generadas por máquina y deben señalarse como tales a los lectores.
- Sin detección de voz (`vad_filter=True`), el modelo produce texto inventado en silencio y ruido: en 100 clips sin voz se generó texto fluido inventado en 100 de 100; con detección de voz, 97 de 100 no dieron texto.
- La detección de voz tiene un coste: en grabaciones de 2 a 10 minutos, el WER fue +0,15 puntos mayor (+0,03, +0,25), principalmente por caída de palabras silenciosas; en Common Voice el WER empeoró +0,24 (+0,08, +0,46) con CTranslate2 float16 y 24 de 16.214 clips no dieron texto.
- No proporciona timestamps por palabra, solo inicio y fin de cada fragmento.
- La puntuación en frases leídas es más débil que en habla espontánea.
- Parte de los resultados en los dominios financiero y gobierno proviene de referencias mal asociadas a las grabaciones.
- Los conjuntos de prueba de Afrivoice tienen solo 12–18 hablantes, por lo que los rangos de confianza son amplios.
- Licencia comercial restrictiva: los archivos no están en el repositorio; se entregan solo bajo orden firmada con ETITE Ltd. Los usos están sujetos a la Acceptable Use Policy y al Model Schedule 1.
- No se han probado voces de fondo, radio, ruido de línea telefónica ni música.

## Enlaces

- Hugging Face: https://huggingface.co/etite/kinyarwanda-whisper-large-v3-turbo
- Modelo base: https://huggingface.co/openai/whisper-large-v3-turbo
- Web: https://yacu.ai
- Contacto: hi@yacu.ai
