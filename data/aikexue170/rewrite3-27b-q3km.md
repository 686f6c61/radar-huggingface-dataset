# aikexue170/rewrite3-27b-q3km

## Resumen

rewrite3-27b-q3km es una cuantización GGUF Q3_K_M del modelo rewrite3-27B, un ajuste fino de Qwen/Qwen3.8-27B (27.320.697.856 parámetros) desarrollado por el usuario aikexue170 y especializado en la reescritura de novelas web chinas. El modelo resuelve un problema muy concreto: tomar texto degradado generado por IA ("八股", fórmulas vacías típicas de los modelos generativos) y reescribirlo como prosa fluida, con estilo de autor y sin copiar literalmente el original. Es relevante porque aplica un pipeline de datos poco habitual (un discriminador externo de 0,8B que puntúa la "mala calidad" frase a frase) y porque incorpora decodificación especulativa MTP para acelerar la inferencia.

El modelo base Qwen3.8-27B aporta la arquitectura transformer densa y el conocimiento multilingüe, mientras que el ajuste fino añade una cadena de pensamiento específica para la tarea de reescritura. La versión de este repositorio pesa 13,7 GB (12,8 GiB) y está pensada para tarjetas de 16 GB de VRAM con margen para caché KV, lo que la convierte en la opción práctica para despliegue local en hardware de consumo.

La licencia es Apache 2.0 y el modelo solo declara soporte para chino (zh). No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K); la evaluación del autor se centra en métricas propias de la tarea de reescritura.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer denso (base Qwen3.8-27B) con cabeza MTP para decodificación especulativa |
| Parámetros totales | 27.320.697.856 (27,3B) |
| Parámetros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible en la información proporcionada; el ejemplo de arranque usa 16.384 tokens |
| Tipos de cuantización | Q3_K_M (este repo); también disponibles BF16, Q8_0, FP8 W8A8, NVFP4 W4A4, IQ4_XS, Q4_K_M e IQ3_XS |
| Idiomas soportados | Chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (con cabecera MTP embebida en `blk.32.nextn.*`); otras variantes en safetensors/compressed-tensors |
| Tamaño del repo | 27,4 GB (pesos Q3_K_M: 13,7 GB / 12,8 GiB) |
| Modelo base | Qwen/Qwen3.8-27B |
| Descargas | 350 |
| Fecha de creación | 2026-11-14 |

## Arquitectura y entrenamiento

La arquitectura subyacente es un transformer denso de 27,3B parámetros heredado de Qwen3.8-27B, al que se ha añadido una cabeza MTP (multi-token prediction) para decodificación especulativa; en el GGUF la cabeza aparece como tensores `blk.32.nextn.*` y se activa con `--spec-type draft-mtp` en llama.cpp. El ajuste fino se orienta a una tarea única: la reescritura de novelas web con cadena de pensamiento explícita.

El pipeline de datos es el elemento diferencial. El autor partió de un dataset previo de 20.000 pares (texto degradado por IA → original humano) y detectó tres fallos: el modelo tendía a acortar en exceso, carecía de CoT y no distinguía bien el "八股" real. La nueva versión introduce un clasificador externo, jevnovel3 0,8B, que asigna a cada frase una probabilidad de "mala calidad" (p_bad) calculada al final de la oración. Sobre el original humano se aplicó una expansión de detalles con Claude Opus 5.5, seguida de dos rondas de corrección puntual (Spark X 2.6 y Kimi K3) guiadas por las puntuaciones de jevnovel3, hasta que el texto enriquecido igualó o superó al original humano en la métrica. Finalmente, Gemini 4 Argon generó las cadenas de pensamiento a partir de una biblioteca de fórmulas de "八股", el texto degradado, sus puntuaciones y el texto enriquecido, infiriendo el razonamiento completo. El resultado es un corpus con CoT que explica qué tipos de fórmula detectar y cómo reescribir.

## Capacidades

- Reescritura de prosa china: transforma texto con estilo generativo ("八股") en prosa con voz de autor, evitando la copia literal (restricción dura de no superar 15 caracteres consecutivos idénticos).
- Cadena de pensamiento específica de la tarea: razona qué frases son problemáticas y por qué antes de reescribir, lo que mejora la generalización frente a la generación directa.
- Control de longitud: admite instrucciones explícitas de longitud en el prompt para evitar el efecto de "inflado" (el modelo a veces alarga el texto para sustituir contenido).
- Decodificación especulativa MTP: acelera la generación mediante predicción multi-token, con hasta 3 tokens de borrador por paso.
- Generación de texto conversacional en chino: la etiqueta `conversational` y el pipeline `text-generation` indican uso en diálogo, aunque el ajuste está dominado por la tarea de reescritura.
- Tool calling / function calling: no disponible en la información proporcionada.
- Capacidades de agente multi-paso: no disponible en la información proporcionada.
- Visión, audio o modo thinking genérico: no disponibles; el CoT está especializado en reescritura.
- Multilingüismo: limitado al chino según la model card.

## Casos de uso

- Reescritura de manuscritos generados por IA en plataformas de novela web: el modelo recibe un capítulo con estilo "八股" y devuelve una versión con voz de autor, usando el CoT para identificar fórmulas vacías frase a frase y respetando la restricción de no copiar más de 15 caracteres seguidos.
- Edición editorial automatizada en pipelines de publicación: integrado en un flujo previo a la revisión humana, filtra el texto generado por modelos generalistas y reduce el trabajo de corrección de estilo; la versión Q3_K_M cabe en una GPU de 16 GB, lo que permite desplegarlo en estaciones de trabajo editoriales.
- Limpieza de corpus para entrenamiento: dado que el modelo distingue prosa humana de prosa generativa, puede usarse para reescribir y homogeneizar textos sintéticos antes de incorporarlos a datasets de ajuste fino, con control explícito de la longitud de salida.
- Preprocesado en estudios de traducción o localización: para equipos que traducen novela web china, el modelo normaliza el registro y elimina muletillas antes de pasar el texto al traductor, reduciendo artefactos en la salida final.
- Prototipado rápido en local con llama.cpp: gracias a la cabeza MTP y al tamaño de 13,7 GB, se puede levantar un servidor `llama-server` con `--n-gpu-layers 99` en una RTX 4090 o similar y probar variantes de prompt sin coste de API.
- Generación de variantes de estilo controladas: el modelo acepta instrucciones de tono y longitud en el prompt, por lo que sirve para producir varias reescrituras de un mismo pasaje y que el editor elija, un flujo habitual en la producción de novela web por entregas.
- Evaluación comparativa de cuantizaciones: el autor publica métricas JEV por formato (FP8, IQ4_XS, NVFP4), de modo que el repositorio sirve también como referencia para decidir qué cuantización desplegar según VRAM y latencia.

## Benchmarks y rendimiento

El autor no publica benchmarks estándar (MMLU, HumanEval, GSM8K). La evaluación disponible es propia de la tarea: la métrica JEV (probabilidad media de frase "mala" según jevnovel3 0,8B, menor es mejor), medida sobre seis prompts con caché KV en bf16. La tabla del autor cubre FP8, IQ4_XS y NVFP4; Q3_K_M (este repo) figura como "aún no probado" en esa comparativa.

| Formato | JEV medio ↓ | Desviación del original ↑ | Copia máxima (caracteres) ↓ | Copia total ↓ | Longitud media | Tiempo medio |
|---|---:|---:|---:|---:|---:|---:|
| FP8 (W8A8) | 0,0966 | 0,844 | 31,2 | 54,2 | 1036 | 71 s |
| IQ4_XS (GGUF) | 0,0982 | 0,767 | 25,2 | 86,0 | 1007 | 41 s |
| NVFP4 (W4A4) | 0,1016 | 0,804 | 25,5 | 70,2 | 944 | 43 s |
| Q3_K_M (este repo) | No disponible | No disponible | No disponible | No disponible | No disponible | No disponible |

El autor concluye un orden de calidad FP8 > IQ4_XS > NVFP4, con FP8 como peso principal y IQ4_XS como opción local por su velocidad (casi la mitad de tiempo) a costa de un JEV ligeramente peor.

## Requisitos de hardware

- VRAM estimada: los pesos Q3_K_M ocupan 13,7 GB (12,8 GiB); con caché KV en bf16 y contexto de 16.384 tokens hay que reservar varios GB adicionales, por lo que se recomienda una GPU de 16 GB o más.
- GPU de consumo: cabe en RTX 4080/4090 (16-24 GB) y en tarjetas de 16 GB con margen ajustado; el autor indica que Q4_K_M (17,0 GB) no entra en 16 GB y recomienda IQ4_XS para ese caso.
- GPU profesionales: A100 40/80 GB, H100 y L40S sin problema; para FP8 se necesita soporte de esa precisión (H100, L40S, Ada) y para NVFP4 hardware Blackwell.
- Despliegue: llama.cpp nightly b12374 o superior para el GGUF con MTP (`llama-server -m ... -c 16384 --n-gpu-layers 99 --spec-type draft-mtp --spec-draft-n-max 3`); vLLM para las variantes BF16, FP8 y NVFP4; Ollama no está confirmado en la información disponible.
- Latencia y throughput: no hay cifras absolutas de tokens por segundo; el autor reporta tiempos medios de 41-71 s para las seis muestras de evaluación según formato, con IQ4_XS como el más rápido de los tres medidos.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| rewrite3-27b-q3km | 27,3B | No disponible (ejemplo a 16k) | Reescritura de novela web china con CoT y MTP | Apache 2.0 | Hugging Face, ModelScope |
| Qwen3.8-27B (base) | 27,3B | No disponible | Modelo generalista multilingüe | Según el modelo base (no confirmado) | Hugging Face |
| rewrite3-27b-fp8 | 27,3B | No disponible | Misma tarea, cuantización FP8 de mayor calidad | Apache 2.0 | Hugging Face, ModelScope |
| rewrite3-27b-iq4xs | 27,3B | No disponible | Misma tarea, GGUF IQ4_XS para 16 GB | Apache 2.0 | Hugging Face, ModelScope |

No se dispone de datos para comparar con otros modelos de reescritura de la misma categoría; la comparación más directa es con las otras cuantizaciones del mismo proyecto.

## Limitaciones y advertencias

- Sesgos: el ajuste se ha hecho exclusivamente sobre novela web china, por lo que el estilo y los criterios de "buena prosa" reflejan ese género y pueden no transferirse a otros registros (técnico, académico, periodístico).
- Alucinación: el pipeline de datos usó modelos generativos para expandir detalles; aunque se evitó introducir información no inferible del texto, existe riesgo de añadir contenido inventado en pasajes ambiguos.
- Longitud: el modelo puede alargar el texto para "sustituir" contenido; hay que fijar la longitud en el prompt si se requiere fidelidad estricta.
- Copia: la restricción de 15 caracteres consecutivos es un objetivo de entrenamiento, no una garantía; en la tabla del autor, FP8 llega a 31,2 caracteres de copia máxima, por lo que conviene verificar la salida.
- Idioma: solo chino; no hay soporte declarado para castellano ni otras lenguas.
- Contexto: no se especifica la ventana nativa del modelo base en la información disponible; el ejemplo de despliegue usa 16.384 tokens.
- Licencia: Apache 2.0 permite uso comercial, pero conviene revisar las condiciones del modelo base Qwen3.8-27B, ya que la información proporcionada no detalla su licencia.
- Métricas: no hay benchmarks estándar publicados; la evaluación se basa en un clasificador propio (jevnovel3) y en seis prompts, una muestra pequeña.
- Cuantización: Q3_K_M no ha sido evaluada por el autor en la tabla JEV; su calidad relativa frente a IQ4_XS o FP8 es desconocida.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/aikexue170/rewrite3-27b-q3km
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Versión BF16: https://huggingface.co/aikexue170/rewrite3-27b-bf16
- Versión Q8_0: https://huggingface.co/aikexue170/rewrite3-27b-q8_0
- Versión FP8: https://huggingface.co/aikexue170/rewrite3-27b-fp8
- Versión NVFP4: https://huggingface.co/aikexue170/rewrite3-27b-nvfp4
- Versión IQ4_XS: https://huggingface.co/aikexue170/rewrite3-27b-iq4xs
- Versión Q4_K_M: https://huggingface.co/aikexue170/rewrite3-27b-q4km
- Versión IQ3_XS: https://huggingface.co/aikexue170/rewrite3-27b-iq3xs
- ModelScope (BF16): https://modelscope.cn/models/alkaid55555/rewrite3-27b-bf16
- ModelScope (Q3_K_M): https://modelscope.cn/models/alkaid55555/rewrite3-27b-q3km
