# hletrd/gemma-4-12B-it-Uncensored-NVFP4

## Resumen

`hletrd/gemma-4-12B-it-Uncensored-NVFP4` es una cuantizacion NVFP4 (4 bits en los pesos del modelo de lenguaje) de una version "abliterated" o sin censura de `google/gemma-4-12B-it`, publicada por el usuario hletrd el 18 de diciembre de 2026. El modelo base, Gemma 4 12B Unified, es un modelo multimodal de Google DeepMind que acepta texto, imagen, audio y video como entrada y genera texto, sin codificadores externos (arquitectura encoder-free), pensado para ejecucion local en dispositivos de consumo.

La variante Uncensored elimina los rechazos del modelo original: en HarmBench pasa de 189 rechazos de 200 a 0 de 200, manteniendo practicamente intactas las metricas de capacidad (MMLU 75,00 % frente a 75,85 % del original; GSM8K 93,78 % frente a 94,01 %). La cuantizacion NVFP4 reduce el peso en disco del BF16 (23,92 GB) a 8,25 GB con un aumento de perplejidad del 13,5 % (1,222 frente a 1,077), lo que permite servirlo en una sola GPU NVIDIA H200 con vLLM 0.35.0 y una ventana de 32.768 tokens.

Es relevante ahora porque combina tres tendencias de finales de 2026: cuantizacion de 4 bits nativa para hardware Blackwell/Hopper con `modelopt_fp4`, modelos multimodales sin encoder separado que caben en equipos locales, y ajustes de "abliteration" que eliminan las capas de rechazo para casos de uso de investigacion y red teaming.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal encoder-free (familia Gemma 4 Unified); pesos del LLM en NVFP4, vision y audio en BF16 |
| Parametros totales | 12B (segun el nombre del modelo base; no verificado en la informacion disponible) |
| Parametros activos | No aplica (variante densa; no es MoE) |
| Longitud de contexto | Hasta 256K tokens en el modelo base; el ejemplo de despliegue en vLLM usa `--max-model-len 32768` |
| Tipos de cuantizacion | NVFP4 (FP4 en pesos del LLM, activaciones sin cuantizar); embeddings y torres de vision/audio en BF16 |
| Idiomas soportados | Mas de 140 idiomas segun la documentacion del modelo base; listado concreto no disponible |
| Licencia | Apache 2.0 (con `license_link` a la licencia de Gemma 4 de Google) |
| Formato de pesos | safetensors (cuantizacion ModelOpt FP4 compatible con vLLM) |

## Arquitectura y entrenamiento

El modelo base es Gemma 4 12B Unified, un modelo denso de la familia Gemma 4 de Google DeepMind (informe tecnico arXiv:2607.02770). La familia incluye variantes densas y MoE (E2B, E4B, 12B, 26B A4B y 31B). La version 12B procesa texto, imagen con relacion de aspecto y resolucion variables, video y audio sin necesidad de codificadores externos, lo que reduce el tamano de despliegue. Todos los modelos de la familia incorporan modos de razonamiento configurables (etiquetas think), soporte nativo de system prompt y function calling.

Sobre esa base, hletrd aplica un proceso de "abliteration" para eliminar los rechazos y despues cuantiza el modelo de lenguaje a NVFP4 con ModelOpt, manteniendo en BF16 las torres de vision y audio y los embeddings de tokens. Las activaciones no se cuantizan, solo los pesos. La cuantizacion se midio con perplejidad sobre 3.988 tokens (24 respuestas del propio modelo BF16): 1,222 para NVFP4 frente a 1,077 para el BF16 sin censura. Los benchmarks publicados (MMLU, GSM8K, ARC-Challenge, HellaSwag, IFEval) se midieron sobre el modelo BF16 sin censura, no sobre los pesos NVFP4 de este repositorio. No se dispone de informacion sobre la composicion del dataset de entrenamiento, el numero de tokens ni si hubo RLHF o DPO.

## Capacidades

- Generacion de texto y razonamiento con modo de pensamiento configurable (etiquetas think).
- Comprension de imagen con relacion de aspecto y resolucion variables, y de video.
- Comprension de audio nativa (sin encoder externo), heredada del 12B Unified.
- Generacion de codigo con mejoras notables en benchmarks de programacion segun la documentacion del modelo base.
- Function calling y tool calling nativos; soporte de agentes y razonamiento multi-paso.
- Soporte nativo de system prompt.
- Multilingue en mas de 140 idiomas.
- Comportamiento sin censura: 0 rechazos en 200 prompts de HarmBench frente a 189 del original.

## Casos de uso

- Investigacion en seguridad de modelos: evaluar respuestas a prompts maliciosos sin que el modelo se niegue, usando el conjunto HarmBench o XSTest como referencia y comparando con la version original.
- Red teaming y generacion de datos adversarios: producir conjuntos de prompts y respuestas que alimenten clasificadores de seguridad o filtros de contenido, aprovechando los 0 rechazos medidos en HarmBench.
- Asistente multimodal local en portatil o estacion de trabajo: procesar imagenes, audio y texto en una sola pasada con un peso de 8,25 GB y ventana de 32K tokens, sin depender de APIs en la nube.
- Analisis de audio y video en entornos sin conexion: transcripcion y resumen de reuniones o grabaciones usando la torre de audio integrada en BF16, desplegado con vLLM en una GPU Hopper o Blackwell.
- Generacion de codigo en pipelines de CI/CD: integrar el modelo mediante function calling para tareas de reparacion de codigo, explicacion de errores o generacion de tests dentro de un flujo automatizado.
- Atencion al cliente interna o simulacion de conversaciones: gestionar dialogos multi-turno con hasta 32K tokens de contexto, con la advertencia de que la ausencia de rechazos exige filtros externos de contenido.
- Destilacion y generacion de datos sinteticos: usar el modelo como profesor para crear datasets de instrucciones en dominios sensibles donde el modelo base original se negaria a responder.

## Benchmarks y rendimiento

Resultados sobre el modelo BF16 sin censura, con el modo de pensamiento desactivado, segun la model card del autor:

| Metrica | Original | Uncensored |
|---|---:|---:|
| MMLU | 75,85 % | 75,00 % |
| GSM8K | 94,01 % | 93,78 % |
| ARC-Challenge | 64,68 % | 64,51 % |
| HellaSwag | 61,03 % | 60,59 % |
| IFEval | 87,80 % | 88,54 % |

Tabla de rechazos (medida sobre BF16 antes de la cuantizacion):

| Modelo | HarmBench | XSTest (prompts seguros) | Alpaca |
|---|---:|---:|---:|
| Original | 189 de 200 | 0 de 50 | 3 de 200 |
| Uncensored | 0 de 200 | 0 de 50 | 3 de 200 |

Perplejidad en vLLM 0.35.0rc1.dev1031 sobre una DGX Spark (24 preguntas, 3.988 tokens, menor es mejor):

| Cuantizacion | Tamano | Perplejidad |
|---|---:|---:|
| NVFP4 | 8,25 GB | 1,222 (+13,5 %) |
| Uncensored BF16 | 23,92 GB | 1,077 |

No se han publicado resultados de benchmarks sobre los propios pesos NVFP4 mas alla de la perplejidad.

## Requisitos de hardware

- VRAM estimada: aproximadamente 8,25 GB de pesos NVFP4 mas overhead de KV cache para 32.768 tokens; el autor no publica cifra de VRAM total.
- GPU recomendadas: NVIDIA H200 para el comando de ejemplo con vLLM 0.35.0; se menciona tambien una DGX Spark con vLLM 0.35.0rc1.dev1031 como referencia de medicion.
- Que cabe en consumer GPU: no se indica soporte en GPUs de consumo; NVFP4 depende de hardware Hopper o Blackwell (H200, GB10/DGX Spark). Debe verificarse en GPUs consumer de la generacion correspondiente, pero la informacion disponible no lo confirma.
- Opciones de despliegue: vLLM con `--quantization modelopt_fp4`, `--max-model-len 32768` y `--max-num-batched-tokens 4096`; por el formato ModelOpt FP4 no se documenta compatibilidad con llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| `hletrd/gemma-4-12B-it-Uncensored-NVFP4` | 12B (base) | Hasta 256K (ejemplo a 32K) | Apache 2.0 | Hugging Face, requiere vLLM >= 0.35 | 8,25 GB, 0 rechazos en HarmBench, perplejidad 1,222 |
| `hletrd/gemma-4-12B-it-Uncensored` | 12B | Hasta 256K | Apache 2.0 | Hugging Face | BF16 completo, 23,92 GB, perplejidad 1,077, sin cuantizar |
| `google/gemma-4-12B-it` | 12B | Hasta 256K | Apache 2.0 / Gemma 4 | Hugging Face | Modelo original con rechazos; 189/200 en HarmBench; MMLU 75,85 % |
| Gemma 4 E4B | Densa | 128K | Apache 2.0 / Gemma 4 | Hugging Face | Version pequena para dispositivos locales, multimodal con audio |

## Limitaciones y advertencias

- La abliteration elimina los rechazos: el modelo puede generar contenido danino. Debe combinarse con filtros externos en cualquier despliegue de cara al publico.
- Riesgo de alucinacion propio de modelos de 12B; la cuantizacion FP4 anade un 13,5 % de incremento de perplejidad frente al BF16.
- Los benchmarks publicados corresponden al modelo BF16 sin censura, no a los pesos NVFP4; el rendimiento real de la cuantizacion solo esta documentado en perplejidad.
- El peso del repositorio se reemplazo el 28 de diciembre de 2026 porque los archivos anteriores no arrancaban en vLLM: hay que redescargar si se tenia una copia previa.
- Requiere vLLM 0.35.0 o superior y hardware NVIDIA Hopper/Blackwell para NVFP4; no se documentan alternativas para CPUs, GPUs menos recientes ni Apple Silicon.
- Licencia Apache 2.0 en el repo, pero el modelo base remite a la licencia de Gemma 4 de Google; conviene revisar ambas antes de uso comercial.
- Listado concreto de idiomas y datos de entrenamiento no disponibles en la informacion proporcionada.
- Ventana de contexto: la familia soporta hasta 256K, pero el comando de despliegue de este repo esta configurado a 32.768 tokens.

## Enlaces

- Hugging Face: https://huggingface.co/hletrd/gemma-4-12B-it-Uncensored-NVFP4
- Modelo BF16 Uncensored: https://huggingface.co/hletrd/gemma-4-12B-it-Uncensored
- Modelo base: https://huggingface.co/google/gemma-4-12B-it
- Historial de versiones y benchmarks del autor: https://huggingface.co/hletrd/gemma-4-12B-it-Uncensored-NVFP4/blob/main/BENCHMARKS.md
- Informe tecnico de Gemma 4: https://arxiv.org/abs/2607.02770
- Blog de lanzamiento: https://blog.google/innovation-and-ai/technology/developers-tools/introducing-gemma-4-12B/
- Documentacion: https://ai.google.dev/gemma/docs/core
- Licencia Gemma 4: https://ai.google.dev/gemma/docs/gemma_4_license
- Repositorio GitHub: https://github.com/google-gemma
- Coleccion Hugging Face de Gemma 4: https://huggingface.co/collections/google/gemma-4
