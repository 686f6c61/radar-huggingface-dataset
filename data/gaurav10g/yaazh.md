# Gaurav10g/Yaazh

## Resumen

Yaazh es un modelo de síntesis de voz (text-to-speech) para tamil, desarrollado por Gaurav10g como un ajuste fino de microsoft/speecht5_tts sobre el hablante masculino del conjunto de datos SPRINGLab/IndicTTS_Tamil. Resuelve la necesidad de voces en tamil dentro del ecosistema SpeechT5, que originalmente se distribuye entrenado principalmente en inglés, y lo hace con un modelo compacto de 144,4 millones de parámetros y un repositorio de 0,6 GB.

El modelo se entrenó durante 4.000 pasos sobre 3.637 clips que suman 7,5 horas de audio, con una pérdida de evaluación de 0,430. En 50 frases reservadas, la tasa de error de caracteres es del 20,4% aplicando un refuerzo de claridad de 1,2, frente al 11,6% del hablante real. El repositorio incluye el embedding de hablante del entrenamiento (speaker_embedding.npy) y las estadísticas de contraste (contrast_stats.npz) que usa ese refuerzo de claridad.

La relevancia actual es acotada pero concreta: es una de las pocas voces tamil abiertas construidas sobre SpeechT5, con código de inferencia publicado y un pipeline reproducible. El texto tamil se romaniza antes de llegar al tokenizador de SpeechT5, un detalle crítico para cualquiera que quiera replicar la inferencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | SpeechT5 (encoder-decoder transformer con prenet de hablante, base microsoft/speecht5_tts) |
| Parametros totales | 144.433.890 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo TTS; la longitud se mide en frames de audio, no en tokens de contexto) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | tamil (ta) |
| Licencia | other (pesos sujetos a licencia de Indic TTS; código MIT) |
| Formato de pesos | safetensors |
| Vocoder | microsoft/speecht5_hifigan a 16 kHz |
| Tamano del repositorio | 0,6 GB |
| Modelo base | microsoft/speecht5_tts |

## Arquitectura y entrenamiento

Yaazh hereda la arquitectura SpeechT5: un encoder-decoder transformer con un prenet de hablante que condiciona la generación sobre un embedding de voz. El ajuste fino se realizó sobre el checkpoint oficial microsoft/speecht5_tts, manteniendo el vocoder externo microsoft/speecht5_hifigan para convertir los mel-espectrogramas en audio a 16 kHz. El modelo incorpora dos artefactos propios: speaker_embedding.npy, que fija la identidad vocal del hablante masculino de IndicTTS_Tamil, y contrast_stats.npz, empleado por el refuerzo de claridad.

El entrenamiento consistió en 4.000 pasos sobre 3.637 clips (7,5 horas de audio) del hablante masculino de SPRINGLab/IndicTTS_Tamil, alcanzando una pérdida de evaluación de 0,430. No se documentan en la información disponible detalles sobre composición exacta del dataset, uso de RLHF/DPO ni innovaciones de decodificación. La innovación operativa más relevante es el normalizador que romaniza el texto tamil antes de pasarlo al tokenizador de SpeechT5, publicado junto al código de inferencia.

## Capacidades

- Síntesis de voz en tamil a partir de texto, con salida de audio a 16 kHz mediante el vocoder HiFi-GAN de SpeechT5.
- Voz masculina única, fijada por el speaker_embedding incluido en el repositorio.
- Refuerzo de claridad configurable (valor de referencia 1,2) que mejora la inteligibilidad percibida a costa de cierta fidelidad respecto al hablante real.
- Normalización de texto tamil mediante romanización previa al tokenizador.
- No soporta tool calling, function calling ni razonamiento multi-paso: es un modelo puramente TTS.
- No dispone de capacidades de visión, audio de entrada ni modo thinking.
- Multilingüismo limitado exclusivamente al tamil.

## Casos de uso

- Audiolibros y narración en tamil: el modelo permite convertir texto largo en audio con una voz masculina consistente, adecuada para contenido editorial y educativo donde no se requiere una réplica exacta de un hablante real.
- Accesibilidad para personas con discapacidad visual: integración en lectores de pantalla o aplicaciones de lectura que necesiten una voz tamil abierta y desplegable en local, sin depender de servicios en la nube.
- Asistentes de voz para atención al cliente en tamil: el modelo puede generar respuestas habladas en pipelines de IVR, aunque su tasa de error de caracteres del 20,4% exige revisión humana o texto de respaldo en producción.
- Locución para vídeo y pódcast de bajo presupuesto: al caber en 0,6 GB y ejecutarse con el vocoder HiFi-GAN, se puede generar narración en una GPU de consumo para canales de contenido en tamil.
- Prototipado de interfaces conversacionales: investigadores que necesiten una voz tamil rápida para pruebas de usabilidad o experimentos de diálogo pueden desplegar Yaazh en local con el código MIT publicado.
- Generación de material didáctico de idiomas: pronunciación de frases y vocabulario tamil para aplicaciones de aprendizaje, con la salvedad de validar la inteligibilidad de cada clip generado.
- Investigación en TTS de bajos recursos: sirve como punto de partida reproducible para ajustes finos sobre SpeechT5 en otras lenguas indias, dado que el pipeline de normalización y el vocoder están documentados.

## Benchmarks y rendimiento

| Metrica | Yaazh | Hablante real (referencia) |
|---|---|---|
| Perdida de evaluacion | 0,430 | no disponible |
| Tasa de error de caracteres (50 frases reservadas, claridad 1,2) | 20,4% | 11,6% |
| Pasos de entrenamiento | 4.000 | no aplica |
| Clips de entrenamiento | 3.637 (7,5 horas) | no aplica |

No se han publicado resultados de benchmarks estándar (MOS, MCD, WER) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: en torno a 1-2 GB en FP32 para los 144,4 millones de parámetros, más el vocoder HiFi-GAN; el repositorio completo ocupa 0,6 GB.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM es suficiente; A100, H100 o RTX 4090 no aportan ventaja significativa por el tamaño reducido del modelo.
- Cabe en GPU de consumo: sí, en GTX 1650, RTX 3050, RTX 4060 y superiores; también puede ejecutarse en CPU para lotes pequeños.
- Opciones de despliegue: transformers con el pipeline text-to-speech, o el código de inferencia del repositorio GitHub del autor; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, que están orientados a modelos de lenguaje.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Idioma | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Yaazh (Gaurav10g) | 144,4 M | tamil | no aplica (TTS) | other (Indic TTS) | Hugging Face, 20 descargas |
| microsoft/speecht5_tts | no disponible | inglés principalmente | no aplica (TTS) | MIT | Hugging Face, ampliamente usado |
| Modelos TTS de IndicTTS | no disponible | varias lenguas indias | no aplica (TTS) | CC-BY-4.0 + licencia IIT Madras | Distribución oficial del proyecto |

No se dispone de datos de benchmarks comparativos entre estos modelos en la información proporcionada.

## Limitaciones y advertencias

- Tasa de error de caracteres del 20,4%, casi el doble que el hablante real (11,6%): la inteligibilidad es limitada y requiere validación por frase en producción.
- Una sola voz masculina; no hay control de prosodia, emoción ni velocidad más allá del refuerzo de claridad.
- El texto tamil debe romanizarse antes de la tokenización; omitir este paso degrada la salida de forma significativa.
- La licencia de los pesos es "other" y remite a la licencia de Indic TTS de IIT Madras y a CC-BY-4.0 del dataset: es obligatorio leerla antes de cualquier uso comercial.
- El código es MIT, pero esa licencia no cubre los pesos ni los datos de entrenamiento.
- Riesgo de alucinación acústica: el modelo puede generar artefactos o pronunciaciones incorrectas en palabras fuera del dominio de entrenamiento, dado el volumen reducido de datos (7,5 horas).
- Solo tamil: no hay soporte multilingüe ni cambio de idioma.
- El repositorio tiene 20 descargas y 0 likes, sin validación comunitaria amplia; conviene tratar el modelo como experimental.
- Se debe citar el proyecto Indic TTS al usar el modelo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Gaurav10g/Yaazh
- Modelo base: https://huggingface.co/microsoft/speecht5_tts
- Vocoder: https://huggingface.co/microsoft/speecht5_hifigan
- Dataset de entrenamiento: https://huggingface.co/datasets/SPRINGLab/IndicTTS_Tamil
- Código de inferencia: https://github.com/gaurav10gg/yaazh
- Licencia Indic TTS (IIT Madras): https://www.iitm.ac.in/donlab/indictts/downloads/license.pdf
