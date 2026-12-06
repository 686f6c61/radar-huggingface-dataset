# jhughes2112/Qwen4-35B-A3B-VQ-GGUF

## Resumen

Qwen4-35B-A3B-VQ-GGUF es una cuantización de 25,56 GB del modelo Qwen4-35B-A3B de Alibaba Qwen, publicada por el usuario jhughes2112. Se trata de una variante GGUF orientada a llama.cpp que emplea cuantización vectorial (vector quantization) en lugar de los cuantizadores escalares por bloque habituales: los expertos enrutados se codifican contra un codebook compartido de 4096 entradas fp16, mientras que la tabla de embeddings n-gram (engram) usa un codebook de 65536 entradas. El resultado ocupa un espacio intermedio entre los GGUF de 2 bits más populares y decodifica más rápido que ellos en Apple Silicon.

El modelo base es un transformer MoE con 35B parámetros totales y 3B activos (de ahí el sufijo A3B), con capacidad multimodal image-text-to-text. Esta cuantización está pensada para hardware con memoria unificada (Apple Silicon) y GPUs discretas de 24 GB, con un consumo medido de 18,4 GiB en GPU incluso a 256K de contexto gracias a un KV cache particularmente compacto (3,3 GiB para 256K tokens).

Su relevancia es doble: demuestra que la cuantización vectorial con codebooks compartidos puede igualar o superar a los cuantizadores dinámicos de 2 bits en calidad por tamaño, y mantiene la velocidad de decodificación por encima de las alternativas. Requiere una rama específica de llama.cpp con los nuevos tipos de tensor VQ12 y VQ16, que la línea principal aún no soporta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (modelo base Qwen4-35B-A3B) con cuantización vectorial VQ12/VQ16 |
| Parametros totales | 35B (modelo base) |
| Parametros activos | 3B (modelo base) |
| Longitud de contexto | Hasta 256K tokens medidos (KV cache Q8_0) |
| Tipos de cuantizacion | VQ12 (3,19 bits/peso) para expertos; VQ16 (4 bits/peso) para engram; Q6_K/Q8_0 para atención, expertos compartidos, router y salida; F32/BF16 para normas |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp), con codebooks en metadatos `vq12.table` y `vq16.table` |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer con mezcla de expertos (MoE) de 35B parámetros totales y 3B activos por token, con pipeline image-text-to-text. La cuantización de jhughes2112 sustituye los cuantizadores escalares por bloque por cuantización vectorial: los 120 tensores de expertos enrutados se codifican como vectores de 4 pesos extraídos de un único codebook de 4096 entradas fp16 (VQ12, 3,19 bits/peso, 12,84 GB), y la tabla de embeddings n-gram (engram) usa vectores de 4 pesos de un codebook de 65536 entradas (VQ16, 4 bits/peso, 10,24 GB). Atención, expertos compartidos, router y capa de salida se mantienen en Q6_K/Q8_0 (2,38 GB), y las normas y pesos de mezcla en F32/BF16 (0,09 GB).

El proceso de cuantización incluye un ajuste fino conjunto de las ganancias de los expertos contra las salidas del modelo BF16 mediante destilación de logits sobre texto de calibración, y la selección de códigos se realizó con una búsqueda con realimentación de error al estilo GPTVQ. El archivo no incluye proyector de visión ni cabeza MTP; ambos se toman del repo ggml-org/Qwen4-35B-A3B-GGUF (`mmproj-Qwen4-35B-A3B-BF16.gguf` para imágenes y `mtp-Qwen4-35B-A3B-Q8_0.gguf` para decodificación especulativa) y fueron probados con este archivo.

## Capacidades

- Generación de texto y razonamiento sobre el modelo base Qwen4-35B-A3B.
- Capacidad multimodal image-text-to-text mediante el proyector de visión externo (0,9 GiB adicionales).
- Decodificación especulativa con la cabeza MTP externa (unos 2 GiB adicionales), con hasta 2 borradores.
- Procesamiento de contexto largo: hasta 256K tokens medidos con KV cache Q8_0.
- Compatible con el servidor llama.cpp con `--jinja`, lo que habilita plantillas de chat y tool calling según la plantilla del modelo base.
- Capacidades multilingües: no disponible en la información proporcionada.
- Modo thinking: no disponible en la información proporcionada.

## Casos de uso

- Despliegue local en Apple Silicon: con 24,1 GiB totales a 8K de contexto y 28,4 GiB a 256K, cabe en equipos con memoria unificada de 32 GB o más, permitiendo inferencia privada sin GPU dedicada.
- Procesamiento de documentos largos: el KV cache de solo 3,3 GiB para 256K tokens permite analizar contratos, informes o bases de código extensas en una sola pasada en hardware de gama alta de consumo.
- Asistente de código en estación de trabajo: con 104,6 tok/s de decodificación en código sobre M5 Ultra y tool calling vía `--jinja`, es viable como copiloto local en un servidor llama.cpp.
- Análisis de imágenes con texto: usando el proyector de visión externo, se puede desplegar un pipeline image-text-to-text local para clasificación, descripción o extracción de datos de capturas y documentos escaneados.
- Generación de texto con decodificación especulativa: la cabeza MTP eleva la decodificación a 140,2 tok/s en código, adecuada para tareas interactivas de reescritura y prosa donde la latencia importa.
- Evaluación e investigación de cuantización: sirve como referencia reproducible para estudiar el impacto de la cuantización vectorial frente a cuantizadores escalares, con métricas de KLD y same-top publicadas.
- Servicio en GPU de 24 GB: con 18,4 GiB en GPU a 256K de contexto, encaja en tarjetas de 24 GB una vez disponibles los kernels CUDA (en desarrollo).

## Benchmarks y rendimiento

Calidad medida como divergencia KL respecto a las distribuciones next-token del modelo BF16 (menor es mejor) y porcentaje de mismo token más probable:

| Archivo | Tamano total | KLD corto | KLD 50K | Same top 50K |
|---|---|---|---|---|
| Unsloth UD-IQ2_S | 25,04 GB | 0,181 | 0,0567 | 94,49% |
| Este archivo | 25,56 GB | 0,181 | 0,0529 | 94,89% |
| Unsloth UD-IQ2_M | 26,12 GB | 0,156 | 0,0461 | 94,94% |
| Unsloth UD-Q2_K_XL | 27,18 GB | 0,1415 | 0,0411 | 95,49% |

Velocidad en Apple M5 Ultra con llama.cpp sobre Metal y KV cache Q8_0:

| Archivo | Prefill 512 / 4096 (tok/s) | Decode código / reescritura / prosa (tok/s) | Decode + MTP (tok/s) |
|---|---|---|---|
| Este archivo | 2986 / 2724 | 104,6 / 100,2 / 104,7 | 140,2 / 129,1 / 121,3 |
| Unsloth UD-IQ2_M | 3103 / 2766 | 102,1 / 99,2 / 102,3 | 125,0 / 120,2 / 112,2 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM en GPU discreta: 14,2 GiB a 8K de contexto, 16,2 GiB a 128K y 18,4 GiB a 256K, más 9,9-10,0 GiB de RAM de sistema para el engram. Dimensionado para tarjetas de 24 GB.
- Apple Silicon: el total (24,1 GiB a 8K, 28,4 GiB a 256K) más margen para macOS en memoria unificada; se recomiendan 32 GB o más.
- GPUs recomendadas: cualquier GPU discreta con 24 GB o más (RTX 4090, A100, H100) una vez disponibles los kernels CUDA, actualmente en desarrollo; en Apple Silicon, M-series con memoria unificada suficiente (medido en M5 Ultra).
- Cabe en GPU de consumo: sí, en tarjetas de 24 GB, aunque los kernels CUDA aún no están escritos; hoy el soporte funcional es Metal y CPU.
- Opciones de despliegue: llama.cpp con la rama `metal-qwen4-35b-a3b` del fork jhughes2112/llama.cpp-unsloth (`llama-server`, `llama-cli`); no es compatible con la línea principal de llama.cpp ni con vLLM, Ollama o TGI en el momento de la publicación.
- Throughput: prefill de 2986 tok/s a 512 tokens y 2724 tok/s a 4096; decodificación de 100-105 tok/s sin MTP y 121-140 tok/s con MTP en M5 Ultra.

## Comparativa con modelos similares

| Modelo | Tamano | Bits/peso expertos | KLD 50K | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este archivo (VQ) | 25,56 GB | 3,19 (VQ12) | 0,0529 | Apache 2.0 | Rama específica de llama.cpp |
| Unsloth UD-IQ2_S | 25,04 GB | 2 bits dinámico | 0,0567 | Apache 2.0 | llama.cpp principal |
| Unsloth UD-IQ2_M | 26,12 GB | 2 bits dinámico | 0,0461 | Apache 2.0 | llama.cpp principal |
| Unsloth UD-Q2_K_XL | 27,18 GB | 2 bits dinámico | 0,0411 | Apache 2.0 | llama.cpp principal |

## Limitaciones y advertencias

- Requiere una rama no oficial de llama.cpp con los tipos de tensor VQ12 y VQ16; la línea principal no puede leer el archivo.
- Los kernels CUDA están en desarrollo: en GPUs discretas NVIDIA no hay soporte funcional todavía, solo Metal y CPU.
- El archivo no incluye proyector de visión ni cabeza MTP; hay que descargarlos por separado desde ggml-org/Qwen4-35B-A3B-GGUF.
- Calidad ligeramente inferior a UD-IQ2_M y UD-Q2_K_XL en KLD a contexto largo, aunque con ventaja de tamaño y velocidad.
- El engram reside en RAM de sistema por defecto, lo que añade unos 10 GiB de requisito fuera de la GPU.
- Riesgo de alucinación y sesgos del modelo base: no disponible en la información proporcionada.
- Idiomas soportados no documentados en la model card.
- Licencia Apache 2.0 permite uso comercial, pero el fork de llama.cpp necesario debe evaluarse por separado.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: sin validación comunitaria independiente.

## Enlaces

- Hugging Face: https://huggingface.co/jhughes2112/Qwen4-35B-A3B-VQ-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- GGUF oficial con proyector y MTP: https://huggingface.co/ggml-org/Qwen4-35B-A3B-GGUF
- Fork de llama.cpp requerido: https://github.com/jhughes2112/llama.cpp-unsloth/tree/metal-qwen4-35b-a3b
