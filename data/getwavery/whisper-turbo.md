# getwavery/whisper-turbo

## Resumen

Whisper Turbo es una conversión a formato GGUF del modelo de reconocimiento automático de voz Whisper Large v3 Turbo de OpenAI, publicada por el usuario getwavery. El objetivo del repositorio es ofrecer los pesos cuantizados en 6 bits (Q6_K) listos para su uso con transcribe.cpp, un runtime de inferencia en C++ mantenido por handy-computer. Los pesos originales proceden de openai/whisper-large-v3-turbo y han sido convertidos y cuantizados por el proyecto transcribe.cpp sin reentrenamiento posterior.

El modelo resuelve la transcripción de audio a texto con un tamaño reducido (808.904.208 parámetros según los metadatos del Hub) y una huella en disco de aproximadamente 0,7 GB, lo que facilita su despliegue en entornos con recursos limitados. La licencia MIT del modelo original se mantiene, lo que permite uso comercial sin restricciones adicionales.

Su relevancia radica en la combinación de un modelo de reconocimiento de voz de gran calidad (la variante "turbo" de Whisper Large v3) con un formato de cuantización ligero y un runtime específico orientado a inferencia local.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (Whisper, según modelo base) |
| Parámetros totales | 808.904.208 |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantización | Q6_K (6 bits) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

El modelo es una conversión del checkpoint openai/whisper-large-v3-turbo, que emplea la arquitectura encoder-decoder de tipo Transformer característica de la familia Whisper para tareas de reconocimiento automático de voz. No se dispone de información sobre el proceso de entrenamiento original dentro de la documentación proporcionada: el repositorio indica únicamente que los pesos fueron convertidos a GGUF y cuantizados a 6 bits por handy-computer, sin reentrenamiento.

La cuantización Q6_K reduce el tamaño de los pesos respecto al modelo original, y la model card advierte explícitamente de que el modelo cuantizado puede transcribir de forma distinta al original. No se mencionan innovaciones técnicas adicionales (decodificación especulativa, atención lineal, etc.) en la información disponible.

## Capacidades

- Reconocimiento automático de voz (pipeline automatic-speech-recognition).
- Transcripción de audio a texto en formato GGUF para ejecución con transcribe.cpp.
- Compatible con el ecosistema de runtimes GGUF.
- Capacidades de generación de texto, razonamiento, código, visión o tool calling: no disponible, al tratarse de un modelo específico de ASR.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Idiomas soportados: no disponible.

## Casos de uso

- Transcripción local de reuniones y llamadas: al ser un modelo cuantizado de 0,7 GB, puede ejecutarse en portátiles sin GPU dedicada para transcribir grabaciones de forma offline.
- Subtitulado automático de vídeo: integración con transcribe.cpp para generar subtítulos a partir de pistas de audio en pipelines de postproducción.
- Aplicaciones de accesibilidad: dictado por voz en herramientas de escritorio donde se prioriza el tamaño reducido y el funcionamiento sin conexión.
- Procesamiento de audio en servidores con recursos limitados: la cuantización Q6_K permite servir transcripciones con footprints de memoria bajos en comparación con el modelo en precisión completa.
- Investigación en ASR: uso como punto de partida para evaluar el impacto de la cuantización Q6_K en la calidad de transcripción frente a los pesos originales.
- Integración en pipelines de análisis de contenido: conversión de archivos de audio a texto para indexación, búsqueda o moderación en entornos con restricciones de licencia permisivas (MIT).
- Prototipado de aplicaciones de voz en C++: al estar empaquetado para transcribe.cpp, sirve para construir aplicaciones nativas de transcripción sin dependencias de Python.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; el tamaño del repositorio es de 0,7 GB, lo que sugiere un uso de memoria acorde al archivo Q6_K, pero no se detallan medidas oficiales.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible explícitamente; el tamaño reducido del archivo (0,7 GB) hace plausible su ejecución en GPUs de consumo, pero no hay confirmación en la documentación.
- Opciones de despliegue: transcribe.cpp (runtime principal indicado); GGUF también puede ser consumido por otros runtimes compatibles, aunque no se mencionan.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| getwavery/whisper-turbo | 808.904.208 | no disponible | GGUF (Q6_K) | MIT | Hugging Face |
| openai/whisper-large-v3-turbo | no disponible | no disponible | safetensors (original) | MIT | Hugging Face |
| handy-computer/whisper-large-v3-turbo-gguf | no disponible | no disponible | GGUF | no disponible | Hugging Face |

No se dispone de datos de rendimiento (benchmarks) para realizar una comparación cuantitativa más detallada.

## Limitaciones y advertencias

- La model card advierte de que los pesos cuantizados a 6 bits pueden producir transcripciones distintas a las del modelo original openai/whisper-large-v3-turbo.
- No se especifican los idiomas soportados ni la composición del dataset de entrenamiento original.
- Riesgo de alucinación en transcripciones de audio con ruido o silencios: no se documenta en la información proporcionada, pero es un comportamiento conocido de la familia Whisper que el autor no ha evaluado aquí.
- Licencia MIT: permite uso comercial, pero el archivo es una copia sin modificar de la conversión de handy-computer, por lo que las garantías y responsabilidades recaen en el usuario.
- No hay benchmarks publicados que validen la calidad tras la cuantización.
- El repositorio no proporciona detalles sobre el proceso de conversión ni sobre posibles diferencias de precisión respecto a FP16/FP32.

## Enlaces

- Hugging Face: https://huggingface.co/getwavery/whisper-turbo
- Modelo base: https://huggingface.co/openai/whisper-large-v3-turbo
- Proyecto transcribe.cpp: https://github.com/handy-computer/transcribe.cpp
- Conversión origen: https://huggingface.co/handy-computer/whisper-large-v3-turbo-gguf/tree/18ada752005f5fddef499256f9a458d0b37a203a
- Licencia MIT: https://opensource.org/license/mit
