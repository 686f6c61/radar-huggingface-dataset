# BGUST/qwen2.5-0.5b-hybrid12-iq4xs-bssm

## Resumen

`qwen2.5-0.5b-hybrid12-iq4xs-bssm` es un checkpoint experimental derivado de `Qwen/Qwen2.5-0.5B-Instruct` (Apache-2.0) en el que se ha sustituido la arquitectura transformer original por una arquitectura híbrida 1:2 de Mamba-2 y atención de ventana deslizante con GQA (GQA-SWA). Lo publica el usuario BGUST dentro del proyecto `bgustssm`, un motor de inferencia escrito en Rust con backend C11 AVX-512 y CUDA `sm_89` que no depende de Python en tiempo de ejecución.

El objetivo del modelo es conseguir un estado recurrente de memoria constante O(1), de modo que el coste de memoria no crezca con la longitud de la secuencia, a cambio de una pérdida de calidad controlada respecto al modelo original. El checkpoint ocupa 290,9 MiB en disco con cuantización `IQ4_XS` (4,25 bpw) e `imatrix`, y se distribuye junto al tokenizador y al formato propio `.bssm` del motor.

Es relevante ahora porque demuestra una vía de destilación puramente en Rust (MOHAWK en 3 etapas) y de cuantización no lineal aplicada a modelos híbridos SSM/atención de tamaño reducido, orientada a inferencia local en hardware modesto. El modelo está publicado con 88 descargas y sin likes en el momento de redactar esta ficha, y no cuenta con resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Híbrida Mamba-2 + GQA con atención de ventana deslizante (SWA), ratio 1:2; 327 tensores |
| Parametros totales | No disponible de forma explícita; el modelo base Qwen2.5-0.5B-Instruct declara 0,49B (491 millones) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la información proporcionada |
| Tipos de cuantizacion | `IQ4_XS` (4,25 bpw) con `imatrix`; el formato `.bssm` v1 es propio del motor `bgustssm` |
| Idiomas soportados | Inglés (en) y español (es) según los tags; la model card indica `en` y `es` |
| Licencia | Apache-2.0 |
| Formato de pesos | `.bssm` (formato v1 propio de `bgustssm`); no se ofrece GGUF ni safetensors en el repo |

## Arquitectura y entrenamiento

El checkpoint parte de `Qwen/Qwen2.5-0.5B-Instruct` y aplica una destilación progresiva MOHAWK en 3 etapas implementada en Rust puro con Burn Wgpu, sin dependencias de Python en tiempo de ejecución, mediante la herramienta `bgusttrainer`. La arquitectura resultante es híbrida 1:2: por cada bloque de atención GQA de ventana deslizante hay dos bloques Mamba-2, con un estado recurrente de tamaño fijo (8,62 MiB en el modo residente CUDA y en CPU puro; 14,70 MiB en el reparto heterogéneo 16 GPU / 8 CPU). El estado recurrente permanece constante entre pasos (`state_memory_constant: true`), lo que elimina el crecimiento de memoria asociado al KV cache en atención completa.

La cuantización se realiza con `IQ4_XS` no lineal a 4,25 bpw alimentada por una `imatrix` nativa "zero-leakage". El motor `bgustssm` verifica integridad mediante suma CRC32 de los 327 tensores, cabecera y arena de estado. Los datos exactos de entrenamiento (número de tokens, composición del dataset, técnicas de alineación como RLHF o DPO) no están disponibles en la información proporcionada; los tags indican `distillation` y referencias al paper arXiv:2408.10189.

## Capacidades

- Generación de texto autoregresiva en inglés y español, con la base instructiva de Qwen2.5-0.5B-Instruct.
- Inferencia con memoria de estado recurrente constante O(1), independiente de la longitud de secuencia.
- Integración en el motor `bgustssm` con ejecución en CPU AVX-512F/VNNI/BF16, fallback escalar y aceleración CUDA `sm_89`.
- Reparto heterogéneo de capas entre GPU y CPU (`--gpu-layers`), con puente PCIe mínimo en modelos que no caben en VRAM.
- Verificación de integridad del checkpoint mediante CRC32 (`bgustssm inspect`).
- Medición de throughput y latencia por token con `bgustssm bench`.
- No se documentan capacidades de tool calling, function calling, agentes, visión ni audio en la información disponible.

## Casos de uso

- Inferencia local en portátiles sin GPU: el modelo ocupa 290,9 MiB y en CPU AVX-512 (Ryzen 5 8645HS) alcanza 64,52 tok/s con 15,50 ms por token, adecuado para asistentes de texto en equipos sin VRAM dedicada.
- Despliegue en GPU consumer de gama media con VRAM limitada: en una RTX 4050 Laptop (6 GiB, `sm_89`) los pesos residentes ocupan 290,3 MiB, dejando margen para aplicaciones concurrentes y alcanzando 145,89 tok/s.
- Generación de texto de longitud variable en entornos con presupuesto de memoria fijo: el estado recurrente constante de 8,62 MiB evita el crecimiento del KV cache en respuestas largas.
- Prototipado de pipelines de inferencia sin Python: el flujo `cargo install bgustssm` más `bgustssm generate` permite integrar el modelo en servicios Rust sin runtime de Python.
- Investigación en destilación y cuantización de modelos híbridos SSM/atención: el repo y los scripts permiten reproducir la cadena MOHAWK + `IQ4_XS` + `imatrix` y comparar PPL y acuerdo Top-1/Top-5 frente a baselines.
- Sistemas de reparto heterogéneo GPU/CPU: el modo `--gpu-layers 16` reduce el peso en VRAM a 143,4 MiB manteniendo 87,18 tok/s, útil para coexistir con otras cargas en la GPU.
- Evaluación práctica de arquitecturas híbridas en el playground del proyecto, sin infraestructura local, en Hugging Face Spaces.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la información disponible. La model card sí incluye métricas internas de calidad de destilación y de inferencia:

| Checkpoint / arquitectura | Cuantización | Tamano en disco | PPL (menor mejor) | Acuerdo Top-1 | Acuerdo Top-5 | Arena O(1) | Estado |
|---|---|---:|---:|---:|---:|---:|---|
| Mamba-2 puro (SmolLM2-135M v3) | `Q8_0` | 190,0 MB | 504,93 | 31,7 % | 58,5 % | 2,50 MiB | Baseline |
| Híbrido 1:8 GQA-SWA (SmolLM2-135M, sin ancla L0) | `Q8_0` | 193,2 MB | 358,57 (-29,0 %) | 35,2 % | 62,1 % | 4,75 MiB | 5/5 PASS |
| Híbrido 1:2 GQA-SWA (Qwen2.5-0.5B, referencia) | `Q8_0` (8,50 bpw) | 549,6 MiB | 13,45 (-96,2 %) | 74,1 % | 95,7 % | 8,62 MiB | 5/5 PASS |
| `qwen2.5-0.5b-hybrid12-iq4xs.bssm` (este repo) | `IQ4_XS` + `imatrix` (4,25 bpw) | 290,9 MiB | 16,72 | 74,1 % | 95,7 % | 8,62 MiB | 5/5 PASS |

| Modo de ejecución (128 tokens) | Tiempo | Latencia / token | Throughput | VRAM de pesos | Puente PCIe / token | Arena O(1) |
|---|---:|---:|---:|---:|---:|---:|
| CUDA `sm_89` residente | 0,877 s | 6,85 ms | 145,89 tok/s | 290,3 MiB | 0 B | 8,62 MiB |
| Reparto heterogéneo 16G / 8C | 1,468 s | 11,47 ms | 87,18 tok/s | 143,4 MiB | 3,5 KB | 14,70 MiB |
| CPU AVX-512 puro | 1,984 s | 15,50 ms | 64,52 tok/s | 0 MiB | 0 B | 8,62 MiB |

Hardware de referencia: AMD Ryzen 5 8645HS (6C/12T, AVX-512F/VNNI/BF16, 14 GiB DDR5) y NVIDIA GeForce RTX 4050 Laptop (`sm_89`, 6 GiB GDDR6, CUDA 13.5).

## Requisitos de hardware

- VRAM de pesos: 290,3 MiB en modo CUDA residente; 143,4 MiB en reparto 16 GPU / 8 CPU; 0 MiB en CPU puro.
- Arena de estado: 8,62 MiB fija en residente y CPU; 14,70 MiB en reparto heterogéneo. Permanece constante durante la generación.
- GPU recomendadas: cualquier NVIDIA `sm_89` (RTX 4050 Laptop verificada); no hay datos para A100, H100 ni RTX 4090 en la información disponible.
- GPU consumer: cabe con holgura en RTX 4050 Laptop (6 GiB) y en cualquier GPU con más de 300 MiB de VRAM libre.
- Despliegue: motor `bgustssm` (`cargo install bgustssm`, opcional `--features cuda`), disponible también en crates.io; CPU AVX-512F/VNNI/BF16 con fallback escalar; CUDA `sm_89`. No hay soporte documentado de vLLM, llama.cpp, Ollama ni TGI para el formato `.bssm`.
- Latencia y throughput medidos a 128 tokens en referencia: 145,89 tok/s (CUDA residente), 87,18 tok/s (reparto heterogéneo) y 64,52 tok/s (CPU AVX-512).
- El motor también se ha probado en un modelo mayor (Phi-3.5-mini 3.8B `Q4_0`, 2,38 GiB) con reparto heterogéneo, alcanzando 11,88 tok/s en `--gpu-layers 16` y 24,3× frente a paginación en 3 niveles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Formato |
|---|---|---|---|---|---|
| `qwen2.5-0.5b-hybrid12-iq4xs-bssm` | 0,49B (base) | No disponible | PPL 16,72; Top-1 74,1 %; Top-5 95,7 %; 145,89 tok/s en RTX 4050 | Apache-2.0 | `.bssm` |
| `Qwen/Qwen2.5-0.5B-Instruct` | 0,49B | No disponible | Referencia instructiva de Qwen2.5; PPL 13,45 en `Q8_0` (según la model card) | Apache-2.0 | safetensors, GGUF |
| SmolLM2-135M v3 (Mamba-2 puro) | 135M | No disponible | PPL 504,93; Top-1 31,7 %; Top-5 58,5 % | No disponible | `Q8_0` |
| Híbrido 1:8 GQA-SWA sobre SmolLM2-135M | 135M | No disponible | PPL 358,57; Top-1 35,2 %; Top-5 62,1 % | No disponible | `Q8_0` |

La comparativa de los tres primeros solo está disponible a nivel de PPL y acuerdo Top-1/Top-5 en la documentación del propio proyecto; no hay benchmarks de tarea (MMLU, HumanEval, GSM8K) para ninguno de ellos en la información proporcionada.

## Limitaciones y advertencias

- La destilación híbrida introduce degradación de calidad: el checkpoint pasa de PPL 13,45 (referencia `Q8_0`) a 16,72, un aumento del 24,3 %, aunque mantiene el acuerdo Top-1/Top-5 en 74,1 % y 95,7 %.
- Riesgo de alucinación: es un modelo de 0,49B destilado y cuantizado a 4,25 bpw; el autor no aporta evaluación factual ni de seguridad.
- El formato de pesos `.bssm` v1 solo lo consume el motor `bgustssm`; no es interoperable con ecosistemas estándar (llama.cpp, vLLM, Transformers).
- La cuantización `IQ4_XS` es no lineal y con `imatrix`; los resultados de PPL y throughput deben considerarse específicos de este checkpoint y motor.
- Lenguajes: etiquetados solo en inglés y español; no hay evaluación documentada de calidad en español ni de cobertura multilingüe.
- No se documentan capacidades de tool calling, agentes ni seguimiento de instrucciones complejas, por lo que no se recomienda su uso en pipelines de agentes en producción.
- Licencia Apache-2.0 permite uso comercial sin restricciones adicionales conocidas, pero hereda las limitaciones del modelo base Qwen2.5-0.5B-Instruct.
- El repositorio no presenta benchmarks de tarea estándar ni evaluaciones de seguridad; el autor no detalla composición del dataset de destilación.
- Versión muy reciente (creado el 2026-12-26) y con poca tracción (88 descargas, 0 likes); el formato y el motor pueden cambiar sin garantías de compatibilidad.

## Enlaces

- Hugging Face: https://huggingface.co/BGUST/qwen2.5-0.5b-hybrid12-iq4xs-bssm
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-0.5B-Instruct
- Playground y benchmarks en Hugging Face Spaces: https://huggingface.co/spaces/BGUST/bgustssm-playground
- Motor de inferencia en GitHub: https://github.com/B-GUST/bgustssm
- Paquete en crates.io: https://crates.io/crates/bgustssm
- Ecosistema en GitHub: https://github.com/B-GUST/bgustecosystem
- Documentación: https://bgustops.com/docs
- Paper referenciado por el tag arXiv:2408.10189: https://arxiv.org/abs/2408.10189
