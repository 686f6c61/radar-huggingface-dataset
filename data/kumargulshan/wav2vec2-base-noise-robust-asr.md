# kumargulshan/wav2vec2-base-noise-robust-asr

## Resumen

El modelo `kumargulshan/wav2vec2-base-noise-robust-asr` es un sistema de reconocimiento automático del habla (ASR) en inglés, desarrollado por el autor independiente kumargulshan en el marco de un proyecto del DS & AI Lab (noviembre de 2026). Se trata de un ajuste fino de `facebook/wav2vec2-base`, un transformer convolucional-recurrente de 94,4 millones de parámetros, sobre las 960 horas completas de LibriSpeech con un esquema agresivo de aumento de datos basado en ruido.

El problema que aborda es la fragilidad de los sistemas ASR clásicos ante condiciones acústicas adversas: ruido de fondo, reverberación, limitación de banda telefónica o velocidad alterada. El autor entrena en dos etapas (primero con 464 horas y luego con las 960 horas completas) mezclando el 80 % de los enunciados con ruido a relaciones señal-ruido de entre 0 y 20 dB, además de aplicar reverberación simulada y perturbación de velocidad.

Es relevante porque demuestra que un modelo de tan solo 95 millones de parámetros, con un decodificador CTC y un LM de 4-gramas, puede mantener un WER del 9,16 % en condiciones ruidosas agrupadas, incluyendo tipos de ruido nunca vistos en entrenamiento (ruido marrón y sonidos ESC-50). Su licencia Apache-2.0 y su reducido tamaño lo hacen apto para despliegues en entornos con recursos limitados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Wav2Vec2 (encoder convolucional + transformer + cabeza CTC) |
| Parametros totales | 94.396.320 (aproximadamente 94,4 M) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (ventana de audio de aproximadamente 10 s por segmento a 16 kHz, sin límite explícito documentado) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; admite cuantización estándar de PyTorch, no documentada por el autor) |
| Idiomas soportados | inglés (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (librería transformers) |
| Modelo base | facebook/wav2vec2-base |
| Vocabulario de salida | 32 símbolos (A-Z, apóstrofo, delimitador de palabra) |
| Frecuencia de muestreo | 16 kHz, mono |
| Tamaño del repositorio | 0,4 GB |
| Fecha de publicación | 2026-11-19 |

## Arquitectura y entrenamiento

La arquitectura es la de Wav2Vec2: un codificador convolucional de características (CNN) que convierte la forma de onda cruda a 16 kHz en representaciones latentes, seguido de un transformer de 12 capas con atención multi-cabeza y una cabeza lineal CTC sobre un vocabulario de 32 caracteres. El codificador CNN se mantiene congelado durante el ajuste fino, una práctica habitual para preservar las representaciones acústicas de bajo nivel.

El entrenamiento se realizó en dos etapas. La primera partió de `facebook/wav2vec2-base` y usó LibriSpeech train-clean-100 más train-clean-360 (464 horas) durante 80.000 pasos con learning rate 1e-4. La segunda etapa, que corresponde a este modelo, continuó desde ese checkpoint sobre las 960 horas completas de LibriSpeech durante 40.000 pasos (aproximadamente 6,8 épocas), con learning rate máximo de 5e-5, warm-up del 5 %, decaimiento lineal y semilla 42. La selección del checkpoint se hizo por el menor WER medio de desarrollo (dev-clean más dev-other, limpio y ruidoso), resultando el paso 38.000 con un WER de desarrollo del 9,87 %.

El aumento de datos es el elemento diferenciador: el 80 % de los enunciados se mezclaron con ruido a SNR de 0 a 20 dB (ruido blanco, rosa, MUSAN noise y MUSAN music), el 20 % restante se mantuvo limpio; además se aplicó reverberación de sala simulada (p = 0,3), perturbación de velocidad 0,9/1,1 (p = 0,3) y limitación de banda telefónica (p = 0,1). Como regularización se usó enmascaramiento estilo SpecAugment (tiempo p = 0,4 con span 10, características p = 0,1 con span 64), LayerDrop 0,1 y AdamW con bf16, clipping de gradiente 1,0 y lotes agrupados por duración de hasta 640 s de audio. Todo el entrenamiento se ejecutó en una única NVIDIA L40S.

## Capacidades

- Reconocimiento de voz en inglés a nivel de carácter con salida en mayúsculas y apóstrofos, sin puntuación ni distinción de mayúsculas/minúsculas.
- Robustez ante ruido aditivo: entrenado con ruido blanco, rosa, MUSAN y música a SNR de 0 a 20 dB.
- Robustez ante reverberación de sala simulada y limitación de banda telefónica.
- Tolerancia a perturbaciones de velocidad del habla (factores 0,9 y 1,1).
- Decodificación CTC con y sin modelo de lenguaje externo (KenLM de 4-gramas de LibriSpeech vía `pyctcdecode`, alpha 0,8, beta 2,0, beam 50).
- Procesamiento de audio mono a 16 kHz; requiere remuestreo previo si la entrada tiene otra frecuencia.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni capacidades multimodales más allá del audio de entrada y texto de salida.
- No soporta otros idiomas distintos del inglés.

## Casos de uso

- Transcripción de audiolibros y pódcasts en inglés: el modelo está entrenado sobre LibriSpeech, que es precisamente lectura de audiolibros, por lo que su dominio principal es el habla leída y clara; se usaría con decodificación KenLM para maximizar precisión en producción.
- Subtitulado automático de contenido grabado en entornos con ruido de fondo moderado: gracias al entrenamiento con ruido blanco, rosa y MUSAN, tolera grabaciones no ideales sin necesidad de preprocesado agresivo.
- Preprocesado de pipelines de datos de voz para investigación: al ser un modelo de 95 M de parámetros y 0,4 GB, puede ejecutarse en lote sobre grandes corpus para generar transcripciones preliminares o etiquetas débiles.
- Sistemas de dictado en aplicaciones de escritorio o móvil con recursos limitados: su tamaño reducido permite inferencia en CPU o GPU de gama baja, con latencia aceptable para segmentos de audio cortos.
- Análisis de llamadas telefónicas grabadas: el entrenamiento incluye limitación de banda telefónica (p = 0,1), lo que lo hace adecuado para audio de telefonía con ancho de banda reducido.
- Detección de errores a nivel de palabra en pipelines de control de calidad: el proyecto original del autor se centra en el marcado de errores a nivel de palabra, por lo que el modelo puede integrarse en flujos que comparen transcripciones y señalen discrepancias.
- Evaluación comparativa de robustez acústica: sirve como referencia base (baseline) para estudios de ASR en condiciones ruidosas, dado que el autor publica resultados bajo 17 condiciones controladas con semillas fijas.

## Benchmarks y rendimiento

Resultados declarados por el autor en la model card (no verificados de forma independiente):

| Condicion | WER greedy (%) | WER con LM 4-gramas (%) |
|---|---|---|
| LibriSpeech test-clean | 4,63 | 2,97 |
| LibriSpeech test-other | 9,95 | 7,01 |
| Todas las condiciones ruidosas agrupadas | no disponible | 9,16 |
| Ruido blanco, 0-5 dB | 23,39 | 18,47 |
| Ruido rosa, 0-5 dB | 18,18 | 13,92 |
| Ruido marron, 0-5 dB (tipo no visto) | 7,49 | 5,11 |
| Sonidos ESC-50, 0-5 dB (tipo no visto) | 15,39 | 11,75 |

La evaluación se realizó sobre LibriSpeech test-clean y test-other (5.559 enunciados) bajo 17 condiciones: limpio, ruido blanco, rosa y marrón, y sonidos ambientales ESC-50 a SNR de 0, 5, 10, 15 y 20 dB, totalizando 94.503 condiciones-enunciado y 182,7 horas de audio. El ruido marrón y ESC-50 no se usaron en entrenamiento.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,4 GB en fp32 para los pesos (94,4 M de parámetros), más memoria de activaciones; en la práctica, menos de 2 GB para segmentos de audio de hasta 10 s.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM; el autor entrenó en una NVIDIA L40S, pero para inferencia basta una GTX 1650, RTX 3060, RTX 4090, A100 o H100.
- Cabe en GPU de consumo: sí, en cualquier GPU consumer moderna con 4 GB o más de VRAM; también puede ejecutarse en CPU con latencia mayor.
- Opciones de despliegue: transformers (PyTorch) con `Wav2Vec2ForCTC` y `Wav2Vec2Processor`; decodificación con `pyctcdecode` y KenLM para el modo con LM; compatible con endpoints de Hugging Face (tag `endpoints_compatible`); no se documenta soporte específico para vLLM, llama.cpp, Ollama o TGI, que están orientados a modelos de lenguaje.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | WER test-clean (greedy) | WER test-other (greedy) | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| kumargulshan/wav2vec2-base-noise-robust-asr | 94,4 M | no disponible | 4,63 % | 9,95 % | Apache-2.0 | Hugging Face |
| facebook/wav2vec2-base-960h | 94,4 M | no disponible | no disponible en la informacion | no disponible en la informacion | Apache-2.0 | Hugging Face |
| kumargulshan/wav2vec2-base-ls960-noise-robust-seed7 | 94,4 M | no disponible | no disponible en la informacion | no disponible en la informacion | Apache-2.0 | Hugging Face |
| kumargulshan/wav2vec2-base-ls100-clean | 94,4 M | no disponible | no disponible en la informacion | no disponible en la informacion | Apache-2.0 | Hugging Face |

Los modelos de la misma familia del autor (B460, B_noisy, B2_lr1e-4, A_clean y el miembro de ensamblado con semilla 7) forman parte del mismo estudio y comparten arquitectura y licencia; las diferencias están en las horas de entrenamiento y el esquema de aumento de datos. No se dispone de resultados numéricos de esos modelos en la información proporcionada.

## Limitaciones y advertencias

- Dominio restringido: entrenado únicamente con habla leída de audiolibros en inglés (LibriSpeech); el habla conversacional, con acentos marcados o en campo lejano no ha sido evaluada.
- Ruido sintético: las condiciones de ruido se generan artificialmente; no se evaluaron grabaciones con hablantes solapados (cocktail party).
- SNR muy baja: con ruido de banda ancha a 0 dB o menos el rendimiento se degrada notablemente (WER del 23,39 % en ruido blanco a 0-5 dB sin LM).
- Sin puntuación ni mayúsculas/minúsculas: la salida es en mayúsculas y no incluye signos de puntuación, lo que limita su uso directo en subtitulado de calidad.
- Riesgo de alucinación: como todo modelo CTC, puede producir transcripciones plausibles pero incorrectas en segmentos de baja energía o ruido extremo; se recomienda validación con LM y umbrales de confianza.
- Sesgos: no documentados por el autor; al entrenar solo con LibriSpeech, hereda los sesgos demográficos y de estilo de ese corpus (hablantes de audiolibros, principalmente inglés estadounidense).
- Licencia: Apache-2.0 permite uso comercial, pero los datos de entrenamiento incluyen LibriSpeech (CC BY 4.0) y MUSAN, cuyas condiciones deben respetarse en la redistribución de derivados.
- Sin soporte multilingüe: solo inglés; no debe usarse con otros idiomas sin un ajuste fino adicional.
- Fecha de creación inusual (2026-11-19): conviene verificar la vigencia y el mantenimiento del repositorio antes de adoptarlo en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/kumargulshan/wav2vec2-base-noise-robust-asr
- Modelo base: https://huggingface.co/facebook/wav2vec2-base
- Etapa 1 (B460): https://huggingface.co/kumargulshan/wav2vec2-base-ls460-noise-aug
- Miembro de ensamblado (semilla 7): https://huggingface.co/kumargulshan/wav2vec2-base-ls960-noise-robust-seed7
- Modelo B (100 h con ruido): https://huggingface.co/kumargulshan/wav2vec2-base-ls100-noise-aug
- Modelo B2 (100 h, lr 1e-4): https://huggingface.co/kumargulshan/wav2vec2-base-ls100-noise-aug-lr1e-4
- Baseline limpio (Modelo A): https://huggingface.co/kumargulshan/wav2vec2-base-ls100-clean
- Dataset LibriSpeech: https://huggingface.co/datasets/openslr/librispeech_asr
- Repositorio de pyctcdecode: no disponible en la informacion proporcionada
- Paper o blog del estudio: no disponible en la informacion proporcionada
