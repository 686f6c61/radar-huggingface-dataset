# flintglass/Gemma-4-E4B-PrismSystems-GGUF

## Resumen

Gemma-4-E4B-PrismSystems-GGUF es la version cuantizada en formato GGUF (Q4_K_M) del ajuste fino `flintglass/Gemma-4-E4B-PrismSystems`, un LoRA PEFT entrenado sobre `google/gemma-4-e4b-it` por el usuario flintglass. El modelo se presenta como un especialista en generacion de codigo de sistemas y backend en cuatro lenguajes (Go, Rust, TypeScript y Python FastAPI), con enfasis en codigo que compila y pasa pruebas reales verificadas por los compiladores oficiales de cada lenguaje.

El ajuste se realizo sobre 10.000 tareas verificadas por compilador en vivo, empleando corpus sinteticos Apache-2.0 generados con profesores como `google/gemma-4-26b-a4b-it` y `openai/gpt-oss-120b`. El modelo base declara 7.463.013.674 parametros totales y el repositorio GGUF ocupa 5,3 GB. La relevancia actual radica en su enfoque de evaluacion estricta con compiladores reales (go vet, go test -race, rustc -D warnings, tsc --strict, TestClient de FastAPI), que reporta una mejora de +40,26 puntos en Pass@1 macro respecto al modelo base.

La licencia es Apache-2.0 y el formato de pesos es GGUF Q4_K_M, orientado a ejecucion con llama.cpp y Ollama.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base: google/gemma-4-e4b-it) |
| Parametros totales | 7.463.013.674 (metadatos del Hub) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M (unica publicada en este repo) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

El repositorio contiene una cuantizacion Q4_K_M de 4,94 GB (5,3 GB de tamano total del repo) del adaptador LoRA `flintglass/Gemma-4-E4B-PrismSystems`, aplicado sobre el modelo base `google/gemma-4-e4b-it`. La arquitectura subyacente corresponde a la del modelo base Gemma-4-E4B, cuyos detalles concretos (transformer, atencion, contexto) no se detallan en la informacion disponible.

El ajuste fino se realizo sobre 10.000 tareas verificadas por compilador en vivo, distribuidas en cuatro corpus Apache-2.0: `PrismGo-Hard-Corpus` (Go 1.23.4, verificacion con `go vet` y `go test -race`), `PrismRust-Hard-Corpus` (Rust 1.84.0, `rustc --edition 2021 -D warnings --test` con `#![forbid(unsafe_code)]`), `PrismTS-Hard-Corpus` (TypeScript 5.7.2 con `tsc --strict --noUncheckedIndexedAccess --noImplicitOverride` y Node.js v22.12.0 `--test`) y `PrismFastAPI-Hard-Corpus` (Python FastAPI con `TestClient(create_app())`, Pydantic v2 y pruebas HTTP ocultas). Los datos sinteticos fueron generados por profesores Apache-2.0 (`google/gemma-4-26b-a4b-it`, `openai/gpt-oss-120b`). La seleccion de checkpoint se hizo exclusivamente sobre validacion (`best_epoch=1`), sin regresiones reportadas en los cuatro compiladores.

## Capacidades

- Generacion de codigo en Go 1.23.4 con verificacion de concurrencia y race detector (`go vet`, `go test -race`).
- Generacion de codigo en Rust 1.84.0 con edicion 2021, `-D warnings` y `#![forbid(unsafe_code)]`.
- Generacion de codigo en TypeScript 5.7.2 con modo estricto (`--strict`, `--noUncheckedIndexedAccess`, `--noImplicitOverride`) y pruebas con Node.js 22.
- Generacion de APIs Python FastAPI con Pydantic v2 y pruebas con `TestClient`.
- Reduccion del numero de tokens generados: media de 903,7 tokens frente a 1715,4 del modelo base (reduccion del 47,3%).
- Capacidad conversacional (etiqueta `conversational` en el Hub).
- Compatibilidad con endpoints (etiqueta `endpoints_compatible`).
- No se documentan capacidades de tool calling, agentes, vision, audio ni modo de razonamiento extendido en la informacion disponible.

## Casos de uso

- Generacion de servicios Go concurrentes: el modelo puede producir worker pools con cancelacion de contexto y sincronizacion verificada por `go test -race`, util en equipos que necesitan codigo seguro frente a condiciones de carrera.
- Escritura de modulos Rust sin `unsafe`: adecuado para bibliotecas o componentes donde se exige `#![forbid(unsafe_code)]` y compilacion sin avisos (`-D warnings`).
- Desarrollo de APIs FastAPI con validacion Pydantic v2: el modelo genera endpoints y modelos de datos verificables mediante `TestClient`, apropiado para prototipado rapido de backends Python.
- Generacion de codigo TypeScript estricto: util en proyectos con `--strict` y `--noUncheckedIndexedAccess` activados, donde el codigo debe pasar `tsc` y pruebas de Node 22.
- Asistencia en pipelines de CI/CD: el modelo puede integrarse en revisiones automatizadas que ejecutan compiladores y pruebas para validar sugerencias antes de fusionarlas.
- Formacion y evaluacion de modelos: los corpus y la metodologia de verificacion por compilador sirven como referencia para construir benchmarks de codigo verificable.
- Despliegue local en entornos con recursos limitados: la cuantizacion Q4_K_M permite ejecucion en llama.cpp u Ollama sin GPU de gran capacidad.

## Benchmarks y rendimiento

Resultados held-out reportados por el autor (n=800, comparacion identica base frente a ajustado):

| Lenguaje / Oráculo | Corpus fuente | n | Base Pass@1 | PrismSystems Pass@1 | Delta | Tokens medios |
|---|---|---:|---:|---:|---:|---:|
| Go 1.23.4 (`go vet` + `go test -race`) | PrismGo-Hard-Corpus | 200 | 32,00% | 79,00% | +47,00 pts | 1793,7 -> 794,0 |
| Rust 1.84.0 (`rustc -D warnings` + `forbid(unsafe_code)`) | PrismRust-Hard-Corpus | 200 | 7,00% | 35,50% | +28,50 pts | 1722,3 -> 908,0 |
| TypeScript 5.7.2 (`tsc --strict` + Node 22 `--test`) | PrismTS-Hard-Corpus | 200 | 7,50% | 54,00% | +46,50 pts | 1715,0 -> 1003,0 |
| Python FastAPI (`TestClient` + Pydantic v2) | PrismFastAPI-Hard-Corpus | 200 | 37,00% | 76,00% | +39,00 pts | 1630,6 -> 909,8 |

Macro Pass@1 en cuatro lenguajes: 20,87% (base) -> 61,13% (ajustado), +40,26 puntos. Reduccion media de tokens: 1715,4 -> 903,7 (+47,3%). No se publican resultados de benchmarks estandar como MMLU, HumanEval o GSM8K en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 5 GB para la cuantizacion Q4_K_M (4,94 GB de pesos), mas overhead de contexto y runtime.
- GPU recomendadas: no especificadas por el autor; por tamano, cabe en GPUs consumer con 8 GB o mas (por ejemplo RTX 3060 8 GB, RTX 4060, RTX 4070) y en GPUs de datacenter como A100 o H100.
- Cabe en GPU consumer: si, con cuantizacion Q4_K_M y al menos 8 GB de VRAM.
- Opciones de despliegue: llama.cpp (`llama-cli -hf ...`) y Ollama (`ollama run hf.co/...`), segun la model card.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| flintglass/Gemma-4-E4B-PrismSystems-GGUF | 7.463.013.674 | no disponible | Pass@1 macro 61,13% en 4 lenguajes (verificacion por compilador) | Apache-2.0 | GGUF Q4_K_M en Hugging Face |
| google/gemma-4-e4b-it (base) | no disponible | no disponible | Pass@1 macro 20,87% en el mismo benchmark | no disponible en la informacion | Hugging Face |
| openai/gpt-oss-120b (profesor) | no disponible | no disponible | no disponible | no disponible en la informacion | Hugging Face |
| google/gemma-4-26b-a4b-it (profesor) | no disponible | no disponible | no disponible | no disponible en la informacion | Hugging Face |

No se dispone de datos de contexto, rendimiento estandar ni licencia de los modelos comparables en la informacion proporcionada, salvo el modelo base y los profesores citados en la model card.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la informacion disponible.
- Riesgo de alucinacion: no evaluado de forma explicita; el modelo genera codigo y puede producir APIs o comportamientos inexistentes, aunque la verificacion por compilador reduce el riesgo en los lenguajes cubiertos.
- Limitaciones de contexto o idioma: la longitud de contexto y los idiomas soportados no estan disponibles.
- Alcance del benchmark: la evaluacion cubre tareas autocontenidas de un solo modulo por lenguaje; monorepos multi-crate o multi-paquete y servicios de red externos quedan fuera del alcance.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero los datos de entrenamiento son sinteticos generados por profesores Apache-2.0; conviene revisar las condiciones de los modelos profesores.
- Caveat para produccion: el modelo es un ajuste especializado en cuatro lenguajes; su rendimiento fuera de ese dominio no esta documentado. La cuantizacion Q4_K_M introduce perdida de precision respecto al adaptador original.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica ausencia de validacion comunitaria.

## Enlaces

- Repositorio GGUF: https://huggingface.co/flintglass/Gemma-4-E4B-PrismSystems-GGUF
- Adaptador PEFT LoRA origen: https://huggingface.co/flintglass/Gemma-4-E4B-PrismSystems
- Modelo base: https://huggingface.co/google/gemma-4-e4b-it
- Corpus Go: https://huggingface.co/datasets/flintglass/PrismGo-Hard-Corpus
- Corpus Rust: https://huggingface.co/datasets/flintglass/PrismRust-Hard-Corpus
- Corpus TypeScript: https://huggingface.co/datasets/flintglass/PrismTS-Hard-Corpus
- Corpus FastAPI: https://huggingface.co/datasets/flintglass/PrismFastAPI-Hard-Corpus
