# kefallrain/MiniMax-H3-Image-Exact-adaLN-NVFP4

## Resumen

MiniMax-H3-Image Exact-adaLN NVFP4 es una version cuantizada del modelo de difusion text-to-image MiniMax-H3-Image de MiniMaxAI, publicada por el usuario kefallrain. Se trata de un unico fichero safetensors de 12,61 GB (12.605.496.924 bytes) preparado para ejecutarse en tarjetas NVIDIA Blackwell de la serie RTX 50 con 16 GB de VRAM, integrandose en ComfyUI sin nodos adicionales.

El modelo resuelve el principal cuello de botella del checkpoint original BF16 (40,30 GB): la cuantizacion NVFP4 de las 200 proyecciones lineales pesadas de los bloques DiT reduce el peso residente de 37,53 GiB a 11,75 GiB y el pico de VRAM en inferencia de 38,11 GiB a 12,34 GiB en text-to-image a 4 MP, con una velocidad de 1,42x respecto a BF16 (10,55 s frente a 15,02 s en 6 pasos).

Ademas, sustituye 26 GB de capas de timestep por una tabla Exact-adaLN de 136 MB con salida identica, manteniendo sin cuantizar en BF16/FP32 las capas sensibles (token_refiner, condition_proj, video_patch_proj, final_layer.video_out, q_norm, k_norm, norm1, norm2). No es un lanzamiento oficial de MiniMax y la licencia comunitaria excluye territorio en la UE, Reino Unido, Corea del Sur y Estados Unidos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DiT (diffusion transformer) con bloques de atencion y MLP, condicionamiento timestep via adaLN Exact; cuantizacion selectiva NVFP4 en proyecciones lineales |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo de difusion; entrada via encoder de texto Qwen3-VL 32B en BF16 o NVFP4 AWQ) |
| Tipos de cuantizacion | NVFP4 (E2M1 empaquetado en U8 + escalas F8_E4M3 por bloque de 16 + escala F32 por tensor); capas auxiliares sin cuantizar en BF16/FP32 |
| Idiomas soportados | no disponibles |
| Licencia | minimax-h3-image-community-license (exclusiones territoriales: UE, Reino Unido, Corea del Sur, EE. UU.) |
| Formato de pesos | safetensors (single file, 12.605.496.924 bytes, SHA-256 e5a9122b14dc31ab4da67b1a7513041afb3ced7d31dd81f501c1aa16b958aa2a) |

## Arquitectura y entrenamiento

El modelo es una cuantizacion post-entrenamiento del checkpoint MiniMaxAI/MiniMax-H3-Image. La arquitectura base es un diffusion transformer (DiT) de 50 bloques (`blocks.0..49`) con proyecciones de atencion (`attn.qkv_proj`, `attn.out_proj`) y MLP (`mlp.fc1`, `mlp.fc2`), mas un `token_refiner`, `condition_proj`, `video_patch_proj` y una cabeza `final_layer.video_out` de banco de 6 pasos (PDD). La cuantizacion NVFP4 (`TensorCoreNVFP4Layout.quantize`) se aplica unicamente a las 200 proyecciones lineales pesadas indicadas; el resto de capas (normas q_norm, k_norm, norm1, norm2, token_refiner y la tabla adaLN exacta) permanecen en BF16/FP32.

La innovacion principal es el reemplazo de las capas de timestep originales (26 GB) por una tabla Exact-adaLN de 136 MB con salida identica, lo que permite cargar el modelo en 16 GB de VRAM. Los datos de entrenamiento no se documentan en la informacion disponible; al tratarse de una cuantizacion de un modelo base, no hubo reentrenamiento ni fases de RLHF/DPO en esta variante. El uso de NVFP4 requiere Tensor Cores nativos en Blackwell (RTX 50 / GB); en GPUs anteriores los pesos se dequantizan al vuelo.

## Capacidades

- Generacion de imagenes a partir de texto (text-to-image) a 4 MP en 6 pasos.
- Edicion de imagenes con referencias duales (dual-reference edit), segun los benchmarks internos del autor.
- Integracion nativa en ComfyUI con `CLIPLoader` (tipo `minimax`) y `VAELoader`, sin nodos adicionales.
- Muestreo con sigmas Exact PDD mediante `SamplerCustomAdvanced` + `KSamplerSelect(euler)` + `BasicGuider`.
- Aceleracion 4-bit en Tensor Cores NVIDIA Blackwell; dequantizacion on-the-fly en GPUs anteriores.
- Text encoder separado: Qwen3-VL 32B en BF16 (`--bf16-text-enc`) o NVFP4 AWQ.
- No se documentan capacidades de tool calling, agentes, vision input ni audio.

## Casos de uso

- Generacion de arte conceptual en estaciones de trabajo con RTX 50: el modelo produce imagenes a 4 MP en 6 pasos usando 12,34 GiB de pico de VRAM, lo que permite iterar rapidamente en una sola tarjeta de 16 GB.
- Edicion de imagenes con referencia dual: el flujo de dual-reference edit consume 14,00 GiB de pico y 20,97 s a 4 MP en 6 pasos, adecuado para retoques con dos imagenes de entrada.
- Prototipado de pipelines de difusion en ComfyUI: el single file y la compatibilidad sin nodos extra simplifican la carga en entornos de investigacion.
- Evaluacion de cuantizacion NVFP4 frente a BF16: el par de checkpoints (este y el BF16 de 40,30 GB) permite comparar calidad subjetiva con la muestra A/B incluida en el repo.
- Despliegue en estaciones locales con RTX 50 de 16 GB: evita depender de GPUs de datacenter para inferencia text-to-image a 4 MP.
- Integracion con encoders Qwen3-VL 32B ya disponibles en el ecosistema Comfy-Org: reutiliza pesos separados de texto y VAE (`minimax_h3_image_vae_fp32/fp16`).

## Benchmarks y rendimiento

| Variante | Tamano | Pesos DiT residentes | Pico VRAM DiT (4 MP T2I) | Pico VRAM DiT (4 MP Dual-Ref Edit) | Tiempo 6 pasos T2I | Tiempo 6 pasos Dual-Ref |
|---|---|---|---|---|---|---|
| Exact-adaLN BF16 | 40,30 GB | 37,53 GiB | 38,11 GiB | 40,78 GiB | 15,02 s (1,00x) | 30,38 s (1,00x) |
| Exact-adaLN NVFP4 (este) | 12,61 GB | 11,75 GiB | 12,34 GiB | 14,00 GiB | 10,55 s (1,42x) | 20,97 s (1,45x) |

Mediciones en ComfyUI 0.45.0, 4 MP, 6 pasos. No se han publicado resultados de benchmarks estándar de generacion de imagen (FID, CLIP score, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM: pico de 12,34 GiB en T2I a 4 MP y 14,00 GiB en dual-reference edit; pesos DiT residentes de 11,75 GiB.
- GPU recomendadas: NVIDIA Blackwell RTX 50-series o GB-series (aceleracion NVFP4 nativa en Tensor Cores). En GPUs anteriores funciona dequantizando al vuelo.
- Cabe en tarjetas consumer RTX 50 de 16 GB segun el autor.
- Requisitos de software: ComfyUI >= 0.45.0, comfy-kitchen >= 0.2.41, PyTorch con CUDA 13.0 o superior.
- Opciones de despliegue: ComfyUI (flujo documentado); no se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplicables a un DiT de difusion).
- Latencia: 10,55 s para 6 pasos a 4 MP en T2I y 20,97 s en dual-reference edit, segun las mediciones del autor.
- Dependencias adicionales: text encoder `qwen3vl_32b_minimax_h3_bf16.safetensors` o `qwen3vl_32b_minimax_h3_nvfp4_awq.safetensors`, y VAE `minimax_h3_image_vae_fp32/fp16.safetensors`.

## Comparativa con modelos similares

| Modelo | Parametros | Formato / tamano | VRAM pico (4 MP) | Velocidad 6 pasos | Licencia | Notas |
|---|---|---|---|---|---|---|
| MiniMax-H3-Image Exact-adaLN NVFP4 (este) | no disponible | safetensors NVFP4, 12,61 GB | 12,34 GiB | 10,55 s | Comunitaria con exclusiones territoriales | Cuantizado, ComfyUI nativo |
| MiniMax-H3-Image Exact-adaLN BF16 | no disponible | BF16 single file, 40,30 GB | 38,11 GiB | 15,02 s | Comunitaria con exclusiones territoriales | Referencia sin cuantizacion |
| MiniMaxAI/MiniMax-H3-Image (base oficial) | no disponible | no disponible en la informacion | no disponible | no disponible | Comunitaria | Modelo base oficial; sin datos adicionales |
| Alternativas de otros fabricantes | no disponible | no disponible | no disponible | no disponible | no disponible | No se dispone de datos comparativos |

## Limitaciones y advertencias

- Exclusiones territoriales en la licencia comunitaria (seccion I.5): UE, Reino Unido, Corea del Sur y Estados Unidos no estan cubiertos, por lo que el uso comercial en Espana esta restringido.
- No es una publicacion oficial de MiniMax; el autor es kefallrain y el repo base es MiniMaxAI/MiniMax-H3-Image.
- La aceleracion NVFP4 solo es nativa en Blackwell; en GPUs anteriores se pierde el beneficio y se dequantiza al vuelo.
- No hay datos públicos de evaluacion estandar (FID, CLIP score, benchmarks de texto-imagen) en la informacion disponible; la validacion se limita a una comparativa A/B subjetiva del autor.
- La cuantizacion puede introducir degradaciones en calidad frente a BF16; la muestra A/B del repo no sustituye a una evaluacion cuantitativa propia.
- Los datos de entrenamiento, sesgos y rendimiento multilingue del modelo base no estan documentados en la informacion disponible.
- Requiere combinar el fichero con un text encoder Qwen3-VL 32B y un VAE separados, lo que anade requisitos de VRAM adicionales no incluidos en las cifras del autor.
- Riesgo de alucinacion visual no evaluado: no hay metricas publicadas sobre fidelidad de prompt.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/kefallrain/MiniMax-H3-Image-Exact-adaLN-NVFP4
- Modelo base: https://huggingface.co/MiniMaxAI/MiniMax-H3-Image
- Licencia: https://huggingface.co/kefallrain/MiniMax-H3-Image-Exact-adaLN-NVFP4/blob/main/LICENSE-MODEL.md
- Codigo y workflows: https://github.com/lepetitprince716-prog/minimax-h3-image-exact-adaln-nvfp4
- Text encoder y VAE (Comfy-Org): https://huggingface.co/Comfy-Org/MiniMax-H3-Image
