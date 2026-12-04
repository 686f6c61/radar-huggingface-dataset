# fotiecodes/turaco-csm-tts-wes-1b

## Resumen
Turaco-csm-tts-wes-1b es un modelo de texto a voz (TTS) especializado en camerunés pidgin inglés (WES), desarrollado por fotiecodes dentro de la iniciativa Turaco, orientada a lenguas africanas de bajos recursos. Se construye sobre Sesame CSM 1B (unsloth/csm-1b), un modelo de generación de habla de 1,63 mil millones de parámetros, mediante un ajuste fino con LoRA que posteriormente se fusiona en un checkpoint completo en FP16.

El modelo resuelve un problema concreto: la práctica ausencia de tecnología de voz para el camerunés pidgin, una lengua con escasa representación en corpus y modelos comerciales. Para ello emplea el subconjunto de camerunés pidgin de Common Voice Scripted Speech 27.0 (400 grabaciones de entrenamiento, 32 de validación y 51 de test), con audio remuestreado a 24 kHz mono.

Se trata de un piloto de investigación de un solo hablante, no de un producto listo para producción. La validación reportada es pérdida teacher-forced (de 6,102 a 5,130, una reducción del 15,93%), no métricas perceptivas ni de error de palabra; el autor lo documenta explícitamente. Su relevancia actual radica en demostrar que un ajuste LoRA ligero (60 pasos, 228 segundos en Tesla T4) puede adaptar un TTS multimodal a una lengua de bajos recursos con licencia Apache 2.0.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | CSM (Sesame Conversational Speech Model) sobre transformer, texto a audio |
| Parámetros totales | 1.632.100.161 (~1,63 B) |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible (checkpoint publicado en FP16) |
| Idiomas soportados | wes (camerunés pidgin inglés) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (transformers) |
| Modelo base | unsloth/csm-1b |
| Método de ajuste | LoRA (r=32, alpha=32), fusionado en el checkpoint final |
| Salida de audio | 24 kHz mono WAV |
| Tamaño del repositorio | 3,3 GB |
| Pipeline | text-to-speech |

## Arquitectura y entrenamiento
El modelo hereda la arquitectura CSM de Sesame, un modelo de generación de habla que combina representaciones de texto y audio para producir waveforms condicionadas por texto y, opcionalmente, por una referencia de audio del hablante. El ajuste se realizó con LoRA de rango 32 y alpha 32 sobre los módulos q_proj, k_proj, v_proj, o_proj, gate_proj, up_proj y down_proj, con dropout 0 y sin bias. Los adaptadores se fusionaron en el checkpoint completo, de modo que la carga no requiere PEFT ni el modelo base por separado.

El entrenamiento empleó 400 grabaciones de entrenamiento y 32 de validación, con batch efectivo de 8 (batch 2 × acumulación 4), tasa de aprendizaje 2e-4, schedule lineal con 5 pasos de warmup, AdamW de 8 bits con weight decay 0,001, precisión FP16 en una Tesla T4, gradient checkpointing de Unsloth y semilla 3407. Se ejecutaron 60 pasos de optimizador (1,2 épocas efectivas) en 228,34 segundos. No se documenta RLHF ni DPO; el pipeline es un ajuste supervisado sobre pares texto-audio. El preprocesado verifica solapamiento de transcripciones, rutas de audio, decodificación, audio finito y duración, remuestreando a 24 kHz mono.

## Capacidades
- Síntesis de voz a partir de texto en camerunés pidgin inglés (WES).
- Generación condicionada por referencia de hablante: acepta una plantilla de conversación CSM con referencia de texto y audio para mantener consistencia de hablante y estilo.
- Generación solo de texto (sin referencia), que el autor advierte que puede degradar la calidad.
- Salida de audio a 24 kHz en formato WAV, con límite de generación configurable (los ejemplos usan 125 frames de audio, hasta unos 10 segundos).
- Integración con Transformers mediante `CsmForConditionalGeneration` y `AutoProcessor` (requiere Transformers 4.57.6 o versión compatible con CSM).
- Compatible con endpoints de Hugging Face (tag endpoints_compatible).
- No se documentan capacidades de tool calling, agentes, visión ni audio de entrada más allá de la referencia de hablante.

## Casos de uso
- Locución para contenidos en camerunés pidgin: generación de audio para vídeos, podcasts o anuncios dirigidos a hablantes de WES, usando una referencia de hablante coherente para mantener la identidad vocal a lo largo de un proyecto.
- Investigación en lenguas de bajos recursos: servir como punto de partida reproducible para experimentos de TTS en lenguas africanas subrepresentadas, dado que el repositorio incluye scripts de reproducción y métricas en JSON/CSV.
- Prototipado de asistentes de voz locales: integrar el modelo en un pipeline de Transformers para probar respuestas habladas en WES en entornos controlados de investigación.
- Accesibilidad y lectura de textos: convertir documentos o avisos escritos en pidgin a audio para usuarios con dificultades de lectura, siempre con revisión humana por la falta de métricas perceptivas.
- Evaluación comparativa de técnicas de ajuste: el modelo documenta un ajuste LoRA ligero (60 pasos, 1,75% de parámetros entrenables) que puede usarse como referencia en estudios de eficiencia de adaptación de TTS.
- Generación de pares de escucha para anotación: producir muestras antes/después para revisiones humanas o para construir conjuntos de evaluación perceptual en WES.
- Base para futuros ajustes multi-hablante: al estar fusionado en FP16 y con licencia Apache 2.0, puede servir de inicialización para ampliar el piloto a más hablantes o variantes dialectales.

## Benchmarks y rendimiento
El model-index oficial no incluye resultados (`results: []`). El autor publica métricas de entrenamiento y validación, que son pérdidas teacher-forced y no métricas de calidad de voz:

| Medición | Resultado |
|---|---:|
| Pérdida de validación base | 6,102216 |
| Pérdida de validación tras ajuste | 5,130048 |
| Reducción relativa de pérdida de validación | 15,93% |
| Pérdida media de entrenamiento | 5,271788 |
| Pasos de optimizador | 60 |
| Duración del entrenamiento (Trainer) | 228,34 s |
| Épocas efectivas | 1,2 |
| Grabaciones de entrenamiento / validación | 400 / 32 |
| Grabaciones de test reservadas | 51 (no evaluadas) |

No se han publicado MOS, WER, CER, similitud de hablante, intervalos de confianza ni estudios con semillas repetidas en la información disponible.

## Requisitos de hardware
- El checkpoint se publica en FP16 con 1,63 B de parámetros, lo que supone aproximadamente 3,3 GB de pesos; la VRAM de inferencia debe sumar activaciones y caché de audio, por lo que se recomienda al menos 8 GB para FP16 y más si se procesan secuencias largas.
- GPU recomendadas: Tesla T4 (usada en el entrenamiento), RTX 4090, A100 o H100 para mayor throughput; el modelo cabe en GPUs de consumo con suficiente VRAM.
- Despliegue mediante Transformers 4.57.6 o compatible con soporte CSM; no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI en la información disponible.
- El autor no publica latencia ni throughput medidos; solo la duración del entrenamiento (228,34 s en T4) como referencia de cómputo.
- La generación de ejemplo limita a 125 frames de audio (unos 10 segundos), lo que acota los requisitos de memoria por petición.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Turaco-csm-tts-wes-1b | 1,63 B | no disponible | wes | Apache 2.0 | Hugging Face |
| Sesame CSM 1B (base) | 1 B | no disponible | multilingüe (no detallado) | no disponible en la información | Hugging Face (sesame/csm-1b) |
| unsloth/csm-1b | no disponible | no disponible | no disponible | no disponible | Hugging Face |

No se dispone de datos de benchmarks comparativos ni de otros TTS específicos para camerunés pidgin en la información proporcionada, por lo que la comparación se limita a parámetros, licencia y disponibilidad.

## Limitaciones y advertencias
- Piloto de investigación de un solo hablante; no está validado para producción ni para uso comercial sin evaluación adicional.
- No hay métricas perceptivas (MOS), WER, CER ni similitud de hablante; los ejemplos de audio se ofrecen solo para revisión humana y el autor no afirma que suenen naturales ni que pronuncien correctamente el pidgin.
- La validación se midió solo en dos puntos (antes y después), no de forma continua; las 51 grabaciones de test no se puntuaron.
- La generación solo de texto, sin referencia de hablante, puede degradar la calidad; se recomienda proporcionar referencia de texto y audio.
- Riesgo de alucinación acústica y de pronunciación incorrecta en transcripciones fuera del dominio de Common Voice.
- Cobertura limitada al camerunés pidgin (wes); no se documenta soporte de otros idiomas ni de code-switching con inglés o francés.
- Sesgos potenciales derivados de un corpus pequeño (400 grabaciones) y de un único hablante, que pueden limitar la diversidad de voces y estilos.
- Licencia Apache 2.0 permite uso comercial, pero la ausencia de evaluación de calidad y la dependencia del modelo base aconsejan revisar las condiciones de este último.
- El audio original del corpus no se redistribuye en el repositorio; los usuarios deben obtener los datos por su cuenta para reproducir el entrenamiento.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/fotiecodes/turaco-csm-tts-wes-1b
- Modelo base Sesame CSM 1B: https://huggingface.co/sesame/csm-1b
- Modelo base unsloth/csm-1b: https://huggingface.co/unsloth/csm-1b
- Dataset Common Voice Scripted Speech 27.0 — Cameroon Pidgin: https://mozilladatacollective.com/datasets/cmu61lm5800kco107ohj0e507
