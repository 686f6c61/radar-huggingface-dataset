# dunghoang300699/Glow-TTS

## Resumen

Glow-TTS es un sistema de síntesis de voz (text-to-speech) en vietnamita publicado por el usuario dunghoang300699 en Hugging Face. Se compone de dos piezas: un modelo acústico Glow-TTS que convierte texto en representaciones mel-espectrales y un vocoder neuronal HiFi-GAN que transforma esas representaciones en audio. El repositorio distribuye los pesos en formato safetensors junto con el tokenizador, la configuración de síntesis y clips de referencia para cinco emociones.

El modelo resuelve el problema de generar voz natural en vietnamita a partir de texto, un idioma con relativamente pocos recursos TTS abiertos en comparación con el inglés o el chino. Glow-TTS es una arquitectura basada en flujos normalizantes (normalizing flows) con alineamiento monotónico, lo que permite síntesis paralela sin necesidad de un modelo de atención autorregresivo, y HiFi-GAN actúa como vocoder generativo de alta fidelidad.

La relevancia de esta ficha es limitada: el repositorio tiene 25 descargas, 0 likes, no declara licencia y no incluye pipeline en Hugging Face. No se dispone de información sobre parámetros, contexto, datos de entrenamiento ni benchmarks. El tamaño del repo (0,6 GB) sugiere pesos relativamente ligeros, coherentes con la escala típica de Glow-TTS más HiFi-GAN, pero no se confirma en la información proporcionada.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Glow-TTS (modelo acústico, flujos normalizantes) + HiFi-GAN (vocoder neuronal) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (no aplica a TTS) |
| Tipos de cuantizacion | no disponible (pesos en safetensors) |
| Idiomas soportados | vietnamita (vi) |
| Licencia | no disponible |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

Glow-TTS es un modelo de síntesis de voz basado en flujos normalizantes que aprende una transformación invertible entre la distribución de texto y la distribución mel-espectral. A diferencia de los sistemas autorregresivos con atención, emplea un alineamiento monotónico que permite generar todos los frames de forma paralela, lo que reduce la latencia de inferencia. El vocoder HiFi-GAN convierte el mel-espectrograma en forma de onda mediante un generador con bloques de convolución transpuesta y discriminadores multiperiodo y multiescala durante el entrenamiento.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, el uso de RLHF/DPO ni innovaciones técnicas adicionales más allá de lo que describe la model card. El repositorio incluye un directorio `emotions/` con clips de referencia para las emociones neutral, happy, sad, angry y surprise, junto con embeddings de hablante y un `transcripts.json`, lo que sugiere que el sistema admite control de emoción y posiblemente clonación o selección de hablante, aunque los detalles no se especifican.

## Capacidades

- Síntesis de voz en vietnamita a partir de texto.
- Generación de mel-espectrogramas mediante el modelo acústico Glow-TTS.
- Conversión de mel-espectrogramas a audio mediante el vocoder HiFi-GAN.
- Control de emoción mediante clips de referencia: neutral, happy, sad, angry y surprise.
- Uso de embeddings de hablante para condicionar la voz, según la estructura del directorio `emotions/`.
- Tokenización de texto vietnamita incluida en el directorio `acoustic/`.
- No se documenta soporte de tool calling, agentes, visión, audio de entrada ni modo de razonamiento.
- No se documenta capacidad multilingüe más allá del vietnamita.

## Casos de uso

- Audiolibros en vietnamita: el modelo puede convertir texto largo en voz sintética con el vocoder HiFi-GAN, adecuado para narración por su calidad de audio y su inferencia paralela.
- Asistentes de voz para atención al cliente: integración en sistemas de IVR o chatbots para responder en vietnamita con voz natural, usando las emociones de referencia para modular el tono.
- Accesibilidad para personas con discapacidad visual: lectura de contenido web o documentos en vietnamita mediante un pipeline texto-a-voz.
- Generación de contenido para vídeo y pódcast: producción de locuciones en vietnamita sin necesidad de grabación humana, con selección de emoción.
- Pruebas de concepto en investigación TTS: el repositorio sirve como referencia reproducible de Glow-TTS más HiFi-GAN para experimentos con flujos normalizantes y vocoders.
- Localización de aplicaciones: incorporación de voz vietnamita en apps de navegación, aprendizaje de idiomas o domótica.
- Generación de datasets sintéticos de voz: creación de corpus de audio en vietnamita para entrenar otros modelos, siempre que la licencia lo permita (actualmente no declarada).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial; por el tamaño del repo (0,6 GB) y la escala típica de Glow-TTS más HiFi-GAN, es plausible que quepa en GPUs de consumo con 4-8 GB, pero no se confirma.
- GPU recomendadas: no disponible; por la arquitectura, una GPU de gama media o incluso CPU podría ser suficiente para inferencia, aunque no hay datos oficiales.
- ¿Cabe en consumer GPU? Probablemente sí en modelos como RTX 3060 o superiores, sin confirmación del autor.
- Opciones de despliegue: no se documentan; al usar safetensors, requeriría un runtime compatible con Glow-TTS y HiFi-GAN (por ejemplo, PyTorch), no se menciona vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Arquitectura | Idiomas | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Glow-TTS (este repo) | Glow-TTS + HiFi-GAN | vietnamita | no disponible | Hugging Face, 25 descargas | Pesos safetensors, emociones de referencia |
| VITS | VITS (flujos + GAN) | multilingüe | variable según checkpoint | Amplia en Hugging Face | Arquitectura end-to-end similar en espíritu |
| Tacotron 2 | Seq2seq + WaveNet/HiFi-GAN | multilingüe | variable | Amplia | Autorregresivo, más lento en inferencia |
| FastSpeech 2 | Transformer no autorregresivo | multilingüe | variable | Amplia | Alternativa paralela sin flujos |

No se dispone de datos de rendimiento comparativo en la información proporcionada.

## Limitaciones y advertencias

- Licencia no declarada: no se puede garantizar el uso comercial; es imprescindible contactar con el autor antes de desplegarlo en producción.
- Solo soporta vietnamita; no hay evidencia de capacidades multilingües.
- No se documentan sesgos conocidos, pero al ser un modelo de voz puede reflejar sesgos de los hablantes y datos de entrenamiento originales.
- Riesgo de alucinación en TTS: puede generar pronunciaciones incorrectas o artefactos acústicos en texto fuera de dominio, aunque no se cuantifica.
- Sin benchmarks publicados: no hay evidencia objetiva de calidad (MOS, WER, etc.).
- Repositorio con muy poca tracción (25 descargas, 0 likes) y sin pipeline declarado en Hugging Face, lo que reduce la fiabilidad para producción.
- No se especifican requisitos de hardware ni latencia, lo que dificulta la planificación de despliegue.
- La fecha de creación indicada (2026-12-08) es futura respecto a la fecha habitual de consulta, lo que puede indicar un error en los metadatos.

## Enlaces

- Hugging Face: https://huggingface.co/dunghoang300699/Glow-TTS
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la información disponible.
