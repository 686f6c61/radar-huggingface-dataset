# MatinAminsabouri/xlsr-300m-fa-ctc-lora

## Resumen

El modelo `xlsr-300m-fa-ctc-lora` es un ajuste fino mediante LoRA del modelo preentrenado `facebook/wav2vec2-xls-r-300m` de Meta AI, especializado en reconocimiento automático del habla (ASR) para persa (farsi). Lo publica el usuario MatinAminsabouri en Hugging Face bajo licencia Apache 2.0. El modelo resuelve la tarea de transcripción de audio a texto en persa, un idioma con relativamente pocos recursos ASR de calidad en comparación con el inglés u otras lenguas mayoritarias.

La arquitectura subyacente es un transformer convolucional de tipo wav2vec2 (XLS-R), con 300 millones de parámetros, diseñado originalmente para representaciones auto-supervisadas del habla multilingüe. Sobre esa base, el autor ha añadido una cabeza CTC específica para caracteres persas y ha aplicado adaptadores LoRA, lo que reduce drásticamente el número de parámetros entrenables y el coste de ajuste respecto a un fine-tuning completo.

Es relevante ahora porque ofrece una alternativa ligera y de código abierto para ASR en persa, un nicho donde los modelos comerciales dominan y los modelos abiertos suelen estar limitados al inglés o a lenguas europeas. Su tamaño moderado (300M) y el uso de LoRA lo hacen atractivo para despliegues con recursos limitados. No obstante, la información publicada por el autor es mínima: no se detallan métricas, composición del dataset ni procedimiento de entrenamiento más allá del dataset `Mana-TTS`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | wav2vec2 XLS-R (transformer convolucional + encoder) con cabeza CTC lineal |
| Parametros totales | 300M (modelo base) + adaptadores LoRA + cabeza CTC |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (depende del audio de entrada; XLS-R procesa ventanas de audio) |
| Tipos de cuantizacion | no disponible (repo sin pesos cuantizados publicados) |
| Idiomas soportados | persa (fa) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptadores PEFT/LoRA) |
| Libreria | peft |
| Modelo base | facebook/wav2vec2-xls-r-300m |
| Dataset de ajuste | MahtaFetrat/Mana-TTS |
| Descargas | 790 |
| Likes | 0 |

## Arquitectura y entrenamiento

El modelo parte de `facebook/wav2vec2-xls-r-300m`, un encoder auto-supervisado preentrenado por Meta sobre habla multilingüe (XLS-R cubre 128 idiomas y se entrenó con más de 400 000 horas de audio). Sobre ese encoder, el autor ha añadido una cabeza CTC (`lm_head`) con vocabulario de caracteres persas y ha aplicado adaptadores LoRA, de modo que solo se entrenan los parámetros de los adaptadores y la cabeza, manteniendo congelado el encoder base. Esta estrategia reduce el coste computacional y el riesgo de sobreajuste en datasets pequeños.

El único dato de entrenamiento declarado es el dataset `MahtaFetrat/Mana-TTS`, que es un corpus de texto-a-habla (TTS) en persa, no un corpus ASR nativo. No se especifican el número de horas de audio, la composición exacta del dataset, si hubo aumentación de datos, ni si se aplicó algún tipo de decodificación con modelo de lenguaje. Tampoco se documenta la configuración de LoRA (rango, alpha, capas objetivo) ni el número de épocas o el learning rate. Esta falta de detalle limita la reproducibilidad del ajuste.

## Capacidades

- Reconocimiento automático del habla (ASR) en persa: transcripción de audio a texto con salida a nivel de carácter mediante CTC.
- Procesamiento de audio de duración variable, sujeto a las limitaciones de memoria del encoder wav2vec2.
- Adaptación ligera mediante LoRA: los adaptadores pueden combinarse o sustituirse sin recargar el modelo base completo.
- No se documenta soporte de tool calling, function calling, agentes ni razonamiento multi-paso (no aplica a un modelo ASR).
- Capacidad multilingüe: limitada al persa según la model card; el modelo base XLS-R es multilingüe, pero el ajuste está especializado en `fa`.
- No se documentan capacidades de visión, audio generativo ni modo thinking.

## Casos de uso

- Transcripción de reuniones y entrevistas en persa: el modelo convierte audio de voz en texto plano, adecuado para generar actas o subtítulos en entornos donde no se dispone de un servicio ASR comercial para farsi.
- Subtitulado automático de vídeo en persa: integrado en un pipeline de postproducción, permite generar pistas de subtítulos con marcas temporales a partir de la salida CTC alineada.
- Atención al cliente en persa: transcripción de llamadas o mensajes de voz para su posterior análisis, clasificación o enrutamiento en un sistema de soporte.
- Archivado y búsqueda de audio: indexación de grabaciones históricas en persa para permitir búsqueda por texto sobre el contenido hablado.
- Investigación lingüística y fonética: obtención de transcripciones a nivel de carácter para análisis de corpus orales en persa.
- Prototipado de asistentes de voz: como componente ASR en un pipeline de voz a texto previo a un LLM, aprovechando su tamaño reducido para despliegues en CPU o GPU de gama baja.
- Generación de datos para TTS: transcripción de audio para alinear texto y habla en la construcción de corpus de síntesis, dado que el modelo se ajustó sobre un dataset TTS.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye métricas de WER (word error rate), CER (character error rate) ni comparaciones con otros modelos ASR en persa.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1,2-1,5 GB en fp32 para el modelo base de 300M más los adaptadores LoRA; en fp16 alrededor de 0,6-0,8 GB.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; una RTX 3060, RTX 4060 o superior es más que suficiente. Para lotes grandes, A100 o H100 no son necesarias pero aceleran el throughput.
- Cabe en GPU de consumo: sí, en prácticamente cualquier GPU consumer moderna (GTX 1650, RTX 3050, RTX 4090) e incluso en CPU para inferencia en tiempo no real.
- Opciones de despliegue: transformers con PEFT (cargando el modelo base y aplicando los adaptadores), vLLM no aplica directamente a ASR, pero sí `transformers` con pipeline de ASR, `speechbrain` o `onnxruntime` si se exporta. `llama.cpp` no es aplicable a wav2vec2.
- Latencia y throughput estimados: no disponibles; dependen del hardware y de la duración del audio. En una GPU consumer se espera procesamiento en tiempo real o más rápido para clips cortos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| xlsr-300m-fa-ctc-lora | 300M + LoRA | no disponible | Persa | Apache 2.0 | Hugging Face |
| facebook/wav2vec2-xls-r-300m | 300M | no disponible | 128 idiomas (preentrenamiento) | Apache 2.0 | Hugging Face |
| facebook/mms-1b-all | 1B | no disponible | 1000+ idiomas | CC-BY-NC 4.0 | Hugging Face |
| openai/whisper-small | 244M | 30 s de audio | 99 idiomas | MIT | Hugging Face |

El modelo se posiciona como una alternativa ligera y especializada frente a Whisper (más grande y multilingüe pero no específico de persa) y frente a MMS de Meta (más grande y con licencia no comercial). La ventaja principal es el bajo coste de ajuste y despliegue; la desventaja es la ausencia de métricas publicadas que permitan comparar su calidad real frente a estas alternativas.

## Limitaciones y advertencias

- No se publican métricas de calidad (WER/CER), por lo que se desconoce su rendimiento real frente a otros ASR en persa.
- El dataset de ajuste es un corpus TTS (`Mana-TTS`), lo que puede introducir un sesgo hacia habla sintética o de estudio y degradar el rendimiento en audio real con ruido, acentos o habla espontánea.
- Riesgo de alucinación y errores de transcripción, especialmente en nombres propios, números y términos técnicos.
- Limitación idiomática: el ajuste está orientado solo a persa; no se garantiza buen rendimiento en otros idiomas aunque el modelo base sea multilingüe.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base y el dataset subyacente pueden tener sus propias condiciones que conviene verificar.
- El repositorio tiene 0.0 GB de tamaño declarado, lo que sugiere que los pesos pueden no estar completamente subidos o que solo se incluyen los adaptadores; conviene verificar la integridad de los ficheros antes de usarlo en producción.
- No hay información sobre sesgos demográficos, de género o de acento en el dataset de entrenamiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/MatinAminsabouri/xlsr-300m-fa-ctc-lora
- Modelo base: https://huggingface.co/facebook/wav2vec2-xls-r-300m
- Dataset de ajuste: https://huggingface.co/datasets/MahtaFetrat/Mana-TTS
- Paper de XLS-R: https://arxiv.org/abs/2111.09296
- Paper de wav2vec 2.0: https://arxiv.org/abs/2006.11477
- Repositorio PEFT: https://github.com/huggingface/peft
- Documentación de transformers para ASR: https://huggingface.co/docs/transformers/tasks/asr
