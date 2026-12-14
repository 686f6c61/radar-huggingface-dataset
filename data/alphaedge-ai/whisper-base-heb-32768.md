# alphaedge-ai/whisper-base-heb-32768

## Resumen

`alphaedge-ai/whisper-base-heb-32768` es una variante podada (trimmed) de `openai/whisper-base`, el modelo de reconocimiento automático del habla (ASR) de OpenAI, especializada en hebreo. El ajuste consiste en reducir el vocabulario del tokenizador de 51.865 a 32.768 tokens (una reducción del 36,82 %) mediante la técnica de trimming, lo que elimina los tokens poco frecuentes en hebreo y reduce el tamaño del modelo un 13,47 %, pasando de 72.593.920 a 62.816.256 parámetros.

El modelo conserva la arquitectura encoder-decoder Transformer de Whisper y la licencia Apache 2.0 del original, pero con una huella de memoria notablemente menor, lo que facilita su despliegue en entornos con recursos limitados. Es relevante para desarrolladores que necesitan transcripción de audio en hebreo con un modelo ligero, aunque su vocabulario reducido implica que el rendimiento en otros idiomas puede degradarse.

El repositorio ocupa 0,1 GB, está en formato safetensors y es compatible con la librería transformers y con la pipeline `automatic-speech-recognition`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Whisper (encoder-decoder Transformer) |
| Parametros totales | 62.816.256 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; el modelo base aparece como cuantizado en los tags) |
| Idiomas soportados | he (hebreo) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

Otros datos del Hub: tamaño del repositorio 0,1 GB, pipeline `automatic-speech-recognition`, librería `transformers`, modelo base `openai/whisper-base`, dataset de minado `lbourdois/fineweb-2-trimming`, 24 descargas y 0 likes.

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de Whisper: un encoder-decoder Transformer diseñado para reconocimiento del habla a partir de audio muestreado a 16 kHz, tal como se describe en el paper *Robust Speech Recognition via Large-Scale Weak Supervision* (Radford et al., 2022, arXiv:2212.04356). No se ha entrenado desde cero: es una versión podada del checkpoint `openai/whisper-base`, por lo que conserva los pesos del original salvo los ajustes derivados de la reducción del vocabulario.

La poda se realizó con el método de trimming documentado en el blog de Hugging Face *Introduction to Trimming*. Para seleccionar los tokens a conservar se minaron 200.000 textos del dataset `lbourdois/fineweb-2-trimming`. El vocabulario resultante tiene 32.768 tokens (frente a 51.865 del original), lo que reduce el número de parámetros un 13,47 %. No se dispone de información sobre datos de entrenamiento adicionales, RLHF, DPO ni innovaciones de decodificación especulativa en la información proporcionada.

## Capacidades

- Reconocimiento automático del habla (ASR) en hebreo, con transcripción de audio a texto.
- Soporte de la tarea `transcribe` mediante `generate_kwargs={"language": "hebrew", "task": "transcribe"}` en la pipeline de transformers.
- Compatible con la pipeline `automatic-speech-recognition` de Hugging Face.
- Entrada de audio a 16 kHz (requisito de Whisper).
- Capacidad multilingüe limitada: el vocabulario reducido está optimizado para hebreo y puede degradarse en otros idiomas.
- No se documentan capacidades de tool calling, agentes, visión, audio generativo ni modo de razonamiento.

## Casos de uso

- Transcripción de reuniones y entrevistas en hebreo: el modelo convierte audio a 16 kHz en texto con un checkpoint de 62,8 M de parámetros, adecuado para procesar grabaciones en lotes con bajo consumo de memoria.
- Subtitulado automático de vídeo en hebreo: se integra en una pipeline de ASR para generar subtítulos a partir de la pista de audio, aprovechando su tamaño reducido para ejecutarse en servidores modestos.
- Atención al cliente con voz en hebreo: transcripción de llamadas grabadas para análisis de calidad o indexación de conversaciones, con la ventaja de un modelo ligero que puede desplegarse en CPU o GPU de gama baja.
- Archivado y búsqueda de contenido hablado: transcripción masiva de archivos de audio en hebreo para construir índices de texto buscable, donde el menor tamaño del modelo reduce el coste de inferencia.
- Investigación en ASR para hebreo: punto de partida ligero para experimentos de ajuste fino o comparación de técnicas de poda de vocabulario, con la licencia Apache 2.0 permitiendo uso académico y comercial.
- Despliegue en dispositivos con recursos limitados: al ser un 13,47 % más pequeño que `whisper-base`, encaja mejor en entornos con VRAM o RAM restringidas para transcripción en tiempo casi real de audio corto.
- Preprocesado de datos para pipelines de NLP en hebreo: generación de transcripciones que alimentan modelos de texto posteriores, con la ventaja de un vocabulario específico para el idioma.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye métricas de WER, MMLU, HumanEval ni comparativas numéricas con el modelo original; solo indica que el modelo podado "debería rendir de forma similar al original" con 32.768 tokens.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 62,8 M de parámetros en safetensors (0,1 GB de repositorio), la inferencia en fp32 ronda los 250 MB de pesos, por lo que cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: cualquier GPU con al menos ~1 GB de VRAM; también es viable en CPU para audio corto.
- Cabe en GPU consumer: sí, en tarjetas como RTX 3060, RTX 4090 o incluso iGPU con memoria compartida suficiente.
- Opciones de despliegue: pipeline `automatic-speech-recognition` de transformers; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI en la información disponible.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| alphaedge-ai/whisper-base-heb-32768 | 62.816.256 | no disponible | no disponible | apache-2.0 | Hugging Face |
| openai/whisper-base | 72.593.920 | no disponible | referencia original | apache-2.0 | Hugging Face |
| openai/whisper-small | no disponible en la informacion | no disponible | no disponible | apache-2.0 | Hugging Face |

El modelo es un 13,47 % más pequeño que `openai/whisper-base` y reduce el vocabulario un 36,82 %, a cambio de especializarse en hebreo y perder cobertura en otros idiomas. No se dispone de datos de benchmarks que permitan comparar el rendimiento real frente a `whisper-base` o `whisper-small`.

## Limitaciones y advertencias

- El vocabulario reducido está optimizado para hebreo; el rendimiento en otros idiomas puede degradarse porque se eliminaron tokens poco frecuentes en el idioma seleccionado.
- No se han publicado métricas de WER ni benchmarks que confirmen el rendimiento real frente al modelo original.
- Riesgo de alucinación propio de los modelos Whisper en audio ruidoso, con música o con silencios largos; no se documenta mitigación específica.
- Sesgos conocidos: no se documentan en la información disponible.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene revisar las obligaciones de atribución del modelo base `openai/whisper-base`.
- Requiere audio muestreado a 16 kHz; no se documenta soporte para otras frecuencias de muestreo.
- El modelo tiene solo 24 descargas y 0 likes en el Hub, por lo que no hay evidencia comunitaria de uso en producción.
- No se documentan opciones de cuantización ni formatos GGUF para despliegue en llama.cpp u Ollama.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/alphaedge-ai/whisper-base-heb-32768
- Modelo base: https://huggingface.co/openai/whisper-base
- Dataset de minado: https://huggingface.co/datasets/lbourdois/fineweb-2-trimming
- Blog de introducción a trimming: https://huggingface.co/blog/lbourdois/introduction-to-trimming
- Paper de Whisper: https://arxiv.org/abs/2212.04356
