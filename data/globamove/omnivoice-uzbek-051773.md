# GlobaMove/OmniVoice-Uzbek-051773

## Resumen

GlobaMove/OmniVoice-Uzbek-051773 es un adaptador LoRA de síntesis de voz (text-to-speech) en uzbeko, desarrollado por GlobaMove sobre el modelo base k2-fsa/OmniVoice. Resuelve la generación de habla en uzbeko clonando la voz a partir de una grabación de referencia autorizada y su transcripción, un idioma con recursos limitados en TTS de alta calidad. El adaptador se entrenó con un corpus combinado de audiolibros y pódcasts con transcripciones automáticas de 211.424 clips (829,8 horas).

El checkpoint 51.773 usa LoRA de rango 16 con alpha 32 e incluye embeddings y cabezas de audio entrenados; requiere los pesos base de OmniVoice. Su relevancia radica en que mejora la inteligibilidad del modelo base en uzbeko, según la evaluación publicada por el autor con dos reconocedores ASR independientes. El repositorio ocupa 0,1 GB y se distribuye en formato safetensors con la etiqueta de pipeline text-to-speech.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (rango 16, alpha 32) sobre el modelo base OmniVoice (arquitectura del base no detallada en la informacion disponible) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (el ejemplo de uso emplea BF16) |
| Idiomas soportados | uzbeko (uz) |
| Licencia | no disponible en el repositorio; el modelo base k2-fsa/OmniVoice se distribuye bajo CC BY-NC, por lo que el uso de este adaptador es no comercial |
| Formato de pesos | safetensors (adaptador LoRA; requiere pesos base de OmniVoice) |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango 16 y alpha 32 montado sobre k2-fsa/OmniVoice, con embeddings y cabezas de audio entrenados de forma específica. El ejemplo de uso indica que el sistema combina el modelo OmniVoice con un tokenizador de audio externo (eustlb/higgs-audio-v2-tokenizer) y ejecuta la inferencia en BF16 con atención SDPA en GPU CUDA. La generación emplea clonación de voz a partir de una grabación de referencia y su transcripción, con parámetros como 64 pasos de muestreo, guidance scale 2.0 y velocidad 1.0.

El entrenamiento se realizó sobre un corpus combinado de audiolibros y pódcasts con transcripciones automáticas, con 211.424 clips que suman 829,8 horas de audio en uzbeko. La model card no detalla la composición exacta del dataset, el número de tokens ni si se aplicaron técnicas de alineación como RLHF o DPO. El checkpoint publicado corresponde al paso 51.773 del entrenamiento.

## Capacidades

- Síntesis de voz (text-to-speech) en uzbeko con clonación de voz a partir de una grabación de referencia autorizada y su transcripción.
- Control de parámetros de generación: número de pasos (num_step), guidance scale, velocidad y postprocesado de salida.
- Normalización de texto opcional (normalize_text) y preprocesado del prompt de referencia.
- Soporte de etiquetas de idioma en la generación (language="uz").
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso, visión ni audio de entrada más allá de la referencia de voz para clonación.

## Casos de uso

- Audiolibros en uzbeko: el adaptador se entrenó con un corpus que incluye audiolibros, por lo que es adecuado para narrar textos largos con una voz de referencia consistente y control de velocidad.
- Producción de pódcasts y locuciones: permite generar segmentos de voz con la voz de un locutor autorizado a partir de guiones, útil para contenidos informativos en uzbeko.
- Accesibilidad y lectura de contenidos: convertir artículos o documentos en audio para usuarios uzbekohablantes, con normalización previa de números, fechas e importes.
- Sistemas de atención al cliente con voz sintética: generar respuestas habladas en uzbeko en flujos automatizados, siempre que se disponga de una voz de referencia con permiso y se divulgue que el habla es sintética.
- Aprendizaje de idiomas: producir material de escucha en uzbeko con pronunciación controlada y velocidad ajustable.
- Prototipado de interfaces de voz: integrar el adaptador en pipelines de TTS para aplicaciones de voz en uzbeko, usando el modelo base OmniVoice y el tokenizador de audio indicado en la model card.

## Benchmarks y rendimiento

El autor publica una evaluación de inteligibilidad medida como tasa de errores de palabra (WER) sobre 165 prompts en uzbeko sintetizados tal cual y 60 repetidos con normalización de texto, con la misma voz de referencia y semillas emparejadas, transcritos con dos reconocedores (BuzzASR y UZINFOCOM). Puntuaciones más bajas indican mayor acuerdo con el texto pretendido.

| Modelo | Raw · BuzzASR | Raw · UZINFOCOM | Normalized · BuzzASR | Normalized · UZINFOCOM |
| --- | ---: | ---: | ---: | ---: |
| OmniVoice base | 27,85% | 16,87% | 16,25% | 13,00% |
| Podcast 025347 | 34,25% | 21,75% | 18,16% | 8,41% |
| Combined 051773 | 26,84% | 14,69% | 15,68% | 4,78% |

Estos resultados incluyen errores de los propios reconocedores y no miden preferencia humana, similitud de hablante ni naturalidad. Los dos conjuntos de entrada difieren en composición. El autor recomienda deletrear números, fechas e importes antes de la síntesis y revisar de oído detalles críticos como números de teléfono.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el ejemplo de uso requiere una GPU CUDA con soporte BF16 y carga el modelo base OmniVoice junto con el tokenizador de audio.
- GPU recomendadas: no disponibles en la información proporcionada; se indica GPU CUDA compatible con BF16.
- Cabe en GPU de consumo: no disponible; el ejemplo no especifica un modelo concreto de GPU.
- Opciones de despliegue: el ejemplo oficial usa PyTorch 2.11, Transformers 5.3 y PEFT 0.20 con el repositorio k2-fsa/OmniVoice; no se documentan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Idioma | Licencia | Rendimiento (WER normalizado, UZINFOCOM) |
|---|---|---|---|---|
| GlobaMove OmniVoice-Uzbek-051773 | LoRA sobre OmniVoice | uzbeko | no disponible (base CC BY-NC) | 4,78% |
| GlobaMove Podcast 025347 | LoRA sobre OmniVoice | uzbeko | no disponible | 8,41% |
| OmniVoice base (k2-fsa) | Modelo base | multilingüe (uz incluido) | CC BY-NC | 13,00% |

No se dispone de datos de otros modelos TTS en uzbeko en la información proporcionada.

## Limitaciones y advertencias

- La licencia del adaptador no está indicada en el repositorio; el modelo base k2-fsa/OmniVoice es CC BY-NC, por lo que este release debe usarse solo con fines no comerciales.
- Solo se sintetizan voces para las que se tenga permiso, y debe divulgarse a los oyentes que el habla es sintética.
- Los benchmarks publicados incluyen errores de los reconocedores y no evalúan preferencia humana, similitud de hablante ni naturalidad.
- Los conjuntos de evaluación crudo y normalizado difieren en composición, lo que limita la comparación directa entre columnas.
- Se recomienda deletrear números, fechas e importes antes de la síntesis y revisar de oído detalles críticos como números de teléfono.
- El adaptador requiere los pesos base de OmniVoice y el tokenizador de audio higgs-audio-v2-tokenizer; no es un modelo autónomo.
- No se documentan sesgos conocidos, riesgos de alucinación ni limitaciones de contexto más allá de las indicadas.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/GlobaMove/OmniVoice-Uzbek-051773
- Modelo base: https://huggingface.co/k2-fsa/OmniVoice
- Repositorio de código OmniVoice: https://github.com/k2-fsa/OmniVoice
- Tokenizador de audio: https://huggingface.co/eustlb/higgs-audio-v2-tokenizer
- Reconocedor BuzzASR: https://huggingface.co/BuzzASR/uzbek
- Reconocedor UZINFOCOM: https://huggingface.co/uzinfocom-edu-ai/asr-uz-fastconformer-large
- Resultados por categoría: https://huggingface.co/GlobaMove/OmniVoice-Uzbek-051773/blob/main/benchmark.json
