# Emergent-Knowledge/reed-preview

## Resumen

Reed Preview es un modelo experimental de síntesis de voz (text-to-speech) en inglés desarrollado por Emergent-Knowledge. Se trata de un sistema de 83,8 millones de parámetros que genera audio mono a 24 kHz a partir de texto, diseñado para explorar cuánto fraseo propio de un lector de audiolibros puede aprender un modelo pequeño cuando planifica una frase completa antes de hablar. La arquitectura combina un codificador de texto Transformer, un modelo acústico convolucional con flow matching condicional y el decodificador Vocos congelado para producir la forma de onda.

El modelo se distribuye como preview experimental con pesos promediados de la iteración 161.057, entrenados sobre 118,8 horas de audio en inglés procedente de LJ Speech y de tres lectores de audiolibros de Hi-Fi TTS y HiFiTTS-2. Su relevancia radica en que demuestra que un modelo de menos de 100 millones de parámetros puede alcanzar tasas de error de palabra inferiores al 1 % con Whisper medium.en en frases retenidas, lo que lo hace viable para despliegue en hardware modesto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Codificador de texto Transformer (8 capas, ancho 512) + modelo acústico convolucional (20 bloques) con flow matching condicional (6 bloques) + decodificador Vocos |
| Parametros totales | 83.822.122 (70.290.472 en Reed + 13.531.650 en Vocos congelado) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | Hasta 512 símbolos de entrada y aproximadamente 22 segundos de audio por lectura |
| Tipos de cuantizacion | No disponible (el repo publica pesos en FP32) |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 (el decodificador Vocos se usa bajo licencia MIT) |
| Formato de pesos | SafeTensors (un único archivo FP32, `model.safetensors`) |

## Arquitectura y entrenamiento

Reed predice el timing de cada sonido del habla en el contexto de su palabra y su frase. Estima tono, sonoridad y energía al principio, en medio y al final de cada sonido, e interpola entre esos puntos, lo que permite que la voz suba y baje dentro de una misma vocal. El codificador de texto tiene ocho capas Transformer con ancho oculto de 512 y trabaja con fonemas ARPAbet acentuados y fronteras de palabra. El modelo acústico consta de veinte bloques convolucionales que predicen un espectrograma log-mel de 100 bandas, y un flow condicional de seis bloques añade detalle fino en cuatro pasos Euler (seis cuando el perfil Ease ajusta una frase). La forma de onda final la genera Vocos a 24 kHz con un hop de 256 muestras.

El entrenamiento partió de LJ Speech y continuó con tres lectores de audiolibros de Hi-Fi TTS y HiFiTTS-2. Tras filtrar, alinear y remuestrear a 24 kHz las grabaciones, se reservaron libros completos para validación. El conjunto ampliado contiene 107.203 clips distintos que suman 118,8 horas, incluidas 37,5 horas del lector asociado a Reed A. La última etapa se ejecutó en dos horas sobre una única NVIDIA RTX PRO 6000 Blackwell, reanudando en el paso 42.000 y realizando 119.057 actualizaciones adicionales. No se menciona uso de RLHF ni DPO en la información disponible.

## Capacidades

- Síntesis de voz en inglés a 24 kHz en formato mono, orientada a lectura de frases y pasajes tipo audiolibro.
- Planificación de prosodia a nivel de frase: el modelo predice timing, tono, sonoridad y energía por sonido antes de generar el audio.
- Dos perfiles de entrega: Open (lectura por defecto) y Ease, que suaviza la entrega cuando Reed predice notas inusualmente agudas.
- Control de velocidad mediante el parámetro de velocidad solicitada (los ejemplos usan 0,97×).
- Fonemización basada en CMUdict para la pronunciación; puede rechazar nombres que no reconoce.
- Ejecución offline con selección automática de dispositivo (CUDA, Apple Metal o CPU).
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso: es un modelo puramente text-to-speech.
- Capacidad multilingüe limitada al inglés.

## Casos de uso

- Narración de audiolibros y contenido largo: dividiendo el texto en frases de hasta 512 símbolos (unos 22 segundos de audio), Reed puede leer pasajes completos manteniendo un fraseo planificado a nivel de oración, adecuado para podcasts o libros hablados.
- Generación de avisos y locuciones para sistemas de megafonía o interfaces de voz: el modelo produce audio 24 kHz en un solo paso de inferencia ligero, lo que permite sintetizar mensajes cortos en tiempo real en hardware de consumo.
- Prototipado de asistentes de voz en inglés: su tamaño de 83,8 M de parámetros permite integrarlo en entornos de desarrollo con GPU modestas o incluso CPU para pruebas de experiencia de usuario.
- Accesibilidad y lectura de contenido para personas con discapacidad visual: el modelo puede convertir artículos, correos o documentación en audio offline sin depender de servicios en la nube.
- Doblaje y previsualización de guiones: el perfil Ease permite ajustar la entrega en frases con notas altas, útil para generar borradores de locución antes de una grabación humana.
- Investigación en síntesis de voz: al publicar pesos, arquitectura y métricas de WER con dos reconocedores, sirve como base reproducible para estudiar prosodia y flow matching en modelos pequeños.
- Generación de datasets sintéticos de voz para entrenamiento de reconocedores: las tasas de error de palabra medidas (0,78–0,89 % con Whisper medium.en) indican que el audio generado es suficientemente inteligible para aumentar corpus de ASR.

## Benchmarks y rendimiento

Evaluación sobre 80 frases en inglés retenidas del entrenamiento, con transcripción mediante dos reconocedores de voz y normalización de texto aplicada a transcripciones y originales. Cada lectura cubrió 896 palabras tras la normalización.

| Word error rate (↓) | Open | Ease |
|---|---:|---:|
| Whisper medium.en | 0,89 % | 0,78 % |
| Wav2Vec2 Base 960h | 3,24 % | 3,24 % |

Whisper contabilizó ocho errores de palabra con Open y siete con Ease; Wav2Vec2 contabilizó 29 en ambos casos. El autor advierte que Wav2Vec2 se usó también para filtrar las grabaciones de entrenamiento, por lo que la segunda comprobación tiene cierto solapamiento con el proceso de selección de datos.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo completo ocupa unos 0,3 GB en FP32 (83,8 M de parámetros), por lo que cabe holgadamente en cualquier GPU con 2 GB o más de VRAM.
- GPU recomendadas: el autor menciona ejecución en Apple silicon (Metal) y en NVIDIA RTX PRO 6000 Blackwell para entrenamiento; para inferencia cualquier GPU CUDA moderna es suficiente.
- Cabe en GPU de consumo: sí, en tarjetas como RTX 3060, RTX 4060, RTX 4090 o incluso en Apple silicon con Metal.
- Opciones de despliegue: el repositorio incluye un módulo Python (`python -m reed_preview`) que selecciona CUDA, MPS o CPU automáticamente; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (no aplican a un modelo TTS).
- Latencia y throughput: no disponibles. El autor indica que el sonido puede variar ligeramente según el dispositivo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / duracion | Licencia | Disponibilidad |
|---|---|---|---|---|
| Reed Preview | 83,8 M | 512 simbolos, ~22 s de audio | Apache 2.0 | Hugging Face |
| Vocos (decodificador) | 13,5 M | No aplica (decodificador mel a audio) | MIT | Hugging Face |
| No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone en la información proporcionada de modelos TTS comparables de tamaño similar con datos que permitan una comparación cuantitativa directa.

## Limitaciones y advertencias

- Modelo experimental en fase preview: los pesos corresponden a un promedio de la iteración 161.057 y no se garantiza estabilidad en producción.
- Solo inglés: no soporta otros idiomas ni cambio de voz.
- Pronunciación restringida a CMUdict: nombres propios o términos fuera del diccionario pueden ser rechazados o pronunciados de forma incorrecta.
- Límite de 512 símbolos de entrada y unos 22 segundos de audio por lectura; los textos largos deben dividirse en fronteras de frase.
- Los números y abreviaturas deben escribirse desarrollados; no hay normalización de texto integrada.
- En diálogos puede sonar mecánico: el autor advierte que un reconocedor puede acertar todas las palabras y aun así percibirse pausas incómodas.
- El perfil Ease solo actúa cuando Reed predice notas inusualmente agudas; en frases por debajo del umbral de tono la lectura es idéntica a Open.
- Riesgo de alucinación no aplica en el sentido de texto, pero sí puede haber artefactos acústicos o pronunciaciones erróneas no detectadas por WER.
- Restricciones de licencia: el modelo es Apache 2.0, pero el decodificador Vocos se distribuye bajo MIT y los datasets Hi-Fi TTS bajo CC BY 4.0; el autor no reclama el aval de los lectores originales.
- El sonido puede variar ligeramente según el dispositivo de ejecución (CUDA, Metal o CPU).

## Enlaces

- Hugging Face: https://huggingface.co/Emergent-Knowledge/reed-preview
- Vocos (decodificador): https://huggingface.co/charactr/vocos-mel-24khz
- Paper de Vocos: https://arxiv.org/abs/2306.00814
- LJ Speech Dataset: https://keithito.com/LJ-Speech-Dataset/
- Hi-Fi TTS: https://www.openslr.org/109/
- HiFiTTS-2: https://huggingface.co/datasets/nvidia/hifitts-2
- CMUdict: https://www.speech.cs.cmu.edu/cgi-bin/cmudict
- LibriVox: https://librivox.org/
- Licencia CC BY 4.0: https://creativecommons.org/licenses/by/4.0/
