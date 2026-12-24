# Cflooooooooo/nsfwvision-v5_qwen3.5-9b-gguf

## Resumen

nsfwvision-v5_qwen3.5-9b-gguf es una cuantizacion en formato GGUF de un ajuste fino (SFT) del modelo nsfwvision-v5, derivado a su vez de nsfwvision-v4 de GitMylo, que a su vez parte de Qwen 3.5 de 9B parametros. Lo publica el usuario Cflooooooooo en Hugging Face bajo licencia Apache 2.0. El modelo esta pensado como un asistente conversacional especializado en tareas de vision (el nombre "nsfwvision" sugiere clasificacion o analisis de imagenes con contenido NSFW), aunque la model card no detalla las capacidades de vision ni el dataset de entrenamiento.

El entrenamiento se realizo con LLaMA-Factory y el autor documenta que se interrumpio prematuramente (a 2/3 del total) por problemas de infraestructura en RunPod, lo que puede implicar un modelo no completamente convergido. El repositorio pesa 40,5 GB y contiene pesos GGUF de un modelo de aproximadamente 8.953.803.264 parametros. Es relevante para desarrolladores que busquen un modelo pequeño-mediano cuantizado en GGUF con licencia permisiva para despliegue local.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivado de Qwen 3.5 9B, no disponible el detalle exacto) |
| Parametros totales | 8.953.803.264 (aproximadamente 9B) |
| Parametros activos | no disponible (no parece MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF (varios niveles disponibles en el repo, no especificados) |
| Idiomas soportados | no disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (los pesos originales en safetensors estan en el repo enlazado) |

## Arquitectura y entrenamiento

El modelo es un ajuste fino supervisado (SFT) realizado con LLaMA-Factory sobre nsfwvision-v4_qwen3.5-9b-PRE-RESET-MERGE de GitMylo. Se continuo el entrenamiento durante 1000 pasos con batch efectivo de 16, aunque el autor indica que se detuvo al 2/3 del total por problemas de rendimiento y coste en el proveedor de cloud. No se especifica la composicion del dataset, el numero de tokens de entrenamiento ni si se aplicaron tecnicas de RLHF o DPO.

La arquitectura base corresponde a Qwen 3.5 de 9B parametros (transformers), pero no hay detalle adicional sobre innovaciones tecnicas (atencion lineal, decodificacion especulativa, etc.). El hecho de que el entrenamiento estuviera incompleto es un caveat importante: el modelo puede presentar degradacion en tareas o dominios no cubiertos adecuadamente antes de la interrupcion.

## Capacidades

- Generacion de texto y conversacion multi-turno (etiquetado como "conversational").
- Analisis o clasificacion de imagenes con contenido sensible (NSFW), segun el nombre del modelo; la model card no detalla mas.
- Compatible con la API de transformers y con endpoints compatibles.
- Uso como modelo cuantizado GGUF para inferencia local.
- Capacidades multilingues: no confirmadas (idiomas no disponibles).
- Soporte de tool calling / agentes: no confirmado en la informacion proporcionada.
- Modo "thinking" o razonamiento explicito: no confirmado.

## Casos de uso

- **Moderacion de contenido en comunidades online**: clasificar imagenes subidas por usuarios para detectar contenido NSFW antes de su publicacion, integrandolo en un pipeline de moderacion con inferencia local.
- **Analisis de imagenes en aplicaciones de vision por computadora**: usar el modelo como componente de clasificacion o etiquetado de imagenes en herramientas ofimaticas o aplicaciones de gestion de medios.
- **Sandbox personal de pruebas de IA**: servir el GGUF con llama.cpp/Ollama en una workstation para experimentar con clasificacion de contenido sensible sin enviar datos a la nube.
- **Investigacion sobre sesgos y seguridad**: emplear el modelo como objeto de estudio para analizar como responde a prompts sensibles y como se comporta tras un SFT parcial.
- **Prototipado rapido de asistentes conversacionales**: integrar el modelo como chatbot local en demos o pruebas internas, aprovechando la licencia Apache 2.0 para redistribucion.
- **Generacion de descripciones de contenido**: etiquetado automatico de imagenes para bases de datos internas de medios, con revision humana posterior.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- **VRAM estimada**: para un modelo de ~9B parametros en GGUF, las cuantizaciones tipicas requieren aproximadamente:
  - Q4_K_M: ~5-6 GB de VRAM
  - Q5_K_M: ~6-7 GB
  - Q8_0: ~9-10 GB
  - FP16 (original): ~18 GB
- **GPU recomendadas**: RTX 3090/4090 (24 GB) para FP16 o cuantizaciones altas; RTX 3060 12 GB o RTX 4070 para Q4/Q5; A100 o H100 para despliegue en produccion de alta concurrencia.
- **Consumer GPU**: si, cabe en GPUs consumer con 12 GB o mas usando cuantizaciones Q4_K_M o Q5_K_M.
- **Opciones de despliegue**: llama.cpp, Ollama, vLLM (con soporte GGUF), text-generation-webui. La etiqueta "endpoints_compatible" sugiere compatibilidad con la API de transformers.
- **Latencia y throughput**: no disponibles. El autor menciona velocidades de entrenamiento (500-200 tokens/s) pero no datos de inferencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| nsfwvision-v5_qwen3.5-9b-gguf | ~9B | no disponible | Apache 2.0 | GGUF, SFT interrumpido al 2/3 |
| nsfwvision-v5_qwen3.5-9b-sft (safetensors) | ~9B | no disponible | Apache 2.0 | Pesos originales del mismo SFT |
| nsfwvision-v4_qwen3.5-9b-PRE-RESET-MERGE | ~9B | no disponible | no disponible | Modelo base del que parte v5 |
| Qwen 3.5 9B (base) | ~9B | no disponible | no disponible | Modelo fundacional |

## Limitaciones y advertencias

- Entrenamiento incompleto (2/3 del total): el modelo no ha convergido completamente y puede mostrar degradacion en tareas o idiomas no vistos durante el SFT.
- Sin informacion sobre el dataset de entrenamiento ni sobre posibles sesgos.
- Riesgo de alucinacion: al ser un modelo de ~9B y con SFT parcial, puede generar respuestas incorrectas o incoherentes.
- Idiomas soportados no confirmados: no hay garantia de buen rendimiento fuera del idioma de entrenamiento (probablemente ingles).
- El modelo esta orientado a contenido sensible/NSFW: revisar politicas de uso en produccion y cumplimiento legal en la jurisdiccion de despliegue.
- Licencia Apache 2.0: permisiva, permite uso comercial, pero el autor no ofrece garantias sobre el modelo.
- Repositorio con 0 descargas y 0 likes: sin validacion comunitaria; usar con precaucion en produccion.
- Compatibilidad con transformers/llama.cpp: en principio compatible por formato GGUF, pero sin pruebas publicadas.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Cflooooooooo/nsfwvision-v5_qwen3.5-9b-gguf
- Safetensors original: https://huggingface.co/GitMylo/nsfwvision-v5_qwen3.5-9b-sft
- Modelo base v4: https://huggingface.co/GitMylo/nsfwvision-v4_qwen3.5-9b-PRE-RESET-MERGE
- LLaMA-Factory: no se proporciona enlace pero es la herramienta de entrenamiento mencionada.
