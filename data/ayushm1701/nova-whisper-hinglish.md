# AyushM1701/nova-whisper-hinglish

## Resumen

Nova Whisper Hinglish es un ajuste fino del modelo de reconocimiento de voz openai/whisper-large-v3-turbo, desarrollado por AyushM1701. Su objetivo es transcribir audio en ingles, hindi y, sobre todo, hinglish (mezcla de hindi y ingles dentro de una misma frase) escribiendo el hindi en caracteres latinos, tal y como lo teclea la gente en contextos informales. Resuelve un problema concreto: los sistemas de ASR convencionales transcriben el hindi en devanagari o fallan al alternar idiomas dentro de una misma oracion, lo que complica su uso en aplicaciones de mensajeria, subtitulado o asistentes.

El modelo parte de la arquitectura encoder-decoder de Whisper large-v3-turbo y aplica un LoRA sobre el decodificador y las ultimas cuatro capas del codificador, que posteriormente se fusiona en los pesos finales. Se distribuye en formato CTranslate2, optimizado para la libreria faster-whisper, con un tamano de repositorio de 3,2 GB. Esta pensado para integrarse en Nova, el proyecto del mismo autor, aunque cualquier programa basado en faster-whisper puede utilizarlo.

La relevancia actual radica en que el hinglish es la forma de comunicacion oral dominante en amplios sectores de la India urbana y en comunidades de la diaspora, y apenas existen modelos abiertos especializados en su transcripcion en alfabeto latino. El modelo mejora de forma muy notable el error de palabra en conjuntos code-switching respecto al modelo base, aunque su volumen de descargas (116) y de likes (1) indica que es un proyecto reciente y de nicho.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (Whisper large-v3-turbo) con LoRA fusionado en decodificador y ultimas 4 capas del encoder |
| Parametros totales | no disponible (el modelo base whisper-large-v3-turbo ronda los 809 M, dato no confirmado en la informacion proporcionada) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (Whisper procesa ventanas de audio de 30 segundos) |
| Tipos de cuantizacion | float16 en faster-whisper; CTranslate2 admite otras precisiones, no detalladas en la model card |
| Idiomas soportados | en, hi (incluye hinglish y code-switching dentro de la frase) |
| Licencia | cc-by-sa-4.0 |
| Formato de pesos | CTranslate2 (para faster-whisper) |

## Arquitectura y entrenamiento

El modelo conserva la arquitectura de Whisper large-v3-turbo: un encoder que procesa espectrogramas de audio y un decoder autorregresivo que genera tokens de transcripcion. El ajuste fino se realizo mediante LoRA sobre el decodificador y sobre las cuatro ultimas capas del encoder, y los adaptadores se fusionaron en los pesos finales, de modo que el artefacto distribuido es un modelo unico sin adaptadores separados. La conversion a CTranslate2 permite su uso directo con faster-whisper en GPU con compute_type float16.

El entrenamiento utilizo aproximadamente 123,6 horas de audio procedentes de cinco corpus: IndicTTS Hindi (2,1 h, CC BY 4.0), Kathbath de ai4bharat (4,1 h, CC BY 4.0), LibriSpeech (21,6 h, CC BY 4.0), MUCS 2021 Hindi-English (88,8 h, CC BY-SA 4.0) y Mann Ki Baat de ai4bharat (7,0 h, CC BY 4.0). Las transcripciones hindi se romanizaron por reglas, conservando las palabras pronunciadas y sin traducir, y se aplico puntuacion y mayusculas a LibriSpeech donde Whisper estandar reconocia exactamente las mismas palabras. Ademas, un 20 % adicional de los clips se genero empalmando un fragmento hindi y otro ingles para forzar cambios de idioma dentro de una misma frase (code-mix splicing). No se menciona en la informacion disponible el uso de RLHF ni de DPO.

## Capacidades

- Transcripcion de voz en ingles, hindi y hinglish, con salida del hindi en caracteres latinos.
- Manejo de code-switching intraoracional, es decir, cambios de idioma dentro de una misma frase, gracias al entrenamiento con clips empalmados.
- Deteccion de idioma entre en y hi mediante detect_language, recomendada por el autor antes de decodificar.
- Puntuacion y mayusculas en ingles, heredadas del ajuste sobre LibriSpeech.
- Integracion directa con faster-whisper y con el proyecto Nova, que descarga el modelo automaticamente.
- No se documentan capacidades de traduccion, diarizacion de hablantes ni marcas de tiempo especiales mas alla de las que ofrece faster-whisper.

## Casos de uso

- Subtitulado de conversaciones informales en hinglish: el modelo transcribe audio de reuniones o chats de voz escribiendo el hindi en alfabeto latino, lo que facilita la revision y la busqueda por texto sin conversiones posteriores.
- Asistentes de voz para la India urbana: integrado en un pipeline de reconocimiento, permite que un asistente entienda frases mezcladas como "kal meeting cancel kar do" y responda en el mismo registro.
- Transcripcion de atencion al cliente: con 30 segundos de ventana por segmento y soporte de cambios de idioma, puede procesar llamadas donde el agente habla ingles y el cliente hindi o viceversa.
- Generacion de notas de reuniones: combinado con un LLM posterior, sirve para resumir conversaciones bilingues en equipos distribuidos entre India y paises angloparlantes.
- Investigacion en code-switching: el modelo y sus datos de entrenamiento documentados permiten reproducir experimentos de ASR bilingue y comparar estrategias de romanizacion.
- Accesibilidad y transcripcion de podcasts: contenido en hinglish de creadores indios puede transcribirse en un formato legible en teclados latinos, sin necesidad de devanagari.
- Preprocesado para pipelines de datos: transcripcion masiva de audio en hinglish para alimentar corpus de entrenamiento o sistemas de analisis de sentimiento.

## Benchmarks y rendimiento

Tasa de error de palabra (WER) y tasa de error de palabra romanizada (RWER) sobre clips reservados; menor es mejor. Segun la model card:

| Conjunto de prueba | Whisper large-v3-turbo | Nova Whisper Hinglish |
|---|---|---|
| LibriSpeech | 2,7 % / 2,7 % | 2,4 % / 2,4 % |
| MUCS 2021 Hindi-English | 92,4 % / 77,9 % | 45,7 % / 45,7 % |
| Mann Ki Baat (ai4bharat) | 10,3 % / 10,3 % | 9,7 % / 9,7 % |

La mejora mas significativa se produce en MUCS 2021, donde el WER cae del 92,4 % al 45,7 %, lo que refleja la dificultad del modelo base con el code-switching y el efecto del ajuste fino. En LibriSpeech y Mann Ki Baat la mejora es marginal, de 0,3 y 0,6 puntos respectivamente.

## Requisitos de hardware

- VRAM estimada: el repositorio ocupa 3,2 GB en CTranslate2, por lo que en float16 se necesita aproximadamente esa cantidad mas el overhead de activaciones; con cuantizaciones de 8 bits el consumo puede reducirse, aunque la model card no detalla precisiones adicionales.
- GPU recomendadas: cualquier GPU con al menos 4-6 GB de VRAM para float16; tarjetas como RTX 3060, RTX 4060 o superiores son suficientes. Para procesamiento por lotes de alto rendimiento se recomiendan A100 o H100.
- Cabe en GPU de consumo: si, en la mayoria de GPU consumer modernas con 6 GB o mas de VRAM.
- Opciones de despliegue: faster-whisper con CTranslate2 (soporte nativo del formato), integracion en el proyecto Nova; no se menciona soporte para vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Idiomas | Contexto de audio | WER MUCS 2021 | Licencia |
|---|---|---|---|---|---|
| Nova Whisper Hinglish | no disponible (base turbo) | en, hi, hinglish | ventanas de 30 s | 45,7 % | CC BY-SA 4.0 |
| openai/whisper-large-v3-turbo | no disponible | multilingue | ventanas de 30 s | 92,4 % | MIT |
| openai/whisper-large-v3 | no disponible | multilingue | ventanas de 30 s | no disponible en la informacion | MIT |

La comparacion se limita al modelo base y a la variante large-v3 de OpenAI, ya que la informacion proporcionada no incluye otros ajustes especializados en hinglish. Frente al modelo base, la diferencia clave es la romanizacion del hindi y el entrenamiento explicito con code-switching; frente a whisper-large-v3, no hay datos de WER en los conjuntos evaluados.

## Limitaciones y advertencias

- El WER en MUCS 2021 sigue siendo del 45,7 %, por lo que la transcripcion de audio code-switching real dista de ser fiable para produccion sin revision humana.
- El modelo solo cubre en e hi; no se ha evaluado en otros idiomas y no debe asumirse un comportamiento multilingue general.
- La romanizacion se aplica por reglas, lo que puede generar inconsistencias en palabras con varias transliteraciones habituales.
- Riesgo de alucinacion tipico de Whisper en segmentos con silencio, ruido o musica; no se documentan mitigaciones especificas.
- Sesgos: el entrenamiento se apoya en corpus de dominio publico (noticias, lectura, discursos), por lo que puede rendir peor en acentos regionales, habla rapida o jerga no representada.
- Licencia CC BY-SA 4.0: permite uso comercial, pero obliga a atribuir los corpus y a compartir las obras derivadas bajo la misma licencia; MUCS 2021 impone share-alike. El modelo base Whisper es MIT.
- El proyecto tiene muy poca traccion (116 descargas, 1 like) y fue creado en noviembre de 2026; no hay garantias de mantenimiento ni de soporte.
- No se documentan resultados de benchmarks en otros conjuntos ni comparaciones con alternativas especializadas, lo que limita la evaluacion independiente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/AyushM1701/nova-whisper-hinglish
- Proyecto Nova: https://github.com/AyushM1701/nova
- Dataset agregado hinglish: https://huggingface.co/datasets/agarwalayushi/hinglish
- LibriSpeech: https://www.openslr.org/12
- MUCS 2021 Hindi-English: https://www.openslr.org/104
- Modelo base: https://huggingface.co/openai/whisper-large-v3-turbo
