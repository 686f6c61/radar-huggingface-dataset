# flintglass/Gemma-4-26B-A4B-PrismSystems-GGUF

## Resumen

`flintglass/Gemma-4-26B-A4B-PrismSystems-GGUF` es una cuantización en formato GGUF (Q4_K_M) del ajuste fino `flintglass/Gemma-4-26B-A4B-PrismSystems`, derivado del modelo base `google/gemma-4-26b-a4b-it`. Lo desarrolla el usuario de Hugging Face flintglass y está orientado a la generación de código de sistemas y backend en cuatro lenguajes: Go, Rust, TypeScript y Python con FastAPI. El repositorio contiene 25.233.142.046 parámetros en los metadatos del Hub y ocupa 16,8 GB, con el archivo cuantizado Q4_K_M declarado en 15,64 GB.

El ajuste se realizó sobre 10.000 tareas verificadas por compilador en vivo, con validación cruzada mediante las herramientas oficiales de cada lenguaje (`go vet` y `go test -race`, `rustc` con `-D warnings` y `forbid(unsafe_code)`, `tsc --strict` con Node 22 y `TestClient` de FastAPI con Pydantic v2). Según la model card, el modelo mejora el Pass@1 macro de cuatro lenguajes de 57,63 % a 69,63 % sobre un conjunto held-out de 800 tareas y reduce el número medio de tokens de salida un 45,7 %.

Es relevante para equipos que necesitan un modelo de código especializado en backend desplegable en local con llama.cpp u Ollama, con licencia Apache-2.0 en todo el linaje (modelo base, adaptador y corpus de entrenamiento) y con una metodología de evaluación basada en compiladores reales en lugar de heurísticas de similitud textual.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (heredada de `google/gemma-4-26b-a4b-it`; el identificador sugiere mezcla de expertos con 4B activos, no confirmado en la informacion) |
| Parametros totales | 25.233.142.046 (metadatos del Hub) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M (GGUF) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (cuantizacion Q4_K_M, 15,64 GB) |

## Arquitectura y entrenamiento

El modelo es un ajuste fino mediante adaptador PEFT LoRA sobre `google/gemma-4-26b-a4b-it`, posteriormente convertido y cuantizado a GGUF Q4_K_M para su uso con llama.cpp y Ollama. La arquitectura subyacente corresponde al modelo base de Google; la información proporcionada no detalla el tipo de transformer ni si emplea mezcla de expertos, aunque el sufijo A4B del identificador sugiere 4.000 millones de parámetros activos.

El entrenamiento utilizó 10.000 tareas verificadas por compilador en vivo repartidas en cuatro corpus Apache-2.0 propios: `PrismGo-Hard-Corpus`, `PrismRust-Hard-Corpus`, `PrismTS-Hard-Corpus` y `PrismFastAPI-Hard-Corpus`. Los datos se sintetizaron con profesores Apache-2.0 (`google/gemma-4-26b-a4b-it` y `openai/gpt-oss-120b`). La selección de checkpoint se hizo exclusivamente sobre validación (`best_epoch=1`) y la model card declara cero regresiones en los cuatro compiladores. No se indica número de tokens de entrenamiento, composición detallada del dataset ni si se aplicaron RLHF o DPO.

## Capacidades

- Generación de código en Go, Rust, TypeScript y Python con FastAPI, con verificación frente a los compiladores oficiales de cada lenguaje.
- Programación concurrente en Go con detección de condiciones de carrera (`go test -race`).
- Código Rust seguro, restringido a `#![forbid(unsafe_code)]` y compilado con `-D warnings`.
- TypeScript estricto con `--strict`, `--noUncheckedIndexedAccess` y `--noImplicitOverride`, más pruebas con el runner de Node 22.
- Construcción de APIs FastAPI con Pydantic v2 y pruebas HTTP mediante `TestClient`.
- Reducción del número de tokens generados (45,7 % menos de media en el conjunto de evaluación), lo que favorece respuestas más concisas.
- Conversacional (etiqueta `conversational` en el Hub) y compatible con endpoints.
- Capacidades de tool calling, agentes, visión, audio o modo de razonamiento: no disponibles en la información proporcionada.

## Casos de uso

- Generación de servicios Go concurrentes: el modelo está entrenado con verificación de `go test -race`, por lo que es adecuado para producir worker pools, servidores HTTP y código con cancelación de contexto que pase la detección de carreras sin revisión manual extensa.
- Implementación de librerías Rust sin `unsafe`: la restricción `forbid(unsafe_code)` en el entrenamiento lo hace útil para módulos de sistemas en los que la política del proyecto prohíbe código inseguro.
- Desarrollo de frontend y utilidades en TypeScript con tipado estricto: útil en proyectos con `strict` y `noUncheckedIndexedAccess` activados, donde otros modelos generan código que no compila bajo esas banderas.
- Creación de endpoints FastAPI con validación Pydantic: adecuado para prototipar APIs REST con modelos de datos y pruebas HTTP, dado que el entrenamiento incluyó `TestClient` y pruebas ocultas.
- Asistente de código en IDE con despliegue local: al estar en GGUF Q4_K_M, puede ejecutarse en una estación de trabajo sin GPU de datacenter, ofreciendo autocompletado y generación de funciones sin enviar código a servicios externos.
- Integración en pipelines de CI para generación y corrección de parches: el modelo puede proponer cambios en los cuatro lenguajes y el pipeline verifica con los compiladores reales, aprovechando que el entrenamiento se basó en oráculos de compilación.
- Migración entre lenguajes: tareas de traducción de lógica entre Go, Rust, TypeScript y Python, con conocimiento de las convenciones de concurrencia y tipado de cada ecosistema.

## Benchmarks y rendimiento

Resultados held-out declarados en la model card (n=800, comparación base frente a ajustado):

| Lenguaje / oráculo | Corpus | n | Base Pass@1 | Ajustado Pass@1 | Delta | Tokens medios |
|---|---|---:|---:|---:|---:|---:|
| Go 1.23.4 (`go vet` + `go test -race`) | PrismGo-Hard-Corpus | 200 | 75,50 % | 83,50 % | +8,00 pts | 1518,6 -> 765,8 |
| Rust 1.84.0 (`rustc -D warnings` + `forbid(unsafe_code)`) | PrismRust-Hard-Corpus | 200 | 44,00 % | 54,00 % | +10,00 pts | 1501,8 -> 785,8 |
| TypeScript 5.7.2 (`tsc --strict` + Node 22 `--test`) | PrismTS-Hard-Corpus | 200 | 46,00 % | 59,50 % | +13,50 pts | 1650,4 -> 960,2 |
| Python FastAPI (`TestClient` + Pydantic v2) | PrismFastAPI-Hard-Corpus | 200 | 65,00 % | 81,50 % | +16,50 pts | 1653,6 -> 923,9 |
| Macro de cuatro lenguajes | — | 800 | 57,63 % | 69,63 % | +12,00 pts | 1581,1 -> 858,9 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 16 GB para el archivo Q4_K_M de 15,64 GB, más overhead de contexto KV; con contexto largo puede requerir 18-24 GB.
- GPU recomendadas: A100 40/80 GB, H100, L40S o RTX 4090 (24 GB) para el archivo completo en una sola GPU; GPUs de 16 GB como RTX 4080 pueden funcionar con contexto reducido.
- Cabe en GPU de consumo: sí, en RTX 4090 y RTX 4080 con contexto moderado; en GPUs de 12 GB requeriría cuantizaciones más agresivas no publicadas en este repositorio.
- Opciones de despliegue: llama.cpp (`llama-cli -hf ...`), Ollama (`ollama run hf.co/...`); compatible con endpoints. No se mencionan vLLM ni TGI en la información disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento en código | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Gemma-4-26B-A4B-PrismSystems-GGUF | 25,2B (total) | no disponible | Macro Pass@1 69,63 % en 4 lenguajes (evaluación propia) | Apache-2.0 | GGUF en HF; adaptador LoRA en HF |
| google/gemma-4-26b-a4b-it (base) | 25,2B (total) | no disponible | Macro Pass@1 57,63 % en la misma evaluación | Apache-2.0 (según el linaje declarado) | HF |
| openai/gpt-oss-120b (profesor usado en síntesis) | no disponible | no disponible | no disponible | Apache-2.0 (según la model card) | no disponible |

La comparación con alternativas de la misma categoría (modelos de código de ~25B en GGUF) no está disponible en la información proporcionada; los únicos puntos de referencia son el modelo base y el profesor empleado para generar los datos sintéticos.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles; al derivar de un modelo base de Google y de datos sintéticos generados por profesores, puede heredar sesgos de ambos.
- Riesgo de alucinación: presente como en cualquier modelo generativo; la verificación por compilador reduce errores sintácticos, pero no garantiza corrección semántica.
- Alcance de la evaluación: la model card advierte de que las pruebas cubren tareas de un solo módulo por lenguaje; monorepos multi-crate/multi-paquete y servicios de red externos quedan fuera del benchmark.
- Distribución sintética: el entrenamiento se basa íntegramente en datos sintéticos, lo que puede limitar la generalización a código propietario o convenciones poco representadas.
- Contexto e idiomas: la longitud de contexto y los idiomas soportados no están documentados en la información disponible, lo que impide garantizar un comportamiento multilingüe más allá del código.
- Licencia: Apache-2.0 en el repositorio, el adaptador y los corpus; el uso comercial está permitido siempre que se respeten las condiciones de atribución de Apache-2.0 y las del modelo base.
- Cuantización: Q4_K_M introduce pérdida de precisión frente al modelo en bf16/fp16; los resultados de benchmarks se publicaron para el modelo ajustado, no necesariamente para esta cuantización.
- Repositorio recién creado (0 descargas, 0 likes en el momento de la consulta): no hay validación comunitaria independiente de los resultados declarados.

## Enlaces

- Repositorio GGUF: https://huggingface.co/flintglass/Gemma-4-26B-A4B-PrismSystems-GGUF
- Adaptador LoRA fuente: https://huggingface.co/flintglass/Gemma-4-26B-A4B-PrismSystems
- Modelo base: https://huggingface.co/google/gemma-4-26b-a4b-it
- Corpus de entrenamiento: https://huggingface.co/datasets/flintglass/PrismGo-Hard-Corpus
- Corpus de entrenamiento: https://huggingface.co/datasets/flintglass/PrismRust-Hard-Corpus
- Corpus de entrenamiento: https://huggingface.co/datasets/flintglass/PrismTS-Hard-Corpus
- Corpus de entrenamiento: https://huggingface.co/datasets/flintglass/PrismFastAPI-Hard-Corpus
