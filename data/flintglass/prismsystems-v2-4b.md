# flintglass/PrismSystems-v2-4B

## Resumen

PrismSystems-v2-4B es un adaptador LoRA PEFT desarrollado por flintglass que especializa el modelo base Qwen/Qwen3.5-4B en generacion de codigo de sistemas y backend verificado por compilador en cinco lenguajes: C++20, Go, Rust, TypeScript y Python FastAPI. El adaptador se entrena sobre 10.000 tareas cuya salida se valida contra los compiladores y sanitizers oficiales de cada lenguaje, lo que reduce drásticamente las alucinaciones de codigo sintácticamente incorrecto.

La propuesta es relevante porque cuantifica una mejora agropecuaria de +41 puntos en Pass@1 sobre el modelo base en un conjunto de evaluación held-out de 1.000 tareas (n=200 por lenguaje), manteniendo una licencia Apache-2.0 en todo el pipeline (datos, modelos profesores y adaptador). Ademas reduce el numero medio de tokens de salida un 21,7%, lo que abarata la inferencia en pipelines de generacion de codigo.

Segun la model card, el modelo base Qwen/Qwen3.5-4B aporta aproximadamente 4B de parametros, pero el adaptador LoRA publicado no expone el rango, el modulo ni los hiperparametros de entrenamiento; la longitud de contexto, los idiomas y el pipeline no están disponibles en la informacion proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre Qwen/Qwen3.5-4B (transformer) |
| Parametros totales | no disponible (base ~4B; parametros del adaptador no publicados) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible para el adaptador; GGUF Q4_K_M disponible en el repo hermano PrismSystems-v2-4B-GGUF (2,55 GB) |
| Idiomas soportados | no disponibles (los lenguajes de programacion objetivo son C++20, Go 1.23.4, Rust 1.84.0, TypeScript 5.7.2 y Python FastAPI) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (adapter_model.safetensors) para el adaptador PEFT |

## Arquitectura y entrenamiento

El adaptador usa PEFT LoRA sobre el checkpoint Qwen/Qwen3.5-4B y se carga mediante `PeftModel.from_pretrained`. Para despliegue local con llama.cpp u Ollama se ofrece un GGUF fusionado alternativo en el repositorio flintglass/PrismSystems-v2-4B-GGUF, cuantizado en Q4_K_M con un tamaño de 2,55 GB. La libreria declarada es `peft` y el modelo base no supera los ~4B de parametros segun la denominacion del checkpoint.

El entrenamiento se realizo sobre 10.000 tareas con verificacion en vivo por compilador y sanitizers, procedentes de cinco corpus Apache-2.0 del propio autor: PrismCpp-Hard-Corpus, PrismGo-Hard-Corpus, PrismRust-Hard-Corpus, PrismTS-Hard-Corpus y PrismFastAPI-Hard-Corpus. Las herramientas de validacion empleadas fueron g++ 11.4.0 con `-std=c++20 -O2 -Wall -Wextra -Werror -fsanitize=undefined -fno-sanitize-recover=all -D_GLIBCXX_DEBUG`, `go vet` y `go test -race`, `rustc 1.84.0 --edition 2021 -D warnings --test` con `#![forbid(unsafe_code)]`, `tsc --strict --noUncheckedIndexedAccess --noImplicitOverride` junto a Node.js v22.12.0 con `--test`, y TestClient(create_app()) con Pydantic v2 y tests HTTP ocultos. Los datos se sintetizaron con profesores Apache-2.0 (google/gemma-4-26b-a4b-it y openai/gpt-oss-120b). La seleccion de checkpoint se hizo solo sobre validacion (`best_epoch=1`), reportando cero regresiones en los cinco compiladores. No se detalla si hubo RLHF o DPO.

## Capacidades

- Generacion de codigo verificado por compilador en C++20, Go 1.23.4, Rust 1.84.0 y TypeScript 5.7.2.
- Construccion de servicios backend en Python con FastAPI, Pydantic v2 y tests HTTP (visibles y ocultos).
- Verificacion estatica y de concurrencia implícita: el adaptador aprende a satisfacer flag de compilador (`-Werror`, `--strict`, `-D warnings`), `go vet` y sanitizers de Rust/undefined behavior.
- Generacion de codigo sin `unsafe` en Rust (`#![forbid(unsafe_code)]`), orientado a requisitos de seguridad de memoria.
- Capacidad poliglota: la model card lo etiqueta como "polyglot" y cubre simultaneamente los cinco lenguajes.
- Reduccion del numero de tokens de salida (21,7% menos en media), lo que reduce el coste frente al modelo base.
- No se documenta soporte de tool calling, agentes, thinking mode, vision ni audio en la informacion proporcionada.

## Casos de uso

- Generacion de funciones C++20 con requirements estrictos de compilacion: el modelo puede usarse para producir unidades auto-contenidas que pasen `-Werror -fsanitize=undefined -D_GLIBCXX_DEBUG` en un pipeline de onboarding o relleno de tests, evitando iteraciones manuales de compilacion.
- Migracion asistida de logica entre lenguajes de sistemas: dado que cubre C++, Go, Rust y TypeScript, puede emplearse para traducir una función pequeña entre esos lenguajes manteniendo los requisitos de linter de cada uno.
- Generacion de endpoints FastAPI: el modelo puede escribir routers completos con Pydantic v2 y tests de `TestClient`, adecuado para scaffolding de APIs internas con verificacion automatica.
- Asistente de code review con gate de compilador: puede generar parches propuestos para codebases pequeñas y filtrarlos con los mismos compiladores empleados en entrenamiento antes de proponerlos al revisor.
- Creacion de katas y ejercicios de programacion: la combinacion loRA + verificacion por compilador permite generar ejercicios dificiles y soluciones que compilan, utiles para plataformas de formacion.
- Tests de concurrencia en Go: el modelo puede producir funciones Go que pasen `go test -race`, util para librerias concurrentes de baja latencia.
- Code completion en IDE integrado con llama.cpp o Ollama usando el GGUF Q4_K_M de 2,55 GB, apropiado para puestos de desarrollo en portátiles con GPU de menor vram o incluso CPU.
- Generacion de snippets para documentacion técnica de bajo nivel que rara vez se cubren en datasets generales (p. ej. Rust con `#![forbid(unsafe_code)]`).

## Benchmarks y rendimiento

Resultados declarados por la model card (held-out n=1000, mismo base vs. entrenado):

| Lenguaje / oraculo | Corpus | n | Base Pass@1 | PrismSystems-v2-4B | Delta | Tokens medios |
|---|---|---:|---:|---:|---:|---:|
| C++20 (`g++ -Werror -fsanitize=undefined -D_GLIBCXX_DEBUG`) | PrismCpp-Hard-Corpus | 200 | 1,00% | 44,50% | +43,50 pts | 901,0 -> 899,1 |
| Go 1.23.4 (`go vet` + `go test -race`) | PrismGo-Hard-Corpus | 200 | 15,50% | 65,50% | +50,00 pts | 928,3 -> 751,1 |
| Rust 1.84.0 (`rustc -D warnings` + `forbid(unsafe_code)`) | PrismRust-Hard-Corpus | 200 | 1,50% | 14,00% | +12,50 pts | 1245,9 -> 788,0 |
| TypeScript 5.7.2 (`tsc --strict` + Node 22 `--test`) | PrismTS-Hard-Corpus | 200 | 0,50% | 45,50% | +45,00 pts | 1258,9 -> 943,9 |
| Python FastAPI (`TestClient` + Pydantic v2) | PrismFastAPI-Hard-Corpus | 200 | 17,50% | 71,50% | +54,00 pts | 1015,8 -> 806,1 |

Agregados declarados: 5-Language Macro Pass@1 pasa de 7,20% a 48,20% (+41,00 pts) y el numero medio de tokens de salida pasa de 1070,0 a 837,6 (+21,7% de reducción de tokens). No se han publicado resultados de benchmarks en la informacion disponible para MMLU, HumanEval, GSM8K y otros estándar.

## Requisitos de hardware

- Inferencia del adaptador PEFT: requiere cargar Qwen/Qwen3.5-4B (~8-9 GB en fp16/bf16, ~4-5 GB en 8-bit, ~2-3 GB en 4-bit), mas el adaptador (~0,3 GB).
- GGUF Q4_K_M fusionado (2,55 GB): apto para consumer GPU con 6-8 GB de VRAM o inferencia parcial en CPU via llama.cpp/Ollama.
- GPU recomendadas: RTX 3060 8 GB o superiores para GGUF Q4_K_M; RTX 4090, A100 o H100 para inferencia en fp16 con throughput alto y batching.
- Cabe en consumer GPU con cuantizacion 4-bit; con fp16 requiere ~10 GB y cabe en RTX 3080 12 GB, RTX 4080 o RTX 4090.
- Opciones de despliegue: transformers + peft (adaptador), llama.cpp y Ollama para el GGUF fusionado; vLLM y TGI no tienen soporte documentado del adaptador PEFT en la informacion proporcionada.
- Latencia y throughput: no disponibles. La unica referencia cuantitativa publicada es la reduccion de 21,7% en tokens generados, que se traduce en coste y tiempo menores frente al modelo base.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| PrismSystems-v2-4B (adaptador) | ~4B base + LoRA | no disponible | Sistemas y backend poliglota verificado | Apache-2.0 | Hugging Face, PEFT + GGUF hermano |
| Qwen/Qwen3.5-4B (base) | ~4B | no disponible | Modelo general | no disponible (por confirmar en el repo base) | Hugging Face |
| PrismSystems-v2-4B-GGUF | ~4B cuantizado Q4_K_M | no disponible | Fusionado para llama.cpp/Ollama | Apache-2.0 | Hugging Face |

No hay modelos adicionales comparables documentados en la informacion proporcionada (p. ej. otros especialistas de codigo de ~4B como variantes de Qwen2.5-Coder o DeepSeek-Coder no aparecen en la model card).

## Limitaciones y advertencias

- El entrenamiento es puramente sintetico (profesores google/gemma-4-26b-a4b-it, openai/gpt-oss-120b); la distribucion de tareas puede no cubrir casos reales de codigo de produccion.
- La evaluation se limita a tareas auto-contenidas en un solo modulo; sistemas multi-crate, multi-TU y servicios externos quedan fuera de alcance.
- Rust muestra la mejora menor (+12,50 pts, 14,00% Pass@1), lo que indica que el adaptador tiene peor dominio sobre ese lenguaje en comparacion con los otros cuatro.
- Riesgo de alucinacion de APIs, dependencias o flags de compilador no vistos en el corpus sintetico.
- No hay datos publicados de sesgos, multilingue natural ni de comportamiento fuera de los cinco lenguajes objetivo.
- La model card no expone el contexto nativo del adaptador ni restricciones de uso comercial mas alla de Apache-2.0; aunque la licencia es permisiva, el titular debe verificar la del modelo base antes de usar en produccion.
- 0 descargas y 0 likes en el momento de redactar la ficha: el adaptador es reciente y carece de validacion independiente por la comunidad.
- El autor indica que no hay regresiones sobre los cinco compiladores en el checkpoint seleccionado, pero la evaluation es auto-declarada y no ha sido replicada.

## Enlaces

- Repositorio del adaptador: https://huggingface.co/flintglass/PrismSystems-v2-4B
- Repositorio GGUF fusionado: https://huggingface.co/flintglass/PrismSystems-v2-4B-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Corpus C++20: https://huggingface.co/flintglass/PrismCpp-Hard-Corpus
- Corpus Go: https://huggingface.co/flintglass/PrismGo-Hard-Corpus
- Corpus Rust: https://huggingface.co/flintglass/PrismRust-Hard-Corpus
- Corpus TypeScript: https://huggingface.co/flintglass/PrismTS-Hard-Corpus
- Corpus FastAPI: https://huggingface.co/flintglass/PrismFastAPI-Hard-Corpus
- Perfil del autor: https://huggingface.co/flintglass
