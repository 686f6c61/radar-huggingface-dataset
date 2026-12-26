# mobilint/Qwen3-VL-8B-Instruct-Batch16-aries-rb

## Resumen

Qwen3-VL-8B-Instruct-Batch16-aries-rb es una compilación del modelo multimodal Qwen3-VL-8B-Instruct de Qwen (Alibaba) preparada por Mobilint para su acelerador NPU aries-rb. No se trata de un modelo entrenado desde cero, sino de un artefacto de despliegue: los pesos del modelo original se han cuantizado y compilado en formato propietario (`.mxq`) para ejecutarse sobre el hardware de Mobilint con un runtime específico (`transformers-mblt`). La variante concreta (`llm-b16-s1024-c4k-cut3-global8-visdef`) está optimizada para inferencia con tamaño de lote 16, longitud máxima de secuencia de 1024 tokens y caché de hasta 4096 tokens.

El modelo resuelve el problema de llevar un modelo visión-lenguaje de 8.000 millones de parámetros a un dispositivo de borde o servidor con NPU, manteniendo una retención de precisión del 96,67 % frente al modelo en coma flotante en MMMU (0,5478 frente a 0,5667). Es relevante para desarrolladores que despliegan cargas de trabajo de image-text-to-text en infraestructura de Mobilint, ya que el repositorio incluye los ficheros de compilación, tokenizador, preprocesadores de imagen y vídeo, y un manifiesto de runtime con hashes SHA-256 verificables.

El repositorio ocupa 42,5 GB e incluye tanto los artefactos compilados para NPU como un `model.safetensors` de aproximadamente 2,5 GB. La licencia heredada del modelo upstream es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal visión-lenguaje (Qwen3-VL), compilada para NPU aries-rb; esquema de inferencia global8 |
| Parametros totales | 8B declarados en el nombre del modelo upstream; metadatos del Hub: 624.984.064 parámetros del checkpoint safetensors incluido |
| Parametros activos | no disponible (no es un modelo MoE según la información proporcionada) |
| Longitud de contexto | secuencia máxima 1024 tokens en prefill; caché máxima 4096 tokens; longitudes de caché de prefill [1024, 2048, 3072] |
| Tipos de cuantizacion | Pesos del decoder en 4 y 8 bits (query 4/8, key 4/8, value 8/8, output 4/16, head 4/8, router 8/8, ffn.up 4/16, ffn.gate 4/16, ffn.down 4/16; pares peso/activación). Visión en 8 bits de peso y 8-16 bits de activación. Formato propietario `.mxq` |
| Idiomas soportados | en (según metadatos del Hub) |
| Licencia | apache-2.0 (heredada del modelo upstream Qwen3-VL-8B-Instruct) |
| Formato de pesos | `.mxq` (decoder.mxq 4,0 GB, encoder.mxq 710 MB), `model.safetensors` (2,5 GB), configuraciones y tokenizador en JSON |

## Arquitectura y entrenamiento

La arquitectura subyacente es Qwen3-VL, un transformer multimodal de tipo visión-lenguaje con codificador visual y decoder de lenguaje. Mobilint no reentrena el modelo: lo compila para su NPU aries-rb con un esquema de inferencia `global8`, cuantización mixta de 4 y 8 bits en el decoder y 8 bits en la visión, y un tamaño de chunk de prefill de 256 tokens. El runtime objetivo se distribuye en el paquete `transformers-mblt` versión 0.1.0 evaluado con el modelo.

El proceso de compilación usa un conjunto de datos de calibración publicado en el Hub de Mobilint (`Qwen3-VL-8B-Instruct_CalibrationDataset`), fijado al commit `8a89267118d8bee20f2740510a16ff93c163b5d6`. El checkpoint upstream es `Qwen/Qwen3-VL-8B-Instruct@0c351dd01ed87e9c1b53cbc748cba10e6187ff3b`. Las variantes de compilación con lote 16 y con lote 1 se compilan a partir del mismo NDE (grafo intermedio de compilación) y producen salidas idénticas bit a bit, por lo que comparten las mismas métricas de evaluación. No se han publicado en la información disponible detalles sobre el corpus de entrenamiento original, fases de RLHF/DPO ni innovaciones de atención del modelo upstream.

## Capacidades

- Generación de texto multimodal: el pipeline declarado es image-text-to-text, lo que implica comprensión y descripción de imágenes a partir de entradas mixtas texto-imagen.
- Soporte de vídeo como formato de entrada: el repositorio incluye `video_preprocessor_config.json`, lo que indica que el pipeline de preprocesado incluye vídeo.
- Conversación multi-turno con plantilla de chat incluida (`chat_template.json`).
- Inferencia por lotes: el runtime está configurado para lotes de tamaño 16.
- Decodificación con caché de hasta 4096 tokens, con longitudes de prefill soportadas de 1024, 2048 y 3072 tokens.
- Capacidad multilingüe: los metadatos del Hub declaran únicamente inglés como idioma; no hay indicación de soporte multilingüe en la información disponible.
- Tool calling, function calling y modo de razonamiento explícito: no disponibles en la información proporcionada.

## Casos de uso

- Procesamiento por lotes de imágenes en servidor de borde con NPU aries-rb: el runtime ofrece tamaño de lote 16, por lo que permite clasificar o describir hasta 16 imágenes concurrentes en una sola pasada de decodificación, lo que reduce la latencia efectiva por imagen.
- Inspección visual automatizada en líneas de producción: el modelo puede recibir imágenes y generar descripciones o etiquetas en un contexto de hasta 1024 tokens de entrada y 4096 de caché, adecuado para tareas de control de calidad repetitivas.
- Asistencia en atención al usuario con adjuntos de imagen: soporta plantilla de chat multi-turno y preprocesado de imagen, lo que permite integrarlo en un chatbot con histórico corto de conversación.
- Descripción automática de contenido visual para accesibilidad: la pipeline image-text-to-text permite generar texto alternativo de imágenes en un servicio interno con NPU dedicada.
- Análisis de fotogramas de vídeo en aplicaciones de vigilancia o monitorización: el repositorio incluye el preprocesador de vídeo y la caché de 4096 tokens permite concatenar varios fotogramas en un mismo contexto.
- Inferencia offline con `transformers-mblt` en entornos integrados: el repositorio se distribuye para su uso directo mediante `AutoModelForImageTextToText` con `trust_remote_code=True`, sin requisitos de GPU de propósito general.

## Benchmarks y rendimiento

La model card incluye una única métrica de evaluación comparando el modelo compilado para NPU frente al modelo en coma flotante.

| Benchmark | Protocolo | Conjunto | Muestras | Métrica | NPU | Float | Retención |
|---|---|---|---|---|---|---|---|
| MMMU | mmmu/mmmu-val-choice-loglikelihood@1 | mmmu/validation/all-847 | 847 | Accuracy | 0,5478 | 0,5667 | 96,67 % |

No se han publicado otros resultados de benchmarks en la información disponible.

## Requisitos de hardware

- Acelerador: NPU Mobilint aries-rb; el repositorio está explícitamente compilado para ese dispositivo.
- VRAM estimada en GPU: no disponible. El modelo está compilado para NPU, no para CUDA, por lo que no se indican requisitos de memoria en GPU.
- GPU recomendadas: no disponibles. El despliegue no está pensado para GPU convencional (A100, H100, RTX 4090) pues los pesos en formato `.mxq` requieren el runtime `transformers-mblt`.
- Encaje en GPU consumer: no disponible; no se indica que el modelo pueda ejecutarse en GPU consumer con los artefactos del repositorio.
- Opciones de despliegue: `transformers-mblt` (versión evaluada 0.1.0) mediante `transformers` con `trust_remote_code=True`. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles. La configuración de runtime está optimizada para lote 16 y 1024 tokens de secuencia, pero no se publican cifras de latencia ni tokens/s.
- Configuración de inferencia de la variante: batch 16, longitud máxima 1024, caché máxima 4096, chunk de prefill 256, clusters objetivo `0:0` y `0:1`, modo de core `auto` en decoder y `global8` en visión.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Despliegue | Rendimiento |
|---|---|---|---|---|---|
| mobilint/Qwen3-VL-8B-Instruct-Batch16-aries-rb | 8B (repo 42,5 GB; safetensors 625M) | 1024 tokens secuencia, 4096 caché | apache-2.0 | NPU aries-rb (transformers-mblt) | MMMU 0,5478 (96,67 % retención frente a float 0,5667) |
| Qwen/Qwen3-VL-8B-Instruct | 8B | no disponible en la información proporcionada | apache-2.0 | transformers (GPU) | MMMU 0,5667 (float) |
| Qwen/Qwen3-VL-8B-Instruct (no compilado) frente a otras opciones por lotes 16 | no disponible | no disponible | apache-2.0 | no disponible | no disponible |

La única alternativa documentada explícitamente en la información proporcionada es el modelo upstream Qwen3-VL-8B-Instruct. No se ofrecen comparaciones con otros modelos de la misma categoría.

## Limitaciones y advertencias

- Ventana de contexto efectiva reducida: aunque el modelo upstream pueda tener un contexto mayor, esta compilación limita la secuencia máxima a 1024 tokens y la caché a 4096 tokens. El prefill solo está disponible para longitudes de 1024, 2048 y 3072 tokens.
- Cuantización agresiva: el decoder usa pesos de 4 bits en la mayoría de proyecciones (query, key, output, head, ffn.up, ffn.gate, ffn.down) y activaciones de 8 o 16 bits, lo que introduce una pérdida medible de precisión (aproximadamente 3,33 puntos porcentuales en MMMU respecto al modelo en coma flotante).
- Dependencia de hardware propietaria: requiere la NPU Mobilint aries-rb y el paquete `transformers-mblt`; los artefactos `.mxq` no son portables a GPU ni a otros aceleradores sin recompilación.
- Ejecución con código remoto: la carga del modelo exige `trust_remote_code=True`, con la superficie de ataque de seguridad que esto conlleva.
- Idioma: los metadatos del Hub declaran solo inglés (`en`), por lo que no hay garantía de calidad en castellano ni en otros idiomas.
- Licencia: Apache 2.0 heredada del modelo upstream; este repositorio no concede derechos adicionales más allá de la licencia del modelo original.
- Sesgos y alucinaciones: no se publican análisis específicos de sesgo ni de tasa de alucinación en la información disponible; al ser un modelo multimodal de cuantización mixta, la salida puede contener invenciones sobre contenido visual que no aparece en la imagen.
- Confianza en la compilación: las variantes con y sin lotes comparten métricas porque son bit-exactas entre sí; no obstante, la retención del 96,67 % corresponde solo a MMMU y no a un espectro amplio de tareas.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mobilint/Qwen3-VL-8B-Instruct-Batch16-aries-rb
- Modelo upstream: https://huggingface.co/Qwen/Qwen3-VL-8B-Instruct
- Conjunto de calibración: https://huggingface.co/datasets/mobilint/Qwen3-VL-8B-Instruct_CalibrationDataset/tree/8a89267118d8bee20f2740510a16ff93c163b5d6
