# flintglass/PrismSystems-9B-GGUF

## Resumen

PrismSystems-9B-GGUF es la version cuantizada en Q4_K_M del modelo PrismSystems-9B de Flintglass, un ajuste fino (LoRA PEFT) de Qwen/Qwen3.5-9B orientado a generacion de codigo en cuatro lenguajes de backend: Go, Rust, TypeScript y Python con FastAPI. El modelo se entrena sobre 10.000 tareas verificadas por compiladores reales (go vet, go test -race, rustc con forbid(unsafe_code), tsc --strict y TestClient de FastAPI), lo que garantiza que las soluciones generadas compilan y pasan pruebas, no solo que son sintacticamente plausibles.

El modelo base Qwen3.5-9B aporta arquitectura transformer densa con aproximadamente 8.953.803.264 parametros y licencia Apache-2.0. Flintglass publica este repositorio GGUF para ejecucion local con llama.cpp y Ollama, con un tamano de repo de 5,7 GB y un archivo Q4_K_M de 5,29 GB. La propuesta de valor es un especialista de sistemas y backend con verificacion en vivo por compilador, con una mejora reportada de +40,01 puntos en Pass@1 macro sobre el modelo base en el conjunto de evaluacion held-out (n=800) y una reduccion del 31,9% en tokens de salida.

Es relevante porque demuestra un pipeline de ajuste fino orientado a compilacion y pruebas automatizadas en lugar de evaluacion por similitud textual, un enfoque especialmente util para tareas de backend donde la correccion funcional y la ausencia de races o warnings son requisitos de produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (heredada de Qwen/Qwen3.5-9B) |
| Parametros totales | 8.953.803.264 (aprox. 8,95B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M (principal); etiquetas gguf y quantized |
| Idiomas soportados | no disponible (orientado a codigo Go, Rust, TypeScript, Python) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (repo de 5,7 GB; archivo Q4_K_M de 5,29 GB) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-9B, un transformer denso de aproximadamente 8,95B parametros, y se ajusta mediante un adaptador LoRA PEFT (publicado aparte como flintglass/PrismSystems-9B) entrenado sobre 10.000 tareas generadas y verificadas por los compiladores y runners oficiales de cada lenguaje: Go 1.23.4 con go vet y go test -race, Rust 1.84.0 con rustc --edition 2021 -D warnings --test y #![forbid(unsafe_code)], TypeScript 5.7.2 con tsc --strict --noUncheckedIndexedAccess --noImplicitOverride y Node.js v22.12.0 --test, y Python FastAPI con TestClient(create_app()) y Pydantic v2 con pruebas HTTP visibles y ocultas.

Los datos de entrenamiento provienen de cuatro corpus Apache-2.0 sintetizados por el propio autor (PrismGo-Hard-Corpus, PrismRust-Hard-Corpus, PrismTS-Hard-Corpus y PrismFastAPI-Hard-Corpus) generados con profesores Apache-2.0 (google/gemma-4-26b-a4b-it y openai/gpt-oss-120b). La seleccion de checkpoint se hizo estrictamente sobre validacion (best_epoch=1), sin regresiones reportadas en ninguno de los cuatro compiladores en vivo. No se documenta en la informacion disponible el numero total de tokens de entrenamiento, la composicion exacta del dataset ni si se aplicaron etapas de RLHF o DPO.

## Capacidades

- Generacion de codigo en Go, Rust, TypeScript y Python con FastAPI, con foco en codigo que pasa compilacion y pruebas reales.
- Generacion de codigo concurrente en Go verificado con el detector de races (go test -race).
- Generacion de codigo Rust sin unsafe (forbid(unsafe_code)) y sin warnings bajo rustc -D warnings.
- Generacion de codigo TypeScript estricto (strict, noUncheckedIndexedAccess, noImplicitOverride) con pruebas en Node 22.
- Generacion de endpoints y modelos FastAPI con Pydantic v2, validados con TestClient.
- Reduccion de verbosidad: el modelo reporta un 31,9% menos de tokens de salida que el base en el benchmark held-out.
- Conversacional (etiqueta conversational en el Hub).
- Compatible con endpoints (etiqueta endpoints_compatible).
- No se documentan capacidades de vision, audio, tool calling ni modo de razonamiento explicito en la informacion disponible.

## Casos de uso

- Generacion de codigo Go en produccion: el modelo produce worker pools, servidores HTTP y utilidades de concurrencia verificadas con go test -race, por lo que es adecuado para integrarse en pipelines de CI que ejecuten el detector de races sobre el codigo generado.
- Generacion de codigo Rust seguro: gracias al entrenamiento con forbid(unsafe_code) y rustc -D warnings, encaja en proyectos que prohiben unsafe y exigen cero warnings en CI, como librerias de sistemas o servicios embebidos.
- Desarrollo de APIs FastAPI: el modelo genera endpoints, modelos Pydantic v2 y pruebas TestClient, util para prototipado rapido de backends Python con validacion de esquemas.
- Generacion de codigo TypeScript estricto: adecuado para codebases con strict y noUncheckedIndexedAccess activados, donde el modelo ha sido entrenado contra tsc --strict y Node --test.
- Asistente de refactorizacion en monorepos pequenos: el modelo puede reescribir funciones o modulos aislados en cualquiera de los cuatro lenguajes, aunque el propio autor advierte que el benchmark cubre tareas de modulo unico y no monorepos multi-paquete.
- Generacion de pruebas unitarias: el modelo ha sido entrenado con oraculos de test (go test, Node --test, TestClient), por lo que puede producir casos de prueba junto al codigo, reduciendo el tiempo de escritura manual de tests.
- Educacion y evaluacion de codigo: util como generador de referencia en entornos de formacion donde se quiere comparar soluciones que compilan y pasan tests frente a soluciones solo sintacticamente correctas.

## Benchmarks y rendimiento

Resultados held-out reportados por el autor (n=800, comparacion identica base vs entrenado):

| Metrica / Lenguaje | Corpus | n | Base Pass@1 | PrismSystems-9B Pass@1 | Delta | Tokens medios |
|---|---|---:|---:|---:|---:|---:|
| Macro 4 lenguajes | — | 800 | 15,12% | 55,13% | +40,01 pts | 1146,4 -> 781,1 |
| Go 1.23.4 (go vet + go test -race) | PrismGo-Hard-Corpus | 200 | 28,50% | 71,50% | +43,00 pts | 1027,9 -> 715,8 |
| Rust 1.84.0 (rustc -D warnings + forbid(unsafe_code)) | PrismRust-Hard-Corpus | 200 | 2,00% | 27,00% | +25,00 pts | 1304,0 -> 761,5 |
| TypeScript 5.7.2 (tsc --strict + Node 22 --test) | PrismTS-Hard-Corpus | 200 | 7,00% | 54,50% | +47,50 pts | 1297,6 -> 919,9 |
| Python FastAPI (TestClient + Pydantic v2) | PrismFastAPI-Hard-Corpus | 200 | 23,00% | 67,50% | +44,50 pts | 956,1 -> 727,1 |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia con Q4_K_M (5,29 GB de pesos): aproximadamente 6-8 GB de VRAM considerando overhead de contexto y runtime de llama.cpp.
- GPU recomendadas: cualquier GPU consumer con 8 GB o mas (RTX 3060 12 GB, RTX 4070, RTX 4090) para Q4_K_M; A100 o H100 solo si se necesita throughput alto o contextos muy largos.
- Cabe en GPU consumer: si, en tarjetas con 8 GB o mas para Q4_K_M; con cuantizaciones menores (no publicadas en el repo) podria caber en 6 GB.
- Opciones de despliegue: llama.cpp (llama-cli con -hf), Ollama (ollama run hf.co/...), y compatible con endpoints; no se documenta soporte explicito para vLLM o TGI en la informacion disponible.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| PrismSystems-9B-GGUF | ~8,95B | no disponible | Macro Pass@1 55,13% (4 lenguajes, n=800) | Apache-2.0 | GGUF en HF; LoRA PEFT en HF |
| Qwen/Qwen3.5-9B (base) | ~8,95B | no disponible | Macro Pass@1 15,12% en el mismo benchmark | Apache-2.0 | HF |
| Modelos de codigo generalistas de ~7-9B | no disponible | no disponible | no disponible | variable | variable |

La comparativa directa mas fiable es contra el propio Qwen/Qwen3.5-9B, ya que el autor reporta resultados identicos de evaluacion base vs entrenado en el mismo conjunto held-out. No se dispone de datos comparativos con otros modelos especializados en codigo en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la informacion disponible.
- Riesgo de alucinacion: como cualquier modelo generativo de codigo, puede producir APIs o funciones inexistentes; el entrenamiento con compiladores reduce pero no elimina este riesgo.
- Limitaciones de alcance: el benchmark cubre tareas de modulo unico autocontenidas; monorepos multi-crate o multi-paquete y servicios externos de red quedan fuera del alcance evaluado, segun el propio autor.
- Limitaciones de idioma: no se documentan idiomas naturales soportados; el foco es codigo en Go, Rust, TypeScript y Python.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero el modelo base Qwen/Qwen3.5-9B y los corpus sinteticos deben verificarse por separado para confirmar compatibilidad en produccion.
- Caveat de produccion: el modelo es un ajuste fino sobre Qwen3.5-9B; el rendimiento en tareas fuera de los cuatro lenguajes y del dominio backend puede degradarse respecto al base.
- Distribucion sintetica: los corpus de entrenamiento son sinteticos (generados por profesores Apache-2.0), lo que puede introducir sesgos de distribucion respecto a codigo real de produccion.
- Repo con 0 descargas y 0 likes en el momento de la consulta: no hay validacion comunitaria independiente del rendimiento reportado.

## Enlaces

- Hugging Face (GGUF): https://huggingface.co/flintglass/PrismSystems-9B-GGUF
- Adaptador LoRA PEFT: https://huggingface.co/flintglass/PrismSystems-9B
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Corpus Go: https://huggingface.co/datasets/flintglass/PrismGo-Hard-Corpus
- Corpus Rust: https://huggingface.co/datasets/flintglass/PrismRust-Hard-Corpus
- Corpus TypeScript: https://huggingface.co/datasets/flintglass/PrismTS-Hard-Corpus
- Corpus FastAPI: https://huggingface.co/datasets/flintglass/PrismFastAPI-Hard-Corpus
