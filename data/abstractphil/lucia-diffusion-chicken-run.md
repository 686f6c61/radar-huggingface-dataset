# AbstractPhil/lucia-diffusion-chicken-run

## Resumen

`lucia-diffusion-chicken-run` (también referido en la documentación como `chicken-run-apache`) es un modelo de generación de imágenes texto-a-imagen de 711,3 millones de parámetros desarrollado por AbstractPhil dentro del ecosistema `geofractal`. Se trata de un `UnifiedFlowDiT` de flujo rectificado (rectified flow) entrenado desde inicialización aleatoria como una pieza única, sin LoRAs ni adaptadores añadidos a posteriori, sobre 15 conjuntos de datos y con resolución nativa de 768×768 píxeles.

El modelo destaca por integrar en un mismo tronco DiT varios órganos co-entrenados: atención híbrida cordal/softmax con RoPE axial 2D, un módulo de condicionamiento de escena (`LuciaSceneDocumentEncoder`, cinco facetas en pentacoron), y una cabeza de predicción de profundidad 3D ciega (`CoreSubPredictor3DHead`) que alcanza una correlación RGB-a-profundidad de `r_raw = 0.9496` a 768×768. Emplea el VAE de `FLUX.2-klein-4B` y admite tres modos de condicionamiento: inglés plano, SceneDoc sin inglés y modo dual.

Es relevante ahora porque su licencia se reclasificó el 22 de diciembre de 2026 de Apache-2.0 a CC BY-NC-SA 4.0 (solo uso no comercial), tras una auditoría de procedencia que detectó que el 27,1 % de las filas de entrenamiento provienen de fuentes con licencias no verificadas (OmniEdit y Flickr2K). El código Python asociado sigue siendo Apache-2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | UnifiedFlowDiT (transformer DiT de flujo rectificado) |
| Parametros totales | 711.329.305 (711,3 M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponibles (condicionamiento en inglés y SceneDoc) |
| Licencia | CC BY-NC-SA 4.0 (pesos y manifiestos); código Apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El tronco es un DiT de 24 capas con dimensión `d=1024`, 16 cabezas de atención (`head_dim=64`) y RoPE axial 2D `GoldenIrrational`. Alterna atención cordal sobre esfera unitaria con atención softmax con QK-Norm, e incorpora cross-attention rotatoria `FIND` en las capas impares. El condicionamiento de escena se inyecta mediante `LuciaSceneDocumentEncoder` y `ZeroBornSceneConditioningBlock` en las 12 capas pares, con puentes solidificadores `AnimaCondBridge`. El módulo 3D incluye `CoreImprint3D` (512 dimensiones, inyectores early/mid/late con atenuación de looseness), `SceneBlobBridge` (acoplamiento causal escena-a-blob entre 1024 y 512 dimensiones) y una cabeza `CoreSubPredictor3DHead` en fp32.

El entrenamiento se realizó desde inicialización aleatoria en etapas progresivas de resolución (256 → 512 → 768 v1.0 → 768 v1.1), con 103.448 filas en la etapa 768 v1.0, de las cuales el 72,9 % procede de fuentes verificadas Apache-2.0/CC0-CDLA y el 27,1 % (28.044 filas) de OmniEdit-Filtered-1.2M y Flickr2K, con licencias no verificadas. La etapa v1.1 añadió 3.658 muestras de refuerzo puro Apache-2.0 (bodegones, manos de cinco dedos, retratos editoriales, anime cel-shaded), ajustó la ponderación de gradiente de alta frecuencia (`grad_w: 0.15 → 0.06`), aumentó el dropout de SceneDoc ONLY al 30 % y añadió `scene_scale ∈ [0.6, ...]`. No se menciona uso de RLHF ni DPO. La inferencia de referencia usa un ODE Midpoint RK2 de 28 pasos con el VAE de FLUX.2-klein-4B.

## Capacidades

- Generación de imágenes texto-a-imagen a 768×768 píxeles nativos, sin upscalers ni postprocesado.
- Condicionamiento en tres modos: inglés plano (Plain English Bare), SceneDoc sin inglés y modo dual inglés + SceneDoc.
- Control de cámara 5D y edición de doble fotograma (dual-frame editing).
- Predictor de profundidad 3D ciego desde RGB, con correlación `r_raw = 0.9496` / `r_detrend = 0.9445` a 768×768.
- Control de "looseness" (dial de soltura) mediante inyectores taperados early/mid/late.
- Representación de escena estructurada en cinco facetas (pentacoron).
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso ni audio.

## Casos de uso

- Generación de conceptos visuales para preproducción: el modelo produce imágenes 768×768 en 28 pasos de ODE sin postprocesado, adecuado para iterar bocetos de escena con control de cámara 5D.
- Edición de imágenes controlada por escena: el modo dual inglés + SceneDoc permite fijar la composición mediante SceneDoc y ajustar detalles con prompts en inglés, útil para variaciones consistentes de una misma escena.
- Reconstrucción de profundidad 3D desde RGB: la cabeza `CoreSubPredictor3DHead` predice profundidad ciega con `r_raw = 0.9496`, aprovechable en pipelines de generación de mapas de profundidad para composición o efectos.
- Investigación en arquitecturas DiT híbridas: al combinar atención cordal y softmax con RoPE `GoldenIrrational` y cross-attention `FIND`, sirve como banco de pruebas reproducible para estudiar variantes de atención.
- Prototipado de control de cámara y encuadre: el controlador de cámara 5D permite explorar ángulos y distancias sin reentrenar, útil en estudios de composición.
- Generación de escenas sin texto (SceneDoc ONLY): permite condicionar la imagen únicamente con la representación estructurada de escena, útil para sistemas que generan SceneDoc desde otras fuentes.
- Ajuste fino (finetuning) sobre dominio propio: la documentación incluye recetas de finetuning y extensión limpia sobre el tronco unificado, aplicable a dominios como moda o personajes sintéticos (los datasets de entrenamiento incluyen DeepFashion y personajes sintéticos).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, FID, CLIP score) en la información disponible. El único dato cuantitativo reportado es la correlación de profundidad ciega a 768×768:

| Metrica | Valor |
|---|---|
| `r_raw` (RGB a profundidad, 768×768) | 0,9496 |
| `r_detrend` (RGB a profundidad, 768×768) | 0,9445 |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 711,3 M de parámetros en fp16 el modelo ronda 1,4 GB de pesos, pero el VAE de FLUX.2-klein-4B y las activaciones a 768×768 elevan el consumo real (no cuantificado en la información).
- GPU recomendadas: no disponibles; el modelo se ejecuta en la ZeroGPU Studio del autor (AbstractPhil/lucia-diffusion-playground), lo que sugiere compatibilidad con GPUs de espacio compartido tipo H200/A100 en ZeroGPU.
- Cabe en GPU de consumo: no confirmado; por tamaño de parámetros es plausible en GPUs de 16-24 GB, pero no hay dato verificado.
- Opciones de despliegue: librería `transformers` con `custom_code` (requiere `trust_remote_code`); no se documenta soporte en vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; la inferencia de referencia usa 28 pasos de ODE Midpoint RK2.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| lucia-diffusion-chicken-run | 711,3 M | No disponible | DiT flujo rectificado + SceneDoc + 3D | CC BY-NC-SA 4.0 | Hugging Face |
| FLUX.2-klein-4B | No disponible | No disponible | DiT texto-a-imagen (su VAE se reutiliza aquí) | No disponible | Hugging Face |
| Qwen3.5-2B | 2 B (aprox.) | No disponible | LLM multimodal (base de condicionamiento) | No disponible | Hugging Face |
| Depth-Anything-V2-Small | No disponible | No disponible | Estimación de profundidad monocular | No disponible | Hugging Face |

La comparación directa con generadores texto-a-imagen de tamaño similar no está disponible en la información proporcionada; los modelos listados son bases o componentes del propio pipeline, no alternativas equivalentes.

## Limitaciones y advertencias

- Licencia no comercial: los pesos y manifiestos están bajo CC BY-NC-SA 4.0, por lo que no se permite uso comercial; el código Python asociado sí es Apache-2.0.
- Procedencia de datos parcialmente no verificada: el 27,1 % de las filas de la etapa 768 v1.0 proviene de OmniEdit-Filtered-1.2M (linaje LAION-5B y OpenImages V6) y Flickr2K (fotos con licencias de Flickr), lo que motivó la reclasificación de licencia.
- Riesgo de alucinación visual y artefactos: la model card documenta auditorías de estrés pre/post y una etapa de "polish" específica para manos de cinco dedos, retratos y estilos, lo que indica debilidades conocidas en anatomía y estilos concretos.
- Idiomas: no hay datos de soporte multilingüe; el condicionamiento textual está en inglés y el SceneDoc es una representación estructurada propia.
- Longitud de contexto: no disponible; no se especifica límite de tokens para el prompt textual.
- Dependencia de código personalizado: requiere `trust_remote_code` y la librería `geofractal`, lo que añade riesgo de mantenimiento y auditoría en producción.
- Tamaño del repositorio: 91,4 GB, lo que implica costes de almacenamiento y descarga considerables.
- Sin benchmarks públicos estándar: no hay métricas FID, CLIP ni comparativas verificables con otros generadores.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/AbstractPhil/lucia-diffusion-chicken-run
- ZeroGPU Studio interactivo: https://huggingface.co/spaces/AbstractPhil/lucia-diffusion-playground
- Índice del corpus de entrenamiento: https://huggingface.co/datasets/AbstractPowered/lucia-9b-synth-scene-pretrain
- Librería fuente (geofractal): https://github.com/AbstractEyes/geofractal
- Paper citado (OmniEdit, arXiv:2411.07199): https://arxiv.org/html/2411.07199v2
- Modelo base Qwen3.5-2B: https://huggingface.co/Qwen/Qwen3.5-2B
- Modelo base qwen3.5-2b-think-symbolic-image: https://huggingface.co/AbstractPhil/qwen3.5-2b-think-symbolic-image
- Modelo base FLUX.2-klein-4B: https://huggingface.co/black-forest-labs/FLUX.2-klein-4B
- Modelo base Depth-Anything-V2-Small: https://huggingface.co/depth-anything/Depth-Anything-V2-Small-hf
