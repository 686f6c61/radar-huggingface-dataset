# furiosa-ai/Qwen3-ASR-1.7B

## Resumen

Qwen3-ASR-1.7B es un modelo de reconocimiento automático de voz (ASR) desarrollado por Alibaba Qwen que combina un codificador de audio con un decodificador de texto denso Qwen3. El repositorio `furiosa-ai/Qwen3-ASR-1.7B` es una redistribución del modelo upstream `Qwen/Qwen3-ASR-1.7B` que añade un Furiosa Executable Bundle (FXB) para ejecutarlo en aceleradores FuriosaAI RNGD mediante la librería Furiosa-LLM.

El modelo resuelve la transcripción de audio a texto con identificación automática del idioma, e incluye soporte para contexto adicional (por ejemplo, nombres propios presentes en la grabación) mediante el campo `prompt`. Es relevante para equipos que despliegan ASR en infraestructura FuriosaAI, ya que el bundle permite servir el modelo con una API compatible con OpenAI (`/v1/audio/transcriptions`) sin necesidad de recompilar ni adaptar los pesos.

El modelo tiene 2.349.217.408 parámetros en los metadatos del Hub (etiquetado comercialmente como 1.7B), se distribuye en BF16 sin cuantización y ocupa 6,7 GB en el repositorio. La licencia es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Codificador de audio + decodificador de texto denso Qwen3 (`Qwen3ASRForConditionalGeneration`) |
| Parametros totales | 2.349.217.408 (metadatos del Hub; el nombre comercial indica 1.7B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Sin cuantizacion: pesos BF16 con kernels W16A16 (16 bits en pesos y activaciones) |
| Idiomas soportados | Multilingue con identificacion automatica de idioma; lista concreta no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (BF16), mas Furiosa Executable Bundle (FXB) para RNGD |
| Entrada / salida | Audio / Texto |
| Motor de inferencia soportado | Furiosa-LLM (tambien Transformers y vLLM con los pesos upstream) |
| Hardware soportado | FuriosaAI RNGD (1 tarjeta, tensor-parallel de 8 PEs) |
| Tamano del repositorio | 6,7 GB |
| Libreria | furiosa-llm |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura de tipo encoder-decoder para ASR: un codificador de audio procesa la señal de entrada y un decodificador de texto denso basado en Qwen3 genera la transcripción. La clase de implementación es `Qwen3ASRForConditionalGeneration`. No se trata de un modelo MoE ni de una arquitectura híbrida SSM; el decodificador es un transformer denso.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, ni si se aplicaron técnicas de RLHF o DPO, ya que la model card del repositorio de FuriosaAI remite a la model card upstream para esos detalles y no los reproduce. La innovación técnica destacable de este repositorio concreto es la inclusión de un Furiosa Executable Bundle (FXB) que permite ejecutar los pesos BF16 en una sola tarjeta RNGD con tensor-parallel de 8 PEs, exponiendo un endpoint compatible con OpenAI para transcripción de audio.

## Capacidades

- Transcripción de audio a texto (ASR) con salida en formato `json` o `text`.
- Identificación automática del idioma hablado cuando se omite el parámetro `language`.
- Selección explícita de idioma mediante códigos soportados (por ejemplo `en`, `ko`).
- Contexto adicional mediante el campo `prompt` (por ejemplo, nombres propios presentes en la grabación).
- Procesamiento de grabaciones largas: el servidor divide el audio en fragmentos y une las transcripciones en orden.
- Control del límite de salida por fragmento con `max_completion_tokens`.
- API compatible con OpenAI (`/v1/audio/transcriptions`) mediante Furiosa-LLM.
- No soporta streaming de transcripción, marcas de tiempo ni formatos de subtítulos según la model card.
- No se mencionan capacidades de tool calling, agentes, visión ni modo de razonamiento.

## Casos de uso

- Transcripción de reuniones y llamadas: el modelo procesa audio multilingüe con identificación automática de idioma y permite pasar un `prompt` con nombres de participantes para mejorar la precisión en entidades concretas.
- Subtitulado offline de contenido audiovisual: aunque no genera marcas de tiempo, la salida en texto plano (`response_format=text`) sirve como base para pipelines de post-procesado que segmenten y alineen el texto.
- Atención al cliente con grabaciones: integración en un backend que envíe ficheros de audio al endpoint `/v1/audio/transcriptions` y almacene la transcripción para análisis de calidad o búsqueda.
- Documentación clínica o legal dictada: el campo `prompt` permite inyectar terminología específica del dominio para reducir errores en nombres y jerga.
- Análisis de contenido en plataformas de audio: transcripción por lotes de pódcast o emisiones para indexación y búsqueda full-text.
- Despliegue en infraestructura FuriosaAI: equipos con tarjetas RNGD pueden servir el modelo con una sola tarjeta y una API compatible con OpenAI, sin adaptar los pesos.
- Procesamiento de grabaciones largas: el servidor fragmenta el audio automáticamente, lo que permite transcribir entrevistas o conferencias extensas con un límite de salida controlado por fragmento.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; los pesos BF16 suman aproximadamente 4,7 GB (2.349.217.408 parámetros × 2 bytes), a lo que hay que añadir el codificador de audio y las cachés de activación.
- GPU recomendadas: FuriosaAI RNGD es el hardware objetivo del bundle FXB (1 tarjeta, tensor-parallel de 8 PEs). Para los pesos upstream, la model card remite a Transformers y vLLM, pero no detalla GPUs concretas.
- Compatibilidad con GPU de consumo: no disponible en la información proporcionada.
- Opciones de despliegue: Furiosa-LLM (`furiosa-llm serve Qwen/Qwen3-ASR-1.7B`), Transformers y vLLM con los pesos upstream.
- Requisitos del servidor: instalar `furiosa-llm[audio]` y las librerías compartidas de FFmpeg.
- Límite de subida: 25 MiB por defecto, configurable hasta 50 MiB con `--max-audio-upload-size-mb`.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de especificaciones detalladas de modelos comparables en la información proporcionada. La comparación se limita a características estructurales conocidas:

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| furiosa-ai/Qwen3-ASR-1.7B | 2.349.217.408 | no disponible | Apache 2.0 | Bundle FXB para RNGD; API OpenAI en Furiosa-LLM |
| Qwen/Qwen3-ASR-1.7B (upstream) | no disponible en esta ficha | no disponible | Apache 2.0 | Pesos originales; soporte Transformers y vLLM |
| Alternativas de ASR open source | no disponible | no disponible | no disponible | No se han proporcionado datos comparables |

## Limitaciones y advertencias

- No soporta streaming de transcripción, marcas de tiempo ni formatos de subtítulos según la model card; solo devuelve transcripciones completas en `json` o `text`.
- El límite de tamaño de subida es de 25 MiB por defecto (ampliable a 50 MiB); ficheros mayores requieren configuración adicional.
- El bundle FXB está orientado a FuriosaAI RNGD; para otros hardwares hay que usar los pesos upstream con Transformers o vLLM.
- La lista concreta de idiomas soportados no está disponible en la información proporcionada.
- No se han publicado benchmarks en la información disponible, por lo que no es posible evaluar la precisión frente a alternativas.
- Riesgo de alucinación en pasajes de audio con ruido o solapamiento de voces: no disponible como dato cuantificado, pero es un riesgo inherente a los modelos ASR.
- Sesgos conocidos: no disponible.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene revisar las condiciones del modelo upstream y de Furiosa-LLM.
- El repositorio tiene 111 descargas y 0 likes en el momento de la consulta, lo que indica una adopción muy limitada y poca validación comunitaria.
- La fecha de creación del repositorio (2026-12-06) y la de actualización (2026-12-19) son posteriores a la fecha habitual de consulta; verificar la vigencia de los enlaces.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/furiosa-ai/Qwen3-ASR-1.7B
- Modelo upstream: https://huggingface.co/Qwen/Qwen3-ASR-1.7B
- FuriosaAI: https://furiosa.ai
- Documentación de Furiosa-LLM: https://developer.furiosa.ai/latest/en/furiosa_llm/intro.html
- Instalación de Furiosa-LLM: https://developer.furiosa.ai/latest/en/get_started/furiosa_llm.html#installing-furiosa-llm
- Transcripción de audio en Furiosa-LLM: https://developer.furiosa.ai/latest/en/furiosa_llm/furiosa-llm-serve.html#transcription
- Referencia del servidor Furiosa-LLM: https://developer.furiosa.ai/latest/en/furiosa_llm/furiosa-llm-serve.html
