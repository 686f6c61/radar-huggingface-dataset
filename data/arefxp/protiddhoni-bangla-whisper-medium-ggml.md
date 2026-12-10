# Arefxp/protiddhoni-bangla-whisper-medium-ggml

## Resumen

Protiddhoni Bangla Whisper medium GGML es una conversión al formato ggml del modelo de reconocimiento automático de voz (ASR) `bengaliAI/tugstugi_bengaliai-asr_whisper-medium`, un ajuste fino sobre OpenAI Whisper medium especializado en bengalí. Lo publica el desarrollador Arefxp como artefacto listo para usar con whisper.cpp, la implementación en C/C++ de Whisper que permite inferencia offline en CPU. El modelo conserva la arquitectura y los pesos del original; la única intervención es la conversión de formato y la cuantización a 8 bits (`q8_0`), sin reentrenamiento ni datos nuevos.

El interés práctico del artefacto es doble. Por un lado, reduce el tamaño de 3,06 GB a 0,82 GB manteniendo, según el autor, el mismo rendimiento sobre su conjunto de prueba en bengalí (4,0 % de tasa de error de palabra y 0,9 % de tasa de error de carácter). Por otro, al estar en ggml se puede ejecutar en procesadores convencionales bajo Windows, macOS Intel, Linux y Android, sin GPU ni conexión a internet, lo que habilita dictado y transcripción en dispositivos modestos.

El modelo está pensado para alimentar প্রতিধ্বনি, una aplicación gratuita de dictado en bengalí del propio autor. Su licencia Apache 2.0 y su naturaleza offline lo hacen apto para integraciones en producción donde la privacidad del audio o la falta de conectividad sean requisitos. La información publicada sobre el modelo es breve: no incluye detalles del dataset de ajuste fino, del proceso de entrenamiento ni resultados de benchmarks más allá de las métricas declaradas por el autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (Whisper medium), convertido a ggml |
| Parametros totales | no disponible (Whisper medium ronda los 769 M, dato no confirmado en la informacion) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (Whisper medium admite ventanas de audio de 30 s por segmento; dato no confirmado en la informacion) |
| Tipos de cuantizacion | q8_0 (8 bits), formato ggml |
| Idiomas soportados | bengalí (bn) |
| Licencia | Apache 2.0 |
| Formato de pesos | ggml (`.bin`), compatible con whisper.cpp |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de OpenAI Whisper medium, un transformer encoder-decoder con atención completa diseñado para transcripción y traducción de voz. El modelo original fue ajustado fino por BengaliAI sobre `tugstugi_bengaliai-asr_whisper-medium`, un fine-tune específico para bengalí derivado del checkpoint de OpenAI. No se dispone de información sobre el volumen de datos de audio, la composición del corpus ni si se aplicaron técnicas de aumento de datos o regularización durante ese ajuste.

La contribución de Arefxp se limita a la conversión con el conversor de whisper.cpp y a la cuantización a 8 bits. No hay entrenamiento adicional ni incorporación de datos nuevos. El vocabulario bengalí del modelo original se conserva embebido dentro del archivo ggml, de modo que la tokenización de salida es la del fine-tune de BengaliAI. El autor declara que, sobre su conjunto de prueba en bengalí, la versión cuantizada iguala al modelo original, sin degradación medible en las métricas reportadas.

## Capacidades

- Reconocimiento automático de voz en bengalí (transcripción de audio a texto).
- Ejecución offline en CPU, sin GPU ni conexión a red.
- Compatibilidad con whisper.cpp en Windows, macOS Intel, Linux y Android.
- Procesamiento de audio de entrada en WAV mono a 16 kHz.
- Vocabulario bengalí propio integrado en el archivo de pesos.
- Uso como motor de dictado en aplicaciones de escritorio y móviles.
- No se documentan capacidades de traducción, diarización, tool calling ni razonamiento multi-paso; el artefacto es exclusivamente ASR.

## Casos de uso

- Dictado offline en escritorio: la aplicación প্রতিধ্বনি usa el modelo para convertir voz en texto en tiempo real sobre CPU, sin enviar audio a servidores externos, lo que protege la privacidad del usuario.
- Transcripción de reuniones y entrevistas en bengalí: con audio previamente convertido a WAV mono 16 kHz, el modelo permite generar actas o notas en equipos sin GPU.
- Subtitulado de vídeo en bengalí: integrado en un pipeline que extrae la pista de audio, la remuestrea y llama a `whisper-cli`, se pueden generar subtítulos para contenido local.
- Aplicaciones Android de accesibilidad: al ejecutarse en procesadores móviles vía whisper.cpp, sirve para dictado y lectura de voz en dispositivos de gama media.
- Digitalización de archivos orales: transcripción por lotes de grabaciones históricas o periodísticas en bengalí en servidores sin acelerador gráfico.
- Asistentes de voz embebidos: el tamaño de 0,82 GB y la inferencia en CPU permiten desplegarlo en equipos de borde o sistemas empotrados con recursos limitados.
- Herramientas de investigación lingüística: generación de transcripciones para corpus de habla bengalí con una tasa de error de palabra declarada del 4,0 %.

## Benchmarks y rendimiento

El autor reporta las siguientes métricas sobre su propio conjunto de prueba en bengalí, comparando la versión cuantizada con el modelo original:

| Metrica | Valor declarado |
|---|---|
| Tasa de error de palabra (WER) | 4,0 % |
| Tasa de error de carácter (CER) | 0,9 % |
| Tamano del archivo | 0,82 GB (frente a 3,06 GB del original) |

No se han publicado resultados de benchmarks estandarizados (por ejemplo, Common Voice, FLEURS o WSJ) en la información disponible, ni comparaciones numéricas con otros modelos ASR en bengalí.

## Requisitos de hardware

- VRAM: no requiere GPU; la inferencia se ejecuta en CPU con memoria RAM del orden de 1-2 GB para el modelo q8_0.
- GPU recomendadas: no aplica; whisper.cpp puede usar aceleración opcional en algunas plataformas, pero el artefacto está orientado a CPU.
- Compatibilidad con GPU de consumo: no es un requisito; el modelo cabe en cualquier equipo con CPU moderna y suficiente RAM.
- Opciones de despliegue: whisper.cpp (CLI `whisper-cli` y bindings), con posibilidad de integración en aplicaciones de escritorio y Android.
- Latencia y throughput: no disponibles en la información proporcionada; dependerán del hardware y de la duración del audio.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / audio | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| Protiddhoni Bangla Whisper medium GGML | no disponible | ventanas de 30 s (Whisper) | bn | Apache 2.0 | ggml q8_0 |
| bengaliAI/tugstugi_bengaliai-asr_whisper-medium | no disponible | ventanas de 30 s (Whisper) | bn | Apache 2.0 | safetensors / PyTorch |
| OpenAI Whisper medium | ~769 M (dato no confirmado en la informacion) | ventanas de 30 s | multilingüe | MIT | PyTorch, ggml |

La comparativa se limita a estos tres modelos porque la información disponible no incluye otros sistemas ASR en bengalí con datos verificables. La diferencia principal frente al modelo base de BengaliAI es el formato y el tamaño; frente a Whisper medium original, el ajuste fino y el vocabulario específico para bengalí.

## Limitaciones y advertencias

- Solo soporta bengalí; no se ha validado para otros idiomas.
- Requiere audio de entrada en WAV mono a 16 kHz; otras frecuencias o formatos deben convertirse previamente.
- No se documentan sesgos específicos, pero al ser un ajuste fino sobre Whisper hereda los sesgos del corpus original de OpenAI y del corpus de BengaliAI, no descritos en la información disponible.
- Riesgo de alucinación en pasajes de audio con ruido, silencios largos o habla solapada, comportamiento habitual en modelos Whisper.
- Las métricas de WER y CER proceden del conjunto de prueba del propio autor; no hay validación independiente publicada.
- La licencia Apache 2.0 permite uso comercial, pero se debe conservar el aviso de licencia y atribuir a BengaliAI, OpenAI y whisper.cpp.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay evidencia comunitaria de uso en producción.
- No se dispone de información sobre el proceso de entrenamiento del fine-tune base, lo que dificulta evaluar su robustez fuera del dominio de prueba del autor.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Arefxp/protiddhoni-bangla-whisper-medium-ggml
- Modelo base (BengaliAI): https://huggingface.co/bengaliAI/tugstugi_bengaliai-asr_whisper-medium
- whisper.cpp: https://github.com/ggml-org/whisper.cpp
- OpenAI Whisper: https://github.com/openai/whisper
