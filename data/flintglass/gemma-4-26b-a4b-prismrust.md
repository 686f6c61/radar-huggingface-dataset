# flintglass/Gemma-4-26B-A4B-PrismRust

## Resumen

Gemma-4-26B-A4B-PrismRust es un adaptador LoRA (PEFT) publicado por el usuario flintglass sobre el modelo base google/gemma-4-26b-a4b-it. Su proposito es especializar un modelo de proposito general en generacion de codigo Rust 2021 de sistemas, con enfasis en codigo seguro (sin bloques `unsafe`), compilable con `rustc 1.84.0` sin advertencias y verificado mediante ejecucion de tests. El adaptador se entrena sobre el corpus sintetico flintglass/PrismRust-Hard-Corpus y se distribuye bajo licencia Apache-2.0.

El modelo es relevante porque demuestra un flujo de especializacion estrecho y verificable: en lugar de ajustar por preferencias humanas, cada muestra de entrenamiento se filtra por compilacion real y ejecucion de tests visibles y ocultos. Segun la model card, el adaptador mejora al base en Pass@1 de Rust del 45,40% al 55,00% sobre un conjunto de evaluacion de 500 tareas, y reduce el numero medio de tokens generados en un 48,3% (de 1504,4 a 777,6). El repositorio ocupa 0,1 GB y contiene unicamente los pesos del adaptador, no el modelo completo.

Al tratarse de un adaptador PEFT sobre un modelo base de 26B con arquitectura MoE (denominacion A4B, con 4B de parametros activos segun la nomenclatura del base), su despliegue exige cargar primero el modelo base y aplicar el adaptador, o bien usar la version GGUF Q4_K_M publicada de forma independiente (16,80 GB).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre transformer MoE; modelo base google/gemma-4-26b-a4b-it |
| Parametros totales | No disponible para el adaptador; el modelo base se denomina 26B |
| Parametros activos | No disponible para el adaptador; el base se denomina A4B (4B activos) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Adaptador en safetensors (repo de 0,1 GB); version GGUF Q4_K_M publicada aparte (16,80 GB) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (PEFT LoRA); GGUF Q4_K_M en el repo Gemma-4-26B-A4B-PrismRust-GGUF |

## Arquitectura y entrenamiento

El artefacto es un adaptador LoRA de bajo rango que se aplica sobre el modelo base google/gemma-4-26b-a4b-it, un transformer con mezcla de expertos (MoE) segun la nomenclatura A4B del base. No se dispone de datos sobre el rango del LoRA, los modulos objetivo ni la configuracion de entrenamiento (learning rate, batch, epocas completas). La model card indica que el checkpoint se selecciono estrictamente sobre el conjunto de validacion (epoca 1, Val All-Rust Pass@1 = 53,67%) y se evaluo despues en un proceso nuevo sobre el conjunto held-out `hard_test` con n=500.

El entrenamiento se realizo sobre el corpus sintetico flintglass/PrismRust-Hard-Corpus, generado a partir de google/gemma-4-26b-a4b-it y openai/gpt-oss-120b. El filtrado de calidad es el elemento tecnico mas destacable: cada tarea se valida compilando con `rustc 1.84.0` en edicion 2021 con `--crate-type lib -D warnings`, con la restriccion `#![forbid(unsafe_code)]` y ejecutando binarios de test visibles y ocultos. Solo se usan bibliotecas de la libreria estandar (`std`). No se reporta el uso de RLHF, DPO ni tecnicas de decodificacion especulativa.

## Capacidades

- Generacion de codigo Rust 2021 de sistemas, orientada a crates unicos con la libreria estandar.
- Cumplimiento estricto de compilacion sin advertencias (`-D warnings`) y sin `unsafe` (`#![forbid(unsafe_code)]`).
- Razonamiento de codigo verificable mediante ejecucion de tests visibles y ocultos.
- Generacion de codigo mas concisa que el base: reduccion del 48,3% en tokens medios generados sobre el conjunto de evaluacion.
- Hereda las capacidades del modelo base google/gemma-4-26b-a4b-it (generacion de texto, razonamiento), aunque no se documentan en la model card.
- Soporte de tool calling, function calling, agentes o modo thinking: no disponible en la informacion proporcionada.
- Capacidades multilingues: el adaptador esta entrenado y etiquetado solo en ingles.
- Vision, audio u otras modalidades: no disponible en la informacion proporcionada.

## Casos de uso

- Generacion de bibliotecas Rust seguras: el adaptador produce crates de la libreria estandar que compilan sin advertencias y sin `unsafe`, lo que reduce la revision manual en componentes de sistemas con requisitos de seguridad de memoria.
- Asistencia en pipelines de CI para Rust: dado que el entrenamiento se filtro con `rustc 1.84.0 -D warnings`, es adecuado como generador de parches o funciones que deben superar compilacion estricta en integracion continua.
- Sintesis de codigo para tests unitarios: la reduccion del 48,3% en tokens generados abarata la generacion de funciones y tests en volumen, util en procesos de evaluacion o generacion masiva de fixtures.
- Prototipado de utilidades de linea de comandos y parsing: el alcance de crate unico con `std` cubre tareas de procesamiento de texto, ficheros y estructuras de datos sin dependencias externas.
- Educacion y revision de codigo Rust: el adaptador puede usarse para proponer implementaciones idiomáticas de Rust 2021 que evitan `unsafe`, utiles como referencia en formacion.
- Generacion de codigo en entornos con restricciones de dependencias: al estar especializado en `std`, encaja en proyectos donde no se pueden anadir crates de Cargo (entornos embebidos ligeros, sandboxes, auditorias de cadena de suministro).
- Evaluacion comparativa de especializacion: sirve como caso de estudio reproducible de ajuste LoRA verificado por compilador y ejecucion, con conjuntos de validacion y test documentados.

## Benchmarks y rendimiento

Resultados reportados en la model card sobre el conjunto held-out `hard_test` (n=500), evaluados con `rustc 1.84.0`:

| Modelo | All-Rust Pass@1 (n=500) | Zero-Warn Lib (-D warnings) | Visible Tests | Hidden Tests | Avg Tokens |
|---|---:|---:|---:|---:|---:|
| flintglass/Gemma-4-26B-A4B-PrismRust (entrenado) | 55,00% (+9,60 pts) | 67,2% | 62,6% | 55,0% | 777,6 (+48,3% red.) |
| google/gemma-4-26b-a4b-it (base, misma evaluacion) | 45,40% | 58,4% | 54,2% | 45,4% | 1504,4 |
| Gemma-4-31B-IT (frontier zero-shot) | 59,20% | 78,2% | 71,2% | 59,2% | 1093 |
| GPT-OSS-120B (frontier zero-shot) | 53,20% | 70,2% | 64,8% | 53,2% | 1971 |
| Qwen3.8-27B (frontier zero-shot) | 31,60% | 45,6% | 38,6% | 31,6% | 1488 |
| Qwen3.6-35B-A3B (frontier zero-shot) | 30,00% | 51,0% | 42,0% | 30,0% | 1406 |
| DeepSeek-V3.2 (frontier zero-shot) | 5,00% | 9,4% | 7,0% | 5,0% | 1970 |

En validacion (epoca 1) el adaptador alcanzo un Val All-Rust Pass@1 de 53,67%. No se han publicado resultados de benchmarks generales (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- El adaptador LoRA ocupa 0,1 GB, pero la inferencia exige cargar el modelo base google/gemma-4-26b-a4b-it en bfloat16, lo que requiere memoria muy superior a la del adaptador.
- VRAM estimada para el modelo base en bfloat16: no disponible en la informacion proporcionada; por el tamano nominal de 26B parametros, el requisito sera elevado y no cabe en GPUs de consumo sin cuantizacion.
- Version GGUF Q4_K_M: 16,80 GB, publicada en flintglass/Gemma-4-26B-A4B-PrismRust-GGUF; permite despliegue con llama.cpp, Ollama o LM Studio en equipos con suficiente memoria unificada o VRAM.
- GPUs recomendadas: no disponible en la informacion proporcionada.
- Cabe en GPU de consumo: no disponible de forma explicita; la version Q4_K_M de 16,80 GB requiere al menos esa cantidad de memoria, lo que queda fuera de GPUs de consumo con menos de 16 GB.
- Opciones de despliegue: transformers + peft (ejemplo de la model card con `PeftModel.from_pretrained`), llama.cpp, Ollama y LM Studio para la version GGUF.
- Latencia y throughput: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | All-Rust Pass@1 (n=500) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Gemma-4-26B-A4B-PrismRust | Adaptador LoRA sobre base 26B (A4B) | No disponible | 55,00% | Apache-2.0 | Adaptador PEFT y GGUF Q4_K_M |
| google/gemma-4-26b-a4b-it | 26B (A4B) | No disponible | 45,40% | No disponible en la informacion | Modelo base en Hugging Face |
| Gemma-4-31B-IT | 31B | No disponible | 59,20% | No disponible en la informacion | No disponible en la informacion |
| GPT-OSS-120B | 120B | No disponible | 53,20% | No disponible en la informacion | No disponible en la informacion |
| Qwen3.6-35B-A3B | 35B (A3B) | No disponible | 30,00% | No disponible en la informacion | No disponible en la informacion |

El adaptador supera al base en 9,60 puntos de Pass@1 y reduce el consumo de tokens a la mitad, pero queda por debajo de Gemma-4-31B-IT en Pass@1 (55,00% frente a 59,20%) y en porcentaje de compilacion sin advertencias (67,2% frente a 78,2%).

## Limitaciones y advertencias

- Alcance restringido: solo cubre crates unicos con la libreria estandar de Rust 2021; los ecosistemas de Cargo como tokio, serde o axum quedan fuera del alcance del especialista.
- Datos de entrenamiento sinteticos: el corpus se genero con google/gemma-4-26b-a4b-it y openai/gpt-oss-120b, por lo que puede heredar sesgos y errores de esos modelos.
- Idioma: etiquetado solo en ingles; el rendimiento en castellano u otros idiomas no esta documentado.
- Riesgo de alucinacion: no se reportan tasas de alucinacion; la verificacion por compilador y tests reduce el riesgo de codigo invalido, pero no lo elimina en tareas fuera del dominio entrenado.
- Licencia: Apache-2.0 para el adaptador, pero el uso comercial depende tambien de los terminos del modelo base google/gemma-4-26b-a4b-it, no detallados en la informacion disponible.
- Repositorio sin traccion: 0 descargas y 0 likes en el momento de la consulta, sin pipeline declarado; no hay evidencia externa de uso en produccion.
- La evaluacion se limita a un unico conjunto held-out (n=500) y a una seleccion de checkpoint en la epoca 1; no hay datos de varianza ni de evaluaciones independientes.
- No se documentan longitudes de contexto, requisitos de hardware ni latencias, lo que dificulta planificar su despliegue en produccion.

## Enlaces

- Repositorio Hugging Face del adaptador: https://huggingface.co/flintglass/Gemma-4-26B-A4B-PrismRust
- Version GGUF Q4_K_M: https://huggingface.co/flintglass/Gemma-4-26B-A4B-PrismRust-GGUF
- Dataset de entrenamiento: https://huggingface.co/datasets/flintglass/PrismRust-Hard-Corpus
- Modelo base: https://huggingface.co/google/gemma-4-26b-a4b-it
