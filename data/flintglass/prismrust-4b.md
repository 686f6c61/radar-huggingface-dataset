# flintglass/PrismRust-4B

## Resumen

PrismRust-4B es un adaptador LoRA (PEFT) para el modelo base Qwen/Qwen3.5-4B, desarrollado por el usuario flintglass, especializado en generacion de codigo Rust 2021 para programacion de sistemas. El adaptador se entrena sobre el corpus sintetico flintglass/PrismRust-Hard-Corpus y se valida ejecutando el codigo generado con rustc 1.84.0 real, aplicando `-D warnings`, `#![forbid(unsafe_code)]` y pruebas visibles y ocultas.

Su relevancia radica en el enfoque de verificacion en compilacion y ejecucion: el checkpoint se selecciona por rendimiento en validacion (Pass@1 en All-Rust de 24,33% en la epoca 1) y se evalua en un proceso limpio sobre un conjunto hard_test de 500 tareas. Frente al modelo base Qwen/Qwen3.5-4B, el adaptador mejora el Pass@1 en All-Rust de 1,80% a 20,80% (+19,00 puntos), reduce el promedio de tokens generados en un 40,9% y alcanza un 40,0% en compilacion de librerias sin warnings.

El adaptador esta publicado bajo licencia Apache-2.0, ocupa 0,2 GB en el repositorio y requiere cargar el modelo base Qwen/Qwen3.5-4B para su uso. Existe tambien una version GGUF Q4_K_M independiente (2,74 GB) para llama.cpp, Ollama y LM Studio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer Qwen/Qwen3.5-4B |
| Parametros totales | no disponible (adaptador de 0,2 GB; el modelo base Qwen/Qwen3.5-4B no detalla parametros en la informacion) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M (version GGUF independiente de 2,74 GB); el adaptador PEFT se distribuye en safetensors |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT); GGUF Q4_K_M en el repositorio flintglass/PrismRust-4B-GGUF |

## Arquitectura y entrenamiento

PrismRust-4B es un adaptador LoRA de bajo rango acoplado al modelo base Qwen/Qwen3.5-4B mediante la libreria PEFT. El entrenamiento se realiza sobre el corpus sintetico flintglass/PrismRust-Hard-Corpus, compuesto por tareas Apache-2.0 generadas con los modelos google/gemma-4-26b-a4b-it y openai/gpt-oss-120b. Cada tarea se filtra estrictamente mediante compilacion real con rustc 1.84.0 usando `--edition 2021 --crate-type lib -D warnings`, la restriccion `#![forbid(unsafe_code)]` y la ejecucion de baterias de pruebas multiples, limitandose al uso exclusivo de la biblioteca estandar (std).

La innovacion principal es el pipeline de verificacion en compilacion y ejecucion: el checkpoint se selecciona estrictamente por rendimiento en validacion (epoca 1, Val All-Rust Pass@1 = 24,33%) y se evalua en un proceso nuevo sobre el conjunto hard_test de 500 tareas. No se mencionan tecnicas de RLHF, DPO ni decodificacion especulativa en la informacion disponible.

## Capacidades

- Generacion de codigo Rust 2021 para programacion de sistemas, orientada a una unica crate y al uso exclusivo de la biblioteca estandar (std).
- Codigo conforme a `#![forbid(unsafe_code)]`, sin bloques unsafe.
- Compilacion limpia sin warnings bajo `-D warnings` en un 40,0% de los casos evaluados.
- Superacion de pruebas unitarias visibles (28,6%) y ocultas (20,8%) en el conjunto hard_test.
- Reduccion del promedio de tokens generados (750,8 frente a 1269,6 del modelo base, un 40,9% menos).
- Soporte de tool calling / function calling: no disponible en la informacion.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion.
- Capacidades multilingues: limitadas al ingles (en) segun la model card.
- Capacidades especiales: verificacion en compilacion y ejecucion con rustc 1.84.0; no se mencionan vision, audio ni modo de razonamiento explicito.

## Casos de uso

- Generacion de bibliotecas Rust seguras: el adaptador produce codigo de una sola crate con `#![forbid(unsafe_code)]` que compila con rustc 1.84.0 y `-D warnings`, adecuado para modulos de utilidades o componentes de sistemas que deban cumplir politicas estrictas de seguridad de memoria.
- Asistencia en pipelines de CI/CD para revision de codigo Rust: al reducir el promedio de tokens generados en un 40,9% respecto al modelo base, el adaptador es util como generador de parches o funciones candidatas que luego se validan con `cargo test` en el pipeline.
- Prototipado de algoritmos y estructuras de datos en Rust: el modelo genera implementaciones con pruebas visibles e ocultas, lo que permite obtener esqueletos de librerias con tests unitarios incluidos para validacion rapida.
- Educacion y formacion en Rust: el adaptador puede generar ejemplos de codigo conforme al borrow checker y a las reglas de propiedad, utiles como material didactico o para explicar patrones seguros sin unsafe.
- Generacion de pruebas unitarias para codigo Rust existente: el modelo produce baterias de tests con `--test` que pueden integrarse en proyectos que solo dependan de std.
- Despliegue local en entornos con recursos limitados: la version GGUF Q4_K_M de 2,74 GB permite ejecutar el especialista en llama.cpp, Ollama o LM Studio en equipos de consumo, sin necesidad de GPU de datacenter.
- Filtrado y validacion de codigo Rust generado por otros modelos: el adaptador puede servir como generador de referencia en tareas de evaluacion de compilacion limpia y ejecucion de tests.

## Benchmarks y rendimiento

Resultados publicados en la model card sobre el conjunto hard_test (n=500), evaluados con rustc 1.84.0:

| Modelo | All-Rust Pass@1 (n=500) | Zero-Warn Lib (-D warnings) | Visible Tests | Hidden Tests | Avg Tokens |
|---|---:|---:|---:|---:|---:|
| flintglass/PrismRust-4B (entrenado) | 20,80% (+19,00 pts) | 40,0% | 28,6% | 20,8% | 750,8 (+40,9% red.) |
| Qwen/Qwen3.5-4B (base, misma evaluacion) | 1,80% | 3,0% | 2,2% | 1,8% | 1269,6 |
| Gemma-4-31B-IT (zero-shot frontier) | 59,20% | 78,2% | 71,2% | 59,2% | 1093 |
| GPT-OSS-120B (zero-shot frontier) | 53,20% | 70,2% | 64,8% | 53,2% | 1971 |
| Qwen3.8-27B (zero-shot frontier) | 31,60% | 45,6% | 38,6% | 31,6% | 1488 |
| Qwen3.6-35B-A3B (zero-shot frontier) | 30,00% | 51,0% | 42,0% | 30,0% | 1406 |
| DeepSeek-V3.2 (zero-shot frontier) | 5,00% | 9,4% | 7,0% | 5,0% | 1970 |

En validacion, el checkpoint seleccionado (epoca 1) obtuvo un Val All-Rust Pass@1 de 24,33%.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el adaptador PEFT ocupa 0,2 GB y requiere cargar el modelo base Qwen/Qwen3.5-4B en bfloat16 (tamano de pesos del base no detallado en la informacion).
- Version GGUF Q4_K_M de 2,74 GB: puede ejecutarse en GPU de consumo con al menos 4 GB de VRAM libre, o en CPU mediante llama.cpp.
- GPU recomendadas: no se especifican en la informacion; por el tamano del modelo base (4B) y la cuantizacion Q4_K_M, es viable en RTX 3060, RTX 4060, RTX 4090 y GPUs de datacenter como A100 o H100.
- Cabe en GPU de consumo: si, en el rango de 4 a 8 GB de VRAM con la version Q4_K_M.
- Opciones de despliegue: transformers + peft (adaptador), llama.cpp, Ollama y LM Studio (version GGUF), vLLM y TGI no se mencionan en la informacion.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | All-Rust Pass@1 (n=500) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| flintglass/PrismRust-4B | Adaptador LoRA sobre Qwen3.5-4B | no disponible | 20,80% | apache-2.0 | Hugging Face (adaptador y GGUF) |
| Qwen/Qwen3.5-4B (base) | 4B (segun nombre) | no disponible | 1,80% | no disponible | Hugging Face |
| Gemma-4-31B-IT | 31B | no disponible | 59,20% | no disponible | no disponible |
| GPT-OSS-120B | 120B | no disponible | 53,20% | no disponible | no disponible |
| Qwen3.8-27B | 27B | no disponible | 31,60% | no disponible | no disponible |
| Qwen3.6-35B-A3B | 35B (MoE, 3B activos segun nombre) | no disponible | 30,00% | no disponible | no disponible |
| DeepSeek-V3.2 | no disponible | no disponible | 5,00% | no disponible | no disponible |

## Limitaciones y advertencias

- Entrenado exclusivamente con datos sinteticos generados por google/gemma-4-26b-a4b-it y openai/gpt-oss-120b; puede heredar sesgos y patrones de esos modelos.
- Especializado en Rust 2021 de una sola crate con la biblioteca estandar; los ecosistemas externos de Cargo (tokio, serde, axum) quedan fuera del alcance del especialista.
- Idioma limitado al ingles (en), lo que restringe la generacion de comentarios, documentacion y mensajes de error en otros idiomas.
- Riesgo de alucinacion en APIs de la biblioteca estandar y en detalles del borrow checker; el codigo debe validarse siempre con rustc y pruebas reales antes de usarse en produccion.
- El Pass@1 en All-Rust es del 20,80%, por debajo de modelos frontier zero-shot como Gemma-4-31B-IT (59,20%) o GPT-OSS-120B (53,20%); no es un sustituto de modelos de mayor tamano en tareas complejas.
- Licencia Apache-2.0 permisiva para uso comercial, pero el modelo base Qwen/Qwen3.5-4B tiene su propia licencia que debe verificarse por separado.
- El adaptador requiere cargar el modelo base Qwen/Qwen3.5-4B; no es un modelo autonomo en formato PEFT.
- No se dispone de informacion sobre contexto maximo, tool calling, agentes ni latencias, lo que limita la planificacion de despliegues en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/flintglass/PrismRust-4B
- Version GGUF Q4_K_M: https://huggingface.co/flintglass/PrismRust-4B-GGUF
- Corpus de entrenamiento: https://huggingface.co/datasets/flintglass/PrismRust-Hard-Corpus
