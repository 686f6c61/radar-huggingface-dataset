# AndrewR123/ResidualRescaledBF16

## Resumen

`ResidualRescaledBF16` (también referido como `CSP-BF16-IR`) es un trabajo de investigación sobre análisis numérico y precisión mixta aplicado a la generación de imágenes por difusión y flow-matching. Lo desarrolla Andrew Rober Fouad Samy (BytesGlue) y se publica en Hugging Face bajo el identificador `AndrewR123/ResidualRescaledBF16` con licencia MIT. No es un modelo generativo entrenado de propósito general, sino un método y una implementación de referencia (solvers, kernels PTX y modelos DiT/UNet de prueba) que busca romper el "techo de mantisa de 7 bits" del `BF16` en solvers continuos de ODE, difusión y flow-matching.

El problema que aborda es concreto: los Tensor Cores `BF16` tienen una mantisa de 7 bits (espaciado máquina `2^-7 ≈ 7.81e-3`), lo que provoca que solvers como DDIM, DPM-Solver-2 o ParaDiGMS se estanquen en un error relativo `L2` de aproximadamente `2.1e-3` (38–46 dB PSNR). El autor propone dos técnicas: (1) reescalado residual antipodal con checkpoints espectrales de Volterra en `FP32` que, empaquetados en una única llamada `[2M, d]` a Tensor Cores `BF16`, logran precisión cercana a `FP32` (`9.37e-08`) sin cirugía intralayer ni particionado de matrices de Ozaki; y (2) desingularización en tiempo raíz `z = sqrt(tau)` para paneles de alto ruido, donde dividir predicciones `BF16` por `alpha_T ≈ 6.57e-3` amplifica el ruido de cuantización `152.2x`.

La relevancia actual es metodológica: demuestra que es posible obtener precisión de `FP32` en solvers de flow-matching usando aritmética `BF16`, con aceleraciones reportadas de hasta `44.2x` frente a RK4 en `FP32` con `CUDAGraph` sobre NVIDIA GB10, y con resultados de PSNR que superan el techo de `BF16` en `google/ddpm-cifar10-32` y `google/ddpm-celebahq-256`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No es un transformer ni un modelo generativo único: es un método numérico (solvers de ODE/difusión/flow-matching) con implementaciones de referencia de DiT SwiGLU (`46.9M` params), DiT 2D Glyph (`34.7M` params) y evaluación sobre UNets de difusión preentrenados (`35.75M` y `113.67M`) |
| Parametros totales | No disponible como modelo único; los modelos de prueba reportados son `46.9M` (DiT SwiGLU), `34.7M` (DiT 2D Glyph), `35.75M` (`google/ddpm-cifar10-32`) y `113.67M` (`google/ddpm-celebahq-256`) |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | No disponible (no aplica; es generación de imagen incondicional) |
| Tipos de cuantizacion | No disponible; el método opera en `BF16` mixto con checkpoints `FP32`, no es un esquema de cuantización de pesos |
| Idiomas soportados | No disponible (no aplica; pipeline de generación de imagen incondicional) |
| Licencia | MIT |
| Formato de pesos | No disponible (repositorio de código PyTorch con kernels PTX; no se listan checkpoints de pesos publicados) |

## Arquitectura y entrenamiento

El repositorio implementa un solver numérico para flujos generativos en tiempo continuo, no un modelo entrenado desde cero. La pieza central es el reescalado residual antipodal: en cada checkpoint se evalúa un defecto espectral de Volterra `R_k` en `FP32` mediante cuadratura de Clenshaw–Curtis, y se construyen pares simétricos `X_k ± s_c R_k` con `s_c = sigma_c ||X_k|| / ||R_k||` y `sigma_c = 2^-3 = 0.125`, empaquetados en una sola llamada `[2M, d]` a Tensor Cores `BF16`. La simetría antipodal cancela el término cuadrático de Hessian `D^2 V_theta(X_k)[R_k, R_k]` sin FLOPs adicionales, lo que según el autor reduce el error de JVP de un barrido de `14.12%` a `4.46%` (`3.68x`) y lleva capas SwiGLU DiT `BF16` de 7 bits a precisión `9.37e-08` en `IEEE-FP32`.

La segunda innovación es la desingularización en tiempo raíz `z = sqrt(tau)` con horizonte de Nyquist `sin(999 tau)` (Teorema 3 y Proposición 3), que elimina la amplificación `1/alpha_T = 152.2x` del ruido de cuantización `BF16` en paneles de alto ruido (`SNR <= 1`). El código incluye kernels PTX 8.0 JIT (`ptx_kernels.py`), operadores de Clenshaw–Curtis y `exp(-lambda)` con Anderson CGS2-QR (`volterra_chebyshev.py`), y helpers de `CUDAGraph` (`csp_bf16_solver.py`). No se detalla en la información disponible el dataset de entrenamiento ni si hubo RLHF/DPO, porque el trabajo no entrena un modelo base: evalúa solvers sobre modelos de difusión preentrenados (`google/ddpm-cifar10-32`, `google/ddpm-celebahq-256`) y sobre DiTs sintéticos de prueba.

## Capacidades

- Generación de imagen incondicional mediante solvers continuos de difusión y flow-matching (pipeline declarado: `unconditional-image-generation`).
- Refinamiento numérico de alta precisión sobre predicciones `BF16`: el método `CSP-BF16-IR` reporta precisión cercana a `FP32` (`9.37e-08`) en capas SwiGLU DiT `BF16`.
- Desingularización de paneles de alto ruido (`SNR <= 1`) mediante cambio de variable `z = sqrt(tau)`.
- Integración con `CUDAGraph` y kernels PTX 8.0 para ejecución en GPU NVIDIA (verificado en GB10 y RTX 5060 según la model card).
- Evaluación zero-shot sobre UNets de difusión preentrenados de distinta dimensionalidad (`64x` de escala de píxeles entre CIFAR-10-32 y CelebA-HQ-256) con `sigma_c = 0.125` fijo.
- No se reportan capacidades de texto, código, matemáticas, visión, tool calling, agentes, multilingüismo ni modos de razonamiento, porque el pipeline es de generación de imagen incondicional.

## Casos de uso

- Aceleración de inferencia en difusión con precisión `FP32` efectiva: usar `CSP-BF16-IR` como solver sobre un UNet o DiT preentrenado para obtener PSNR equivalente a `FP32` con aritmética `BF16` en Tensor Cores, reduciendo el coste frente a RK4 en `FP32` (el autor reporta `44.2x` de aceleración en un DiT SwiGLU de `46.9M` parámetros).
- Investigación en análisis numérico de solvers de ODE: el repositorio sirve como banco de pruebas reproducible para medir el error de JVP, curvas V de perturbación y leyes de escalado de precisión en `BF16`.
- Generación de imágenes incondicionales de bajo coste en hardware consumer: la model card indica verificación en RTX 5060, lo que sugiere uso en GPUs de gama consumer para experimentos de generación con solvers de alta precisión.
- Reproducción de experimentos de flow-matching continuo: los scripts de `csp_bf16_solver.py` permiten ejecutar los escenarios Stage A–E (DiT JVP V-Curve, DiT SwiGLU `S=512`, Glyph OT-CFM, DDPM CIFAR-10-32 y CelebA-HQ-256).
- Evaluación comparativa de solvers: permite contrastar `ParaFlow-BF16`, `CSP-BF16-IR`, `ParaDiGMS` y `DDIM-250` bajo las mismas condiciones de hardware y métricas de PSNR/tiempo.
- Integración en pipelines de generación con `CUDAGraph`: los helpers de grafo CUDA permiten capturar el solver para despliegue de baja latencia en producción cuando se dispone de un modelo de difusión compatible.

## Benchmarks y rendimiento

Resultados reportados por el autor en la model card (hardware NVIDIA GB10 Grace Blackwell):

| Escenario y modelo | Baseline | `ParaFlow-BF16` | `CSP-BF16-IR` | Ganancia clave |
|---|---|---|---|---|
| Stage A: DiT `46.9M`, JVP V-Curve | `BF16` sin escalar: `162x` error; Fwd `14.12%` | — | `4.46%` error JVP (`sigma* = 0.125`) | `3.68x` vs. Forward SP |
| Stage B: DiT SwiGLU `46.9M` (`S=512`) | `CG-RK4 FP32`: `468.3 ms` (`2.85e-07`); `ParaDiGMS`: `2.10e-03` | `2.76 ms` (`170x` speedup) | `10.59 ms` a `9.37e-08` | `44.2x` más rápido y `3.0x` más limpio que RK4 `FP32` |
| Stage C: Glyph OT-CFM 2D `34.7M` | `CG ParaDiGMS-128`: `9.03 ms` a `54.01 dB` | `2.70 ms` a `50.73 dB` | `6.40 ms` a `70.25 dB` | Más rápido y `+16.24 dB` vs. `ParaDiGMS` |
| Stage D: `google/ddpm-cifar10-32` (`35.8M`) | Techo `BF16`: `46.02 dB`; `IEEE DDIM-250`: `3020 ms` | `146.4 ms` a `46.97 dB` | `729.6 ms` a `69.69 dB` | `+23.7 dB` sobre el techo `BF16` (`86.08 dB` vs. colocación exacta) |
| Stage E: `google/ddpm-celebahq-256` (`113.7M`, `256x256`) | `ParaDiGMS`: `26.46 dB`; `DPM2-100 BF16`: `25.65 dB` | `8569 ms` a `25.60 dB` | `40323 ms` a `50.10 dB` | Escalado `64x` en píxeles con `sigma_c = 0.125` sin cambios |

No se han publicado resultados de benchmarks estándar de NLP (MMLU, HumanEval, GSM8K) en la información disponible, porque el trabajo no evalúa un modelo de lenguaje.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; los modelos de prueba van de `34.7M` a `113.67M` parámetros, lo que en `BF16` supone del orden de decenas a centenares de MB de pesos, pero el consumo real depende del tamaño de lote y de las activaciones del solver.
- GPUs recomendadas: NVIDIA GB10 (Grace Blackwell Superchip) como plataforma principal de benchmarks y NVIDIA RTX 5060 como plataforma verificada según la model card.
- Cabe en GPU consumer: sí, la model card indica verificación en RTX 5060.
- Opciones de despliegue: PyTorch con kernels PTX 8.0 JIT y `CUDAGraph`; no se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este pipeline de generación de imagen.
- Latencia y throughput: reportados en la tabla de benchmarks (por ejemplo, `2.76 ms` para `ParaFlow-BF16` y `10.59 ms` para `CSP-BF16-IR` en Stage B sobre GB10; `729.6 ms` en CIFAR-10-32 y `40323 ms` en CelebA-HQ-256 para `CSP-BF16-IR`).

## Comparativa con modelos similares

| Método / solver | Tipo | Precisión efectiva reportada | Licencia | Disponibilidad |
|---|---|---|---|---|
| `ResidualRescaledBF16` (`CSP-BF16-IR`) | Solver de flow-matching/difusión con reescalado residual antipodal | `9.37e-08` en DiT SwiGLU `BF16`; `69.69 dB` en CIFAR-10-32 | MIT | Repositorio GitHub y ficha de Hugging Face |
| `ParaDiGMS` | Iteración de Picard en ventana deslizante | Error `L2` relativo `~2.10e-03` (techo `BF16`) | No disponible en la información | Método publicado; referencia en el paper |
| `DDIM` / `DPM-Solver-2` en `BF16` | Solvers secuenciales de difusión | Techo `BF16` `~46 dB` PSNR | No disponible en la información | Implementaciones estándar en bibliotecas de difusión |
| RK4 en `FP32` con `CUDAGraph` | Integrador clásico de alta precisión | `2.85e-07` en Stage B | No disponible en la información | Implementación de referencia del propio paper |

La comparativa se limita a solvers numéricos, no a modelos generativos alternativos, porque el objeto del trabajo es el método de integración y no un modelo base concreto.

## Limitaciones y advertencias

- El repositorio no publica checkpoints de pesos entrenados: es un método y una implementación de solvers, no un modelo listo para usar en producción sin un modelo de difusión subyacente.
- Los benchmarks reportados son del propio autor y se han obtenido en hardware específico (NVIDIA GB10 y RTX 5060); no hay verificación independiente en la información disponible.
- El pipeline es de generación de imagen incondicional: no soporta texto, código, tool calling ni agentes.
- El método depende de kernels PTX 8.0 y `CUDAGraph`, lo que limita su portabilidad a GPUs NVIDIA compatibles; existe un fallback de CPU para CI según la estructura del repositorio, pero no se detalla su rendimiento.
- La licencia MIT permite uso comercial, pero el autor no ofrece garantías sobre el comportamiento en dominios distintos a los evaluados (CIFAR-10-32, CelebA-HQ-256, Glyph OT-CFM).
- No se dispone de información sobre sesgos, riesgo de alucinación o limitaciones idiomáticas porque el modelo no procesa lenguaje.
- La fecha de creación de la ficha en Hugging Face es `2026-11-25` y las descargas y likes son 0, lo que indica que el trabajo no cuenta con validación de la comunidad en el momento de la consulta.

## Enlaces

- Hugging Face: https://huggingface.co/AndrewR123/ResidualRescaledBF16
- Repositorio GitHub: https://github.com/AndrewRober/ResidualRescaledBF16
- Portal de investigación: https://andrewrober.github.io/papers/residual-rescaled-bf16/
- Paper PDF (camera-ready): https://andrewrober.github.io/papers/residual-rescaled-bf16.pdf
- Paper PDF (revisión anónima): https://github.com/AndrewRober/ResidualRescaledBF16/releases/download/v1.0.0/main_anonymous_review.pdf
- Perfil del autor en GitHub: https://github.com/AndrewRober
- Publicación en LinkedIn: https://www.linkedin.com/feed/update/urn:li:activity:7531256352837402625/
