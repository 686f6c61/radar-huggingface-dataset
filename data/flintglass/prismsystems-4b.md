# flintglass/PrismSystems-4B

## Resumen

PrismSystems-4B es un adaptador LoRA (PEFT) publicado por el usuario flintglass sobre el modelo base Qwen/Qwen3.5-4B, disenado como especialista en generacion de codigo para cuatro lenguajes y stacks de backend: Go, Rust, TypeScript y Python con FastAPI. El adaptador se entrena sobre 10.000 tareas verificadas por compiladores y runners en vivo (go vet, go test -race, rustc con forbid(unsafe_code), tsc estricto con Node test y TestClient de FastAPI con Pydantic v2), lo que lo orienta a codigo que compila y pasa tests, no solo a codigo plausible.

La propuesta es relevante porque demuestra un flujo de ajuste fino pequeno (el repositorio ocupa 0,3 GB, coherente con pesos LoRA) que mejora de forma sustancial el Pass@1 del modelo base en tareas de codigo verificadas: la macro de cuatro lenguajes pasa de 9,75% a 55,50% (+45,75 puntos) con una reduccion media del 29,9% en tokens de salida. Todo el pipeline, incluidos los corpus sinteticos de entrenamiento, se declara bajo licencia Apache-2.0.

El modelo no es un checkpoint completo, sino un adaptador que requiere cargar Qwen/Qwen3.5-4B como base. Existe tambien una version GGUF Q4_K_M de 2,55 GB publicada por el mismo autor para Ollama y llama.cpp.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre transformer Qwen/Qwen3.5-4B |
| Parametros totales | No disponible (el adaptador ocupa 0,3 GB; el modelo base tiene ~4B) |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | GGUF Q4_K_M en el repo hermano PrismSystems-4B-GGUF; el adaptador PEFT se distribuye en safetensors |
| Idiomas soportados | No disponible (tareas de codigo en Go, Rust, TypeScript y Python) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT); GGUF Q4_K_M en repo separado |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA entrenado sobre Qwen/Qwen3.5-4B, por lo que hereda la arquitectura transformer del base y anade matrices de bajo rango para especializarlo. El entrenamiento se realizo sobre 10.000 tareas de cuatro corpus sinteticos propios (PrismGo-Hard-Corpus, PrismRust-Hard-Corpus, PrismTS-Hard-Corpus y PrismFastAPI-Hard-Corpus), generados con profesores Apache-2.0 declarados: google/gemma-4-26b-a4b-it y openai/gpt-oss-120b.

La innovacion principal es el filtrado por compilador en vivo: cada tarea se valida simultaneamente con el compilador y runner oficial de su lenguaje (Go 1.23.4 con go vet y go test -race; Rust 1.84.0 con rustc --edition 2021 -D warnings --test y forbid(unsafe_code); TypeScript 5.7.2 con tsc --strict --noUncheckedIndexedAccess --noImplicitOverride y Node 22 --test; FastAPI con TestClient(create_app()) y Pydantic v2, incluyendo tests HTTP ocultos). La seleccion de checkpoint se hizo estrictamente sobre validacion (best_epoch=1) y el autor reporta cero regresiones en los cuatro compiladores. No se detalla el numero de tokens de entrenamiento, la composicion exacta del dataset ni si hubo RLHF o DPO.

## Capacidades

- Generacion de codigo en Go, Rust, TypeScript y Python con FastAPI, orientada a que el codigo compile y pase tests.
- Concurrencia en Go verificada con el detector de carreras (go test -race).
- Rust seguro por construccion: el entrenamiento impone forbid(unsafe_code) y compilacion sin warnings.
- TypeScript en modo estricto con noUncheckedIndexedAccess y noImplicitOverride.
- APIs HTTP con FastAPI, validacion con Pydantic v2 y tests de integracion con TestClient.
- Reduccion de verbosidad: el modelo genera menos tokens que el base para resolver las mismas tareas (786,1 frente a 1122,1 de media).
- Soporte de tool calling, agentes, modo thinking, vision o audio: no disponible en la informacion proporcionada.

## Casos de uso

- Generacion de microservicios en Go: el modelo produce handlers y tests que pasan go vet y go test -race, adecuado para esqueletos de servicios concurrentes donde las carreras de datos son el fallo mas frecuente.
- Migracion o reescritura de modulos a Rust seguro: al estar entrenado con forbid(unsafe_code) y -D warnings, sirve para generar componentes que compilan sin warnings y sin bloques unsafe, reduciendo revision manual en revisiones de codigo.
- Desarrollo de APIs FastAPI con Pydantic v2: puede generar endpoints, modelos de validacion y tests con TestClient, util en prototipado rapido de backends Python con contratos tipados.
- Utilidades y scripts en TypeScript estricto: genera codigo que pasa tsc --strict y tests de Node 22, apropiado para librerias pequenas o funciones de servidor con tipado exigente.
- Generacion de tests unitarios verificables: el entrenamiento con runners en vivo lo hace util para crear suites de pruebas que se ejecutan en CI y fallan de forma determinista.
- Asistente de codigo en pipelines de CI/CD: puede integrarse como paso de generacion o correccion de codigo en repos pequenos de un solo modulo, con validacion posterior por compilador.
- Formacion y evaluacion de tecnicas de ajuste fino: el par base/adaptador con metricas identicas permite estudiar el efecto de LoRA sobre Pass@1 y longitud de salida en tareas verificadas.

## Benchmarks y rendimiento

Resultados reportados por el autor sobre 800 tareas held-out (200 por lenguaje), comparando el modelo base con el adaptador entrenado:

| Lenguaje / oraculo | Corpus | n | Base Pass@1 | PrismSystems-4B Pass@1 | Delta | Tokens medios |
|---|---|---:|---:|---:|---:|---:|
| Go 1.23.4 (go vet + go test -race) | PrismGo-Hard-Corpus | 200 | 16,50% | 74,00% | +57,50 pts | 975,3 -> 701,6 |
| Rust 1.84.0 (rustc -D warnings + forbid(unsafe_code)) | PrismRust-Hard-Corpus | 200 | 0,50% | 20,50% | +20,00 pts | 1288,8 -> 759,8 |
| TypeScript 5.7.2 (tsc --strict + Node 22 --test) | PrismTS-Hard-Corpus | 200 | 3,50% | 51,50% | +48,00 pts | 1229,0 -> 911,5 |
| Python FastAPI (TestClient + Pydantic v2) | PrismFastAPI-Hard-Corpus | 200 | 18,50% | 76,00% | +57,50 pts | 995,4 -> 771,5 |
| Macro de cuatro lenguajes | - | 800 | 9,75% | 55,50% | +45,75 pts | 1122,1 -> 786,1 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita. Como referencia, el adaptador ocupa 0,3 GB y el modelo base tiene ~4B parametros; en bfloat16 el base ronda los 8 GB de pesos, y en GGUF Q4_K_M la version cuantizada ocupa 2,55 GB.
- GPU recomendadas: no disponible en la informacion proporcionada.
- Cabe en GPU de consumo: no confirmado por el autor; por tamano del base (~4B) y la existencia de GGUF Q4_K_M de 2,55 GB, es plausible en GPUs de consumo con 8-12 GB, pero no hay dato oficial.
- Opciones de despliegue: PEFT + Transformers (codigo de ejemplo en la model card), Ollama y llama.cpp mediante el repo flintglass/PrismSystems-4B-GGUF.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en codigo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| PrismSystems-4B (adaptador sobre Qwen3.5-4B) | ~4B (base) + LoRA | No disponible | Macro Pass@1 55,50% en 4 lenguajes verificados por compilador | Apache-2.0 | Hugging Face (adaptador PEFT y GGUF) |
| Qwen/Qwen3.5-4B (base) | ~4B | No disponible | Macro Pass@1 9,75% en la misma evaluacion | No disponible en la informacion | Hugging Face |
| Alternativas de codigo de ~4B | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos suficientes en la informacion proporcionada para comparar con otros modelos de codigo de tamano similar.

## Limitaciones y advertencias

- El modelo es un adaptador LoRA: no funciona de forma autonoma sin cargar Qwen/Qwen3.5-4B como base.
- La evaluacion cubre tareas autocontenidas de un solo modulo; monorepos multi-crate o multi-paquete y servicios de red externos quedan fuera del alcance declarado.
- Los corpus de entrenamiento son sinteticos, generados por profesores; existe riesgo de sesgos y artefactos heredados de esos profesores.
- Rust obtiene el Pass@1 mas bajo (20,50%), por lo que no es fiable para tareas complejas en ese lenguaje.
- Riesgo de alucinacion en APIs, firmas de librerias o comportamiento de compiladores no cubiertos por los tests de entrenamiento.
- No hay informacion sobre idiomas naturales soportados ni sobre longitud de contexto.
- La licencia Apache-2.0 permite uso comercial, pero conviene verificar las condiciones de los corpus y profesores citados por el autor.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; no hay evidencia externa de uso en produccion.

## Enlaces

- Hugging Face (adaptador): https://huggingface.co/flintglass/PrismSystems-4B
- Hugging Face (GGUF Q4_K_M): https://huggingface.co/flintglass/PrismSystems-4B-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Corpus de entrenamiento:
  - https://huggingface.co/datasets/flintglass/PrismGo-Hard-Corpus
  - https://huggingface.co/datasets/flintglass/PrismRust-Hard-Corpus
  - https://huggingface.co/datasets/flintglass/PrismTS-Hard-Corpus
  - https://huggingface.co/datasets/flintglass/PrismFastAPI-Hard-Corpus
