# flintglass/PrismSystems-v2-27B-GGUF

## Resumen
PrismSystems-v2-27B-GGUF es una versión cuantizada en formato GGUF (Q4_K_M) del modelo PrismSystems-v2-27B de Flintglass, un ajuste fino (LoRA PEFT) sobre Qwen/Qwen3.8-27B orientado a especialización en cinco lenguajes y stacks de backend: C++20, Go 1.23, Rust 1.84, TypeScript 5.7 y Python con FastAPI y Pydantic v2. El problema que aborda es la generación de código de sistemas y backend verificable a nivel de herramienta (compilador, linter, sanitizadores y tests), reduciendo errores típicos que otros modelos genéricos cometen en Rust o C++ moderno.

El ajuste se realizó sobre 10.000 tareas verificadas en vivo por sus compiladores oficiales, procedentes de cinco corpus propios de Flintglass (PrismCpp-Hard-Corpus, PrismGo-Hard-Corpus, PrismRust-Hard-Corpus, PrismTS-Hard-Corpus y PrismFastAPI-Hard-Corpus). El modelo base tiene 27.320.697.856 parámetros y el repo GGUF ocupa 17,0 GB, con un único archivo Q4_K_M de 15,84 GB.

Es relevante ahora porque publica lo que el autor denomina resultados verificados en 5 lenguajes sobre un conjunto retenido de 1.000 tareas, con mejora macro de Pass@1 de 54,20 % a 70,30 % (+16,10 puntos) y una reducción media de tokens de salida del 23,8 %, bajo licencia Apache-2.0 íntegra. La ficha documenta tanto el rendimiento declarado como sus limitaciones (evaluación sobre tareas sintéticas, de un solo módulo).

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen/Qwen3.8-27B; detalles concretos no disponibles) |
| Parámetros totales | 27.320.697.856 |
| Parámetros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | Q4_K_M (único archivo publicado en el repo GGUF: 15,84 GB) |
| Idiomas soportados | no disponibles (los tags de modelo no listan idiomas; el ajuste está orientado a código) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (repo GGUF); adapter PEFT LoRA en el repo original PrismSystems-v2-27B |

Nota: el repositorio GGUF ocupa 17,0 GB totales, coheren con un archivo Q4_K_M de 15,84 GB más metadatos y ficheros auxiliares.

## Arquitectura y entrenamiento
El modelo es un ajuste fino de tipo LoRA PEFT sobre Qwen/Qwen3.8-27B (27,3 mil millones de parámetros), cuantizado después a GGUF Q4_K_M para inferencia con llama.cpp y Ollama. No se documenta en la información disponible una modificación estructural de la arquitectura ni datos sobre la composición del corpus de preentrenamiento del base.

El entrenamiento se realizó sobre 10.000 tareas verificadas por compilador y runtime en cinco stacks: C++20 con `g++ 11.4.0` (`-std=c++20 -O2 -Wall -Wextra -Werror -fsanitize=undefined -fno-sanitize-recover=all -D_GLIBCXX_DEBUG`), Go 1.23.4 con `go vet` y `go test -race`, Rust 1.84.0 con `rustc --edition 2021 -D warnings --test` y `#![forbid(unsafe_code)]`, TypeScript 5.7.2 con `tsc --strict --noUncheckedIndexedAccess --noImplicitOverride` y pruebas en Node.js v22.12.0, y FastAPI en Python con `TestClient(create_app())`, Pydantic v2 y pruebas HTTP visibles y ocultas.

El autor declara selección de checkpoint estricta usando solo validación (`best_epoch=1`) y cero regresiones frente al base en los cinco compiladores en vivo. Los datos provienen de corpus sintéticos Apache-2.0 generados con profesores gratitude Apache-2.0 (`google/gemma-4-26b-a4b-it`, `openai/gpt-oss-120b`). No se documenta RLHF ni DPO en la información disponible.

## Capacidades
- Generación de código en C++20, Go 1.23, Rust 1.84, TypeScript 5.7 y Python con FastAPI/Pydantic v2, con énfasis en código que compila sin warnings y pasa sanitizadores.
- Generación de código Rust respetando `#![forbid(unsafe_code)]`.
- Generación de código Go verificado frente a `go vet` y pruebas con detector de carreras (`go test -race`).
- Generación de código TypeScript en modo estricto, compatible con pruebas de Node.js.
- Generación de APIs FastAPI con modelos Pydantic v2 y pruebas HTTP (TestClient).
- Capacidad conversacional (tag `conversational` del modelo).
- Compatibilidad con endpoints de inferencia (tag `endpoints_compatible`).
- No se documentan capacidades de tool calling, agentes multi-paso, visión, audio ni modo de razonamiento extendido en la información disponible.

## Casos de uso
- Generación de utilidades y estructuras de datos en C++20 (por ejemplo, una caché LRU header-only con operaciones O(1)): el modelo fue entrenado con GNU g++, `-Werror` y `-fsanitize=undefined`, por lo que es adecuado para producir código que compila limpiamente bajo requisitos estrictos de warnings.
- Revisión y reescritura de módulos Rust: la inclusión de `#![forbid(unsafe_code)]` y `rustc -D warnings` en el entrenamiento permite usarlo para endurecer módulos existentes y eliminar código unsafe o warnings.
- Servicios HTTP de backend en Go con concurrencia: el uso de `go test -race` en el ajuste lo hace útil para redactar handlers y trabajadores concurrentes que deben pasar el detector de carreras antes de integrarse en CI.
- Generación de APIs FastAPI: el modelo puede crear endpoints con esquemas Pydantic v2 y pruebas `TestClient`, útil para prototipado de servicios internos y definición de contratos HTTP antes de la implementación manual.
- Code review asistido en pipelines de CI: pese a no documentar tool calling, puede usarse como paso de generación de parches verificados por el propio compilador en el job de CI, aprovechando la reducción media del 23,8 % en tokens de salida declarada por el autor.
- Migración o portado entre lenguajes de sistemas (C++/Rust/Go/TS): la combinación en un único modelo de especialización en cinco stacks permite proponer equivalentes idiomáticos en cada uno, aunque el entrenamiento se hizo sobre tareas de un solo módulo.

## Benchmarks y rendimiento

Resultados declarados por el autor sobre un conjunto retenido de 1.000 tareas (200 por lenguaje) comparando el modelo base y el ajustado en el mismo entorno:

| Lenguaje / oráculo | Corpus | Held-Out n | Pass@1 base | Pass@1 PrismSystems-v2-27B | Delta | Tokens medios |
|---|---|---:|---:|---:|---:|---:|
| C++20 (`g++ -Werror -fsanitize=undefined -D_GLIBCXX_DEBUG`) | flintglass/PrismCpp-Hard-Corpus | 200 | 41,50 % | 67,00 % | +25,50 pts | 1160,3 -> 885,0 |
| Go 1.23.4 (`go vet` + `go test -race`) | flintglass/PrismGo-Hard-Corpus | 200 | 82,00 % | 85,50 % | +3,50 pts | 863,9 -> 659,9 |
| Rust 1.84.0 (`rustc -D warnings` + `forbid(unsafe_code)`) | flintglass/PrismRust-Hard-Corpus | 200 | 28,50 % | 50,50 % | +22,00 pts | 1140,9 -> 791,3 |
| TypeScript 5.7.2 (`tsc --strict` + Node 22 `--test`) | flintglass/PrismTS-Hard-Corpus | 200 | 48,50 % | 64,50 % | +16,00 pts | 1226,6 -> 959,2 |
| Python FastAPI (`TestClient` + Pydantic v2) | flintglass/PrismFastAPI-Hard-Corpus | 200 | 70,50 % | 84,00 % | +13,50 pts | 1007,5 -> 819,4 |

Agregados declarados: Pass@1 macro en 5 lenguajes de 54,20 % a 70,30 % (+16,10 puntos) y reducción media de tokens de salida del 23,8 % (1079,8 -> 823,0). Estos resultados corresponden a tareas sintéticas de un solo módulo y no cubren sistemas de build multi-crate/multi-TU ni servicios de red externos, según la propia model card.

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware
- VRAM estimada para Q4_K_M con 27,3 mil millones de parámetros: aproximadamente 15,8 a 17 GB solo de pesos; añadir 2 a 6 GB extra para caché KV según longitud de contexto (no documentada por el autor). Planificar 20 a 24 GB en la práctica para contextos moderados.
- GPU de datacenter recomendadas: A100 40/80 GB, H100 80 GB o L40S 48 GB, con holgura para contexto largo y lotes concurrentes.
- GPU consumer: cabe en GPUs con 24 GB (RTX 3090, RTX 4090) con margen limitado; en RTX 5090 (32 GB) trabaja con holgura. En tarjetas de 16 GB no cabe el archivo completo en VRAM y requeriría offload a CPU, con caída significativa de rendimiento.
- Opciones de despliegue: llama.cpp (`llama-cli -hf flintglass/PrismSystems-v2-27B-GGUF:Q4_K_M`), Ollama (`ollama run hf.co/flintglass/PrismSystems-v2-27B-GGUF:Q4_K_M`). En vLLM y TGI el soporte GGUF ha de verificarse con la versión concreta del runtime; el repo no publica safetensors cuantizados alternativa.
- Latencia y throughput: no disponibles. La única métrica de eficiencia publicada es la reducción media de tokens de salida (23,8 %), no latencia ni tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento publicado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| PrismSystems-v2-27B-GGUF (Q4_K_M) | 27,3 B | no disponible | Pass@1 70,30 % macro en 5 lenguajes (retenido, n=1000; verificación por compilador) | Apache-2.0 | HF (GGUF Q4_K_M); adapter LoRA en repo original |
| Qwen/Qwen3.8-27B (modelo base) | 27,3 B | no disponible | Pass@1 54,20 % macro en el mismo conjunto retenido | no disponible en la información | HF |
| Qwen2.5-Coder de 32 B | no disponible en esta búsqueda | no disponible | no disponible | no disponible en esta búsqueda | HF |

No se han localizado datos de benchmarks comparables para otros modelos de la misma categoría en la información disponible, más allá del propio base Qwen/Qwen3.8-27B usado como referencia en el conjunto retenido.

## Limitaciones y advertencias
- Los datos de entrenamiento son sintéticos (generados con profesores `google/gemma-4-26b-a4b-it` y `openai/gpt-oss-120b`), lo que puede inducir modos de fallo propios de las distribuciones sintéticas y sesgos heredados de los profesores.
- La evaluación cubre solo tareas autocontenidas de un único módulo; los sistemas multi-crate, multi-TU, con servicios de red externos o con generadores de build complejos quedan fuera del alcance del benchmark declarado.
- No hay información disponible sobre idiomas soportados distintos del inglés o del código; el modelo está especializado en programación, no en tareas generales.
- No se documenta la longitud de contexto real del base ni su degradación por cuantización; usar Q4_K_M implica pérdida de precisión frente a pesos fp16/bf16.
- No se documenta soporte de tool calling, ni de agentes, ni de modo de razonamiento, por lo que conviene no asumirlos en producción.
- Las cifras de Pass@1 son declaradas por el autor y medidas con un oráculo de compilador en vivo; las métricas no son directamente comparables con HumanEval, MBPP u otros benchmarks estándar.
- El modelo tiene 0 descargas y 0 likes en el repositorio, y fue creado y actualizado el 2026-12-28, por lo que carece de validación independiente de la comunidad.
- Licencia Apache-2.0: uso comercial permitido siempre que se cumplan las cláusulas de atribución y se incluya el aviso de licencia; verificar además la licencia del modelo base Qwen/Qwen3.8-27B, no detallada en esta información.
- Riesgo de alucinación de APIs, funciones de librería o sintaxis no verosímil: la supervisión por compilador solo se aplicó durante el entrenamiento; en inferencia conviene integrar compilación y tests para filtrar salidas.

## Enlaces
- Modelo GGUF en Hugging Face: https://huggingface.co/flintglass/PrismSystems-v2-27B-GGUF
- Adapter LoRA original (PrismSystems-v2-27B): https://huggingface.co/flintglass/PrismSystems-v2-27B
- Modelo base Qwen/Qwen3.8-27B: https://huggingface.co/Qwen/Qwen3.8-27B
- Corpus C++: https://huggingface.co/datasets/flintglass/PrismCpp-Hard-Corpus
- Corpus Go: https://huggingface.co/datasets/flintglass/PrismGo-Hard-Corpus
- Corpus Rust: https://huggingface.co/datasets/flintglass/PrismRust-Hard-Corpus
- Corpus TypeScript: https://huggingface.co/datasets/flintglass/PrismTS-Hard-Corpus
- Corpus FastAPI: https://huggingface.co/datasets/flintglass/PrismFastAPI-Hard-Corpus
- Papers, blogs, repositorios de código o demos adicionales: no disponibles en la información proporcionada.
