# furiosa-ai/Qwen3-ASR-1.7B

## Resumen

Qwen3-ASR-1.7B es un modelo de reconocimiento automatico del habla (ASR) desarrollado originalmente por el equipo Qwen y empaquetado en este repositorio por FuriosaAI. Combina un codificador de audio con un decodificador de texto denso Qwen3 bajo la clase `Qwen3ASRForConditionalGeneration`, lo que permite transcribir audio a texto en multiples idiomas e identificar automaticamente el idioma hablado. El modelo resuelve el problema de la transcripcion automatica multilingue con un unico modelo de aproximadamente 2.350 millones de parametros.

Este repositorio concreto (`furiosa-ai/Qwen3-ASR-1.7B`) no contiene unicamente los pesos originales, sino que anade un Furiosa Executable Bundle (FXB) para ejecutar el modelo sobre aceleradores FuriosaAI RNGD mediante la libreria Furiosa-LLM. Los pesos de origen tambien funcionan con Transformers y vLLM del proyecto original. Es relevante para quienes despliegan ASR en hardware Furiosa o necesitan una alternativa de inferencia con backend propio.

El modelo se distribuye bajo licencia Apache 2.0, con pesos en BF16 sin cuantizar (W16A16) y un tamano de repositorio de 5,2 GB. La estrategia de paralelismo utiliza tensor-parallel de 8 PEs, que corresponde a una unica tarjeta RNGD.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Codificador de audio + decodificador de texto denso Qwen3 (`Qwen3ASRForConditionalGeneration`) |
| Parametros totales | 2.349.217.408 (aproximadamente 2,35 mil millones) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Sin cuantizacion; pesos BF16 con kernels de 16 bits (W16A16) |
| Idiomas soportados | Multilingue con identificacion automatica de idioma (lista concreta no disponible) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (con Furiosa Executable Bundle, FXB) |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura de tipo audio-encoder + text-decoder: un codificador procesa la senal de audio y un decodificador de texto denso basado en Qwen3 genera la transcripcion. La clase de implementacion es `Qwen3ASRForConditionalGeneration`, orientada a generacion condicional audio-a-texto. El modelo es denso (no emplea mezcla de expertos), con aproximadamente 2.350 millones de parametros totales.

No se dispone en la informacion proporcionada de detalles sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de RLHF o DPO. Tampoco se documentan innovaciones tecnicas especificas mas alla de la combinacion encoder-decoder y el soporte de identificacion automatica de idioma. El empaquetado de FuriosaAI anade un FXB optimizado para RNGD con kernels W16A16 y paralelismo de tensor de 8 PEs.

## Capacidades

- Transcripcion automatica de voz a texto (ASR) a partir de entrada de audio.
- Identificacion automatica del idioma hablado cuando no se especifica uno.
- Soporte multilingue de transcripcion (idiomas concretos no detallados en la informacion disponible).
- Seleccion explicita de idioma mediante codigos (por ejemplo `en`, `ko`).
- Aceptacion de un campo `prompt` para aportar contexto, como nombres propios presentes en la grabacion.
- Procesamiento de grabaciones largas: el servidor divide el audio en fragmentos y une las transcripciones en orden.
- Salida en formatos `json` (campo `text`) o `text` plano.
- Endpoint compatible con la API de OpenAI (`/v1/audio/transcriptions`).
- No soporta tool calling, agentes, vision ni audio de salida; es un modelo especifico de ASR.

## Casos de uso

- Transcripcion de reuniones y actas: el modelo convierte grabaciones de audio en texto, y el campo `prompt` permite introducir nombres de participantes para mejorar la fidelidad de nombres propios.
- Subtitulado de contenido audiovisual: aunque el backend Furiosa-LLM no genera marcas de tiempo ni formatos de subtitulo, la transcripcion en texto plano sirve como base para pipelines de subtitulado posteriores.
- Atencion al cliente basada en voz: integrado tras un servicio de telefonia, transcribe las llamadas para su analisis o registro, apoyandose en la identificacion automatica de idioma.
- Documentacion clinica o legal por dictado: transcripcion de notas de voz con contexto aportado via `prompt` para terminos especializados y nombres.
- Analisis de medios y monitorizacion: procesamiento por lotes de grabaciones largas (con division en fragmentos y union ordenada) para indexar o buscar contenido hablado.
- Investigacion linguistica y multilingue: transcripcion de corpus en varios idiomas con deteccion automatica del idioma hablado.
- Despliegue en hardware Furiosa: ejecucion en una tarjeta RNGD mediante `furiosa-llm serve` para entornos que ya operan con aceleradores FuriosaAI.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria estimada: pesos BF16 de aproximadamente 2,35 mil millones de parametros, con un repositorio de 5,2 GB; la memoria necesaria para inferencia no se detalla en la informacion proporcionada.
- GPU/acelerador recomendado: una tarjeta FuriosaAI RNGD (tensor-parallel de 8 PEs, 8 PEs por tarjeta).
- Compatibilidad con GPU de consumo: no disponible en la informacion proporcionada. Los pesos de origen pueden ejecutarse con Transformers y vLLM segun la model card del proyecto original.
- Opciones de despliegue: Furiosa-LLM (`furiosa-llm serve`, con extra `furiosa-llm[audio]` y librerias FFmpeg); backend Transformers y vLLM para los pesos originales.
- Tamano maximo de subida de audio: 25 MiB por defecto, ampliable a 50 MiB con `--max-audio-upload-size-mb 50`.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye datos de rendimiento ni especificaciones de modelos comparables de la misma categoria.

## Limitaciones y advertencias

- El backend Furiosa-LLM no soporta transcripcion en streaming, marcas de tiempo ni formatos de subtitulo; solo devuelve transcripciones completas en `json` o `text`.
- El contexto disponible del modelo puede imponer un limite menor que el valor de `max_completion_tokens` por fragmento; si un fragmento alcanza su limite, la respuesta incluye solo el texto generado hasta ese punto.
- El limite de tamano de subida de audio es de 25 MiB por defecto (50 MiB si se configura), lo que puede requerir trocear grabaciones muy largas.
- No se detalla la lista concreta de idiomas soportados ni su calidad por idioma.
- Riesgo de alucinacion y errores de transcripcion en audio con ruido, acentos o terminologia especializada; el uso de `prompt` mitiga parcialmente los nombres propios.
- Sesgos conocidos: no documentados en la informacion disponible.
- Licencia Apache 2.0, que permite uso comercial; conviene verificar las condiciones del modelo original Qwen/Qwen3-ASR-1.7B para produccion.
- El repositorio esta orientado especificamente a hardware FuriosaAI RNGD; para otros entornos debe usarse la version upstream.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/furiosa-ai/Qwen3-ASR-1.7B
- Modelo original: https://huggingface.co/Qwen/Qwen3-ASR-1.7B
- Documentacion de Furiosa-LLM (instalacion): https://developer.furiosa.ai/latest/en/get_started/furiosa_llm.html#installing-furiosa-llm
- Documentacion de transcripcion de audio (Furiosa-LLM): https://developer.furiosa.ai/latest/en/furiosa_llm/furiosa-llm-serve.html#transcription
- Referencia del servidor Furiosa-LLM: https://developer.furiosa.ai/latest/en/furiosa_llm/furiosa-llm-serve.html
- Introduccion a Furiosa-LLM: https://developer.furiosa.ai/latest/en/furiosa_llm/intro.html
- Sitio de FuriosaAI: https://furiosa.ai
