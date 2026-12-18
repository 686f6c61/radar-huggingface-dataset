# BobClawblaw/MiniMax-M3.1-Flash-MLX-mix256k

## Resumen

MiniMax-M3.1-Flash-MLX-mix256k es un checkpoint comunitario derivado de MiniMaxAI/MiniMax-M3.1-Flash (revision 54e4e69d), publicado por el usuario BobClawblaw. Se trata de una conversión con pérdida (lossy) del modelo original a cuantización afín de MLX, empaquetada para el motor Metal nativo de TensorFold (familia `minimax_m3`), con el objetivo de servir el modelo en un único Apple M5 Ultra con 256 GB de memoria unificada.

El checkpoint conserva la arquitectura del modelo base, un modelo multimodal de tipo `minimax_m3_vl` con mezcla de expertos (MoE) y torre de visión, pero redistribuye la precisión de forma selectiva: los expertos enrutados usan 3 o 4 bits, mientras que atención, capas densas, embeddings y cabeza de salida se mantienen en 8 bits. El repositorio ocupa aproximadamente 203,1 GB e incluye además dos cabezas drafter (DSpark y DFlash2) para decodificación especulativa.

Su relevancia radica en que permite ejecutar un modelo de gran tamaño y ventana de contexto muy amplia (147.456 tokens con caché KV en bf16 exacto) en hardware Apple Silicon de gama alta, algo que el release original en NVFP4/MXFP8 no permite directamente. No obstante, el checkpoint no es compatible con mlx-lm ni mlx-vlm: requiere el motor TensorFold.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal (`model_type` `minimax_m3_vl`, LM bajo `text_config`) con torre de visión y proyector |
| Parametros totales | No disponible (el recuento de parámetros del repo no está verificado) |
| Parametros activos | No disponible |
| Longitud de contexto | 147.456 tokens con caché KV bf16 exacto en 256 GB (el nombre "mix256k" proviene de los 262.144 tokens que daba una caché int8) |
| Tipos de cuantizacion | Afín MLX: expertos enrutados 4-bit (grupos de 128) y 3-bit (grupos de 64); atención, experto compartido, capas densas, embeddings y cabeza de salida 8-bit (grupos de 64); router fp32; torre de visión y proyector bf16 |
| Idiomas soportados | No disponible |
| Licencia | MiniMax Community License (uso no comercial gratuito; uso comercial sujeto a atribución y aviso o autorización); el drafter DFlash2 es Apache-2.0 |
| Formato de pesos | safetensors (MLX affine quantization), librería `tensorfold`; ficheros `model-vision.safetensors`, `model-dspark.safetensors`, `model-dflash2.safetensors` |

## Arquitectura y entrenamiento

El modelo base es un transformer con mezcla de expertos y capacidades de visión (identificador `minimax_m3_vl`). El checkpoint no ha sido reentrenado: es una conversión con pérdida de los pesos del release original. Los expertos enrutados, publicados en NVFP4, se reajustaron por mínimos cuadrados a cuantización afín de 4 bits (grupos de 128) en las capas 22, 24 y 59, y de 3 bits (grupos de 64) en las otras 57 capas; las escalas y sesgos se ajustaron a los valores NVFP4 en lugar de aplicar un redondeo simple. La atención (proyecciones q, k, v y las del indexador "lightning"), el experto compartido, las capas densas, los embeddings y la cabeza de salida provienen de MXFP8 y se cuantizaron a 8 bits afín (grupos de 64). El router se mantiene en fp32 y la torre de visión y el proyector en bf16 (convolución de parches en fp32).

El checkpoint incluye dos drafters para decodificación especulativa: la cabeza DSpark del propio release y el modelo incoai/MiniMax-M3.1-Flash-DFlash2 (revisión ac07a7c1, Apache-2.0), con sus proyecciones en el mismo formato afín. El motor carga solo uno de los dos. No se dispone de datos sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO en el modelo base.

## Capacidades

- Generación de texto y razonamiento en un modelo de tipo MoE de gran escala (capacidades heredadas del release MiniMax-M3.1-Flash).
- Procesamiento multimodal: incluye torre de visión y proyector en bf16, por lo que soporta entrada de imágenes.
- Ventana de contexto muy amplia: hasta 147.456 tokens con caché KV en bf16 exacto en un M5 Ultra de 256 GB.
- Decodificación especulativa mediante dos drafters opcionales (DSpark y DFlash2), que el motor selecciona.
- Indexador de atención tipo "lightning" (presente en las proyecciones cuantizadas del checkpoint).
- Soporte de tool calling, agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible en la información proporcionada.
- Modo de pensamiento (etiquetas think): no disponible en la información proporcionada.

## Casos de uso

- Procesamiento de documentos largos en local: con 147.456 tokens de contexto y caché KV bf16 exacto, el modelo puede analizar contratos, informes o bases de código extensas en un único M5 Ultra sin fragmentar el contexto.
- Análisis de imágenes con contexto textual largo: la torre de visión en bf16 permite combinar capturas, diagramas o páginas escaneadas con preguntas sobre documentos completos.
- Asistente de investigación en estación de trabajo Apple: al ejecutarse sobre Metal nativo, permite flujos de resumen y extracción de información sin depender de servicios en la nube.
- Evaluación de cuantizaciones y motores: el checkpoint publica métricas de divergencia KL y acuerdo top-1 frente a los pesos NVFP4 del release, lo que lo convierte en referencia para comparar recetas de cuantización en MLX.
- Experimentación con decodificación especulativa: la inclusión de dos drafters (DSpark y DFlash2) permite medir el impacto en latencia de cada uno en el mismo entorno.
- Prototipado de pipelines multimodales en investigación: bajo licencia comunitaria no comercial, es adecuado para pruebas académicas de razonamiento sobre imagen y texto con ventanas muy grandes.
- Inferencia privada con datos sensibles: al ejecutarse íntegramente en hardware local, evita el envío de datos a APIs externas en escenarios de análisis confidencial.

## Benchmarks y rendimiento

El autor publica métricas de calidad de la cuantización frente a los pesos NVFP4 del release original, medidas como divergencia KL del siguiente token y acuerdo top-1 sobre las 1.024 posiciones de una conversación, con teacher forcing y caché KV bf16 exacto (motor cb35b7c28):

| Checkpoint | Mean KL | Top-1 agreement |
|---|---|---|
| mix34 | 0,244 | 80,7 % |
| mix256k | 0,295 | 78,4 % |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible. La receta enlazada (recipes.c21r.com) reporta suites de calidad y velocidades, pero sus valores no están incluidos en la información proporcionada.

## Requisitos de hardware

- Memoria: el checkpoint ocupa aproximadamente 189 GiB en total (DSpark y DFlash2 incluidos), dentro de un repositorio de 203,1 GB. El autor lo dimensiona para un Apple M5 Ultra con 256 GB de memoria unificada.
- Ventana de contexto en ese hardware: 147.456 tokens con caché KV bf16 exacto; el nombre "mix256k" alude a los 262.144 tokens que permitía una caché int8.
- GPU: no está pensado para GPU NVIDIA; el motor es Metal nativo (Apple Silicon). No hay datos de VRAM para CUDA.
- Compatibilidad: no carga en mlx-lm ni en mlx-vlm; requiere la familia `minimax_m3` de TensorFold (pull request #1235, en revisión).
- Despliegue: TensorFold con la receta BobClawblaw/minimax-m31-flash-mlx-m5-ultra. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la información proporcionada; la receta reporta velocidades, pero no sus cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Calidad | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MiniMax-M3.1-Flash-MLX-mix256k | No disponible | 147.456 tokens (256 GB, KV bf16) | KL 0,295 / top-1 78,4 % frente a NVFP4 | MiniMax Community License | TensorFold (Metal) |
| MiniMax-M3.1-Flash (release original) | No disponible | No disponible | Referencia NVFP4/MXFP8 | MiniMax Community License | Pesos originales |
| Variante mix34 del mismo autor | No disponible | Menor que mix256k (prioriza calidad) | KL 0,244 / top-1 80,7 % | MiniMax Community License | TensorFold (Metal) |

No se dispone de datos de otros modelos comparables de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- Es una conversión con pérdida: la cuantización a 3/4/8 bits introduce degradación medible (KL 0,295 y 78,4 % de acuerdo top-1 frente al release NVFP4).
- El nombre "mix256k" es engañoso: en 256 GB la ventana real es de 147.456 tokens con caché bf16; los 262.144 tokens correspondían a una caché int8.
- No es compatible con mlx-lm ni mlx-vlm; depende de un motor (TensorFold) cuyo soporte para `minimax_m3` está en revisión (pull request #1235), lo que implica riesgo de cambios de API.
- Licencia MiniMax Community License: uso no comercial gratuito; el uso comercial exige atribución y el aviso o autorización descritos en la licencia.
- El drafter DFlash2 tiene licencia Apache-2.0 de incoai, distinta de la del resto del checkpoint.
- El recuento de parámetros del repositorio no está verificado; no deben inferirse tamaño de pesos ni requisitos de VRAM a partir de él.
- No hay información sobre sesgos, idiomas soportados, riesgo de alucinación ni capacidades de tool calling o agentes; deben evaluarse empíricamente antes de usar el modelo en producción.
- El checkpoint está orientado exclusivamente a Apple Silicon; no hay soporte documentado para CUDA ni para otros aceleradores.

## Enlaces

- Hugging Face: https://huggingface.co/BobClawblaw/MiniMax-M3.1-Flash-MLX-mix256k
- Modelo base: https://huggingface.co/MiniMaxAI/MiniMax-M3.1-Flash
- Drafter DFlash2: https://huggingface.co/incoai/MiniMax-M3.1-Flash-DFlash2
- Motor TensorFold: https://github.com/ashhart/TensorFold
- Pull request de soporte `minimax_m3`: https://github.com/ashhart/TensorFold/pull/1235
- Receta de despliegue: https://github.com/BobClawblaw/minimax-m31-flash-mlx-m5-ultra
- Mirror de la receta: https://recipes.c21r.com/recipe/minimax-m31-flash-mlx-m5-ultra/
- Portal de recetas: https://recipes.c21r.com/
- Licencia: https://huggingface.co/BobClawblaw/MiniMax-M3.1-Flash-MLX-mix256k/blob/main/LICENSE
