# Hug-medved/KAT-Coder-V2.5-Dev-REAP-50-abliterated-MTP-GGUF

## Resumen

KAT-Coder-V2.5-Dev-REAP-50-abliterated-MTP-GGUF es una cuantizacion GGUF Q4_K_M (con bloque MTP en Q6_K selectivo) de un modelo MoE derivado de Kwaipilot/KAT-Coder-V2.5-Dev, un modelo de generacion de texto y codigo de arquitectura Qwen3.5-MoE con 35B parametros totales y 3B activos (35B-A3B). El checkpoint ha sido podado mediante la tecnica REAP-50 (de 256 a 128 expertos enrutados por capa en las 40 capas decoder) y hereda una abliteracion de tipo Philadelphia-class aplicada en checkpoints intermedios de la comunidad.

El modelo incorpora una cabeza MTP (Multi-Token Prediction) de 19 tensores, transplantada desde Qwen/Qwen3.6-35B-A3B por Myric y calibrada de forma independiente con REAP sobre el backbone ya podado, lo que habilita decodificacion especulativa nativa (`draft-mtp`) en llama.cpp. El resultado cabe en una GPU consumer de 16 GB (unos 14,2 GiB de VRAM medidos) con contexto de 131.072 tokens y un peso de fichero de 10,93 GiB, lo que lo hace relevante para despliegues locales de generacion de codigo sin censura en hardware asequible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (qwen35moe), 41 bloques (40 decoder + 1 capa MTP) |
| Parametros totales | 35B (nomenclatura 35B-A3B); tras REAP-50, 128 expertos enrutados por capa |
| Parametros activos | 3B (top-8 de 128 expertos) |
| Longitud de contexto | 131.072 tokens operativos (262.144 en metadatos GGUF) |
| Tipos de cuantizacion | Q4_K_M base, con bloque MTP (blk.40) en Q6_K |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (llama.cpp b13413+) |
| Tamano del fichero | 11.736.299.520 bytes (10,93 GiB) |
| SHA-256 | 3fec23ff2fbaab4dd8060c7c8cd18291d64729465c41815e7aca22b2acd57bb3 |

## Arquitectura y entrenamiento

El modelo parte de Kwaipilot/KAT-Coder-V2.5-Dev, un MoE de 35B parametros totales y 3B activos con 256 expertos enrutados por capa (top-8) y sin cabeza MTP en la release base. Sobre esa base, el linaje comunitario aplica primero una abliteracion Philadelphia-class (KridgeDookie), luego injerta una cabeza MTP de 19 tensores procedente de Qwen/Qwen3.6-35B-A3B (Myric, merge de jakeroxs) y finalmente aplica REAP-50: poda de 256 a 128 expertos en las 40 capas decoder usando el keep-set recuperado de Ttimms/KAT-Coder-V2.5-Dev-REAP-50-bf16, con verificacion bit-a-bit de las 128 filas de router contra el modelo base. Los expertos compartidos se mantienen intactos.

La cabeza MTP, al tener sus propios 256 expertos, no puede heredar la mascara del backbone: se recalibro con criterio REAP (norma L2 media de la salida del experto enrutado multiplicada por el peso normalizado top-8 del router) sobre estados ocultos del backbone ya podado, usando 64 secuencias de hasta 2.048 tokens (290.864 incidencias token-experto) de theblackcat102/evol-codealpaca-v1 con semilla 42, conservando los 128 expertos mas salientes. No es un reentrenamiento completo. La cuantizacion usa la receta Q4_K_M de llama.cpp b13413, con los tensores de computo del bloque MTP (atencion, expertos, shared-expert y `nextn.eh_proj`) elevados a Q6_K, lo que sube la tasa de aceptacion del drafter de ~0,38-0,42 a ~0,60-0,68. La abliteracion se hereda del checkpoint KridgeDookie/jakeroxs; la herramienta `p-e-w/heretic` no se ejecuto en este build.

## Capacidades

- Generacion de texto y codigo en el dominio de un modelo coder (KAT-Coder), con razonamiento multi-paso.
- Decodificacion especulativa nativa mediante cabeza MTP (`--spec-type draft-mtp`), con tasa de aceptacion medida del 67,8% a 8K de contexto.
- Contexto largo de 131.072 tokens operativos, util para repositorios completos o conversaciones extensas.
- Salida sin censura (uncensored/abliterated), orientada a investigacion y uso local controlado.
- Compatibilidad con llama.cpp b13413+ y su servidor compatible con API OpenAI (`--jinja`).
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada (no confirmado explicitamente en la model card).
- Capacidades de vision o audio: no disponibles.
- Idiomas: no disponible.

## Casos de uso

- Asistente de codigo local en estacion de trabajo: con 10,93 GiB de fichero y ~14,2 GiB de VRAM, se despliega en una RTX 4080 SUPER 16 GB con llama-server y contexto de 131K, adecuado para autocompletado, refactorizacion y explicacion de codigo sin salida a la nube.
- Generacion de codigo en pipelines de CI/CD: el servidor compatible con API OpenAI (`--jinja`) permite integrarlo como endpoint de generacion o revision de parches en flujos automatizados, con throughput de ~174 tok/s en decode a 8K de contexto.
- Investigacion en seguridad y alineacion: al ser un checkpoint abliterado, sirve para estudiar el efecto de la abliteracion sobre el comportamiento del modelo, comparando contra el base KAT-Coder-V2.5-Dev.
- Evaluacion de tecnicas de compresion MoE: el linaje REAP-50 (256 a 128 expertos) y la recalibracion MTP ofrecen un caso reproducible para medir perdida de calidad frente a la poda de expertos.
- Procesamiento de contexto largo en local: 131K tokens permiten analizar ficheros de configuracion, logs extensos o documentacion tecnica completa en una sola pasada, con prefill medido de ~6.374 tok/s a 8K.
- Decodificacion especulativa en produccion local: la cabeza MTP integrada con aceptacion del ~68% reduce la latencia de generacion sin necesidad de un modelo drafter separado, util en aplicaciones interactivas de chat o asistencia en IDE.
- Prototipado de agentes de codigo multi-paso: el contexto largo y el rendimiento en decode permiten cadenas de razonamiento y edicion de multiples ficheros en una sola sesion local.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. La model card solo aporta mediciones de velocidad en RTX 4080 SUPER 16 GB con llama.cpp b13413, un slot y prompt de ~180 palabras:

| Contexto objetivo | Tokens de prompt | Decode (tok/s) | Prefill (tok/s) | Draft aceptados / generados | Aceptacion |
|---:|---:|---:|---:|---:|---:|
| 8.192 | 8.208 | 174,2 | 6.374,1 | 103 / 152 | 67,8% |
| 32.000 | 32.002 | 148,4 | 6.208,8 | 101 / 153 | no disponible (fila truncada en la fuente) |

## Requisitos de hardware

- VRAM estimada: ~14.198-14.250 MiB medidos durante el benchmark final, sobre una GPU de 16.376 MiB; cabe completa en GPU sin `-ncmoe`.
- GPU recomendada: RTX 4080 SUPER 16 GB (configuracion de referencia); cualquier GPU con >=16 GB de VRAM (RTX 4090, RTX 5080, A100, H100) es suficiente y deja mas margen.
- GPU consumer: si, en tarjetas de 16 GB o mas; en 12 GB no cabe con el contexto y la cache KV configurados en la referencia (`-ctk q8_0 -ctv q8_0 -c 131072`).
- Despliegue: llama.cpp b13413 o superior con soporte NextN MTP de Qwen3.5/3.6; llama-server con `--spec-type draft-mtp -np 1`. vLLM, Ollama o TGI: no confirmado en la informacion disponible.
- CPU de referencia: Ryzen 9 7950X con `-t 32`; RAM del sistema 64 GB en el equipo de medida.
- Latencia y throughput: 174,2 tok/s decode y 6.374,1 tok/s prefill a 8K de contexto; 148,4 tok/s decode y 6.208,8 tok/s prefill a 32K.
- Nota de despliegue: el MTP exige los tensores nextn embebidos, `--spec-type draft-mtp` y `-np 1`; sin ellos el modelo funciona como un modelo sin MTP.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| KAT-Coder-V2.5-Dev-REAP-50-abliterated-MTP (este) | 35B-A3B, 128 expertos | 131.072 | Apache-2.0 | GGUF Q4_K_M + MTP Q6_K | Abliterado, MTP calibrado con REAP, ~14,2 GiB VRAM |
| Kwaipilot/KAT-Coder-V2.5-Dev (base) | 35B-A3B, 256 expertos | no disponible | no disponible | no disponible | Sin MTP en la release base, sin abliterar |
| Ttimms/KAT-Coder-V2.5-Dev-REAP-50-bf16 | 35B-A3B, 128 expertos | no disponible | no disponible | BF16 | Solo poda REAP-50, sin abliteracion ni MTP |
| jakeroxs/KAT-Coder-V2.5-Dev-35B-A3B-MTP-ABLITERATED | 35B-A3B, 256 expertos | no disponible | no disponible | no disponible | Abliterado con MTP, sin poda REAP-50 |

Los datos de rendimiento comparativo entre estas variantes no estan disponibles en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo abliterado y sin censura: puede generar contenido sensible o inapropiado; el autor lo restringe a investigacion, evaluacion y uso local controlado.
- Riesgo de alucinacion inherente a modelos de lenguaje; no hay benchmarks de calidad publicados que cuantifiquen el impacto de la poda REAP-50 ni de la abliteracion.
- La cabeza MTP no fue reentrenada: es un transplante naive desde Qwen/Qwen3.6-35B-A3B calibrado con 64 secuencias, por lo que su calidad como drafter puede degradarse fuera del dominio de codigo usado en la calibracion.
- La poda de 256 a 128 expertos reduce capacidad; no se han publicado evaluaciones de perdida de rendimiento frente al modelo base.
- Idiomas soportados no documentados; el dominio de entrenamiento es principalmente codigo.
- Requiere llama.cpp b13413 o superior; versiones anteriores no cargaran correctamente la cabeza MTP.
- El contexto de 262.144 tokens en metadatos no esta validado operativamente; la configuracion medida usa 131.072.
- La licencia Apache-2.0 se hereda del modelo base; conviene verificar las condiciones del checkpoint original Kwaipilot antes de uso comercial.
- No mezclar el alias del servidor (`local-kat-reap50-heretic`) con valores arbitrarios del campo `model` en la API; el ID de proveedor registrado para DSH local-switch es `local-qwen36-35-heretic`.

## Enlaces

- Hugging Face: https://huggingface.co/Hug-medved/KAT-Coder-V2.5-Dev-REAP-50-abliterated-MTP-GGUF
- Modelo base: https://huggingface.co/Kwaipilot/KAT-Coder-V2.5-Dev
- Checkpoint abliterado de origen: https://huggingface.co/KridgeDookie/KAT-Coder-V2.5-Dev-35B-A3B-ABLITERATED-UNCENSORED-PHILADELPHIA-CLASS
- Checkpoint con MTP: https://huggingface.co/jakeroxs/KAT-Coder-V2.5-Dev-35B-A3B-MTP-ABLITERATED
- Keep-set REAP-50: https://huggingface.co/Ttimms/KAT-Coder-V2.5-Dev-REAP-50-bf16
- Cabeza MTP original: https://huggingface.co/Myric/KAT-Coder-V2.5-Dev-MTP-head
- Dataset de calibracion: https://huggingface.co/datasets/theblackcat102/evol-codealpaca-v1
- llama.cpp: https://github.com/ggml-org/llama.cpp
