# luisagreda-aidev/pwtp-dit-s2-cifar10-0bp

## Resumen

PWTP-DiT-S/2 es un diffusion transformer condicional por clase entrenado sobre CIFAR-10 por Luis Eduardo Agreda Gonzalez (investigador independiente, Caracas), dentro del framework PWTP (Polar-Woodbury Target Propagation, v0.9.0). Su rasgo distintivo es que se entrena sin retropropagacion: todos los parametros tienen `requires_grad=False`, nunca se invoca `loss.backward()` y la separacion de credito se aplica a cada proyeccion lineal.

El modelo tiene 32,4 M de parametros (L=12, D=384, H=6, D_ff=1024, patch=2, 256 tokens) y genera imagenes de 32x32 px de las 10 clases de CIFAR-10 mediante Rectified Flow con muestreo Heun de segundo orden y classifier-free guidance. Se entrenó en 720 s sobre 2x NVIDIA Tesla T4 (2.437 pasos, 6,24 epocas), lo que lo convierte en una comparacion cientifica de igual presupuesto temporal frente a backprop.

Es relevante como prueba de concepto reproducible y verificada formalmente en Lean 4.36.0 (20 demostraciones) de que un esquema de target propagation sin transporte de peso `W^T` puede competir y superar a AdamW con backprop en FID e Inception Score bajo el mismo tiempo de reloj, con inferencia en CPU o GPU sin dependencias de autograd.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Diffusion transformer (DiT-S/2): L=12, D=384, H=6, D_ff=1024, patch=2, N=256 tokens; RoPE axial 2D, AdaLN-Zero con RMSNorm sin parametros, FFN SwiGLU |
| Parametros totales | 32.434.188 (32,4 M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en terminos de tokens de texto; secuencia de imagen de 256 tokens a 32x32 px (N=1.024 a 128x128 px en pruebas de VRAM) |
| Tipos de cuantizacion | No disponible; checkpoint en punto flotante `pwtp_dit_s2_cifar10_0bp.pt` (259,5 MB); el autor menciona pasos en FP16 en el entrenamiento |
| Idiomas soportados | No disponible (modelo de generacion de imagenes; sin capacidades de texto) |
| Licencia | MIT |
| Formato de pesos | Checkpoint PyTorch `.pt` (259,5 MB, SHA-256 `37DAD7D8CCF171B5B32DBA35D092818A77CE5A7303A73AE926B6596B13237123`); no hay GGUF ni safetensors |

## Arquitectura y entrenamiento

`PWTP-DiT-S/2` es un transformer de difusion con codificacion posicional RoPE axial 2D (con adjunto ortogonal exacto `R(-theta_y, -theta_x)` implementado en Triton), normalizacion AdaLN-Zero con RMSNorm sin parametros fusionada en SRAM y bloque FFN SwiGLU. El objetivo de entrenamiento es Rectified Flow condicional por clase con muestreo logit-normal de `t` al estilo SD3, `p_drop=0.10` para CFG y EMA de 0,995.

El algoritmo de entrenamiento es 0-BP PWTP v0.9.0: combinacion de Adaptive-lambda Group-GN, Woodbury 3D, minimax `pe_4ns` y AdamW fusionado en Triton. La restriccion clave es que el coseno maximo entre peso y credito es 0,9407 (<= 0,975) en todos los bloques y cabezas AdaLN/salida, sin transporte de peso `W^T`, y cero pasos FP16 omitidos. El entrenamiento se realizo sobre `uoft-cs/cifar10` en 2x Tesla T4 (15,64 GB) durante 720 s con `B_global=128`.

## Capacidades

- Generacion de imagenes condicional por clase (10 clases de CIFAR-10: avion a camion) a 32x32 px.
- Muestreo ODE con Heun de segundo orden, 30 pasos y CFG 1,5 en la configuracion evaluada.
- Inferencia en CPU o GPU sin autograd; el autor expone una comprobacion `verify_zero_autograd` del modelo cargado.
- Separacion de credito sin retropropagacion en todas las proyecciones lineales, verificada formalmente en Lean 4.
- Soporte de resoluciones mayores en pruebas de VRAM (128x128, N=1.024 tokens) mediante Flash-Credit bidireccional en Triton.
- No soporta texto, tool calling, agentes, vision de entrada, audio ni capacidades multilingues.

## Casos de uso

- Comparacion cientifica de algoritmos de entrenamiento: sirve como brazo de referencia sin backprop en experimentos de igual presupuesto de tiempo; el repo incluye el script de showdown con iniciializacion identica (seed=42) frente a Muon-5NS y AdamW.
- Investigacion en target propagation y credit assignment: la verificacion formal en Lean y la invariante `max cos(W,G) <= 0.975` permiten auditar experimentalmente esquemas sin transporte de peso `W^T`.
- Docencia de diffusion models: con 32,4 M de parametros y entrenamiento de 12 minutos en 2 T4, el coste de replicar el pipeline completo en un aula o laboratorio modesto es bajo.
- Pruebas de despliegue sin autograd: el flag `zero_autograd_verified` y la ausencia de `loss.backward()` simplifican la integracion en entornos donde el grafo de autograd es un estorbo (inferencia en CPU, contenedores sin CUDA).
- Generacion de datos sinteticos etiquetados a baja resolucion: el condicionamiento por clase permite producir lotes balanceados (500 por clase en la evaluacion) para aumentar datasets de prototipado.
- Benchmarking de Flash-Credit en secuencias largas: a 128x128 (1.024 tokens) el modelo reduce la VRAM pico un 14,1%-22,7% frente a backprop con SDPA, util para estudiar el compromiso memoria-latencia en GPU Turing.

## Benchmarks y rendimiento

Showdown de igual tiempo de reloj (720 s, 2x NVIDIA T4, inicializacion identica, Heun-30 + CFG 1,5, 5.000 muestras balanceadas):

| Metodo | Pasos (720 s) | Throughput 2x T4 | VRAM pico GPU0 | FID-5K (↓) | Inception Score (↑) | Max cos(W,G) |
|---|---:|---:|---:|---:|---:|---:|
| 0-BP PWTP-DiT v0.9.0 (sin `loss.backward()`) | 2.437 | 448,7 img/s (1,99x) | 4.613 MB | 43,76 | 3,944 | 0,9407 |
| Backprop Muon-5NS (batched + SDPA) | 1.628 | 292,4 img/s (1,81x) | 4.901 MB | 33,86 | 3,910 | 1,000 (`W^T`) |
| Backprop AdamW (fused + SDPA) | 1.706 | 305,6 img/s (1,76x) | 4.990 MB | 56,73 | 3,587 | 1,000 (`W^T`) |

Referencia de calibracion de Inception-v3 sobre CIFAR-10 real: FID-5K = 10,09, IS = 9,80.

Otros datos publicados por el autor:

- Frente a AdamW: -12,96 de FID-5K, +0,357 de IS, 1,47x mas throughput y -377 MB de VRAM.
- Frente a Muon-5NS: 1,53x mas rapido, -288 MB de VRAM y mejor IS (3,944 vs 3,910), pero peor FID (43,76 vs 33,86) por el uso de gradientes exactos `W^T` en las capas de condicionamiento AdaLN-Zero de 10,6 M.
- A 128x128 (N=1.024 tokens, 1 T4): -14,1% a -22,7% de VRAM pico frente a AdamW + SDPA (12,04 GB vs 14,02 GB con B=48, 49.152 tokens por paso), con una penalizacion de latencia de ~5,6x en Turing `sm_75` por la recomputacion en dos pasadas de Triton.

## Requisitos de hardware

- Inferencia a 32x32 px: el checkpoint pesa 259,5 MB; pico de VRAM en entrenamiento documentado de 4,61 GB en T4, por lo que la inferencia cabe en cualquier GPU de consumo con 2-4 GB libres (RTX 3060, RTX 4090, etc.), y tambien en CPU segun el quickstart.
- Entrenamiento de referencia: 2x NVIDIA Tesla T4 (15,64 GB cada una, pico de 4,61 GB en GPU0), 720 s para 2.437 pasos con B_global=128.
- Escalado a 128x128: VRAM pico de 12,04 GB con B=48 (49.152 tokens/paso) en una T4; requiere GPU con >=16 GB o Ajuste de batch para consumer GPU.
- Despliegue: el modelo usa su propio framework `pwtp` (instalable via `pip install git+https://github.com/luisagreda-aidev/pwtp.git`) con CLI `pwtp sample-dit` y API Python `pwtp.PWTPDiT`. No hay soporte documentado en vLLM, llama.cpp, Ollama ni TGI.
- Throughput: 448,7 img/s a 32x32 en 2x T4 (configuracion de 30 pasos Heun con CFG 1,5); a 128x128 la penalizacion de latencia en Turing es de ~5,6x respecto a backprop con SDPA.

## Comparativa con modelos similares

| Modelo | Parametros | Resolucion / datos | Contexto (tokens imagen) | FID-5K a 720 s | IS | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|---|
| PWTP-DiT-S/2 (este) | 32,4 M | 32x32, CIFAR-10 | 256 (1.024 a 128x128) | 43,76 | 3,944 | MIT | Hugging Face + repo PWTP |
| Backprop Muon-5NS (mismo DiT, otro optimizador) | 32,4 M | 32x32, CIFAR-10 | 256 | 33,86 | 3,910 | MIT (entorno PWTP) | Como brazo de comparacion del showdown |
| Backprop AdamW (mismo DiT, otro optimizador) | 32,4 M | 32x32, CIFAR-10 | 256 | 56,73 | 3,587 | MIT (entorno PWTP) | Como brazo de comparacion del showdown |

No se han publicado comparaciones con modelos DiT de terceros en la informacion disponible; la unica comparativa del autor es frente a los dos brazos de backprop sobre la misma arquitectura.

## Limitaciones y advertencias

- Entrenado solo 12 minutos (6,24 epocas de CIFAR-10) como experimento de igual tiempo de reloj; el autor indica que 50-200 epocas reducirian aun mas el FID.
- Salida limitada a 32x32 px y a las 10 clases de CIFAR-10 en este checkpoint; no es un modelo de generacion de imagenes de proposito general.
- El FID-5K (43,76) sigue lejos de la referencia real (10,09) y es peor que el brazo de Muon-5NS (33,86).
- La reduccion de VRAM en secuencias largas (128x128) viene acompanada de una penalizacion de latencia de ~5,6x en GPU Turing `sm_75`.
- El framework es propio (`pwtp` v0.9.0) y no cuenta con ecosistema de cuantizacion o servidores de inferencia estandar; el despliegue en produccion depende del soporte del repo.
- Investigador independiente, 0 descargas y 0 likes en Hugging Face en el momento de la consulta; la validacion externa del metodo es limitada.
- Licencia MIT sin restricciones de uso comercial, pero sin garantias ni soporte.
- No hay datos de sesgos, idiomas ni comportamiento fuera de la distribucion de CIFAR-10.

## Enlaces

- Hugging Face: https://huggingface.co/luisagreda-aidev/pwtp-dit-s2-cifar10-0bp
- Repositorio del framework PWTP: https://github.com/luisagreda-aidev/pwtp
- Preprint (DOI de concepto): https://doi.org/10.5281/zenodo.25641480
- ORCID del autor: https://orcid.org/0009-0005-0761-9337
- Dataset: https://huggingface.co/datasets/uoft-cs/cifar10
