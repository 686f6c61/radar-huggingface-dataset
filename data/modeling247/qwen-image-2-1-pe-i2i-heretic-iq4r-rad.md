# modeling247/Qwen-Image-2.1-PE-I2I-Heretic-IQ4R-RAD

## Resumen

Qwen-Image-2.1-PE-I2I-Heretic-IQ4R-RAD es una cuantización de 4 bits del modelo Qwen-Image-2.1-PE-I2I-Heretic, un reescritor de prompts de edición de imagen derivado del modelo oficial Qwen-Image-2.1-PE-I2I de Alibaba Qwen. El modelo original toma una imagen de referencia y una instrucción breve de edición ("haz que el cielo sea un atardecer") y la reescribe como un caption de edición largo y preciso que especifica qué debe cambiar y qué debe permanecer. Este checkpoint concreto ha sido convertido por el usuario modeling247 desde los pesos bf16 de Hugging Face a un contenedor `.rad` del motor radiance, con cuantización GPTQ IQ4R (`w8a8_fwht128`).

La relevancia de esta ficha es doble: documenta un caso práctico de cuantización de un modelo de reescritura de prompts para pipelines de edición de imagen, y muestra un patrón de despliegue en el que un modelo pequeño (7,03 GiB) convive en una sola GPU con el generador de imagen de mayor tamaño (28,78 GiB) mediante grupos exclusivos y park/restore en RAM del host. El modelo es un chat model con razonamiento (thinking mode) que responde con un objeto JSON que contiene el prompt reescrito.

La arquitectura subyacente corresponde a la familia Qwen (concretamente la arquitectura etiquetada como `qwen35` en el motor radiance), con un tamaño de parámetros no especificado en la información disponible, contexto configurable hasta 24.576 tokens y licencia Qwen Research heredada del modelo upstream. El modelo está pensado exclusivamente para inglés y su uso comercial está restringido por los términos de la licencia upstream.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de la familia Qwen (arch etiquetada `qwen35` en radiance); chat model con reasoning |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | hasta 24.576 tokens (configuración recomendada en el fleet yaml); el contenedor soporta max-model-len configurable |
| Tipos de cuantizacion | IQ4R (`w8a8_fwht128`, GPTQ); 144 pesos cuantizados, cabeza de salida en bf16 (1,89 GiB), embeddings de tokens en bf16 |
| Idiomas soportados | inglés (en) |
| Licencia | other / qwen-research (Qwen Research License, heredada del modelo upstream) |
| Formato de pesos | `.rad` (contenedor del motor radiance); conversión desde safetensors bf16 de Hugging Face |
| Tamano del contenedor | 7,03 GiB (desde 16,60 GiB en bf16, ~42 % del original) |
| Tamano del repo | 7,5 GB |
| Modelo base | darrellbest/Qwen-Image-2.1-PE-I2I-Heretic (a su vez derivado de Qwen/Qwen-Image-2.1-PE-I2I) |
| Motor de inferencia | radiance 2.9.0 o superior (`docker.io/stilldeadcode/radiance:2.9.0`) |
| Pipeline | text-generation |
| Fecha de creacion | 2026-12-11 |

## Arquitectura y entrenamiento

El modelo es un transformer de la familia Qwen (arquitectura `qwen35` según el motor radiance), especializado como reescritor de prompts de edición de imagen (image-to-image prompt enhancer). No se dispone de información sobre el número de parámetros totales, la composición del dataset de entrenamiento original ni si hubo fases de RLHF o DPO en el modelo upstream. El modelo base es un derivado "Heretic" de Qwen-Image-2.1-PE-I2I, lo que sugiere un proceso de fine-tuning orientado a eliminar restricciones de contenido (uncensored), aunque la información disponible no detalla el método.

La innovación técnica principal de este checkpoint es la cadena de conversión: partiendo de los pesos bf16 de Hugging Face, se realizó una calibración con un corpus de 79 documentos y Hessianos reales, seguida de una conversión GPTQ con una receta de 145 reglas compartida con el modelo hermano T2I (misma arquitectura). Se cuantizaron 144 pesos con GPTQ sin fallos de calibración y un error de pesos en torno a 1e-1, según lo planificado por la receta. No todos los pesos son de 4 bits: la cabeza de salida se mantiene en bf16 (1,89 GiB) y los embeddings de tokens también, lo que explica que el contenedor ocupe el 42 % del bf16 en lugar del 25 % teórico de una cuantización 4-bit completa. El modelo incorpora modo de razonamiento (thinking mode), generando aproximadamente 1.000 tokens de pensamiento por reescritura.

## Capacidades

- Reescritura de instrucciones de edición de imagen: dado un prompt corto y una o más imágenes de referencia, genera un caption de edición largo y preciso que detalla qué cambiar y qué preservar.
- Razonamiento explícito (thinking mode): produce aproximadamente 1.000 tokens de razonamiento antes de la respuesta final.
- Salida estructurada en JSON: la respuesta termina con un objeto JSON que contiene el campo `rewritten_prompt` y el campo `ratio_follow` (instrucción para respetar la relación de aspecto de la referencia).
- Soporte de múltiples imágenes de referencia: con contexto de 24.576 tokens caben hasta cuatro imágenes de referencia junto al system prompt de 205 líneas y la reescritura.
- Procesamiento de imagen como entrada: acepta imágenes en formato `image_url` (por ejemplo, data URI base64) junto al texto.
- Generación de texto en inglés: el modelo está entrenado y etiquetado exclusivamente para inglés.
- Integración con tool calling / function calling: no disponible en la información proporcionada.
- Capacidades de agente multi-paso: no disponible en la información proporcionada; el modelo está diseñado como un paso único dentro de un pipeline (enhance → edit → generate).
- Capacidades de audio o visión general: solo procesa imágenes como referencia para la reescritura; no se documentan otras modalidades.

## Casos de uso

- Pipeline de edición de imagen asistida: el modelo actúa como primer paso de un flujo enhance → edit → generate. El usuario envía una instrucción breve ("haz el cielo un atardecer") junto a la imagen de referencia; el modelo la convierte en un caption detallado que se pasa al endpoint `/v1/images/edits` del generador Qwen-Image. Es adecuado porque separa la intención del usuario de la especificación técnica que necesita el modelo de edición.
- Servicio de reescritura de prompts en producción con una sola GPU: gracias a su tamaño de 6,86 GiB residentes y a los grupos exclusivos de radiance, puede convivir con el generador de imagen de 28,78 GiB en una tarjeta de 31,9 GiB (AMD R9700), alternándose mediante park/restore en RAM del host. Adecuado para despliegues con presupuesto de VRAM ajustado.
- Herramienta interactiva de edición fotográfica: un editor puede escribir instrucciones cortas y el modelo genera descripciones precisas que preservan los elementos que no deben cambiar, reduciendo iteraciones fallidas del generador de imagen.
- Automatización de flujos de retoque por lotes: en un pipeline de CI o batch, el modelo reescribe instrucciones estandarizadas para cada imagen de un lote, manteniendo consistencia en las descripciones de edición.
- Investigación en prompt engineering para modelos de imagen: permite estudiar cómo las instrucciones cortas se traducen en captions largos y qué elementos se preservan, con la ventaja de que el modelo es pequeño y desplegable en hardware de consumo.
- Evaluación de cadenas de cuantización: sirve como caso de estudio reproducible de conversión GPTQ IQ4R con receta incluida (145 reglas) y calibración con Hessianos reales, útil para equipos que quieran replicar el proceso en otros modelos de la misma arquitectura.
- Generación de datasets sintéticos de edición: el modelo puede producir pares (instrucción corta, caption detallado) para entrenar o evaluar otros sistemas de edición de imagen.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

La model card sí incluye mediciones de rendimiento operativo en una AMD R9700 (31,9 GiB):

| Metrica | Valor medido |
|---|---|
| Memoria residente del modelo | 6,86 GiB |
| Tiempo de carga | ~11 s |
| Latencia de reescritura (una imagen de referencia) | ~13 s (~1.000 tokens de pensamiento) |
| Turno completo enhance → edit → generate | ~52 s |
| Generación sola (generador residente) | ~4 s |
| Coste de park (a RAM del host) | ~0,1 s |
| Coste de restore del enhancer desde park | ~11 s |
| Coste de restore del generador desde park | 23–36 s |
| KV cache en i8 | 16 KiB por token |

## Requisitos de hardware

- VRAM estimada para inferencia: 6,86 GiB residentes en el motor radiance con cuantización IQ4R y KV cache en i8. El contenedor en disco ocupa 7,03 GiB.
- GPU recomendadas: AMD R9700 (31,9 GiB) es la tarjeta en la que se han medido los datos; cualquier GPU con al menos ~8 GiB de VRAM libre debería poder alojar el modelo en solitario. No se dispone de mediciones en GPUs NVIDIA.
- Cabe en GPU de consumo: sí, con al menos ~8 GiB de VRAM libre (por ejemplo, RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070 en adelante). No se han publicado mediciones concretas en estas tarjetas.
- Opciones de despliegue: motor radiance (`docker.io/stilldeadcode/radiance:2.9.0` o superior), que expone una API compatible con `/v1/chat/completions` y `/v1/images/edits`. No se mencionan vLLM, llama.cpp, Ollama ni TGI como soportados para el formato `.rad`.
- Configuración recomendada: `tp: 1`, `max-num-seqs: 1`, `max-model-len: 24576`, `kv-cache-dtype: i8`, `park: ram`, `ttl: 10m`, con `gpu-headroom-mib: 1024` si la tarjeta maneja un display y `warm-up: false` cuando comparte tarjeta.
- Latencia y throughput: ~13 s por reescritura de una imagen de referencia; ~1.000 tokens de pensamiento por respuesta. El throughput no se especifica en tokens por segundo.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de especificaciones completas de modelos comparables en la información proporcionada. La comparación se limita a los modelos de la misma familia documentados en la model card:

| Modelo | Rol | Tamano | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este modelo (PE-I2I IQ4R) | Reescritura de prompts de edición de imagen | 7,03 GiB (contenedor) | hasta 24.576 tokens (config.) | qwen-research | Hugging Face (modeling247) |
| Qwen-Image-2.1-PE-T2I-Heretic-IQ4R-RAD | Reescritura de prompts texto-a-imagen (hermano) | no disponible | hasta 12.288 tokens (config. en yaml) | qwen-research | Hugging Face (modeling247) |
| Qwen-Image 2.1 Turbo IQ8R | Generador de imagen | 28,78 GiB residentes | max-model-len 8.192 | no disponible | Hugging Face / radiance |
| Qwen/Qwen-Image-2.1-PE-I2I | Reescritura de prompts (upstream oficial) | no disponible | no disponible | qwen-research | Hugging Face (Qwen) |

## Limitaciones y advertencias

- Licencia restrictiva: la Qwen Research License limita el uso comercial; es imprescindible revisar los términos en el enlace de licencia del modelo upstream antes de cualquier despliegue en producción.
- Dependencia crítica del system prompt: la model card indica explícitamente que el modelo es "inútil" sin el `system_prompt.txt` del repositorio, que define el contrato de respuesta de edición y las referencias a `<image1>`, etc. Debe enviarse literalmente.
- Solo inglés: el modelo está etiquetado exclusivamente para inglés; no se garantiza calidad en otros idiomas.
- Riesgo de alucinación: al ser un modelo de reescritura con razonamiento, puede inventar elementos no presentes en la imagen de referencia o en la instrucción; la salida debe validarse contra la imagen original.
- Modelo "uncensored" (Heretic): el fine-tuning orientado a eliminar restricciones de contenido implica que puede generar descripciones no filtradas; requiere moderación en entornos públicos.
- Formato propietario del motor: los pesos solo son utilizables con el motor radiance en formato `.rad`; no hay versiones GGUF ni safetensors publicadas en este repositorio, lo que limita la portabilidad.
- Sin benchmarks publicados: no hay datos de MMLU, HumanEval ni métricas de calidad de reescritura que permitan comparar objetivamente con alternativas.
- Rendimiento medido en una única GPU: los datos de latencia y memoria provienen de una AMD R9700; el comportamiento en otras tarjetas no está verificado.
- Contexto efectivo limitado por el system prompt: el prompt de sistema de 205 líneas y las imágenes de referencia consumen parte de la ventana de 24.576 tokens; con cuatro imágenes el margen se reduce.
- Repositorio sin tracción: 0 descargas y 0 likes en el momento de la consulta, lo que implica ausencia de validación comunitaria.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/modeling247/Qwen-Image-2.1-PE-I2I-Heretic-IQ4R-RAD
- Modelo base (Heretic): https://huggingface.co/darrellbest/Qwen-Image-2.1-PE-I2I-Heretic
- Modelo upstream oficial: https://huggingface.co/Qwen/Qwen-Image-2.1-PE-I2I
- Modelo generador Qwen-Image 2.1: https://huggingface.co/Qwen/Qwen-Image-2.1
- Modelo hermano T2I: https://huggingface.co/modeling247/Qwen-Image-2.1-PE-T2I-Heretic-IQ4R-RAD
- Motor radiance: https://codeberg.org/StillDeadcode/radiance
- Imagen Docker de radiance: docker.io/stilldeadcode/radiance:2.9.0
- Licencia: https://huggingface.co/darrellbest/Qwen-Image-2.1-PE-I2I-Heretic/blob/main/LICENSE
