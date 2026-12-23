# GameAsset-dev/GameAsset-Tex-4B

## Resumen

GameAsset-Tex-4B es un adaptador LoRA de texturizado 3D multi-vista a 2K desarrollado por GameAsset.dev (Studie-Tech ApS) sobre el modelo de difusion `black-forest-labs/FLUX.2-klein-base-4B`. Su proposito es generar texturas de alta resolucion (hasta 1536 px por vista, con bake final a 2048x2048) para mallas 3D a partir de una referencia visual, orientado a la produccion de assets para videojuegos. El adaptador tiene rango 256 y cubre 80 pares de capas double+single del transformer de difusion.

El paquete incluye tres componentes adicionales: un decoder VAE de primer plano a 1536 px afinado sobre 8.000 tiles CC0 de albedo, una condicion vacia precomputada de `Qwen3-4B` que evita cargar el codificador de texto en memoria (ahorro de unos 8 GB de VRAM) y un workflow listo para arrastrar en ComfyUI. Todo el pipeline esta entrenado exclusivamente con componentes permisivos (Apache-2.0 y CC0-1.0), sin usar pesos del modelo 9B ni checkpoints no comerciales.

Su relevancia practica reside en el coste: funciona en cualquier GPU NVIDIA con 12 GB o mas (series RTX 30, 40 y 50) en ComfyUI estandar, con un pico de 8,29 GB en `fp8_e4m3fn` y 11,90 GB en BF16. El repo pesa 3,1 GB y la licencia es Apache-2.0, lo que permite uso comercial sin restricciones adicionales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer de difusion FLUX.2-klein-base-4B; rango 256, alpha 256, 80 pares de capas double+single |
| Parametros totales | No disponible (adaptador LoRA de 1,48 GB; modelo base de 4B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo de imagen, no de texto) |
| Tipos de cuantizacion | BF16 (pesos por defecto) y fp8_e4m3fn; kernels Triton FP8 opcionales |
| Idiomas soportados | No disponible (condicionamiento vacio precomputado; no procesa texto libre) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (LoRA PEFT y ComfyUI), .pt (decoder VAE y condicionamiento vacio), .json (workflow) |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA de rango 256 (alpha 256) aplicado sobre 80 pares de capas double y single del transformer de difusion `FLUX.2-klein-base-4B`, con `hidden_size=3072`. El pipeline completo consta de: generacion multi-vista a 1536 px (10 vistas en los benchmarks), un decoder VAE de primer plano afinado sobre 8.000 tiles CC0 de 1536x1536 con funcion de perdida `L2 + 0.25*L1 + 0.5*border + 0.15*edge + 0.08*LPIPS`, y un bake final a 2048x2048 con el algoritmo `sharp_anchor_v2`. La condicion de texto se precomputa con `Qwen3-4B` en un tensor `empty_pos_4b.pt` de 15,7 MB, lo que elimina la necesidad de cargar el codificador de texto en inferencia.

El entrenamiento se realizo sobre los 32 shards (43.869 objetos) del dataset CC0 `YiboZhang2001/G-buffer-TexVerse`, en dos etapas con DDP y FlashAttention cuDNN denso: primera etapa a 1024 px con 32.000 vistas, segunda a 1536 px con 9.600 vistas ponderadas por riqueza. Se aplico una perdida normalizada por vista con pesos por angulo (`F=0.70, L=1.30, Bk=1.40, R=1.30, Top=1.60, Bot=1.10`) y una perdida de borde basada en gradiente espacial 2D sobre `x1_hat`. No se emplearon pesos del modelo 9B ni destilacion de 9B. El repositorio incluye kernels Triton FP8 y entrenadores DDP bajo licencia MIT.

## Capacidades

- Texturizado 3D multi-vista a partir de una malla y una imagen de referencia transparente (pipeline `image-to-3d`).
- Generacion de texturas a 1536 px por vista con bake final a 2048x2048.
- Integracion nativa en ComfyUI mediante un workflow listo para arrastrar y un nodo `GameAssetTex4BEmptyConditioning`.
- Compatibilidad con formato LoRA PEFT y formato LoRA nativo de ComfyUI (bit-exactos entre si).
- Ejecucion local en GPU consumer de 12 GB o mas, con modo `fp8_e4m3fn` para reducir VRAM.
- Aceleracion opcional con kernels Triton FP8-TW y SageSLA en arquitecturas Blackwell.
- No dispone de tool calling, agentes, razonamiento multi-paso ni capacidades multilingues: es un modelo de difusion de imagen condicionado.

## Casos de uso

- Produccion de assets para videojuegos: generar texturas 2K para mallas de 45k triangulos (como el caso de benchmark `Crimson Kitsune Shinobi`) en menos de dos minutos en una RTX A6000, lo que permite iterar sobre variantes de personaje sin salir del estudio.
- Prototipado rapido en estudios pequenos: con 12 GB de VRAM y `fp8_e4m3fn` se puede texturizar en una RTX 3060 o 4070, reduciendo la dependencia de granjas de render o servicios en la nube.
- Integracion en pipelines de ComfyUI: el workflow incluido y el nodo personalizado permiten encadenar texturizado con otros nodos de postproceso (bake, normal maps, exportacion) sin escribir codigo.
- Generacion de variantes de textura para un mismo mesh: al usar una referencia PNG transparente como condicion, se pueden producir multiples albedos coherentes con la misma malla para A/B testing artistico.
- Entrenamiento y ajuste fino propio: el repositorio MIT incluye entrenadores DDP y scripts, por lo que un equipo puede reentrenar el LoRA sobre su propio dataset CC0 o propietario respetando la licencia Apache-2.0.
- Despliegue en DGX Spark / GB10: con los kernels Triton FP8-TW y SageSLA el pipeline completo cabe en unos 13,8 GB y completa 10 vistas mas bake 2K en 44,3 s, adecuado para estaciones de trabajo locales de un solo equipo.
- Investigacion en texturizado 3D: el modelo sirve como baseline reproducible (seed 42, malla y receta publicadas) para comparar tecnicas de difusion multi-vista frente a UltraTex 9B.

## Benchmarks y rendimiento

Rendimiento medido sobre la malla `Crimson Kitsune Shinobi` (45k triangulos, `seed=42`, 10 vistas a 1536 px, bake 2048x2048 `sharp_anchor_v2`, `empty_pos_4b.pt`, `tiled_decode=false`):

| GPU | Arquitectura | Modo | View Gen | 2K Bake | Total | Peak VRAM |
|---|---|---|---:|---:|---:|---:|
| NVIDIA RTX A6000 | Ampere (SM 8.6) | ComfyUI BF16 | 86,2 s | 16,1 s | 102,3 s | 11,90 GB |
| NVIDIA RTX A6000 | Ampere (SM 8.6) | ComfyUI fp8_e4m3fn | 122,9 s | 18,2 s | 141,1 s | 8,29 GB |
| NVIDIA RTX 6000 Ada | Ada (SM 8.9) | ComfyUI BF16 | 71,1 s | 7,7 s | 78,7 s | 11,90 GB |
| NVIDIA RTX 6000 Ada | Ada (SM 8.9) | ComfyUI fp8_e4m3fn | 85,4 s | 8,8 s | 94,2 s | 8,29 GB |
| NVIDIA A100-SXM4-80GB | Ampere (SM 8.0) | ComfyUI BF16 | 44,8 s | 5,8 s | 50,6 s | 11,90 GB |
| NVIDIA A100-SXM4-80GB | Ampere (SM 8.0) | ComfyUI fp8_e4m3fn | 63,1 s | 6,7 s | 69,8 s | 8,29 GB |
| NVIDIA GB10 (DGX Spark) | Blackwell (SM 12.1) | Triton FP8-TW + SageSLA | 39,9 s | 4,4 s | 44,3 s | ~13,8 GB (pipeline completo) |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) porque el modelo no es de lenguaje. La comparativa cualitativa frente a UltraTex 9B esta en la imagen `assets/showcase_grid.jpg` del repo y en `docs/benchmarks.md`.

## Requisitos de hardware

- VRAM estimada: 8,29 GB en `fp8_e4m3fn` y 11,90 GB en BF16 para el pipeline de generacion de vistas; unos 13,8 GB para el pipeline completo con kernels Triton FP8-TW y SageSLA en GB10.
- GPU recomendadas: RTX A6000, RTX 6000 Ada, A100-SXM4-80GB y GB10 (DGX Spark) para produccion; cualquier RTX 30, 40 o 50 con 12 GB o mas para uso local.
- Cabe en GPU consumer: si, en RTX 3060 12 GB, RTX 4070, RTX 4080, RTX 4090 y equivalentes con 12 GB o mas, usando `fp8_e4m3fn` y `tiled_decode=true`.
- Despliegue: ComfyUI estandar con el nodo personalizado `GameAsset-Tex-4B` y `UltraTex-ComfyUI-nodes`; no se documentan soportes para vLLM, llama.cpp, Ollama ni TGI (no aplican a un modelo de difusion).
- Latencia y throughput: entre 44,3 s (GB10 con kernels Triton) y 141,1 s (RTX A6000 en fp8) para 10 vistas mas bake 2K; el modo BF16 es entre un 20 % y un 40 % mas rapido que fp8 en ComfyUI estandar.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento (10 vistas + bake 2K) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| GameAsset-Tex-4B | LoRA 1,48 GB sobre base 4B | No aplica | 44,3 s (GB10) a 141,1 s (A6000 fp8) | Apache-2.0 | Hugging Face + ComfyUI + codigo MIT |
| UltraTex 9B | 9B | No aplica | Comparativa cualitativa en `showcase_grid.jpg`; tiempos no disponibles | No disponible | Nodo ComfyUI `UltraTex-ComfyUI-nodes` |
| FLUX.2-klein-base-4B (sin LoRA) | 4B | No aplica | No disponible (modelo base de imagen, no texturizado 3D) | Apache-2.0 | Hugging Face |

La comparativa cuantitativa frente a UltraTex 9B no esta publicada en la informacion disponible; el autor remite a `docs/benchmarks.md` para la comparacion completa 9B frente a 4B y a los resultados negativos del entrenamiento.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles; el dataset de entrenamiento es CC0 (`YiboZhang2001/G-buffer-TexVerse`) y no se documenta un analisis de sesgos.
- Riesgo de alucinacion: no aplica en el sentido de texto, pero el modelo puede generar texturas inconsistentes entre vistas o artefactos en zonas no visibles de la malla; el bake `sharp_anchor_v2` mitiga pero no elimina este problema.
- Limitaciones de contexto o idioma: no procesa texto libre; la condicion se precomputa con `Qwen3-4B` en `empty_pos_4b.pt`, por lo que no se puede condicionar con prompts textuales sin reentrenar o sustituir ese tensor.
- Restricciones de licencia: Apache-2.0 en los pesos del LoRA y del decoder VAE; el codigo, nodos ComfyUI, kernels Triton y entrenadores estan bajo MIT. El modelo base `FLUX.2-klein-base-4B` y `Qwen3-4B` son Apache-2.0, por lo que el pipeline completo es comercialmente usable.
- Caveats para produccion: el modo `fp8_e4m3fn` es entre un 20 % y un 40 % mas lento que BF16 en ComfyUI estandar; en GPUs de 12 GB es obligatorio usar `tiled_decode=true`; el nodo personalizado parchea `UltraTex-ComfyUI-nodes` para `hidden_size=3072`, lo que puede romper si esa libreria cambia de version; el repo tiene 0 descargas y 1 like en el momento de la consulta, por lo que la validacion comunitaria es practicamente nula.
- El modelo no incluye pesos del 9B ni destilacion de 9B, por lo que la calidad frente a UltraTex 9B no esta garantizada mas alla de la comparativa visual publicada.

## Enlaces

- Hugging Face: https://huggingface.co/GameAsset-dev/GameAsset-Tex-4B
- Modelo base: https://huggingface.co/black-forest-labs/FLUX.2-klein-base-4B
- Dataset: https://huggingface.co/datasets/YiboZhang2001/G-buffer-TexVerse
- Codigo, nodos ComfyUI y entrenadores (MIT): https://github.com/studie-tech/GameAsset-Tex-4B
- Benchmarks completos: https://github.com/studie-tech/GameAsset-Tex-4B/blob/main/docs/benchmarks.md
- Documentacion de entrenamiento: https://github.com/studie-tech/GameAsset-Tex-4B/blob/main/docs/training.md
- Nodos ComfyUI de UltraTex: https://github.com/Mstafa-awad/UltraTex-ComfyUI-nodes
- Pipeline alojado: https://www.gameasset.dev
- Juego del autor: https://www.theninja-rpg.com
