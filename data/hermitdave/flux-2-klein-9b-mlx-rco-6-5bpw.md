# hermitdave/FLUX.2-klein-9B-MLX-RCO-6.5bpw

## Resumen

FLUX.2-klein-9B-MLX-RCO-6.5bpw es una cuantización mixta en formato MLX del modelo de generación de imágenes black-forest-labs/FLUX.2-klein-9B, publicada por el usuario hermitdave. Se trata del checkpoint completo de 9B parámetros (no la variante destilada), convertido desde BF16 (~30 GiB) a un pack de ~12,4 GiB mediante el asignador RCO (Rate-Constraint Optimizer) del pipeline rco-mlx. El objetivo es ejecutar FLUX.2-klein en hardware Apple Silicon con memoria unificada limitada sin renunciar al modelo completo.

La cuantización combina tres esquemas: el transformer DiT en precisión mixta (~6,87 bpw efectivos, grupo 64, escalas de 32 bits, globales en BF16), el codificador de texto a 6 bits afín (grupo 64) y un VAE propio en BF16 con 8 capas lineales del mid-block a 4 bits, generado con la función `save_model` de mflux. El pack se distribuye en el layout de mflux y es compatible tanto con mflux como con MLX-Serve.

Es relevante porque demuestra que un modelo de difusión de 9B puede caber en equipos con 16-18 GB de memoria unificada manteniendo una fidelidad medible frente al BF16 (21,40 dB PSNR y LPIPS 0,1493 en un test de 100 prompts a 512²). La licencia Apache 2.0 del modelo base se hereda en esta cuantización.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DiT (Diffusion Transformer) con codificador de texto y VAE; FLUX.2-klein 9B completa (no destilada) |
| Parametros totales | 9B (modelo base) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo text-to-image) |
| Tipos de cuantizacion | DiT afín mixto RCO pool 6,5 (grupo 64, escalas 32 bits, globales BF16); text encoder 6 bits afín (grupo 64); VAE BF16 con 8 lineales mid-block a 4 bits |
| Idiomas soportados | no disponible (prompts en lenguaje natural; el modelo base no declara lista de idiomas) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors en layout mflux (MLX) |

## Arquitectura y entrenamiento

El modelo base FLUX.2-klein-9B es un modelo de difusión de tipo DiT de 9B parámetros, orientado a text-to-image, desarrollado por Black Forest Labs. Esta publicación no entrena el modelo: solo lo cuantiza. La arquitectura incluye un transformer de difusión (DiT), un codificador de texto y un VAE decodificador. La cuantización se aplica por componente con esquemas distintos.

El método RCO asigna precisión por tensor mediante programación dinámica sobre una base de datos de error RTN (round-to-nearest) calculada en streaming, con relMSE por tensor a varios anchos de bits y grupo 64, apuntando a un presupuesto global de 6,5 bits. El resultado alcanza ~6,87 bpw efectivos incluyendo globales y embeddings en BF16. El error relativo MSE ponderado reportado es 0,00050. El codificador de texto usa cuantización afín de 6 bits con grupo 64. El VAE se generó con la función real `save_model` de mflux sobre la base BF16 con `quantize=4`, y se extrajo del pack guardado; el autor advierte que los VAE ensamblados a mano fallan en uno de los dos runtimes. No se dispone de información sobre los datos de entrenamiento del modelo base en la información proporcionada.

## Capacidades

- Generación de imágenes a partir de prompts de texto (text-to-image), con resolución de 512×512 y 1024×1024.
- Control de semilla para reproducibilidad (seed 42 en los tests reportados).
- Programación de pasos de difusión (los tests de fidelidad usan 4 pasos).
- Compatibilidad con dos runtimes MLX: mflux (CLI `mflux-generate-flux2`) y MLX-Serve (API REST `/v1/images/generations`).
- Carga del pack completo en un único directorio, con VAE propio que funciona en ambos runtimes.
- No soporta tool calling, agentes ni razonamiento multi-paso: es exclusivamente un modelo de imagen.
- Capacidades multilingües: no disponibles; depende del codificador de texto del modelo base.

## Casos de uso

- Generación de imágenes en Mac con memoria unificada limitada: el pack de ~12,4 GiB permite ejecutar FLUX.2-klein-9B completo en equipos Apple Silicon de gama alta (32 GB o más), donde el BF16 de ~30 GiB no cabría con holgura.
- Prototipado rápido de pipelines text-to-image en local: con `mflux-generate-flux2` se puede iterar sobre prompts y semillas sin depender de servicios en la nube, útil para diseñadores y equipos de producto.
- Servicio de generación de imágenes vía API con MLX-Serve: registrar el directorio local con `POST /v1/load-model` y exponer `POST /v1/images/generations` permite integrar el modelo en aplicaciones internas con una API compatible con el formato de OpenAI.
- Evaluación de cuantizaciones para investigación: el pack incluye `rco_allocation.json` y `RESTAMP_NOTE.md`, lo que facilita reproducir y auditar la asignación de bits por tensor en estudios de compresión de modelos de difusión.
- Generación de ilustraciones y assets a 1024×1024: el backend de MLX-Serve está fijado a esa resolución, adecuado para banners, mockups y material gráfico de tamaño medio.
- Comparación de fidelidad entre esquemas de cuantización: los datos de PSNR y LPIPS frente a BF16 permiten elegir entre este pack, el de 4 bits y el de 6 bits de mlx-community según el equilibrio calidad/memoria requerido.

## Benchmarks y rendimiento

Fidelidad medida frente al pipeline BF16 del modelo base, seed 42, 4 pasos, 100 prompts de DiffusionDB (disjuntos del conjunto de calibración):

**512² (n=100)**

| Arm | PSNR vs BF16 | LPIPS |
|---|---|---|
| u6te6 (este pack) | 21,40 dB | 0,1493 |
| u4bf (mismo DiT, text encoder BF16) | 19,42 dB | 0,2010 |
| mlx-community 4-bit | 16,73 dB | 0,3035 |
| mlx-community 6-bit | 24,31 dB | 0,0895 |

**1024² (subconjunto n=10)**

| Arm | PSNR vs BF16 |
|---|---|
| u6te6 (este pack) | 18,03 dB |
| u4bf | 16,73 dB |

**Gate de empaquetado dual-runtime** (referencia mflux 1024² frente a MLX-Serve sobre el mismo directorio, mismo VAE):

| Pack | PSNR | Resultado |
|---|---|---|
| u6te6 | 39,86 dB | PASS |

No se han publicado resultados de benchmarks estándar (FID, CLIP score, etc.) en la información disponible.

## Requisitos de hardware

- VRAM/memoria unificada estimada: ~12,4 GiB para el pack completo en MLX; el BF16 equivalente requiere ~30 GiB.
- Hardware objetivo: Apple Silicon con memoria unificada (MLX). No aplica a GPU NVIDIA/AMD, ya que el formato es específico de MLX.
- Equipos recomendados: Mac con 32 GB de memoria unificada o más (M2 Pro/Max, M3 Pro/Max, M4 Pro/Max); con 16 GB el margen es muy ajustado al sumar el estado de activación y el VAE.
- No cabe en GPU consumer tipo RTX 4090 en este formato; para esas GPUs habría que usar los pesos originales en safetensors con otro runtime.
- Opciones de despliegue: mflux (CLI) y MLX-Serve (API REST). No compatible con vLLM, llama.cpp, Ollama ni TGI, que no soportan este formato de difusión MLX.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Calidad (PSNR 512² vs BF16) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este pack (RCO 6,5 bpw) | 9B | no disponible | 21,40 dB / LPIPS 0,1493 | apache-2.0 | Hugging Face (mflux) |
| mlx-community flux2-klein-9b-4bit | 9B | no disponible | 16,73 dB / LPIPS 0,3035 | apache-2.0 (heredada) | Hugging Face |
| mlx-community flux2-klein-9b-8bit | 9B | no disponible | 24,31 dB / LPIPS 0,0895 | apache-2.0 (heredada) | Hugging Face |
| FLUX.2-klein-9B BF16 (base) | 9B | no disponible | referencia | apache-2.0 | Hugging Face |

El pack de 8 bits de mlx-community ofrece mayor fidelidad (24,31 dB) a costa de mayor tamaño; el de 4 bits ocupa menos pero degrada notablemente (16,73 dB). Este pack se sitúa en un punto intermedio con ~12,4 GiB.

## Limitaciones y advertencias

- Compresión con pérdida: la cuantización introduce degradación medible frente al BF16 (21,40 dB PSNR a 512², 18,03 dB a 1024²).
- Solo text-to-image: no admite tool calling, agentes ni otras modalidades.
- Las métricas de fidelidad son de una sola semilla (42) y con un schedule de 4 pasos; el subconjunto a 1024² es de solo 10 prompts.
- El gate de 39,86 dB es una comprobación de empaquetado entre runtimes, no una medida de calidad frente a BF16.
- Formato exclusivo MLX: no utilizable en GPU NVIDIA/AMD ni en runtimes estándar de difusión (diffusers, ComfyUI).
- Riesgo de sesgos y alucinaciones visuales heredado del modelo base FLUX.2-klein-9B; no se documentan en esta publicación.
- Licencia Apache 2.0 heredada del modelo base; conviene revisar los términos de Black Forest Labs para uso comercial del modelo original.
- El pack tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validación de la comunidad más allá de los tests del autor.

## Enlaces

- Hugging Face: https://huggingface.co/hermitdave/FLUX.2-klein-9B-MLX-RCO-6.5bpw
- Modelo base: https://huggingface.co/black-forest-labs/FLUX.2-klein-9B
- Pipeline de cuantización rco-mlx: https://github.com/hermitdave/rco-mlx
- Runtime mflux: https://github.com/mflux-community/mflux
- Packs de comparación mlx-community: https://huggingface.co/mlx-community
