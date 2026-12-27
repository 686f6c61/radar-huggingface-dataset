# flintglass/PrismSystems-v2-9B

## Resumen

PrismSystems-v2-9B es un adaptador LoRA (PEFT) desarrollado por flintglass sobre el modelo base Qwen/Qwen3.5-9B. Se trata de un ajuste fino especializado en generacion de codigo de sistemas y backend en cinco lenguajes: C++20, Go, Rust, TypeScript y Python con FastAPI. El adaptador se entrena sobre 10.000 tareas verificadas por compiladores reales y sanitizers, lo que reduce el riesgo de codigo sintacticamente valido pero semanticamente incorrecto.

La relevancia del modelo radica en que combina incrementos sustanciales de precision funcional con una reduccion del 34,2% en tokens generados: la tasa de exito macro en los cinco lenguajes sube del 11,60% al 52,10% en evaluacion hold-out (n=1000), manteniendo el contexto y la arquitectura del base. Al ser un adaptador LoRA de aproximadamente 0,5 GB, puede cargarse sobre Qwen/Qwen3.5-9B sin duplicar pesos completos, y existe ademas una version GGUF Q4_K_M de 5,29 GB para llama.cpp y Ollama.

Esta orientado a equipos que necesitan un asistente de codigo local o autoalojado para tareas de backend con verificacion por compilador, no a un modelo generalista: su entrenamiento es exclusivamente sintetico y procede de cinco corpus de alta dificultad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer del modelo base Qwen/Qwen3.5-9B, con adaptador PEFT LoRA |
| Parametros totales | 9B en el modelo base; el adaptador LoRA ocupa 0,5 GB en disco |
| Parametros activos | no disponible (el modelo base no es MoE) |
| Longitud de contexto | no disponible (depende de Qwen/Qwen3.5-9B; no se indica en la model card) |
| Tipos de cuantizacion | version GGUF Q4_K_M (5,29 GB) para llama.cpp/Ollama; el adaptador en safetensors no se cuantiza |
| Idiomas soportados | no disponibles |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (adapter_model.safetensors, PEFT); GGUF en el repo GGUF |

## Arquitectura y entrenamiento

El adaptador LoRA se aplica sobre Qwen/Qwen3.5-9B. No se documentan hiperparametros de LoRA en la informacion proporcionada. El entrenamiento emplea 10.000 tareas sinteticas verificadas en vivo por cinco compiladores y ejecutores de pruebas: GCC g++ 11.4.0 con `-std=c++20 -O2 -Wall -Wextra -Werror -fsanitize=undefined -fno-sanitize-recover=all -D_GLIBCXX_DEBUG`; Go 1.23.4 con `go vet` y `go test -race`; Rust 1.84.0 con `rustc --edition 2021 -D warnings --test` y `#![forbid(unsafe_code)]`; TypeScript 5.7.2 con `tsc --strict --noUncheckedIndexedAccess --noImplicitOverride` y Node.js v22.12.0 `--test`; y Python FastAPI con `TestClient(create_app())`, Pydantic v2 y pruebas HTTP ocultas.

Los datos proceden de cinco corpus publicos Apache-2.0 de flintglass (PrismCpp-Hard-Corpus, PrismGo-Hard-Corpus, PrismRust-Hard-Corpus, PrismTS-Hard-Corpus y PrismFastAPI-Hard-Corpus), sintetizados con profesores permitidos por la licencia Apache-2.0 (`google/gemma-4-26b-a4b-it` y `openai/gpt-oss-120b`). La seleccion del checkpoint se hizo exclusivamente sobre validacion (best_epoch=1), sin sino regresiones en ninguno de los cinco oraculos de compilacion.

## Capacidades

- Generacion de codigo en C++20, Go 1.23.4, Rust 1.84.0 (sin `unsafe`), TypeScript 5.7.2 bajo modo `--strict` y Python con FastAPI/Pydantic v2.
- Cumplimiento de objetivos de compilacion estrictos: `-Werror`, `-fsanitize=undefined`, `rustc -D warnings`, `tsc --strict`, `go vet` y `go test -race`.
- Pruebas unitarias y de integracion generadas junto al codigo, incluidas pruebas divertidas tipo `--test` en Rust y Node 22.
- Implementacion de endpoints FastAPI con validacion Pydantic v2 y pruebas HTTP visibles y ocultas.
- Reduccion de verbosidad en la respuesta: las salidas median cerca de 774 tokens frente a 1176 del base (-34,2%).
- Capacidades heredadas del base no verificadas en la model card (tool calling, razonamiento en varios pasos, multilingue): no disponibles.
- Modo pensamiento y etiquetas think: no disponible en la documentacion.

## Casos de uso

- Generacion de modulos Rust seguros: el modelo produce codigo compilable con `rustc -D warnings` y restriccion `#![forbid(unsafe_code)]`, adecuado para equipos que exigen eliminacion de UB en el CI.
- Servicios backend en FastAPI: genera `create_app()` y rutas Pydantic v2 que superan `TestClient` y pruebas HTTP, util en tareas de refactor automatico o generacion de endpoints.
- Integracion en pipelines de CI/CD: gracias a la reduccion del 34,2% en tokens, el coste por reparacion automatica de builds fallidos baja respecto al base.
- Codigo C++20 con sanitizers: util para escribir componentes que deben compilar con `-Werror` y pasar UBSan y ASan en modo debug.
- Concurrencia en Go: el entrenamiento con `go test -race` ayuda a generar goroutines y primitivas de sincronizacion que no levanten el detector de carreras.
- Herramientas de frontend TypeScript: genera utilidades tipadas que pasan `tsc --strict --noUncheckedIndexedAccess` y pruebas con Node 22.
- Asistencia a migraciones entre lenguajes: al dominar cinco lenguajes con criterios equivalentes de compilacion, puede usarse para reescribir funciones de C++ a Rust o de Go a TypeScript con pruebas generadas.

## Benchmarks y rendimiento

Resultados proporcionados por el autor en evaluacion hold-out (n=1000, misma configuracion base vs entrenado):

| Lenguaje / oraculo | Corpus | n | Base Pass@1 | PrismSystems-v2-9B Pass@1 | Delta | Tokens medios |
|---|---|---:|---:|---:|---:|---:|
| C++20 (`g++ -Werror -fsanitize=undefined -D_GLIBCXX_DEBUG`) | PrismCpp-Hard-Corpus | 200 | 6.00% | 49.50% | +43.50 pts | 1359.3 -> 872.0 |
| Go 1.23.4 (`go vet` + `go test -race`) | PrismGo-Hard-Corpus | 200 | 16.50% | 65.00% | +48.50 pts | 964.6 -> 713.5 |
| Rust 1.84.0 (`rustc -D warnings` + `forbid(unsafe_code)`) | PrismRust-Hard-Corpus | 200 | 2.50% | 28.00% | +25.50 pts | 1265.5 -> 695.0 |
| TypeScript 5.7.2 (`tsc --strict` + Node 22 `--test`) | PrismTS-Hard-Corpus | 200 | 8.00% | 50.50% | +42.50 pts | 1310.1 -> 880.4 |
| Python FastAPI (`TestClient` + Pydantic v2) | PrismFastAPI-Hard-Corpus | 200 | 25.00% | 67.50% | +42.50 pts | 978.8 -> 709.4 |
| Macro 5 lenguajes | — | 1000 | 11.60% | 52.10% | +40.50 pts | 1175.7 -> 774.1 |

No se han publicado resultados de benchmarks generalistas (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM para inferencia: el adaptador en FP16 ocupa ~0,5 GB adicionales sobre el modelo base de 9B (~18 GB en FP16, ~9 GB en 8 bits, ~5-6 GB en 4 bits).
- GGUF Q4_K_M: 5,29 GB en disco; cabe en GPU consumer de 8 GB (RTX 3060 Ti / 4060 Ti 8 GB), 12 GB y superiores.
- GPU recomendadas: RTX 4090 (24 GB) para precision alta; A100 40/80 GB y H100 para despliegue en produccion y batching alto; L4 o A10G para servicio en la nube.
- Opciones de despliegue: transformers + peft (carga del adaptador), llama.cpp y Ollama mediante el repositorio flintglass/PrismSystems-v2-9B-GGUF, y vLLM/TGI si se fusiona el adaptador con el base.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| PrismSystems-v2-9B | 9B (+LoRA) | no disponible | 5 lenguajes compilados | Apache-2.0 | HF (adaptador y GGUF) |
| Qwen/Qwen3.5-9B (base) | 9B | no disponible | Generalista | no disponible | HF |
| Qwen2.5-Coder-7B-Instruct | 7B | 32.768 tokens (referencia de la familia) | Codigo | Apache-2.0 | HF |
| CodeLlama-7B-Instruct | 7B | 16.384 tokens | Codigo | Llama 2 | HF |

La comparativa con otros modelos de codigo de la misma categoria no esta respaldada en la informacion proporcionada; los datos de Qwen2.5-Coder y CodeLlama son de referencia externa y no se contrastan con este adaptador.

## Limitaciones y advertencias

- El benchmark solo cubre tareas autocontenidas de modulo unico: no evalúa sistemas multi-crate, builds de multiples unidades de traduccion ni servicios de red externos.
- Datos de entrenamiento 100% sinteticos generados por profesores; puede haber sesgos de distribucion hacia ejercicios de descifrado, estilo de reproduccion de los profesores y patrones repetidos.
- Riesgo de alucinacion en APIs poco frecuentes, versiones de compiladores distintas a las del entrenamiento (g++ 11.4.0, Go 1.23.4, Rust 1.84.0, TS 5.7.2, Node 22.12.0) y en librerias externas no presentes en los corpus.
- El acierto en Rust es el mas bajo de los cinco lenguajes (28,00%), lo que limita su idoneidad para tareas Rust complejas sin revision humana.
- Idiomas naturales soportados: no disponibles; no hay garantia de calidad multilingue en las instrucciones.
- La licencia Apache-2.0 ampara el adaptador y los corpus, pero el uso comercial depende tambien de la licencia del modelo base Qwen/Qwen3.5-9B.
- No existe ficha de evaluacion de sesgos publicada en esta informacion.
- Es un adaptador PEFT: no es utilizable de forma autonoma sin descargar el modelo base.

## Enlaces

- Hugging Face (adaptador): https://huggingface.co/flintglass/PrismSystems-v2-9B
- GGUF Q4_K_M: https://huggingface.co/flintglass/PrismSystems-v2-9B-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Corpus C++: https://huggingface.co/datasets/flintglass/PrismCpp-Hard-Corpus
- Corpus Go: https://huggingface.co/datasets/flintglass/PrismGo-Hard-Corpus
- Corpus Rust: https://huggingface.co/datasets/flintglass/PrismRust-Hard-Corpus
- Corpus TypeScript: https://huggingface.co/datasets/flintglass/PrismTS-Hard-Corpus
- Corpus FastAPI: https://huggingface.co/datasets/flintglass/PrismFastAPI-Hard-Corpus
