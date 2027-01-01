# FujitsuPolycom/OvisOCR3-Jetson-Flare

## Resumen
OvisOCR3-Jetson-Flare es un núcleo de inferencia nativo de Hyperflare para OCR y análisis de documentos, destilado por cuantización a partir de ATH-MaaS/OvisOCR3 y publicado por FujitsuPolycom. El modelo original es multimodal de tipo imagen-texto, construido sobre Qwen3_5ForConditionalGeneration, con una torre de visión NaViT de 12 capas y un decodificador híbrido Qwen3.5-0.8B de 24 capas que combina Gated DeltaNet con atención completa.

Su relevancia práctica está en que ejecuta OCR de documentos con visión completa en una NVIDIA Jetson Orin Nano de 8 GB (SM87 / ga10b) usando el runtime nativo `flare`, sin dependencias de Python ni PyTorch y sin swap. Ofrece tres ramas: `ga10b` en BF16 sin pérdida, `q8` con pesos Q8_0 y `FA2SM87` como rama recomendada, y `q4` experimental en Q4_0. La rama `q8` declara exactitud carácter a carácter del 100 % en facturas, tablas y capturas de código, con una reducción de tamaño de disco de 1,9x frente a BF16.

## Especificaciones técnicas
| Parámetro | Valor |
|---|---|
| Arquitectura | Multimodal Qwen3_5ForConditionalGeneration: torre de visión NaViT de 12 capas + decodificador híbrido Gated DeltaNet / atención completa Qwen3.5-0.8B de 24 capas |
| Parámetros totales | no disponible |
| Parámetros activos | no disponible (no es MoE según la información disponible) |
| Longitud de contexto | 32.768 tokens; chunk de prefill de 1.024 tokens; hasta 16.384 parches visuales (buckets 512–16.384) |
| Tipos de cuantización | BF16 (rama `ga10b`), Q8_0 (`q8`, recomendada), Q4_0 (`q4`, experimental) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | Núcleo nativo Hyperflare / `flare` (no safetensors ni GGUF) |

## Arquitectura y entrenamiento
El modelo se distribuye como un núcleo exportado por `ignition-jetson` para la GPU ga10b (SM87) de Jetson Orin, con tensor parallelism 1, concurrencia máxima 2 y concurrencia de imagen 2. La parte de visión es una torre NaViT de 12 capas con procesamiento por parches visuales; el decodificador es el híbrido de Qwen3.5-0.8B, que mezcla Gated DeltaNet con atención completa. Las ramas `q8` y `q4` usan el kernel nativo `FA2SM87` con head dimension 64, mientras que `ga10b` mantiene pesos y KV en BF16 sin pérdida.

Según la model card, `ga10b` incluye 20 grafos CUDA y 178 kernels en 92 módulos; `q8` incluye 20 grafos CUDA y 171 kernels en 88 módulos; `q4` incluye 20 grafos CUDA y 179 kernels en 91 módulos. La exportación se realizó con chunk de prefill 1.024, `image_concurrency=2` y autotune desactivado. No se detallan en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO para el modelo base ATH-MaaS/OvisOCR3.

## Capacidades
- OCR de documentos e imágenes con salida en texto y tablas en Markdown, incluyendo facturas, tablas y capturas de código.
- Comprensión imagen-texto en modalidad de visión completa, con hasta 16.384 parches visuales por petición.
- Procesamiento concurrente de imágenes con `image_concurrency=2` y `C=2`, orientado a cargas de análisis de documentos.
- Extracción exacta de contenido y de HTML en la rama `q8`, con recuperación aceptable en `q4`.
- Servicio compatible con la API de chat completions (`POST /v1/chat/completions`) con mensajes de tipo `image_url` en base64.
- Decodificación voraz por defecto (`temperature=0.01`, `top_k=1`, `top_p=1.0`), adecuada para OCR determinista.
- No se documentan en la información disponible capacidades de tool calling, razonamiento multi-paso, audio ni modo de pensamiento.

## Casos de uso
- Digitalización de facturas en dispositivo: la rama `q8` procesa facturas PNG con salida en Markdown y exactitud declarada del 100 % carácter a carácter, ejecutándose en 2,25 GiB de GPU fija y 882 MiB de disco sobre una Jetson Orin Nano.
- Extracción de tablas y conversión a Markdown/HTML: el modelo está entrenado y evaluado en tablas densas; `q8` mantiene el HTML exacto y `q4` logra recuperación de contenido con algún tropiezo menor en atributos de tabla.
- Lectura de capturas de código para documentación: la evaluación de las tres ramas cubre capturas de código con resultado exacto, por lo que encaja en pipelines que convierten imágenes de snippets en texto editable.
- Procesamiento batch de páginas escaneadas en el borde: con 344.064 tokens de capacidad KV viva en `q8` (200 snapshots), se pueden encolar muchas páginas sin recarga del modelo; el arranque en frío hasta HTTP 200 es de 5,5 s.
- Servicio OCR local sin dependencias Python ni PyTorch: útil en entornos aislados donde no se puede instalar un stack de ML completo; se levanta con `flare run` y atiende por HTTP en el puerto 8001.
- Portal interno de extracción documental con dos solicitudes simultáneas: a `C=2`, `q8` entrega 134,8 tok/s en 5.095 ms por lote, suficiente para flujos de dos documentos en paralelo en una sola Jetson.
- Despliegue en AGX Orin de 32 o 64 GB: el núcleo funciona sin cambios según la model card, lo que permite reutilizar el mismo artefacto en equipos de mayor capacidad.

## Benchmarks y rendimiento
Datos medidos en NVIDIA Jetson Orin Nano Super 8 GB (SM87, 8 SM, `MAXN_SUPER`, CUDA 13.2, `C=2`, 0 llamadas JIT a `nvcc`, 0 kB de swap), según la model card:

| Métrica | `ga10b` (BF16) | `q8` (Q8_0 + FA2 HD=64) | `q4` (Q4_0 + FA2 HD=64) |
|---|---:|---:|---:|
| Tamaño en disco | 1,60 GiB | 882 MiB (1,9x menor) | 523 MiB (3,1x menor) |
| GPU fija / RAM cargada | 3,16 GiB / 3,53 GiB | 2,25 GiB / 2,57 GiB | 1,90 GiB / 2,25 GiB |
| Capacidad KV viva | 266.240 tok (155 snap) | 344.064 tok (200 snap) | 362.496 tok (211 snap) |
| Arranque en frío a HTTP 200 | 5,2 s | 5,5 s | 5,1 s |
| Decode C=1 | 49,2 tok/s | 77,7 tok/s (1,58x) | 86,2 tok/s (1,75x) |
| Visión concurrente C=2 | 92,4 tok/s (5.525 ms) | 134,8 tok/s (5.095 ms, 1,46x) | 181,0 tok/s (3.259 ms, 1,96x) |
| Exactitud OCR en 3 documentos PNG | 100 % exacta | 100 % exacta (factura, tabla, código) | 100 % de contenido (leve tropiezo en atributo `<table`) |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware
- VRAM estimada: 3,16 GiB de asignación GPU fija en `ga10b`, 2,25 GiB en `q8` y 1,90 GiB en `q4`; RAM cargada de 3,53, 2,57 y 2,25 GiB respectivamente.
- GPU objetivo: NVIDIA Jetson Orin Nano 8 GB (SM87 / ga10b), con Orin Nano Super a 25 W y perfil `MAXN_SUPER` recomendado; también funciona sin cambios en AGX Orin de 32 GB y 64 GB.
- Cabe en GPU de consumo solo si esta expone SM87 y corresponde a Orin; no se documenta soporte para RTX 4090, A100 ni H100 en la información disponible.
- Almacenamiento: SSD NVMe local con 523 MiB (`q4`), 882 MiB (`q8`) o 1,60 GiB (`ga10b`).
- Despliegue: runtime nativo `flare` (CLI `0ee77488b` o posterior); no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: ver la tabla de benchmarks (por ejemplo, 77,7 tok/s a C=1 y 134,8 tok/s a C=2 en `q8`); arranque en frío de 5,1 a 5,5 s hasta HTTP 200.
- Nota operativa: hay que pasar explícitamente `@q8`, `@ga10b` o `@q4` hasta que la autodetección de GPU Tegra NVML llegue a `flare`.

## Comparativa con modelos similares
| Modelo | Parámetros | Contexto | Rendimiento OCR | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| OvisOCR3-Jetson-Flare (`q8`) | no disponible (decodificador Qwen3.5-0.8B + torre NaViT de 12 capas) | 32.768 tok | 100 % exacta en 3 documentos de prueba; 134,8 tok/s a C=2 | Apache-2.0 | Hugging Face, runtime `flare` |
| ATH-MaaS/OvisOCR3 (modelo base) | no disponible | 32.768 tok | no disponible | Apache-2.0 | Hugging Face |
| Flare: cuantizaciones alternativas del mismo modelo (`ga10b`, `q4`) | no disponible | 32.768 tok | `ga10b` 100 % exacta; `q4` 100 % de contenido | Apache-2.0 | Mismo repositorio, ramas distintas |

No se dispone de datos de otros modelos OCR comparables en la información proporcionada, por lo que la comparativa se limita al modelo base y a las ramas del propio repositorio.

## Limitaciones y advertencias
- La rama `q4` es experimental y presenta ocasionalmente un tropiezo menor en atributos de tabla HTML en tablas densas; para salida HTML exacta se recomienda `q8` o `ga10b`.
- El modelo está exportado específicamente para ga10b / SM87; no hay garantía de funcionamiento en otras arquitecturas GPU.
- No se declaran idiomas soportados en la información disponible; no se puede asumir cobertura multilingüe del OCR.
- El muestreo por defecto es voraz; no se documenta comportamiento en modo generativo abierto ni con temperatura alta, donde el riesgo de alucinación en texto no está evaluado.
- Es obligatorio indicar la rama (`@q8`, `@ga10b`, `@q4`) al lanzar el servicio hasta que exista autodetección NVML en `flare`.
- La evaluación de exactitud se limita a tres documentos PNG (factura, tabla y captura de código); no hay evidencia publicada sobre otros dominios documentales.
- No hay datos publicados de sesgos ni de entrenamiento (tokens, composición del dataset, alineamiento), lo que impide evaluar riesgos de sesgo.
- Licencia Apache-2.0: permite uso comercial con atribución y cumplimiento de las condiciones de la licencia; el repositorio indica el publicador firmado `FujitsuPolycom`.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/FujitsuPolycom/OvisOCR3-Jetson-Flare
- Modelo base: https://huggingface.co/ATH-MaaS/OvisOCR3
- Runtime de inferencia Hyperflare: https://github.com/NVIDIA/hyperflare-inference
