# flintglass/PrismSystems-v2-27B

## Resumen

`PrismSystems-v2-27B` (identificador `flintglass/PrismSystems-v2-27B`, Wave 52) es un adaptador LoRA PEFT sobre el modelo base `Qwen/Qwen3.8-27B`, desarrollado por el usuario flintglass. Su objetivo es especializar el modelo base en generación de código de sistemas y backend en cinco lenguajes de producción —C++20, Go, Rust, TypeScript y Python con FastAPI— con verificación mediante compiladores reales y analizadores estáticos en lugar de evaluación puramente sintáctica.

La propuesta diferencial es la verificación por compilador en vivo: las 10.000 tareas de entrenamiento se validaron simultáneamente con `g++ 11.4.0` (incluyendo `-Werror` y sanitizers UBSan), `go vet` + `go test -race`, `rustc 1.84.0` con `#![forbid(unsafe_code)]`, `tsc --strict` + tests de Node 22, y `TestClient` de FastAPI con Pydantic v2. El adaptador ocupa 0,9 GB en el repositorio y se distribuye bajo licencia Apache-2.0, con una versión GGUF Q4_K_M independiente de 15,84 GB para `llama.cpp` y Ollama.

Su relevancia actual radica en la mejora reportada sobre el modelo base en tareas de lenguajes de sistemas: +25,50 puntos en C++20, +22,00 en Rust y +16,00 en TypeScript, con una reducción media del 23,8% en tokens de salida. El modelo base tiene 27B parámetros y la arquitectura, contexto y parámetros activos del base no están detallados en la información disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (el adaptador se aplica sobre `Qwen/Qwen3.8-27B`) |
| Parametros totales | 27B en el modelo base; el repositorio contiene un adaptador LoRA PEFT de 0,9 GB |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M disponible en el repositorio GGUF independiente |
| Idiomas soportados | no disponibles (los lenguajes de programacion cubiertos son C++20, Go, Rust, TypeScript y Python/FastAPI) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (adaptador LoRA PEFT) y GGUF en el repositorio independiente |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA PEFT entrenado sobre `Qwen/Qwen3.8-27B`. No se especifica en la información proporcionada la arquitectura interna del modelo base ni el ranking o los módulos a los que se aplica la LoRA.

El entrenamiento se realizó sobre 10.000 tareas verificadas con compiladores y sanitizers en vivo, repartidas en cinco corpus Apache-2.0 del propio autor: `PrismCpp-Hard-Corpus`, `PrismGo-Hard-Corpus`, `PrismRust-Hard-Corpus`, `PrismTS-Hard-Corpus` y `PrismFastAPI-Hard-Corpus`. Los datos se sintetizaron con profesores Apache-2.0 (`google/gemma-4-26b-a4b-it` y `openai/gpt-oss-120b`). No se documenta el uso de RLHF o DPO. La selección de checkpoint se hizo estrictamente con el conjunto de validación (`best_epoch=1`), y el autor declara cero regresiones en los cinco compiladores de referencia.

## Capacidades

- Generación de código en C++20 con verificación exitosa bajo `g++-std=c++20 -O2 -Wall -Wextra -Werror -fsanitize=undefined -D_GLIBCXX_DEBUG`.
- Generación de código Go 1.23.4 que pasa `go vet` y `go test -race`.
- Generación de Rust 1.84.0 (edición 2021) sin `unsafe`, compilada con `rustc -D warnings` y tests.
- Generación de TypeScript 5.7.2 bajo `tsc --strict --noUncheckedIndexedAccess --noImplicitOverride` con tests de Node 22.
- Generación de servicios Python FastAPI con Pydantic v2, clases `create_app()` y tests de `TestClient`, incluyendo pruebas HTTP ocultas.
- Reducción del consumo de tokens en las respuestas respecto al modelo base (media de 1079,8 a 823,0 tokens).
- Capacidades conversacionales y de razonamiento heredadas del modelo base (no detalladas en la información disponible).
- No se documentan capacidades de tool calling, agentes, visión, audio ni modo thinking en la información proporcionada.

## Casos de uso

- Generación de módulos C++20 con verificación de compilador en pipelines de integración: válido para producir kernels, utilidades y librerías que deban pasar `-Werror` y UBSan sin revisión manual previa.
- Reescritura de código Rust no seguro hacia código seguro: el modelo se entrenó con `#![forbid(unsafe_code)]`, por lo que resulta adecuado para migrar lógica heredada a Rust idiomático compatible con `rustc -D warnings`.
- Generación de servicios HTTP en Go: uso en microservicios que requieran pasar `go vet` y pruebas de concurrencia con `-race`, reduciendo el trabajo de revisión en revisiones de código.
- Creación de APIs FastAPI con validación estricta: generación de handlers, modelos Pydantic v2 y tests `TestClient` para prototipado rápido o endpoints internos.
- Generación de utilidades TypeScript en equipos frontend o Node con `strict` activado: el entrenamiento con `--noUncheckedIndexedAccess` y `--noImplicitOverride` encaja con codebases Kawri estrictas.
- Automatización de pruebas unitarias: el modelo puede producir baterías de tests que cubran condiciones de concurrencia (`go test -race`) o invariantes (`-fsanitize=undefined`) en un solo paso.
- Migración entre lenguajes: conversión de código entre C++20, Go y Rust manteniendo la verificación por compilador en el lenguaje de destino.
- Asistencia a revisores de código en sistemas críticos: el modelo puede generar parches concretos y respuestas más breves (un 23,8% menos de tokens que el base), lo que reduce el coste de revisión.

## Benchmarks y rendimiento

Resultados de held-out `n=1000` publicados por el autor, comparando modelo base frente a modelo ajustado sobre los mismos conjuntos live-compiler::

| Lenguaje / oráculo | Corpus | n | Base Pass@1 | PrismSystems-v2 Pass@1 | Delta | Tokens medios |
|---|---|---:|---:|---:|---:|---:|
| C++20 (`g++ -Werror -fsanitize=undefined -D_GLIBCXX_DEBUG`) | `PrismCpp-Hard-Corpus` | 200 | 41,50% | 67,00% | +25,50 pts | 1160,3 -> 885,0 |
| Go 1.23.4 (`go vet` + `go test -race`) | `PrismGo-Hard-Corpus` | 200 | 82,00% | 85,50% | +3,50 pts | 863,9 -> 659,9 |
| Rust 1.84.0 (`rustc -D warnings` + `forbid(unsafe_code)`) | `PrismRust-Hard-Corpus` | 200 | 28,50% | 50,50% | +22,00 pts | 1140,9 -> 791,3 |
| TypeScript 5.7.2 (`tsc --strict` + Node 22 `--test`) | `PrismTS-Hard-Corpus` | 200 | 48,50% | 64,50% | +16,00 pts | 1226,6 -> 959,2 |
| Python FastAPI (`TestClient` + Pydantic v2) | `PrismFastAPI-Hard-Corpus` | 200 | 70,50% | 84,00% | +13,50 pts | 1007,5 -> 819,4 |

Macro Pass@1 de los cinco lenguajes: del 54,20% al 70,30% (+16,10 pts). El autor no compara con otros modelos; estos resultados solo son contra el modelo base. No hay datos publicados de MMLU, HumanEval, GSM8K ni otros benchmarks generales en la información disponible.

## Requisitos de hardware

- VRAM para inferencia del modelo base (`Qwen/Qwen3.8-27B`): no disponible en la información proporcionada; depende del formato de cuantización elegido o del checkpoint a precisión completa.
- El adaptador PEFT por sí solo requiere cargar el modelo base completo en memoria; el adaptador ocupa 0,9 GB adicionales.
- Para inferencia local con cuantización Q4_K_M el autor distribuye un GGUF de 15,84 GB (`flintglass/PrismSystems-v2-27B-GGUF`), adecuado para GPUs con 24 GB o superiores (p. ej., RTX 4090, RTX 3090, A5000) o para CPU con suficiente RAM.
- No se especifican GPUs recomendadas para carga en precisión completa (A100, H100, etc.); para el modelo base de 27B se requieren típicamente múltiples aceleradores o cuantización, aunque estos detalles no están documentados aquí.
- Opciones de despliegue: `llama.cpp` y Ollama usando el repositorio GGUF; otros seudores (vLLM, TGI) no están documentados en la información disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

La información proporcionada no incluye comparaciones con modelos de la misma categoría ni de tamaño comparable. La única referencia disponible es el modelo base `Qwen/Qwen3.8-27B`, contra el que el adaptador mejora las métricas reportadas.

| Modelo | Parámetros | Contexto | Benchmark (compilador en vivo, macro 5 lenguajes) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `Qwen/Qwen3.8-27B` (base) | 27B | no disponible | 54,20% Pass@1 | Apache-2.0 | Hugging Face |
| `flintglass/PrismSystems-v2-27B` | 27B (base) + LoRA PEFT 0,9 GB | no disponible | 70,30% Pass@1 | Apache-2.0 | Hugging Face (adaptador y GGUF) |

No se ha identificando un tercer modelo comparable en la información disponible.

## Limitaciones y advertencias

- La evaluación cubre exclusivamente tareas de módulo único autocontenido; sistemas multi-crate, builds con múltiples unidades de traducción y servicios de red externos quedan fuera del alcance evaluado.
- Los conjuntos de entrenamiento y evaluación son sintéticos (generados con profesores Apache-2.0), lo que introduce sesgos propios de la distribución sintética.
- Riesgo de alucinación: al ser una adaptación LoRA sobre un modelo general de 27B, las salidas pueden contener APIs inexistentes, dependencias no documentadas o supuestos erróneos sobre versiones de compiladores y librerías.
- El modelo está optimizado para C++, Go, Rust, TypeScript y FastAPI; fuera de estos ámbitos el comportamiento no se documenta y puede degradarse respecto al base.
- No se documentan idiomas naturales soportados ni capacidades multilingües; los prompts técnicos se han probado en inglés presumiblemente.
- El modelo base y el adaptador se distribuyen bajo Apache-2.0, lo que permite uso comercial, pero las condiciones concretas de redistribución deben verificarse contra la licencia del modelo base (Qwen/Qwen3.8-27B) que el usuario final debe consultar.
- No hay datos de evaluación de capacidades generales (razonamiento, matemáticas, conversación) una vez adaptado el modelo, por lo que no puede asumirse que estas capacidades se preserven íntegramente.
- El repositorio tiene 0 descargas y 0 me gusta en el momento de la consulta; el respaldo de la comunidad es inexistente.

## Enlaces

- Hugging Face del adaptador: https://huggingface.co/flintglass/PrismSystems-v2-27B
- Hugging Face del GGUF: https://huggingface.co/flintglass/PrismSystems-v2-27B-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Corpus de C++: https://huggingface.co/datasets/flintglass/PrismCpp-Hard-Corpus
- Corpus de Go: https://huggingface.co/datasets/flintglass/PrismGo-Hard-Corpus
- Corpus de Rust: https://huggingface.co/datasets/flintglass/PrismRust-Hard-Corpus
- Corpus de TypeScript: https://huggingface.co/datasets/flintglass/PrismTS-Hard-Corpus
- Corpus de FastAPI: https://huggingface.co/datasets/flintglass/PrismFastAPI-Hard-Corpus
