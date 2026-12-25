# BNENGL/NemoChonk-Nano-95B-A7B-24GB-GGUF

## Resumen

NemoChonk-Nano-95B-A7B-24GB-GGUF es una cuantización GGUF podada a nivel de expertos del modelo mistralai/NemoChonk-Nano-95B-A7B-Preview, publicada por el usuario BNENGL. Se trata de una arquitectura MoE (mixture of experts) de Mistral con 512 expertos enrutados por capa, de los cuales esta build conserva 384 y mantiene 10 activos por token, con un total declarado de 95B parámetros y 7B activos (según el nombre del modelo; no verificado en la información disponible). El objetivo explícito es ejecutar el modelo completo, con contexto de 128k y la cabeza MTP (multi-token prediction), en una única GPU de 24 GB como una RTX 3090 o RTX 4090.

La relevancia de esta ficha está en la estrategia de compromiso aplicada: en lugar de reducir expertos agresivamente y subir los bits por peso, el autor mantiene 384 expertos a 2 bits (IQ2_XXS) con matriz de importancia y tronco en Q5_K, y documenta que podas más agresivas (256 expertos a 4 bits) rompen la sintaxis del código generado. El resultado, según la model card, alcanza 0.841 en HumanEval+ y 0.738 en MBPP+ con razonamiento "low", frente a 0.896/0.804 del modelo completo en ~50 GiB. El archivo principal ocupa 20,7 GiB dentro de un repositorio de 22,2 GB.

El modelo está especializado en código, es solo texto (sin visión) y está orientado a llama.cpp con soporte de MTP; su licencia es mistral-5-ecosystem-open-weight-license, que exige revisar los términos antes de uso comercial.

## Especificaciones tecnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer MoE con 512 expertos enrutados por capa (384 conservados en esta build), 10 activos por token; cabeza MTP (multi-token prediction) integrada |
| Parámetros totales | 95B (según nombre del modelo; recuento no verificado) |
| Parámetros activos | 7B (según nombre del modelo; recuento no verificado) |
| Longitud de contexto | 128k nativo en GPU (131.072 tokens); hasta 512k con caché de expertos en RAM y KV en 8 bits; 1M probado sin éxito |
| Tipos de cuantizacion | GGUF: expertos IQ2_XXS (primeras y últimas dos capas MoE en IQ2_S), tronco Q5_K, salida y embeddings Q6_K, KV cache opcional q8_0 |
| Idiomas soportados | Inglés (en); prompts de prueba también en alemán según la model card |
| Licencia | mistral-5-ecosystem-open-weight-license (campo license: other) |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

Esta build parte del checkpoint mistralai/NemoChonk-Nano-95B-A7B-Preview en formato MXFP4 y aplica una poda de expertos basada en el método REAP (paper arXiv:2510.13999), concretamente una variante con la métrica `weighted_ean_up_rms_sum` (peso del router multiplicado por la norma de la salida proyectada del experto, sumado sobre ~375.000 tokens de calibración). La calibración está compuesta en un 80 % por código (soluciones de Codeforces, mayoritariamente C++; trayectorias de agente de SWE-Gym) y un 20 % por chat. Los expertos conservados (384 de 512 por capa MoE) se copian byte a byte desde el checkpoint MXFP4 antes de recuantizar, y los expertos de la cabeza MTP se seleccionan por energía de activación con `llama-imatrix --nextn`.

El autor documenta una divergencia KL respecto al modelo completo de 0,381 y una coincidencia de top-1 del 83,8 % sobre 33.000 tokens de código de repositorios posteriores a la publicación del modelo base, y advierte de que la KL no predice qué build funciona en código real (la build B tenía mejor KL, 0,29, pero fallaba en sintaxis). La innovación técnica destacable es la combinación de poda moderada con expertos a 2 bits y decodificación especulativa mediante MTP (`--spec-type draft-mtp --spec-draft-n-max 3`), que permite el rendimiento de ~140 tok/s citado en GPU única.

## Capacidades

- Generación de código: principal fortaleza declarada; HumanEval+ 0.841 y MBPP+ 0.738 en esta build con razonamiento "low".
- Generación de texto y diálogo en inglés (pipeline `text-generation`, etiqueta `conversational`).
- Modo de razonamiento configurable (`--reasoning-effort low` / `high`); el modo `low` es obligatorio para mantener calidad, ya que con `high` la build puntúa 0.774 en HumanEval+.
- Decodificación especulativa mediante cabeza MTP integrada en llama.cpp.
- Contexto largo: recuperación tipo needle in a haystack verificada con un código oculto en fuente Python hasta 512k tokens (falla a 1M).
- Tool calling y function calling: no disponible en la documentación de esta build.
- Capacidades de agente multi-paso: no documentadas como tales, aunque la calibración incluyó trayectorias de agente de SWE-Gym.
- Multilingüe: solo inglés declarado; se probaron además 50 instrucciones en alemán con resultados degradados.
- Visión: eliminada explícitamente (modelo solo texto).

## Casos de uso

- Autocompletado y generación de código en una estación de trabajo con una RTX 3090 o 4090: la build cabe entera en 20,1 GiB de VRAM junto con 128k de contexto y rinde ~140 tok/s, lo que permite asistencia interactiva sin servidor dedicado.
- Revisión y recuperación de código en repositorios largos: con 128k de contexto en GPU puede cargar archivos completos y varios módulos a la vez para razonar sobre dependencias, con 1.660 tok/s de lectura de prompt en la ventana mencionada.
- Análisis de codebases a escala de repositorio completo: el modo de 512k con expertos en RAM (unos 17 GB) y KV en 8 bits permite pasadas largas sobre fuentes extensas en una máquina con 30 GB de RAM, a costa de 9,5 minutos de lectura de prompt y 30 tok/s de generación.
- Generación de soluciones en pipelines de competición o problemas algorítmicos: la calibración con soluciones de Codeforces (C/C++) y el resultado en HumanEval+/MBPP+ lo hacen adecuado para problemas de programación bien especificados.
- Extracción de patrones y cadenas de texto dentro de código: el caso needle in a haystack con una palabra oculta en fuente Python lo valida como herramienta de búsqueda semántica sobre código hasta 512k tokens.
- Prototipado de agentes de edición de código en un solo equipo: la cocina de calibración incluye trayectorias SWE-Gym, lo que lo hace utilizable como generador de parches en experimentos locales, aunque el soporte de tool calling no está documentado.
- Inferencia offline de bajo presupuesto: un único archivo GGUF de 20,7 GiB con llama.cpp permite servir texto generado sin infraestructura en la nube, opcionalmente con `--cpu-moe` para descargar expertos a RAM.

## Benchmarks y rendimiento

La model card publica resultados de evalplus 0.3.1 (greedy pass@1, límite de 8.192 tokens de respuesta, respuestas truncadas contadas como fallo):

| Modelo | Memoria GPU | Razonamiento | HumanEval+ | MBPP+ | Respuestas truncadas |
|---|---|---|---|---|---|
| Modelo completo, ggml-org MXFP4 GGUF | ~50 GiB | high (por defecto) | 0.896 | 0.804 | 4 % / 3 % |
| Esta build (REAP384) | 20,1 GiB | low | 0.841 | 0.738 | 8 % / 8 % |
| Esta build (REAP384) | 20,1 GiB | high | 0.774 | 0.725 | 17 % / 13 % |

Rendimiento en una RTX 3090 (128k en GPU, bin del autor): 142 tok/s a 32k, 140 tok/s a 64k y 128k, 103 tok/s a 256k con `--n-cpu-moe 8`. Prueba needle in a haystack (código oculto en Python, tiempos por prompt completo en equipo con 30 GB de RAM sin MTP):

| Contexto | Aguja al 10 % / 50 % / 90 % | Lectura de prompt | Generación |
|---|---|---|---|
| 128k (todo en GPU) | encontrada al 50 % | 1.660 tok/s · 1,2 min | 92 tok/s |
| 256k | encontrada al 50 % | 1.400 tok/s · 3 min | 47 tok/s |
| 512k | encontrada en los tres | 860 tok/s · 9,5 min | 30 tok/s |
| 1M | no encontrada | 460 tok/s · 35 min | 18 tok/s |

Prompts generales: 50 de IFEval en inglés y 50 instrucciones en alemán con límite de 4.096 tokens → 35 % de bucle o truncado, frente al 21 % del modelo completo. No se publican MMLU, GSM8K ni otros benchmarks en la información disponible.

## Requisitos de hardware

- VRAM para inferencia: 20,1 GiB con todo en GPU según la model card (archivo de 20,7 GiB); el repositorio ocupa 22,2 GB.
- GPU recomendadas: RTX 3090 y RTX 4090 (24 GB), hardware objetivo explícito; no se documentan pruebas en A100, H100 ni outras GPUs.
- Cabe en consumer GPU de 24 GB; no se indica si cabe en GPUs de 16 GB o menos.
- Despliegue: llama.cpp con `llama-server` y soporte built-in de NemoChonk y MTP (rama ggml-org/llama.cpp, PRs #35028 y #35052, probado en el commit `20dfac56`). Requiere `--reasoning-effort low` para calidad. LM Studio y Ollama no están probados. vLLM, TGI y llama-cpp-python no están documentados.
- Configuraciones documentadas: `-ngl 99 -fa on -c 131072` para 128k en GPU; `--cpu-moe --moe-cache-fit -ctk q8_0 -ctv q8_0 -c 524288` para 512k con expertos en RAM (~17 GB) y 30 GB de RAM total.
- Rendimiento: ~140 tok/s en RTX 3090 a 128k; 103 tok/s a 256k con `--n-cpu-moe 8`; 30 tok/s a 512k en modo mmap de expertos.

## Comparativa con modelos similares

| Modelo | Tamaño | Formato | Contexto | HumanEval+ | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Esta build (BNENGL REAP384) | 95B totales / 7B activos (no verificado) | GGUF IQ2_XXS | 128k GPU, 512k con caché | 0.841 (low) | mistral-5-ecosystem-open-weight-license | HF, llama.cpp |
| mistralai/NemoChonk-Nano-95B-A7B-Preview (modelo base) | 95B totales / 7B activos (no verificado) | safetensors / MXFP4 | no disponible | 0.896 (high) | no disponible en esta información | HF |
| Contour C2 Lite-NemoChonk-Nano-95B-A7B-GGUF | 95B totales / 7B activos (no verificado) | GGUF all-expert | 128k | no publicado | no disponible en esta información | HF; 51 tok/s en RTX 3090 (llama.cpp) |
| ggml-org MXFP4 GGUF del modelo base | 95B totales / 7B activos (no verificado) | GGUF MXFP4, ~50 GiB | no disponible | 0.896 | no disponible en esta información | ~50 GiB VRAM necesaria |

## Limitaciones y advertencias

- Especializada en código: en instrucciones generales alcanza un 35 % de bucle o truncado frente al 21 % del modelo completo; para chat general el autor recomienda una cuantización mayor del modelo completo.
- Obligatorio usar `--reasoning-effort low`: con `high` pierde 0,067 en HumanEval+ y 0,013 en MBPP+.
- Solo texto: la visión fue eliminada en el procedimiento de build.
- Idiomas: inglés como único idioma declarado; con instrucciones en alemán se degrada notablemente.
- Riesgo de alucinación y de bucles: el propio autor contabiliza truncados y bucles (8 % de respuestas truncadas en código, 35 % en prompts generales), lo que debe tratarse como riesgo de producción.
- Contexto: a 1M tokens el modelo falla el needle in a haystack y continúa el código en lugar de responder; el techo práctico documentado es 512k.
- Compromiso de calidad: frente al modelo completo pierde 0,055 en HumanEval+ y 0,066 en MBPP+; las podas más agresivas rompen sintaxis, por lo que no conviene asumir que variantes con menos expertos mantengan calidad.
- Requiere builds muy recientes de llama.cpp con soporte MTP y NemoChonk; LM Studio y Ollama no han sido probados.
- Licencia mistral-5-ecosystem-open-weight-license (license: other): no es una licencia permisiva estándar y debe revisarse antes de uso comercial.
- Recuento de parámetros no verificado en la información disponible; no debe deducirse VRAM a partir del nombre del modelo, sino del tamaño del archivo y del dato de 20,1 GiB proporcionado.

## Enlaces

- Repositorio HF: https://huggingface.co/BNENGL/NemoChonk-Nano-95B-A7B-24GB-GGUF
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Alternativa all-expert citada: https://huggingface.co/nivhypyr/Contour-C2-Lite-NemoChonk-Nano-95B-A7B-GGUF
- Paper REAP: https://arxiv.org/abs/2510.13999
- PR de llama.cpp con MTP: https://github.com/ggml-org/llama.cpp/pull/35028
- PR de llama.cpp con MTP: https://github.com/ggml-org/llama.cpp/pull/35052
- Licencia (referenciada como LICENSE.md en el repositorio HF)
