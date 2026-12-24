# Aitherium/AitherZeal-35B-Engineer-v1-Mixed

## Resumen

AitherZeal-35B-Engineer-v1-Mixed es una distribucion GGUF de precision mixta basada en el modelo MoE Qwen/Qwen4-35B-A3B (etiquetado como "qwen4"), publicada por Aitherium. Su proposito es ofrecer un modelo orientado a programacion que quepa en una sola GPU de consumo o workstation, promoviendo las capas criticas para codigo a Q4_K mientras comprime el resto de capas medias a PTQ1_0 (Hadamard-512, 1,75 bpw), con una media efectiva de 3,217 bpw en el MoE y 14,31 GiB de pesos en GPU.

El repositorio incluye tres artefactos: un GGUF autocontenido de 29,46 GB (14,31 GiB de pesos en GPU mas embeddings por capa Q5_0 en RAM del host), un GGUF "body-only" de 14,32 GiB con 881 tensores para compartir sidecars PLE externos Q8_0/BF16, y un LoRA (mfl08-v2, 25,33 MiB, 13,97M parametros entrenables) que mejora el acceso a herramientas y suma +2,24 puntos en AitherBench (345 tareas, 23 dimensiones).

Resulta relevante porque cuantiza un MoE de 35B con una mezcla agresiva de QAT y PTQ, manteniendo 40/40 capas en una GPU de 24-32 GB (RTX 5090) o un DGX Spark GB10, sin necesidad de infraestructura de centro de datos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE transformer, 40 capas de expertos (ffn_down_exps), combinacion QSA y DeltaNet segun el LoRA |
| Parametros totales | 35B (nombre del modelo; desglose de activos no disponible) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible en esta ficha (el modelo hermano Orchestrator-v2 declara 1M; este no lo especifica) |
| Tipos de cuantizacion | Q4_K (40 capas ffn_down_exps y 12 capas gate/up en L00-L03 y L32-L39), PTQ1_0 Hadamard-512 1,75 bpw (28 capas medias), Q5_0 para Per-Layer Embeddings embebidos, sidecars externos Q8_0/BF16 |
| Idiomas soportados | en (ingles) |
| Licencia | orrl-1.0 (other) |
| Formato de pesos | GGUF (self-contained y body-only) mas LoRA GGUF (mfl08-v2, attn_norm_only) |

## Arquitectura y entrenamiento

El modelo es un MoE derivado de Qwen/Qwen4-35B-A3B cuantizado con una estrategia de precision mixta: se identifican las capas mas sensibles al rendimiento en codigo y se mantienen en Q4_K. En concreto, las 40 capas de down-projection de expertos y las 12 capas gate/up de las primeras y ultimas capas (L00-L03 y L32-L39). Las 28 capas intermedias se comprimen a PTQ1_0 con rotacion Hadamard-512 a 1,75 bpw, lo que da 3,217 bpw efectivos y 14,31 GiB de pesos en GPU.

El LoRA incluido pertenece a la familia Mini-Frontier-Lab (arXiv:2612.17333) y aplica un adaptador attn_norm_only sobre 100 pares (10x4 QSA + 30x2 DeltaNet), con 13,97M parametros entrenables y 0 expertos enrutados. Segun el autor, aporta +2,24 puntos sobre AitherBench, equivalente a 6,2 veces el MDE. Los embeddings por capa (PLE) se gestionan como Q5_0 embebidos en el GGUF completo o como sidecar Q8_0/BF16 compartido en el GGUF body-only. Se mencionan tecnicas QAT, PTQ, LoRA y quantization repair (imatrix); no se detallan el volumen de tokens de entrenamiento ni la composicion del dataset.

## Capacidades

- Generacion de texto orientada a programacion e ingenieria.
- Razonamiento multi-paso y resolucion de tareas de codigo (el autor reporta 75,42% en AitherBench de 345 tareas y 23 dimensiones con el LoRA).
- Soporte de tool calling y "Tool-Reach" mediante el LoRA mfl08-v2 (acceso a herramientas y esquemas).
- Capacidad multilingue limitada: la model card declara solo ingles (en).
- Modo conversacional (pipeline text-generation).
- Capacidad de cuantizacion mixta y despliegue en un solo dispositivo: no es una capacidad conversacional del modelo, pero define su operativa (compatible con awzeal-core para sidecars PLE).

## Casos de uso

- Asistente de programacion local: desplegado en una RTX 5090 o DGX Spark, sirve para autocompletado, generacion de funciones y refactorizacion dentro de un IDE o CLI, con latencia de 56,58 tok/s a batch=1 en DGX Spark.
- Revision de PR y analisis estatico asistido: el modelo puede analizar diffs y sugerir cambios sobre un contexto de codigo largo en ventana, al cubrir 40 capas de expertos y 35B totales en 24-32 GB.
- Automatizacion de tareas de ingenieria con herramientas: el LoRA mfl08-v2 mejora la seleccion y uso de herramientas, adecuado para agentes que llaman a linters, tests o APIs internas.
- Entorno de desarrollo aislado o air-gapped: al ser GGUF y operar con awzeal-core sin GPU de datacenter, sirve en entornos con requisitos de confidencialidad.
- Investigacion sobre cuantizacion QAT/PTQ en MoE: el repo incluye body-only y LoRA separados, util para reproducir ablaciones de precision mixta y LoRA.
- Despliegue multi-modelo con PLE compartido: el body-only permite compartir un sidecar Q8_0/BF16 de embeddings entre varios trunks de 35B en disco.
- Generacion de documentacion tecnica y pruebas unitarias a partir de codigo fuente (el modelo esta orientado a "Engineer v1").

## Benchmarks y rendimiento

| Benchmark | Resultado | Modelo / condicion |
|---|---|---|
| AitherBench (345 tareas, 23 dimensiones) | 75,42% | Con LoRA mfl08-v2 |
| AitherBench (incremento por LoRA) | +2,24 pts | 6,2x MDE, DGX Spark |
| Generacion | 56,58 tok/s | batch=1, DGX Spark GB10 |
| TTFT | 99,2 ms | DGX Spark GB10 |

No se publican en la informacion disponible resultados de MMLU, HumanEval, GSM8K ni benchmarks estandar comparables con otros modelos; los datos anteriores son los unicos reportados por el autor.

## Requisitos de hardware

- VRAM estimada: 14,31 GiB para pesos en GPU. El GGUF autocontenido ocupa 29,46 GB totales al sumar embeddings PLE Q5_0 en RAM del host.
- GPU recomendada: RTX 5090 (24-32 GB) para 40/40 capas; DGX Spark GB10 como estacion de memoria unificada (56,58 tok/s batch=1).
- Cabe en GPU de consumo de 24-32 GB; no cabe en GPU de 8-12 GB sin reducir cuantizacion o usar el modelo hermano Orchestrator-v2 (8,81 GiB).
- Opciones de despliegue: awzeal-core (requerido para el LoRA y sidecars PLE via `--ple-file --ple-mode mmap`). No se mencionan vLLM, llama.cpp/Ollama ni TGI como soporte verificado.
- Latencia y throughput: 56,58 tok/s batch=1 y 99,2 ms TTFT en DGX Spark GB10; el modelo hermano reporta 148-179 tok/s en RTX 5090, pero no se atribuyen a esta variante.

## Comparativa con modelos similares

| Modelo | Parametros | Pesos en GPU | Contexto | Benchmark | Licencia |
|---|---|---|---|---|---|
| AitherZeal-35B-Engineer-v1-Mixed (este) | 35B MoE | 14,31 GiB | no disponible | AitherBench 75,42% | orrl-1.0 |
| AitherZeal-35B-Orchestrator-v2-PTQ1_0-MoTE | 35B MoE | 8,81 GiB | 1M | 5/5 tools, vision | no disponible |
| AitherCore Anima 14B-Hadamard-PTQ2_A32 | 14B denso | 6,04 GiB | no disponible | 42,45 tok/s RTX 5070 Laptop | no disponible (family Western Apache-2.0, sin confirmar) |
| AitherApex-552B-PTQ1_0-Full384 | 552B | 2x H100 | no disponible | 27,3-28,7 tok/s | no disponible |

Frente al Orchestrator-v2, este Engineer v1 prioriza precision (Q4_K en capas criticas) y rendimiento en AitherBench; el Orchestrator reduce pesos a 8,81 GiB e incluye vision y 1M de contexto. Frente al AitherCore Anima 14B, es un MoE mucho mayor pero con requisitos de GPU de 24-32 GB. La licencia orrl-1.0 es distinta de Apache-2.0, por lo que no son directamente intercambiables en terminos legales.

## Limitaciones y advertencias

- Licencia orrl-1.0 (other): es necesario revisar el LICENSE del repositorio antes de cualquier uso comercial; no equivale a Apache-2.0 ni MIT.
- Solo declara ingles (en): no hay soporte multilingue verificado, incluido el castellano.
- El repo tiene 1 like y reporta 8.727 descargas; el ecosistema de codigo abierto que lo soporta, awzeal-core, es un requisito externo.
- La longitud de contexto no se especifica en esta ficha y no debe asumirse el 1M del modelo hermano.
- El rendimiento reportado se limita a AitherBench (benchmark propio) y A십히는 hardware especifico (DGX Spark GB10); no hay validacion independiente ni benchmarks estandar.
- La cuantizacion PTQ1_0 a 1,75 bpw en 28 capas puede degradar tareas de razonamiento fino o matematicas no cubiertas por AitherBench.
- El LoRA es imprescindible para el 75,42% reportado y su uso requiere awzeal-core; sin el, el rendimiento baja.
- No se publican datos sobre sesgos, alucinacion ni evaluaciones de seguridad.
- El GGUF autocontenido necesita unos 29,5 GB de espacio en disco; el body-only precisa el sidecar PLE correspondiente.

## Enlaces

- Hugging Face: https://huggingface.co/Aitherium/AitherZeal-35B-Engineer-v1-Mixed
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- LoRA y repositorio awzeal-core: https://github.com/Aitherium/awzeal-core
- Paper Mini-Frontier-Lab: arXiv:2612.17333
- Modelo hermano Orchestrator-v2: https://huggingface.co/Aitherium/AitherZeal-35B-Orchestrator-v2-PTQ1_0-MoTE
- AitherCore Anima 14B: https://huggingface.co/Aitherium/AitherCore-14B-Hadamard-PTQ2_A32
- AitherApex-552B: https://huggingface.co/Aitherium/AitherApex-552B-PTQ1_0-Full384
- Aither Model Forge: https://app.aitherium.com/forge/models
