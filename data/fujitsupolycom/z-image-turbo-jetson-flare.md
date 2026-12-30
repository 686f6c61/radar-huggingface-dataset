# FujitsuPolycom/Z-Image-Turbo-Jetson-Flare

## Resumen
Z-Image-Turbo-Jetson-Flare es un paquete de inferencia nativa para difusión de texto a imagen, derivado de `Tongyi-MAI/Z-Image-Turbo` (Apache 2.0) y publicado por FujitsuPolycom. No es un modelo entrenado desde cero, sino una conversión cuantizada y empaquetada para ejecutarse en `flare`, el runtime nativo de inferencia de NVIDIA Hyperflare. La cuantización aplicada es `Q4_0` con alineamiento de 16 bytes y grupos de 32, cubriendo el modelo de difusión (DiT), el codificador de texto Qwen3-4B y los embeddings de tokens.

El objetivo principal es ejecutar generación de imágenes en una placa NVIDIA Jetson Orin Nano Super de 8 GB (arquitectura `ga10b`, `sm_87`), sin dependencias de Python ni PyTorch y sin memoria de intercambio (swap). El VAE AutoencoderKL se mantiene en `bfloat16` con decodificación por mosaicos (tiled) de 352 píxeles y solapamiento de 32 píxeles, permitiendo resolver 9 resoluciones predefinidas que van desde 512x512 hasta 1344x768 y 640x1408.

Es relevante para desarrolladores que trabajan en edge AI y robótica embebida, donde el despliegue de modelos generativos es normalmente inviable por consumo de memoria. El paquete fija 6,26 GiB de memoria GPU y logra generar 512x512 en 22,7 segundos con 8 pasos, con 0 kB de swap sostenido en pruebas del autor.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Modelo de difusión latente (DiT) para texto a imagen, cuantizado sobre runtime `flare`; codificador de texto Qwen3-4B y VAE `AutoencoderKL` en `bfloat16` |
| Parámetros totales | no disponible |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (máximo de 512 tokens de texto) |
| Tipos de cuantización | `Q4_0` (grupo 32, alineado a 16 bytes, `hyperflare_q4_0_aligned_v1`); VAE en `bfloat16` |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Contenedor nativo `flare` (`kernels.safetensors` de 1,2 MiB, `graphs.safetensors` de 864 KiB, pesos principales de 5,4 GiB); no se distribuye en GGUF ni safetensors estándar de Hugging Face |

## Arquitectura y entrenamiento
El modelo base es `Tongyi-MAI/Z-Image-Turbo`, un generador de texto a imagen con arquitectura de transformador de difusión (DiT) que opera en espacio latente y está optimizado para inferencia con 8 pasos. FujitsuPolycom no ha entrenado el modelo, sino que ha realizado una exportación con el comando `ignition-diffusion export z-image-turbo-q4-sm87`, aplicando cuantización `Q4_0` al DiT, al codificador de texto Qwen3-4B y a `embed_tokens`, y manteniendo el VAE decodificador en `bfloat16`.

El empaquetado captura 20 grafos CUDA estáticos (7 de eliminación de ruido, 9 de decodificación y 4 de codificación) y 143 kernels, lo que reduce llamadas de compilación en tiempo de ejecución (`nvcc`) a cero. Las resoluciones soportadas se compilan estáticamente: 512x512, 768x768, 1024x1024, 1280x720, 720x1280, 1344x768, 768x1344, 640x1408 y 1344x576. El decodificador VAE utiliza un trazado de 44 latentes con forma estática de 352 píxeles y solapamiento de 32 píxeles para evitar costuras entre mosaicos.

No se dispone de información sobre el conjunto de datos de entrenamiento, el número de tokens, la composición del dataset ni si se emplearon técnicas de ajuste como RLHF o DPO. Esas decisiones pertenecen al modelo base y no están documentadas en la model card disponible.

## Capacidades
- Generación de imágenes de texto a imagen en 9 resoluciones predefinidas, incluyendo cuadrado (1:1), escritorio (16:9), ultrapanorámico (21:9) y móvil (9:16 y 9:20).
- Inferencia en 8 pasos o menos (rango 1 a 8), con un máximo de 512 tokens de texto de entrada.
- Ejecución nativa sin Python ni PyTorch, con cero dependencias de runtime aparte del binario `flare`.
- Servidor HTTP compatible con la API `/v1/images/generations`, incluyendo respuesta en `b64_json`.
- Generación determinista con semilla (`seed` configurable).
- Ajuste de formato de salida: el ejemplo de la model card usa `1344x768` y 8 pasos por defecto.
- No dispone de tool calling, agentes, razonamiento multi-paso ni capacidades de visión o audio.
- No hay información sobre ajuste por idioma ni sobre el comportamiento multilingüe del prompt.

## Casos de uso
- Generación de fondos de pantalla en dispositivos edge: usar la resolución `1344x768` o `640x1408` directamente bajo demanda desde un Jetson Orin Nano integrado en un kiosco o panel industrial, con latencias de 69,7 s y 60,6 s respectivamente según la model card.
- Prototipado visual en robótica embebida: genera ilustraciones o texturas de calibración sin salir del dispositivo, útil en escenarios sin conectividad a un servidor GPU externo.
- Producción de imágenes para asistentes de voz/chat embebidos: una placa Orin puede atender peticiones de imagen desde un frontend local mediante el endpoint HTTP `/v1/images/generations` con `b64_json`, integrando un flujo de texto e imagen en un único dispositivo.
- Investigación en edge AI: banco de pruebas reproducible para evaluar cuantización `Q4_0` en difusión, con métricas de vientre de swap y memoria GPU documentadas (6,26 GiB fijos, 0 kB de `VmSwap`).
- Generación de miniaturas y variantes de ilustración para catálogos con privacidad de datos: las imágenes se generan en el propio dispositivo, sin enviar prompts a servicios externos.
- Pruebas de regresión de pipelines de difusión en CI: el binario `flare` y la suscripción del publisher `FujitsuPolycom` permiten validar resoluciones y tiempos por build sobre Jetson sin contenedores Python.
- Generación de contenido para paneles publicitarios locales o cartelería dinámica: la salida en 21:9 (`1344x576`) encaja con pantallas de formato panorámico.

## Benchmarks y rendimiento
La model card publica mediciones propias de tiempo de pared y memoria en un Jetson Orin Nano Super de 8 GB (`SM87`, 8 SMs, perfil `MAXN_SUPER`, 8 pasos, `CmaTotal=16 MiB`):

| Resolución | Categoría | Tiempo (8 pasos) | VmSwap estable |
|---|---|---:|---:|
| 512x512 | Cuadrado (rápida) | 22,7 s | 0 kB |
| 768x768 | Cuadrado | 41,5 s | 0 kB |
| 1024x1024 | Cuadrado HD | 70,2 s | 0 kB |
| 640x1408 | Móvil 9:20 | 60,6 s | 0 kB |
| 1344x768 | Escritorio 16:9 | 69,7 s | 0 kB |

Datos adicionales: arranque en frío hasta HTTP 200 en 6,3 s; memoria GPU fija de 6,26 GiB; `MemAvailable` de 91 MiB tras el arranque y 109 MiB en estado estacionario tras generar; 0 llamadas JIT `nvcc`.

No se han publicado resultados de benchmarks estándar (FID, CLIP score, MMLU, HumanEval u otros) en la información disponible.

## Requisitos de hardware
- VRAM/unified memory: 6,26 GiB de memoria GPU fija en el modo exportado para Orin Nano Super 8 GB. No hay datos de consumo en otras plataformas.
- GPU objetivo: NVIDIA Jetson Orin Nano 8 GB (`ga10b`, `sm_87`); también funciona en Jetson AGX Orin de 32 GB y 64 GB con JetPack estándar, según la model card.
- No cabe en GPUs de consumo convencionales (RTX 4090, etc.) en esta exportación: los grafos CUDA y los kernels están compilados explícitamente para `sm_87`.
- Almacenamiento: NVMe local con 5,5 GiB de descarga (5,4 GiB de pesos más 22 MiB de artefactos).
- Software: runtime `flare` de NVIDIA Hyperflare (commit `0ee77488b` o posterior con soporte de difusión). Se recomienda imagen `local-inference-lab/jetson-orin-slim` con `CmaTotal=16 MiB`; perfil `MAXN_SUPER` de 25 W.
- Despliegue: `flare run FujitsuPolycom/Z-Image-Turbo-Jetson-Flare@ga10b --host 0.0.0.0 --port 8080 --memory-limit 1.0`. Antes del arranque se recomienda vaciar las cachés de página del kernel (`drop_caches`).
- Throughput y latencia: ver tabla de benchmarks; no se dispone de mediciones alternativas en otras GPUs.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto/entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Z-Image-Turbo-Jetson-Flare | no disponible | 512 tokens de texto | 22,7–70,2 s en Orin Nano Super 8 GB (8 pasos) | Apache 2.0 | Hugging Face, formato `flare` |
| Tongyi-MAI/Z-Image-Turbo (base) | no disponible | no disponible | no disponible aquí | Apache 2.0 | Hugging Face, formato original |
| Otros modelos de texto a imagen cuantizados para edge (p. ej. SDXL/SD1.5 en GGUF) | no disponible | varía | no disponible | varía | varía |

No se dispone de datos suficientes para una comparativa cuantitativa con alternativas en el mismo hardware; los únicos números publicados son los de este paquete.

## Limitaciones y advertencias
- Paquete altamente especializado: los grafos CUDA y los kernels están compilados para `sm_87` (`ga10b`). No se puede ejecutar directamente en GPUs NVIDIA de escritorio ni en otras arquitecturas sin una nueva exportación.
- Resoluciones cerradas: solo las 9 formas precompiladas; las peticiones fuera de esa lista no están soportadas por el export.
- Límite de 512 tokens de texto de entrada.
- Sin documentación sobre idiomas soportados, sesgos, alucinación visual ni calidad artística más allá del ejemplo de la model card.
- No dispone de benchmarks estándar (FID, CLIP); el rendimiento publicado es únicamente de latencia y memoria.
- Dependencia de `flare` (Hyperflare): la detección automática de GPU Tegra por NVML no está todavía en la versión estándar, por lo que hay que pasar `@ga10b` explícitamente.
- En Orin Nano 8 GB se recomienda vaciar cachés de página y usar la imagen `jetson-orin-slim` con `CmaTotal=16 MiB`; sin ellas no se garantiza la memoria disponible documentada.
- Licencia Apache 2.0 del modelo base: uso comercial permitido con atribución al autor original y a Tongyi-MAI según los términos Apache 2.0. El publisher `FujitsuPolycom` firma el paquete (`publisher.json`).
- Los datos de rendimiento son mediciones del autor; no han sido verificados por terceros.

## Enlaces
- Hugging Face: https://huggingface.co/FujitsuPolycom/Z-Image-Turbo-Jetson-Flare
- Modelo base: https://huggingface.co/Tongyi-MAI/Z-Image-Turbo
- Organización Tongyi-MAI: https://huggingface.co/Tongyi-MAI
- Runtime NVIDIA Hyperflare: https://github.com/NVIDIA/hyperflare-inference
- Imagen Jetson Orin slim: https://github.com/local-inference-lab/jetson-orin-slim
- Perfil del publisher: https://huggingface.co/FujitsuPolycom
