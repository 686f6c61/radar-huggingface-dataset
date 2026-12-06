# mradermacher/koasr-1.7b-GGUF

## Resumen

koasr-1.7b-GGUF es la versión cuantizada en formato GGUF del modelo minpeter/koasr-1.7b, un sistema de reconocimiento automático del habla (ASR) especializado en coreano con soporte para code-switching coreano-inglés. El modelo original lo desarrolla minpeter y esta versión GGUF la publica mradermacher, un conocido creador de cuantizaciones que distribuye pesos optimizados para inferencia local. Con 1.720.574.976 parámetros (aproximadamente 1,7 mil millones), está construido sobre la arquitectura qwen3-asr y se distribuye con licencia Apache 2.0, lo que lo hace apto para uso comercial.

El modelo aborda un problema concreto: la transcripción de voz en coreano en escenarios reales donde los hablantes alternan entre coreano e inglés (code-switching), algo frecuente en entornos tecnológicos, académicos y de negocios en Corea del Sur. Frente a los sistemas ASR genéricos, koasr incorpora un conjunto de datos específico (minpeter/koasr-wildbench) orientado a dictado por voz y habla espontánea, lo que lo posiciona como una opción ligera y desplegable en hardware de consumo.

Su relevancia actual radica en tres factores: el tamaño reducido (1,7B) que permite ejecución en GPU de consumo, la disponibilidad de múltiples cuantizaciones GGUF (desde Q2_K de 0,9 GB hasta f16 de 3,5 GB) y una licencia permisiva. Es una alternativa práctica para integrar transcripción bilingüe coreano-inglés en aplicaciones locales o en pipelines de producción sin depender de servicios en la nube.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | qwen3-asr (transformer orientado a reconocimiento de voz) |
| Parámetros totales | 1.720.574.976 (≈1,7B) |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16, mmproj-Q8_0, mmproj-f16 |
| Idiomas soportados | coreano (ko), inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (cuantizaciones); modelo base en safetensors |
| Tamaño del repositorio | 17,0 GB |
| Pipeline | automatic-speech-recognition |
| Modelo base | minpeter/koasr-1.7b |
| Dataset asociado | minpeter/koasr-wildbench |

## Arquitectura y entrenamiento

El modelo se basa en la arquitectura qwen3-asr, una familia de transformers adaptada a tareas de reconocimiento automático del habla. Con 1,7 mil millones de parámetros, se sitúa en el rango de modelos ASR ligeros que priorizan la eficiencia de inferencia sobre la capacidad bruta. La model card del repositorio cuantizado no detalla el número de tokens de entrenamiento ni la composición exacta del dataset, aunque sí referencia minpeter/koasr-wildbench como corpus asociado, orientado a habla espontánea ("wild") y dictado por voz.

La innovación principal del modelo es su enfoque en code-switching coreano-inglés, un fenómeno lingüístico en el que los hablantes mezclan ambos idiomas dentro de una misma frase. Los sistemas ASR convencionales suelen degradarse en estos escenarios; koasr se entrena específicamente para manejarlos. No se dispone de información sobre si se aplicaron técnicas de RLHF, DPO u otras etapas de alineación, ni sobre innovaciones como decodificación especulativa o atención lineal. La versión GGUF incluye además ficheros mmproj (multi-modal supplement), lo que sugiere que el modelo base incorpora un componente multimodal, presumiblemente para entrada de audio.

## Capacidades

- Reconocimiento automático del habla (ASR) en coreano e inglés.
- Manejo de code-switching coreano-inglés dentro de una misma emisión.
- Dictado por voz (voice dictation) orientado a transcripción de habla espontánea.
- Procesamiento de audio mediante el componente multimodal (mmproj).
- Soporte de los formatos GGUF para inferencia local con llama.cpp y derivados.
- Etiquetado como "commercial-safe" por el autor, compatible con uso comercial bajo Apache 2.0.
- Capacidad conversacional (tag "conversational") y compatibilidad con endpoints.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso ni generación de código, al tratarse de un modelo ASR.

## Casos de uso

- Transcripción de reuniones bilingües: en equipos tecnológicos coreanos donde se alterna coreano e inglés, el modelo transcribe el audio gestionando el code-switching sin forzar la separación por idioma, algo que los ASR monolingües no resuelven bien.
- Dictado por voz en aplicaciones de productividad: integrado en herramientas de escritura, permite a usuarios coreanos dictar texto que mezcla términos técnicos en inglés con frases en coreano, aprovechando su entrenamiento específico en voice-dictation.
- Subtitulado automático de contenido audiovisual: para plataformas que distribuyen vídeo en coreano con terminología inglesa, el modelo genera transcripciones base que luego se traducen o revisan, reduciendo el trabajo manual.
- Atención al cliente por voz: en centros de soporte donde los agentes alternan idiomas, el modelo transcribe las llamadas para análisis de calidad y generación de resúmenes, con despliegue local que evita enviar audio sensible a la nube.
- Investigación lingüística sobre code-switching: permite a investigadores transcribir corpus de habla espontánea coreano-inglesa para estudiar patrones de mezcla de idiomas, gracias al dataset wildbench sobre el que se entrenó.
- Asistentes de voz embebidos: por su tamaño de 1,7B y cuantizaciones desde 0,9 GB, puede ejecutarse en dispositivos con recursos limitados para transcripción en tiempo real en aplicaciones de accesibilidad o notas de voz.
- Pipeline de documentación clínica o legal: en entornos profesionales coreanos donde se dictan informes con terminología inglesa, el modelo transcribe localmente preservando la confidencialidad de los datos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: entre 1,0 GB (Q3_K_S) y 2,0 GB (Q8_0) para los pesos, más overhead del contexto y del componente mmproj (0,5-0,7 GB adicionales).
- La cuantización f16 requiere unos 3,5 GB solo para los pesos.
- GPU recomendadas: cualquier GPU con 4-6 GB de VRAM es suficiente; RTX 3060, RTX 4060, RTX 4090, A100 y H100 funcionan sin problema, aunque para un modelo de 1,7B las GPU de consumo son más que suficientes.
- Cabe holgadamente en GPU de consumo: GTX 1650, RTX 3050, RTX 4060 y superiores.
- Opciones de despliegue: llama.cpp y sus derivados (Ollama, LM Studio, llama-cpp-python), así como servidores compatibles con endpoints. Para el modelo base en safetensors, transformers con el pipeline automatic-speech-recognition.
- Latencia y throughput estimados: no disponibles en la información proporcionada; para un modelo de 1,7B en cuantización Q4 se espera inferencia en tiempo real o superior en GPU de consumo, pero no hay cifras oficiales.

## Comparativa con modelos similares

| Modelo | Parámetros | Idiomas | Contexto | Licencia | Formato | Enfoque |
|---|---|---|---|---|---|---|
| koasr-1.7b (este) | 1,7B | ko, en | no disponible | Apache 2.0 | GGUF, safetensors | ASR coreano con code-switching |
| Whisper large-v3 | ≈1,55B | multilingüe (99) | 30 s audio | MIT | safetensors, GGUF (comunidad) | ASR multilingüe generalista |
| Whisper small | ≈244M | multilingüe | 30 s audio | MIT | safetensors, GGUF | ASR ligero multilingüe |
| Qwen2-Audio | ≈7B | multilingüe | no disponible | Apache 2.0 | safetensors | Audio-LLM multimodal |

La comparativa con Whisper es la más directa por tamaño y tarea: Whisper large-v3 ofrece cobertura multilingüe amplia, mientras que koasr se especializa en coreano con code-switching, un nicho donde los modelos generalistas suelen fallar. No se dispone de datos de benchmarks comparativos oficiales, por lo que la elección debe basarse en el dominio de uso y no en métricas publicadas.

## Limitaciones y advertencias

- El modelo está especializado exclusivamente en coreano e inglés; no es adecuado para otros idiomas.
- No se han publicado benchmarks, por lo que su calidad real frente a alternativas como Whisper no está cuantificada.
- Riesgo de alucinación y errores de transcripción en audio con ruido, acentos marcados o terminología muy específica; como todo ASR, puede generar texto plausible pero incorrecto.
- La model card del repositorio cuantizado es escasa y no documenta sesgos conocidos, composición del dataset ni limitaciones del modelo base.
- Aunque la licencia Apache 2.0 permite uso comercial, conviene verificar la licencia y condiciones del modelo base minpeter/koasr-1.7b antes de desplegarlo en producción.
- Las cuantizaciones de baja precisión (Q2_K, Q3_K_M) pueden degradar la calidad de transcripción; se recomienda Q4_K_M o superior para producción.
- El componente mmproj es necesario para el procesamiento de audio; sin él, la inferencia ASR no funcionará correctamente.
- No se dispone de información sobre la longitud máxima de audio procesable ni sobre el contexto efectivo del modelo.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/koasr-1.7b-GGUF
- Modelo base: https://huggingface.co/minpeter/koasr-1.7b
- Dataset asociado: https://huggingface.co/datasets/minpeter/koasr-wildbench
- Página de descargas del cuantizador: https://hf.tst.eu/model#koasr-1.7b-GGUF
- Solicitudes de cuantización de mradermacher: https://huggingface.co/mradermacher/model_requests
- Guía de uso de GGUF (referencia TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Análisis de tipos de cuantización (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
