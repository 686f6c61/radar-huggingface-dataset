# IAHispano/HSTTS-Base-48k_v5_31M

## Resumen

HSTTS-Base-48k_v5_31M es un modelo de texto a voz (TTS) y conversión de voz (VC) desarrollado por IAHispano. Se trata de un modelo de flow matching con arquitectura de transporte óptimo (Optimal-Transport Flow-Matching) de 30,64 millones de parámetros que opera a 48 kHz y soporta nueve idiomas (inglés, español, árabe, hindi, portugués, ruso, tamil, turco y vietnamita). Utiliza transcripciones fonéticas IPA generadas con eSpeak como entrada.

El modelo predice el cuello de botella de 256 dimensiones con desacoplamiento de hablante del codificador congelado de HSVC V5, junto con cuatro controles de prosodia a 50 Hz. Esta arquitectura compartida le permite funcionar como TTS integrado con 597 voces a 48 kHz, reutilizar directamente modelos VC de HSVC V5 sin vocoder adicional y realizar TTS zero-shot con audio de referencia de 3 a 10 segundos mediante el codificador de referencia de HSVC-Base-48k_v5_21M.

Su relevancia radica en combinar en un único checkpoint de tamaño reducido (116,95 MiB en FP32, 58,52 MiB en FP16) tres modos de síntesis de voz de alta fidelidad, con licencia MIT y un rendimiento de 21,7 a 22,1 veces en tiempo real sobre una RTX 3060 Ti.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Flow matching con transporte óptimo (Optimal-Transport Flow-Matching), predicción en espacio latente HSVC V5 |
| Parametros totales | 30,64 M |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo de TTS, entrada por texto/fonemas) |
| Tipos de cuantizacion | FP32 y FP16 (pesos publicados en ambos formatos) |
| Idiomas soportados | en, es, ar, hi, pt, ru, ta, tr, vi |
| Licencia | MIT |
| Formato de pesos | PyTorch (.pth) |

## Arquitectura y entrenamiento

El modelo emplea flow matching con transporte óptimo sobre el espacio latente nativo `spin-v2` de 260 dimensiones a 48 kHz definido por HSVC V5. HSTTS predice el cuello de botella de 256 dimensiones con desacoplamiento de hablante del codificador congelado de HSVC V5, así como cuatro controles de prosodia, a una frecuencia de 50 Hz. La entrada es texto convertido a fonemas IPA mediante eSpeak.

El checkpoint publicado corresponde a 120.000 pasos de entrenamiento. No se dispone de información detallada sobre el número total de tokens de audio utilizados, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO. La innovación principal es la reutilización nativa del espacio latente de HSVC V5: al predecir directamente el cuello de botella del codificador VC, el mismo checkpoint sirve como TTS integrado, como reutilizador de voces VC afinadas por el usuario y como TTS zero-shot sin necesidad de vocoder separado.

## Capacidades

- Generación de voz a 48 kHz con 597 voces integradas mediante el comando `hsvc tts`.
- Conversión de voz reutilizando directamente modelos HSVC V5 afinados por el usuario, sin vocoder adicional.
- TTS zero-shot one-shot a partir de 3 a 10 segundos de audio de referencia usando `HSVC-Base-48k_v5_21M_ref_encoder.pth`.
- Soporte multilingüe en nueve idiomas: inglés, español, árabe, hindi, portugués, ruso, tamil, turco y vietnamita.
- Control de prosodia mediante cuatro controles predichos a 50 Hz.
- Entrada fonética IPA generada con eSpeak, lo que facilita la pronunciación controlada.
- Inferencia por ODE con número de pasos configurable (16 pasos en los benchmarks publicados).
- No dispone de capacidades de visión, tool calling ni razonamiento multi-paso (es un modelo de audio).

## Casos de uso

- Atención al cliente automatizada: el modelo puede sintetizar respuestas en nueve idiomas a 48 kHz con voces integradas, adecuado para sistemas de respuesta de voz interactiva (IVR) que requieran calidad de audio alta y baja latencia (más de 20 veces en tiempo real en una RTX 3060 Ti).
- Clonación de voz zero-shot para accesibilidad: con 3 a 10 segundos de referencia se puede generar voz personalizada para usuarios con discapacidad del habla, usando el codificador de referencia de HSVC V5.
- Doblaje y localización de contenido: al soportar nueve idiomas y reutilizar voces VC afinadas, permite doblar vídeos manteniendo la identidad vocal del hablante original en distintos idiomas.
- Audiolibros y narración: la síntesis a 48 kHz con control de prosodia a 50 Hz permite generar narraciones de calidad comercial con entonación ajustable.
- Integración en pipelines de conversión de voz: al compartir el espacio latente con HSVC V5, un mismo despliegue puede servir tanto para TTS como para VC, reduciendo la huella de infraestructura.
- Prototipado de asistentes de voz multilingües: el tamaño reducido (58,52 MiB en FP16) permite desplegar el modelo en entornos con recursos limitados para pruebas de concepto y desarrollo.
- Generación de datos sintéticos de audio: útil para aumentar datasets de habla en los nueve idiomas soportados con 597 voces distintas.

## Benchmarks y rendimiento

Resultados publicados en la model card (RTX 3060 Ti, 16 pasos ODE, 48 kHz):

| Modo | Idioma | WER | CER | WavLM-SV | WeSpeaker | Velocidad |
|---|---|---|---|---|---|---|
| Reutilización VC nativa V5 (p225) | EN | 10,08 % | 4,36 % | 0,899 | 0,716 | 21,7× RT |
| Reutilización VC nativa V5 (p225) | ES | no disponible | 6,40 % | 0,794 | 0,601 | 21,9× RT |
| Zero-shot one-shot (p225, ref. 10 s) | EN | 7,75 % | 2,79 % | 0,799 | no disponible | 17,8× RT |
| Zero-shot one-shot (p225, ref. 10 s) | ES | 19,32 % | 5,21 % | 0,770 | no disponible | 18,5× RT |
| Voces V5 integradas (hifi_6097) | EN | 10,08 % | 3,83 % | no disponible | no disponible | 22,0× RT |
| Voces V5 integradas (es_ar_m_02484) | ES | no disponible | 5,69 % | no disponible | no disponible | 22,1× RT |

No se han publicado resultados de benchmarks comparativos con otros modelos TTS en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB; los pesos en FP32 ocupan 116,95 MiB y en FP16 58,52 MiB, más el codificador de referencia (5,06 MiB) si se usa zero-shot.
- GPU recomendadas: los benchmarks se publicaron en una RTX 3060 Ti; cualquier GPU consumer con más de 2 GB de VRAM es suficiente.
- Cabe en cualquier GPU consumer actual (RTX 3060, RTX 4060, RTX 4090, etc.) e incluso en hardware integrado con soporte PyTorch.
- Opciones de despliegue: paquete `hsvc` instalable desde el repositorio de GitHub de IAHispano (`pip install "git+https://github.com/IAHispano/HSVC.git#egg=hsvc[tts]"`). No se indica soporte para vLLM, llama.cpp, Ollama ni TGI (son herramientas para LLM, no aplicables directamente).
- Latencia y throughput: 21,7 a 22,1 veces en tiempo real con 16 pasos ODE en RTX 3060 Ti para los modos nativo e integrado; 17,8 a 18,5 veces en tiempo real en modo zero-shot.

## Comparativa con modelos similares

No se dispone de datos de benchmarks comparativos con otros modelos TTS en la información proporcionada. Como referencia estructural, el modelo se sitúa en la categoría de TTS ligeros de alta fidelidad (30,64 M de parámetros, 48 kHz, flow matching), pero no hay cifras publicadas que permitan compararlo con alternativas como XTTS, Bark, Piper o Kokoro.

| Modelo | Parametros | Contexto/entrada | Licencia | Disponibilidad |
|---|---|---|---|---|
| HSTTS-Base-48k_v5_31M | 30,64 M | Texto IPA (eSpeak) | MIT | Hugging Face (IAHispano) |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- La entrada debe convertirse a fonemas IPA mediante eSpeak; no se indica procesamiento directo de texto ortográfico sin preprocesado.
- En modo zero-shot, el WER en español sube al 19,32 % frente al 6,40 % del modo nativo, lo que indica una degradación notable de la precisión en ese idioma con clonación de voz.
- No se han publicado datos sobre sesgos de hablante, acento o género en las 597 voces integradas.
- Riesgo de alucinación fonética o prosódica no cuantificado fuera de los benchmarks publicados; los CER de 3,83 % a 6,40 % implican errores residuales en producción.
- No hay información sobre el dataset de entrenamiento, por lo que no se puede evaluar la cobertura de dominios ni la calidad en condiciones acústicas adversas.
- La licencia MIT permite uso comercial sin restricciones conocidas, pero conviene verificar las licencias de los componentes de terceros (eSpeak, HSVC V5) antes de desplegar en producción.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no existe validación comunitaria independiente.
- No se especifica el soporte de streaming ni de síntesis incremental; la inferencia se describe por ODE con pasos completos.

## Enlaces

- Hugging Face: https://huggingface.co/IAHispano/HSTTS-Base-48k_v5_31M
- Modelo VC asociado: https://huggingface.co/IAHispano/HSVC-Base-48k_v5_21M
- Repositorio GitHub: https://github.com/IAHispano/HSVC
