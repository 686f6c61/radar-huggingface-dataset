# KeEbEe123/whisper-small-court

## Resumen
Whisper-small-court es un ajuste fino de openai/whisper-small orientado al reconocimiento automático del habla en audiencias judiciales simuladas con mezcla de hindi e inglés (hinglish o code-switching). Lo desarrolla el usuario KeEbEe123 y se publica en Hugging Face con la librería transformers y pesos safetensors. El modelo transcribe hindi en escritura devanagari, inglés en alfabeto latino y números como dígitos, lo que lo diferencia del whisper-small base en un dominio muy específico.

El ajuste se realizó sobre aproximadamente 4 horas de audio sintético generado por texto-a-voz con dos voces y 25 plantillas de frases, por lo que es un prototipo de investigación y no un modelo para uso forense o legal real. Aun así, los resultados publicados muestran una reducción drástica del WER frente a whisper-large-v3-turbo en este dominio: 5,0 % frente a 42,6 % en plantillas nuevas y 15,0 % frente a 59,7 % en lecturas humanas, aunque buena parte de la mejora se debe al formato de salida de los nombres en inglés.

Es relevante ahora porque cubre un caso de uso poco frecuente —transcripción de audiencias bilingües hindi-inglés— y porque demuestra cómo un ajuste fino pequeño (600 pasos) puede superar a un modelo mucho mayor en una tarea de dominio estrecho, siempre que se entiendan sus límites.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Whisper (encoder-decoder transformer para ASR), base openai/whisper-small |
| Parámetros totales | 241.734.912 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible; el autor recomienda clips de hasta 30 segundos |
| Tipos de cuantización | no disponible (pesos safetensors en precisión de entrenamiento; cuantización GGUF no publicada) |
| Idiomas soportados | hindi (hi), inglés (en); con code-switching hinglish |
| Licencia | no disponible |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento
El modelo parte de openai/whisper-small, un transformer encoder-decoder de 241,7 millones de parámetros diseñado para reconocimiento automático del habla con ventanas de entrada de 30 segundos. No se introduce ninguna modificación arquitectónica: el ajuste es exclusivamente de pesos sobre el checkpoint base.

El entrenamiento se realizó sobre unas 4 horas de audio sintético (text-to-speech) de audiencias judiciales simuladas que mezclan hindi e inglés, con 600 pasos, batch size 16 y learning rate 1e-5, seleccionando el mejor checkpoint según la pérdida de desarrollo. No consta en la información disponible el uso de RLHF, DPO ni datos humanos reales. La salida esperada del modelo está normalizada con hindi en devanagari, inglés en alfabeto latino y números como dígitos.

## Capacidades
- Transcripción automática de voz (ASR) en hindi, inglés y mezcla code-switching contigua.
- Normalización de escritura: hindi en devanagari, inglés en latino y cifras numéricas como dígitos.
- Reconocimiento de terminología legal propia del dominio de audiencias simuladas (nombres, fechas, secciones, importes, números de caso).
- Generación de texto transcrito en formato continuo con etiquetas de inicio y final de transcripción estándar de Whisper (etiquetas think).
- Soporte de inferencia con el pipeline `automatic-speech-recognition` de transformers y con `generate_kwargs` para fijar idioma y tarea.
- Compatibilidad con endpoints Hub (`endpoints_compatible`).
- Uso dentro de la ventana de 30 segundos nativa del modelo.
- No se documentan capacidades de tool calling, agentes, visión ni audio más allá del ASR.

## Casos de uso
- Transcripción de audiencias judiciales simuladas en hindi-inglés: grabaciones de prueba o material docente de 30 segundos o fragmentos troceados, donde el modelo evita los errores de transliteración típicos de whisper-large-v3-turbo en nombres y términos en inglés.
- Digitalización de material didáctico de facultades de derecho: conversión a texto de audiotutoriales bilingües hindi-inglés para generar apuntes o subtítulos.
- Evaluación de sistemas ASR multilingües: banco de referencia controlado (plantillas nuevas, tipos de caso nuevos) para medir code-switching en un dominio estrecho.
- Prototipado de asistentes de sala: transcripción en directo de salas simuladas para alimentar un resumen o un índice de momentos clave en una demo académica.
- Generación de datos sintéticos con TTS y transcripción posterior: validación de pipelines de texto-a-voz y de normalización de cifras y nombres en hindi.
- Investigación sobre code-switching: segmentación y etiquetado manual asistido de palabras en hindú/inglés en audio de laboratorio.
- Sistemas de subtitulado en producción interna para vídeos bilingües del ámbito legal: solo como borrador inicial, nunca con valor de documento oficial.

## Benchmarks y rendimiento
El autor publica WER (%) sobre tres conjuntos de test. Los modelos turbo indicados no están ajustados.

| Conjunto de test | Clips | Este modelo | whisper-large-v3-turbo | turbo + prompt legal |
|---|---|---|---|---|
| Sintético, plantillas de frase nuevas | 480 | 5,0 | 42,6 | 28,8 |
| Sintético, tipo de caso nuevo | 630 | 6,1 | 43,1 | 30,1 |
| Lecturas humanas (9 audiencias) | 99 | 15,0 | 59,7 | 42,3 |

Notas del autor: gran parte del error de los modelos turbo es escribir palabras en inglés con devanagari; si se aceptan esas formas, las cifras en habla humana bajan a 14,6, 36,1 y 32,3 respectivamente. En habla humana, este modelo omitió 20 de 72 detalles legales frente a 24 del turbo con prompt, una diferencia que el autor considera no estadísticamente fiable.

## Requisitos de hardware
- VRAM estimada para inferencia: aproximadamente 1-2 GB en fp32/fp16 para los 241,7 M de parámetros, más buffers de entrada de audio de 30 segundos; el repositorio ocupa 1,0 GB.
- GPU recomendadas: cualquiera con al menos 2 GB de VRAM; cabe en GPU de consumo como RTX 3060, RTX 4060 o superiores.
- Cabe en GPU de consumo: sí, en la práctica totalidad de GPUs consumer con más de 2 GB de VRAM.
- Opciones de despliegue: transformers con `pipeline("automatic-speech-recognition")`, Hugging Face Endpoints (el modelo está marcado como `endpoints_compatible`); no se publican pesos GGUF, y la integración con Ollama, vLLM o TGI no está documentada para este checkpoint.
- Latencia y throughput estimados: no disponible en la información proporcionada. El autor recomienda inferir con clips de hasta 30 segundos.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto / entrada | WER en dominio (autor) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| whisper-small-court (este) | 241,7 M | clips de hasta 30 s | 5,0 / 6,1 / 15,0 según test | no disponible | Hugging Face, 0 descargas |
| openai/whisper-small (base) | 241,7 M | clips de hasta 30 s | no disponible en la ficha | no disponible | Hugging Face |
| whisper-large-v3-turbo | no disponible | clips de hasta 30 s | 42,6 / 43,1 / 59,7 en los mismos tests | no disponible | Hugging Face |
| whisper-large-v3-turbo + prompt legal | no disponible | clips de hasta 30 s | 28,8 / 30,1 / 42,3 en los mismos tests | no disponible | Hugging Face |

La comparativa debe leerse con cautela: las cifras del modelo ajustado se obtuvieron en un dominio muy estrecho y sintético, mientras que los modelos turbo son de propósito general.

## Limitaciones y advertencias
- Entrenado sobre solo dos voces sintéticas y 25 plantillas de frase: los resultados empeoran en salas reales, otros acentos, hablantes superpuestos y conversación general.
- Palabras legales poco frecuentes se sustituyen por otras comunes ("solatium" pasa a "solution"), por lo que los errores pueden parecer fluidos y pasar desapercibidos.
- Los 22 nombres de persona de los tests aparecen también en entrenamiento, lo que sobreestima la calidad en nombres.
- No es apto para expedientes judiciales reales ni para asesoramiento legal: el propio autor lo marca como prototipo de investigación.
- Licencia no especificada en el repositorio, por lo que la reutilización comercial no está garantizada.
- Idioma limitado a hindi e inglés; no hay soporte documentado de otros idiomas ni de traducción.
- Modelo recién publicado (0 descargas, 0 likes), sin validación independiente conocida.
- Riesgo de alucinación plausible en transcripciones de audio ruidoso o fuera de dominio.

## Enlaces
- Hugging Face: https://huggingface.co/KeEbEe123/whisper-small-court
- Modelo base: https://huggingface.co/openai/whisper-small
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la información disponible.
