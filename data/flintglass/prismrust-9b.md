# flintglass/PrismRust-9B

## Resumen

PrismRust-9B es un adaptador LoRA (PEFT) publicado por el usuario flintglass que especializa el modelo base Qwen/Qwen3.5-9B en generacion de codigo Rust 2021 seguro para programacion de sistemas. El adaptador se entrena sobre el corpus sintetico `flintglass/PrismRust-Hard-Corpus` y se valida ejecutando el codigo generado con `rustc 1.84.0` en modo `--edition 2021 --crate-type lib -D warnings` con `#![forbid(unsafe_code)]` y baterias de tests visibles y ocultos.

Su relevancia radica en el salto medido frente al modelo base en una evaluacion identica: Pass@1 en Rust pasa de 1,60% a 27,00% (+25,40 puntos), con una reduccion del 48,3% en tokens generados (673,6 frente a 1304,0 de media). Es un ejemplo de especializacion vertical mediante LoRA sobre un modelo de 9B, con verificación por compilador y ejecucion como criterio de seleccion de checkpoint.

El repositorio ocupa 0,2 GB (solo pesos del adaptador, no el modelo base completo) y se distribuye bajo licencia Apache-2.0. Existe una version GGUF cuantizada Q4_K_M de 5,68 GB publicada en `flintglass/PrismRust-9B-GGUF`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (adaptador LoRA sobre Qwen/Qwen3.5-9B) |
| Parametros totales | no disponible (adaptador PEFT de 0,2 GB; el modelo base Qwen3.5-9B tiene 9B) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF Q4_K_M (version publicada aparte, 5,68 GB) |
| Idiomas soportados | en |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (PEFT/LoRA); GGUF en el repositorio -GGUF |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA (library_name: peft) montado sobre Qwen/Qwen3.5-9B. No se publican detalles del rango del adaptador, los modulos objetivo ni los hiperparametros de entrenamiento. El corpus de entrenamiento es `flintglass/PrismRust-Hard-Corpus`, compuesto por tareas sinteticas Apache-2.0 generadas con `google/gemma-4-26b-a4b-it` y `openai/gpt-oss-120b`, filtradas estrictamente mediante compilacion con `rustc 1.84.0` (`-D warnings`, `#![forbid(unsafe_code)]`) y ejecucion de multiples tests usando solo la biblioteca estandar (`std`).

La seleccion de checkpoint se hizo estrictamente sobre el conjunto de validacion: Epoch 1, con Val All-Rust Pass@1 de 30,67%. La evaluacion final se realizo en un proceso nuevo sobre el conjunto retenido `hard_test` (n=500). No se menciona uso de RLHF, DPO ni otras tecnicas de alineacion. La innovacion principal es el filtrado por verificacion de compilador y ejecucion de tests como criterio de calidad del dataset y de seleccion del checkpoint, en lugar de metricas de similitud textual.

## Capacidades

- Generacion de codigo Rust 2021 seguro para programacion de sistemas (crates de biblioteca con `std`).
- Cumplimiento de `#![forbid(unsafe_code)]` y compilacion limpia con `-D warnings` en el 46,0% de los casos evaluados.
- Generacion de codigo que pasa tests visibles (36,4%) y tests ocultos (27,0%) en el conjunto `hard_test`.
- Reduccion del 48,3% en tokens generados respecto al modelo base en la misma evaluacion.
- Especializacion en codigo de una sola crate con biblioteca estandar; no cubre ecosistemas externos de Cargo.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: solo ingles (`en`).
- Capacidades especiales (modo thinking, vision, audio): no disponible.

## Casos de uso

- Generacion de bibliotecas Rust sin dependencias externas: el modelo produce codigo de una sola crate usando solo `std`, compilable con `rustc 1.84.0` y `#![forbid(unsafe_code)]`, adecuado para modulos de utilidades, parsers o estructuras de datos que no requieren el ecosistema de Cargo.
- Asistente de codigo en editores para Rust de sistemas: al reducir un 48,3% los tokens generados frente al base, encaja en flujos interactivos donde la latencia y el coste por sugerencia importan, con la ventaja de que el codigo tiende a compilar sin warnings.
- Generacion de tests unitarios Rust: el modelo se entrena y evalua con baterias de tests visibles y ocultos, por lo que puede generar funciones acompanadas de sus pruebas `#[test]` dentro de la misma crate.
- Refactorizacion de codigo unsafe a codigo seguro: dado el filtrado con `#![forbid(unsafe_code)]`, es util para proponer reescrituras que eliminen bloques `unsafe` en modulos existentes.
- Prototipado de algoritmos y estructuras de datos en Rust: para tareas de entrevista tecnica, ejercicios de algoritmia o implementaciones de referencia donde no se necesita acceso a crates externos.
- Evaluacion comparativa de especializacion LoRA: como referencia reproducible para investigadores que quieran medir el efecto de un adaptador entrenado con verificacion por compilador frente al modelo base, usando el mismo protocolo de evaluacion publicado.
- Integracion en pipelines de generacion de codigo con validacion automatica: el modelo puede colocarse en un bucle donde cada salida se compila con `rustc` y se ejecutan tests, descartando las generaciones que no pasan, aprovechando que el 46,0% de las salidas compilan sin warnings.

## Benchmarks y rendimiento

Evaluacion con `rustc 1.84.0` y ejecucion de tests en vivo sobre `hard_test` (n=500):

| Modelo | All-Rust Pass@1 (n=500) | Lib sin warnings (-D warnings) | Tests visibles | Tests ocultos | Tokens medios |
|---|---:|---:|---:|---:|---:|
| flintglass/PrismRust-9B (entrenado) | 27,00% | 46,0% | 36,4% | 27,0% | 673,6 |
| Qwen/Qwen3.5-9B (base, misma evaluacion) | 1,60% | 3,8% | 2,2% | 1,6% | 1304,0 |
| Gemma-4-31B-IT (zero-shot) | 59,20% | 78,2% | 71,2% | 59,2% | 1093 |
| GPT-OSS-120B (zero-shot) | 53,20% | 70,2% | 64,8% | 53,2% | 1971 |
| Qwen3.8-27B (zero-shot) | 31,60% | 45,6% | 38,6% | 31,6% | 1488 |
| Qwen3.6-35B-A3B (zero-shot) | 30,00% | 51,0% | 42,0% | 30,0% | 1406 |
| DeepSeek-V3.2 (zero-shot) | 5,00% | 9,4% | 7,0% | 5,0% | 1970 |

Dato adicional: Val All-Rust Pass@1 en Epoch 1 = 30,67% sobre el conjunto de validacion.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16 (modelo base 9B + adaptador): aproximadamente 18-20 GB, segun el peso del modelo base Qwen3.5-9B (no se publica el desglose exacto).
- Version GGUF Q4_K_M: 5,68 GB de pesos, apta para GPU de consumo con 8 GB o mas de VRAM.
- GPU recomendadas: A100, H100 o L40S para bf16 en produccion; RTX 4090 (24 GB) para bf16 en una sola GPU; RTX 3060/4060 Ti (8-16 GB) solo con la version GGUF Q4_K_M.
- Cabe en GPU de consumo unicamente en cuantizacion GGUF Q4_K_M; en bf16 requiere GPU de 24 GB o mas.
- Opciones de despliegue: `transformers` + `peft` para el adaptador; `llama.cpp`, Ollama y LM Studio para la version GGUF Q4_K_M. No se menciona soporte especifico de vLLM o TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | All-Rust Pass@1 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| flintglass/PrismRust-9B | 9B (base) + LoRA | no disponible | 27,00% | apache-2.0 | adaptador PEFT + GGUF Q4_K_M |
| Qwen/Qwen3.5-9B (base) | 9B | no disponible | 1,60% | no disponible en la informacion | Hugging Face |
| Qwen3.8-27B | 27B | no disponible | 31,60% | no disponible en la informacion | zero-shot |
| Qwen3.6-35B-A3B | 35B (MoE, 3B activos) | no disponible | 30,00% | no disponible en la informacion | zero-shot |
| Gemma-4-31B-IT | 31B | no disponible | 59,20% | no disponible en la informacion | zero-shot |

## Limitaciones y advertencias

- Entrenado sobre datos sinteticos generados por `google/gemma-4-26b-a4b-it` y `openai/gpt-oss-120b`; los sesgos de esos modelos pueden heredarse.
- Especializado en Rust 2021 de una sola crate con biblioteca estandar; los ecosistemas externos de Cargo (`tokio`, `serde`, `axum`) quedan fuera del alcance declarado.
- Solo soporta ingles; no se garantiza calidad en prompts en otros idiomas.
- Tasa de compilacion limpia del 46,0% y de paso de tests ocultos del 27,0%: mas de la mitad de las generaciones no compilan sin warnings, por lo que se recomienda validacion automatica con `rustc` antes de usar el codigo en produccion.
- Riesgo de alucinacion en APIs de la biblioteca estandar y en firmas de funciones no vistas durante el entrenamiento; no se publican evaluaciones de fidelidad fuera del dominio Rust.
- No se publican datos sobre tool calling, function calling ni capacidades de agente.
- Licencia Apache-2.0 en el adaptador y el corpus; el modelo base Qwen/Qwen3.5-9B tiene su propia licencia que debe verificarse antes de uso comercial.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: no hay evidencia de uso en produccion por terceros.
- Longitud de contexto no disponible; no se puede asumir la del modelo base sin verificarla en su model card.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/flintglass/PrismRust-9B
- Version GGUF Q4_K_M: https://huggingface.co/flintglass/PrismRust-9B-GGUF
- Dataset de entrenamiento: https://huggingface.co/datasets/flintglass/PrismRust-Hard-Corpus
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
