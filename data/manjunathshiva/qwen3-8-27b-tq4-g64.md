# manjunathshiva/Qwen3.8-27B-tq4-g64

## Resumen

Qwen3.8-27B-tq4-g64 es una cuantización de 4 bits del modelo multimodal denso Qwen3.8-27B, publicada por el desarrollador independiente manjunathshiva bajo licencia Apache 2.0. No se trata de un modelo nuevo entrenado desde cero, sino de una compresión data-free realizada con TurboQuant-MLX, una herramienta propia del autor, orientada a ejecutar el modelo en Apple Silicon mediante la librería MLX. El resultado ocupa 15,15 GiB en disco frente a los 55,6 GB del original en bf16, una reducción de 3,7 veces.

El modelo base es un transformer denso de 27,8 mil millones de parámetros con una pila de atención híbrida: 64 capas de decodificador, de las cuales 48 son Gated DeltaNet (atención lineal) y 16 son atención completa, con una capa completa de cada cuatro. Incorpora una torre de visión de 27 bloques y un vocabulario de 248.320 tokens. La cuantización preserva las capacidades de visión y el bucle agéntico del original, según las pruebas del autor.

La relevancia de esta ficha es práctica: permite ejecutar un modelo multimodal de casi 28B en Macs de 24 GB y 36 GB de memoria unificada, algo imposible con los pesos en bf16. El precio a pagar es la velocidad: unos 11 tok/s en decodificación frente a 29,7 tok/s de la cuantización afín de 4 bits de la comunidad MLX. Es, por tanto, una build para memoria ajustada y uso agéntico, no para throughput alto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso multimodal con atención híbrida: 64 capas, 48 Gated DeltaNet (atención lineal) y 16 de atención completa; torre de visión de 27 bloques |
| Parametros totales | 4.372.870.064 según safetensors del repo cuantizado; el modelo base Qwen3.8-27B declara 27,8B |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 16.384 tokens en las proyecciones de memoria del autor; el vocabulario es de 248.320 tokens; la longitud máxima del modelo base no se detalla en la información disponible |
| Tipos de cuantizacion | 4 bits con grupos de 64 (tq4-g64), rotación Hadamard aleatorizada, escala RMS por grupo y codebook Lloyd-Max; sin calibración |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors en formato MLX; librería mlx |

## Arquitectura y entrenamiento

El modelo base Qwen3.8-27B combina atención lineal Gated DeltaNet en 48 de sus 64 capas con atención completa en las 16 restantes, una capa completa por cada cuatro. Esta proporción reduce el coste del caché KV: solo 16 capas almacenan estado, lo que da 64 KB por token y 1,07 GB a 16K de contexto. La torre de visión tiene 27 bloques y el vocabulario alcanza los 248.320 tokens. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO en el modelo original.

La innovación de esta build es el método de cuantización. TurboQuant-MLX aplica una rotación Hadamard aleatorizada a los pesos, seguida de una escala RMS por grupo y un codebook Lloyd-Max, que es óptimo para la distribución gaussiana resultante tras la rotación. El proceso es data-free: no requiere conjunto de calibración ni dependencia de dataset. La decodificación se ejecuta en kernels Metal fusionados que no materializan tensores intermedios, lo que explica que con `--prefill-step-size 256` todas las capas TurboQuant permanezcan en el kernel fusionado.

## Capacidades

- Generación de texto y razonamiento en conversaciones multi-turno.
- Procesamiento de imagen y texto (pipeline image-text-to-text): OCR, conteo de objetos, lectura de gráficos y razonamiento espacial.
- Descripción libre de imágenes con bounding boxes correctos: el autor reporta que, ante una imagen con tres formas, devuelve las tres con colores y posiciones correctas.
- Soporte de tool calling y function calling a través del servidor compatible con OpenAI (`turboquant-serve-vlm`).
- Uso agéntico: supera el bucle observe → read → edit → verify de Opencode, con un pico medido de 17,63 GiB en un prompt agéntico de 7.211 tokens.
- Capacidades multilingües: no disponibles en la información proporcionada.
- No se documentan modo thinking, audio ni otras capacidades especiales.

## Casos de uso

- Agentes de código locales en Mac: el modelo pasa el ciclo observe → read → edit → verify de Opencode en un Mac de 24 GB con `--prefill-step-size 256`. Es adecuado porque mantiene tool calling y contexto suficiente para iteraciones agénticas sin salir de la máquina.
- Análisis de documentos e imágenes en local: OCR de texto renderizado, lectura de gráficos de barras y conteo de objetos con 4/4 en la batería sintética del autor. Útil para extraer datos de capturas o informes sin enviar imágenes a la nube.
- Servidor compatible con OpenAI en Apple Silicon: `turboquant-serve-vlm` expone visión y herramientas en un puerto local, lo que permite integrar el modelo en aplicaciones existentes que ya consumen la API de OpenAI.
- Asistente conversacional con contexto largo: con 1,07 GB de caché KV a 16K tokens gracias a la atención híbrida, se pueden mantener conversaciones extensas en 36 GB de memoria con 12,34 GB de margen.
- Prototipado de pipelines multimodales: al ser data-free y con licencia Apache 2.0, sirve para validar flujos image-text-to-text en equipos de desarrollo con Mac antes de escalar a GPUs.
- Automatización de verificación visual en CI: el modelo puede comprobar capturas de pantalla o gráficos generados por tests y devolver respuestas estructuradas, integrándose como paso de validación en un pipeline local.
- Evaluación de cuantizaciones: como build de referencia para comparar calidad y velocidad frente a la cuantización afín de 4 bits de MLX en tareas de visión y agentes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. El autor sí reporta métricas propias de velocidad, memoria y una batería de visión sintética:

| Metrica | Valor |
|---|---|
| Decodificacion (tok/s) | ~11 tok/s |
| Decodificacion con affine 4-bit de MLX (referencia) | 29,7 tok/s |
| Prefill con paso 2048 (sin chunking) | 162 tok/s, pico 21,28 GB |
| Prefill con paso 256 | 77 tok/s, pico 16,77 GB |
| Vision (bateria sintetica de 4 casos) | 4/4 correctos, pico 18,52 GiB, ~6,6 s por caso |
| Pico agéntico (prompt de 7.211 tokens, paso 256) | 17,63 GiB |
| Cache KV | 64 KB/token, 1,07 GB a 16K |
| Pico a 16K de contexto | ~22,45 GB |

## Requisitos de hardware

- VRAM o memoria unificada estimada: 22,45 GB de pico a 16K de contexto con el paso de prefill por defecto; 16,77 GB con `--prefill-step-size 256`.
- Mac de 16 GB: no ejecuta el modelo. El pico de 18,44 GB supera los 15,46 GB utilizables en 2,98 GB, y al ser denso no hay tier de expertos para streaming.
- Mac de 24 GB: funciona tras elevar el límite wired de Metal; 21,24 GB de 23,19 GB utilizables con paso 512 y holgado con paso 256.
- Mac de 36 GB: residente con 12,34 GB de margen.
- Mac de 64 GB: residente con 39,40 GB de margen.
- GPU dedicadas (A100, H100, RTX 4090): no disponibles para este formato, que es específico de MLX y Apple Silicon.
- Despliegue: `turboquant-mlx-full[vlm]>=0.25.0` con `generate_vlm` para texto y visión, y `turboquant-serve-vlm` para servidor compatible con OpenAI. No se documentan vLLM, llama.cpp, Ollama ni TGI para esta build.
- Throughput: ~11 tok/s de decodificación y 77-162 tok/s de prefill según el tamaño de chunk.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Velocidad | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.8-27B-tq4-g64 (esta build) | 27,8B (4,37B en safetensors cuantizados) | 16K proyectado | ~11 tok/s | Apache 2.0 | MLX, Apple Silicon |
| Qwen3.8-27B en bf16 | 27,8B | No disponible | No disponible | Apache 2.0 | Requiere ~55,6 GB |
| Qwen3.8-27B affine 4-bit de MLX | 27,8B | No disponible | 29,7 tok/s | Apache 2.0 | MLX, Apple Silicon |

La comparación con alternativas de otros fabricantes no está disponible en la información proporcionada. Frente a la cuantización afín de 4 bits de la comunidad MLX, esta build sacrifica aproximadamente 2,7 veces la velocidad de decodificación a cambio de un pico de memoria menor y de mantener las capas en kernels Metal fusionados.

## Limitaciones y advertencias

- Velocidad baja: ~11 tok/s de decodificación, insuficiente para aplicaciones interactivas de alto throughput o generación masiva.
- Solo Apple Silicon: depende de MLX y de kernels Metal; no es desplegable en GPUs NVIDIA ni en servidores x86 convencionales.
- Memoria: no cabe en Macs de 16 GB y en 24 GB exige elevar el límite wired de Metal y usar pasos de prefill pequeños, lo que reduce la velocidad de prefill a 77 tok/s.
- El número de parámetros del safetensors (4,37B) no coincide con los 27,8B del modelo base; conviene verificar la integridad de los pesos antes de usarlo en producción.
- Sesgos conocidos: no documentados en la información disponible, pero al derivar de Qwen3.8-27B hereda los del modelo base, que tampoco se detallan.
- Riesgo de alucinación: no evaluado en la información disponible; la batería de visión es sintética y de solo cuatro casos, insuficiente para estimar robustez general.
- Idiomas soportados: no disponibles, lo que impide garantizar calidad multilingüe.
- Licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantías sobre la calidad de la cuantización ni sobre el cumplimiento de las condiciones del modelo base.
- El repositorio tiene 91 descargas y 1 like, con pocas señales de validación externa; la mayoría de las métricas proceden del propio autor.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/manjunathshiva/Qwen3.8-27B-tq4-g64
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Repositorio TurboQuant-MLX: https://github.com/manjunathshiva/turboquant-mlx
- Documentación: https://manjunathshiva.github.io/turboquant-mlx/
- Página del modelo en la documentación: https://manjunathshiva.github.io/turboquant-mlx/model-pages/qwen38-27b/
- Guía de inicio: https://manjunathshiva.github.io/turboquant-mlx/getting-started/
- Elección de modelo según memoria del Mac: https://manjunathshiva.github.io/turboquant-mlx/models/
- Guía de servidor compatible con OpenAI: https://manjunathshiva.github.io/turboquant-mlx/guides/serve/
- Guía de agentes de código locales: https://manjunathshiva.github.io/turboquant-mlx/guides/coding-agents/
- Guía de modelos de visión: https://manjunathshiva.github.io/turboquant-mlx/guides/vision/
- Guía de memoria y ajustes de macOS: https://manjunathshiva.github.io/turboquant-mlx/guides/memory/
