# alitinart/rapsod-small

## Resumen

Rapsod Small es un modelo de reconocimiento automático del habla (ASR) especializado en albanés, desarrollado por el usuario alitinart. Se trata de un fine-tuning de openai/whisper-small sobre 252 horas de audio en albanés, con el objetivo de resolver la baja calidad del ASR genérico de Whisper en este idioma: el modelo base sin ajuste obtiene un WER del 92,7 % en Common Voice, mientras que Rapsod Small lo reduce al 19,4 %.

El modelo mantiene la arquitectura transformer encoder-decoder de Whisper Small, con 241.734.912 parámetros totales y una ventana de audio de 30 segundos por inferencia. Su relevancia radica en que cubre un idioma con escasa representación en los sistemas ASR comerciales y en que lo hace con una licencia Apache 2.0 permisiva y un tamaño que cabe en GPU de consumo.

El proyecto incluye código abierto en GitHub y una demo en Hugging Face Spaces. La mayor parte del entrenamiento proviene de grabaciones del Parlamento albanés con transcripciones oficiales, lo que imprime un sesgo hacia el habla formal.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (Whisper Small) |
| Parametros totales | 241.734.912 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 30 segundos de audio por inferencia |
| Tipos de cuantizacion | no disponible (pesos safetensors en fp32/fp16; no se documentan cuantizaciones GGUF) |
| Idiomas soportados | albanés (sq) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

Rapsod Small es un fine-tuning completo de openai/whisper-small, un transformer encoder-decoder con atención estándar diseñado para tareas de secuencia a secuencia sobre espectrogramas de audio. No introduce innovaciones arquitectónicas propias: hereda el preprocesado, el tokenizador multitarea y la ventana fija de 30 segundos de Whisper.

El entrenamiento se realizó durante 12.000 pasos con batch size 16 en una única RTX 3060. El corpus suma 252 horas de audio en albanés: 220 horas de grabaciones del Parlamento albanés con transcripciones oficiales, 18,6 horas de vídeos de YouTube con subtítulos humanos, 11,8 horas de Common Voice, Gheg Spontaneous Speech y VoxForge, y 1,8 horas de clips largos en guego cortados en pausas. No se documenta el uso de RLHF ni DPO.

## Capacidades

- Transcripción de voz a texto en albanés estándar.
- Reconocimiento de habla formal y de dominio parlamentario con alta precisión.
- Manejo de caracteres propios del albanés (ë, ç) en la salida.
- Procesamiento de clips de hasta 30 segundos por inferencia; audio más largo debe cortarse en pausas.
- Compatible con el pipeline `automatic-speech-recognition` de transformers.
- No soporta tool calling, agentes, visión ni audio más allá de la transcripción.
- Capacidad multilingüe limitada al albanés; no se documenta transferencia a otros idiomas.

## Casos de uso

- Transcripción de sesiones parlamentarias y actos oficiales: el modelo se entrenó mayoritariamente con este tipo de audio formal, por lo que es el escenario donde rinde mejor y permite generar actas automáticas con un WER cercano al 19 %.
- Subtitulado de contenido audiovisual albanés: útil para plataformas que necesitan subtítulos en albanés y no disponen de un ASR comercial fiable para ese idioma.
- Archivado y búsqueda de audio histórico: transcripción de grabaciones para indexarlas y permitir búsqueda textual sobre material sonoro en albanés.
- Herramientas de accesibilidad: generación de subtítulos en directo o diferidos para personas con discapacidad auditiva en entornos de habla albanesa formal.
- Investigación lingüística: análisis de corpus orales albaneses con transcripciones automáticas previas a la anotación manual.
- Prototipado en GPU de consumo: al pesar unos 1 GB en safetensors, puede desplegarse en una RTX 3060 o similar para pruebas y desarrollos locales sin infraestructura dedicada.

## Benchmarks y rendimiento

Resultados publicados en la model card (WER y CER, menor es mejor; la puntuación ignora mayúsculas y puntuación pero conserva ë y ç):

| Modelo | Common Voice WER | Common Voice CER | Gheg WER | Gheg CER |
|---|---|---|---|---|
| Whisper small | 92,7 | 34,4 | 98,8 | 55,3 |
| Whisper large-v3-turbo | 62,7 | 20,9 | 91,4 | 47,8 |
| Whisper large-v3 | 50,9 | 14,0 | 76,4 | 35,9 |
| Rapsod Small | 19,4 | 5,4 | 47,0 | 21,0 |

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1-2 GB en fp16 para los pesos (241,7 M de parámetros), más overhead de activaciones y del pipeline.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM; el autor entrenó en una RTX 3060.
- Cabe en GPU de consumo: sí, en RTX 3060, RTX 4060, RTX 4090 y similares.
- Opciones de despliegue: pipeline de transformers; también es compatible con endpoints de Hugging Face (tag `endpoints_compatible`). No se documenta soporte de llama.cpp, Ollama o vLLM.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto de audio | WER Common Voice (albanés) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Rapsod Small | 241,7 M | 30 s | 19,4 | Apache 2.0 | Hugging Face |
| Whisper small | 241,7 M | 30 s | 92,7 | Apache 2.0 | Hugging Face |
| Whisper large-v3-turbo | no disponible | 30 s | 62,7 | Apache 2.0 | Hugging Face |
| Whisper large-v3 | no disponible | 30 s | 50,9 | Apache 2.0 | Hugging Face |

La comparativa se limita a los modelos incluidos en la model card; no se dispone de datos de otros ASR específicos para albanés.

## Limitaciones y advertencias

- El habla en guego y el habla coloquial rinden mal: en un hablante de Prishtina, alrededor del 74 % de las palabras fueron incorrectas.
- El conjunto de test en guego solo tiene 3 hablantes, por lo que las métricas en ese dialecto tienen alta varianza.
- La mayor parte del entrenamiento es habla formal (Parlamento), lo que puede degradar el rendimiento en conversación espontánea.
- Ventana fija de 30 segundos: el audio más largo debe cortarse en pausas antes de la inferencia.
- Riesgo de alucinación en segmentos con ruido o silencio, herencia del comportamiento de Whisper.
- Solo albanés; no se debe esperar buen rendimiento en otros idiomas.
- Licencia Apache 2.0 permite uso comercial, pero no se documentan garantías ni evaluaciones fuera de los conjuntos citados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/alitinart/rapsod-small
- Demo en Hugging Face Spaces: https://huggingface.co/spaces/alitinart/rapsod-small-demo
- Código en GitHub: https://github.com/alitinart/rapsod
- Modelo base: https://huggingface.co/openai/whisper-small
