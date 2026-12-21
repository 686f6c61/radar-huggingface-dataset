# Beer-Gut-Boomer/Foreman-0.8B-PF-Pascal-sm61-GGUF

## Resumen

Foreman-0.8B-PF-Pascal-sm61-GGUF es una redistribución cuantizada en GGUF del modelo base Qwen/Qwen3.5-0.8B, publicada por el usuario Beer-Gut-Boomer dentro de su iniciativa "Pascal Factory". El objetivo declarado es ofrecer una variante de 0,8B parámetros optimizada para hardware NVIDIA Pascal (compute capability sm_61: GT 1030, GTX 1050 Ti, 1060, 1070, 1080, GTX 1080 Ti simple o doble, Tesla P40, Quadro P6000) y para hosts x86 heredados con AVX1/F16C, con el foco puesto en ejecución CPU-only como "safety interlock" determinista de enrutamiento y supervisión térmica/VRAM.

El modelo se distribuye en dos cuantizaciones (Q4_K de 0,52 GiB y Q8_0 de 0,76 GiB) generadas mediante un pipeline de cuatro etapas que incluye upcast a BF16, adaptación LoRA con Straight-Through Estimator sobre Q4_K, calibración con llama-imatrix y cuantización lineal en un solo paso. La licencia del modelo base es Apache 2.0, mientras que el tooling asociado se publica bajo GNU AGPL-3.0-or-later. El repositorio ocupa 1,4 GB y no presenta descargas ni likes en el momento de la consulta.

Su relevancia es acotada: no es un modelo nuevo ni un fine-tuning con benchmarks publicados, sino un artefacto de cuantización orientado a un nicho concreto (GPUs Pascal sin soporte oficial de las herramientas modernas de inferencia) y a despliegues CPU-only con requisitos de reproducibilidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (heredada de Qwen/Qwen3.5-0.8B; la model card menciona tensores SSM y PLE en la descripción del pipeline de cuantización) |
| Parametros totales | 0,8B (según el nombre del modelo; recuento no verificado) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K (0,52 GiB), Q8_0 (0,76 GiB); la model card menciona además Q6_K y fallback automático a Q4_1/Q8_0 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 (pesos base); tooling AGPL-3.0-or-later |
| Formato de pesos | GGUF v3 estándar |

## Arquitectura y entrenamiento

La arquitectura subyacente corresponde al modelo base Qwen/Qwen3.5-0.8B, cuyos detalles concretos (tipo de transformer, atención, capas SSM, etc.) no se especifican en la información disponible. La model card menciona de forma indirecta tensores SSM y PLE (probablemente "positional learned embeddings" o similar) al describir qué componentes se mantienen en F32 durante la cuantización, lo que sugiere una arquitectura híbrida, pero no se confirma explícitamente.

El proceso de generación del GGUF consta de cuatro etapas declaradas por el autor: (1) upcast sin pérdida a BF16 desde posibles formatos NVFP4/MXFP4/FP8 usando escalas FP64; (2) adaptación LoRA con Straight-Through Estimator sobre Q4_K (estrategia `full_bf16_sft_grpo`, con PEFT/TRL) fusionada en FP64 sobre el máster BF16, con fallback a calibración imatrix pura si no hay VRAM suficiente; (3) calibración con llama-imatrix sobre el máster BF16/F32 usando un corpus de tres dominios (código, Python y general); y (4) cuantización lineal en un solo paso para sm_61 con normas, routers, SSM y PLE en F32, sin tensores BF16/F16 en el tronco y sin IQ*, Q3_K ni Q5_K. No se detallan volúmenes de tokens de entrenamiento ni composición exacta del dataset.

## Capacidades

- Generación de texto conversacional (el tag `conversational` está presente en el repositorio).
- Razonamiento y código: heredados del modelo base Qwen3.5-0.8B, aunque no se documentan evaluaciones específicas.
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponibles (el campo de idiomas del repositorio está vacío).
- Capacidades especiales: el autor lo posiciona como "safety interlock" determinista para comprobaciones de enrutamiento y supervisión térmica/VRAM en CPU-only (0 MiB de VRAM), no como modelo generalista.
- Ejecución en GPUs NVIDIA Pascal (sm_61) con instrucciones dp4a, y en CPUs x86 con AVX1/F16C.

## Casos de uso

- Supervisión de seguridad en CPU-only: el autor lo recomienda explícitamente como "Foreman Safety Interlock" para validar decisiones de enrutamiento y comprobar límites térmicos o de VRAM sin consumir VRAM (0 MiB), lo que permite ejecutarlo en el mismo host que el modelo principal.
- Enrutamiento determinista en pipelines multi-modelo: al ser un modelo de 0,8B con cuantización Q4_K de 0,52 GiB, puede clasificar peticiones o decidir a qué modelo derivar cada consulta con latencia baja en CPU.
- Despliegue en hardware Pascal heredado: usuarios con GTX 1050 Ti, GTX 1080 Ti o Tesla P40 pueden ejecutar el modelo con llama.cpp u Ollama aprovechando las instrucciones dp4a y el soporte sm_61, sin depender de kernels modernos no disponibles en esas GPUs.
- Hosts x86 sin GPU: gracias a la compatibilidad AVX1/F16C, puede ejecutarse en servidores antiguos o máquinas virtuales sin aceleración, útil para entornos air-gapped o de laboratorio.
- Verificación de integridad en producción: el repositorio incluye SHA256SUMS.txt, lo que permite auditar la cadena de custodia de los pesos antes de desplegarlos en entornos sensibles.
- Experimentación con cuantización QAT-LoRA: investigadores interesados en el pipeline de cuantización con Straight-Through Estimator sobre Q4_K pueden usar el repositorio como referencia reproducible.
- Asistente conversacional ligero en local: para tareas de chat simples en equipos con recursos muy limitados (menos de 1 GiB de disco para los pesos), aunque sin garantías de calidad documentadas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: 0 MiB en modo CPU-only (recomendación explícita del autor). En GPU, los pesos ocupan 0,52 GiB (Q4_K) o 0,76 GiB (Q8_0), más el espacio de KV cache no especificado.
- GPU recomendadas por el autor: NVIDIA Pascal sm_61 (GT 1030, GTX 1050 Ti, 1060, 1070, 1080, GTX 1080 Ti simple o doble, Tesla P40, Quadro P6000). No se mencionan Ampere, Ada ni Hopper como objetivo, aunque el GGUF v3 estándar debería ser compatible con llama.cpp en esas arquitecturas.
- Cabe en GPUs consumer: sí, en cualquier GPU con al menos 1-2 GB de VRAM libre; el autor lo orienta a GTX 1050 Ti en adelante y a doble GTX 1080 Ti con tensor-split (`-sm row -ts 1,1`).
- Opciones de despliegue: llama.cpp (`llama-cli -m ... -ngl 99`), Ollama (`ollama run hf.co/Beer-Gut-Boomer/Foreman-0.8B-PF-Pascal-sm61-GGUF`), LM Studio, y el motor propietario del autor `pf-engine` / `strata-poly` con flag `--cpu-only`.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Foreman-0.8B-PF-Pascal-sm61-GGUF | 0,8B | no disponible | Apache 2.0 | GGUF v3 (Q4_K, Q8_0) | Cuantización orientada a sm_61 y CPU-only; sin benchmarks |
| Qwen/Qwen3.5-0.8B (base) | 0,8B | no disponible | Apache 2.0 | safetensors (original) | Modelo base del que deriva; sin datos de rendimiento en la información disponible |
| Otros GGUF de Qwen3.5-0.8B de terceros | 0,8B | no disponible | Apache 2.0 | GGUF | No disponibles en la información proporcionada |

No se dispone de datos de benchmarks ni de modelos comparables adicionales en la información proporcionada.

## Limitaciones y advertencias

- El modelo no publica benchmarks ni evaluaciones de calidad; no hay evidencia de que el proceso QAT-LoRA haya mejorado o degradado el rendimiento respecto al base Qwen/Qwen3.5-0.8B.
- El repositorio tiene 0 descargas y 0 likes, y fue creado y actualizado el mismo día (21 de diciembre de 2026), lo que indica que no ha sido validado por la comunidad.
- El recuento de parámetros (0,8B) proviene del nombre del modelo y no está verificado; el tamaño real de los pesos en disco (0,52 GiB Q4_K) es coherente con esa cifra, pero no se confirma.
- La model card no documenta idiomas soportados, longitud de contexto ni tipos de cuantización más allá de los dos ficheros publicados.
- La licencia de los pesos es Apache 2.0, pero el tooling asociado (Pascal Factory) es AGPL-3.0-or-later; hay que revisar si el uso en producción del pipeline de cuantización implica obligaciones de copyleft.
- El autor posiciona el modelo como "safety interlock" determinista; no hay documentación sobre sesgos, alucinación ni comportamiento en dominios fuera del corpus de calibración (código, Python y general).
- El pipeline de cuantización menciona el uso de un corpus de calibración de tres dominios no detallado; la reproducibilidad exacta no está garantizada.
- Aunque el GGUF es estándar v3, el autor declara ausencia de tensores BF16/F16 en el tronco y uso de F32 en normas/routers/SSM/PLE, lo que puede afectar al rendimiento en motores que esperan esos tipos.
- No se proporcionan datos de latencia ni throughput, por lo que no se puede estimar el coste operativo en producción.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Beer-Gut-Boomer/Foreman-0.8B-PF-Pascal-sm61-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la información proporcionada.
