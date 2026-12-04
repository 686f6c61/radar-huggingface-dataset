# mkvn/NM-Arabic

## Resumen

NM-Arabic es un modelo de la familia Qwen3.5 publicado por el usuario mkvn en Hugging Face, especializado en extraccion de texto arabe a partir de imagenes de documentos (OCR). Se distribuye como un modelo multimodal de tipo image-text-to-text construido sobre la libreria transformers, con pesos en formato safetensors y una licencia Apache 2.0 que permite uso comercial sin restricciones adicionales.

El modelo cuenta con aproximadamente 4.750 millones de parametros totales segun los datos de safetensors, lo que lo situa en la gama media de modelos multimodales y lo hace desplegable en GPUs de consumo con cuantizacion adecuada. Su unico idioma declarado es el arabe, lo que refleja una especializacion deliberada en lugar de un modelo multilingue generico.

La relevancia de este modelo radica en la escasez de soluciones OCR especializadas en arabe con licencias permisivas y tamanos manejables. La mayor parte de los sistemas OCR arabes de calidad son propietarios o requieren infraestructura pesada, por lo que un modelo de 4,7 mil millones de parametros con licencia Apache 2.0 y arquitectura Qwen3.5 resulta atractivo para digitalizacion de archivos, pipelines documentales y proyectos de investigacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3.5 (transformer multimodal image-text-to-text) |
| Parametros totales | 4.754.234.880 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; cuantizaciones GGUF/AWQ no confirmadas) |
| Idiomas soportados | arabe (ar) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |
| Tamano del repositorio | 9,8 GB |
| Pipeline | image-text-to-text |
| Libreria | transformers |

## Arquitectura y entrenamiento

El modelo se basa en la arquitectura Qwen3.5, una familia de transformers multimodales que combina un codificador visual con un decodificador de lenguaje para tareas image-text-to-text. Con 4.754.234.880 parametros totales y un repositorio de 9,8 GB, la relacion entre numero de parametros y tamano en disco es coherente con pesos en precision de 16 bits (bf16/fp16), sin indicios de mezcla de expertos.

No se dispone de informacion sobre el volumen de datos de entrenamiento, la composicion del dataset, el uso de RLHF o DPO, ni innovaciones tecnicas especificas como decodificacion especulativa o atencion lineal. La model card unicamente describe el proposito del modelo como extraccion de texto arabe de imagenes de documentos, sin detallar el proceso de entrenamiento ni el corpus utilizado. Tampoco se especifica si el modelo parte de un checkpoint preentrenado de Qwen3.5 ajustado mediante fine-tuning supervisado o si se entreno desde cero.

## Capacidades

- Extraccion de texto arabe (OCR) a partir de imagenes de documentos, segun la descripcion del autor.
- Procesamiento image-text-to-text: acepta imagenes como entrada y genera texto como salida.
- Generacion de texto conversacional (tag conversational en Hugging Face).
- Compatibilidad con endpoints de inferencia (tag endpoints_compatible).
- Soporte del idioma arabe como unico idioma declarado.
- No se documentan capacidades de tool calling, function calling, razonamiento multi-paso, agentes, vision general mas alla de OCR, audio ni modo thinking.

## Casos de uso

- Digitalizacion de archivos administrativos arabes: el modelo puede procesar imagenes escaneadas de documentos oficiales y extraer el texto para su indexacion en sistemas de gestion documental, aprovechando su especializacion en escritura arabe.
- Extraccion de datos de facturas y recibos: integrado en un pipeline de ingesta, convierte imagenes de facturas arabes en texto estructurado que alimenta sistemas contables o ERP.
- Procesamiento de prensa historica: digitalizacion de periodicos y revistas en arabe para construir corpus consultables, con la ventaja de una licencia Apache 2.0 que permite redistribuir los resultados sin restricciones.
- Automatizacion de entrada de datos en entornos sanitarios o legales: transcripcion de formularios manuscritos o impresos en arabe hacia bases de datos, reduciendo la introduccion manual.
- Accesibilidad documental: conversion de documentos escaneados en arabe a texto legible por sintetizadores de voz o lectores de pantalla, gracias a la salida de texto del modelo.
- Investigacion en PLN arabe: generacion de corpus OCR anotados para entrenar o evaluar otros modelos de procesamiento del lenguaje natural en arabe, aprovechando que la licencia permisiva facilita la publicacion de derivados.
- Digitalizacion de bibliotecas y archivos academicos: procesamiento por lotes de colecciones de libros arabes escaneados, con despliegue en GPUs de consumo mediante cuantizacion si se confirma soporte GGUF.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16/fp16: aproximadamente 9,5-10 GB solo para pesos, mas memoria para el codificador visual, activaciones y cache KV; en la practica se recomienda un minimo de 16 GB de VRAM.
- VRAM estimada con cuantizacion de 8 bits: en torno a 5-6 GB para pesos, viable en GPUs de 8-12 GB.
- VRAM estimada con cuantizacion de 4 bits: en torno a 3-4 GB para pesos, aunque no se confirma la disponibilidad de pesos GGUF o AWQ en el repositorio.
- GPUs recomendadas: A100 40/80 GB o H100 para despliegue de alta concurrencia; RTX 4090 (24 GB) o RTX 3090 (24 GB) para inferencia en bf16 sin problemas; RTX 4080/4070 Ti (16 GB) y RTX 4060 Ti (16 GB) para bf16 ajustado o cuantizacion.
- Cabe en GPU de consumo: si, en tarjetas con 12-16 GB o mas, especialmente con cuantizacion.
- Opciones de despliegue: transformers (soporte nativo declarado), ademas de vLLM, TGI o llama.cpp si se generan conversiones compatibles; no se confirma soporte directo de Ollama.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Enfoque |
|---|---|---|---|---|---|
| NM-Arabic (mkvn) | 4,75 B | no disponible | arabe | Apache 2.0 | OCR arabe multimodal |
| Qwen2.5-VL-3B | 3 B | 32k (tipico en la familia) | multilingue | Apache 2.0 | Vision-lenguaje general |
| Qwen2.5-VL-7B | 7 B | 32k (tipico en la familia) | multilingue | Apache 2.0 | Vision-lenguaje general |
| Tesseract (OCR clasico) | no aplica | no aplica | multilingue | Apache 2.0 | OCR tradicional |

La comparacion con modelos de la familia Qwen2.5-VL es orientativa: se trata de alternativas multimodales de tamano similar con licencia Apache 2.0, pero no se dispone de datos de rendimiento de NM-Arabic que permitan una comparacion cuantitativa. Tesseract representa la alternativa clasica de OCR, mas ligera pero sin capacidades de comprension contextual. No se dispone de datos de benchmarks para establecer una comparacion de rendimiento fiable.

## Limitaciones y advertencias

- Modelo con solo 4 descargas y 0 likes en el momento de la consulta: no hay evidencia de uso en produccion ni validacion por parte de la comunidad.
- La model card es extremadamente escasa: no documenta datos de entrenamiento, evaluacion, limitaciones ni sesgos conocidos.
- Especializado exclusivamente en arabe: no se debe esperar buen rendimiento en otros idiomas o alfabetos.
- Riesgo de alucinacion en la transcripcion: como modelo generativo, puede producir texto plausible pero incorrecto en documentos con baja calidad de imagen, caligrafia dificil o ruido.
- No se especifica la longitud de contexto, lo que impide planificar el procesamiento de documentos de varias paginas sin pruebas previas.
- No se confirma la disponibilidad de cuantizaciones GGUF o AWQ, lo que puede limitar el despliegue en hardware modesto.
- Aunque la licencia Apache 2.0 permite uso comercial, la ausencia de evaluacion independiente hace recomendable validar el modelo con un conjunto propio de documentos antes de integrarlo en produccion.
- El tag qwen3_5 sugiere una base Qwen3.5, pero no se detalla la relacion exacta con el modelo original ni las condiciones de su entrenamiento.

## Enlaces

- Hugging Face: https://huggingface.co/mkvn/NM-Arabic
- No se han encontrado otros enlaces (papers, blogs, repositorios o demos) en la informacion disponible.
