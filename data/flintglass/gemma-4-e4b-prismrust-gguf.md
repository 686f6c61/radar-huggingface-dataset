# flintglass/Gemma-4-E4B-PrismRust-GGUF

## Resumen

Gemma-4-E4B-PrismRust-GGUF es una cuantizacion Q4_K_M en formato GGUF del modelo ajustado `flintglass/Gemma-4-E4B-PrismRust`, un fine-tuning mediante LoRA PEFT sobre `google/gemma-4-e4b-it` especializado en generacion y verificacion de codigo Rust. Lo publica el usuario de Hugging Face `flintglass` y esta pensado para ejecucion local con llama.cpp, Ollama y LM Studio, con un unico archivo de 5,30 GB.

El modelo parte de una arquitectura Gemma-4 con 7.463.013.674 parametros de pesos completos segun los metadatos del Hub y una ventana de contexto que el autor ejemplifica en 8192 tokens en el comando de inferencia. El ajuste se realizo sobre el corpus `flintglass/PrismRust-Hard-Corpus` y los tags del repositorio indican enfasis en `rustc`, borrow checker y programacion de sistemas con verificacion por compilador.

Su relevancia radica en la mejora medida frente al modelo base en una evaluacion propia con `rustc 1.84.0`: el checkpoint fusionado en BF16 pasa de un 8,60% a un 35,40% de Pass@1 en Rust, con una reduccion del 48,8% en tokens generados. La ficha debe leerse con cautela: el repositorio tiene 0 descargas, 1 like y la evaluacion es del propio autor, sin replicacion independiente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only de la familia Gemma-4 (heredada de `google/gemma-4-e4b-it`); detalles internos no disponibles |
| Parametros totales | 7.463.013.674 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible de forma explicita; el ejemplo de ejecucion usa `-c 8192` |
| Tipos de cuantizacion | Q4_K_M (unica publicada en este repositorio) |
| Idiomas soportados | ingles (`en`) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (`Gemma-4-E4B-PrismRust-Q4_K_M.gguf`, 5,30 GB) |

## Arquitectura y entrenamiento

El modelo es un fine-tuning de `google/gemma-4-e4b-it` mediante un adaptador PEFT LoRA publicado por separado en `flintglass/Gemma-4-E4B-PrismRust`. Este repositorio contiene unicamente la version cuantizada a Q4_K_M del checkpoint fusionado, lista para inferencia con llama.cpp y derivados. No se documenta en la informacion disponible el numero de tokens de entrenamiento, la composicion exacta del dataset ni si se aplicaron fases de RLHF o DPO.

El entrenamiento se apoya en `flintglass/PrismRust-Hard-Corpus`, un dataset orientado a tareas dificiles de Rust. Los tags del repositorio (`rustc`, `borrow-checker`, `compiler-verified`, `systems-programming`) indican que el objetivo del ajuste es que el modelo produzca codigo que compile sin warnings bajo `rustc 1.84.0` y pase tests visibles y ocultos. La evaluacion reportada por el autor compara el checkpoint fusionado en BF16 antes de cuantizar; no hay datos publicados sobre el rendimiento del archivo Q4_K_M mas alla de la estimacion generica del autor de que retiene entre el 98% y el 99% de la precision BF16.

## Capacidades

- Generacion de codigo Rust con enfasis en codigo que compila bajo `rustc 1.84.0` y en bibliotecas sin warnings con `-D warnings`.
- Razonamiento sobre el borrow checker y errores de propiedad/prestamo propios de Rust.
- Generacion de tests y resolucion de tareas de programacion de sistemas.
- Capacidad conversacional (tag `conversational` en el Hub).
- Compatibilidad con endpoints y con el ecosistema llama.cpp/Ollama.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Capacidades de agente y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: limitadas al ingles segun el campo `language` del repositorio.
- Modo thinking, vision o audio: no disponible en la informacion proporcionada.

## Casos de uso

- Generacion de bibliotecas Rust sin warnings: el modelo esta ajustado para producir codigo que pase `cargo build` con `-D warnings`, lo que lo hace util en pipelines donde los warnings se tratan como errores y se quiere reducir el ciclo de correccion manual.
- Asistente de refactorizacion con borrow checker: para tareas donde el compilador rechaza el codigo por problemas de propiedad o prestamos, el ajuste sobre el corpus PrismRust deberia reducir el numero de iteraciones de compilacion necesarias frente al modelo base.
- Generacion de tests unitarios en Rust: el modelo puede producir tests visibles y ocultos a partir de una firma o de una especificacion, aprovechando el entrenamiento sobre tareas con tests verificados por compilador.
- Ejecucion local en estaciones de desarrollo: al ser un GGUF Q4_K_M de 5,30 GB, cabe en GPUs de consumo y permite autocompletado o generacion de codigo sin enviar codigo propietario a servicios externos.
- Integracion en flujos con Ollama o LM Studio: el formato GGUF y los tags `ollama` y `llama-cpp` permiten desplegarlo como servidor local compatible con endpoints, util para prototipos de asistentes de codigo en equipo.
- Evaluacion comparativa de fine-tunings: el repositorio incluye una tabla de resultados frente al modelo base y a modelos frontera, lo que permite usarlo como referencia en estudios sobre especializacion de modelos pequenos en dominios tecnicos.
- Tareas de programacion de sistemas en ingles: dado que el modelo solo declara soporte de ingles, es adecuado para documentacion tecnica, comentarios y especificaciones en ese idioma, no para interfaces en castellano.

## Benchmarks y rendimiento

Resultados reportados por el autor sobre el checkpoint fusionado en BF16, antes de la cuantizacion Q4_K_M, con `rustc 1.84.0` y `n=500`:

| Modelo | All-Rust Pass@1 | Zero-Warn Lib (`-D warnings`) | Visible Tests | Hidden Tests | Avg Tokens |
|---|---:|---:|---:|---:|---:|
| `flintglass/Gemma-4-E4B-PrismRust` (ajustado) | 35,40% | 56,6% | 45,0% | 35,4% | 883,3 |
| `google/gemma-4-e4b-it` (base, misma evaluacion) | 8,60% | 17,0% | 11,4% | 8,6% | 1725,2 |
| Gemma-4-31B-IT (zero-shot) | 59,20% | 78,2% | 71,2% | 59,2% | 1093 |
| GPT-OSS-120B (zero-shot) | 53,20% | 70,2% | 64,8% | 53,2% | 1971 |
| Qwen3.8-27B (zero-shot) | 31,60% | 45,6% | 38,6% | 31,6% | 1488 |
| Qwen3.6-35B-A3B (zero-shot) | 30,00% | 51,0% | 42,0% | 30,0% | 1406 |
| DeepSeek-V3.2 (zero-shot) | 5,00% | 9,4% | 7,0% | 5,0% | 1970 |

El autor indica que Q4_K_M suele retener entre el 98% y el 99% de la precision BF16, pero no publica mediciones del archivo cuantizado. No hay resultados de MMLU, HumanEval, GSM8K ni otros benchmarks generales en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 5,3 GB para el archivo Q4_K_M, mas overhead de contexto KV; con `-c 8192` conviene reservar entre 6 y 8 GB.
- GPU recomendadas: cualquier GPU con 8 GB o mas de VRAM; modelos como RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070, RTX 4080 y RTX 4090 pueden ejecutarlo con comodidad. En A100 o H100 funciona pero esta sobredimensionado.
- Cabe en GPU de consumo: si, en tarjetas de 8 GB o mas; en GPUs de 6 GB puede requerir reducir el contexto o usar offload parcial a CPU.
- Opciones de despliegue: llama.cpp (`llama-cli`, `llama-server`), Ollama, LM Studio y cualquier runtime compatible con GGUF.
- Latencia y throughput estimados: no disponibles. El autor solo documenta un comando de ejemplo con temperatura 0.0 y contexto 8192.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento Rust (Pass@1) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Gemma-4-E4B-PrismRust-GGUF | 7,46 mil millones | no disponible | 35,40% (BF16 pre-cuantizacion) | apache-2.0 | GGUF en HF |
| `google/gemma-4-e4b-it` | no disponible | no disponible | 8,60% | no disponible | HF |
| Qwen3.8-27B | no disponible | no disponible | 31,60% | no disponible | no disponible |
| Qwen3.6-35B-A3B | no disponible | no disponible | 30,00% | no disponible | no disponible |
| Gemma-4-31B-IT | no disponible | no disponible | 59,20% | no disponible | HF |

La comparativa se limita a la metrica de Rust reportada por el autor; no hay datos de benchmarks generales que permitan comparar capacidades fuera del dominio de programacion en Rust.

## Limitaciones y advertencias

- Evaluacion no independiente: todos los resultados provienen del autor del modelo, con su propio dataset y arnes de evaluacion; el repositorio tiene 0 descargas y 1 like, lo que indica ausencia de validacion por la comunidad.
- Los benchmarks corresponden al checkpoint BF16 fusionado, no al archivo Q4_K_M publicado; la retencion del 98-99% es una estimacion del autor sin medicion publicada.
- Soporte de idiomas limitado al ingles: no hay evidencia de buen rendimiento en castellano ni en otros idiomas.
- Especializacion estrecha: el ajuste esta orientado a Rust y programacion de sistemas; el rendimiento en otras tareas de codigo o en conversacion general puede degradarse respecto al modelo base.
- Riesgo de alucinacion en APIs de Rust: como cualquier modelo de codigo, puede generar llamadas a funciones inexistentes o firmas incorrectas; la verificacion con `rustc` sigue siendo obligatoria.
- Contexto no documentado: no se especifica la ventana maxima real del modelo; el ejemplo usa 8192 tokens, pero no hay confirmacion de que ese sea el limite.
- Licencia: apache-2.0 en este repositorio, pero conviene verificar las condiciones de la licencia del modelo base `google/gemma-4-e4b-it` antes de uso comercial, ya que los terminos de Gemma pueden imponer restricciones adicionales.
- Fecha de creacion en el Hub: 2026-12-22; el modelo es muy reciente y no hay historial de mantenimiento ni issues resueltos.

## Enlaces

- Repositorio GGUF: https://huggingface.co/flintglass/Gemma-4-E4B-PrismRust-GGUF
- Adaptador LoRA: https://huggingface.co/flintglass/Gemma-4-E4B-PrismRust
- Dataset: https://huggingface.co/datasets/flintglass/PrismRust-Hard-Corpus
- Modelo base: https://huggingface.co/google/gemma-4-e4b-it
