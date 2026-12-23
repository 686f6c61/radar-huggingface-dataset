# flintglass/Gemma-4-26B-A4B-PrismSystems

## Resumen

`flintglass/Gemma-4-26B-A4B-PrismSystems` (Wave 49) es un adaptador LoRA PEFT entrenado sobre el modelo base `google/gemma-4-26b-a4b-it`. Lo desarrolla el usuario de Hugging Face `flintglass` y esta orientado a un nicho muy concreto: generacion de codigo de sistemas y backend en cuatro lenguajes (Go 1.23.4, Rust 1.84.0, TypeScript 5.7.2 y Python FastAPI) con verificacion mediante compiladores y suites de test reales.

El adaptador se entreno sobre 10.000 tareas verificadas por compilador, procedentes de cuatro corpus sinteticos Apache-2.0 del propio autor (`PrismGo-Hard-Corpus`, `PrismRust-Hard-Corpus`, `PrismTS-Hard-Corpus` y `PrismFastAPI-Hard-Corpus`). El modelo base es un Gemma 4 de 26B parametros totales con 4B activos (arquitectura MoE, segun la nomenclatura A4B), lo que permite inferencia con coste computacional de un modelo de ~4B activos.

La relevancia practica del adaptador radica en sus resultados held-out (`n=800`): mejora el pass@1 macro de 4 lenguajes de 57,63% a 69,63% (+12,00 puntos) y reduce la longitud media de salida un 45,7% (de 1581,1 a 858,9 tokens), sin regresiones en ninguno de los cuatro compiladores. El repo del adaptador ocupa 0,1 GB y se distribuye como pesos safetensors PEFT; existe una version GGUF Q4_K_M de 15,64 GB para Ollama y llama.cpp.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo base Gemma 4 MoE (26B totales / 4B activos); adaptador LoRA PEFT sobre el modelo base |
| Parametros totales | 26B (modelo base); tamano del adaptador no disponible (repo de 0,1 GB) |
| Parametros activos | 4B (modelo base, nomenclatura A4B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF Q4_K_M (version standalone de 15,64 GB); el adaptador PEFT se usa en bfloat16 sobre el base |
| Idiomas soportados | no disponible (el entrenamiento se centra en codigo Go, Rust, TypeScript y Python FastAPI) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA); GGUF Q4_K_M en el repo hermano `Gemma-4-26B-A4B-PrismSystems-GGUF` |
| Modelo base | `google/gemma-4-26b-a4b-it` |
| Libreria | PEFT |
| Datasets de entrenamiento | `PrismGo-Hard-Corpus`, `PrismRust-Hard-Corpus`, `PrismTS-Hard-Corpus`, `PrismFastAPI-Hard-Corpus` |
| Tamano del repo | 0,1 GB |

## Arquitectura y entrenamiento

El adaptador se aplica sobre `google/gemma-4-26b-a4b-it`, un modelo Gemma 4 con arquitectura MoE de 26B parametros totales y 4B activos. El ajuste es un LoRA PEFT (no se dispone de detalles sobre rango, modulos objetivo ni hiperparametros de entrenamiento en la informacion proporcionada).

El entrenamiento se realizo sobre 10.000 tareas generadas y verificadas con compiladores y runners oficiales en cuatro lenguajes: Go 1.23.4 (`go vet` + `go test -race`), Rust 1.84.0 (`rustc --edition 2021 -D warnings --test` con `#![forbid(unsafe_code)]`), TypeScript 5.7.2 (`tsc --strict --noUncheckedIndexedAccess --noImplicitOverride` + Node.js v22.12.0 `--test`) y Python FastAPI (`TestClient(create_app())` + Pydantic v2 con tests HTTP visibles y ocultos). Los corpus son sinteticos y se generaron con profesores Apache-2.0 (`google/gemma-4-26b-a4b-it` y `openai/gpt-oss-120b`).

La seleccion de checkpoint fue estricta sobre validacion (`best_epoch=1`), con el criterio de no admitir regresiones en ninguno de los cuatro compiladores. No se menciona uso de RLHF, DPO ni tecnicas de decodificacion especulativa.

## Capacidades

- Generacion de codigo en Go, Rust, TypeScript y Python (FastAPI) con foco en codigo que compila y pasa tests.
- Concurrencia en Go verificada con `go test -race` y analisis estatico con `go vet`.
- Rust seguro: el entrenamiento impone `#![forbid(unsafe_code)]` y compilacion con `-D warnings`.
- TypeScript estricto: `--strict`, `--noUncheckedIndexedAccess` y `--noImplicitOverride`.
- Backend Python con FastAPI y Pydantic v2, incluyendo tests HTTP con `TestClient`.
- Reduccion de verbosidad: el adaptador genera salidas un 45,7% mas cortas de media que el base en las tareas evaluadas.
- Capacidades heredadas del modelo base Gemma 4 (razonamiento, generacion de texto general, multilingue) no estan documentadas especificamente en la model card del adaptador.
- Soporte de tool calling, function calling y agentes: no disponible en la informacion proporcionada.
- Modo thinking: no disponible en la informacion proporcionada.

## Casos de uso

- Generacion de microservicios Go con requisitos de concurrencia: el adaptador produce codigo verificado con `go test -race`, adecuado para handlers, workers y pipelines con goroutines donde las condiciones de carrera son un riesgo real.
- Componentes Rust sin `unsafe`: util para bibliotecas o servicios que exigen `#![forbid(unsafe_code)]` y compilacion limpia con `-D warnings`, reduciendo el ciclo de correccion manual.
- Backends FastAPI con modelos Pydantic v2: generacion de endpoints, validadores y tests con `TestClient`, apropiado para prototipado rapido de APIs con contratos tipados.
- Modulos TypeScript bajo configuracion estricta: generacion de utilidades, parsers o logica de negocio que deben pasar `tsc --strict` y tests con el runner de Node 22.
- Migracion o traduccion entre lenguajes del mismo dominio (por ejemplo, logica de negocio de Python a Go o TypeScript): el adaptador conoce las convenciones idiomaticas de los cuatro lenguajes y sus toolchains.
- Asistente de code review interno: al estar entrenado contra compiladores y linters reales, puede senalar patrones que rompen `go vet`, `tsc --strict` o las reglas de Pydantic v2.
- Generacion de tests unitarios y de integracion: el corpus incluye tareas con tests visibles y ocultos, por lo que el modelo esta expuesto a escribir pruebas que validen el comportamiento esperado.
- Despliegue local en estaciones de desarrollo: la version GGUF Q4_K_M (15,64 GB) permite ejecutar el modelo en Ollama o llama.cpp sin infraestructura de GPU de datacenter.

## Benchmarks y rendimiento

Resultados held-out con `n=800` (200 tareas por lenguaje), comparando el modelo base frente al adaptador entrenado:

| Lenguaje / oraculo de compilacion | Corpus | n | Base pass@1 | Adaptador pass@1 | Delta | Tokens medios (base -> adaptador) |
|---|---|---:|---:|---:|---:|---:|
| Go 1.23.4 (`go vet` + `go test -race`) | `PrismGo-Hard-Corpus` | 200 | 75,50% | 83,50% | +8,00 pts | 1518,6 -> 765,8 |
| Rust 1.84.0 (`rustc -D warnings` + `forbid(unsafe_code)`) | `PrismRust-Hard-Corpus` | 200 | 44,00% | 54,00% | +10,00 pts | 1501,8 -> 785,8 |
| TypeScript 5.7.2 (`tsc --strict` + Node 22 `--test`) | `PrismTS-Hard-Corpus` | 200 | 46,00% | 59,50% | +13,50 pts | 1650,4 -> 960,2 |
| Python FastAPI (`TestClient` + Pydantic v2) | `PrismFastAPI-Hard-Corpus` | 200 | 65,00% | 81,50% | +16,50 pts | 1653,6 -> 923,9 |
| **Macro 4 lenguajes** | — | 800 | 57,63% | **69,63%** | **+12,00 pts** | 1581,1 -> **858,9** (-45,7%) |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM para inferencia del adaptador PEFT: requiere cargar el modelo base `google/gemma-4-26b-a4b-it` en bfloat16 (26B totales, 4B activos); el adaptador anade 0,1 GB. La VRAM exacta no esta indicada en la informacion proporcionada.
- Version cuantizada GGUF Q4_K_M: 15,64 GB de pesos, ejecutable en Ollama y llama.cpp.
- GPU recomendadas: no disponible en la informacion proporcionada. Por tamano de pesos (15,64 GB en Q4_K_M), la version cuantizada puede caber en GPUs consumer de 24 GB como la RTX 4090; la version bfloat16 completa del base requiere GPUs de datacenter (A100 80 GB, H100).
- Opciones de despliegue: PEFT + Transformers (`PeftModel.from_pretrained`), Ollama y llama.cpp mediante el repo GGUF hermano. vLLM y TGI no estan mencionados en la model card.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `flintglass/Gemma-4-26B-A4B-PrismSystems` | 26B totales / 4B activos (base) | no disponible | LoRA sobre Gemma 4 para Go, Rust, TypeScript y FastAPI verificados por compilador | Apache-2.0 | Hugging Face (adaptador PEFT + GGUF Q4_K_M) |
| `google/gemma-4-26b-a4b-it` (modelo base) | 26B totales / 4B activos | no disponible | Modelo generalista de proposito multiple | Licencia de Gemma (no disponible en detalle en la fuente) | Hugging Face |
| `openai/gpt-oss-120b` (profesor usado en la sintesis) | 120B | no disponible | Modelo generalista usado como profesor para generar los corpus | Apache-2.0 (segun la model card) | Hugging Face |

No se dispone de comparativas con otros adaptadores especializados en generacion de codigo verificada por compilador en la informacion proporcionada.

## Limitaciones y advertencias

- Evaluacion limitada a tareas autocontenidas de un solo modulo por lenguaje; monorepos multi-crate/multi-paquete y servicios con dependencias de red externas quedan fuera del alcance del benchmark.
- Los corpus de entrenamiento son sinteticos, generados por profesores (`google/gemma-4-26b-a4b-it` y `openai/gpt-oss-120b`); esto puede introducir sesgos y estilos propios de los profesores y no garantiza cobertura de codigo real de produccion.
- El pass@1 en Rust (54,00%) y TypeScript (59,50%) sigue siendo inferior al 60%, por lo que la salida debe revisarse y testearse en produccion.
- No hay datos sobre sesgos, tasas de alucinacion, idiomas soportados ni contexto maximo en la model card del adaptador.
- El adaptador depende del modelo base `google/gemma-4-26b-a4b-it`; las restricciones de licencia del base deben verificarse antes de uso comercial, aunque el adaptador se declare Apache-2.0.
- El repo tiene 0 descargas y 0 likes en el momento de la consulta, sin senales de validacion por parte de la comunidad.
- No se documentan capacidades de tool calling, agentes o modo thinking; si el caso de uso las requiere, deben validarse empiricamente.

## Enlaces

- Adaptador PEFT: https://huggingface.co/flintglass/Gemma-4-26B-A4B-PrismSystems
- Version GGUF Q4_K_M: https://huggingface.co/flintglass/Gemma-4-26B-A4B-PrismSystems-GGUF
- Modelo base: https://huggingface.co/google/gemma-4-26b-a4b-it
- Corpus Go: https://huggingface.co/datasets/flintglass/PrismGo-Hard-Corpus
- Corpus Rust: https://huggingface.co/datasets/flintglass/PrismRust-Hard-Corpus
- Corpus TypeScript: https://huggingface.co/datasets/flintglass/PrismTS-Hard-Corpus
- Corpus FastAPI: https://huggingface.co/datasets/flintglass/PrismFastAPI-Hard-Corpus
- Profesor usado en la sintesis: https://huggingface.co/openai/gpt-oss-120b
