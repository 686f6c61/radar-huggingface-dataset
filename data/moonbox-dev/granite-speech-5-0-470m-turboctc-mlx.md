# moonbox-dev/granite-speech-5.0-470m-turboctc-MLX

## Resumen

Granite Speech 5.0 TurboCTC MLX es una conversión a formato MLX del modelo de reconocimiento automático del habla (ASR) ibm-granite/granite-speech-5.0-470m-turboctc, desarrollado originalmente por IBM y adaptado por moonbox-dev para su ejecución nativa en ordenadores Apple Silicon. El modelo base emplea una arquitectura Conformer con cabecera CTC (Connectionist Temporal Classification), con 470 millones de parámetros, y está pensado para transcripción de voz a texto con baja latencia.

La relevancia de esta conversión radica en que permite ejecutar un modelo ASR de calidad sobre hardware de consumo de Apple (chips M1, M2, M3, M4) mediante el framework MLX y la librería mlx-audio, sin necesidad de GPUs dedicadas ni de infraestructura en la nube. El repositorio ofrece cuatro precisiones (bf16, fp16, 8bit y 6bit) con transcripciones idénticas al modelo original según las comprobaciones del autor.

El modelo se publica bajo licencia Apache 2.0 y el repositorio ocupa 3,1 GB en total. No se dispone de información sobre el número de descargas ni sobre resultados de benchmarks independientes en la información proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Conformer con cabecera CTC |
| Parametros totales | 470 millones |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | bf16, fp16, 8bit, 6bit |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX) |

## Arquitectura y entrenamiento

El modelo base es un Conformer, una arquitectura que combina bloques de autoatención con convoluciones para capturar dependencias locales y globales en secuencias de audio. La cabecera de salida es CTC, lo que permite realizar la transcripción sin un decodificador autorregresivo, reduciendo la latencia y simplificando el despliegue. El modelo cuenta con 470 millones de parámetros y la conversión a MLX mantiene la estructura del modelo original, con los pesos reorganizados para el framework de Apple.

No se dispone en la información proporcionada de detalles sobre el número de tokens de entrenamiento, la composición del dataset, ni sobre si se aplicaron técnicas de RLHF o DPO (poco habituales en modelos ASR puros). La conversión realizada por moonbox-dev no reentrena el modelo: únicamente transforma los pesos a precisiones bf16, fp16, 8bit y 6bit, y el autor verifica que las transcripciones son idénticas a las del original en las pruebas realizadas, con un WER del 0,58 % en todas las precisiones.

## Capacidades

- Reconocimiento automático del habla (ASR): transcripción de audio a texto mediante decodificación CTC.
- Ejecución nativa en Apple Silicon mediante MLX y la librería mlx-audio.
- Cuatro precisiones disponibles (bf16, fp16, 8bit, 6bit) para ajustar el uso de memoria y el rendimiento.
- Transcripciones idénticas al modelo original en las pruebas del autor, con WER del 0,58 %.
- No se dispone de información sobre soporte de tool calling, agentes, capacidades multilingües específicas ni modos especiales (thinking, visión, audio adicional) en la información proporcionada.

## Casos de uso

- Transcripción de reuniones en local: el modelo puede ejecutarse en un Mac con chip Apple Silicon para convertir grabaciones de audio en texto sin enviar datos a servicios en la nube, lo que resulta adecuado por su licencia Apache 2.0 y su tamaño reducido (470M parámetros).
- Subtitulado de vídeo en tiempo casi real: al emplear una cabecera CTC sin decodificador autorregresivo, la latencia es baja y permite generar subtítulos en flujos de vídeo procesados localmente.
- Dictado por voz en aplicaciones de escritorio: la integración mediante mlx-audio facilita incorporar transcripción en herramientas nativas de macOS sin dependencias externas.
- Procesamiento por lotes de archivos de audio: la versión 8bit o 6bit reduce el uso de memoria, permitiendo transcribir grandes volúmenes de grabaciones en equipos con RAM limitada.
- Investigación en ASR sobre hardware de consumo: sirve como base para experimentos de ajuste fino o evaluación de técnicas de decodificación CTC en entornos Apple Silicon.
- Prototipado de asistentes de voz: la baja latencia y el tamaño contenido permiten integrar el modelo en pipelines de voz a texto dentro de asistentes locales, con la posibilidad de combinar con un LLM para la parte generativa.

## Benchmarks y rendimiento

| Metrica | bf16 | fp16 | 8bit | 6bit |
|---|---|---|---|---|
| WER | 0,58 % | 0,58 % | 0,58 % | 0,58 % |
| Transcripciones identicas al original | Si | Si | Si | Si |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la información disponible, dado que se trata de un modelo ASR y no de un modelo de lenguaje general.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: aproximadamente 946 MB para bf16 y fp16, 506 MB para 8bit y un valor inferior para 6bit (no especificado con exactitud en la información disponible).
- Hardware recomendado: ordenadores Apple Silicon (M1, M2, M3, M4 y variantes Pro/Max/Ultra) con MLX.
- Cabe en GPU de consumo: si, en cualquier Mac con chip Apple Silicon; no está pensado para GPUs NVIDIA.
- Opciones de despliegue: MLX y mlx-audio; no se indica soporte para vLLM, llama.cpp, Ollama ni TGI en la información proporcionada.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Plataforma |
|---|---|---|---|---|
| granite-speech-5.0-470m-turboctc-MLX (este) | 470M | no disponible | Apache 2.0 | Apple Silicon (MLX) |
| ibm-granite/granite-speech-5.0-470m-turboctc (original) | 470M | no disponible | Apache 2.0 | PyTorch (multiplataforma) |
| Otras alternativas ASR de tamano similar | no disponible | no disponible | no disponible | no disponible |

No se dispone de información sobre otros modelos comparables en la información proporcionada.

## Limitaciones y advertencias

- El modelo está limitado a la tarea de reconocimiento del habla; no genera texto libre ni razona.
- No se dispone de información sobre los idiomas soportados; se recomienda verificar el comportamiento en castellano antes de usarlo en producción.
- Al ser una conversión de pesos, cualquier sesgo o limitación del modelo original se mantiene.
- Riesgo de errores en audio con ruido, acentos marcados o vocabulario especializado, aunque no se dispone de datos concretos al respecto.
- La licencia Apache 2.0 permite uso comercial, pero se debe conservar el aviso de licencia y la atribución correspondiente.
- La ejecución está restringida a Apple Silicon mediante MLX; no es compatible con GPUs NVIDIA ni con despliegues tradicionales en servidores x86 sin adaptación.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validación comunitaria adicional.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/moonbox-dev/granite-speech-5.0-470m-turboctc-MLX
- Modelo base: https://huggingface.co/ibm-granite/granite-speech-5.0-470m-turboctc
- Referencia arXiv citada en los tags: arxiv:2609.20104 (no verificada en la información proporcionada)
