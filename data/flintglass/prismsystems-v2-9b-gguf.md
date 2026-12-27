# flintglass/PrismSystems-v2-9B-GGUF

## Resumen

PrismSystems-v2-9B es un ajuste fino (LoRA PEFT, "Wave 52") de Qwen/Qwen3.5-9B desarrollado por flintglass, especializado en generacion de codigo de sistemas y backend en cinco lenguajes: C++20, Go, Rust, TypeScript y Python con FastAPI. El modelo se distribuye aqui unicamente en formato GGUF cuantizado Q4_K_M (5,29 GB) para su uso con llama.cpp y Ollama.

La propuesta del modelo es superar el cuello de botella de calidad del codigo generado mediante verificacion con compiladores reales: el ajuste se realizo sobre 10.000 tareas cuya solucion fue validada simultaneamente por las herramientas oficiales de cada lenguaje (g++ con sanitizers, go vet y race detector, rustc con forbid de unsafe, tsc estricto y TestClient de FastAPI). Segun la model card, el Pass@1 macro en hold-out pasa del 11,60% del modelo base al 52,10% tras el ajuste, reduciendo ademas la verbosidad de la salida un 34%.

Es relevante para desarrolladores que necesitan un modelo compacto de ~9.000 millones de parametros, con licencia Apache-2.0 y desplegable en hardware consumer, dedicado a generacion de codigo verificado por compilador en lugar de un asistente generalista.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer, ajuste fino LoRA PEFT sobre Qwen/Qwen3.5-9B (detalles internos de arquitectura del base no disponibles) |
| Parametros totales | 8.953.803.264 (~8,95B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M (unica cuantizacion publicada, 5,29 GB) |
| Idiomas soportados | no disponibles (los tags sugieren pred omino de lenguajes de programacion, no idiomas naturales) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (llama.cpp / Ollama) |
| Modelo base | Qwen/Qwen3.5-9B |
| Datasets de entrenamiento | flintglass/PrismCpp-Hard-Corpus, PrismGo-Hard-Corpus, PrismRust-Hard-Corpus, PrismTS-Hard-Corpus, PrismFastAPI-Hard-Corpus |

## Arquitectura y entrenamiento

La ficha describe un modelo derivado via adaptador LoRA PEFT de Qwen3.5-9B; no se aportan detalles sobre el tipo de atencion, numero de capas o dimensiones internas. El entrenamiento se realizo sobre 10.000 tareas sinteticas "verifier-in-the-loop" distribuidas en cinco corpus propios (uno por lenguaje), cada una validada en tiempo real por el compilador o framework correspondiente: GCC 11.4.0 con `-std=c++20 -O2 -Wall -Wextra -Werror -fsanitize=undefined -D_GLIBCXX_DEBUG`, Go 1.23.4 con `go vet` y `go test -race`, Rust 1.84.0 con `rustc --edition 2021 -D warnings --test` y `#![forbid(unsafe_code)]`, TypeScript 5.7.2 con `tsc --strict --noUncheckedIndexedAccess --noImplicitOverride` y Node 22 `--test`, y FastAPI con `TestClient(create_app())` y Pydantic v2.

Los datos fueron sintetizados con profesores Apache-2.0 (`google/gemma-4-26b-a4b-it` y `openai/gpt-oss-120b`). La seleccion de checkpoint fue estricta sobre conjunto de validacion (`best_epoch=1`) y la model card indica cero regresiones frente al base en los cinco oraculos. No se documenta uso de RLHF o DPO.

## Capacidades

- Generacion de codigo en C++20, Go, Rust, TypeScript y Python orientado a backend y sistemas.
- Codigo verificado contra compiladores y sanitizers: eliminacion de warnings, UBs, data races, uso de `unsafe` en Rust y errores de tipado estricto en TypeScript.
- Generacion de APIs con FastAPI y validacion de modelos Pydantic v2.
- Razonamiento de un solo modulo autocontenido, con salidas mas concisas que el base (-34,2% de tokens medios).
- Capacidad conversacional (tag `conversational`) mediante plantilla de chat compatible con llama.cpp y Ollama.
- Compatible con endpoints de inferencia estandar (tag `endpoints_compatible`).
- No se documentan tool calling, function calling, agentes, vision, audio ni modo de razonamiento explicito.

## Casos de uso

- Generacion de utilidades C++20 header-only: el modelo puede producir estructuras como caches LRU o contenedores concurrentes que compile sin warnings con `-Werror -fsanitize=undefined`, util en equipos que integran nuevas utilidades en una libreria existente.
- Microservicios y handlers en Go: generacion de codigo concurrente que pasa `go vet` y `go test -race`, adecuado para servicios HTTP de baja latencia donde los data races son criticos.
- Modulos Rust seguros: generacion de componentes con `#![forbid(unsafe_code)]` y compilacion en edicion 2021 sin warnings, apropiada para bibliotecas embebidas en infraestructura sensible.
- APIs FastAPI con validacion estricta: creacion de endpoints y esquemas Pydantic v2 verificados con `TestClient`, util para prototipado rapido de backends Python.
- Refactorizacion y migracion entre lenguajes: pedir al modelo la misma funcionalidad en TypeScript estricto y en Rust seguro permite contrastar implementaciones con garantias de compilacion.
- Integracion en pipelines de CI: dado que el modelo genera codigo que pasa un compilador concreto, puede usarse como generador en tareas donde el filtro de aceptacion sea directamente la compilacion (por ejemplo, pruebas sintacticas o bancos de ejemplos).
- Despliegue local para desarrolladores: el tamano Q4_K_M (5,29 GB) permite correrlo en portatiles con GPU de gama media para asistencia en editor sin coste de API ni envio de codigo a terceros.
- Generacion de tests: el modelo esta entrenado en tareas que incluian ejecucion de tests, lo que lo hace util para proponer suites de pruebas en Go (`go test -race`), Node (`--test`) o Python (pytest/TestClient).

## Benchmarks y rendimiento

Resultados publicados en la model card sobre hold-out de n=1000 (200 por lenguaje), comparando base y ajustado:

| Linguaje / oraculo | Base Pass@1 | PrismSystems-v2 Pass@1 | Delta | Tokens medios (base -> ajustado) |
|---|---:|---:|---:|---:|
| C++20 (g++ -Werror -fsanitize=undefined -D_GLIBCXX_DEBUG) | 6,00% | 49,50% | +43,50 pts | 1359,3 -> 872,0 |
| Go 1.23.4 (go vet + go test -race) | 16,50% | 65,00% | +48,50 pts | 964,6 -> 713,5 |
| Rust 1.84.0 (rustc -D warnings + forbid unsafe_code) | 2,50% | 28,00% | +25,50 pts | 1265,5 -> 695,0 |
| TypeScript 5.7.2 (tsc --strict + Node 22 --test) | 8,00% | 50,50% | +42,50 pts | 1310,1 -> 880,4 |
| Python FastAPI (TestClient + Pydantic v2) | 25,00% | 67,50% | +42,50 pts | 978,8 -> 709,4 |
| **Macro 5 lenguajes** | **11,60%** | **52,10%** | **+40,50 pts** | 1175,7 -> 774,1 |

No se publican resultados en benchmarks generalistas (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para Q4_K_M (5,29 GB de pesos): ~6-7 GB efectivos incluyendo contexto y overhead de llama.cpp; con 8 GB de VRAM se opera con margen ajustado.
- Cabe en GPUs consumer como RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070/4080/4090 y Apple Silicon con 16 GB unificados o superior. En tarjetas de 8 GB (RTX 3060 Ti, RTX 3070) viable con contextos reducidos.
- GPUs de centro de datos (A100, H100) soportadas pero sobredimensionadas para esta cuantizacion.
- Opciones de despliegue documentadas: llama.cpp (`llama-cli -hf flintglass/PrismSystems-v2-9B-GGUF:Q4_K_M`) y Ollama (`ollama run hf.co/flintglass/PrismSystems-v2-9B-GGUF:Q4_K_M`). vLLM y TGI no se mencionan, y solo hay publicada cuantizacion GGUF, no safetensors.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

No se dispone de datos comparativos con otros modelos especializados del mismo ambito en la informacion proporcionada; la unica comparacion oficial es frente al modelo base Qwen/Qwen3.5-9B:

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| PrismSystems-v2-9B-GGUF | ~8,95B | no disponible | Apache-2.0 | Solo GGUF Q4_K_M | Ajuste especializado en 5 lenguajes, Pass@1 macro 52,10% |
| Qwen/Qwen3.5-9B (base) | ~8,95B | no disponible | no disponible en esta ficha | safetensors (presumible) | Pass@1 macro 11,60% en el mismo hold-out |
| Otros modelos de la misma categoria | no disponible | no disponible | no disponible | no disponible | Sin datos en la informacion proporcionada |

## Limitaciones y advertencias

- Alcance restringido a tareas de modulo unico autocontenido; los sistemas de build multi-crate o multi-unidad de traduccion y las integraciones con servicios de red externos quedan fuera del benchmark y, previsiblemente, fuera del dominio de entrenamiento.
- Aunque la model card indica cero regresiones frente al base en el hold-out, no hay datos de degradacion en capacidades generales (razonamiento, matemáticas, idiomas naturales, conocimiento factual) tras el ajuste LoRA.
- Los parametros de contexto no se publican: el contexto real depende de la configuracion del modelo base y del despliegue.
- Todos los datos de entrenamiento son sinteticos y generados por modelos profesores Apache-2.0; la distribucion reportada es la de los benchmarks y puede no trasladarse a tareas del mundo real con convenciones, APIs y "edge cases" fuera de los corpus.
- En Rust el Pass@1 es el mas bajo (28,00%), notablemente por debajo del resto de lenguajes; el modelo no puede considerarse fiable en todos los casos para produccion en Rust.
- Riesgo de alucinacion: no se documentan evaluaciones especificas, pero como todo LLM de codigo puede inventar APIs inexistentes y generar codigo que compila pero no implementa la semantica pedida (el oraculo de entrenamiento valida compilacion y tests unitarios).
- Sesgos conocidos: no documentados en la informacion proporcionada.
- Licencia: Apache-2.0, permite uso comercial, pero no se detallan restricciones adicionales del modelo base Qwen3.5-9B (deberian revisarse antes de un uso comercial en produccion).
- Distribucion muy reciente (repo creado el 2026-12-27) sin descargas ni likes; no existe validacion independiente de los resultados reportados.
- Unica cuantizacion publicada (Q4_K_M); no hay FP16/BF16 nipatible con vLLM/TGI, lo que limita el despliegue en infraestructura de servidores.

## Enlaces

- Modelo GGUF: https://huggingface.co/flintglass/PrismSystems-v2-9B-GGUF
- Adaptador PEFT LoRA origen: https://huggingface.co/flintglass/PrismSystems-v2-9B
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Corpus C++: https://huggingface.co/datasets/flintglass/PrismCpp-Hard-Corpus
- Corpus Go: https://huggingface.co/datasets/flintglass/PrismGo-Hard-Corpus
- Corpus Rust: https://huggingface.co/datasets/flintglass/PrismRust-Hard-Corpus
- Corpus TypeScript: https://huggingface.co/datasets/flintglass/PrismTS-Hard-Corpus
- Corpus FastAPI: https://huggingface.co/datasets/flintglass/PrismFastAPI-Hard-Corpus
