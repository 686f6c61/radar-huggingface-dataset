# CohereLabs/cohere-transcribe-2.0-vllm

## Resumen

Cohere Transcribe 2.0 es un modelo de reconocimiento automático del habla (ASR) desarrollado por Cohere Labs, publicado bajo licencia Apache 2.0. El repositorio `CohereLabs/cohere-transcribe-2.0-vllm` contiene exactamente los mismos pesos que el modelo base `CohereLabs/cohere-transcribe-2.0`, pero reempaquetados en el formato que vLLM lee directamente, lo que permite servirlo como endpoint compatible con la API de OpenAI (`/v1/audio/transcriptions`) sin necesidad de conversión adicional.

El modelo resuelve dos tareas principales: transcripción de audio a texto y generación de marcas temporales a nivel de palabra (word timestamps), lo que lo hace útil para subtitulado, alineación de transcripciones y análisis de audio. Soporta 14 idiomas (árabe, alemán, griego, inglés, español, francés, italiano, japonés, coreano, neerlandés, polaco, portugués, vietnamita y chino) y cuenta con 2.147.302.279 parámetros totales en formato safetensors, con un repositorio de 4,3 GB.

Su relevancia actual radica en la combinación de licencia permisiva (Apache 2.0), soporte multilingüe amplio, timestamps por palabra y un empaquetado nativo para vLLM con flags de servidor ya ajustados para alto throughput (hasta 1.024 secuencias concurrentes, kernels C para RMSNorm/RoPE/SiLU, CUDA graphs hasta batch 1.024). Esto lo posiciona como una opción práctica para despliegues de producción en infraestructura propia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (etiqueta de pipeline `cohere_asr_v2`; detalles en la model card del modelo base) |
| Parametros totales | 2.147.302.279 (~2,15 mil millones) |
| Parametros activos | no aplica (no se indica que sea MoE) |
| Longitud de contexto | no disponible (el servidor configura `--max-num-batched-tokens 16384` por paso de decodificación) |
| Tipos de cuantizacion | no disponible (el repositorio contiene pesos safetensors; `base_model_relation: quantized` en los metadatos) |
| Idiomas soportados | ar, de, el, en, es, fr, it, ja, ko, nl, pl, pt, vi, zh (14 idiomas) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (empaquetado para vLLM) |

## Arquitectura y entrenamiento

No se dispone de detalles sobre la arquitectura interna (tipo de transformer, encoder/decoder, mecanismo de atención) ni sobre el proceso de entrenamiento (número de tokens, composición del dataset, uso de RLHF/DPO) en la información proporcionada. La model card de este repositorio remite explícitamente a `CohereLabs/cohere-transcribe-2.0` para la arquitectura completa, el informe técnico y los resultados de benchmarks.

Lo que sí se conoce es el empaquetado para inferencia: los pesos están en formato safetensors con layout compatible con vLLM, y la configuración de servidor recomendada activa el runner v2 de vLLM (`VLLM_USE_V2_MODEL_RUNNER=1`), tres workers de preprocesado de audio, kernels C nativos para RMSNorm, RoPE y SiLU-and-mul, y captura de CUDA graphs para tamaños de batch discretos hasta 1.024. Estos detalles indican un diseño orientado a decodificación de audio de alta concurrencia, pero no revelan la topología del modelo.

## Capacidades

- Transcripción de audio a texto en 14 idiomas (ar, de, el, en, es, fr, it, ja, ko, nl, pl, pt, vi, zh).
- Generación de marcas temporales a nivel de palabra mediante `response_format=verbose_json` y `timestamp_granularities[]=word`.
- Endpoint compatible con la API de OpenAI (`/v1/audio/transcriptions`), lo que facilita la integración con clientes existentes.
- Procesamiento de audio de larga duración: el servidor admite `VLLM_MAX_AUDIO_DECODE_DURATION_S=4000` (hasta ~66 minutos por clip) y archivos de hasta 700 MB (`VLLM_MAX_AUDIO_CLIP_FILESIZE_MB=700`).
- Servido de alta concurrencia: hasta 1.024 secuencias simultáneas y 16.384 tokens por paso de decodificación.
- Selección de idioma explícita por petición mediante el parámetro `language`.
- No se documentan en la información disponible capacidades de tool calling, razonamiento multi-paso, visión, audio de salida ni modo de pensamiento (etiquetas think).

## Casos de uso

- Subtitulado automático multilingüe: el modelo genera transcripciones con timestamps por palabra, lo que permite construir ficheros SRT/VTT alineados directamente sin post-procesado de alineación forzada. Adecuado para plataformas de vídeo que necesitan subtítulos en varios de los 14 idiomas soportados.
- Actas y notas de reuniones: con la ventana de audio configurable hasta ~66 minutos por clip, se puede transcribir una reunión completa en una sola petición y usar los timestamps para atribuir intervenciones a momentos concretos.
- Atención al cliente y centros de contacto: el endpoint OpenAI-compatible permite integrar la transcripción en pipelines existentes de análisis de llamadas; la configuración de vLLM con 1.024 secuencias concurrentes está pensada para picos de volumen.
- Búsqueda y indexación de archivos de audio: transcripciones con timestamps por palabra permiten indexar podcasts o archivos de radio y ofrecer búsqueda con salto al minuto exacto.
- Accesibilidad: generación de subtítulos para contenido educativo o institucional en español, inglés, francés, alemán y otros idiomas europeos cubiertos, con licencia Apache 2.0 que permite uso comercial sin restricciones de atribución adicionales.
- Análisis de contenido audiovisual a escala: el despliegue con vLLM y CUDA graphs hasta batch 1.024 permite procesar lotes grandes de clips cortos en una sola GPU con throughput alto, adecuado para moderación o catalogación de archivos.
- Transcripción de reuniones técnicas y documentación: el soporte de japonés, coreano y chino lo hace útil para equipos distribuidos en Asia Oriental y Europa.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card de este repositorio remite al modelo base `CohereLabs/cohere-transcribe-2.0` para los resultados de benchmarks y el informe técnico.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita. Con ~2,15 mil millones de parámetros en safetensors (4,3 GB de repositorio), los pesos en precisión nativa requieren del orden de 4-5 GB; el servidor vLLM reserva además memoria para KV cache y CUDA graphs (configuración recomendada: `--gpu-memory-utilization 0.9`).
- GPU recomendadas: no se especifican en la información disponible. La configuración de referencia usa `--gpus all` en Docker y activa CUDA graphs, lo que implica GPU NVIDIA con soporte CUDA.
- Cabe en GPU de consumo: probable por tamaño de pesos, pero no confirmado en la información disponible; la configuración de vLLM con 1.024 secuencias concurrentes y 0,9 de utilización de memoria está orientada a GPU de datacenter.
- Opciones de despliegue: vLLM mediante la imagen Docker `vllm/vllm-openai:cohere-asr-v2` (método documentado). No se documentan en la información disponible despliegues con llama.cpp, Ollama o TGI.
- Latencia y throughput estimados: no disponibles. La configuración de servidor está ajustada para throughput (1.024 secuencias, 3 workers de preprocesado, kernels C, CUDA graphs hasta batch 1.024), pero no se publican cifras de latencia ni de tokens por segundo.

## Comparativa con modelos similares

No se dispone en la información proporcionada de datos de rendimiento ni de especificaciones de modelos comparables (por ejemplo, Whisper large-v3 u otros ASR multilingües) que permitan una comparación rigurosa. La model card remite al modelo base para benchmarks, pero esos datos no están incluidos en el material disponible.

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato vLLM nativo |
|---|---|---|---|---|---|
| Cohere Transcribe 2.0 (este repo) | ~2,15 mil M | no disponible | 14 | Apache 2.0 | Si |
| Alternativas ASR multilingues | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- No se documentan en la información disponible sesgos conocidos del modelo; al ser un modelo ASR, es esperable que herede sesgos de los datos de entrenamiento (acentos, dialectos, calidad de audio), pero no hay confirmación explícita.
- Riesgo de alucinación en transcripción: no cuantificado en la información disponible; en modelos ASR es un riesgo relevante en audio con ruido, solapamiento de hablantes o silencios largos.
- Cobertura limitada a 14 idiomas; no se garantiza calidad en idiomas fuera de esa lista ni en variantes dialectales específicas.
- La licencia Apache 2.0 permite uso comercial, pero se recomienda revisar la model card del modelo base para condiciones adicionales de uso responsable.
- El repositorio está empaquetado específicamente para vLLM; usarlo con `transformers` u otros runtimes requiere acudir al modelo base `CohereLabs/cohere-transcribe-2.0`.
- La configuración de servidor recomendada asume GPU NVIDIA con CUDA y suficiente VRAM para 1.024 secuencias concurrentes; reducir los flags a los valores por defecto de vLLM es posible pero cambia el perfil de rendimiento.
- El modelo tiene pocas descargas (6) y 0 likes en el momento de la consulta, lo que sugiere un despliegue reciente y poca validación comunitaria independiente.

## Enlaces

- Repositorio Hugging Face (este modelo): https://huggingface.co/CohereLabs/cohere-transcribe-2.0-vllm
- Modelo base: https://huggingface.co/CohereLabs/cohere-transcribe-2.0
- Contacto del autor: labs@cohere.com
- Imagen Docker de vLLM para Cohere ASR: `vllm/vllm-openai:cohere-asr-v2`
- Informe técnico y benchmarks: no disponible en la información proporcionada (referenciados en la model card del modelo base)
