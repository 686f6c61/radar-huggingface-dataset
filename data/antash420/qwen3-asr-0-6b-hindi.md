# antash420/qwen3-asr-0.6b-hindi

## Resumen

`antash420/qwen3-asr-0.6b-hindi` es un modelo de reconocimiento automático del habla (ASR) en hindi obtenido mediante ajuste fino con LoRA sobre `Qwen/Qwen3-ASR-0.6B`, un modelo base de 0,6 mil millones de parámetros desarrollado por el equipo Qwen de Alibaba. El autor, antash420, entrenó los adaptadores sobre un subconjunto de aproximadamente 5 horas (2.215 muestras filtradas) del corpus hindi de `ai4bharat/IndicVoices` y los fusionó en los pesos del modelo base para obtener un artefacto único de inferencia de baja latencia.

El modelo resuelve la transcripción de audio en hindi con una ventana de contexto y una arquitectura heredadas del base Qwen3-ASR, y su relevancia radica en que mejora de forma medible al modelo base en el benchmark IndicVoices Hindi: reduce el WER de 31,17 % a 24,67 % (6,50 puntos absolutos, un 20,9 % de reducción relativa) manteniendo el perfil de latencia en tiempo real de un modelo de 0,6B. Se publica bajo licencia Apache 2.0 y en formato safetensors con la librería `qwen-asr`, lo que facilita su despliegue en GPU de consumo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Qwen3-ASR), ajuste fino LoRA fusionado en los pesos base |
| Parametros totales | 0,6B (según el nombre del modelo base; no verificado en la información disponible) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; el autor no detalla cuantizaciones) |
| Idiomas soportados | hindi (`hi`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (tamaño del repo: 1,6 GB) |

## Arquitectura y entrenamiento

El modelo parte de `Qwen/Qwen3-ASR-0.6B`, un modelo de reconocimiento de voz de la familia Qwen3-ASR con arquitectura transformer y 0,6B de parámetros. Sobre él se aplicó un ajuste fino con LoRA de rango `r = 64`, `alpha = 128` y `dropout = 0.1`, dirigido a los módulos `q_proj`, `k_proj`, `v_proj`, `o_proj`, `gate_proj`, `up_proj` y `down_proj`. El entrenamiento se realizó durante 3 épocas con `batch_size = 4`, acumulación de gradiente de 4 y tasa de aprendizaje de `1e-4` con planificación lineal, en una única GPU de 24 GB de VRAM y 64 GB de RAM. Los adaptadores se fusionaron en los pesos base (`lora_merge_on_end=1`) para producir un modelo independiente.

Los datos de entrenamiento proceden del subconjunto hindi de `ai4bharat/IndicVoices`: aproximadamente 5 horas de audio correspondientes a 2.215 muestras filtradas. La evaluación se realizó sobre un conjunto fijo de 4.740 muestras del split de test de IndicVoices Hindi con una normalización de texto hindi consistente. No se detalla en la información disponible si hubo etapas adicionales de RLHF, DPO u otras técnicas de alineación, ni innovaciones específicas de decodificación más allá de las heredadas del modelo base.

## Capacidades

- Transcripción de voz a texto (speech-to-text) en hindi.
- Reconocimiento automático del habla con inferencia de baja latencia, heredada del perfil en tiempo real del modelo base de 0,6B.
- Detección o especificación de idioma mediante el parámetro `language="Hindi"` en la API de transcripción.
- Salida de texto transcrito accesible mediante `results[0].text` en la librería `qwen-asr`.
- No se documentan capacidades de visión, audio generativo, tool calling, agentes ni razonamiento multi-paso en la información disponible.

## Casos de uso

- Transcripción de llamadas de atención al cliente en hindi: el modelo puede procesar audio de conversaciones reales grabadas en centros de contacto y generar transcripciones con un WER del 24,67 % en IndicVoices Hindi, suficiente para análisis de calidad y búsqueda de texto posterior.
- Subtitulado automático de contenido audiovisual en hindi: integrado en un pipeline de procesamiento por lotes, permite generar subtítulos para vídeos, pódcast o material educativo con un modelo de 0,6B que cabe en GPU de consumo.
- Indexación y búsqueda de archivos de audio: al convertir audio hindi en texto, se habilita la búsqueda semántica o por palabras clave sobre grabaciones de reuniones, entrevistas o archivos históricos.
- Asistentes de voz para aplicaciones en hindi: el modelo puede actuar como capa de reconocimiento en sistemas de dictado o comandos por voz, aprovechando su baja latencia y su tamaño reducido para despliegue en servidores modestos.
- Investigación en ASR para lenguas índicas: sirve como punto de partida reproducible (código y scripts publicados en el repositorio `vaani-asr`) para experimentar con ajuste fino LoRA sobre otros idiomas o dominios de IndicVoices.
- Procesamiento de notas de voz en aplicaciones de mensajería: transcripción de mensajes de audio cortos en hindi en entornos con recursos limitados, donde modelos más grandes como Whisper Large v3 no son viables por latencia o VRAM.
- Evaluación comparativa de sistemas ASR: el benchmark publicado sobre 4.740 muestras de IndicVoices Hindi permite usar el modelo como referencia en estudios comparativos frente a soluciones comerciales (Azure Speech, Sarvam Saaras v3) y modelos abiertos (Whisper).

## Benchmarks y rendimiento

Resultados declarados por el autor sobre el conjunto fijo de IndicVoices Hindi (4.740 muestras, test) con normalización de texto hindi consistente:

| Sistema | WER (%) | CER (%) |
|---|---:|---:|
| Sarvam Saaras v3 | 17,12 | 8,82 |
| antash420/qwen3-asr-0.6b-hindi (este modelo) | 24,67 | 12,43 |
| Azure Speech | 29,22 | 20,06 |
| Qwen3-ASR-0.6B (base) | 31,17 | 18,57 |
| Whisper Large v3 | 44,58 | 28,73 |
| Whisper Medium | 113,53 | 101,59 |

El ajuste fino reduce el WER en 6,50 puntos absolutos (20,9 % de reducción relativa) respecto al modelo base `Qwen3-ASR-0.6B`, manteniendo el perfil de latencia en tiempo real. Los resultados no están verificados de forma independiente (`verified: false` en el model-index).

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el tamaño del repositorio es de 1,6 GB en safetensors, lo que sugiere un requisito de VRAM del orden de 2-4 GB en `bfloat16` con overhead de activaciones (estimación orientativa, no confirmada por el autor).
- GPU recomendadas: el autor indica que el entrenamiento se realizó en una única GPU de 24 GB de VRAM (perfil compatible con RTX 3090, RTX 4090, A10G, L4 o A5000). Para inferencia, el tamaño del modelo permite GPUs de consumo con 8 GB o más.
- Cabe en GPU de consumo: sí, previsiblemente en RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070, RTX 4090 y similares, dado el tamaño de 0,6B; no hay mediciones publicadas de consumo real.
- Opciones de despliegue: librería `qwen-asr` (`Qwen3ASRModel.from_pretrained` con `dtype=torch.bfloat16` y `device_map`). No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI en la información disponible.
- Latencia y throughput estimados: no se publican cifras concretas; el autor menciona que conserva el "perfil de latencia en tiempo real" del modelo base.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | WER (%) IndicVoices Hindi | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| antash420/qwen3-asr-0.6b-hindi | 0,6B | no disponible | 24,67 | Apache 2.0 | Hugging Face |
| Qwen3-ASR-0.6B (base) | 0,6B | no disponible | 31,17 | Apache 2.0 | Hugging Face |
| Whisper Large v3 | no disponible en la información | no disponible | 44,58 | no disponible en la información | no disponible en la información |
| Whisper Medium | no disponible en la información | no disponible | 113,53 | no disponible en la información | no disponible en la información |
| Sarvam Saaras v3 | no disponible | no disponible | 17,12 | no disponible (servicio comercial) | no disponible en la información |
| Azure Speech | no disponible | no disponible | 29,22 | no disponible (servicio comercial) | no disponible en la información |

El modelo ajustado supera al base Qwen3-ASR-0.6B, a Whisper Large v3, a Whisper Medium y a Azure Speech en WER sobre este benchmark, pero queda por detrás de Sarvam Saaras v3 (17,12 % frente a 24,67 %). No se dispone de datos de parámetros, contexto ni licencia de los sistemas comparados más allá de lo indicado.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos específicos en la información disponible; al entrenarse sobre IndicVoices Hindi, puede heredar los sesgos de dominio, acento y género de ese corpus.
- Riesgo de alucinación: como todo modelo ASR, puede generar transcripciones incorrectas o inventar texto en segmentos con ruido, solapamiento de hablantes o audio de baja calidad; no se han publicado tasas de alucinación.
- Limitaciones de idioma: el modelo está ajustado exclusivamente para hindi (`hi`); no se garantiza su comportamiento en otros idiomas o en code-switching hindi-inglés.
- Limitaciones de contexto: la longitud máxima de audio procesable no está documentada.
- Restricciones de licencia: Apache 2.0 permite uso comercial, modificación y redistribución con atribución; se debe conservar el aviso de licencia y el aviso de cambios respecto al base.
- Caveats para producción: los benchmarks proceden del autor y están marcados como no verificados; el conjunto de entrenamiento es pequeño (aproximadamente 5 horas), lo que puede limitar la generalización a dominios, acentos o condiciones acústicas distintos de IndicVoices. El modelo tiene 2 descargas y 0 likes en el momento de la ficha, sin validación comunitaria amplia.
- No se documentan cuantizaciones ni formatos alternativos (GGUF, ONNX), lo que puede dificultar el despliegue en entornos sin soporte de `qwen-asr`.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/antash420/qwen3-asr-0.6b-hindi
- Modelo base: https://huggingface.co/Qwen/Qwen3-ASR-0.6B
- Dataset IndicVoices: https://huggingface.co/datasets/ai4bharat/IndicVoices
- Blog del autor sobre el ajuste fino: https://antash.dev/blog/finetuning-qwen-stt
- Repositorio con código, scripts y resultados de evaluación: https://github.com/antash-mishra/vaani-asr
