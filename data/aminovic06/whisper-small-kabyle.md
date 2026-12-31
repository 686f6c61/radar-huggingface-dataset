# Aminovic06/whisper-small-kabyle

## Resumen

Whisper-small-kabyle es un modelo de reconocimiento automático del habla (ASR) especializado en kabyle (taqbaylit), una lengua bereber de la familia afroasiática hablada principalmente en Argelia. Lo desarrolla el usuario Aminovic06 y se obtiene mediante ajuste fino de openai/whisper-small sobre el corpus Common Voice 22 en kabyle (CC0, 152.479 grabaciones, 144 horas de audio). El modelo resuelve la transcripción de voz en una lengua con escaso soporte en los sistemas ASR generalistas: Whisper original no incluye ninguna lengua bereber en su conjunto de idiomas.

El resultado declarado por el autor es un WER del 29,7 % y un CER del 10,9 % sobre 500 frases del conjunto de test de Common Voice 22, con una normalización específica del texto. La arquitectura es la de Whisper-small: un transformer de tipo encoder-decoder con 241,7 millones de parámetros totales y ventanas de audio de hasta 30 segundos. La licencia es Apache 2.0, lo que facilita su integración en productos y pipelines comerciales.

Su relevancia radica en cubrir una lengua infrarepresentada con un modelo ligero (241 M de parámetros), desplegable en GPUs de consumo, y en documentar de forma transparente tanto los resultados como las limitaciones del ajuste, incluidas las referencias imperfectas del corpus de evaluación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (Whisper-small) |
| Parametros totales | 241.734.912 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | Ventana de audio de 30 s (limitación estándar de Whisper); clips de entrenamiento de hasta 11,5 s |
| Tipos de cuantizacion | no disponible en la información proporcionada (pesos en safetensors, fp16 durante el entrenamiento) |
| Idiomas soportados | kab (kabyle / taqbaylit) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (librería transformers) |

## Arquitectura y entrenamiento

El modelo parte de openai/whisper-small, un transformer encoder-decoder con 241,7 millones de parámetros que procesa espectrogramas log-Mel de 80 canales y genera texto token a token. El ajuste fino se realizó sobre Common Voice 22 en kabyle: 152.479 grabaciones con una duración total de 144 horas, sin solapamiento de locutores ni frases con el conjunto de test. El entrenamiento consistió en 2 épocas (9.528 pasos), con 32 frases por paso, tasa de aprendizaje de 1e-5 con 500 pasos de calentamiento y precisión fp16, ejecutado sobre 2 GPU T4 en Kaggle. No se menciona el uso de RLHF ni DPO.

Como Whisper no dispone de token de idioma para ninguna lengua bereber, el modelo reutiliza el token del hausa (etiqueta hausa de Whisper), una lengua afroasiática escrita en alfabeto latino. El autor advierte que no debe seleccionarse otro idioma en la inferencia. En el seguimiento sobre 500 frases del conjunto de desarrollo, el WER pasó del 54,5 % en el paso 1.000 al 30,2 % al final; el conjunto de test se evaluó una única vez tras el entrenamiento. La normalización aplicada antes del cálculo del WER y el CER incluye minúsculas, eliminación de puntuación, guiones tratados como espacios, unificación de letras sosias (ε a ɛ, γ a ɣ) y reducción de letras dobles (tt a t).

## Capacidades

- Transcripción automática de voz en kabyle a partir de audio de hasta 30 segundos por ventana.
- Reconocimiento de habla leída y de frases cortas, el dominio cubierto por Common Voice.
- Generación de texto con puntuación y mayúsculas por defecto de Whisper (aunque la evaluación normaliza el texto).
- Funciona con el pipeline `automatic-speech-recognition` de transformers, cargando audio a 16 kHz.
- No dispone de tool calling, function calling, modo agente ni razonamiento multi-paso: es un modelo exclusivamente ASR.
- No soporta visión ni audio más allá de la ventana estándar de Whisper sin segmentación previa.
- Capacidad multilingüe: únicamente kabyle; el token de idioma hausa está fijado y no debe cambiarse.

## Casos de uso

- Transcripción de archivos de audio en kabyle para archivos culturales y lingüísticos: el pipeline de transformers permite procesar grabaciones de hasta 30 segundos con 241 M de parámetros, adecuado para digitalizar corpus orales de radios locales o asociaciones culturales.
- Subtitulado de vídeos y contenidos divulgativos en kabyle: se segmenta el audio en ventanas de 30 segundos y se transcribe cada una; el CER del 10,9 % sobre texto normalizado da una base razonable para revisión humana posterior.
- Generación de datos de entrenamiento para otros modelos de lengua kabyle: las transcripciones sirven como pseudoetiquetas para corpus no anotados, siempre que se filtre por confianza y se revise.
- Investigación en ASR de lenguas de bajos recursos: el modelo y su metodología (token hausa, normalización, evaluación con 500 frases) sirven como línea base reproducible para comparar futuros ajustes en bereber.
- Herramientas de accesibilidad para hablantes de kabyle: dictado de notas cortas o búsqueda por voz en aplicaciones locales, con despliegue en GPU de consumo gracias al tamaño reducido.
- Prototipado de asistentes de voz comunitarios: integrado en un backend que segmenta el audio y encadena la transcripción con un modelo de texto; requiere revisión humana por el WER del 29,7 %.
- Evaluación de calidad de grabaciones en proyectos de recogida de voz: detectar clips con transcripciones dudosas comparando la salida del modelo con la referencia.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados) sobre 500 frases del conjunto de test de Common Voice 22 en kabyle, con texto normalizado:

| Modelo | WER | CER | Sens compris (42/54 máx.) |
|---|---|---|---|
| Aminovic06/whisper-small-kabyle | 29,7 % | 10,9 % | 42/54 |
| BlueRaccoon/whisper-small-kab | 41,1 % | 15,1 % | 33/54 |
| facebook/mms-1b-all (adaptador kab) | 47,2 % | 13,5 % | 36/54 |

Notas del autor: la métrica « Sens compris » proviene del juicio de un kabylophone nativo sobre 54 frases elegidas entre aquellas en las que alguno de los otros dos modelos fallaba, lo que favorece al modelo evaluado, y el juicio no fue a ciegas. La comparación principal es la de las 500 frases. Los valores de WER y CER no son directamente comparables con los publicados en otros trabajos porque aplican una normalización específica (incluida la reducción de letras dobles). El seguimiento en desarrollo fue de WER 54,5 % en el paso 1.000 y 30,2 % al final del entrenamiento.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1 GB en fp16 para los 241,7 M de parámetros, más el overhead de activaciones y del pipeline de audio; el repositorio ocupa 29,0 GB en el Hub, pero la inferencia solo necesita cargar los pesos del modelo.
- GPU recomendadas: cualquiera con al menos 2-4 GB de VRAM; funciona en T4 (el propio entrenamiento usó 2 T4), A100, H100 o RTX 4090 sin aprovechar su capacidad.
- Cabe en GPU de consumo: sí, en tarjetas como GTX 1060 6 GB, RTX 2060, RTX 3060 o superiores; también puede ejecutarse en CPU con latencia mayor.
- Opciones de despliegue: pipeline de transformers (método documentado por el autor), además de servidores compatibles con el formato transformers como TGI o vLLM; no se documenta una conversión a GGUF ni soporte en Ollama o llama.cpp.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto / audio | WER (kab, 500 frases) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Aminovic06/whisper-small-kabyle | 241,7 M | 30 s por ventana | 29,7 % | Apache 2.0 | Hugging Face |
| BlueRaccoon/whisper-small-kab | ~241 M (Whisper-small) | 30 s por ventana | 41,1 % | no disponible en la información proporcionada | Hugging Face |
| facebook/mms-1b-all (adaptador kab) | ~1.000 M (modelo base mms-1b-all) | no disponible en la información proporcionada | 47,2 % | no disponible en la información proporcionada | Hugging Face |

La comparación se limita a estos dos modelos porque son los que el autor incluye con las mismas 500 frases y la misma normalización; otros modelos ASR para kabyle no se han evaluado en la información disponible.

## Limitaciones y advertencias

- Dominio limitado: entrenado y evaluado con frases cortas y leídas de Common Voice (clips de hasta 11,5 s); no se han evaluado conversaciones espontáneas, ruido de fondo ni grabaciones largas.
- Sesgo de locutores: 162 locutores en entrenamiento, de los cuales 10 concentran el 47 % de las grabaciones; algunos acentos o variedades regionales pueden reconocerse peor.
- Tasa de error elevada: aproximadamente 3 de cada 10 palabras difieren de la referencia según el WER del 29,7 %; cualquier uso serio requiere revisión humana.
- Referencias imperfectas: de 60 frases de test reescuchadas, 6 tenían una transcripción de referencia incorrecta, lo que introduce ruido en la evaluación.
- Alucinaciones en silencio: como otros modelos Whisper, puede inventar una frase cuando no hay voz en el audio.
- Token de idioma forzado: reutiliza el token del hausa; seleccionar otro idioma en la inferencia produce resultados incorrectos.
- Comparabilidad: las métricas usan una normalización propia (incluida la reducción de letras dobles) que impide compararlas directamente con cifras publicadas en otros trabajos.
- Licencia: Apache 2.0 permite uso comercial, pero la precisión actual limita su uso en producción sin supervisión.
- Modelo con 0 descargas y 0 likes en el momento de la consulta; no hay evidencia de adopción ni mantenimiento continuado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Aminovic06/whisper-small-kabyle
- Modelo base: https://huggingface.co/openai/whisper-small
- Dataset de evaluación y entrenamiento: https://huggingface.co/datasets/fsicoli/common_voice_22_0
- Modelo comparable BlueRaccoon/whisper-small-kab: https://huggingface.co/BlueRaccoon/whisper-small-kab
- Modelo comparable facebook/mms-1b-all: https://huggingface.co/facebook/mms-1b-all
