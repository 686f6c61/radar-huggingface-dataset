# Avifenesh/Qwen4-35B-A3B-NVFP4-MXFP8-Flare

## Resumen
Qwen4-35B-A3B-NVFP4-MXFP8-Flare es una cuantización de terceros, publicada por Avifenesh en Hugging Face, del modelo Qwen/Qwen4-35B-A3B (una variante MoE multimodal de la familia Qwen4 con 35 mil millones de parámetros totales y unos 3 mil millones activos). El objetivo del trabajo es que el modelo completo quepa y sirva inferencia con buena fidelidad en una GPU de 24 GB, usando expertos en NVFP4 de 4 bits y proyecciones densas en MXFP8.

El checkpoint está optimizado para el motor de inferencia Flare de NVIDIA (con offload por niveles de los expertos MoE) y está pensado para GPUs Blackwell, como la RTX 5090 Laptop de 24 GB en la que se midió. Es la variante "rápida" de dos checkpoints publicados por el mismo autor: la alternativa (NVFP4 con proyecciones densas en BF16) ofrece mayor fidelidad en código a cambio de un decoding aproximadamente un 20% más lento, por lo que el autor recomienda aquella para tareas de código.

Es relevante porque demuestra un pipeline de cuantización NVFP4/MXFP8 verificable (con manifiesto de sha256 y scripts de verificación) para modelos MoE multimodales en hardware de consumo, combinando expertos de 4 bits, activaciones de 16 bits y decodificación especulativa mediante cabeza MTP.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (Qwen4 MoE, 40 capas, 256 expertos enrutados por capa, expertos compartidos, Gated DeltaNet, torre de visión, cabeza MTP para decodificación especulativa) |
| Parametros totales | 56.823.261.843 (según safetensors de este repo; el nombre "35B" remite al modelo base Qwen4-35B-A3B) |
| Parametros activos | no disponible (el modelo base Qwen4-35B-A3B es MoE; el nombre sugiere ~3B activos, pero no consta en la información aportada) |
| Longitud de contexto | no disponible (la evaluación se hizo con contextos de 2.112 a 4.095 tokens y prompts de 120k tokens; el límite oficial del modelo base no consta) |
| Tipos de cuantizacion | NVFP4 (expertos MoE, tabla de embeddings n-grama, parte de la torre de visión), MXFP8 (atención, Gated DeltaNet, expertos compartidos, parte de la torre de visión), BF16 (router, normas, hyper-conexiones, cabeza de salida); activaciones W4A16 en expertos |
| Idiomas soportados | no disponibles |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (61 shards, 34,8 GB, esquema de cuantización hf_quant_config.json de ModelOpt con MIXED_PRECISION) |

## Arquitectura y entrenamiento
El modelo base es Qwen4-35B-A3B, un transformer MoE multimodal de 40 capas con 256 expertos enrutados por capa más expertos compartidos, que combina atención estándar con bloques Gated DeltaNet, torre de visión para entrada imagen-texto y una cabeza MTP (multi-token prediction) que habilita decodificación especulativa. Este repo no reentrena nada: es una cuantización post-entrenamiento de los pesos BF16 del checkpoint base en el commit `849378c8db0d4537b7c6731738147378729d8920`.

El proceso de cuantización es el aspecto técnico más destacable: los expertos enrutados se cuantizaron desde BF16 a NVFP4 con el cuantizador NVFP4 de llama.cpp (PR llama.cpp#25153), usando búsqueda de escalas de bloque (`NVFP4_SCALE_SEARCH=12`), una matriz de importancia calculada sobre 400 fragmentos de 512 tokens (wikitext-2 train y código fuente C/C++, disjuntos de los textos de evaluación) y una escala de peso potencia de dos por experto para que cada escala de bloque de 16 valores caiga en el rango normal de E4M3. Los códigos y escalas de bloque de los expertos se copiaron bit a bit desde el GGUF a los tensores por-experto de ModelOpt (`weight` U8, `weight_scale` F8_E4M3 por cada 16 valores, `weight_scale_2` F32), de modo que cada peso decodifica exactamente al valor del GGUF. Las proyecciones densas (320 lineales de atención, Gated DeltaNet y expertos compartidos) van en MXFP8 con grupo 32, la tabla de embeddings n-grama en NVFP4 y la torre de visión en una mezcla MXFP8 (54 lineales) y NVFP4 (56 lineales). Router, normas, hyper-conexiones y cabeza de salida permanecen en BF16.

## Capacidades
- Generación de texto conversacional (etiqueta `conversational`), heredada del modelo base Qwen4-35B-A3B.
- Entrada multimodal imagen-texto a texto (pipeline `image-text-to-text`), gracias a la torre de visión cuantizada incluida.
- Decodificación especulativa mediante la cabeza MTP del modelo base (tag `speculative-decoding`, `mtp`).
- Razonamiento y generación de código: heredados del modelo base, aunque el propio autor recomienda el checkpoint hermano (NVFP4 con densas BF16) para código por su menor divergencia.
- El checkpoint no añade capacidades nuevas respecto al modelo base; su valor es la eficiencia de inferencia, no capacidades.
- Soporte de tool calling, agentes y modo thinking: no disponible en la información aportada (el README indica que no hay plantilla de chat Jinja y que la codificación de mensajes se hace con `encoding_qwen4.py` sin modificar).

## Casos de uso
- Inferencia local en GPU de 24 GB: el propósito declarado del checkpoint; permite servir el modelo completo (56,8 mil millones de parámetros en disco, 34,8 GB) en una RTX 5090 Laptop mediante offload por niveles de los expertos, algo inviable en BF16.
- Servidor local compatible con APIs estándar: el script `serve.sh` levanta un servidor en `127.0.0.1:30000` con APIs compatibles con OpenAI y Anthropic y 4 sesiones simultáneas, útil para integrar el modelo en herramientas como editores de código o asistentes locales.
- Chat multimodal local: al conservar la torre de visión (en MXFP8/NVFP4), se puede usar para descripción y análisis de imágenes junto a texto en estaciones de trabajo de consumo.
- Servir varios usuarios en una sola GPU de portátil: con 4 sesiones el throughput agregado medido es de 203 tok/s, adecuado para pequeños despliegues caseros o de laboratorio.
- Investigación en cuantización MoE: el pipeline documentado (receta, scripts de verificación, manifiesto sha256, registro de lo que no funcionó en NEGATIVE.md) sirve como referencia reproducible para estudiar cuantización NVFP4 de expertos con matriz de importancia.
- Prototipado de decodificación especulativa con MTP: la cabeza MTP y el motor Flare permiten experimentar con decoding multi-token en modelos MoE cuantizados de gran tamaño.

## Benchmarks y rendimiento
No se ejecutaron benchmarks de tareas (el autor lo indica explícitamente: "No task benchmarks were run"). La evaluación publicada mide la divergencia KL entre la distribución de siguiente token del modelo BF16 y la del checkpoint servido, en 1.116 posiciones fijas (744 de wikitext-2 test y 372 de código C++) con contextos de 2.112 a 4.095 tokens, sobre una RTX 5090 Laptop GPU (24 GB) con Flare, 4 sesiones y offload por niveles. Como Flare devuelve solo los 1.024 tokens superiores, la KL es una cota inferior. Datos de la tabla del autor:

| Checkpoint en Flare | prose KL | code KL | prose top-1 | code top-1 | decode, 1 sesion | 4 sesiones agregado |
|---|---|---|---|---|---|---|
| NVFP4, BF16 dense (checkpoint hermano) | 0,0494 ± 0,0009 | 0,0421 ± 0,0020 | 92,1% | 96,6% | 94 tok/s | 175 tok/s |
| NVFP4, MXFP8 dense (este checkpoint) | 0,0587 ± 0,0009 | 0,0818 ± 0,0047 | 91,2% | 95,8% | 120 tok/s | 203 tok/s |
| Mismos expertos con activaciones 4-bit (W4A4), MXFP8 dense | 0,0835 ± 0,0020 | 0,0917 ± 0,0080 | 89,2% | 95,5% | 117 tok/s | 224 tok/s |

Tiempo en frío hasta el primer token con un prompt de 120k tokens: 34,2 s para este checkpoint (MXFP8 dense) frente a 40,9 s del hermano con densas BF16.

## Requisitos de hardware
- VRAM: diseñado para una GPU de 24 GB; en la configuración medida, 14 GiB de expertos residen en GPU y el resto se gestiona con offload por niveles (tiered MoE offload) de Flare.
- GPU medida: NVIDIA RTX 5090 Laptop GPU (24 GB, arquitectura Blackwell). El formato NVFP4 está orientado a Blackwell; no hay datos de compatibilidad con Ampere/Hopper u otras arquitecturas.
- Cabe en GPUs de consumo de 24 GB (RTX 4090/5090) según el diseño declarado por el autor, aunque solo hay mediciones en RTX 5090 Laptop; no hay datos para GPUs de menor VRAM.
- Despliegue: construido para Flare (hyperflare-inference) con la receta del repo `avifenesh/qwen4-flare-recipe` (`build.sh`, `export.sh speed`, `serve.sh speed`), que fija revisiones concretas, incluida una rama fork con offload por niveles para expertos W4A16 (hay PRs abiertos upstream, como hyperflare-recipes#169). No probado con otros motores: SGLang 0.5.24 no sabe leer la tabla n-grama NVFP4 de este layout; vLLM y SGLang funcionaron con los mismos pesos desde directorios con un layout distinto.
- Rendimiento medido: 120 tok/s de decode con 1 sesión y 203 tok/s agregados con 4 sesiones; 34,2 s de tiempo en frío hasta el primer token con un prompt de 120k tokens. Datos de un solo arranque de servidor, un solo portátil y un perfil de potencia, según advierte el autor.
- Muestreo recomendado (según la model card del modelo base): temperatura 1,0, top_p 0,95, top_k 20.

## Comparativa con modelos similares

| Modelo | Parametros | Cuantizacion | Rendimiento medido | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Avifenesh/Qwen4-35B-A3B-NVFP4-MXFP8-Flare (este) | 56,8B (safetensors) | NVFP4 expertos + MXFP8 densas, W4A16 | 120 tok/s (1 sesion), 203 tok/s (4 sesiones) | Apache-2.0 | Hugging Face, con receta de Flare |
| Avifenesh/Qwen4-35B-A3B-NVFP4 | 56,8B (safetensors) | NVFP4 expertos + BF16 densas, W4A16 | 94 tok/s (1 sesion), 175 tok/s (4 sesiones); ~20% mas lento, mejor fidelidad en codigo | Apache-2.0 | Hugging Face, con receta de Flare |
| Qwen/Qwen4-35B-A3B (base) | 35B nominales (MoE) | BF16 | no disponible | Apache-2.0 | Hugging Face |
| Variante W4A4 medida por el autor | mismos pesos | NVFP4 expertos + activaciones 4-bit | 117 tok/s (1 sesion), 224 tok/s (4 sesiones); mayor divergencia | Apache-2.0 | No publicada como checkpoint (solo medida) |

## Limitaciones y advertencias
- Sesgos: no disponible; no se documentan sesgos específicos, aunque hereda los del modelo base Qwen4-35B-A3B, que tampoco los detalla en la información aportada.
- Alucinación: riesgo inherente a todo LLM; la evaluación de este checkpoint es de divergencia de siguiente token, no de calidad de tarea, por lo que no hay garantías de exactitud factual.
- Fidelidad: la KL en código (0,0818) es casi el doble que la del checkpoint hermano con densas BF16 (0,0421); el propio autor recomienda ese otro checkpoint para tareas de código.
- Contexto e idiomas: la longitud de contexto oficial y los idiomas soportados no constan en la información aportada. La evaluación usó contextos de hasta 120k tokens en prompt, pero sin verificar límites.
- Compatibilidad de motores: solo probado con Flare (y con una rama fork de la receta, no upstream); SGLang 0.5.24 no soporta la tabla n-grama NVFP4 de este layout y vLLM/SGLang requieren directorios con layout distinto.
- Sin plantilla de chat Jinja: la codificación de mensajes depende de `encoding_qwen4.py`; integrarlo en stacks que asuman chat templates estándar puede requerir adaptación.
- Rigor estadístico limitado: mediciones en un solo portátil, un perfil de potencia, un arranque de servidor por checkpoint para las cifras de velocidad, y KL acotada inferiormente por el top-1.024 de Flare.
- Licencia: Apache-2.0, sin restricciones de uso comercial conocidas; el checkpoint hereda la licencia del modelo base.
- Descargas y adopción: 0 descargas y 0 likes en el momento de la ficha; es un proyecto de un autor individual sin auditoría externa.

## Enlaces
- Ficha del modelo: https://huggingface.co/Avifenesh/Qwen4-35B-A3B-NVFP4-MXFP8-Flare
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Checkpoint hermano (mayor fidelidad): https://huggingface.co/Avifenesh/Qwen4-35B-A3B-NVFP4
- Receta de despliegue: https://github.com/avifenesh/qwen4-flare-recipe
- Motor Flare: https://github.com/NVIDIA/hyperflare-inference
- Recetas upstream de Flare: https://github.com/local-inference-lab/hyperflare-recipes
- PR de offload por niveles en recetas upstream: https://github.com/local-inference-lab/hyperflare-recipes/pull/169
- Cuantizador NVFP4 de llama.cpp: https://github.com/ggml-org/llama.cpp/pull/25153
