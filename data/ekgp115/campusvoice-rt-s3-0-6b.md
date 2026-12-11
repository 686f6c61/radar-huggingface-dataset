# ekgP115/campusvoice-rt-s3-0.6b

## Resumen

CampusVoice-RT S3 es un modelo de reconocimiento automático del habla (ASR) en coreano, obtenido mediante ajuste fino completo de Qwen3-ASR-0.6B. Lo publica el usuario ekgP115 como sistema de referencia (S3 y S3b) para el reto CampusVoice-RT, centrado en reconocimiento de voz en tiempo real en coreano bajo ruido de exterior. El objetivo es mantener la precisión del modelo base cuando la señal de audio está degradada por ruido ambiental y cuando solo se dispone de fragmentos parciales de audio.

El modelo tiene 782.426.112 parámetros reales (algo más de los 0,6 mil millones que sugiere el nombre) y se distribuye en formato safetensors con licencia Apache 2.0. Su particularidad es el entrenamiento con pares de audio truncado y texto parcial, lo que lo orienta a escenarios de decodificación incremental o streaming, más que a transcripción offline de audio completo.

Es relevante para quienes necesitan ASR coreano tolerante a ruido en entornos reales (campus, movilidad, grabaciones de campo) y quieren una base pequeña, desplegable en hardware modesto, con licencia permisiva. La información pública disponible es escasa: la model card describe el proceso de entrenamiento y enlaza configuración y registros de evaluación, pero no incluye cifras de benchmarks en el texto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3-ASR (modelo base Qwen/Qwen3-ASR-0.6B); detalles internos no disponibles |
| Parametros totales | 782.426.112 |
| Parametros activos | no disponible (no consta que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (repo en safetensors sin variantes publicadas) |
| Idiomas soportados | coreano (ko) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de Qwen3-ASR-0.6B, un reconocedor de voz de la familia Qwen3-ASR, y se somete a ajuste fino completo (no LoRA ni adaptadores) sobre el conjunto completo de pesos. La model card no detalla la arquitectura interna del codificador o decodificador, por lo que no se puede confirmar si emplea atención estándar, mecanismos de atención lineal u otras variantes; ese dato figura como no disponible.

El entrenamiento combina Zeroth-Korean train y FLEURS ko_kr train (ambos CC BY 4.0) con ruido de FSD50K (CC0 / CC BY), excluyendo los 160 clips usados en el conjunto de evaluación. Además de audio con ruido sintético, se entrenó con pares de audio truncado y el texto acumulado hasta ese punto, lo que habilita el procesamiento de prefijos de audio y la transcripción parcial coherente. Los conjuntos de test de ambas fuentes se reservaron para evaluación y no se usaron en entrenamiento ni en selección de checkpoint. La configuración concreta está en `participants/S3.json` y `participants/S3b.json`, y los registros de medición en la carpeta `eval/` del repositorio.

## Capacidades

- Reconocimiento automático del habla en coreano sobre audio con ruido ambiental de exterior.
- Transcripción de audio truncado o parcial, alineada con el texto acumulado hasta el corte (entrenamiento con pares parcial-audio/texto-parcial).
- Procesamiento orientado a escenarios de tiempo real o incremental, según el diseño del reto CampusVoice-RT.
- Salida de texto transcrito; no se documentan capacidades de traducción, diarización ni marcas de tiempo.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible (es un modelo ASR, no un LLM conversacional).
- Capacidades multilingües: no; el modelo declara únicamente coreano.
- Modo thinking, visión o audio de entrada más allá del propio audio ASR: no disponible.

## Casos de uso

- Subtitulado en directo de clases y eventos en campus: el modelo está entrenado con ruido de exterior y audio parcial, por lo que puede transcribir fragmentos conforme llegan sin esperar al final de la intervención.
- Transcripción de grabaciones de campo o móvil en coreano: la mezcla con FSD50K durante el entrenamiento lo hace adecuado para audio capturado en entornos ruidosos donde un ASR limpio fallaría.
- Asistentes de voz para aplicaciones coreanas: al ser un modelo de 0,78 mil millones de parámetros, cabe en GPUs de consumo y permite inferencia de baja latencia en servicios interactivos.
- Indexación y búsqueda de contenido audiovisual en coreano: se puede transcribir por lotes y alimentar un índice de texto para búsqueda posterior.
- Evaluación comparativa de sistemas ASR en condiciones ruidosas: sirve como línea base reproducible para el reto CampusVoice-RT y para experimentos con ruido sintético.
- Prototipado de pipelines de streaming ASR: el ajuste con prefijos de audio permite construir decodificadores incrementales sin reentrenar desde cero.
- Investigación en robustez al ruido: al documentarse la composición del dataset (Zeroth, FLEURS, FSD50K) y la exclusión de clips de test, es una base útil para estudios de generalización.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card remite a los registros de `eval/` y al repositorio del reto para las mediciones, pero no incluye cifras de WER, CER ni comparaciones numéricas en el texto proporcionado.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16/bf16: en torno a 1,6 GB solo para pesos (0,78 mil millones de parámetros), más memoria para activaciones y buffers de audio; en la práctica, 3-4 GB suele ser suficiente.
- En cuantización de 8 bits: aproximadamente 0,8 GB de pesos; en 4 bits, alrededor de 0,4 GB, aunque no se publican variantes cuantizadas oficiales.
- GPU recomendadas: cualquier GPU con al menos 6-8 GB de VRAM para fp16; RTX 3060, RTX 4060, RTX 4090, A100 y H100 son válidas. Cabe en GPUs de consumo.
- Despliegue: al ser un modelo de la familia Qwen3-ASR, es esperable que funcione con los runners habituales de Hugging Face Transformers y con servidores de inferencia compatibles; no se documentan integraciones específicas con vLLM, llama.cpp, Ollama o TGI en la información disponible.
- Latencia y throughput: no disponibles; dependen del backend y del hardware.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Notas |
|---|---|---|---|---|---|
| CampusVoice-RT S3 (este) | 782 M | no disponible | coreano | Apache 2.0 | Ajuste fino de Qwen3-ASR-0.6B con ruido y audio parcial |
| Qwen/Qwen3-ASR-0.6B | ~0,6 mil millones (según nombre) | no disponible | no disponible | no disponible | Modelo base; sin el ajuste específico para ruido y streaming |
| Alternativas ASR coreano de tamano similar | no disponible | no disponible | no disponible | no disponible | No se dispone de datos verificables en la información proporcionada |

La comparación cuantitativa con otros ASR coreanos no está disponible en la documentación consultada.

## Limitaciones y advertencias

- Solo cubre coreano; no se ha validado para otros idiomas y el etiquetado de idioma del repo es exclusivamente `ko`.
- El ajuste con ruido sintético de FSD50K puede no representar todos los tipos de ruido reales; el rendimiento fuera de la distribución de entrenamiento es incierto.
- Riesgo de alucinación y de transcripciones inventadas en segmentos de silencio o ruido extremo, como en cualquier modelo ASR generativo.
- No se publican cifras de WER/CER ni comparaciones con el modelo base, por lo que la mejora real frente a Qwen3-ASR-0.6B no está cuantificada en la información disponible.
- El repositorio tiene muy pocas descargas (38) y ningún like, lo que indica escasa validación externa; conviene evaluarlo en el dominio propio antes de producción.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base Qwen3-ASR y los datasets de entrenamiento (Zeroth, FLEURS, FSD50K) tienen sus propias condiciones que deben revisarse.
- No se documentan sesgos específicos de género, acento o edad; al entrenarse con Zeroth y FLEURS, puede heredar sus sesgos de dominio y de hablantes.
- No se especifican requisitos de formato de audio, frecuencia de muestreo ni longitud máxima de entrada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ekgP115/campusvoice-rt-s3-0.6b
- Modelo base: https://huggingface.co/Qwen/Qwen3-ASR-0.6B
- Página del reto y leaderboard: https://ekgp525.github.io/asr-challenge/
- Código, configuración y resultados: https://github.com/ekgP525/asr-challenge
- Conjunto de evaluación: https://huggingface.co/datasets/ekgP115/campusvoice-rt-eval
