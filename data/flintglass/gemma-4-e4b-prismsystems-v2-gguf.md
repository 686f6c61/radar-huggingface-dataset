# flintglass/Gemma-4-E4B-PrismSystems-v2-GGUF

## Resumen

`flintglass/Gemma-4-E4B-PrismSystems-v2-GGUF` es la version cuantizada en GGUF (Q4_K_M) del ajuste fino `flintglass/Gemma-4-E4B-PrismSystems-v2`, un LoRA PEFT entrenado sobre `google/gemma-4-e4b-it`. El objetivo del ajuste es convertir un modelo generalista de ~4.000 millones de parametros efectivos en un especialista en generacion de codigo de sistemas y backend en cinco lenguajes: C++20, Go, Rust, TypeScript y Python con FastAPI.

La propuesta diferencial es el metodo de entrenamiento: 10.000 tareas filtradas por compiladores reales y sanitizadores (g++ 11.4.0 con `-Werror` y UBSan, `go vet` + `go test -race`, `rustc` con `#![forbid(unsafe_code)]`, `tsc --strict` con Node 22 y `TestClient` de FastAPI con Pydantic v2). Segun el autor, esto eleva la tasa de acierto macro en cinco lenguajes del 19,40 % al 55,60 % sobre 1.000 tareas held-out, reduciendo ademas la longitud media de salida un 46,2 %.

Es relevante ahora porque demuestra un patron replicable de destilacion verificado por compilador sobre un modelo base pequeno y con licencia permisiva (Apache-2.0), empaquetado en Q4_K_M para ejecucion local con llama.cpp u Ollama en hardware de consumo. El repo ocupa 5,3 GB y el archivo GGUF declarado 4,94 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (heredada del modelo base `google/gemma-4-e4b-it`; no se detalla en la model card) |
| Parametros totales | 7.463.013.674 (metadatos del Hub para los pesos completos; el GGUF almacena ~4B efectivos segun el nombre E4B) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M (unica cuantizacion publicada en este repo) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (llama.cpp, Ollama) |

## Arquitectura y entrenamiento

La model card no describe la arquitectura interna del modelo base; se limita a identificar `google/gemma-4-e4b-it` como punto de partida y el adaptador LoRA PEFT `flintglass/Gemma-4-E4B-PrismSystems-v2` como artefacto fuente. El proceso de ajuste se apoya en cinco corpus propios bajo Apache-2.0 (`PrismCpp-Hard-Corpus`, `PrismGo-Hard-Corpus`, `PrismRust-Hard-Corpus`, `PrismTS-Hard-Corpus`, `PrismFastAPI-Hard-Corpus`), sintetizados con profesores Apache-2.0: `google/gemma-4-26b-a4b-it` y `openai/gpt-oss-120b`.

El elemento tecnico distintivo es la verificacion en vivo por compilador y sanitizador como criterio de calidad de los datos. Cada tarea se valida simultaneamente con la cadena de herramientas oficial del lenguaje: C++20 con `-std=c++20 -O2 -Wall -Wextra -Werror -fsanitize=undefined -fno-sanitize-recover=all -D_GLIBCXX_DEBUG`; Go 1.23.4 con `go vet` y `go test -race`; Rust 1.84.0 con `rustc --edition 2021 -D warnings --test` y `#![forbid(unsafe_code)]`; TypeScript 5.7.2 con `tsc --strict --noUncheckedIndexedAccess --noImplicitOverride` y Node 22.12.0 `--test`; y Python FastAPI con `TestClient(create_app())`, Pydantic v2 y tests HTTP ocultos. La seleccion de checkpoint se hizo exclusivamente sobre validacion (`best_epoch=1`), sin regresiones en ninguno de los cinco compiladores. No se menciona RLHF ni DPO.

## Capacidades

- Generacion de codigo en C++20, Go 1.23.4, Rust 2021, TypeScript 5.7.2 y Python con FastAPI.
- Cumplimiento estricto de compilacion sin avisos: escritura pensada para `-Werror`, `-D warnings`, `--strict` y `go vet`.
- Codigo Rust sin `unsafe` por construccion (`#![forbid(unsafe_code)]`).
- Concurrencia verificable en Go bajo el detector de carreras (`go test -race`).
- Definicion de API HTTP con FastAPI y validacion de esquemas mediante Pydantic v2.
- Reduccion de verbosidad en la salida: media de 928,6 tokens frente a 1.725,5 del modelo base, lo que favorece respuestas completas y concisas.
- Soporte conversacional (etiqueta `conversational` y `endpoints_compatible` en los tags del Hub).
- Capacidades multilingues, vision, audio, tool calling y modo razonamiento: no disponibles en la informacion proporcionada.

## Casos de uso

- Generacion de cabeceras y modulos C++20 sin avisos: el modelo esta ajustado con `-Wall -Wextra -Werror` y UBSan activos, por lo que resulta adecuado para producir utilidades autocontenidas (por ejemplo, una cache LRU header-only con `get`/`put` en O(1)) que compilan a la primera en un pipeline de CI.
- Servicios de backend en Go con concurrencia: la validacion con `go vet` y `go test -race` permite usar el modelo para esbozar handlers y workers concurrentes que pasan el detector de carreras, reduciendo el ciclo de revision manual.
- Componentes Rust seguros: el entrenamiento con `#![forbid(unsafe_code)]` y `-D warnings` hace al modelo util para generar modulos de biblioteca que cumplen la politica de "zero unsafe" de un proyecto.
- APIs HTTP tipadas con FastAPI y Pydantic v2: el modelo puede redactar endpoints con modelos de datos validados y pruebas con `TestClient`, apropiado para prototipar microservicios en pocos minutos.
- Codigo frontend o de tooling en TypeScript estricto: el ajuste con `--strict --noUncheckedIndexedAccess --noImplicitOverride` permite generar utilidades y adaptadores que pasan `tsc` sin retoques.
- Ejecucion local en portatiles o estaciones de trabajo sin GPU dedicada: al estar en Q4_K_M (4,94 GB) y formato GGUF, se puede desplegar con Ollama o llama.cpp para asistencia de codigo offline, sin enviar codigo propietario a servicios externos.
- Evaluacion comparativa de tecnicas de destilacion verificada por compilador: investigadores pueden reproducir el pipeline sobre los cinco corpus Apache-2.0 publicados por el autor.

## Benchmarks y rendimiento

Resultados held-out verificados en vivo (`n=1000`, 200 tareas por lenguaje, comparacion identica entre base y modelo entrenado):

| Lenguaje / oraculo | Corpus fuente | n | Base Pass@1 | PrismSystems-v2 Pass@1 | Delta | Tokens medios (base -> ajustado) |
|---|---|---:|---:|---:|---:|---:|
| C++20 (`g++ -Werror -fsanitize=undefined -D_GLIBCXX_DEBUG`) | `flintglass/PrismCpp-Hard-Corpus` | 200 | 13,00 % | 48,50 % | +35,50 pts | 1727,8 -> 1043,4 |
| Go 1.23.4 (`go vet` + `go test -race`) | `flintglass/PrismGo-Hard-Corpus` | 200 | 35,50 % | 74,50 % | +39,00 pts | 1791,5 -> 790,5 |
| Rust 1.84.0 (`rustc -D warnings`, `forbid(unsafe_code)`) | `flintglass/PrismRust-Hard-Corpus` | 200 | 7,50 % | 33,50 % | +26,00 pts | 1720,2 -> 880,7 |
| TypeScript 5.7.2 (`tsc --strict`, Node 22 `--test`) | `flintglass/PrismTS-Hard-Corpus` | 200 | 4,00 % | 48,50 % | +44,50 pts | 1731,6 -> 1014,3 |
| Python FastAPI (`TestClient`, Pydantic v2) | `flintglass/PrismFastAPI-Hard-Corpus` | 200 | 37,00 % | 73,00 % | +36,00 pts | 1656,4 -> 914,2 |

Agregado macro de los cinco lenguajes: 19,40 % -> 55,60 % (+36,20 puntos). Reduccion media de tokens de salida: 1725,5 -> 928,6 (+46,2 % de reduccion). No se han publicado resultados de benchmarks generalistas (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 5-6 GB con Q4_K_M (archivo de 4,94 GB mas overhead de contexto KV).
- Cabe en GPUs de consumo: si, en tarjetas con 8 GB o mas de VRAM (por ejemplo RTX 3060 Ti, RTX 4060, RTX 3070). En 6 GB puede requerir offload parcial de capas a CPU o contextos reducidos.
- GPUs de datacenter recomendadas para mayor throughput: A100, H100, L40S, aunque el tamano del modelo hace que sea un caso de uso de inferencia local mas que de servidor.
- Opciones de despliegue: llama.cpp (`llama-cli`, `llama-server`), Ollama (`ollama run hf.co/...`). Otros runners como vLLM o TGI no se mencionan en la model card y su soporte para este GGUF no esta confirmado.
- Latencia y throughput estimados: no disponibles. El unico dato de rendimiento indirecto es la reduccion del 46,2 % en tokens generados por tarea, lo que se traduce proporcionalmente en menor tiempo de respuesta.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en codigo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `flintglass/Gemma-4-E4B-PrismSystems-v2-GGUF` | ~4B efectivos (7,46B en pesos completos) | no disponible | Macro 5 lenguajes Pass@1 55,60 % | Apache-2.0 | GGUF Q4_K_M en el Hub |
| `google/gemma-4-e4b-it` (base) | misma arquitectura que el ajuste | no disponible | Macro 5 lenguajes Pass@1 19,40 % en el mismo harness | Apache-2.0 | Peso completo en el Hub |
| `flintglass/Gemma-4-E4B-PrismSystems-v2` (adaptador PEFT) | LoRA sobre el base | no disponible | Identico al GGUF en precision completa | Apache-2.0 | Adaptador PEFT en el Hub |

No se dispone de datos publicados para comparar con otros modelos de codigo de tamano similar (CodeQwen, Qwen2.5-Coder 7B, DeepSeek-Coder 6.7B u otros) bajo el mismo harness de verificacion en vivo.

## Limitaciones y advertencias

- El alcance del benchmark se limita a tareas autocontenidas de un solo modulo; no cubre sistemas de build multi-crate ni multi-unidad de traduccion, ni servicios de red externos.
- Los datos de entrenamiento son sinteticos, generados por profesores (`gpt-oss-120b`, `gemma-4-26b-a4b-it`); existe riesgo de heredar sesgos o patrones repetitivos de esos profesores.
- Las tasas Pass@1 absolutas siguen siendo moderadas en Rust (33,50 %) y C++20 (48,50 %): no es un sustituto de revision humana en produccion.
- Riesgo de alucinacion en APIs, funciones de biblioteca o flags de compilador no presentes en los corpus; conviene compilar siempre antes de aceptar la salida.
- No se documentan los idiomas naturales soportados, la longitud de contexto ni la arquitectura interna del modelo base; los metadatos del Hub para estos campos estan ausentes.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: no hay validacion independiente de la comunidad sobre los resultados declarados.
- Aunque la licencia es Apache-2.0 (permite uso comercial), el modelo base `google/gemma-4-e4b-it` puede arrastrar terminos adicionales que deben revisarse antes de un despliegue comercial.

## Enlaces

- Repositorio GGUF: https://huggingface.co/flintglass/Gemma-4-E4B-PrismSystems-v2-GGUF
- Adaptador PEFT fuente: https://huggingface.co/flintglass/Gemma-4-E4B-PrismSystems-v2
- Modelo base: https://huggingface.co/google/gemma-4-e4b-it
- Corpus C++: https://huggingface.co/datasets/flintglass/PrismCpp-Hard-Corpus
- Corpus Go: https://huggingface.co/datasets/flintglass/PrismGo-Hard-Corpus
- Corpus Rust: https://huggingface.co/datasets/flintglass/PrismRust-Hard-Corpus
- Corpus TypeScript: https://huggingface.co/datasets/flintglass/PrismTS-Hard-Corpus
- Corpus FastAPI: https://huggingface.co/datasets/flintglass/PrismFastAPI-Hard-Corpus
