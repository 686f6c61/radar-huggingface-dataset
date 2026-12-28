# flintglass/Inkling-2-Mini-PrismSystems-v2-GGUF

## Resumen

Inkling-2-Mini-PrismSystems-v2-GGUF es la cuantizacion Q4_K_M publicada por el usuario flintglass de PrismSystems-v2, un ajuste fino LoRA de thinkingmachines/Inkling-2-Mini especializado en generacion de codigo de sistemas y backend en cinco lenguajes: C++20, Go, Rust, TypeScript y Python con FastAPI. El adaptador base se entreno sobre 10.000 tareas verificadas con compiladores y sanitizers reales, con seleccion de checkpoint unicamente sobre validacion.

El modelo resuelve un problema concreto: los modelos generalistas generan codigo que compila con errores de warnings, races o violaciones de tipos estrictos en lenguajes de sistemas. Aqui el entrenamiento usa el compilador como oraculo (g++ 11.4.0 con `-Werror` y UBSan, go vet y `go test -race`, rustc 1.84.0 con `-D warnings` y `forbid(unsafe_code)`, tsc 5.7.2 en modo strict y TestClient de FastAPI con Pydantic v2).

El repositorio GGUF ocupa 17,5 GB y se distribuye bajo Apache-2.0, con pesos completos de 26.070.385.152 parametros segun los metadatos del Hub. La relevancia actual esta en que demuestra una mejora medible de pass@1 de 4,70% a 67,70% en macro promedio sobre 1.000 tareas held-out, reduciendo ademas un 42,6% los tokens de salida.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (no se detalla variante en la informacion disponible) |
| Parametros totales | 26.070.385.152 (según metadatos del Hub) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M (unico archivo publicado) |
| Idiomas soportados | no disponible (los lenguajes de programacion cubiertos son C++20, Go, Rust, TypeScript y Python/FastAPI) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (repo de 17,5 GB; archivo Q4_K_M de 16,28 GB) |

## Arquitectura y entrenamiento

El modelo es un ajuste fino LoRA del checkpoint thinkingmachines/Inkling-2-Mini, del que no se detalla la arquitectura interna en la informacion disponible. El adaptador PEFT fuente se publica en flintglass/Inkling-2-Mini-PrismSystems-v2 y se ha convertido posteriormente a GGUF en la variante Q4_K_M que aqui se describe.

El entrenamiento se realizo sobre 10.000 tareas sinteticas generadas con profesores Apache-2.0 (google/gemma-4-26b-a4b-it y openai/gpt-oss-120b) y filtradas por compilacion/ejecucion real. Los corpus usados son PrismCpp-Hard-Corpus, PrismGo-Hard-Corpus, PrismRust-Hard-Corpus, PrismTS-Hard-Corpus y PrismFastAPI-Hard-Corpus. La seleccion de checkpoint fue estricta sobre validacion (best_epoch=1), sin regresiones en ningun compilador. No se menciona RLHF ni DPO en la model card.

## Capacidades

- Generacion de codigo de sistemas y backend en C++20, Go 1.23, Rust 1.84, TypeScript 5.7 y Python/FastAPI.
- Codigo orientado a compilacion estricta: cero warnings exigidos por `g++ -Werror`, `rustc -D warnings`, `tsc --strict`.
- Programacion concurrente en Go verificada con `go test -race`.
- Rust sin `unsafe_code` (`#![forbid(unsafe_code)]`).
- Implementacion de APIs REST con FastAPI, Pydantic v2 y tests con `TestClient`.
- TypeScript con `--noUncheckedIndexedAccess` y `--noImplicitOverride`.
- Tareas autocontenidas de un solo modulo (alcance declarado por el autor).
- Compatible con llama.cpp y Ollama; etiquetas del Hub incluyen `endpoints_compatible` y `conversational`.
- Soporte de tool calling / function calling: no disponible.
- Modo thinking o razonamiento explicito: no disponible.

## Casos de uso

- Generacion de utilidades C++20 en produccion: el modelo esta entrenado para pasar `-Werror` con UBSan y `_GLIBCXX_DEBUG`, por lo que es adecuado para producir cabeceras y clases como una cache LRU o contenedores sin warnings.
- Servicios Go concurrentes: la verificacion con `go test -race` permite usar el modelo para escribir handlers y workers que se prueban en CI con el detector de carreras activado.
- Componentes Rust sin unsafe: la restriccion `forbid(unsafe_code)` lo hace util para bases de codigo con politicas estrictas de seguridad.
- Backends FastAPI con pruebas: genera endpoints con Pydantic v2 y tests `TestClient`, integrable en pipelines donde los tests HTTP son la puerta de merge.
- Migracion entre lenguajes: por la cobertura simultanea de los cinco lenguajes, permite traducir una logica pequena de Go a Rust o de TypeScript a Python manteniendo las garantias de compilacion de cada ecosistema.
- Generacion de tests unitarios: el formato de evaluacion (tests visibles y ocultos) hace que el modelo produzca suites ejecutables (`go test`, `node --test`, `rustc --test`).
- Asistencia en revision de codigo: reescritura de funciones para eliminar warnings de GCC o errores de `tsc --strict` en PRs concretos.

## Benchmarks y rendimiento

Resultados held-out con `n=1000` (200 por lenguaje), comparados contra el modelo base identico sin el adaptador:

| Lenguaje / oraculo | Corpus | n | Base pass@1 | PrismSystems-v2 pass@1 | Delta | Tokens medios |
|---|---|---:|---:|---:|---:|---:|
| C++20 (g++ -Werror -fsanitize=undefined) | PrismCpp-Hard-Corpus | 200 | 1,00% | 56,50% | +55,50 pts | 1799,7 -> 1126,1 |
| Go 1.23.4 (go vet + go test -race) | PrismGo-Hard-Corpus | 200 | 9,50% | 85,50% | +76,00 pts | 1757,7 -> 808,3 |
| Rust 1.84.0 (rustc -D warnings, forbid unsafe) | PrismRust-Hard-Corpus | 200 | 10,00% | 53,50% | +43,50 pts | 1772,9 -> 982,6 |
| TypeScript 5.7.2 (tsc --strict + node --test) | PrismTS-Hard-Corpus | 200 | 1,50% | 62,00% | +60,50 pts | 1797,4 -> 1169,4 |
| Python FastAPI (TestClient + Pydantic v2) | PrismFastAPI-Hard-Corpus | 200 | 1,50% | 81,00% | +79,50 pts | 1795,0 -> 1038,9 |
| Macro 5 lenguajes | - | 1000 | 4,70% | 67,70% | +63,00 pts | 1784,5 -> 1025,1 |

No se han publicado resultados de benchmarks genericos (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- El archivo Q4_K_M ocupa 16,28 GB, por lo que la inferencia requiere al menos 16-18 GB de VRAM o memoria compartida GPU/CPU para cargar todos los tensores.
- GPU de datacenter recomendadas: A100 40 GB, H100 80 GB, L40S o equivalentes para ejecucion holgada y batching.
- GPU de consumo: no cabe en tarjetas de 8, 12 o 16 GB; si cabe teoricamente en RTX 3090/RX 7900 XTX (24 GB) o RTX 4090 (24 GB) con margen ajustado, y en tarjetas de 32 GB.
- Despliegue: llama.cpp (`llama-cli -hf ...`) y Ollama (`ollama run hf.co/...`) documentados. vLLM y TGI: no confirmado para este GGUF; llama.cpp es la via soportada explicitamente.
- Soportes de otros formatos (FP16/BF16, Q8, Q5): no hay otras cuantizaciones publicadas; el repo solo contiene Q4_K_M.
- Latencia y throughput estimados: no disponibles. La reduccion media de tokens de salida del 42,6% frente al base reduce el coste por generacion.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Especializacion |
|---|---|---|---|---|
| Inkling-2-Mini-PrismSystems-v2-GGUF | 26,07 B | no disponible | Apache-2.0 | C++20, Go, Rust, TS, FastAPI con compilador real |
| thinkingmachines/Inkling-2-Mini | no disponible | no disponible | no disponible | Modelo base generalista |
| Otros modelos de la misma categoria/ tamano | no disponible | no disponible | no disponible | no disponible |

No se dispone de información sobre modelos comparables en los datos proporcionados; la unica referencia directa es el checkpoint base, sobre el que se documenta una mejora de +63 puntos de macro pass@1 (4,70% a 67,70%).

## Limitaciones y advertencias

- Alcance evaluado restringido a tareas autocontenidas de un unico modulo por lenguaje; proyectos multi-crate, multi-TU y servicios de red externos quedan fuera del benchmark y del entrenamiento declarado.
- La distribucion de datos es sintetica (corpus generados con Gemma-4 y GPT-OSS-120b como profesores), con sesgo inherente a los generadores.
- El resultado del 67,70% de macro pass@1 implica que en torno a un tercio de las tareas held-out siguen fallando; no es un modelo para codigo sin revision.
- Riesgo de alucinacion en APIs poco representadas en los corpus (dependencias fuera de stdlib y frameworks no usados en entrenamiento).
- Contexto maximo no documentado: planificar integraciones con ventanas conservadoras.
- Idiomas naturales soportados no documentados.
- Es una cuantizacion Q4_K_M: existe perdida de precision frente a pesos completos, aunque no se publica comparativa Q4 vs full.
- Licencia Apache-2.0 permite uso comercial sin restricciones adicionales; sin embargo, el autor no ofrece garantias ni soporte.
- No hay verificación oficial de seguridad del codigo generado; los sanitizers solo valen para el propio benchmark.

## Enlaces

- Repositorio GGUF: https://huggingface.co/flintglass/Inkling-2-Mini-PrismSystems-v2-GGUF
- Adaptador LoRA fuente: https://huggingface.co/flintglass/Inkling-2-Mini-PrismSystems-v2
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Corpus: https://huggingface.co/datasets/flintglass/PrismCpp-Hard-Corpus , https://huggingface.co/datasets/flintglass/PrismGo-Hard-Corpus , https://huggingface.co/datasets/flintglass/PrismRust-Hard-Corpus , https://huggingface.co/datasets/flintglass/PrismTS-Hard-Corpus , https://huggingface.co/datasets/flintglass/PrismFastAPI-Hard-Corpus
- Ejemplo de uso rápido: `llama-cli -hf flintglass/Inkling-2-Mini-PrismSystems-v2-GGUF:Q4_K_M -p "..."` y `ollama run hf.co/flintglass/Inkling-2-Mini-PrismSystems-v2-GGUF:Q4_K_M`
