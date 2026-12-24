# Fooly-AI/Glass-Qwen4-35B-A3B-EXL3

## Resumen
Glass es una cuantización EXL3 (ExLlamaV3) del modelo Qwen/Qwen4-35B-A3B, un transformer MoE de 40 capas y 256 expertos enroutados (~3B parámetros activos por token), con capacidades image-text-to-text. La cuantización la ha publicado Fooly-AI (Fooly-AI/Glass-Qwen4-35B-A3B-EXL3) en diciembre de 2026, con un formato EXL3 de ~3,4 bits por peso (bpw) y un repo de 69,2 GB (los pesos activos cargan en ~14,8 GiB + 160 MiB respecto a su predecesor Quartz).

Resuelve el problema de servir un MoE grande en hardware consumer: reduce el modelo base a ~3,4 bpw manteniendo una fidelidad cercana al BF16 (KLD 0,0953, acuerdo top-1 del 92,71 % y perplejidad x1,0719) y alcanzando 239 tok/s en una RTX 5070 Ti de 16 GB. Es relevante porque introduce un nuevo layout de bits (v2c) y una nueva calibración (v4) que mejoran a Quartz en todos los ejes (KLD, top-1, perplejidad y p99) con solo +160 MiB de tamaño, y porque está optimizado para coding agéntico con Cline y uso de herramientas.

## Especificaciones técnicos
| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer MoE (40 capas, 256 expertos enroutados; atención, Gated DeltaNet, shared expert) |
| Parámetros totales | 35B (según el nombre/base Qwen4-35B-A3B) |
| Parámetros activos | ~3B |
| Longitud de contexto | no disponible |
| Tipos de cuantización | EXL3, ~3,4 bpw (trunk 7-bit; experts 3-bit/3,5-bit; head 6-bit; codebook `mul1`) |
| Idiomas soportados | en |
| Licencia | Apache 2.0 |
| Formato de pesos | EXL3 (ExLlamaV3) |
| Modelo base | Qwen/Qwen4-35B-A3B (BF16 stock) |
| Fecha de creación | 2026-12-18 |
| Repo | 69,2 GB |

## Arquitectura y entrenamiento
Glass es una cuantización de ExLlamaV3 del modelo base Qwen/Qwen4-35B-A3B: una arquitectura MoE de 40 capas, 256 expertos enroutados y ~3B parámetros activos por token, con atención habitual, una capa de Gated DeltaNet y un shared expert en el trunk. El modelo base está en BF16; Glass no aplica abliteración, fine-tune ni ediciones: solo cuantiza los pesos. El layout de bits se denomina **v2c** y se aparta del approach de Quartz (que usaba 8-bit en el trunk y 4-bit en las seis capas finales): Glass usa un trunk de 7 bits, output head de 6 bits, expertos 3-bit en capas 0–2, `down_proj` 3,5-bit con gate/up 3-bit en capas 3–33, y 3-bit en 34 y 38 más 3,5-bit en 35–37 y 39. Resultado: ~3,4 bpw, +160 MiB sobre Quartz (14,8 GiB).

La calibración v4 usa 200 secuencias y ~621.000 tokens (hasta 4.096 tokens cada una), 100 en reasoning effort `off` (~280k tokens) y 100 en `low` (~341k tokens), alineada con el uso real en Cline. Se incluyó un control de Quartz con la misma calibración v4 para aislar el efecto: la calibración mueve poco (KLD 0,1066 → 0,1047) y la mayor ganancia proviene del layout v2c.

## Capacidades
- Generación de texto y conversación image-text-to-text (pipeline_tag: image-text-to-text).
- Razonamiento con effort configurable (`off` y `low`; en la feature card se menciona además thinking).
- Coding agéntico y uso de herramientas: Cline tools, repo-level coding, uso de agentes en varios turnos.
- Soporte de tool calling / function calling (evaluado en la suite, 94,9 en Tools).
- Multilingüe solo inglés (language: en).
- Modo thinking/low effort para coding agéntico (etiquetas think).
- Tamaño pequeño de memoria activa (~14,8 GiB de carga) para agentes que necesitan muchas iteraciones.

## Casos de uso
- Coding agéntico en Cline: el modelo ha mostrado 94,2 en el bloque Agent y 94,9 en Tools de quicksuite3 --hard, con menos turnos en el bucle; es la elección declarada para este flujo con una sola GPU de 16 GB.
- Edición de repositorios a nivel de repo: obtiene 91,3 en repo coding frente a 85,7 de Quartz, por lo que es adecuado para tareas de varios ficheros en las que se necesita vista del repositorio y tool use.
- Asistente de herramientas/function calling: apto para llamadas a APIs y flujos multi-paso con Cline tools (89,9 vs 88,2 de Quartz).
- Despliegue en GPU consumer (RTX 5070 Ti 16 GB) con inferencia EXL3: cubre el caso de desarrolladores que quieren un MoE de 35B en local sin cuantización agresiva.
- Generación de código en producción en pipelines de CI/CD: con tool use y formato EXL3, se puede integrar en servicios de análisis/revisión de código dentro de una ventana de memoria de 16 GB.
- Evaluación comparativa de cuantizaciones: el repo proporciona benchmarks reproducidos (KLD, top-1, perplejidad y quicksuite3 --hard) para medir el impacto de la cuantización EXL3 frente al BF16.
- Investigación sobre calibración y bit allocation: el layout v2c y la calibración v4 son ejemplos reproducibles de cómo distribuir 3,4 bpw en un MoE.

## Benchmarks y rendimiento
Fidelidad frente al BF16 (basalt-bench --quality, 410 conversaciones, 201.448 tokens puntuados):

| Métrica | Glass | BF16 |
|---|---|---|
| KLD mean ↓ | **0,0953** | 0 |
| Same top-1 token ↑ | **92,71 %** | 100 % |
| Perplexity ratio ↓ | **1,0719** | 1,000 |
| KLD p99 (peor 1 % de tokens) ↓ | **1,604** | 0 |

Ranking de KLD frente a BF16 (mismo banco, referencia y ajustes):

| Modelo | KLD ↓ | Top-1 disagreement ↓ | Aumento de perplejidad ↓ | KLD p99 ↓ | Tamaño |
|---|---|---|---|---|---|
| Glass (este repo) | **0,0953** | **7,29 %** | **7,19 %** | **1,604** | Quartz + 160 MiB |
| Quartz control (cal v4) | 0,1047 | 7,65 % | 8,46 % | 1,752 | igual a Quartz |
| Quartz | 0,1066 | 7,82 % | 8,54 % | 1,760 | 14,8 GiB |
| turboderp EXL3 3.17 | 0,113 | no disponible | no disponible | no disponible | 14,3 GiB |
| STQ 3.00 | 0,134 | no disponible | no disponible | no disponible | no disponible |

quicksuite3 --hard (107 ítems, media de 3 ejecuciones):

| | PRIMARY | Coding (40 %) | Agent (30 %) | Tools (20 %) | Writing (10 %) |
|---|---|---|---|---|---|
| Glass | **91,5** | 86,7 | **94,2** | **94,9** | **95,6** |
| Quartz | 91,0 | **87,6** | 92,2 | 94,0 | 95,5 |
| Quartz control | 89,1 | 82,3 | 93,3 | 93,4 | 95,2 |

## Requisitos de hardware
- VRAM de inferencia: ~14,8 GiB de pesos cargados (más 160 MiB que Quartz) en EXL3 ~3,4 bpw; con overhead de contexto/kv se necesita al menos una GPU de 16 GB.
- GPU probada: RTX 5070 Ti 16 GB con 32 GB de RAM de sistema.
- Cabe en GPU consumer de 16 GB; rendimiento declarado de 239 tok/s en quicksuite3 (Basalt 0.7.3).
- Despliegue: ExLlamaV3 (librería exllamav3) y cargadores EXL3 compatibles; el repo cita Basalt 0.7.3.
- Latencia/throughput: 239 tok/s en la prueba citada; no hay más datos de latencia.
- RAM de sistema: la configuración de referencia usa 32 GB.

## Comparativa con modelos similares
| Modelo | Parámetros | Contexto | KLD vs BF16 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Glass (este repo) | 35B total / ~3B activos | no disponible | 0,0953 | Apache 2.0 | EXL3, HF |
| Quartz | 35B total / ~3B activos | no disponible | 0,1066 | Apache 2.0 | EXL3, HF |
| turboderp EXL3 3.17 | 35B total / ~3B activos | no disponible | 0,113 | no disponible | EXL3, 14,3 GiB |
| STQ 3.00 | 35B total / ~3B activos | no disponible | 0,134 | no disponible | no disponible |

## Limitaciones y advertencias
- Fidelidad imperfecta: KLD 0,0953, 92,71 % de acuerdo top-1 y KLD p99 1,604, es decir, hay deriva respecto a BF16 y riesgo de alucinación como en cualquier cuantización.
- Uso mono-idioma inglés (language: en); cualquier otro idioma degrada.
- Coding standalone: Quartz es mejor en coding aislado (88,1 vs 85,5) y en Coding de la suite (87,6 vs 86,7); Glass rinde mejor en flujos agénticos en Cline.
- Requiere tooling EXL3/ExLlamaV3 (Basalt 0.7.3 o compatible); no es un formato portable como GGUF/safetensors.
- Licencia Apache 2.0 desde el modelo base, pero el autor del modelo base (Qwen) impone condiciones propias en su model card; conviene revisarlas antes de uso comercial.
- El repo ocupa 69,2 GB aunque los pesos cargan en ~14,8 GiB; el almacenamiento del checkout completo no debe confundirse con VRAM.
- Recuento de parámetros "sin verificar" por parte de Hugging Face; no se debe inferir VRAM a partir del tamaño del repo.
- Dependencia de versión de Basalt para el codebook `mul1` (expertos de 3,5 bits verificados en Basalt 0.7.3).
- No se publican datos de longitud de contexto ni de tasas de benchmark adicionales (MMLU, HumanEval, GSM8K).

## Enlaces
- Hugging Face: https://huggingface.co/Fooly-AI/Glass-Qwen4-35B-A3B-EXL3
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Quartz (predecesor): https://huggingface.co/Fooly-AI/Quartz-Qwen4-35B-A3B-EXL3-3.35bpw
- ExLlamaV3: https://github.com/turboderp-org/exllamav3
