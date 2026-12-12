# MubitLabs/Mubit-Code-LoopCoder-V2-7.6B

## Resumen

Mubit-Code-LoopCoder-V2-7.6B es un modelo de generacion de codigo en ingles especializado en Rust y edicion de codigo en Python, desarrollado por MubitLabs mediante una tecnica que el autor denomina "weight-space programming" (programacion en el espacio de pesos) aplicada sobre el modelo base Multilingual-Multimodal-NLP/LoopCoder-V2. El modelo conserva la arquitectura Parallel Loop Transformer del base, con 14 capas compartidas ejecutadas en 2 bucles paralelos, y un total de 7.615.749.680 parametros (aproximadamente 7.6B) en formato BF16.

El modelo resuelve el problema de la baja tasa de compilacion y de paso de tests en generacion de codigo Rust: sobre el conjunto de evaluacion retenido SYSUSELab/RustEvo2 (n=80), duplica con creces el `pass@1` de `cargo test` respecto al base, pasando de 16,25% a 38,75%, y alcanza 42,50% con una ronda de reparacion guiada por el compilador. Tambien mejora la tasa de limpieza de `cargo clippy -- -D warnings` de 8,75% a 27,50% y la validez sintactica AST en edicion de Python (nuprl/CanItEdit) de 50,48% a 57,14%.

Es relevante porque demuestra una via de especializacion de modelos open weight sin reentrenamiento completo, manteniendo paridad de inferencia con la arquitectura original (2 bucles) y publicando el checkpoint como tres shards estandar de safetensors que cargan con `trust_remote_code=False`. La licencia es Apache-2.0 y los datos de entrenamiento y evaluacion son exclusivamente conjuntos open source permisivos (RustEvo2 Apache-2.0, EditPackFT MIT, CanItEdit MIT).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Parallel Loop Transformer (PLT), transformer con 14 capas compartidas ejecutadas en 2 bucles paralelos |
| Parametros totales | 7.615.749.680 (aproximadamente 7,6B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (el checkpoint publicado esta en BF16) |
| Idiomas soportados | ingles y codigo (en, code) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (3 shards BF16), mas modulos de modelado empaquetados en `vendored_loop_coder_v2/` |

## Arquitectura y entrenamiento

La arquitectura es un Parallel Loop Transformer con 14 capas compartidas que se ejecutan en 2 bucles paralelos, implementada en la clase `IQuestPLTCoderForCausalLM` con configuracion `IQuestPLTCoderConfig` y tokenizador `IQuestCoderTokenizer`. El modelo parte del checkpoint Multilingual-Multimodal-NLP/LoopCoder-V2 (Apache-2.0) y se obtiene mediante "weight-space programming", una tecnica de Mubit que compila habilidades de dominio y politicas directamente en los pesos del modelo, con la afirmacion del autor de un olvido catastrofico matematicamente acotado (zero forgetting). El resultado se publica como un checkpoint BF16 fusionado y autonomo, con `hooks_required=0` y sin necesidad de codigo remoto.

Los datos de entrenamiento no se detallan en la informacion proporcionada (no se indica numero de tokens ni composicion exacta del dataset), pero la model card declara que el modelo se construyo y evaluo exclusivamente con conjuntos open source permisivos: SYSUSELab/RustEvo2 (Apache-2.0) para Rust, y nuprl/EditPackFT (MIT) y nuprl/CanItEdit (MIT) para edicion de codigo en Python. No se menciona el uso de RLHF ni DPO. Como innovacion tecnica destacable, la model card verifica la paridad de inferencia del bucle doble: la perdida con 1 bucle es 3,2388 y con 2 bucles es 1,6816, con similitud coseno de PLTCache de 0,999942 y coincidencia exacta top-1. El modelo requiere llamar a `reset_rope_parameters()` tras la carga.

## Capacidades

- Generacion de codigo en Rust con foco en que compile (`cargo check`), pase `cargo test` y quede limpio ante `cargo clippy -- -D warnings`.
- Edicion de codigo en Python con preservacion de validez sintactica (AST).
- Generacion de texto y conversacion de tipo text-generation (pipeline_tag: text-generation).
- Razonamiento de codigo multi-turno limitado: la model card reporta resultados con una ronda de reparacion guiada por el compilador (1-turn compiler repair).
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: limitadas a ingles y codigo; no se declaran otros idiomas naturales.
- Capacidades especiales: modo thinking, vision o audio no disponibles en la informacion proporcionada.

## Casos de uso

- Generacion de funciones y modulos Rust en produccion: el modelo esta optimizado para producir codigo que pase `cargo check` (47,50% en un intento sobre RustEvo2) y `cargo test` (38,75% en un intento), lo que lo hace adecuado como primer generador en un pipeline de CI donde un humano o un agente revisa y repara.
- Reparacion automatica de errores de compilacion en Rust: con una ronda de reparacion guiada por el compilador eleva el `pass@1` de `cargo test` a 42,50%, por lo que encaja en bucles de "generar, compilar, reparar" dentro de un sistema de agentes.
- Aseguramiento de calidad de codigo Rust: la mejora de la tasa de limpieza de `cargo clippy -- -D warnings` de 8,75% a 27,50% permite usarlo como asistente de linting y refactorizacion previo a la revision humana.
- Edicion de codigo Python asistida: sobre CanItEdit alcanza 21,90% de `pass@1` y 57,14% de validez sintactica AST, util para tareas de modificacion acotada de funciones existentes con verificacion de tests.
- Asistente de programacion en IDE para Rust y Python: al cargarse con `trust_remote_code=False` y pesos safetensors estandar, se integra en servidores de inferencia de la libreria transformers sin dependencias de codigo remoto.
- Evaluacion comparativa de tecnicas de especializacion: sirve como referencia reproducible (con `benchmark_summary.json` y `sha256_manifest.json`) para medir el efecto de la programacion en el espacio de pesos frente al modelo base.
- Investigacion sobre arquitecturas de bucles paralelos: la paridad verificada de 1 bucle frente a 2 bucles permite estudiar el efecto del computo recurrente en tareas de codigo.

## Benchmarks y rendimiento

Resultados publicados en la model card, evaluados en NVIDIA L4 24GB en BF16.

| Benchmark | Metrica | Base (LoopCoder-V2) | Mubit-Code-LoopCoder-V2-7.6B | Delta |
|---|---|---|---|---|
| SYSUSELab/RustEvo2 retenido (n=80, 2 bucles) | `cargo check` compilacion 1 intento | 22,50% | 47,50% | +25,00 pp |
| SYSUSELab/RustEvo2 retenido (n=80, 2 bucles) | `cargo clippy -- -D warnings` limpio 1 intento | 8,75% | 27,50% | +18,75 pp |
| SYSUSELab/RustEvo2 retenido (n=80, 2 bucles) | `cargo test` ejecucion `pass@1` 1 intento | 16,25% | 38,75% | +22,50 pp |
| SYSUSELab/RustEvo2 retenido (n=80, 2 bucles) | `cargo test` `pass@1` con 1 ronda de reparacion | 18,75% | 42,50% | +23,75 pp |
| RustEvo2 ablacion 1 bucle (n=20) | `cargo test` `pass@1` 1 bucle | 0,00% | 0,00% | 0,00 pp |
| nuprl/CanItEdit (n=105, Python, 2 bucles) | `pass@1` ejecucion (tests en sandbox) | 20,00% (21/105) | 21,90% (23/105) | +1,90 pp |
| nuprl/CanItEdit (n=105, Python, 2 bucles) | Validez sintactica AST Python | 50,48% | 57,14% | +6,66 pp |

No se han publicado resultados de benchmarks estandar como MMLU, HumanEval o GSM8K en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 15,3 GB solo para pesos (tamano del repo), mas memoria para cache KV y activaciones; se recomienda al menos 24 GB en BF16.
- GPU recomendadas: NVIDIA L4 24GB (configuracion usada en la evaluacion publicada), A100, H100 para mayor throughput.
- Cabe en GPU de consumo: si, en tarjetas con 24 GB o mas (por ejemplo RTX 3090 o RTX 4090) en BF16; con cuantizacion a 8 o 4 bits cabria en GPUs de 16 GB o menos, aunque el autor no publica cuantizaciones.
- Opciones de despliegue: libreria transformers con los modulos empaquetados en `vendored_loop_coder_v2/` y `trust_remote_code=False`; no se confirma soporte de vLLM, llama.cpp, Ollama o TGI en la informacion disponible.
- Latencia y throughput: no disponibles; la model card solo indica que la evaluacion se realizo en una NVIDIA L4 24GB en BF16.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento RustEvo2 `cargo test` `pass@1` | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Mubit-Code-LoopCoder-V2-7.6B | 7,6B | no disponible | 38,75% (42,50% con reparacion) | Apache-2.0 | Hugging Face |
| Multilingual-Multimodal-NLP/LoopCoder-V2 (base) | no disponible | no disponible | 16,25% (18,75% con reparacion) | Apache-2.0 | Hugging Face |
| Otros modelos de codigo de tamano similar | no disponible | no disponible | no disponible | no disponible | no disponible |

La informacion proporcionada solo permite comparar con el modelo base del que deriva; no se aportan datos de otros modelos comparables de la misma categoria.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan en la informacion proporcionada; al entrenarse solo con datos de codigo open source, puede heredar sesgos de estilo y de practicas de programacion de esos conjuntos.
- Riesgo de alucinacion: las tasas de `pass@1` en RustEvo2 (38,75% sin reparacion) implican que la mayoria de las generaciones no pasan los tests en un solo intento; no debe usarse sin verificacion automatica en produccion.
- Limitaciones de contexto e idioma: la longitud de contexto no esta publicada y el modelo solo declara ingles y codigo; no se garantiza calidad en otros idiomas naturales.
- Restricciones de licencia: Apache-2.0 permite uso comercial con atribucion; el modelo base tambien es Apache-2.0. Los datos de entrenamiento y evaluacion son permisivos (RustEvo2 Apache-2.0, EditPackFT MIT, CanItEdit MIT), lo que reduce el riesgo legal.
- Caveats de produccion: requiere llamar a `reset_rope_parameters()` tras la carga; el checkpoint depende de los modulos empaquetados en `vendored_loop_coder_v2/` (no de codigo remoto) y no se confirma compatibilidad con motores de inferencia de alto rendimiento como vLLM o TGI. Las cifras de evaluacion proceden de conjuntos pequenos (n=80 y n=105) y de una unica GPU (L4), por lo que la varianza estadistica es alta.
- El modelo no publica cuantizaciones oficiales ni datos de contexto, lo que dificulta planificar despliegues en GPUs de consumo con poca VRAM.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/MubitLabs/Mubit-Code-LoopCoder-V2-7.6B
- Modelo base: https://huggingface.co/Multilingual-Multimodal-NLP/LoopCoder-V2
- Plataforma Mubit (beta): https://beta.mubit.ai
- Resumen de benchmarks: `benchmark_summary.json` (en el repositorio del modelo)
- Manifiesto de checksums: `sha256_manifest.json` (en el repositorio del modelo)
- Licencia: `LICENSE` (Apache-2.0, en el repositorio del modelo)
- Dataset RustEvo2: SYSUSELab/RustEvo2 (Apache-2.0)
- Dataset EditPackFT: nuprl/EditPackFT (MIT)
- Dataset CanItEdit: nuprl/CanItEdit (MIT)
