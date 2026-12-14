# myjellylabs/Swan-1.2

## Resumen

Swan 1.2 es un modelo de síntesis de voz (text-to-speech) de código abierto desarrollado por MyJellyLabs, presentado como la evolución de Swan 1.0 con mayor volumen de datos de entrenamiento. Se trata de un modelo de 2.290.004.544 parámetros (aproximadamente 2,3 mil millones) con salida de audio a 48 kHz, construido sobre la arquitectura de latentes continuos sin tokenizador de OpenBMB VoxCPM2 (MiniCPM-4-1B + LocDiT + AudioVAE V2 con superresolución de 16 kHz a 48 kHz).

El modelo está orientado a síntesis de voz expresiva y multilingüe, con especial énfasis en hindi, hinglish e inglés indio, además de otras lenguas índicas (tamil, telugu, bengalí, maratí, guyaratí, canarés, malayo, punyabí) y chino. Ofrece clonación de voz zero-shot, diseño de voz mediante descripciones en lenguaje natural y streaming en tiempo real por fragmentos. Se distribuye bajo licencia Apache 2.0, lo que permite uso comercial sin restricciones adicionales.

Su relevancia actual radica en que combina una licencia permisiva, una arquitectura de alta fidelidad (48 kHz) y cobertura de lenguas índicas poco representadas en modelos TTS abiertos, con modos de velocidad configurables (fast, balanced, studio, long_form) que permiten equilibrar latencia y calidad en despliegues de agentes de voz.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VoxCPM2: latentes continuos sin tokenizador (MiniCPM-4-1B + LocDiT + AudioVAE V2, 16 kHz a 48 kHz) |
| Parametros totales | 2.290.004.544 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (los pesos se distribuyen en safetensors; el autor menciona bfloat16 por defecto y float16 para GPUs pre-Ampere) |
| Idiomas soportados | hi, en, ta, te, bn, mr, gu, kn, ml, pa, zh, multilingual (30 idiomas base según la model card) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (model.safetensors + config.json + audiovae.pth) |

## Arquitectura y entrenamiento

Swan 1.2 emplea la arquitectura de latentes continuos sin tokenizador de VoxCPM2, que combina un modelo de lenguaje MiniCPM-4-1B con un módulo LocDiT y un AudioVAE V2 que realiza superresolución de 16 kHz a 48 kHz. Al evitar la tokenización discreta del audio, el modelo sintetiza directamente en el espacio de latentes continuos, lo que según el autor permite una salida de mayor fidelidad espectral.

El entrenamiento se escaló a aproximadamente 21.100 clips curados, todos grabados por humanos, durante 5.500 pasos (unas 4,5 épocas con lr=5e-5), usando una combinación de checkpoints Top-3 (Model Soup) y WiSE-FT con factor 0,65. Los datos provienen de siete pilares con licencias compatibles con uso comercial (CC-BY-4.0, Apache-2.0 y ODbL): 6.500 clips de hindi de estudio (SYSPIN + Rasa), 4.000 clips de hinglish (MUCS-Hinglish), 2.400 de inglés indio (svarah_indian_en), 2.400 de lenguas índicas de google/fleurs, 4.400 de inglés global (LibriTTS-R), 600 de inglés expresivo con seis emociones (CREMA-D) y 800 de chino para evitar olvido catastrófico (WenetSpeech-S). Todos los clips se recortaron de silencio con menos de 0,5 s de relleno para reducir artefactos de inicio y de fin de secuencia. La model card menciona además una auditoría objetiva anti-olvido con openai/whisper-small (CER/WER antes y después) sobre hindi, hinglish, inglés indio, inglés global, diseño de voz en chino, clonación zero-shot y español.

## Capacidades

- Síntesis de voz a 48 kHz con arquitectura de latentes continuos sin tokenizador y superresolución mediante AudioVAE V2.
- Clonación de voz zero-shot mediante `reference_wav_path` aislado y clonación por continuación.
- Diseño de voz mediante descripciones en lenguaje natural entre paréntesis al inicio del texto, en inglés, chino e hindi (por ejemplo, `(warm, natural conversational female Hindi voice)`).
- Streaming en tiempo real por fragmentos de frase mediante `generate_streaming()`, con salida unidireccional a 48 kHz.
- Modos de velocidad configurables: fast (6 pasos, cfg 1,65), balanced (8 pasos, cfg 2,0), studio (10 pasos, cfg 2,0) y long_form (10 pasos, cfg 1,6) para textos de más de 15 s.
- Presets de estilo predefinidos para atención al cliente en hindi, hinglish e inglés indio, además de un preset de voz china.
- Soporte multilingüe en hindi, inglés, tamil, telugu, bengalí, maratí, guyaratí, canarés, malayo, punyabí, chino y hasta 30 idiomas base heredados de VoxCPM2.
- Expresividad emocional en inglés entrenada con CREMA-D (seis emociones).
- Compatibilidad con vLLM-Omni para servicio multiusuario mediante el endpoint `/v1/audio/speech`.

## Casos de uso

- Atención al cliente en hindi y hinglish: el modelo incluye presets específicos (`support_female_hi`, `support_male_hi`, `empathetic_hi`) y se entrenó con 6.500 clips de hindi de estudio y 4.000 de hinglish, lo que permite generar respuestas conversacionales naturales en agentes de voz con baja latencia usando el modo fast.
- Atención al cliente en inglés indio: con 2.400 clips específicos de inglés indio y el preset `support_indian_en`, es adecuado para centralitas y asistentes telefónicos dirigidos a usuarios indios, donde los modelos TTS genéricos suelen producir acentos incorrectos.
- Agentes de voz en tiempo real: el streaming por fragmentos de frase (`generate_streaming()`) con 6 pasos de inferencia y cfg 1,65 permite empezar a reproducir audio antes de completar la síntesis, reduciendo el tiempo hasta el primer audio en asistentes conversacionales.
- Clonación de voz para locuciones personalizadas: la clonación zero-shot con un `reference_wav_path` permite generar locuciones con la voz de un hablante concreto sin reentrenamiento, útil para audiolibros, formación corporativa o doblaje de contenidos.
- Narración de contenidos largos: el modo `long_form` (10 pasos, cfg 1,6) está pensado para textos de más de 15 s, adecuado para podcasts sintéticos, resúmenes de noticias o lectura de artículos.
- Diseño de voz para personajes y asistentes: las descripciones entre paréntesis permiten definir rasgos de voz (edad, género, tono, velocidad) sin necesidad de una grabación de referencia, útil para prototipado de personajes en videojuegos o interfaces de voz.
- Servicio multiusuario en producción: la compatibilidad con vLLM-Omni (aproximadamente 0,132 RTF según el autor) y el endpoint `/v1/audio/speech` permiten desplegar el modelo como servicio HTTP para múltiples usuarios concurrentes.
- Localización de contenidos a lenguas índicas: la cobertura de tamil, telugu, bengalí, maratí, guyaratí, canarés, malayo y punyabí mediante google/fleurs permite doblar o narrar contenidos en idiomas con poca oferta TTS abierta de calidad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card menciona una auditoría anti-olvido con `openai/whisper-small` (CER/WER antes y después) en `eval_samples/asr_antiforgetting_report.json`, pero no se incluyen los valores numéricos en la información proporcionada. El único dato de rendimiento citado es aproximadamente 0,132 RTF en vLLM-Omni.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita. Con 2.290.004.544 parámetros en bfloat16, el peso del modelo ocupa aproximadamente 4,6 GB, por lo que se necesita algo más de 5 GB de VRAM para cargar los pesos, más el overhead de activaciones y del AudioVAE.
- GPU recomendadas: el autor indica que `config.json` usa bfloat16 por defecto para GPUs Ampere o superiores y para vLLM-Omni. En GPUs pre-Ampere como la Tesla T4 (`sm_75`) hay que descargar el snapshot en local y cambiar `"dtype": "float16"` en `config.json` para evitar la emulación software de BF16.
- Cabe en GPU de consumo: sí, previsiblemente en tarjetas con 8 GB o más de VRAM (por ejemplo, RTX 3060 12 GB, RTX 4070, RTX 4090), aunque el autor no publica cifras concretas de consumo.
- Opciones de despliegue: vLLM-Omni (servicio multiusuario con `/v1/audio/speech`), librería `voxcpm>=2.0.2` en PyTorch, y el script `swan_fast_serve.py` incluido con el modelo. No se menciona soporte de llama.cpp, Ollama ni TGI.
- Latencia y throughput: aproximadamente 0,132 RTF en vLLM-Omni según el autor. El modo fast (6 pasos) está orientado a la menor latencia para agentes en tiempo real; no se publican cifras de latencia absoluta en milisegundos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Frecuencia de salida | Licencia | Idiomas destacados | Disponibilidad |
|---|---|---|---|---|---|---|
| Swan 1.2 | 2.290.004.544 | no disponible | 48 kHz | Apache-2.0 | Hindi, hinglish, inglés indio, 8 lenguas índicas, chino, inglés | Hugging Face (myjellylabs/Swan-1.2) |
| VoxCPM2 (base) | no disponible | no disponible | 16 kHz a 48 kHz (AudioVAE V2) | no disponible en la informacion | 30 idiomas base | GitHub OpenBMB/VoxCPM |
| Swan 1.0 | no disponible | no disponible | 48 kHz según la model card | Apache-2.0 | Hindi, hinglish, inglés | Hugging Face (MyJellyLab) |
| Swift 1.0 / Wren 1.0 | no disponible | no disponible | no disponible | no disponible en la informacion | no disponible | Bird Series de MyJellyLab |

La comparativa se limita a los modelos mencionados en la model card; no se dispone de datos de benchmarks ni de especificaciones detalladas de las alternativas en la información proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos específicos en la información proporcionada. Al estar entrenado mayoritariamente con hindi, hinglish e inglés indio, el rendimiento en otras lenguas índicas (con solo 2.400 clips repartidos entre ocho idiomas) será previsiblemente inferior.
- Riesgo de alucinación: en TTS el riesgo se traduce en artefactos de pronunciación, inicio o fin de secuencia. El autor menciona que el recorte de silencio a menos de 0,5 s se aplicó para mitigar artefactos de inicio y de fin de secuencia, y que existe una auditoría CER/WER con whisper-small, pero no se publican los valores.
- Limitaciones de contexto o idioma: la longitud de contexto no está disponible. El modo `long_form` está pensado para textos de más de 15 s, lo que sugiere que las secuencias muy largas pueden degradar la estabilidad. El español aparece en la auditoría anti-olvido, pero no figura en la lista de idiomas soportados oficialmente.
- Restricciones de licencia: Apache-2.0 permite uso comercial, modificación y redistribución con atribución y aviso de cambios. Los datos de entrenamiento proceden de fuentes CC-BY-4.0, Apache-2.0 y ODbL, lo que el autor presenta como compatible con uso comercial, aunque no se detalla la atribución exigida por cada fuente.
- Caveats para producción: en GPUs pre-Ampere (Tesla T4, `sm_75`) es obligatorio cambiar `dtype` a `float16` en `config.json` antes de cargar el modelo. El modelo se publicó el 14 de diciembre de 2026 y tiene 0 descargas y 0 likes en el momento de la consulta, por lo que carece de validación comunitaria. La librería `voxcpm` debe ser igual o superior a 2.0.2. El repositorio ocupa 5,0 GB.
- Advertencia legal y ética: la clonación de voz zero-shot puede emplearse para suplantación de identidad o fraude; no se documentan mecanismos de marca de agua ni de detección de voz sintética en la información proporcionada.

## Enlaces

- Hugging Face: https://huggingface.co/myjellylabs/Swan-1.2
- Repositorio base VoxCPM (OpenBMB): https://github.com/OpenBMB/VoxCPM
- Librería de inferencia: `pip install -U "voxcpm>=2.0.2"` (no se proporciona URL de PyPI en la información disponible)
- No se han encontrado en la información proporcionada otros enlaces a papers, blogs, demos o repositorios adicionales.
