# flintglass/PrismSystems-9B

## Resumen

PrismSystems-9B es un adaptador LoRA (PEFT) desarrollado por flintglass que convierte el modelo base Qwen/Qwen3.5-9B en un especialista en generación de código para cuatro lenguajes de backend: Go, Rust, TypeScript y Python con FastAPI. El adaptador se entrenó sobre 10.000 tareas sintéticas verificadas por compiladores reales (go vet, rustc, tsc y TestClient de FastAPI), lo que garantiza que las soluciones generadas compilan y pasan pruebas automatizadas.

El modelo resuelve el problema de la fiabilidad del código generado en entornos de producción: en lugar de evaluar solo la corrección sintáctica, cada muestra del corpus de entrenamiento fue validada por el compilador y el runner de pruebas oficial de cada lenguaje. La mejora reportada es sustancial: el Pass@1 macro en cuatro lenguajes pasa del 15,12 % en el modelo base al 55,13 % tras el ajuste, con una reducción del 31,9 % en tokens de salida.

Es relevante porque demuestra un enfoque de ajuste fino verificado por compilador con licencia Apache-2.0 en todo el pipeline (modelo base, corpus y adaptador), y porque el adaptador ocupa solo 0,5 GB, lo que facilita su distribución e integración sobre el modelo base de 9B parámetros.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (modelo base Qwen/Qwen3.5-9B) con adaptador LoRA (PEFT) |
| Parametros totales | No disponible (adaptador LoRA; el modelo base es de 9B) |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible en el adaptador; existe una versión GGUF Q4_K_M (5,29 GB) en flintglass/PrismSystems-9B-GGUF |
| Idiomas soportados | No disponibles (orientado a lenguajes de programación: Go, Rust, TypeScript, Python) |
| Licencia | Apache-2.0 |
| Formato de pesos | PEFT/safetensors (adaptador LoRA); GGUF Q4_K_M en el repositorio GGUF |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA entrenado sobre Qwen/Qwen3.5-9B, un transformer de 9.000 millones de parámetros. El adaptador se distribuye en formato PEFT y se carga sobre el modelo base con la librería `peft` de Hugging Face. El repositorio del adaptador ocupa 0,5 GB, coherente con un conjunto de matrices LoRA de rango bajo en lugar de pesos completos.

El entrenamiento se realizó sobre 10.000 tareas verificadas en vivo por compiladores y runners de pruebas oficiales: Go 1.23.4 con `go vet` y `go test -race`, Rust 1.84.0 con `rustc --edition 2021 -D warnings --test` y `#![forbid(unsafe_code)]`, TypeScript 5.7.2 con `tsc --strict --noUncheckedIndexedAccess --noImplicitOverride` y Node.js v22.12.0 `--test`, y Python FastAPI con `TestClient(create_app())`, Pydantic v2 y pruebas HTTP visibles y ocultas. Los corpus de entrenamiento son cuatro datasets propios de flintglass (PrismGo-Hard-Corpus, PrismRust-Hard-Corpus, PrismTS-Hard-Corpus y PrismFastAPI-Hard-Corpus), sintetizados con profesores Apache-2.0 (google/gemma-4-26b-a4b-it y openai/gpt-oss-120b). La selección de checkpoint se hizo estrictamente sobre validación (`best_epoch=1`), sin regresiones en ninguno de los cuatro compiladores.

## Capacidades

- Generación de código en Go, Rust, TypeScript y Python (FastAPI), con verificación de compilación y pruebas en el corpus de entrenamiento.
- Concurrencia y detección de carreras en Go (`go test -race`).
- Código Rust seguro por construcción (`#![forbid(unsafe_code)]`, `-D warnings`).
- TypeScript en modo estricto (`--strict`, `--noUncheckedIndexedAccess`, `--noImplicitOverride`).
- APIs HTTP con FastAPI, validación con Pydantic v2 y pruebas con TestClient.
- Reducción de verbosidad en la salida: 31,9 % menos tokens de media respecto al modelo base.
- Soporte multilingüe de programación (cuatro lenguajes); capacidades de lenguaje natural no detalladas en la información disponible.
- No se documentan capacidades de tool calling, agentes, visión, audio ni modo de razonamiento extendido.

## Casos de uso

- Generación de servicios backend en Go: el modelo produce código que pasa `go vet` y `go test -race`, adecuado para microservicios con requisitos de concurrencia segura.
- Desarrollo de componentes Rust sin `unsafe`: útil en pipelines donde se exige `#![forbid(unsafe_code)]` y compilación sin warnings.
- Scaffolding de APIs TypeScript en modo estricto: genera módulos que compilan con `tsc --strict` y pasan pruebas de Node 22.
- Creación de endpoints FastAPI con validación Pydantic v2: el modelo puede generar la aplicación y sus pruebas HTTP asociadas.
- Asistencia en CI/CD: integración como generador de código candidato que se valida automáticamente con los compiladores y runners del proyecto antes de aceptar el cambio.
- Reducción de coste de inferencia en producción: la menor verbosidad (31,9 % menos tokens) abarata el despliegue en pipelines de generación de código.
- Migración entre lenguajes: el ajuste poliglota permite pedir equivalentes funcionales entre Go, Rust, TypeScript y Python.
- Evaluación de modelos de código: el adaptador sirve como referencia reproducible para benchmarks verificados por compilador.

## Benchmarks y rendimiento

Resultados verificados en vivo con `n=800` (200 tareas por lenguaje), comparando el modelo base con el adaptador entrenado:

| Lenguaje / oráculo de compilación | Corpus fuente | n | Base Pass@1 | PrismSystems-9B Pass@1 | Delta | Tokens medios |
|---|---|---:|---:|---:|---:|---:|
| Go 1.23.4 (`go vet` + `go test -race`) | PrismGo-Hard-Corpus | 200 | 28,50 % | 71,50 % | +43,00 pts | 1027,9 -> 715,8 |
| Rust 1.84.0 (`rustc -D warnings` + `forbid(unsafe_code)`) | PrismRust-Hard-Corpus | 200 | 2,00 % | 27,00 % | +25,00 pts | 1304,0 -> 761,5 |
| TypeScript 5.7.2 (`tsc --strict` + Node 22 `--test`) | PrismTS-Hard-Corpus | 200 | 7,00 % | 54,50 % | +47,50 pts | 1297,6 -> 919,9 |
| Python FastAPI (`TestClient` + Pydantic v2) | PrismFastAPI-Hard-Corpus | 200 | 23,00 % | 67,50 % | +44,50 pts | 956,1 -> 727,1 |
| Macro cuatro lenguajes | — | 800 | 15,12 % | 55,13 % | +40,01 pts | 1146,4 -> 781,1 |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- Adaptador LoRA: 0,5 GB en disco; requiere cargar el modelo base Qwen/Qwen3.5-9B en bfloat16 para inferencia con PEFT.
- VRAM estimada para el modelo base en bfloat16: aproximadamente 18-20 GB (9B parámetros), lo que exige GPU de gama alta o cuantización.
- Versión GGUF Q4_K_M de 5,29 GB: permite inferencia en GPU consumer con 8 GB de VRAM o en CPU con llama.cpp/Ollama.
- GPU recomendadas: A100, H100 o RTX 4090 para el modelo base en bfloat16; RTX 3060/4060 (8 GB) o superiores para la versión GGUF cuantizada.
- Opciones de despliegue: PEFT + Transformers (adaptador), llama.cpp y Ollama (repositorio GGUF), vLLM o TGI para el modelo base fusionado si se convierte a pesos completos.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| PrismSystems-9B (adaptador sobre Qwen3.5-9B) | 9B (base) + LoRA | No disponible | Código verificado por compilador en Go, Rust, TS y FastAPI | Apache-2.0 | Hugging Face (adaptador y GGUF) |
| Qwen/Qwen3.5-9B (base) | 9B | No disponible | Modelo generalista | No disponible | Hugging Face |
| Alternativas de código de tamaño similar | No disponible | No disponible | No disponible | No disponible | No disponible |

La comparativa con otros modelos especializados en código de 9B parámetros no está documentada en la información disponible; el único punto de referencia publicado es el propio modelo base Qwen3.5-9B, frente al que se reportan las mejoras de la tabla de benchmarks.

## Limitaciones y advertencias

- Evaluación limitada a tareas de un solo módulo autocontenido por lenguaje; monorepos multi-crate o multi-paquete y servicios de red externos quedan fuera del alcance del benchmark.
- El corpus de entrenamiento es sintético, generado con profesores (gemma-4-26b-a4b-it y gpt-oss-120b), lo que puede introducir sesgos de distribución respecto a código real de producción.
- Pass@1 en Rust es del 27,00 %, notablemente inferior al resto de lenguajes (54,50-71,50 %); Rust sigue siendo el punto débil del adaptador.
- Riesgo de alucinación en APIs, crates o paquetes no presentes en el corpus; el modelo puede generar imports o firmas inexistentes.
- No se documentan sesgos de lenguaje natural ni cobertura de idiomas humanos.
- Licencia Apache-2.0 permite uso comercial, pero el modelo base Qwen3.5-9B debe verificarse por separado para confirmar compatibilidad de licencia en producción.
- El adaptador requiere cargar el modelo base; no es un modelo autónomo salvo en su versión GGUF.
- No hay datos publicados de latencia, throughput ni longitud de contexto.

## Enlaces

- Hugging Face (adaptador): https://huggingface.co/flintglass/PrismSystems-9B
- Hugging Face (GGUF Q4_K_M): https://huggingface.co/flintglass/PrismSystems-9B-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Corpus Go: https://huggingface.co/datasets/flintglass/PrismGo-Hard-Corpus
- Corpus Rust: https://huggingface.co/datasets/flintglass/PrismRust-Hard-Corpus
- Corpus TypeScript: https://huggingface.co/datasets/flintglass/PrismTS-Hard-Corpus
- Corpus FastAPI: https://huggingface.co/datasets/flintglass/PrismFastAPI-Hard-Corpus
