# CarnegieMellonU/sw_openslr25_asr_xeus

## Resumen

El modelo `sw_openslr25_asr_xeus` es un sistema de reconocimiento automático del habla (ASR) para suajili, desarrollado por el autor `gatencia` y publicado bajo la organización `CarnegieMellonU` en Hugging Face. Se ha entrenado con la receta `sw_openslr25` del toolkit ESPnet, sobre el corpus OpenSLR 25, un conjunto de datos de voz en suajili ampliamente utilizado en la comunidad. El modelo se distribuye como un paquete de inferencia ESPnet2 con pesos en formato PyTorch.

La relevancia de este modelo radica en su especialización: frente a los sistemas ASR multilingües genéricos, ofrece un ajuste específico para suajili con un vocabulario BPE de 300 unidades, lo que permite un equilibrio razonable entre cobertura léxica y eficiencia computacional. Está pensado para investigadores y desarrolladores que necesitan transcribir audio en suajili dentro de entornos ESPnet, con posibilidad de integrarlo en pipelines de evaluación o en prototipos de aplicaciones de voz.

El modelo ha sido entrenado durante 40 épocas con un solo GPU, usando mezcla de precisión (AMP) y una estrategia de decodificación con modelo promediado (`valid.acc.ave`). Su licencia CC-BY-4.0 permite uso comercial con atribución, lo que lo hace atractivo para proyectos de código abierto y productos derivados.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (ESPnet2 ASR, tipo `xeus`) |
| Parámetros totales | no disponible |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (segmentos de audio de hasta 80000 frames en entrenamiento, `fold_length`) |
| Tipos de cuantización | no disponible (pesos en precisión float32, entrenamiento con AMP) |
| Idiomas soportados | suajili (`sw`) |
| Licencia | CC-BY-4.0 |
| Formato de pesos | PyTorch (checkpoint ESPnet2, no safetensors ni GGUF) |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura estándar de ESPnet2 para ASR: un encoder Transformer que procesa características acústicas (probablemente log-Mel o similar, aunque la configuración exacta del frontend no se detalla en la información disponible) y un decoder autorregresivo que genera tokens BPE. La configuración `train_asr_xeus.yaml` sugiere una variante del modelo `xeus` de ESPnet, que incorpora atención por chunks (`chunk_length: 500`, `chunk_shift_ratio: 0.5`) para permitir inferencia en streaming o con ventanas deslizantes. El tokenizador es un BPE de 300 unidades entrenado sobre el corpus de entrenamiento.

El entrenamiento se realizó sobre el split `sw_train_sp` del corpus OpenSLR 25, con validación en `sw_dev` y test en `sw_test`. Se usaron 40 épocas, batch size de 20 (con `batch_bins` de 2.000.000), optimizador Adam con learning rate 0.001 y warmup de 2500 pasos, acumulación de gradiente de 2 y mezcla de precisión. No se menciona el uso de RLHF, DPO ni fine-tuning con preferencias humanas; es un entrenamiento supervisado clásico con CTC/attention (la configuración no especifica el tipo exacto de pérdida, pero ESPnet2 suele combinar CTC y atención). Se congeló el frontend (`freeze_param: frontend.upstream`), lo que sugiere que se partió de un extractor de características preentrenado, aunque no se detalla cuál.

## Capacidades

- Transcripción de audio en suajili a texto, con salida en tokens BPE y posibilidad de obtener transcripciones a nivel de palabra.
- Reconocimiento de voz continuo con decodificación por chunks, adecuado para audio de duración variable.
- Soporte de decodificación con modelo promediado (`valid.acc.ave`), que mejora la robustez frente a variaciones acústicas.
- No se documentan capacidades de tool calling, function calling, agentes ni razonamiento multi-paso; es un modelo puramente ASR.
- Capacidad multilingüe limitada al suajili; no se ha entrenado para otros idiomas.
- No dispone de modo "thinking", visión ni audio más allá de la transcripción de voz.

## Casos de uso

- Transcripción de reuniones y entrevistas en suajili: el modelo puede procesar audio de reuniones y generar actas o resúmenes posteriores, gracias a su entrenamiento sobre un corpus de voz espontánea y su capacidad de decodificación por chunks.
- Subtitulado automático de vídeos en suajili: integrado en un pipeline de procesamiento de audio (por ejemplo, con FFmpeg para extraer la pista de audio y ESPnet para la transcripción), permite generar subtítulos con una tasa de error de caracteres del 7,2 % en el conjunto de test.
- Atención al cliente en centros de llamadas: permite transcribir llamadas en suajili para su análisis posterior (sentimiento, cumplimiento, calidad), con la ventaja de que la licencia CC-BY-4.0 permite uso comercial con atribución.
- Investigación lingüística y corpus: útil para crear transcripciones de corpus orales en suajili, facilitando estudios fonéticos, morfológicos y sociolingüísticos.
- Accesibilidad para personas con discapacidad auditiva: generación de transcripciones en tiempo casi real de contenido hablado en suajili, especialmente en entornos educativos o institucionales.
- Evaluación de sistemas ASR: sirve como baseline especializado en suajili para comparar con modelos multilingües (Whisper, MMS) en tareas de reconocimiento de voz de bajos recursos.
- Integración en asistentes de voz locales: al ser un modelo ligero (repo de 2,5 GB) y ejecutable en GPU de consumo, puede desplegarse en un servidor local para asistentes de voz en suajili sin depender de servicios en la nube.

## Benchmarks y rendimiento

Los resultados publicados en la model card son los siguientes (conjunto de test `sw_test`, 1991 muestras, 17 700 palabras):

| Métrica | Corr | Sub | Del | Ins | Err | S.Err |
|---|---|---|---|---|---|---|
| WER | 79,1 | 17,2 | 3,7 | 2,1 | 23,0 | 79,6 |
| CER | 94,6 | 2,1 | 3,3 | 1,8 | 7,2 | 79,6 |
| TER | 87,1 | 7,6 | 5,4 | 2,0 | 14,9 | 79,6 |

En el conjunto de desarrollo `sw_dev` (634 muestras, 5877 palabras):

| Métrica | Corr | Sub | Del | Ins | Err | S.Err |
|---|---|---|---|---|---|---|
| WER | 81,4 | 15,6 | 3,0 | 3,0 | 21,5 | 74,9 |
| CER | 95,6 | 1,7 | 2,7 | 2,5 | 6,9 | 74,9 |
| TER | 88,9 | 6,5 | 4,5 | 2,6 | 13,7 | 74,9 |

No se han publicado comparaciones con otros modelos en la información disponible. El WER del 23,0 % en test y el CER del 7,2 % indican un rendimiento moderado, típico de sistemas ASR para idiomas de bajos recursos con corpus limitados.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible con precisión; el tamaño del repo es de 2,5 GB, lo que sugiere que los pesos en float32 ocupan aproximadamente esa cantidad. En la práctica, se necesita al menos 4-6 GB de VRAM para cargar el modelo y procesar audio.
- GPU recomendadas: cualquier GPU con al menos 6 GB de VRAM, como NVIDIA GTX 1660, RTX 3060, RTX 4060, o superiores (A100, H100) para procesamiento por lotes a gran escala.
- Cabe en GPU de consumo: sí, en modelos como RTX 3060 (12 GB), RTX 4070 (12 GB) o RTX 4090 (24 GB), siempre que se use una batch size pequeña.
- Opciones de despliegue: ESPnet2 (recomendado, con el comando `run.sh`), y potencialmente exportación a ONNX o TorchScript para inferencia en producción, aunque no se documenta en la model card. No hay soporte nativo para llama.cpp, Ollama o TGI, ya que no es un modelo de lenguaje.
- Latencia y throughput estimados: no disponibles. Dependerán del hardware y de la longitud del audio; en una GPU moderna, la transcripción de un audio de 10 segundos debería completarse en menos de un segundo, pero no hay datos oficiales.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | WER (suajili) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `sw_openslr25_asr_xeus` (este) | no disponible | no disponible | 23,0 % (test) | CC-BY-4.0 | Hugging Face |
| Whisper large-v3 (OpenAI) | 1550 M | 30 s audio | no disponible en la información | MIT | Hugging Face, API |
| MMS (Meta) | 1000 M (por idioma) | no disponible | no disponible en la información | CC-BY-NC 4.0 | Hugging Face |
| Vosk suajili | no disponible | no disponible | no disponible en la información | Apache 2.0 | Vosk |

No se dispone de resultados de benchmarks comparables en la información proporcionada para Whisper, MMS o Vosk en suajili, por lo que la comparación numérica no es posible. La principal ventaja de este modelo es su especialización y su licencia permisiva (CC-BY-4.0), frente a la licencia no comercial de MMS.

## Limitaciones y advertencias

- El WER del 23,0 % en test indica que aproximadamente una de cada cuatro palabras se transcribe incorrectamente; no es adecuado para aplicaciones que requieran transcripción perfecta sin revisión humana.
- El modelo está entrenado únicamente con el corpus OpenSLR 25, que puede tener un dominio y una variedad dialectal limitados; su rendimiento en otros dialectos del suajili o en condiciones acústicas diferentes (ruido, micrófonos lejanos) puede degradarse.
- No se documentan sesgos específicos, pero al ser un modelo entrenado con datos de voz, puede heredar sesgos de género, edad o procedencia geográfica presentes en el corpus.
- Riesgo de alucinación: como todo sistema ASR, puede generar palabras o frases que no se corresponden con el audio, especialmente en segmentos con ruido o silencios.
- La licencia CC-BY-4.0 permite uso comercial con atribución, pero exige citar al autor y la fuente; no se permite su uso sin reconocimiento.
- El modelo no soporta otros idiomas ni tareas distintas a ASR; no es un modelo de lenguaje general.
- La integración requiere el toolkit ESPnet2 y una versión concreta del repositorio (commit `5b691340aca63aae429dcd4be8570242c96415ad`), lo que puede complicar el despliegue en entornos con dependencias fijas.
- No se proporcionan instrucciones para exportar a formatos ligeros (ONNX, GGUF), lo que limita su uso en dispositivos edge sin GPU.

## Enlaces

- [Modelo en Hugging Face](https://huggingface.co/CarnegieMellinU/sw_openslr25_asr_xeus) (URL proporcionada; el identificador correcto es `CarnegieMellonU/sw_openslr25_asr_xeus`)
- [Repositorio ESPnet](https://github.com/espnet/espnet/)
- [Instrucciones de instalación de ESPnet](https://espnet.github.io/espnet/installation.html)
- [Paper de ESPnet (arXiv:1804.00015)](https://arxiv.org/abs/1804.00015)
- [Corpus OpenSLR 25](https://www.openslr.org/25/) (no enlazado en la model card, pero es la fuente del dataset `sw_openslr25`)
