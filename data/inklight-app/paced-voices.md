# inklight-app/paced-voices

## Resumen

`inklight-app/paced-voices` es una colección de estados de voz (voice states) para el modelo de síntesis de voz Kyutai Pocket TTS, publicada por inklight-app y pensada para la app iOS Inklight, que lee libros en voz alta en el dispositivo. No es un modelo de lenguaje ni un TTS completo: cada archivo es la caché key-value del modelo de lenguaje de Pocket TTS tras escuchar un clip de referencia de un hablante, es decir, un embedding de voz en el formato nativo de Kyutai (caché por capa más su offset).

Su relevancia radica en que permite obtener voces que leen a un ritmo más lento de forma natural, sin post-procesar el audio: el clip de referencia se estira en el tiempo antes de codificarlo y el modelo imita el tempo, añadiendo pausas propias de un lector pausado. El repositorio ocupa 1,0 GB y contiene 72 archivos con cuatro ritmos para dieciocho voces, más ocho estados a ritmo natural y 24 archivos adicionales publicados el 29 de octubre de 2026 con ritmos expresados como fracción del ritmo natural de cada narrador.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | No disponible (estados de voz para el modelo Pocket TTS de Kyutai, que almacenan la caché key-value por capa del modelo de lenguaje) |
| Parámetros totales | No disponible |
| Parámetros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | No disponible (los estados se distribuyen en safetensors; no se documentan cuantizaciones) |
| Idiomas soportados | Inglés (`en`) |
| Licencia | CC BY 4.0 |
| Formato de pesos | safetensors (caché key-value por capa y su offset, compatible con los voice embeddings de Pocket TTS) |

## Arquitectura y entrenamiento

Los archivos no son pesos de una red neuronal entrenada desde cero, sino estados de voz derivados del modelo base `kyutai/pocket-tts` (variante `english_2026-04`). Cada estado se obtiene tomando el clip de referencia del hablante (el mismo que Kyutai usó para sus voces predefinidas, o la frase 23 limpia de `kyutai/tts-voices` para los ocho hablantes VCTK no incluidos por Kyutai), estirándolo en el tiempo con ffmpeg o con PSOLA de Praat y codificándolo con la versión de clonación de voz del modelo.

Para cada voz se barrió el factor de estiramiento, se midió el ritmo resultante y se conservó el candidato más cercano a cada ritmo objetivo (0,9, 0,85, 0,8 y 0,75 respecto al ritmo propio de la voz, con desviación de unos 0,02 sobre tres frases y tres o seis semillas, midiendo la tasa de articulación sin pausas). En la publicación del 29 de octubre de 2026 los ritmos se expresan como fracción del ritmo natural (0,9, 0,8, 0,7 y 0,6 solo para `charles`), medidos en palabras por minuto de tiempo sonoro sobre un pasaje de 256 palabras y cuatro semillas, con desviación inferior al 3 % (y inferior al 1,5 % en todos salvo dos). Solo se conservaron los ritmos en los que la similitud de hablante ECAPA frente al estado natural es de al menos 0,85 y la transcripción de comprobación sigue siendo limpia.

## Capacidades

- Síntesis de voz en inglés mediante Pocket TTS cargando el estado de voz correspondiente.
- Control de ritmo de lectura sin estirar el audio de salida: el modelo imita el tempo del clip de referencia.
- Dieciocho voces: diez con identificadores de voz de Kyutai (`anna`, `azelma`, `charles`, `eponine`, `fantine`, `george`, `michael`, `paul`, `vera` y `alba`) y ocho hablantes VCTK identificados por su código (`p227`, `p238`, `p263`, `p270`, `p272`, `p294`, `p304`, `p351`).
- Cuatro ritmos por voz en la carpeta `english_2026-04/` (72 archivos de 7 a 12,5 MB) y estados a ritmo natural para los ocho hablantes VCTK (6 a 8 MB cada uno).
- Archivos de metadatos `stops.json` con el estiramiento del clip, el ritmo medido y su dispersión, y la tasa de error de palabra de la transcripción de comprobación cuando se realizó.
- No se documentan capacidades de tool calling, agentes, visión, audio de entrada ni razonamiento multimodal: es un componente de voz, no un modelo generativo de texto.

## Casos de uso

- Lectura de libros en voz alta en el dispositivo: es el caso para el que se creó el repositorio; la app Inklight carga el estado de voz y Pocket TTS sintetiza la narración en el iPhone sin depender de la nube.
- Audiolibros con ritmo pausado: los estados con ritmo 0,75–0,9 permiten una narración más lenta sin procesar el audio después, lo que evita artefactos de time-stretching en la salida.
- Accesibilidad para personas con dificultades de comprensión lectora: un ritmo reducido y pausas naturales del lector facilitan el seguimiento del texto.
- Contenido educativo o infantil: los estados con ritmo fraccional (0,7 y 0,8) ofrecen una locución más lenta y clara para materiales didácticos.
- Selección de narrador por voz: los dieciocho estados permiten elegir timbre (voces Kyutai y hablantes VCTK) y ritmo de forma independiente en una misma aplicación.
- Evaluación de clonación de voz en local: los estados y `stops.json` sirven para medir cómo responde Pocket TTS a cambios de tempo en un hablante concreto antes de integrarlo en un producto.
- Pruebas de calidad de TTS: la tasa de error de palabra de las transcripciones de comprobación permite comparar inteligibilidad entre ritmos y voces.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card solo aporta métricas internas de control de ritmo: desviación de unos 0,02 respecto al ritmo nominal en la primera tanda, desviación inferior al 3 % (y al 1,5 % en todos salvo dos) en la tanda del 29 de octubre de 2026, y similitud de hablante ECAPA de al menos 0,85 frente al estado natural como criterio de aceptación.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. Los estados de voz ocupan entre 6 y 12,5 MB cada uno; el consumo real depende del modelo Pocket TTS base, que no se detalla en la información proporcionada.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible; el caso de uso declarado es ejecución en un iPhone (app Inklight), lo que sugiere despliegue en dispositivo, pero no se especifican requisitos de GPU de escritorio.
- Opciones de despliegue: el repositorio usa la librería `pocket-tts` y los estados se leen igual que los voice embeddings de Kyutai; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Tipo | Tamaño del repo | Idiomas | Licencia | Notas |
|---|---|---|---|---|---|
| `inklight-app/paced-voices` | Estados de voz para Pocket TTS | 1,0 GB (72 + 8 + 24 archivos) | Inglés | CC BY 4.0 | Voces con ritmo controlado y ocho hablantes VCTK adicionales |
| `kyutai/pocket-tts` | Modelo TTS base | No disponible | No disponible | CC BY 4.0 | Modelo que computa los estados; publica sus propios voice embeddings |
| `kyutai/tts-voices` | Corpus de clips de referencia | No disponible | Inglés (VCTK y otros) | CC BY 4.0 | Grabaciones originales de las que derivan estos estados |

No se dispone de datos de parámetros, contexto ni rendimiento de los modelos comparables en la información proporcionada, por lo que la comparación se limita a tipo, licencia y origen de los datos.

## Limitaciones y advertencias

- Solo inglés: todos los estados están pensados para el modelo `english_2026-04` de Pocket TTS.
- Son estados de voz, no un modelo autónomo: requieren el modelo base `kyutai/pocket-tts` y la librería `pocket-tts` para funcionar.
- Los ritmos más lentos se descartaron cuando la similitud de hablante ECAPA bajaba de 0,85 o la transcripción de comprobación empeoraba, de modo que no existe cobertura de ritmos extremos para todas las voces.
- La adherencia al ritmo depende del hablante: la model card indica que cada voz sigue el estiramiento en distinta medida, por lo que el ritmo real puede desviarse del nominal (hasta un 3 % en la tanda de octubre de 2026).
- Licencia CC BY 4.0: permite uso comercial con atribución; hay que citar a los hablantes del corpus VCTK (Yamagishi, Veaux y MacDonald, Universidad de Edimburgo), a Alba MacKenna y a Kyutai, e indicar los cambios realizados (ralentización sin cambio de tono y reducción a estado de voz).
- Los hablantes, CSTR y Kyutai no respaldan estos archivos ni la app; se suministran sin garantía.
- Riesgo de alucinación o de síntesis defectuosa: no se documenta; al ser un componente de voz, el riesgo se traslada al modelo base Pocket TTS.
- Sesgos conocidos: no disponible.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/inklight-app/paced-voices
- Modelo base Pocket TTS: https://huggingface.co/kyutai/pocket-tts
- Repositorio de código de Pocket TTS: https://github.com/kyutai-labs/pocket-tts
- Corpus de voces de Kyutai: https://huggingface.co/kyutai/tts-voices
- Grabaciones VCTK en tts-voices: https://huggingface.co/kyutai/tts-voices/tree/main/vctk
- Grabación de Alba MacKenna: https://huggingface.co/kyutai/tts-voices/tree/main/alba-mackenna
- CSTR VCTK Corpus 0.92: https://doi.org/10.7488/ds/2645
- Licencia CC BY 4.0: https://creativecommons.org/licenses/by/4.0/
