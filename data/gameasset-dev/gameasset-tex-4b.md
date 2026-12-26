# GameAsset-dev/GameAsset-Tex-4B

## Resumen

GameAsset-Tex-4B es un adaptador LoRA de texturización 3D multi-vista para mallas, desarrollado por GameAsset.dev (Studie-Tech ApS) sobre el modelo de difusión `black-forest-labs/FLUX.2-klein-base-4B`. El modelo toma una malla 3D y una referencia en PNG con transparencia, genera vistas multi-vista a 1536 px y produce un atlas de textura horneado de 2048x2048, orientado a la creación de assets de videojuego.

El adaptador tiene rango 256 con 80 pares de capas (double y single block) y se distribuye en formato PEFT y como LoRA nativo de ComfyUI, junto con un decodificador VAE foreground CC0 de 1536 px y una condicional vacía precomputada de Qwen3-4B que evita cargar ese codificador (ahorro de ~8 GB de VRAM). El modelo base es un transformer de difusión de 4B de parámetros con contexto multimodal; el LoRA añade ~1,48 GB de pesos adicionales.

Es relevante ahora porque permite ejecutar texturización 3D de calidad 2K en GPUs NVIDIA de 12 GB (8,29 GB de pico en `fp8_e4m3fn`, 11,90 GB en BF16), algo que habitualmente requiere GPUs de 24 GB o superiores, y porque emplea únicamente componentes con licencia permisiva (Apache-2.0 y CC0-1.0), lo que elimina las restricciones habituales de los modelos de texturización 3D comerciales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer de difusión FLUX.2-klein-base-4B; rank 256, alpha 256, 80 pares de capas |
| Parametros totales | Modelo base 4B; adaptador LoRA ~1,48 GB en safetensors (parametros efectivos del adaptador no disponibles) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica / no disponible (modelo de difusión, no de texto) |
| Tipos de cuantizacion | BF16 (`default`) y `fp8_e4m3fn`; kernels Triton FP8-TW opcionales para Blackwell |
| Idiomas soportados | No disponible (modelo de imagen/3D; la condicional de texto usa Qwen3-4B) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (LoRA PEFT y ComfyUI), `.pt` (decodificador VAE y condicional vacía), JSON de workflow |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA de rango 256 (`alpha=256`) aplicado sobre 80 pares de capas (bloques double y single) de `black-forest-labs/FLUX.2-klein-base-4B`, un transformer de difusión de 4B de parámetros. El pipeline es de tipo `image-to-3d`: recibe una malla 3D y una imagen de referencia con transparencia, genera 10 vistas a 1536 px mediante el decodificador VAE foreground incluido (`140` tensores en bf16, CC0), y hornea un atlas de 2048x2048 con el método `sharp_anchor_v2`. La condicional de texto se precomputa con Qwen3-4B y se distribuye como `empty_pos_4b.pt`, de modo que en inferencia no es necesario cargar dicho codificador.

El entrenamiento se realizó desde cero únicamente con componentes permisivos, sobre el dataset CC0-1.0 `YiboZhang2001/G-buffer-TexVerse`. La model card menciona la disponibilidad de documentación de entrenamiento y de resultados negativos en `docs/training.md` del repositorio GitHub, pero no detalla en la información disponible el número de tokens, la composición exacta del dataset, ni si se aplicaron fases de RLHF o DPO (no disponible). Tampoco se especifica en la información proporcionada el uso de decodificación especulativa ni mecanismos de atención lineal; el modelo incorpora kernels Triton FP8-TW y SageSLA como opción de aceleración en GPUs Blackwell.

## Capacidades

- Texturización 3D multi-vista de mallas: genera vistas consistentes a 1536 px a partir de una malla y una referencia PNG con transparencia.
- Horneado de atlas de textura a 2048x2048 mediante `sharp_anchor_v2`.
- Generación de assets de videojuego: el autor lo emplea para producir assets 3D para TheNinja-RPG.
- Integración con ComfyUI mediante nodos personalizados (`GameAssetTex4BEmptyConditioning`) y parcheo automático de `UltraTex-ComfyUI-nodes` para `hidden_size=3072`.
- Compatibilidad con formatos PEFT y LoRA nativo de ComfyUI (bit-exactos entre sí).
- Condicional vacía precomputada para reducir el pico de VRAM (~8 GB de ahorro al evitar Qwen3-4B).
- Inferencia local en GPUs NVIDIA de 12 GB o más (RTX 30, 40 y 50 series).
- No dispone de tool calling, razonamiento multi-paso ni capacidades de agente; no es un modelo de lenguaje.

## Casos de uso

- Producción de assets para videojuegos indie: el flujo ComfyUI incluido permite texturizar mallas de ~45k triángulos con un atlas 2K en GPUs de 12 GB, lo que hace viable un pipeline de assets dentro de un estudio pequeño sin GPUs de datacenter.
- Prototipado rápido de personajes y props: a partir de una malla base y una referencia 2D, se obtiene una textura final en menos de dos minutos en una RTX 6000 Ada (78,7 s en BF16) o en ~50 s en una A100.
- Integración en pipelines de CI/CD de contenido: el workflow JSON y los nodos de ComfyUI permiten automatizar la generación de texturas con semilla fija (`seed=42` en los ejemplos) para reproducibilidad entre builds.
- Texturización por lotes en servidores con A100/H100: el modo BF16 ofrece 50,6 s totales por asset en A100-SXM4-80GB, adecuado para procesar catálogos completos de mallas.
- Exploración interactiva y revisión de arte: el Space con visor 3D interactivo permite comparar el resultado del LoRA de 4B frente a UltraTex 9B sobre las mismas mallas y semilla.
- Educación y experimentación con difusión aplicada a 3D: al ser Apache-2.0 y estar entrenado solo con datos CC0, es apto para cursos, trabajos académicos y publicación de resultados sin restricciones de licencia.
- Despliegue en estaciones de trabajo con DGX Spark (GB10): con los kernels Triton FP8-TW y SageSLA se alcanzan 44,3 s por asset con ~13,8 GB de pico en el pipeline completo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K u otros) en la información disponible, ya que el modelo no es de lenguaje. Sí se publican mediciones de tiempo y VRAM por GPU sobre la malla `Crimson Kitsune Shinobi` (45k triángulos, 10 vistas a 1536 px, horneado 2048x2048, `empty_pos_4b.pt`, `tiled_decode=false`):

| GPU | Arquitectura | Modo | Generación de vistas | Horneado 2K | Total | VRAM pico |
|---|---|---|---:|---:|---:|---:|
| NVIDIA RTX A6000 | Ampere (SM 8.6) | BF16 | 86,2 s | 16,1 s | 102,3 s | 11,90 GB |
| NVIDIA RTX A6000 | Ampere (SM 8.6) | fp8_e4m3fn | 122,9 s | 18,2 s | 141,1 s | 8,29 GB |
| NVIDIA RTX 6000 Ada | Ada (SM 8.9) | BF16 | 71,1 s | 7,7 s | 78,7 s | 11,90 GB |
| NVIDIA RTX 6000 Ada | Ada (SM 8.9) | fp8_e4m3fn | 85,4 s | 8,8 s | 94,2 s | 8,29 GB |
| NVIDIA A100-SXM4-80GB | Ampere (SM 8.0) | BF16 | 44,8 s | 5,8 s | 50,6 s | 11,90 GB |
| NVIDIA A100-SXM4-80GB | Ampere (SM 8.0) | fp8_e4m3fn | 63,1 s | 6,7 s | 69,8 s | 8,29 GB |
| NVIDIA GB10 (DGX Spark) | Blackwell (SM 12.1) | Triton FP8-TW + SageSLA | 39,9 s | 4,4 s | 44,3 s | ~13,8 GB (pipeline completo) |

En esta tabla se observa que BF16 es 20-40 % más rápido que `fp8_e4m3fn` en ComfyUI estándar, pero consume 11,90 GB frente a 8,29 GB. El autor menciona una comparación completa entre las variantes de 9B y 4B en `docs/benchmarks.md` del repositorio.

## Requisitos de hardware

- VRAM mínima: 12 GB con `weight_dtype=fp8_e4m3fn` (8,29 GB de pico) y `tiled_decode=true`.
- VRAM recomendada: 16 GB o más con BF16 (`weight_dtype=default`), 11,90 GB de pico y un 20-40 % más rápido en ComfyUI estándar.
- GPUs probadas: RTX A6000, RTX 6000 Ada, A100-SXM4-80GB y NVIDIA GB10 (DGX Spark).
- GPUs de consumo compatibles: el autor indica funcionamiento en cualquier GPU NVIDIA de 12 GB o más, incluyendo series RTX 30, 40 y 50.
- Opción de cuantización agresiva: kernels Triton FP8-TW y SageSLA opcionales para Blackwell (GB10).
- Despliegue: ComfyUI con el pack de nodos personalizados `studie-tech/GameAsset-Tex-4B` y `UltraTex-ComfyUI-nodes`; el repositorio incluye workflow JSON listo para arrastrar. No se menciona soporte para vLLM, llama.cpp, Ollama o TGI (no aplican a un modelo de difusión).
- Latencia: entre 44,3 s (GB10) y 141,1 s (A6000 en fp8) por asset en el escenario de benchmark; el horneado de 2K supone entre 4,4 s y 18,2 s del total.
- Throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto / resolución | Licencia | Rendimiento / disponibilidad |
|---|---|---|---|---|---|
| GameAsset-Tex-4B | LoRA sobre difusión 4B para texturización 3D | Base 4B + LoRA ~1,48 GB | 10 vistas a 1536 px, atlas 2K | Apache-2.0 | 44-141 s por asset; caben en 12 GB |
| UltraTex 9B | Texturización 3D multi-vista (referencia del autor) | ~9B | Multivista (resolución no disponible) | No disponible en la información | Usado como referencia de comparación visual; tiempos no disponibles |
| FLUX.2-klein-base-4B | Modelo base de difusión sin LoRA | 4B | No disponible | Apache-2.0 | Sin capacidades de texturización 3D sin adaptador |
| YiboZhang2001/G-buffer-TexVerse | Dataset CC0 (no modelo) | No aplica | No aplica | CC0-1.0 | Usado para entrenamiento |

## Limitaciones y advertencias

- El modelo es un adaptador LoRA: sin el modelo base `black-forest-labs/FLUX.2-klein-base-4B` y el VAE `flux2-vae.safetensors` no es funcional.
- El rendimiento en GPUs de 12 GB obliga a `fp8_e4m3fn` y `tiled_decode=true`, lo que penaliza la latencia (el caso A6000 pasa de 102,3 s a 141,1 s).
- Dependencia de ComfyUI y de un pack de nodos personalizados que parchea `UltraTex-ComfyUI-nodes`; cambios en esos nodos pueden romper el workflow.
- Los datos de calidad se presentan como comparaciones visuales y tiempos de ejecución; no hay métricas cuantitativas publicadas de fidelidad de textura (PSNR, LPIPS, CLIP score) ni evaluación perceptual formal.
- No se especifican restricciones de idioma ni sesgos del modelo base de difusión; el modelo hereda los sesgos y riesgos de alucinación visual de FLUX.2-klein-base-4B, que no están documentados en la información disponible.
- Los resultados se han medido con una única malla y semilla (`seed=42`, `Crimson Kitsune Shinobi`); no hay evidencia publicada de generalización a otros estilos o geometrías complejas.
- El aviso de licencia Apache-2.0 del LoRA no cubre necesariamente el uso comercial de pesos derivados si el modelo base tuviera condiciones adicionales; conviene verificar la licencia de FLUX.2-klein-base-4B antes de producción (la información disponible solo lista Apache-2.0 para el adaptador).
- El modelo fue creado y actualizado el 2026-12-23; las descargas son 0 en el momento de la consulta, por lo que la comunidad de usuarios es todavía incipiente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/GameAsset-dev/GameAsset-Tex-4B
- Modelo base: https://huggingface.co/black-forest-labs/FLUX.2-klein-base-4B
- Dataset de entrenamiento: https://huggingface.co/datasets/YiboZhang2001/G-buffer-TexVerse
- Demo ZeroGPU: https://huggingface.co/spaces/NanoMathias/GameAsset-Tex-4B
- Visor 3D interactivo (4B frente a 9B): https://huggingface.co/spaces/GameAsset-dev/GameAsset-Tex-4B-Viewer
- Repositorio GitHub (nodos ComfyUI, código, workflows, kernels Triton FP8, entrenadores DDP): https://github.com/studie-tech/GameAsset-Tex-4B
- Documentación de benchmarks: https://github.com/studie-tech/GameAsset-Tex-4B/blob/main/docs/benchmarks.md
- Documentación de entrenamiento y resultados negativos: https://github.com/studie-tech/GameAsset-Tex-4B/blob/main/docs/training.md
- Pipeline 3D completo alojado: https://www.gameasset.dev
- Nodos ComfyUI de UltraTex (dependencia): https://github.com/Mstafa-awad/UltraTex-ComfyUI-nodes
- Juego del autor (TheNinja-RPG): https://www.theninja-rpg.com
