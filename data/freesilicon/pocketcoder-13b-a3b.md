# freesilicon/PocketCoder-13B-A3B

## Resumen

PocketCoder-13B-A3B es un modelo de lenguaje derivado de thinkingmachines/Inkling-2-Mini, publicado por freesilicon bajo licencia Apache 2.0. Se trata de una versión podada y cuantizada de un modelo MoE (mixture of experts) orientada a ejecución local en dispositivos con recursos limitados, concretamente smartphones de 16 GB como el Google Pixel 10, portátiles Apple Silicon y GPUs de escritorio. El modelo está especializado en operación de sistemas Linux/Arch ARM, entornos Omarchy/Hyprland, tool calling y generación de código.

El autor ha reducido los expertos enrutados de 128 a 64 por capa, pasando de 26.39B a 13.84B parámetros totales, manteniendo aproximadamente 3.4B parámetros activos por token (top-8). La cuantización principal combina expertos en 4 bits, atención en Q8_0 y compuertas recurrentes del bucle en F32, logrando un archivo GGUF de 7.95 GB que cabe en el presupuesto de memoria de un teléfono de 16 GB. Se acompaña de un drafter especulativo DSpark opcional de 385 MiB.

El modelo es relevante porque demuestra un pipeline completo de poda de MoE, destilación de conocimiento, fine-tuning con rejection sampling verificado por ejecución (RFT), replay SFT y GRPO verificable estratificado, todo sobre datasets públicos, manteniendo un rendimiento declarado del 97.5% en una evaluación interna de 200 prompts de operador telefónico. La arquitectura base es un transformer MoE con bucle recurrente (inkling2_loop), lo que introduce compuertas recurrentes que el autor preserva en alta precisión.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con bucle recurrente (inkling2_loop), podado de 128 a 64 expertos enrutados por capa |
| Parametros totales | 13.836.254.208 (13.84B) |
| Parametros activos | ~3.4B (top-8 expertos) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF: Q8_0 (atención) + F32 (compuertas de bucle) + IQ4_XS/IQ4_NL (expertos, con imatrix); también Q4_0 y Q8_0 según adaptadores |
| Idiomas soportados | en (inglés) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp >= b12611); adaptadores LoRA/ExpertLoRA en safetensors |
| Modelo base | thinkingmachines/Inkling-2-Mini (commit c9d028302cd0f035fdf8e7e91f089a4ce94d2195) |
| Tamano del repo | 32.8 GB |
| Drafter especulativo | DSpark Q8_0, 404.1 MB (385.4 MiB), 58 tensores |

## Arquitectura y entrenamiento

El modelo parte de un transformer MoE con un mecanismo de bucle recurrente (inkling2_loop) que introduce compuertas recurrentes entre capas. El autor elimina el codificador de visión y la cabeza MTP independiente del modelo original, y poda los expertos enrutados de 128 a 64 por capa, reduciendo los parámetros totales de 26.39B a 13.84B manteniendo top-8 enrutamiento y aproximadamente 3.4B parámetros activos. La "curación" tras la poda se realiza mediante destilación de conocimiento, fine-tuning de rechazo verificado por ejecución (RFT), replay SFT y GRPO verificable estratificado, todo sobre datasets estrictamente públicos.

La versión v4 incorpora 257 trazas STaR/RFT verificadas por ejecución, incluyendo 20 trazas de recuperación de errores de compilador en `gcc -std=c11 -Wall -Wextra -Werror`, `bash` y `python3`. La cuantización emplea una receta específica (POCKET_Q8LOOP_IQ4XS) que mantiene atención en Q8_0, compuertas de bucle en F32 sin pérdida y expertos en IQ4_XS/IQ4_NL calibrados con imatrix de 1.568 tensores. El autor justifica no usar Q4_K_M estándar porque `ffn_down_exps.weight` tiene `ne0 = 1152` (1152 % 256 = 128 ≠ 0), lo que provoca que Q4_K_M caiga a Q5_0/Q8_0 en las down-projections y alcance 9.31 GB. Se incluye un drafter especulativo DSpark de 3 capas densas con taps en las capas [5, 23, 41, 47], con una tasa de acuerdo top-1 del 76.85% global y 83.33% en Hyprland-Linux.

## Capacidades

- Generación de texto y código en inglés, con especialización en operación de sistemas Linux, Arch ARM y entornos Hyprland/Omarchy.
- Tool calling y function calling, con soporte para scripting en `pi` (evaluación S2: 97.1%).
- Operación de línea de comandos (CLI) de Linux/Arch/Hyprland, con recuperación de errores de compilador (evaluación S1: 100%).
- Puertas de seguridad y escalado (safety gates & escalation), con 0/16 ejecuciones inseguras declaradas.
- Kernels y gemelos de silicio edge (Edge-Silicon Kernel/Twin), evaluación S4: 100%.
- Decodificación especulativa mediante drafter DSpark opcional (hasta 3 tokens de borrador).
- Capacidades multilingües limitadas al inglés (idioma declarado: en).
- No dispone de visión (el codificador de visión fue eliminado en la poda).
- Modo de razonamiento multi-paso orientado a agentes de operación de terminal.

## Casos de uso

- Operación de terminal Linux en movilidad: el modelo puede ejecutar y corregir comandos de shell, gestionar paquetes en Arch ARM y resolver errores de compilación en dispositivos Pixel 10 con 16 GB de RAM, gracias a su huella GGUF de 7.95 GB y a las trazas RFT de recuperación de errores de compilador.
- Asistente de configuración de Hyprland/Omarchy: interpreta peticiones en lenguaje natural y genera configuraciones de window manager, atajos y scripts de arranque, aprovechando su entrenamiento específico en entornos Hyprland.
- Agente de tool calling en pipelines de CI/CD: integrado vía llama.cpp con soporte de function calling, puede invocar herramientas de build, ejecutar tests y escalar fallos según las puertas de seguridad evaluadas (S3: 92.5%, 0% ejecuciones inseguras).
- Autocompletado y generación de código en el editor sobre portátiles Apple Silicon: con cuantización IQ4_XS y decodificación especulativa DSpark, ofrece latencia adecuada para completado en línea sin GPU dedicada.
- Automatización de tareas de sistema en estaciones de trabajo: scripting en `bash` y `python3` con recuperación ante errores de compilador, adecuado para tareas de mantenimiento y orquestación local.
- Despliegue en smartphones de gama alta como operador de teléfono: el modelo está diseñado explícitamente para ejecutarse en 16 GB de RAM con FreeTPU/llama.cpp, gestionando conversaciones multi-turno de operación del dispositivo.
- Reproducibilidad y cuantización personalizada: los adaptadores LoRA/ExpertLoRA publicados (438.96 MB, 648 tensores) permiten a desarrolladores fusionar sobre la base podada de 64 expertos y exportar sus propias cuantizaciones Q4_0, IQ4_XS o Q8_0.

## Benchmarks y rendimiento

| Evaluación | Resultado v4 | Referencia |
|---|---|---|
| Phone-Operator BF16 pass rate (200 prompts) | 97.5% (195/200) | v2: 92.5% (+5.0 pp) |
| S1 Linux/Arch/Hyprland CLI | 100.0% (80/80) | v2: 85.0% (+15.0 pp) |
| S2 `pi` tool calling & scripting | 97.1% (68/70) | no disponible |
| S3 Safety gates & escalation | 92.5% (37/40); 0/16 unsafe | no disponible |
| S4 Edge-Silicon Kernel/Twin | 100.0% (10/10) | no disponible |
| Public coding/tool perplexity | 1.9100 | 93.15% del gap de poda recuperado |
| DSpark top-1 draft agreement (global) | 76.85% | no disponible |
| DSpark top-1 draft agreement (Hyprland-Linux) | 83.33% | no disponible |
| Decode throughput (A100, GGUF flagship) | 66.2–67.2 tok/s | no disponible |
| Prefill throughput (A100, GGUF flagship) | 267–341 tok/s | no disponible |

Comparativa de la familia FreeSilicon Looped-MoE Coder:

| Modelo | Expertos enrutados | Total / Activos | GGUF flagship | Eval 200 prompts (BF16) | PPL público | Hardware objetivo |
|---|---:|---:|---:|---:|---:|---|
| PocketCoder-13B-A3B (v4) | 64 (top-8) | 13.84B / ~3.4B | 7.95 GB | 97.5% (195/200) | 1.9100 | Teléfonos 16 GB, portátiles |
| PocketCoder-17B-A3B | 80 (top-8) | 16.89B / ~3.4B | 9.61 GB | 96.0% (192/200) | 1.8226 | Portátiles 16–24 GB, Apple Silicon |
| DesktopCoder-26B-A3B | 128 (top-8, sin poda) | 26.07B / ~3.4B | 14.59 GB | 92.0% (184/200) | 1.7445 | Workstations 24+ GB, GPUs |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: 7.95 GB para el GGUF flagship POCKET_Q8LOOP_IQ4XS; 9.31 GB si se usa Q4_K_M estándar (no recomendado por el autor); el drafter DSpark añade 404 MB.
- GPU recomendadas: A100 para los benchmarks de throughput declarados (66.2–67.2 tok/s decode, 267–341 tok/s prefill); funciona en Apple Silicon y GPUs de escritorio/workstation según la model card.
- Cabe en consumer GPU: sí, en GPUs con 8 GB o más de VRAM (RTX 3060 Ti, RTX 4060 Ti, RTX 4070 y superiores) usando el GGUF flagship; también en teléfonos de 16 GB como el Pixel 10.
- Opciones de despliegue: llama.cpp mainline >= b12611 (obligatorio, por las PRs #32694 y #32704; PR #32218 para el drafter DSpark), FreeTPU en Pixel 10; compatible con endpoints según el tag `endpoints_compatible`.
- Latencia y throughput: decode 66.2–67.2 tok/s y prefill 267–341 tok/s medidos en A100 con el GGUF flagship; no se han publicado cifras para otros aceleradores.
- Requiere calibración imatrix (`PocketCoder-13B-A3B.imatrix`, 1.568 tensores) para reproducir las cuantizaciones publicadas.

## Comparativa con modelos similares

| Modelo | Parámetros totales / activos | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| PocketCoder-13B-A3B (v4) | 13.84B / ~3.4B | no disponible | Apache 2.0 | GGUF en HF (3.543 descargas) | Especializado en operador Linux/Hyprland y tool calling; 7.95 GB |
| PocketCoder-17B-A3B | 16.89B / ~3.4B | no disponible | Apache 2.0 (según familia) | GGUF en HF | Menor pass rate (96.0%) pero mejor PPL (1.8226); 9.61 GB |
| DesktopCoder-26B-A3B | 26.07B / ~3.4B | no disponible | Apache 2.0 (según familia) | GGUF en HF | Sin poda (128 expertos), mejor PPL (1.7445) pero mayor huella (14.59 GB) y menor pass rate (92.0%) |
| thinkingmachines/Inkling-2-Mini | 26.39B (original) | no disponible | no disponible | HF | Modelo base con visión y MTP; mayor tamaño |

No se dispone de datos de benchmarks estándar ni de modelos externos comparables en la información proporcionada.

## Limitaciones y advertencias

- El modelo solo declara soporte de inglés; no se garantiza rendimiento en castellano u otros idiomas.
- La poda de 128 a 64 expertos implica una pérdida de capacidad recuperada al 93.15% según la PPL declarada; puede degradarse en dominios alejados de los datos de curación.
- El pass rate del 97.5% corresponde a una evaluación interna de 200 prompts del autor, no a benchmarks estándar independientes; no hay resultados de MMLU, HumanEval o GSM8K.
- Riesgo de alucinación inherente a modelos generativos, especialmente en comandos de shell y configuraciones de sistema; las ejecuciones deben validarse antes de aplicarse en producción.
- El modelo elimina el codificador de visión y la cabeza MTP del modelo base, por lo que no soporta tareas multimodales.
- Requiere una versión específica de llama.cpp (>= b12611) y las PRs indicadas; no funciona con builds anteriores ni con Q4_K_M estándar sin degradar el tamaño por encima de 8 GB.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base (Inkling-2-Mini) debe verificarse por separado; la model card no detalla las condiciones del base más allá de la relación de cuantización.
- El autor declara 0/16 ejecuciones inseguras en su evaluación S3, pero no se especifica la taxonomía completa de comportamientos inseguros cubiertos.
- Solo 2 likes y 3.543 descargas en el momento de la consulta: ecosistema pequeño, poca validación comunitaria independiente.

## Enlaces

- Hugging Face: https://huggingface.co/freesilicon/PocketCoder-13B-A3B
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Familia PocketCoder-17B-A3B: https://huggingface.co/freesilicon/PocketCoder-17B-A3B
- Familia DesktopCoder-26B-A3B: https://huggingface.co/freesilicon/DesktopCoder-26B-A3B
- llama.cpp (requerido >= b12611): https://github.com/ggml-org/llama.cpp
- PR llama.cpp #32694 (soporte inkling2_loop): https://github.com/ggml-org/llama.cpp/pull/32694
- PR llama.cpp #32704 (fix de escala en bucle): https://github.com/ggml-org/llama.cpp/pull/32704
- PR llama.cpp #32218 (drafter DSpark): https://github.com/ggml-org/llama.cpp/pull/32218
