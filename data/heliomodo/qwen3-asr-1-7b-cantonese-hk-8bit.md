# Heliomodo/Qwen3-ASR-1.7B-Cantonese-HK-8bit

## Resumen

Qwen3-ASR-1.7B-Cantonese-HK-8bit es una conversión cuantizada a 8 bits en formato MLX del modelo de reconocimiento automático del habla koelony/Qwen3-ASR-1.7B-Cantonese-HK, un ajuste fino de Qwen3-ASR-1.7B (desarrollado por Qwen/Alibaba) especializado en cantonés de Hong Kong y en alternancia de lenguas entre cantonés e inglés. La conversión y publicación corre a cargo de Heliomodo, y está pensada para ejecutarse en Apple Silicon mediante la librería mlx-audio.

El modelo resuelve la transcripción de voz con soporte para cantonés (yue), chino (zh) e inglés (en), cubriendo el caso habitual de hablantes bilingües de Hong Kong que combinan frases en cantonés e inglés dentro de la misma enunciación. La cuantización a 8 bits en MLX reduce el tamaño del repositorio a unos 2,5 GB, lo que permite ejecutar inferencia de ASR en portátiles y equipos Mac con memoria unificada.

Es relevante ahora porque MLX es el stack nativo de Apple para inference en Apple Silicon, y las conversiones cuantizadas de modelos de reconocimiento de voz siguen siendo escasas en comparación con el ecosistema GGUF. Sin embargo, conviene señalar que el repositorio se publicó el 24 de diciembre de 2026, no cuenta con descargas ni "likes", y la model card indica que requiere un decodificador de voz MLX compatible y, para medición de tiempos en edición de voz, un modelo Qwen3 ForcedAligner separado.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo de reconocimiento automático del habla basado en Qwen3-ASR (familia Qwen3, pesos Qwen3-ASR); detalles concretos de la arquitectura no disponibles en la información proporcionada |
| Parametros totales | 1.7B (según el nombre del modelo; etiquetado como base polaco Qwen3-ASR-1.7B, sin verificar en la model card) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 8-bit (MLX) |
| Idiomas soportados | cantonés (yue), chino (zh), inglés (en) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (repo MX; MLX 8-bit) |

## Arquitectura y entrenamiento

La información disponible indica que se trata de una conversión cuantizada a 8 bits en MLX de koelony/Qwen3-ASR-1.7B-Cantonese-HK, que a su vez es un ajuste fino de Qwen3-ASR-1.7B sobre cantonés de Hong Kong y alternancia de lenguas cantonés-inglés. No se publican detalles sobre número de tokens de entrenamiento, composición del dataset, técnicas de alineación (RLHF, DPO) ni innovaciones arquitectónicas específicas en la model card disponible.

La model card también indica que la conversión utiliza un nuevo model card, incluye una copia de la licencia aplicable y lista hashes de ficheros en SHA256SUMS. Los ficheros originales del modelo base no se han modificado. Se indica que los tiempos de edición de voz se obtienen con un modelo Qwen3 ForcedAligner separado, no con este checkpoint.

## Capacidades

- Reconocimiento automático del habla en cantonés de Hong Kong (yue), chino mandarín (zh) e inglés (en).
- Manejo de alternancia de códigos (code-switching) entre cantonés e inglés, un caso frecuente en Hong Kong.
- Ejecución en Apple Silicon mediante la librería mlx-audio.
- Cuantización a 8 bits que reduce el tamaño del checkpoint y facilita su ejecución en memoria unificada.
- Grabación de hashes SHA256SUMS para verificación e integridad de los ficheros.
- Soporte para medición de tiempos en edición de voz cuando se combina con Qwen3 ForcedAligner (modelo separado, no incluido).

## Casos de uso

- Transcripción de reuniones y entrevistas en empresas de Hong Kong: el modelo puede procesar audio donde aparecen frases en cantonés mezcladas con términos en inglés, algo habitual en contextos corporativos, y entregar transcripciones monolíticas o mixtas.
- Subtitulado automático para medios en cantonés y alternancia de códigos: útil en productoras y plataformas que publican contenido en Hong Kong y necesitan subtítulos con precisión en cantonés coloquial.
- Asistentes de voz para servicios públicos y atención al cliente: transcripción de consultas ciudadanas o llamadas con clientes anglófonos y hablantes de cantonés en un mismo flujo.
- Investigación en ASR y análisis de habla: punto de partida cuantizado para experimentos en MLX sobre modelos de reconocimiento de voz en entornos macOS sin GPU NVIDIA.
- Evaluación de rendimiento en Apple Silicon: usar el checkpoint para medir latencia y throughput en distintos chips Apple con cuantización 8-bit antes de escalar a un servicio de transcripción.
- Prototipos de edición de audio con alineación temporal: combinando con Qwen3 ForcedAligner, es posible construir herramientas de recorte y edición de clips basadas en transcripciones.
- Transcripción de podcasts y contenido educativo bilingüe: grabaciones largas con mezcla de inglés y cantonés procesadas por lotes en portátiles Mac.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM/memoria unificada estimada: no disponible en la model card; el repositorio ocupa 2,5 GB, por lo que el peso del checkpoint ronda esa cifra (no se infiere más información a partir de este dato).
- GPU recomendadas: Apple Silicon con soporte MLX (la model card realza la ejecución en Apple Silicon; no se especifican chips concretos). No se recomiendan GPU NVIDIA/AMD para esta conversión porque los pesos son MLX.
- Equipo consumer: orientado a Mac con memoria unificada; la cuantización 8-bit facilita su uso en portátiles Apple. No hay datos concretos de qué chips están verificados.
- Opciones de despliegue: mlx-audio (biblioteca declarada); para medición de tiempos, Qwen3 ForcedAligner separado. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput aproximados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parameters | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Heliomodo/Qwen3-ASR-1.7B-Cantonese-HK-8bit | 1.7B (según nombre) | no disponible | yue, zh, en | Apache-2.0 | Hugging Face, 0 descargas/0 likes a fecha de publicación |
| koelony/Qwen3-ASR-1.7B-Cantonese-HK | 1.7B (según nombre) | no disponible | yue, zh, en | Apache-2.0 (heredada) | Hugging Face, modelo base del checkpoint |
| AFewWordsFromLeo/Qwen3-ASR-1.7B-Cantonese-HK-MLX-8bit | 1.7B (según nombre) | no disponible | yue, zh, en | Apache-2.0 | Hugging Face, snapshot origen de la conversión |
| Qwen/Qwen3-ASR-1.7B | 1.7B (según nombre) | no disponible | no disponible en la model card | no disponible en la model card | Hugging Face, modelo original de Qwen |

## Limitaciones y advertencias

- Solo es ejecutable con decodificadores de voz compatibles con MLX; no es utilizable directamente con runtimes GGUF, vLLM, llama.cpp u Ollama.
- Requiere un modelo Qwen3 ForcedAligner separado para medición de tiempos; el checkpoint no incluye esa funcionalidad.
- El modelo es una conversión cuantizada a 8 bits, por lo que puede haber pérdida de precisión frente al checkpoint original en float (el grado de pérdida no está documentado).
- Idiomas restringidos a cantonés, chino e inglés; no se indica cobertura de otros idiomas.
- Estado del repositorio: 0 descargas y 0 likes en el momento de la publicación, lo que indica que no hay evidencia pública de pruebas de la comunidad.
- Licencia Apache-2.0: permite uso comercial e investigación si se cumplen las condiciones de atribución y redistribución del aviso de licencia y, en su caso, del SHA256SUMS.
- La model card indica que los ficheros originales del modelo base no se han modificado; cualquier cambio funcional respecto a koelony/Qwen3-ASR-1.7B-Cantonese-HK debe atribuirse a la cuantización MLX.
- Sesgos específicos no documentados en la información disponible; se esperan sesgos propios de los datos de entrenamiento del modelo base (cantonés de Hong Kong y alternancia de códigos).

## Enlaces

- Hugging Face: https://huggingface.co/Heliomodo/Qwen3-ASR-1.7B-Cantonese-HK-8bit
- Modelo base (ajuste fino cantonés de Hong Kong): https://huggingface.co/koelony/Qwen3-ASR-1.7B-Cantonese-HK
- Modelo original Qwen3-ASR-1.7B: https://huggingface.co/Qwen/Qwen3-ASR-1.7B
- Snapshot origen MLX 8-bit: https://huggingface.co/AFewWordsFromLeo/Qwen3-ASR-1.7B-Cantonese-HK-MLX-8bit/tree/27dac925bec3362e13344b7cdbd90850835eb018
- Librería mlx-audio: no disponible en la información proporcionada
- Qwen3 ForcedAligner: no disponible en la información proporcionada
