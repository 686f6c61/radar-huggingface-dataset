# alphaedge-ai/whisper-base-haw-32768

## Resumen

whisper-base-haw-32768 es una version podada (trimmed) de openai/whisper-base, un modelo de reconocimiento automatico del habla (ASR) basado en la arquitectura encoder-decoder de tipo transformer de Whisper. Lo publica alphaedge-ai y esta especializado en hawaiano (haw), reduciendo el vocabulario del tokenizador de 51.865 a 32.768 tokens y el numero de parametros de 72.593.920 a 62.816.256 (un 13,47% menos). El objetivo es mantener un rendimiento similar al modelo original en hawaiano con una huella de memoria notablemente menor.

La tecnica de trimming elimina los tokens del vocabulario poco o nada utilizados en el idioma objetivo, lo que reduce el tamano del modelo y acelera la inferencia. El precio a pagar es una perdida de capacidad multilingue: los tokens eliminados ya no estan disponibles, por lo que el modelo no deberia emplearse para otros idiomas distintos del hawaiano. El modelo se distribuye en formato safetensors, con licencia Apache 2.0 y compatible con la libreria transformers y el pipeline de automatic-speech-recognition.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (Whisper) |
| Parametros totales | 62.816.256 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (ventana de audio de 30 s propia de Whisper) |
| Tipos de cuantizacion | No disponible (pesos en safetensors; cuantizacion posterior a cargo del usuario) |
| Idiomas soportados | Hawaiano (haw) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de Whisper: un encoder que procesa espectrogramas mel de audio de 16 kHz y un decoder autoregresivo que genera tokens de transcripcion. Whisper-base cuenta con 6 capas en encoder y 6 en decoder, con dimensiones de modelo de 512. El entrenamiento original de Whisper (Radford et al., 2022) se baso en supervision debil a gran escala sobre cientos de miles de horas de audio multilingue.

Esta version no se ha reentrenado desde cero: es un proceso de trimming del vocabulario aplicado sobre openai/whisper-base. Para decidir que tokens conservar se minaron 71.087 textos del dataset lbourdois/fineweb-2-trimming, correspondientes al hawaiano. El vocabulario resultante tiene 32.768 tokens (frente a los 51.865 originales), lo que reduce el numero de parametros en 9.777.664 y el tamano del repositorio a 0,1 GB. No se dispone de informacion sobre fine-tuning adicional, RLHF ni datos de entrenamiento especificos para hawaiano mas alla del proceso de minado del vocabulario.

## Capacidades

- Reconocimiento automatico del habla (transcripcion) en hawaiano.
- Generacion de transcripciones a partir de audio de 16 kHz en ventana de 30 segundos (caracteristica propia de Whisper).
- Soporte de tareas de transcripcion y traduccion segun la configuracion de `generate_kwargs` (la model card muestra `task: transcribe`).
- Integracion con el pipeline `automatic-speech-recognition` de transformers.
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso (es un modelo ASR, no un LLM conversacional).
- Capacidad multilingue limitada al hawaiano: los tokens de otros idiomas fueron eliminados del vocabulario.

## Casos de uso

- Transcripcion de archivos de audio en hawaiano: el modelo convierte grabaciones de 16 kHz en texto mediante el pipeline de transformers, adecuado para digitalizar material oral en hawaiano con un modelo ligero de 0,1 GB.
- Subtitulado de contenido audiovisual en hawaiano: se puede integrar en un pipeline que extraiga el audio, lo remuestree a 16 kHz y genere subtitulos con el modelo.
- Archivado y preservacion linguistica: transcripcion de grabaciones historicas o entrevistas en hawaiano para construir corpus textuales, aprovechando la reduccion de memoria del modelo para procesar lotes grandes en hardware modesto.
- Aplicaciones educativas de idioma hawaiano: transcripcion de ejercicios orales o practicas de pronunciacion en entornos con recursos limitados.
- Procesamiento por lotes en CPU o GPU consumer: al tener 62,8 millones de parametros y un vocabulario reducido, es viable ejecutar transcripciones masivas en una sola GPU de gama media o incluso en CPU.
- Integracion en servicios de transcripcion regionales: despliegue en endpoints compatibles (el modelo lleva la etiqueta `endpoints_compatible` y `region:eu`) para servicios de ASR especificos de hawaiano.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo indica que el modelo "deberia rendir de forma similar al original" en hawaiano, sin cifras de WER ni comparaciones numericas.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,25-0,5 GB en fp32 (62,8 M de parametros), y menos de 0,2 GB en fp16/bf16. Cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: cualquier GPU consumer (RTX 3060, RTX 4090, etc.) o incluso CPU; no requiere A100 ni H100.
- Cabe en GPU consumer: si, en practicamente todas, incluidas GPUs integradas con suficiente memoria.
- Opciones de despliegue: transformers (pipeline `automatic-speech-recognition`), endpoints compatibles del Hub; no se mencionan soportes especificos de vLLM, llama.cpp, Ollama o TGI para este modelo ASR.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Vocabulario | Idiomas | Licencia | Notas |
|---|---|---|---|---|---|
| alphaedge-ai/whisper-base-haw-32768 | 62.816.256 | 32.768 | haw | Apache 2.0 | Version podada de whisper-base |
| openai/whisper-base | 72.593.920 | 51.865 | Multilingue | Apache 2.0 | Modelo original, mas grande y multilingue |
| openai/whisper-small | No disponible en la informacion | No disponible | Multilingue | Apache 2.0 | Version superior de la familia Whisper |

La comparativa se limita a la familia Whisper; no se dispone de datos de rendimiento para comparar con otras alternativas ASR especializadas en hawaiano.

## Limitaciones y advertencias

- El trimming elimina tokens de otros idiomas: el modelo no debe usarse para transcribir idiomas distintos del hawaiano, ya que su rendimiento se degrada.
- Riesgo de alucinacion propio de Whisper en segmentos de audio con ruido, silencios o habla no hawaiana.
- Sesgos derivados del dataset de minado (fineweb-2-trimming, 71.087 textos) y del entrenamiento original de Whisper; no se documentan evaluaciones de sesgo.
- Sin benchmarks publicados: no hay evidencia numerica de que el rendimiento en hawaiano iguale al de whisper-base original.
- Licencia Apache 2.0: permite uso comercial con las obligaciones de atribucion correspondientes.
- El modelo tiene muy pocas descargas (12) y 0 likes, por lo que su validacion en comunidad es practicamente inexistente.
- La ventana de audio de Whisper es de 30 segundos; audios mas largos requieren segmentacion previa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/alphaedge-ai/whisper-base-haw-32768
- Modelo base: https://huggingface.co/openai/whisper-base
- Blog sobre trimming: https://huggingface.co/blog/lbourdois/introduction-to-trimming
- Dataset de minado: https://huggingface.co/datasets/lbourdois/fineweb-2-trimming
- Paper de Whisper: https://arxiv.org/abs/2212.04356
