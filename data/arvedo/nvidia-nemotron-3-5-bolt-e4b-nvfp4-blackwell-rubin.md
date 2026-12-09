# arvedo/NVIDIA-Nemotron-3.5-Bolt-E4B-NVFP4-Blackwell-Rubin

## Resumen

Nemotron-3.5-Bolt-E4B-NVFP4-Blackwell-Rubin es una cuantizacion NVFP4 de 4 bits del modelo `nvidia/NVIDIA-Nemotron-3.5-Bolt-E4B-BF16`, publicada por el usuario `arvedo`. El modelo base es un post-entrenamiento de `google/gemma-4-E4B-it` con aproximadamente 8.000 millones de parametros totales, y esta variante comprime los pesos desde 14,89 GiB en BF16 hasta 6,00 GB en disco (5,20 GiB de VRAM en tiempo de ejecucion), manteniendo segun el autor mas del 99,6 % de la precision del original.

La relevancia de esta ficha radica en que combina cuantizacion de muy baja precision (NVFP4 W4A4 para las capas transformer, MXFP8 para los codificadores de vision y audio) con soporte multimodal completo (texto, imagen y audio) y una ventana de contexto de 128k tokens. Esta disenada especificamente para GPUs NVIDIA Blackwell y Rubin, aprovechando los Tensor Cores FP4 nativos, y se sirve mediante vLLM con kernels Triton personalizados para las tablas de embeddings.

El resultado es un modelo omni-modal que cabe en hardware de consumo de gama alta y en aceleradores de borde como el DGX Spark GB10, con una velocidad de decodificacion en contexto largo aproximadamente el doble que la version BF16. La licencia es OpenMDW 1.1, lo que condiciona el uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (base Gemma 4 E4B), con modulos de vision y audio; cuantizacion NVFP4/MXFP8 |
| Parametros totales | 7.996.156.490 (~8B) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 128.000 tokens |
| Tipos de cuantizacion | NVFP4 (W4A4) en capas transformer; MXFP8 (E4M3 + E8M0, escalas de bloque 32) en codificadores de vision y audio; lm_head en 4 bits B12xBlockscaledLinear (W4A16); embeddings en FP8 (edicion estandar) o NVFP4 (edicion low-memory) |
| Idiomas soportados | en, de, fr, es, it, ja |
| Licencia | OpenMDW 1.1 (openmdw-1.1) |
| Formato de pesos | safetensors (vLLM); existe repo hermano en GGUF |

## Arquitectura y entrenamiento

El modelo base es un transformer denso derivado de `google/gemma-4-E4B-it`, con 42 capas transformer y aproximadamente 8.000 millones de parametros. Incorpora un esquema de embeddings por capa (Per-Layer Embeddings, PLE) con tablas de busqueda de 3,49B parametros de forma `[262144, 13312]`, junto con modulos separados para codificacion de vision y audio que habilitan el pipeline `image-text-to-text`. La ventana de contexto alcanza los 128k tokens y el modelo fue calibrado para cuantizacion sobre esa longitud de contexto.

Esta variante no reentrena el modelo, sino que aplica cuantizacion post-entrenamiento con NVIDIA ModelOpt. Las capas transformer se empaquetan en NVFP4 (W4A4) con calibracion a 128k de contexto; los codificadores de vision y audio usan MXFP8 con escalas de bloque de 32 elementos (E4M3 + E8M0); el `lm_head` se sirve con un kernel B12xBlockscaledLinear de 4 bits (W4A16). La edicion estandar almacena las tablas de embeddings en FP8 mediante `_nemo_fp8_embed_kernel`, mientras que la edicion low-memory las empaqueta en NVFP4 y usa un kernel Triton fusionado (`_nemo_nvfp4_embed_kernel` v5) que lee un 44 % menos de bytes por lookup. El autor reporta que la cuantizacion preserva el 99,6 % de la precision BF16 en texto y paridad superior al 100 % en vision y audio.

## Capacidades

- Generacion de texto y razonamiento conversacional multi-turno.
- Comprension de imagenes (image-text-to-text): descripcion, respuesta a preguntas visuales y analisis de contenido grafico.
- Comprension de audio: transcripcion y respuesta a preguntas sobre contenido sonoro.
- Procesamiento de contexto largo de hasta 128.000 tokens.
- Capacidades multilingues en ingles, aleman, frances, espanol, italiano y japones.
- Soporte de tool calling y function calling heredado del modelo base (no verificado de forma independiente en esta ficha).
- Razonamiento multi-paso y uso en pipelines de agentes (no verificado de forma independiente).
- Modo de razonamiento extendido segun el modelo base (no detallado en la informacion disponible).

## Casos de uso

- Atencion al cliente multimodal: el modelo puede gestionar conversaciones multi-turno con contexto de hasta 128k tokens e interpretar capturas de pantalla o imagenes enviadas por el usuario, lo que permite resolver incidencias tecnicas sin derivar a un agente humano en primera instancia.
- Analisis de documentos escaneados: al combinar vision y contexto largo, puede procesar facturas, contratos o informes de varias paginas en una sola pasada y extraer campos estructurados o responder preguntas sobre el contenido.
- Transcripcion y analisis de reuniones: el soporte de audio permite transcribir grabaciones y generar resumenes o actas directamente, sin necesidad de un pipeline ASR separado.
- Asistente de codigo en local: con 5,20 GiB de VRAM en su edicion estandar, puede desplegarse en una estacion de trabajo con GPU Blackwell de gama consumer para autocompletado, explicacion de codigo y generacion de tests en un entorno sin conexion.
- Despliegue en el borde (edge): su huella reducida lo hace apto para aceleradores como el DGX Spark GB10, donde el autor reporta 120,9 tok/s en decodificacion pura con contexto de 32k, suficiente para asistentes embebidos en tiempo real.
- Procesamiento por lotes de alto rendimiento: con 46.853 tok/s de prefill en lote a concurrencia 32, es adecuado para tareas de clasificacion, extraccion de informacion o moderacion de contenido a gran escala en servidores con GPUs Blackwell.
- Investigacion en cuantizacion: sirve como referencia reproducible para estudiar el impacto de NVFP4 y MXFP8 en modelos multimodales, dado que el autor publica metricas comparativas frente al BF16.

## Benchmarks y rendimiento

El autor proporciona resultados de evaluacion propios (suites internas de 20.565 preguntas de texto y 2.203 de vision y audio), no benchmarks academicos estandar como MMLU o HumanEval.

| Metrica | Base BF16 | NVFP4 estandar | NVFP4 low-memory |
|---|---|---|---|
| Suite de texto (20.565 preguntas) | 79,40 % | 79,09 % (-0,31 %) | 78,74 % (-0,66 %) |
| Suite vision y audio (2.203 preguntas) | referencia | 73,81 % (>100 % paridad) | 73,72 % (99,9 % paridad) |
| Tamano en disco | 14,89 GiB | 6,00 GB | 4,79 GiB |
| VRAM en ejecucion | 15,20 GiB | 5,20 GiB | 4,65 GiB |

Rendimiento en DGX Spark GB10 (benchmark Wikipedia, 25.258 tokens de prompt por peticion):

| Escenario | Base BF16 | NVFP4 |
|---|---|---|
| Decodificacion pura a concurrencia 1 | 59,2 tok/s | 120,9 tok/s (2,04x) |
| Decodificacion pura a concurrencia 32 | sin memoria | 491,5 tok/s |
| Prefill en lote a concurrencia 32 | no disponible | 46.853,4 tok/s |

No se han publicado resultados de benchmarks academicos estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: 5,20 GiB en la edicion estandar y 4,65 GiB en la edicion low-memory para inferencia.
- GPUs recomendadas: NVIDIA Blackwell (B200, GB200, RTX 50xx) y Rubin; el modelo depende de Tensor Cores FP4 nativos y no funciona correctamente en arquitecturas anteriores (Ampere, Hopper) sin soporte NVFP4.
- Cabe en GPU consumer: si, en tarjetas Blackwell con al menos 8 GB de VRAM, como la RTX 5060 Ti o superiores.
- Opciones de despliegue: vLLM (libreria oficial del repo, con flag `--revision low-memory` para la edicion reducida); llama.cpp mediante el repo hermano GGUF; no se mencionan Ollama ni TGI.
- Latencia y throughput: 120,9 tok/s de decodificacion pura a 32k de contexto y concurrencia 1 en DGX Spark GB10; 491,5 tok/s a concurrencia 32; 46.853 tok/s de prefill en lote.
- Almacenamiento: 6,00 GB (estandar), 4,79 GiB (low-memory) o 6,11 GB mas 532-946 MB de proyector multimodal en la version GGUF.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Modalidad |
|---|---|---|---|---|---|
| Nemotron-3.5-Bolt-E4B-NVFP4 (esta ficha) | ~8B | 128k | NVFP4/MXFP8 | OpenMDW 1.1 | Texto, vision, audio |
| Nemotron-3.5-Bolt-E4B-BF16 (base) | ~8B | 128k | BF16 | OpenMDW 1.1 | Texto, vision, audio |
| Gemma-4-E4B-it (origen) | ~8B | no disponible | BF16/FP16 | Gemma terms | Texto, vision |
| Versiones GGUF Q4_K_M de modelos ~8B | ~8B | variable | Q4_K_M | variable | segun modelo |

La comparativa con modelos de otros fabricantes del mismo tamano no esta disponible en la informacion proporcionada. Frente a su modelo base, la principal ventaja es la reduccion de VRAM (5,20 GiB frente a 15,20 GiB) con una perdida de precision inferior al 0,7 % en las suites del autor, a cambio de requerir hardware Blackwell o Rubin.

## Limitaciones y advertencias

- Dependencia de hardware: el modelo usa instrucciones NVFP4 y MXFP8 que solo estan disponibles en GPUs NVIDIA Blackwell y Rubin; no es ejecutable de forma nativa en Ampere, Hopper ni en GPUs de otros fabricantes.
- Benchmarks no estandarizados: las cifras de precision provienen de suites internas del autor, no de evaluaciones academicas independientes, por lo que no son directamente comparables con resultados publicados de MMLU, HumanEval o GSM8K.
- Riesgo de alucinacion: inherente a los modelos de ~8B; la cuantizacion agresiva a 4 bits puede amplificar errores en tareas de razonamiento complejo o generacion de codigo.
- Cobertura linguistica limitada: solo seis idiomas declarados (en, de, fr, es, it, ja); el rendimiento en espanol no se ha evaluado de forma independiente en la informacion disponible.
- Licencia OpenMDW 1.1: es una licencia con terminos propios que deben revisarse antes de un uso comercial; no es una licencia permisiva tipo Apache 2.0 o MIT.
- Madurez del ecosistema: el modelo se publico en octubre de 2026 y tiene 167 descargas, por lo que la validacion comunitaria es escasa; los kernels Triton personalizados requieren la version de vLLM compatible con el parche incluido.
- La edicion GGUF esta pensada para pruebas en CPU o llama.cpp y el propio autor advierte que no ofrece mejoras de velocidad frente a un Q4_K_M nativo.
- El modelo base es un post-entrenamiento de Gemma 4 E4B, por lo que hereda los sesgos y limitaciones del modelo original, no documentados en esta ficha.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/arvedo/NVIDIA-Nemotron-3.5-Bolt-E4B-NVFP4-Blackwell-Rubin
- Edicion low-memory: https://huggingface.co/arvedo/Nemotron-3.5-Bolt-E4B-NVFP4-VisionAudio/tree/low-memory
- Repo hermano GGUF: https://huggingface.co/arvedo/Nemotron-3.5-Bolt-E4B-NVFP4-VisionAudio-GGUF
- Modelo base BF16: https://huggingface.co/nvidia/NVIDIA-Nemotron-3.5-Bolt-E4B-BF16
- Modelo de origen Gemma 4 E4B: https://huggingface.co/google/gemma-4-E4B-it
- Licencia OpenMDW 1.1: https://openmdw.ai/license/1-1/
- Patrocinador (infraestructura GPU): https://cdemy.de/
