# hhx112340/trisplatplus

## Resumen

TriSplat++ es un proyecto de investigacion sobre reconstruccion y renderizado novel-view basado en triangle splatting y el backbone de profundidad DA3-GIANT-1.1. El repositorio de Hugging Face `hhx112340/trisplatplus` no contiene un modelo de lenguaje, sino artefactos de entrenamiento: checkpoints parciales (solo cabezas), graficas de analisis y comparativas visuales. El checkpoint destacado es `trisplatpp_stage1_v6_near005_floor4_s250.ckpt`, de 186,11 MiB en FP32 con 266 tensores.

La relevancia actual del proyecto reside en su objetivo tecnico: reducir los huecos (holes) de cobertura en el renderizado de escenas con primitivas triangulares, manteniendo la calidad de interpolacion y extrapolacion de vistas. Para ello introduce un plano cercano seguro (`near_plane=0.05`), un suelo de escala subpixel (`triangle_scale_floor=4.0`) y un fallback de cobertura a dos pasadas diferenciable en el decodificador.

Es importante senalar que estos checkpoints son artefactos de solo cabeza y deben combinarse en tiempo de ejecucion con el checkpoint completo `DA3-GIANT-1.1`; no son modelos autonomos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Head-only sobre backbone DA3-GIANT-1.1 con triangle splatting (TSDPT nativo) y UNet de refinado de normales a 4 escalas |
| Parametros totales | no disponible (checkpoint de 186,11 MiB en FP32, 266 tensores) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (no es un modelo de lenguaje) |
| Tipos de cuantizacion | no disponible (checkpoint distribuido en FP32) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | `.ckpt` (checkpoint PyTorch, FP32) |

## Arquitectura y entrenamiento

El artefacto incluye cuatro modulos: `encoder.da3.model.gs_head.*` (78 tensores, ajustado 250 pasos con `near_plane=0.05` y `triangle_scale_floor=4.0` sobre el split de entrenamiento DL3DV de 540 escenas), `encoder.texture_head.*` (14 tensores, `texture_fix_layout=true`), `encoder.highfreq_opacity_head.*` (12 tensores, cabeza de opacidad residual a resolucion completa con 12 canales) y `encoder.normal_refiner.*` (162 tensores, UNet `NormalRefinementHead` adaptado de DA3 a TriSplat, preservado de `nr500`). No se incluyen pesos redundantes del backbone DA3 ni de profundidad.

El entrenamiento de la etapa 1 v6 se realizo en 250 pasos sobre el split de entrenamiento completo de DL3DV (540 escenas, sin escenas held-out). Las innovaciones tecnicas documentadas son: (1) descenso del cull de profundidad central en CUDA de `0.2f` a `0.05f` con guarda por vertice (`p_hom.w > 0.01f` en `forward.cu`), que elimina el 45,25 % de huecos solo-DA3 (84,9 % en `lobby`) sin NaN/Inf ni explosiones; (2) suelo de escala subpixel `triangle_scale_floor=4.0`; y (3) fallback de cobertura a dos pasadas diferenciable en el decodificador (`C_out = C_1 + (1 - alpha_1) * (C_2 - bg)`) sobre los mismos 602.112 primitivos, con un coste de +4,8 ms/vista. Requiere recompilar `submodules/diff-triangle-rasterization` desde la rama `train/stage1-v4-minimal`.

## Capacidades

- Renderizado novel-view de escenas 3D mediante triangle splatting.
- Interpolacion y extrapolacion de vistas (evaluado a 224x448 con `T=5.0, sh_degree=0`).
- Reduccion de huecos de cobertura mediante plano cercano seguro y fallback a dos pasadas.
- Refinado de normales a 4 escalas mediante UNet.
- Cabeza de opacidad residual de alta frecuencia a resolucion completa (12 canales).
- No es un modelo de lenguaje: no soporta generacion de texto, codigo, tool calling ni agentes.

## Casos de uso

- Reconstruccion de escenas 3D a partir de conjuntos de imagenes: el modelo genera primitivas triangulares y las renderiza para sintetizar vistas nuevas, util en pipelines de fotogrametria y gemelos digitales.
- Evaluacion de investigacion en novel-view synthesis: permite comparar configuraciones (`near_plane`, `triangle_scale_floor`, una o dos pasadas) sobre el mismo conjunto de primitivos y medir PSNR, SSIM y LPIPS.
- Post-procesado de mallas y superficies: al no duplicar primitivos, el fallback a dos pasadas preserva los pipelines de malla conectada aguas abajo.
- Prototipado de renderizado en tiempo casi real: el coste adicional de +4,8 ms/vista hace viable la inferencia interactiva en GPU de datacenter.
- Benchmarking reproducible: los scripts `eval_stage1_vs_trisplat.py` permiten reproducir las comparativas frente a TriSplat oficial.
- Investigacion sobre cobertura y artefactos de rasterizacion: las guardas de plano cercano y el suelo de escala sirven como referencia para corregir huecos y micro-slits en otros rasterizadores diferenciables.

## Benchmarks y rendimiento

Benchmark held-out de 4 escenas (224x448, `T=5.0, sh_degree=0`):

| Modelo / checkpoint | Ajustes | PSNR interp (negro / blanco) | SSIM (blanco) | LPIPS (blanco) | Alpha / huecos (<0,5) |
|---|---|---|---|---|---|
| TriSplat (referencia) `dl3dv_trisplat.ckpt` | `near=0.2` | 23,71 / 23,53 | 0,820 | 0,186 | 0,996 / 0,11 % |
| Legacy `trisplatpp_lgtm_step2700.ckpt` | `near=0.2` | 20,01 / 20,42 | 0,762 | 0,270 | 0,966 / 2,28 % |
| Stage 1 v4 (8xA800 DDP, paso 5000) | `near=0.2` | 21,22 / 21,50 | 0,8215 | 0,2084 | 0,9736 / 1,97 % |
| `trisplatpp_stage1_v4_ddp8_nr500.ckpt` | `near=0.2, fl=0` (1 pasada) | 21,60 / 21,82 | 0,8305 | 0,1961 | 0,9763 / 1,79 % |
| `trisplatpp_stage1_v4_ddp8_nr500.ckpt` (sin reentrenar) | `near=0.05, fl=4.0` (1 pasada) | 22,89 / 22,70 | 0,839 | 0,186 | 0,991 / 0,59 % |
| `trisplatpp_stage1_v6_near005_floor4_s250.ckpt` | `near=0.05, fl=4.0` (1 pasada) | 22,77 / 22,56 | 0,844 | 0,177 | 0,984 / 0,75 % |
| `trisplatpp_stage1_v6_near005_floor4_s250.ckpt` + 2 pasadas | `near=0.05, fl=4.0` + 2 pasadas | 23,83 / 23,75 | 0,853 | 0,165 | 0,999 / 0,07 % |

Validacion completa de 43 escenas held-out (172 vistas de interpolacion + 86 de extrapolacion, 224x448):

| Modelo / ajustes | PSNR interp (negro / blanco) | SSIM (blanco) | LPIPS (blanco) | Alpha | <0,99 | Huecos (<0,50) | PSNR extrap / huecos |
|---|---|---|---|---|---|---|---|
| TriSplat oficial (`near=0.2`) | 21,89 / 21,75 | 0,7075 | 0,2392 | 0,9939 | 6,26 % | 0,31 % | no disponible |
| TriSplat oficial (`near=0.05`) | 22,17 / 22,00 | 0,7116 | 0,2334 | 0,9964 | 5,86 % | 0,15 % | no disponible |
| `nr500` (`near=0.2, fl=0`, 1 pasada) | 19,14 / 19,39 | 0,6829 | 0,2676 | 0,9604 | 10,17 % | 3,22 % | no disponible |
| `nr500` (`near=0.05, fl=4.0`, 1 pasada) | 20,07 / 20,24 | 0,6980 | 0,2503 | 0,9812 | 6,17 % | 1,45 % | 13,54 / 15,55 % |
| `v6_s250` + 2 pasadas (por defecto `m=2, fl=6, p=0.01`) | 21,13 / 21,15 | 0,7189 | 0,2300 | 0,9953 | 0,77 % | 0,45 % | 15,30 / 8,46 % |
| `v6_s250` + 2 pasadas (fuerte `m=2.5, fl=8, p=0.0`) | 21,30 / 21,27 | 0,7183 | 0,2306 | 0,9975 | 0,47 % | 0,24 % | no disponible |

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita. El checkpoint ocupa 186,11 MiB en FP32, pero la inferencia requiere cargar ademas el backbone completo `DA3-GIANT-1.1`, cuyo consumo no se detalla.
- GPU recomendadas: no disponible. El entrenamiento documentado se realizo con 8xA800 en DDP; la evaluacion usa `CUDA_VISIBLE_DEVICES=0`.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: scripts Python propios (`scripts/eval_stage1_vs_trisplat.py`) con el modulo CUDA `submodules/diff-triangle-rasterization` recompilado. No se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a este tipo de modelo).
- Latencia: +4,8 ms/vista atribuibles al fallback a dos pasadas. Throughput no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento (PSNR interp, 43 escenas) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| TriSplat oficial (`near=0.2`) | no disponible | no disponible | 21,89 / 21,75 | no disponible | referencia publica |
| TriSplat oficial (`near=0.05`) | no disponible | no disponible | 22,17 / 22,00 | no disponible | referencia publica |
| TriSplat++ `v6_s250` + 2 pasadas | 266 tensores (head-only) | no disponible | 21,13 / 21,15 (defecto); 21,30 / 21,27 (fuerte) | no disponible | Hugging Face `hhx112340/trisplatplus` |

En el benchmark de 4 escenas, `v6_s250` + 2 pasadas alcanza 23,83 / 23,75 PSNR y 0,07 % de huecos, frente a 23,71 / 23,53 y 0,11 % de TriSplat oficial. En el conjunto completo de 43 escenas, TriSplat oficial mantiene PSNR ligeramente superior en interpolacion, mientras que TriSplat++ reduce los huecos y mejora la extrapolacion (15,30 PSNR frente a 13,54 de `nr500`).

## Limitaciones y advertencias

- Los checkpoints son head-only y no funcionan sin el backbone completo `DA3-GIANT-1.1`.
- Requiere recompilar `submodules/diff-triangle-rasterization` desde la rama `train/stage1-v4-minimal`; sin ello, las guardas CUDA no estan activas.
- Licencia no declarada en el repositorio: no hay garantia de uso comercial.
- Modelo de investigacion con 0 descargas y 0 likes; no hay validacion de la comunidad.
- El entrenamiento se realizo en 250 pasos sobre 540 escenas DL3DV; el riesgo de sobreajuste o de generalizacion limitada a otros dominios no esta evaluado.
- En el conjunto completo de 43 escenas, el PSNR de interpolacion de TriSplat++ es inferior al de TriSplat oficial (21,13-21,30 frente a 21,89-22,17); la mejora se concentra en cobertura y extrapolacion.
- No hay datos de sesgos, alucinacion ni soporte multilingue porque no es un modelo de lenguaje.

## Enlaces

- Hugging Face: https://huggingface.co/hhx112340/trisplatplus
- Repositorio GitHub (rama de entrenamiento y evaluacion): https://github.com/hhx-jpg/trisplatplus/tree/train/stage1-v4-minimal
- Comparativa visual `lobby_vs_trisplat.png`: assets/renders/v6_s250_vs_trisplat/lobby_vs_trisplat.png
- Comparativa visual `classroom_vs_trisplat.png`: assets/renders/v6_s250_vs_trisplat/classroom_vs_trisplat.png
- Comparativa visual `scene_11k_000132_1_vs_trisplat.png`: assets/renders/v6_s250_vs_trisplat/scene_11k_000132_1_vs_trisplat.png
- Comparativa visual `scene_10k_000000_0_vs_trisplat.png`: assets/renders/v6_s250_vs_trisplat/scene_10k_000000_0_vs_trisplat.png
- Distribucion de escala y opacidad: assets/plots/scale_opacity_v6_near005_floor4_s250.png
