# GreenBitAI/Qwen3.8-27B-4bit

## Resumen
GreenBitAI/Qwen3.8-27B-4bit es una cuantización a 4 bits del modelo Qwen3.8-27B de Alibaba Qwen, publicada por GreenBitAI para el ecosistema MLX y para su runtime propio `gbx-lm`. El repositorio no contiene solo los pesos cuantizados: incluye tambien la cabeza de predicción multi-token (MTP) del modelo original en `mtp/` y un borrador auxiliar DFlash 2 de cinco capas en `dflash/`, lo que permite hacer decodificación especulativa sin descargar artefactos adicionales. El repositorio ocupa 17,6 GB y la inferencia tiene lugar en Apple Silicon (macOS 15.0 o superior) y en NVIDIA DGX Spark (GB10, arm64, glibc 2.39 o superior).

El valor practico del modelo esta en el binomio cuantización 4-bit + decodificación especulativa propia: según la model card, en un MacBook Pro M4 Pro de 48 GB se pasa de 14,7 a 33,8 tok/s en contexto de 1.024 tokens con la cabeza MTP activada, y en un Mac Studio M3 Ultra de 512 GB se alcanza 106,1 tok/s en prompts cortos de código. Como el pipeline es `image-text-to-text`, el modelo admite entrada de imagenes mediante partes `image_url` con la imagen en base64.

Es relevante ahora porque permite ejecutar un modelo de la familia Qwen3.5/3.8 de 27B en hardware de consumo Apple Silicon con licencia Apache 2.0, sin CUDA y sin Python, a traves de un servidor compatible con la API de OpenAI en el puerto 11688.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (familia Qwen3.5); no se detalla en la informacion disponible |
| Parametros totales | 27B según el nombre del modelo base; el recuento de parametros del repo no esta verificado |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible de forma explicita; hay mediciones con contextos de 1.024, 4.096, 15.000, 16.384, 33.000 y 54.000 tokens |
| Tipos de cuantizacion | 4 bits (MLX) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (repo MLX); borrador DFlash 2 en subcarpeta `dflash/` (1,3 GB) y cabeza MTP en `mtp/` |

## Arquitectura y entrenamiento
La informacion disponible identifica el modelo base como Qwen/Qwen3.8-27B, con etiqueta de arquitectura `qwen3_5` y pipeline `image-text-to-text`, por lo que se trata de un modelo multimodal de la familia Qwen3.5. GreenBitAI publica los pesos cuantizados a 4 bits en formato MLX junto con dos artefactos de aceleración: la cabeza de predicción multi-token MTP propia del modelo (en `mtp/`) y un borrador DFlash 2 de cinco capas que propone siete tokens en una sola pasada (en `dflash/`). En ambos casos los tokens propuestos se verifican con el modelo principal, de modo que la salida es la misma que sin borrador; solo se reducen las pasadas sobre los pesos.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, ni sobre fases de RLHF, DPO o refuerzo en la informacion proporcionada. Tampoco se documentan en la model card innovaciones de atención o de arquitectura del modelo original distintas de la decodificación especulativa implantada en el runtime.

## Capacidades
- Generacion de texto en contextos conversacionales multi-turno.
- Entrada multimodal de imagenes junto con texto (pipeline `image-text-to-text`); el servidor acepta `image_url` con la imagen incrustada como data URL en base64 y no descarga imagenes de la web.
- Decodificacion especulativa mediante la cabeza MTP integrada (`GBX_QWEN35_MTP=on`), con tasas de aceptación del borrador de 0,95 en contexto de 1.024 tokens y 0,78 en contextos de 4.096 y 16.384 tokens.
- Decodificacion especulativa alternativa con DFlash 2 (`GBX_QWEN35_DRAFT=dflash`), mas rapida en codigo y matematicas, pero no aplicada a peticiones con imagenes.
- Servidor con API compatible con OpenAI en el puerto 11688 (`/v1/chat/completions`), accesible por red salvo que se fije `--host 127.0.0.1`.
- Modo de razonamiento con "etiquetas think" (mencionado como "thinking off" en las mediciones de rendimiento).
- Soporte de tool calling / function calling: no disponible.

## Casos de uso
- Asistente de programación local en Mac: el modelo genera codigo con decodificación especulativa por MTP o DFlash 2 y alcanza 161,2 tok/s en codigo con DFlash 2 en un Mac Studio M3 Ultra, lo que hace viable el ciclado rápido de edición y autocompletado sin conexión.
- Atención al cliente automatizada en local: el servidor OpenAI-compatible permite integrarlo con frameworks existentes, y con contextos de 54.000 tokens mantiene documentos largos en conversación; en DGX Spark responde en 53 s sobre ese contexto y en 2,3 s un mensaje posterior de 1,3k tokens.
- Análisis de documentos e imágenes (facturas, capturas, diagramas): el modelo acepta imagenes en formato `image_url` base64 además de texto, útil para extracción de información en flujos internos sin salida a la nube.
- Preguntas sobre bases de código en contextos largos: en un Mac Studio se miden 58,7 tok/s con la cabeza MTP sobre un contexto de 33.000 tokens, adecuado para consultas sobre repositorios extensos.
- Despliegue en estación de trabajo con DGX Spark: con 128 GB de memoria, el modelo cabe residente y ofrece preprocesado de prompts de 1.193 tok/s (4k) y 1.180 tok/s (16k), válido para experimentación con GPU NVIDIA sin CUDA toolkit.
- Evaluación e investigación de decodificación especulativa: las dos rutas de borrador (MTP y DFlash 2) y las tablas comparativas de la model card permiten reproducir experimentos de tasa de aceptación y throughput por tipo de tarea.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K) en la información disponible. La model card sí incluye mediciones de velocidad de decodificación con `gbx_lm`, greedy, 96 o 256 tokens, contabilizada desde el primer token:

| Equipo y contexto | Sin cabeza | Con cabeza MTP | Aceptación del borrador |
|---|---|---|---|
| MacBook Pro M4 Pro, 1.024 tokens | 14,7 tok/s | 33,8 tok/s | 0,95 |
| MacBook Pro M4 Pro, 4.096 tokens | 14,3 tok/s | 27,3 tok/s | 0,78 |
| MacBook Pro M4 Pro, 16.384 tokens | 13,5 tok/s | 24,8 tok/s | 0,78 |

| Prompt (Mac Studio M3 Ultra, 256 tokens) | Sin cabeza | Con cabeza | Aceleración |
|---|---|---|---|
| Corto, código | 37,9 tok/s | 106,1 tok/s | 2,80x |
| Corto, prosa | 37,9 tok/s | 67,7 tok/s | 1,79x |
| Corto, chat | 38,0 tok/s | 86,1 tok/s | 2,27x |
| Contexto de 3.600 tokens | 37,0 tok/s | 83,9 tok/s | 2,27x |
| Contexto de 15.000 tokens | 34,4 tok/s | 68,6 tok/s | 1,99x |

| Tarea (Mac Studio M3 Ultra) | Cabeza MTP | DFlash 2 |
|---|---|---|
| Código | 124,8 tok/s | 161,2 tok/s |
| Matemáticas | 119,1 tok/s | 138,0 tok/s |
| Chat | 75,9 tok/s | 71,2 tok/s |
| Prosa | 89,5 tok/s | 70,2 tok/s |
| Contexto de 33k tokens | 58,7 tok/s | 52,8 tok/s |

En DGX Spark (128 GB): preprocesado de prompt de 1.193 tok/s (4k) y 1.180 tok/s (16k); decodificación en prompts cortos de 13 tok/s, 28 con cabeza MTP (34 en código) y 45 en código con DFlash 2.

## Requisitos de hardware
- VRAM/memoria estimada: unos 17 GB de pesos residentes según la model card (unos 16 GB estables en un Mac Studio de 512 GB), mas la caché de la conversación; se recomienda un mínimo de 32 GB de memoria unificada en Mac.
- GPU y plataformas compatibles: Apple Silicon (arm64) con macOS 15.0 o superior; no hay build para Intel. En Linux, únicamente NVIDIA DGX Spark (GB10) con arm64, glibc 2.39 o superior (DGX OS / Ubuntu 24.04) y driver NVIDIA con soporte CUDA 13.
- GPU de consumo: cabe en equipos Apple Silicon de gama alta (M4 Pro de 48 GB y superiores; M3 Ultra de 512 GB). No se menciona soporte para GPUs de consumo NVIDIA (RTX) ni para A100/H100.
- Opciones de despliegue: runtime `gbx_lm` (binario sin dependencia de Python, versiones v0.8.1 o superiores para Linux y v0.8.3 para DFlash 2), con descarga de pesos desde el Hub a `~/.libra/cache/models`. La librería del repo es `mlx`. No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: ver tablas de la sección anterior; en DGX Spark, respuesta de 53 s sobre un contexto de 54k tokens y 2,3 s para un mensaje posterior de 1,3k tokens (v0.8.3).

## Comparativa con modelos similares
| Modelo | Parámetros | Contexto | Rendimiento publicado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| GreenBitAI/Qwen3.8-27B-4bit | 27B (cuantizado a 4 bits) | No indicado; mediciones hasta 54k | Hasta 161,2 tok/s (código, Mac Studio, DFlash 2) | Apache 2.0 | MLX (Mac Apple Silicon) y DGX Spark; 45 descargas, 0 likes |
| Qwen/Qwen3.8-27B (base) | 27B | no disponible | no disponible | Apache 2.0 | Hugging Face; referencia de este repositorio |
| Otras cuantizaciones 4-bit de modelos Qwen de ~27B | No disponible | No disponible | No disponible | No disponible | No disponible |

No hay datos publicados en la informacion proporcionada para comparar con alternativas concretas de la misma categoría; la única referencia es el modelo base Qwen/Qwen3.8-27B, cuyas prestaciones no se detallan.

## Limitaciones y advertencias
- Alcance de hardware muy restringido: Apple Silicon con macOS 15.0+ o NVIDIA DGX Spark; el resto de máquinas Linux no están soportadas todavía.
- Dependencia de un runtime propietario de facto (`gbx_lm`), distribuido como binario de GitHub Releases, no como paquete de Python; no se documenta interoperabilidad con vLLM, llama.cpp, Ollama o TGI.
- Los datos de rendimiento provienen del propio autor y no han sido verificados de forma independiente; las tasas de aceptación del borrador caen con el contexto (0,95 en 1.024 tokens frente a 0,78 en 4.096 y 16.384).
- La cuantización a 4 bits puede degradar la precisión respecto al modelo base; no se aportan benchmarks de calidad que cuantifiquen la pérdida.
- El borrador DFlash 2 solo se aplica a texto: las peticiones con imagenes se sirven sin decodificación especulativa.
- El servidor escucha por defecto en todas las interfaces de red (puerto 11688); conviene fijar `--host 127.0.0.1` en entornos compartidos. No descarga imagenes remotas: las imagenes deben ir incrustadas en base64.
- Riesgo de alucinación, sesgos conocidos y cobertura lingüística: no disponible en la informacion proporcionada.
- Licencia Apache 2.0 permite uso comercial, pero el etiquetado de idiomas figura como no disponible y no se documentan restricciones adicionales.

## Enlaces
- Hugging Face: https://huggingface.co/GreenBitAI/Qwen3.8-27B-4bit
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Releases del runtime gbx_lm: https://github.com/GreenBitAI/gbx-lm/releases/latest/download/gbx_lm-darwin-arm64.tar.gz (Mac) y `gbx_lm-linux-arm64.tar.gz` en el mismo release para DGX Spark
- Repositorio del runtime: https://github.com/GreenBitAI/gbx-lm
