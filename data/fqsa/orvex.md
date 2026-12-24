# FQsa/orvex

## Resumen

Orvex v0.1.2 es un compilador de tensores en C++20/C11, un runtime de ejecucion multi-backend sobre GPU y un motor de entrenamiento de Transformers causales, desarrollado por el usuario FQsa. No es un modelo de lenguaje preentrenado, sino una infraestructura de software que sirve como alternativa ligera y agnostica de fabricante a PyTorch, Triton y stacks propietarios de CUDA. El repositorio de Hugging Face no contiene pesos del modelo (tamano del repo: 0.0 GB).

El proyecto destaca por su compilador de kernels que genera y ejecuta codigo fusionado sobre Apple Metal 4, NVIDIA CUDA (Driver API + NVRTC JIT), AMD ROCm HIP y ARM64 NEON/AMX, junto con un asignador de memoria unificado sin copias y un optimizador propio denominado Orvex-SCNO. La relevancia actual radica en que permite entrenar modelos de hasta 4.000 millones de parametros en cuantizacion INT4 en unos 2,2 GB de memoria unificada, lo que habilita QLoRA y RL sobre portatiles de 16 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Compilador de tensores C++20/C11 con IR de e-graphs y runtime multi-backend GPU |
| Parametros totales | No disponible (no es un modelo de pesos; el repo contiene 0.0 GB) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | INT4 group-64 (4,25 bits/peso), FP16 nativo, FP32, BF16/F16 en carga de safetensors |
| Idiomas soportados | Ingles (segun la model card) |
| Licencia | Apache-2.0 |
| Formato de pesos | Safetensors (F32/F16/BF16) y GGUF v2/v3 para inspeccion; formato propio `.orvex` |

## Arquitectura y entrenamiento

Orvex se organiza en varios componentes tecnicos. El IR algebraico de e-graphs (`include/orvex/graph.hpp`, `src/graph.cpp`) implementa un reescritor DAG con hash-consing y fusion vertical de operaciones elementwise en microsegundos, sin sobrecarga de Python. El compilador universal de kernels (`src/backend_metal.mm`, `src/backend_gpu_ext.cpp`) emite y ejecuta kernels fusionados sobre Apple Metal 4, CUDA (Driver API + NVRTC JIT), ROCm HIP (HIP Runtime + HIPRTC JIT) y ARM64 NEON/AMX. El arena de memoria unificada sin copias (`include/orvex/arena.hpp`, `src/arena.cpp`) es un asignador de slabs alineados a paginas de 16 KB con restauracion de checkpoints en O(1) y cero asignaciones de heap dentro de los bucles de entrenamiento.

El motor de entrenamiento incluye RoPE, FlashAttention causal con softmax online (forward y backward dQ/dK/dV), entropia cruzada fusionada numericamente estable y un algoritmo GRPO real (`grpo_loss`) con normalizacion de ventajas relativas al grupo, objetivo surrogate con recorte PPO/GRPO y penalizacion KL no sesgada de Schulman frente a una politica de referencia congelada. El optimizador Orvex-SCNO combina doble momentum a dos escalas temporales, ortogonalizacion de Newton-Schulz quintica en 5 pasos sobre matrices 2D, gating direccional cauteloso y planificacion Cosine LR. Ademas, incorpora un cargador nativo de Hugging Face (`include/orvex/hf_loader.hpp`, `src/hf_loader.cpp`) que lee `config.json`, tokenizadores BPE en `tokenizer.json` y safetensors simples o particionados, un Ring-AllReduce TCP distribuido sin dependencias de MPI/NCCL y operadores diferenciables multimodales (conv2d, conv1d, layer_norm, group_norm, gelu, relu, avg_pool2d).

## Capacidades

- Compilacion de kernels fusionados multi-backend: Metal 4, CUDA, ROCm HIP y ARM64 NEON/AMX.
- Entrenamiento de Transformers causales con RoPE y FlashAttention (forward y backward).
- Aprendizaje por refuerzo con GRPO (rollouts por grupo, ventaja normalizada, recorte PPO/GRPO, penalizacion KL).
- Optimizacion con Orvex-SCNO y planificacion Cosine LR.
- Cuantizacion INT4 group-64 con dequantizacion en registro para QLoRA y RL.
- Carga nativa de modelos Hugging Face (config, tokenizer BPE, safetensors, inspeccion GGUF).
- Entrenamiento distribuido con Ring-AllReduce TCP (all_reduce_avg, broadcast, barrier, sync_gradients).
- Operadores diferenciables multimodales (vision, audio, difusion).
- SDK de autograd en Python (`import orvex`) y mecanismo de autoactualizacion (`orvex-update`).

## Casos de uso

- Ajuste fino de modelos de 503M en portatiles con memoria unificada: el benchmark verificado muestra 930 ms/paso para LoRA FP32 a 1024 tokens con 1,99 GB de RAM, frente a 4,29 GB de PyTorch MPS, lo que permite iterar en equipos Apple M4 de 16 GB.
- QLoRA sobre modelos de 4.000 millones de parametros: la cuantizacion INT4 group-64 reduce el consumo a 2,22 GB, frente al OOM (>14 GB) de PyTorch en FP16/FP32 en un portatil de 16 GB.
- Entrenamiento por refuerzo de modelos de lenguaje pequenos: el modo `--mode rl` con GRPO (group-size 4, KL 0,04) eleva la recompensa de 0,25 a 0,68 en 40 pasos, util para alinear modelos en entornos con recursos limitados.
- Preentrenamiento continuado: el modo `--mode finetune` con RoPE, Cosine LR y particion train/val ejecuta 1000 pasos con perdida de 0,10 frente a 0,53 de AdamW en el benchmark del autor.
- Despliegue de inferencia en produccion sobre GPUs heterogeneas: al emitir kernels CUDA, ROCm y Metal desde un unico codigo fuente, permite servir el mismo modelo en flotas con NVIDIA, AMD y Apple sin reescribir el stack.
- Entrenamiento distribuido multi-nodo sin MPI/NCCL: el Ring-AllReduce TCP integrado simplifica el despliegue en clusters donde no se pueden instalar dependencias propietarias.
- Prototipado de modelos multimodales: los operadores diferenciables conv2d, conv1d y group_norm permiten entrenar componentes de vision, audio y difusion dentro del mismo motor.

## Benchmarks y rendimiento

Resultados verificados por el autor en Apple M4 con 16 GB de memoria unificada:

| Carga de trabajo | Orvex | Baseline | Mejora |
|---|---|---|---|
| Preentrenamiento continuado 503M (512 tok) | 623 ms/paso (3,31 GB) | PyTorch MPS: 629 ms (5,86 GB) | -44% RAM |
| RL / GRPO 503M (512 tok) | 645 ms/paso (1,98 GB) | PyTorch MPS: 670 ms (4,28 GB) | -54% RAM |
| 24 capas Fused-GateUp FP16 nativo (1024 tok) | 472 ms/paso (2.170 tok/s, 0,63 GB) | PyTorch MPS FP32: 953 ms (4,29 GB) | 2,02x mas rapido, -85% RAM |
| LoRA fine-tuning 503M FP32 (1024 tok) | 930 ms/paso (1,99 GB) | PyTorch MPS: 953 ms (4,29 GB) | -54% RAM |
| QLoRA INT4 4,01B (portatil 16 GB) | 2,22 GB RAM | PyTorch FP16/32: OOM (>14 GB) | -82% RAM |
| Megakernel fusionado de 8 operaciones (16,8M elem) | 3,15 ms | PyTorch: 15,55 ms MPS / 28,9 ms CPU | 4,9x-9,2x mas rapido |
| Perdida causal LM en 1000 pasos (SCNO vs AdamW) | 0,10 (Cosine LR, 118 MB RAM) | AdamW: 0,53 (Cosine LR) | 5,2x menor perdida |
| GRPO RL en 40 pasos (Group=4, KL=0,04) | Recompensa 0,25 -> 0,68 | Ref congelada: 0,25 | +168% recompensa |

No se han publicado resultados de benchmarks estandar de modelos de lenguaje (MMLU, HumanEval, GSM8K) en la informacion disponible, ya que Orvex no distribuye pesos de modelo.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: no disponible (no hay pesos publicados). En entrenamiento, segun los benchmarks del autor: 0,63 GB para un modelo de 24 capas FP16 a 1024 tokens, 1,98 GB para RL/GRPO de 503M, 2,22 GB para QLoRA INT4 de 4,01B.
- GPU recomendadas: Apple Silicon con Metal 4 (verificado en M4 con 16 GB de memoria unificada), NVIDIA con CUDA Driver API y NVRTC, AMD con ROCm HIP, y ARM64 con NEON/AMX.
- Compatibilidad con GPU de consumo: si, el proyecto esta disenado para ejecutar entrenamiento de modelos de hasta 4B en portatiles de 16 GB mediante cuantizacion INT4.
- Opciones de despliegue: compilacion nativa con CMake (`cmake -B build -DCMAKE_BUILD_TYPE=Release`), ejecutables `orvex-audit` y `orvex-train`, y SDK Python instalable con `pip install -e .`. No se menciona soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 2.170 tok/s en el benchmark de 24 capas Fused-GateUp FP16 nativo a 1024 tokens; 3,15 ms para un megakernel fusionado de 8 operaciones sobre 16,8 millones de elementos.

## Comparativa con modelos similares

| Herramienta | Enfoque | Backends | Licencia | Disponibilidad |
|---|---|---|---|---|
| Orvex v0.1.2 | Compilador C++ de tensores + runtime GPU + motor de entrenamiento | Metal 4, CUDA, ROCm HIP, ARM64 NEON/AMX | Apache-2.0 | Repo Hugging Face (0.0 GB, sin pesos) |
| PyTorch | Framework de aprendizaje profundo en Python/C++ | CUDA, ROCm, Metal (MPS), CPU | BSD-3-Clause | Publico, ampliamente adoptado |
| Triton | Lenguaje de kernels GPU basado en Python | CUDA, ROCm | MIT | Publico, integrado en PyTorch |
| llama.cpp | Motor de inferencia en C/C++ para LLMs | CUDA, Metal, ROCm, CPU | MIT | Publico, muy extendido |

Orvex se diferencia de PyTorch y Triton por su enfoque en C++ puro sin dependencias de Python en el bucle de entrenamiento y por su asignador de memoria sin copias. Frente a llama.cpp, que se centra en inferencia, Orvex cubre tambien entrenamiento (SFT, LoRA, QLoRA, GRPO).

## Limitaciones y advertencias

- El repositorio no contiene pesos de modelo (0.0 GB), por lo que no es utilizable como LLM directamente; es una infraestructura de software.
- Los benchmarks son autoinformados por el autor y solo cubren Apple M4; no hay verificacion independiente ni resultados en NVIDIA o AMD.
- El proyecto tiene 0 descargas y 2 likes en Hugging Face, lo que indica una adopcion muy limitada y ausencia de validacion comunitaria.
- La documentacion solo declara soporte de ingles; no se detallan capacidades multilingues.
- La licencia Apache-2.0 permite uso comercial, pero no se especifican garantias ni soporte.
- No se han publicado resultados de benchmarks estandar de LLM (MMLU, HumanEval, GSM8K) ni comparativas con modelos de lenguaje de referencia.
- El ecosistema de herramientas y la compatibilidad con formatos de despliegue estandar (vLLM, TGI, Ollama) no estan documentados.
- La fecha de creacion del repositorio (2026-12-19) y el escaso historial publico sugieren un proyecto muy reciente y en fase temprana (v0.1.2).

## Enlaces

- Hugging Face: https://huggingface.co/FQsa/orvex
