# derikn/Swift-Qwen4-35B-A3B-int4-AutoRound-experts

## Resumen

Swift Qwen4-35B-A3B-int4-AutoRound-experts es un checkpoint cuantizado a 4 bits del modelo Swift Qwen4-35B-A3B de UkisAI, un fine-tune del Qwen4-35B-A3B de Qwen (Alibaba Cloud). Lo publica derikn como empaquetado no oficial en formato estandar AutoRound/GPTQ, pensado para servir el modelo con vLLM sobre aceleradores Intel XPU (probado en una Arc Pro B70 de 32 GB). El pipeline declarado es image-text-to-text, lo que indica que el modelo conserva la torre de vision del original.

La particularidad tecnica del checkpoint es que no ejecuta una cuantizacion nueva: reutiliza los expertos enrutados ya cuantizados del modelo base (nxtlvltech/Qwen4-35B-A3B-B-Line-int4-std) porque el fine-tune de UkisAI no modifico esos tensores, y solo sustituye en BF16 los 159 tensores que Swift si cambio (proyecciones de atencion, Gated DeltaNet y cabeza MTP). El resultado ocupa unos 61 GiB en disco, de los cuales aproximadamente 41 GB corresponden a una tabla de engram en BF16.

Es relevante porque permite ejecutar un modelo MoE de gran tamano con atencion hibrida y decodificacion especulativa MTP en hardware de 32 GB de VRAM, algo que el checkpoint BF16 original no permite. El autor advierte explicitamente de que no publica cifras de velocidad ni de precision, y de que no ha probado vision, contextos superiores a 64K ni GPUs NVIDIA con este checkpoint concreto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con atencion hibrida (full-attention + Gated DeltaNet) y cabeza MTP |
| Parametros totales | 28.920.654.483 (segun safetensors; el panel del Hub infravalora los pesos int4 empaquetados) |
| Parametros activos | no disponible (el nombre indica A3B, es decir, aproximadamente 3B activos, pero no se detalla en la informacion) |
| Longitud de contexto | 64K sin drafter en una tarjeta de 32 GB; 16K con MTP activado (limite de la configuracion probada) |
| Tipos de cuantizacion | int4 (4 bits), grupo 128, simetrico, layout AutoGPTQ; resto de tensores en BF16 |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (packing_format auto_round:auto_gptq) |

## Arquitectura y entrenamiento

El modelo subyacente es un MoE con 40 capas, cada una con 256 expertos enrutados mas un experto compartido, y proyecciones gate/up/down por experto. Combina capas de atencion completa con capas de Gated DeltaNet (atencion lineal con estado recurrente), lo que reduce el coste de contexto largo. Incluye una cabeza MTP (multi-token prediction) que actua como drafter nativo para decodificacion especulativa, y una tabla de engram de 20.500 millones de parametros en BF16 que puede leerse desde disco mediante `disk_offload`. Conserva ademas torre de vision y lm_head.

El proceso de creacion de este checkpoint no entrena nada: parte de los expertos enrutados, router y experto compartido del Qwen4-35B-A3B original, cuantizados por nxtlvltech con AutoRound (descenso de gradiente sobre redondeo de pesos, 200 pasos, datos publicos listados en su `calibration-manifest.json`). Sobre esa base se inyectan los 159 tensores BF16 propios del fine-tune de UkisAI (proyecciones q/k/v/o de atencion completa, `in_proj_qkv`, `in_proj_z` y `out_proj` de Gated DeltaNet, y capas no-expertas de la cabeza MTP). La config y el tokenizer son los de UkisAI, con el `quantization_config` de nxtlvltech anadido. El fine-tune original de UkisAI se realizo y probo para el nivel de razonamiento mas alto (`reasoning_effort: xhigh`).

## Capacidades

- Generacion de texto y razonamiento multi-paso con niveles de esfuerzo configurables (low, high, xhigh).
- Razonamiento matematico: el autor verifico respuestas correctas en problemas cortos y largos en los tres niveles.
- Entrada de imagen (pipeline image-text-to-text), aunque la entrada de vision no fue probada con este checkpoint.
- Tool calling / function calling mediante el parser `qwen4` de vLLM, con `--enable-auto-tool-choice`.
- Decodificacion especulativa nativa con la cabeza MTP del propio modelo (2 tokens especulativos).
- Modo de razonamiento con etiquetas think gestionado por el `--reasoning-parser qwen4`.
- Capacidades multilingues: no disponible.

## Casos de uso

- Razonamiento matematico asistido: el modelo resuelve problemas que requieren cadenas de pensamiento largas (el autor documento un caso que necesito mas de 60K tokens de pensamiento), adecuado para entornos de investigacion con contexto de 64K y sin drafter.
- Agentes con tool calling: integrable en vLLM con el parser `qwen4` y auto tool choice, valido para pipelines donde el modelo decide que funcion invocar y devuelve llamadas bien formadas.
- Servicio de inferencia en hardware Intel: unico caso documentado y probado, con el kernel `XPUExpertsWNA16` para las 40 capas MoE sobre una Arc Pro B70 de 32 GB.
- Prototipado de bajo coste en una sola GPU consumer o profesional: al caber en 32 GB con contexto de 16K y MTP, permite experimentar con un MoE grande sin clúster multi-GPU.
- Analisis de documentos con imagen: el pipeline image-text-to-text sugiere uso en tareas que combinan texto e imagen, aunque el autor no lo valido con este checkpoint y habria que verificarlo antes de produccion.
- Evaluacion comparativa de cuantizaciones: util para reproducir el efecto de int4 AutoRound sobre los expertos frente al BF16 en tareas de razonamiento, dado que los expertos son identicos al modelo base.
- Despliegue con memoria RAM limitada: la opcion `engram-config '{"disk_offload": true}'` permite servir el modelo en hosts con 31 GB de RAM leyendo la tabla de engram desde disco.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor indica explicitamente que no publica cifras de velocidad ni de precision porque sus pruebas se ejecutaron en una maquina privada no reproducible.

## Requisitos de hardware

- VRAM: 32 GB suficientes para una Arc Pro B70 con contexto de 64K sin drafter o 16K con MTP; el checkpoint ocupa unos 61 GiB en disco.
- RAM: el autor uso un host con 31 GB y necesito `--engram-config '{"disk_offload": true}'` para no mantener los 41 GB de la tabla de engram en memoria; con mas RAM puede omitirse.
- GPU probadas: Intel Arc Pro B70 (32 GB) con la imagen `vllm/vllm-openai-xpu:nightly-b94097132064dde40977bb3fd8d4dc211c30f623` (vLLM 0.35.0rc1.dev807). NVIDIA, AMD y otras GPU no fueron probadas con este checkpoint; nxtlvltech probo los mismos expertos int4 en vLLM sobre NVIDIA.
- Motor de despliegue: exclusivamente vLLM en esta publicacion; no se mencionan llama.cpp, Ollama ni TGI, y el formato AutoGPTQ empaquetado no es directamente compatible con ellos.
- Variables y flags relevantes: `VLLM_TARGET_DEVICE=xpu`, `VLLM_XPU_INC_WNA16_BACKEND=w4a16`, `--max-num-seqs 4`, `--gpu-memory-utilization 0.95`, `--enable-prefix-caching`, `--trust-remote-code`, `--dtype bfloat16`, `--speculative-config '{"method":"mtp","num_speculative_tokens":2}'`.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| derikn/Swift-Qwen4-35B-A3B-int4-AutoRound-experts | 28,9B (safetensors) | 64K sin drafter / 16K con MTP | int4 AutoRound + BF16 | Apache-2.0 | Hugging Face, probado solo en Intel XPU |
| ukisai/Swift-Qwen4-35B-A3B (base) | no disponible | no disponible | BF16 | Apache-2.0 | Hugging Face |
| nxtlvltech/Qwen4-35B-A3B-B-Line-int4-std | no disponible | no disponible | int4 AutoRound | Apache-2.0 | Hugging Face, probado en NVIDIA vLLM |
| Qwen/Qwen4-35B-A3B | no disponible | no disponible | BF16 | Apache-2.0 | Hugging Face |

## Limitaciones y advertencias

- Checkpoint no oficial: no esta afiliado ni respaldado por UkisAI, Qwen, nxtlvltech ni Intel.
- Solo probado en una configuracion: una Arc Pro B70, vLLM XPU y una imagen nightly concreta. Vision, contextos superiores a 64K, servicio multi-tarjeta y GPUs NVIDIA no se validaron.
- El drafter RadixArk DFlash2 no funciona en esta build; vLLM solo acepta el checkpoint MTP nativo y proponedores n-gram lineales.
- Sin cifras de rendimiento ni de precision publicadas: no hay evidencia reproducible de que la calidad se mantenga frente al BF16.
- El contexto efectivo se reduce a 16K al activar MTP, lo que puede truncar cadenas de razonamiento largas (el autor documento un caso que agoto 64K).
- Requiere `--trust-remote-code` y una version nightly de vLLM; la estabilidad de la imagen no esta garantizada para produccion.
- El panel de parametros del Hub infravalora el modelo por el empaquetado int4; no debe usarse como referencia de tamano.
- Riesgo de alucinacion y sesgos: no documentados en la informacion disponible.
- Licencia Apache-2.0 permite uso comercial, pero se deben conservar los avisos de Qwen (Copyright 2026 Alibaba Cloud), UkisAI y nxtlvltech, y revisar el fichero `NOTICE` con los cambios realizados.
- Idiomas soportados no disponibles, lo que impide garantizar calidad fuera del ingles y el chino del modelo original.

## Enlaces

- Checkpoint: https://huggingface.co/derikn/Swift-Qwen4-35B-A3B-int4-AutoRound-experts
- Modelo base del fine-tune: https://huggingface.co/ukisai/Swift-Qwen4-35B-A3B
- Expertos int4 de origen: https://huggingface.co/nxtlvltech/Qwen4-35B-A3B-B-Line-int4-std
- Modelo original de Qwen: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Imagen de vLLM XPU usada: `vllm/vllm-openai-xpu:nightly-b94097132064dde40977bb3fd8d4dc211c30f623`
