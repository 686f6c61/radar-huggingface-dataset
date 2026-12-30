# moravianai/CzechSpeech-v2-large

## Resumen

CzechSpeech-v2-large es un modelo de reconocimiento automático del habla (ASR) desarrollado por Moravian AI, un ajuste fino de `openai/whisper-large-v3` orientado principalmente al checo, con cobertura secundaria de eslovaco e inglés. Resuelve la transcripción de audio en tiempo real y en lote para lenguas eslavas occidentales de bajos recursos, un nicho donde los Whisper originales rinden peor que en inglés.

Con 1.543.490.560 parámetros (aproximadamente 1,54 mil millones), hereda la arquitectura encoder-decoder transformer de Whisper y una ventana de contexto de 30 segundos por segmento de audio, con 128 tokens de contexto textual en la decodificación. El modelo se distribuye en formatos compatibles con `transformers`, `faster-whisper` (CTranslate2) y `whisper.cpp`, lo que facilita su despliegue en servidores y dispositivos.

Su relevancia radica en que combina un modelo base maduro y ampliamente soportado con un ajuste específico para checo y eslovaco, publicado bajo licencia comercial propietaria y con acceso restringido (gated) en Hugging Face. Está disponible desde el 19 de diciembre de 2026 y es una opción a considerar por equipos que necesiten transcripción de calidad en checo con soporte de herramientas estándar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder-decoder transformer (Whisper) |
| Parametros totales | 1.543.490.560 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 30 segundos de audio por segmento; 128 tokens de contexto textual |
| Tipos de cuantizacion | No disponible (soporta safetensors, CTranslate2 y GGUF mediante whisper.cpp) |
| Idiomas soportados | Checo (cs), eslovaco (sk), inglés (en) |
| Licencia | moravian-ai-commercial (acceso restringido, requiere aceptar condiciones) |
| Formato de pesos | Safetensors, CTranslate2 (faster-whisper), GGUF (whisper.cpp) |

## Arquitectura y entrenamiento

El modelo parte de `openai/whisper-large-v3` y conserva su arquitectura estándar de encoder-decoder transformer: un encoder convolucional + transformer que procesa espectrogramas de audio en ventanas de 30 segundos y un decoder autorregresivo que genera tokens de texto. No se introducen innovaciones arquitectónicas respecto al modelo base; el valor añadido está en el ajuste fino.

El ajuste se realizó sobre una combinación de conjuntos de datos indicados en los metadatos: `ufal/parczech4speech-unsegmented` (checo), `NaiveNeuron/SloPalSpeech` (eslovaco), `espnet/yodas2`, `espnet/yodas`, `google/fleurs`, `facebook/voxpopuli` y `openslr/librispeech_asr`. No se proporciona información sobre el número total de tokens de audio, la composición exacta del dataset ni si se aplicaron técnicas de RLHF o DPO (poco habituales en ASR). Tampoco se detallan hiperparámetros de entrenamiento.

## Capacidades

- Reconocimiento automático del habla en checo, eslovaco e inglés.
- Transcripción en tiempo real y en lote mediante pipelines estándar de `transformers`.
- Compatibilidad con `faster-whisper` (CTranslate2) para inferencia optimizada en CPU y GPU.
- Compatibilidad con `whisper.cpp` para despliegue en dispositivos con recursos limitados.
- Compatibilidad con `vllm` según los tags del repositorio (soporte de inferencia con servidor).
- Endpoints compatibles (`endpoints_compatible`) para despliegue mediante la infraestructura de Hugging Face.
- No se documentan capacidades de traducción explícita, diarización de hablantes, detección de emociones ni marcas de tiempo a nivel de palabra, aunque Whisper las soporta parcialmente de forma nativa.

## Casos de uso

- Transcripción de reuniones y actas en checo: el modelo puede procesar audio de 30 segundos por segmento con `faster-whisper` para generar actas automáticas de reuniones corporativas o institucionales en checo, aprovechando el ajuste específico frente a Whisper original.
- Subtitulado de contenido audiovisual checo y eslovaco: integrado en un pipeline de `whisper.cpp` o CTranslate2, permite generar subtítulos automáticos para vídeos y podcasts con menor tasa de error que el modelo base en estas lenguas.
- Atención al cliente por voz: desplegado con `vllm` o un endpoint compatible, puede transcribir llamadas en checo y eslovaco para su posterior análisis por un LLM de texto, facilitando el enrutamiento y la detección de intenciones.
- Archivado y búsqueda de audio histórico: digitalización de grabaciones institucionales (radio, archivos parlamentarios, entrevistas) con el modelo en modo lote sobre GPU, aprovechando la compatibilidad con CTranslate2 para procesar grandes volúmenes.
- Aplicaciones de accesibilidad: transcripción en tiempo real para personas con discapacidad auditiva en entornos checos y eslovacos, usando `whisper.cpp` en dispositivos locales sin dependencia de la nube.
- Investigación lingüística y sociolingüística: corpus de habla checa y eslovaca transcritos automáticamente para análisis de variación dialectal o de discurso, dado que el modelo ha sido ajustado con datasets como ParCzech y SloPalSpeech.
- Integración en asistentes de voz locales: combinado con un TTS checo, el modelo puede formar parte de un asistente de voz completamente local para dispositivos de automoción o domótica que requieran baja latencia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

No se dispone de métricas como WER (Word Error Rate) o CER (Character Error Rate) sobre Common Voice, FLEURS, ParCzech ni otros conjuntos de evaluación. Tampoco se ofrecen comparativas con Whisper-large-v3 original ni con modelos como SeamlessM4T o modelos ASR especializados en checo.

## Requisitos de hardware

- VRAM estimada para inferencia en FP16: aproximadamente 3,5-4 GB (el modelo ocupa unos 3 GB de pesos en FP16); en CTranslate2 con cuantización int8 puede reducirse a unos 1,5-2 GB.
- GPU recomendadas: A100, H100, L40S para inferencia en producción con alto throughput; RTX 4090, RTX 3090 o RTX 4080 son adecuadas para inferencia en tiempo real.
- Cabe en GPU de consumo: sí, en GPUs con 6 GB o más de VRAM en cuantización int8 (RTX 3060, RTX 4060) y en 4 GB en cuantización int4 con `whisper.cpp` (aunque con menor precisión).
- Opciones de despliegue: `transformers`, `faster-whisper` (CTranslate2), `whisper.cpp`, `vllm`, endpoints compatibles de Hugging Face, y servidores propios.
- Latencia y throughput estimados: no disponibles en la información proporcionada. Como referencia general de Whisper-large-v3, la latencia por segmento de 30 segundos en una RTX 4090 con `faster-whisper` suele ser inferior a 0,5 segundos, pero esto no está confirmado para CzechSpeech-v2-large.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| CzechSpeech-v2-large | 1,54 mil millones | 30 s audio / 128 tokens | cs, sk, en | moravian-ai-commercial (gated) | Hugging Face (acceso restringido) |
| openai/whisper-large-v3 | 1,55 mil millones | 30 s audio / 128 tokens | 99 idiomas | Apache 2.0 | Abierto en Hugging Face |
| Whisper-large-v3-turbo | 809 millones | 30 s audio / 128 tokens | 99 idiomas | Apache 2.0 | Abierto en Hugging Face |
| SeamlessM4T v2 | ~2,3 mil millones | 30 s audio | 100+ idiomas (incluye cs, sk) | CC-BY-NC 4.0 (no comercial) | Abierto en Hugging Face |

La ventaja principal de CzechSpeech-v2-large frente a Whisper-large-v3 es el ajuste específico para checo y eslovaco, que debería traducirse en un WER inferior en estas lenguas, aunque no hay métricas publicadas que lo confirmen. Su desventaja es la licencia comercial propietaria y el acceso restringido, frente a la licencia Apache 2.0 de los modelos de OpenAI.

## Limitaciones y advertencias

- Sesgos conocidos: como todo ASR entrenado con datos de habla mayoritariamente estandarizada, puede mostrar sesgo hacia habla formal y acentos estándar de checo y eslovaco, con peor rendimiento en dialectos regionales o habla con ruido de fondo.
- Riesgo de alucinación: los modelos Whisper tienden a "alucinar" transcripciones en silencios, música o audio de baja calidad; este comportamiento persiste en el ajuste fino salvo que se apliquen técnicas específicas no documentadas.
- Limitaciones de contexto: la ventana de 30 segundos por segmento es una restricción intrínseca de Whisper; audios largos deben segmentarse previamente, y la coherencia entre segmentos no está garantizada.
- Limitaciones de idioma: aunque el modelo base soporta 99 idiomas, el ajuste fino se ha focalizado en cs, sk y en; el rendimiento en otros idiomas puede degradarse respecto al original.
- Restricciones de licencia: la licencia `moravian-ai-commercial` es propietaria y el acceso está restringido (gated), lo que requiere aceptar condiciones en Hugging Face y puede implicar restricciones para uso comercial, redistribución o integración en productos de terceros. Es necesario revisar los términos completos antes de usarlo en producción.
- Advertencias para producción: no hay benchmarks públicos que respalden las mejoras prometidas; conviene evaluar con un conjunto propio antes de sustituir Whisper-large-v3. Además, el tamaño del repositorio (21,9 GB) implica requisitos de almacenamiento y descarga considerables.

## Enlaces

- Hugging Face: https://huggingface.co/moravianai/CzechSpeech-v2-large
- Modelo base: https://huggingface.co/openai/whisper-large-v3
- Dataset ParCzech: https://huggingface.co/datasets/ufal/parczech4speech-unsegmented
- Dataset SloPalSpeech: https://huggingface.co/datasets/NaiveNeuron/SloPalSpeech
- Dataset FLEURS: https://huggingface.co/datasets/google/fleurs
- Dataset VoxPopuli: https://huggingface.co/datasets/facebook/voxpopuli
- Dataset LibriSpeech: https://huggingface.co/datasets/openslr/librispeech_asr
- Dataset YODAS: https://huggingface.co/datasets/espnet/yodas
- Dataset YODAS2: https://huggingface.co/datasets/espnet/yodas2
- Repositorio faster-whisper: https://github.com/SYSTRAN/faster-whisper
- Repositorio whisper.cpp: https://github.com/ggerganov/whisper.cpp
- Repositorio vLLM: https://github.com/vllm-project/vllm
