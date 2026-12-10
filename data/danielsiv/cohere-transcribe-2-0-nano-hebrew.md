# danielsiv/cohere-transcribe-2.0-nano-hebrew

## Resumen

Cohere Transcribe 2.0 Nano Hebrew es un ajuste fino completo (full fine-tune, no LoRA) del modelo de reconocimiento automático del habla CohereLabs/cohere-transcribe-2.0-nano, desarrollado por el usuario danielsiv. El objetivo es añadir hebreo a las 14 lenguas que ya soportaba el modelo original, ya que el vocabulario nativo de Cohere carecía por completo de piezas hebreas y el modelo base escribía hebreo únicamente mediante byte fallback. La relevancia de este trabajo radica en que demuestra que un modelo ASR compacto de unos 456 millones de parámetros puede adquirir una lengua nueva con un único pase de entrenamiento de apenas 5,7 horas en hardware de consumo (Apple M3 Max).

Arquitectónicamente se apoya en la familia cohere_asr_v2 (transformers, safetensors) y mantiene la interfaz de petición de transcripción del modelo base, ampliando el prompt template para aceptar `he` y `auto`. El resultado es un modelo especializado en hebreo conversacional y de lectura, con detección automática de idioma funcional, pero con una regresión notable en inglés (de 4,6 % a 10,8 % de WER), por lo que el autor recomienda emparejarlo con el Nano original para uso en inglés.

Se trata de un modelo personal y experimental, publicado bajo licencia Apache 2.0, sin descargas ni valoraciones en el momento de redactar esta ficha, y sin evaluación en escenarios reales como dictado con AirPods. Es adecuado para experimentación con ASR en hebreo y como caso de estudio de adaptación lingüística de bajo coste, no como solución de producción sin validación previa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | cohere_asr_v2 (transformers, ASR seq2seq) |
| Parametros totales | 455.985.527 (dato real de safetensors) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; repo de 0,9 GB) |
| Idiomas soportados | he (hebreo), en (ingles); deteccion automatica via `auto`/`<|unklang|>` |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un ajuste fino completo del Cohere Transcribe 2.0 Nano, un ASR seq2seq de la familia cohere_asr_v2 con 456 millones de parámetros. No se trata de un LoRA: todos los pesos fueron entrenados durante un pase de 4.171 pasos de optimizador con batch de 48, en un Apple M3 Max durante aproximadamente 5,7 horas. La innovación clave es la ampliación del vocabulario para incorporar hebreo, ya que el vocabulario original de Cohere no contenía piezas hebreas y el modelo base recurría al byte fallback. Además, la mitad de los clips de cada idioma se entrenaron sin etiqueta de idioma (`<|unklang|>`), de modo que el modelo aprende a detectar la lengua por sí mismo.

Los datos de entrenamiento combinan aproximadamente 300 horas de hebreo conversacional de multitud (ivrit-ai/crowd-transcribe-v5, 210.000 clips tras filtrado), unas 50 horas de Wikipedia leída (ivrit-ai/crowd-recital-whisper-training, 6.500 clips con segmentos temporizados completos) y 80.000 clips en inglés de mythicinfinity/libritts_r (subconjuntos clean.100, clean.360 y other.500). El subconjunto de la Knesset no estuvo disponible en esta ejecución. Los datos hebreos de ivrit.ai se usan bajo su licencia (CC BY 4.0, limitada a entrenamiento de modelos de IA e investigación académica) y requieren atribución a ivrit.ai.

## Capacidades

- Transcripción de voz a texto en hebreo conversacional y hebreo de lectura (Wikipedia).
- Transcripción en inglés, aunque con calidad degradada respecto al modelo base.
- Detección automática de idioma mediante `auto`/`<|unklang|>`; el prompt template acepta `he` y `auto` además de los idiomas originales de Cohere.
- Selección explícita de idioma mediante el parámetro `language` en `apply_transcription_request`.
- Funciona con la API estándar de transformers (`AutoProcessor`, `AutoModelForSpeechSeq2Seq`), lo que facilita su integración en pipelines existentes.
- No soporta timestamps ni etiquetas de hablante.
- No se documentan capacidades de tool calling, agentes, visión ni audio más allá de la transcripción.

## Casos de uso

- Transcripción de reuniones y conversaciones en hebreo: el modelo está entrenado con hebreo conversacional de multitud y detecta el idioma automáticamente, por lo que puede transcribir audio espontáneo sin indicar la lengua de antemano.
- Subtitulado de contenido en hebreo: adecuado para vídeos de habla clara y segmentos cortos (el entrenamiento usó clips de 150 segundos o menos), generando texto plano que luego se alinea manualmente al carecer de timestamps.
- Investigación en ASR multilingüe: sirve como caso de estudio reproducible de adaptación de una lengua nueva a un modelo compacto con un solo pase de entrenamiento en hardware de consumo.
- Prototipado de asistentes de voz en hebreo: al integrarse con transformers, puede conectarse a un front-end de dictado o a un bot de voz para pruebas de concepto.
- Archivado y búsqueda de audio en hebreo: transcripción por lotes de grabaciones de lectura (Wikipedia u otros corpus leídos) para indexación textual.
- Evaluación comparativa de ajustes finos: útil para medir el coste/beneficio de añadir hebreo frente al modelo base, con métricas WER publicadas sobre FLEURS y crowd-transcribe-v5.
- Emparejamiento con el Nano original: en pipelines bilingües hebreo-inglés, usar este modelo para hebreo y el Cohere Transcribe 2.0 Nano original para inglés, dado que el inglés aquí regresiona.

## Benchmarks y rendimiento

WER con el modelo eligiendo el idioma (texto normalizado: minúsculas, puntuación eliminada, niqqud hebreo eliminado). Pruebas: 500 clips de hebreo cotidiano reservados de crowd-transcribe-v5, y 300 clips de FLEURS hebreo e inglés.

| Prueba | Nano original | Este ajuste fino |
|---|---|---|
| Hebreo cotidiano | mas del 100 % (no escribe hebreo) | 21,7 % |
| Hebreo de lectura (FLEURS `he_il`) | mas del 100 % | 27,8 % |
| Inglés (FLEURS `en_us`) | 4,6 % | 10,8 % |

Al dar el idioma explícitamente los resultados cambian poco (21,3 % y 28,0 % en hebreo, 9,7 % en inglés), lo que confirma que la detección automática funciona. El inglés regresiona de 4,6 % a 10,8 % de WER.

## Requisitos de hardware

- VRAM estimada para inferencia: con 456 millones de parámetros y pesos safetensors de aproximadamente 0,9 GB, la inferencia en fp32 requiere del orden de 1,8 GB de pesos más memoria de activaciones; en fp16/bf16 se reduce a alrededor de 0,9 GB de pesos. Las cifras exactas de activaciones no están disponibles.
- GPU recomendadas: no se especifican; por tamaño, cualquier GPU con al menos 4-8 GB de VRAM debería poder alojar el modelo en precisión reducida.
- Cabe en GPU de consumo: sí, previsiblemente en RTX 3060, RTX 4060, RTX 4090 y similares, aunque el autor no publica requisitos oficiales.
- Opciones de despliegue: transformers (documentado en la model card); vLLM, llama.cpp, Ollama o TGI no están documentados para este modelo.
- Latencia y throughput: no disponibles. El entrenamiento se realizó en Apple M3 Max, lo que sugiere viabilidad en hardware Apple Silicon, pero no se publican métricas de inferencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | WER hebreo | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Este ajuste (cohere-transcribe-2.0-nano-hebrew) | 456 M | no disponible | he, en | 21,7 % (cotidiano), 27,8 % (lectura) | apache-2.0 | Hugging Face |
| CohereLabs/cohere-transcribe-2.0-nano | no disponible | no disponible | 14 idiomas (sin hebreo nativo) | mas del 100 % (no escribe hebreo) | apache-2.0 | Hugging Face |
| Modelos ASR multilingües tipo Whisper | no disponible en esta ficha | no disponible | multilingüe | no disponible | variable | Hugging Face |

La comparación con alternativas de la misma categoría (por ejemplo, variantes de Whisper ajustadas a hebreo) no está disponible en la información proporcionada.

## Limitaciones y advertencias

- El inglés es notablemente peor que en el modelo base (10,8 % frente a 4,6 % de WER); el autor recomienda usar el Nano original para inglés.
- Entrenado con habla hebrea cotidiana y Wikipedia leída de 150 segundos o menos; no incluye habla formal de la Knesset ni grabaciones con ruido.
- No genera timestamps ni etiquetas de hablante.
- Es un modelo personal y experimental; no ha sido evaluado en dictado real con AirPods ni en otros escenarios de producción.
- Riesgo de alucinación y errores en audio ruidoso o con acentos no representados en el corpus de entrenamiento.
- Los datos hebreos de ivrit.ai están sujetos a su licencia (CC BY 4.0, limitada a entrenamiento de modelos de IA e investigación académica) y requieren atribución a ivrit.ai; conviene revisar los términos antes de un uso comercial.
- Aunque los pesos se publican bajo Apache 2.0, la procedencia de los datos de entrenamiento impone condiciones adicionales que deben verificarse.
- Sin descargas ni valoraciones en el momento de la ficha, lo que limita la evidencia de calidad por parte de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/danielsiv/cohere-transcribe-2.0-nano-hebrew
- Modelo base: https://huggingface.co/CohereLabs/cohere-transcribe-2.0-nano
- Dataset ivrit-ai/crowd-transcribe-v5: https://huggingface.co/datasets/ivrit-ai/crowd-transcribe-v5
- Dataset ivrit-ai/crowd-recital-whisper-training: https://huggingface.co/datasets/ivrit-ai/crowd-recital-whisper-training
- Dataset mythicinfinity/libritts_r: https://huggingface.co/datasets/mythicinfinity/libritts_r
- Licencia de ivrit.ai: https://www.ivrit.ai/en/the-license/
