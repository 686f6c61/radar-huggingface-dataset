# infosave/Qwen4-35B-A3B-Blackwell-cmf

## Resumen

Qwen4-35B-A3B-Blackwell-cmf es una cuantización en formato CMF con precisión NVFP4 del modelo base Qwen4-35B-A3B, publicada por el usuario infosave. El modelo base es un transformer de arquitectura MoE (mixture of experts) con 35.000 millones de parámetros totales y 3.000 millones activos por token, desarrollado por Qwen (Alibaba). Esta versión cuantizada está optimizada específicamente para tarjetas NVIDIA Blackwell (compute capability 12.0: RTX 50 y RTX PRO Blackwell), almacenando los expertos en NVFP4, el formato de 4 bits que los tensor cores de esas GPU multiplican directamente.

La relevancia de esta publicación radica en que permite ejecutar un modelo MoE de 35B en una GPU de consumo o workstation Blackwell con tan solo 21-25 GB de VRAM, gracias a la cuantización NVFP4 y a la decodificación especulativa con dos drafters (DFlash 2 y la cabeza MTP del propio modelo). El motor de inferencia es `cortiq`, un runtime escrito en Rust sin dependencias de Python, con servidor compatible con la API de OpenAI. El repositorio ocupa 33,9 GB e incluye tres archivos `.cmf` (modelo principal y dos drafters).

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mixture of experts) |
| Parámetros totales | 35B (según nombre del modelo) |
| Parámetros activos | 3B (según nombre del modelo) |
| Longitud de contexto | 131.072 tokens (configurable con `CMF_MAX_SEQ`; por defecto 32.768) |
| Tipos de cuantización | NVFP4 (FP4 de 4 bits para Blackwell); el repo hermano ofrece `q4tp` |
| Idiomas soportados | inglés (en), ruso (ru), chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | CMF (archivos `.cmf` con verificación `.sha256`) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B emplea una arquitectura de mezcla de expertos (MoE) con 35.000 millones de parámetros totales y 3.000 millones activos por token, lo que permite un coste computacional por token equivalente a un modelo denso de 3B. Esta cuantización concreta almacena los pesos de los expertos en NVFP4, un formato de 4 bits con escala por bloque que los tensor cores de NVIDIA Blackwell multiplican de forma nativa, evitando la deconversión a FP16/BF16 durante la inferencia. El modelo incluye una cabeza MTP (multi-token prediction) que actúa como drafter para decodificación especulativa, complementada por un segundo drafter externo llamado DFlash 2.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si el modelo base empleó RLHF o DPO, ya que la model card de esta cuantización no los detalla. La precisión de la cuantización se ha evaluado mediante perplejidad sobre wikitext-2 (6,787) y código fuente (2,947), frente a 6,818 y 2,960 del archivo `q4tp`. La divergencia KL media frente a un forward en PyTorch f32 sobre los pesos bf16 originales es de 0,057 para NVFP4.

## Capacidades

- Generación de texto en inglés, ruso y chino.
- Razonamiento configurable mediante niveles de esfuerzo (`xhigh`, `high`, `low`, `off`) y modo thinking con etiquetas think.
- Generación de código, con rendimiento medido en tareas de programación (decode de 451 tok/s en prompts cortos de código).
- Generación de JSON estructurado con alto throughput (573 tok/s en modo greedy).
- Decodificación especulativa con dos drafters (DFlash 2 por defecto y cabeza MTP del modelo).
- Servidor HTTP compatible con la API de OpenAI (`/v1/chat/completions`, `/v1/completions`, `/v1/models`, `/healthz`) con streaming.
- Soporte de prompts largos de hasta 131.072 tokens (configurable).
- No se menciona soporte de tool calling, function calling, agentes, visión ni audio en la información disponible.

## Casos de uso

- **Asistente de código en local**: con 451 tok/s de decode en prompts cortos y 334 tok/s en prompts de 15.900 tokens, el modelo es adecuado para autocompletado y generación de funciones en un IDE local sobre una RTX PRO 6000 o RTX 50 con 24 GB de VRAM.
- **Generación de JSON estructurado a alta velocidad**: los 573 tok/s en modo JSON lo hacen apto para pipelines de extracción de datos estructurados o rellenado de formularios donde la latencia importa.
- **Procesamiento de documentos largos**: con contexto de hasta 131.072 tokens y 271 tok/s de decode en prompts de 33.000 tokens, puede resumir o analizar repositorios de código o contratos extensos en una sola pasada.
- **Servidor de inferencia compatible con OpenAI**: el modo `cortiq serve` expone una API compatible con OpenAI, permitiendo sustituir llamadas a la nube por inferencia local en aplicaciones existentes sin cambiar el código cliente.
- **Atención al cliente multilingüe**: soporta inglés, ruso y chino, lo que permite desplegar un chatbot multi-turno con contexto largo (32.768 tokens por defecto) para usuarios de esas tres lenguas.
- **Razonamiento con esfuerzo configurable**: los niveles `xhigh`/`high`/`low`/`off` permiten ajustar el coste de razonamiento por consulta, útil en aplicaciones donde se necesita equilibrar latencia y precisión.
- **Despliegue en estaciones de trabajo Blackwell**: con 21 GB de VRAM (limitando con `CMF_GPU_VRAM_MB=22000`) cabe en tarjetas de 24 GB, habilitando inferencia local de un MoE de 35B sin servidor dedicado.

## Benchmarks y rendimiento

Rendimiento medido en una RTX PRO 6000 Blackwell (96 GB) con `cortiq serve`, una petición a la vez, hasta 1.024 tokens nuevos, greedy y thinking desactivado salvo indicación:

| Decode (tok/s) | Conversación | JSON | Prosa |
|---|---:|---:|---:|
| DFlash 2 (por defecto) | 332 | 573 | 261 |
| Cabeza MTP | 310 | 428 | 270 |
| Sin drafters | 206 | 206 | 208 |
| DFlash 2, temp 0.7, top-p 0.95 | 258 | 378 | 212 |
| DFlash 2, thinking activado | 337 | 618 | 263 |

Rendimiento por longitud de prompt (tarea de código, 256 tokens nuevos, greedy, media de dos ejecuciones):

| Prompt (tokens) | Primer token (s) | Prompt (tok/s) | Decode (tok/s) | VRAM (GB) |
|---:|---:|---:|---:|---:|
| 116 | 0,04 | 2.900 | 451 | 24,0 |
| 1.085 | 0,09 | 11.540 | 359 | 24,0 |
| 4.082 | 0,21 | 19.070 | 354 | 24,0 |
| 7.937 | 0,44 | 18.160 | 361 | 24,0 |
| 15.914 | 0,88 | 18.050 | 334 | 24,7 |
| 32.988 | 1,92 | 17.190 | 271 | 25,2 |
| 60.038 | 3,57 | 16.800 | 224 | 27,3 |

Precisión (perplejidad sobre seis ventanas de 16.384 tokens, drafters desactivados):

| Archivo | wikitext-2 | Código fuente |
|---|---:|---:|
| `nvfp4` | 6,787 | 2,947 |
| `q4tp` | 6,818 | 2,960 |

Divergencia KL media frente a PyTorch f32 sobre pesos bf16 originales (32 posiciones de respuesta): 0,057 para `nvfp4` y 0,092 para `q4tp`.

## Requisitos de hardware

- **VRAM estimada**: 25 GB con prompts de hasta 33.000 tokens; 21 GB con `CMF_GPU_VRAM_MB=22000` para tarjeta de 24 GB.
- **Memoria de sistema**: 11,4 GB para la tabla de n-gramas que permanece en RAM.
- **GPU recomendadas**: NVIDIA Blackwell con compute capability 12.0 (RTX 50, RTX PRO Blackwell). Solo se ha medido en RTX PRO 6000 Blackwell (96 GB).
- **Compatibilidad con consumer GPU**: sí, en tarjetas Blackwell de 24 GB limitando la VRAM con `CMF_GPU_VRAM_MB=22000` (rendimiento reducido: 312/544/246 tok/s en conversación/JSON/prosa y 1,50 s para un prompt de 16.700 tokens).
- **Opciones de despliegue**: `cortiq` (motor Rust con soporte CUDA, rama `qwen4-blackwell`, release 0.9.44 no lee NVFP4); servidor compatible con OpenAI. Para otras tarjetas, Mac o CPU, el autor remite al repo `Qwen4-35B-A3B-cmf`.
- **Requisitos de software**: driver con CUDA 12.9 o superior y `libnvrtc` 12.9 o superior en el library path.
- **Latencia y throughput**: primer token en 0,04 s para prompt de 116 tokens y 3,57 s para 60.038 tokens; decode entre 224 y 451 tok/s según longitud de prompt.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Qwen4-35B-A3B-Blackwell-cmf (NVFP4) | 35B totales / 3B activos | 131.072 | Apache 2.0 | Hugging Face (infosave) |
| Qwen4-35B-A3B-cmf (`q4tp`) | 35B totales / 3B activos | no disponible | Apache 2.0 | Hugging Face (infosave) |
| Qwen4-35B-A3B (bf16 original) | 35B totales / 3B activos | no disponible | Apache 2.0 | Hugging Face (Qwen) |

La comparativa se limita a las variantes del mismo modelo base, ya que la información disponible no incluye datos de modelos alternativos de la misma categoría. El archivo NVFP4 presenta perplejidad ligeramente inferior (6,787 frente a 6,818 en wikitext-2) y menor divergencia KL (0,057 frente a 0,092) que el archivo `q4tp`, a cambio de requerir hardware Blackwell específicamente.

## Limitaciones y advertencias

- **Restricción de hardware**: solo funciona en tarjetas NVIDIA Blackwell (compute capability 12.0); no es compatible con Ampere, Ada, Hopper ni GPUs de otros fabricantes. Para otros entornos el autor remite a otro repositorio.
- **Motor de inferencia no estándar**: requiere `cortiq` compilado desde la rama `qwen4-blackwell`; la release 0.9.44 no lee archivos NVFP4. No se menciona compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- **Idiomas limitados**: solo inglés, ruso y chino; no se declara soporte de español ni de otros idiomas.
- **Riesgo de alucinación**: no se han publicado evaluaciones de tasas de alucinación ni benchmarks de razonamiento (MMLU, HumanEval, GSM8K) en la información disponible.
- **Sesgos**: no se documentan sesgos conocidos en la model card.
- **Servidor sin autenticación**: por defecto `cortiq serve` escucha en todas las interfaces y no comprueba API key; se recomienda `--host 127.0.0.1` en entornos locales.
- **Primer arranque lento**: la compilación de kernels CUDA en el primer inicio tarda más de un minuto (se cachea en `~/.cache/cortiq/cuda`).
- **Dependencia de nombres de archivo**: los tres archivos `.cmf` deben estar en la misma carpeta porque los drafters se localizan por nombre.
- **Licencia Apache 2.0**: permite uso comercial sin restricciones adicionales declaradas, pero conviene verificar la licencia del modelo base Qwen4-35B-A3B.

## Enlaces

- Hugging Face: https://huggingface.co/infosave/Qwen4-35B-A3B-Blackwell-cmf
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Repositorio cortiq/CMF: https://github.com/infosave2007/cmf
- Variante para otras tarjetas: https://huggingface.co/infosave/Qwen4-35B-A3B-cmf
