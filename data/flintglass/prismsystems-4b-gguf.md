# flintglass/PrismSystems-4B-GGUF

## Resumen

PrismSystems-4B-GGUF es la distribucion cuantizada en formato GGUF (Q4_K_M) del modelo PrismSystems-4B, un ajuste fino (LoRA PEFT) de Qwen/Qwen3.5-4B desarrollado por flintglass. El modelo esta especializado en generacion y resolucion de tareas de programacion de sistemas y backend en cuatro lenguajes: Go 1.23.4, Rust 1.84.0, TypeScript 5.7.2 y Python con FastAPI. Su propuesta diferencial es que todas las tareas de entrenamiento y evaluacion han sido verificadas por compiladores y runners reales (go vet + go test -race, rustc -D warnings, tsc --strict + Node 22 test, TestClient + Pydantic v2), lo que reduce el riesgo de codigo sintacticamente correcto pero funcionalmente invalido.

El modelo parte de la arquitectura y el tamano de Qwen3.5-4B (4.205.751.296 parametros segun los metadatos del Hub) y se distribuye bajo licencia Apache-2.0, lo que permite uso comercial sin restricciones adicionales. Esta publicado en 2026-12-23 y, en el momento de redactar esta ficha, cuenta con 0 descargas y 0 likes, por lo que se trata de un lanzamiento muy reciente y con poca traccion publica verificable.

Su relevancia actual radica en el enfoque de "compiler-verified fine-tuning": en lugar de evaluar con tests genericos, cada muestra de entrenamiento paso por el compilador y el runner oficial del lenguaje, y los resultados held-out se reportan por lenguaje con deltas frente al modelo base. Para equipos que necesitan un modelo pequeno (4B) ejecutable en local con llama.cpp u Ollama y especializado en codigo de sistemas, es una alternativa interesante, aunque con un rendimiento absoluto en Rust todavia bajo (20,50% Pass@1).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (heredada de Qwen/Qwen3.5-4B; detalles internos no disponibles) |
| Parametros totales | 4.205.751.296 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M (GGUF) |
| Idiomas soportados | no disponibles (la model card no declara lista de idiomas; el entrenamiento se centra en codigo en Go, Rust, TypeScript y Python) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (repo de 2,7 GB; el archivo Q4_K_M indicado en la model card ocupa 2,55 GB) |

## Arquitectura y entrenamiento

El modelo es un ajuste fino mediante adaptador LoRA PEFT (fuente: flintglass/PrismSystems-4B) sobre Qwen/Qwen3.5-4B, posteriormente cuantizado a GGUF Q4_K_M para su uso con llama.cpp y Ollama. No se proporcionan detalles sobre la arquitectura interna del modelo base (tipo de atencion, numero de capas, dimensiones ocultas, uso de atencion lineal o decodificacion especulativa), por lo que esos datos deben consultarse en la model card de Qwen/Qwen3.5-4B.

El entrenamiento se realizo sobre 10.000 tareas verificadas por compilador en vivo, repartidas en cuatro corpus Apache-2.0 del propio autor: PrismGo-Hard-Corpus, PrismRust-Hard-Corpus, PrismTS-Hard-Corpus y PrismFastAPI-Hard-Corpus. Los datos fueron sintetizados con profesores Apache-2.0 (google/gemma-4-26b-a4b-it y openai/gpt-oss-120b). La verificacion por lenguaje incluye: Go 1.23.4 con go vet y go test -race; Rust 1.84.0 con rustc --edition 2021 -D warnings --test y #![forbid(unsafe_code)]; TypeScript 5.7.2 con tsc --strict --noUncheckedIndexedAccess --noImplicitOverride y Node.js v22.12.0 --test; y Python FastAPI con TestClient(create_app()), Pydantic v2 y tests HTTP visibles y ocultos. La seleccion de checkpoint fue estricta sobre validacion (best_epoch=1) y el autor reporta cero regresiones en los cuatro compiladores. No se menciona el uso de RLHF ni DPO.

## Capacidades

- Generacion de codigo en Go, Rust, TypeScript y Python (FastAPI), orientada a tareas autocontenidas de modulo unico.
- Resolucion de problemas de concurrencia en Go con verificacion bajo race detector (go test -race).
- Escritura de Rust seguro: el entrenamiento impone #[forbid(unsafe_code)] y compilacion con -D warnings.
- TypeScript estricto: tsc --strict, --noUncheckedIndexedAccess y --noImplicitOverride.
- Desarrollo de APIs con FastAPI, validacion con Pydantic v2 y pruebas HTTP con TestClient.
- Reduccion de la longitud de salida: la model card reporta una media de 786,1 tokens frente a 1122,1 del modelo base en el conjunto held-out (reduccion del 29,9%).
- Capacidad conversacional declarada en los metadatos del Hub (tag "conversational").
- Soporte de tool calling, function calling, agentes, modo thinking, vision o audio: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponibles; la model card no declara idiomas naturales soportados.

## Casos de uso

- Generacion de microservicios Go con concurrencia segura: el modelo ha sido entrenado con verificacion go vet y go test -race, por lo que es adecuado para producir workers, pools de goroutines y manejo de cancelacion por contexto que pasen el race detector en revision local antes de integrarse.
- Revision y correccion de modulos Rust sin unsafe: dado el entrenamiento con #[forbid(unsafe_code)] y rustc -D warnings, encaja en pipelines de revision donde se exige codigo seguro y sin warnings de compilacion.
- Scaffolding de APIs FastAPI con Pydantic v2: el modelo puede generar endpoints, modelos de validacion y tests con TestClient, util para prototipado rapido de backends Python antes de la revision humana.
- Generacion de utilidades TypeScript en modo estricto: apropiado para funciones y modulos que deben compilar con tsc --strict y pasar tests de Node 22, por ejemplo validadores, parsers o adaptadores de datos.
- Asistente de codigo integrado en IDE o CLI local: al ser un GGUF Q4_K_M de 2,55 GB, puede ejecutarse con llama.cpp u Ollama en estaciones de trabajo sin GPU dedicada, ofreciendo autocompletado y generacion de fragmentos de codigo verificables.
- Evaluacion comparativa de modelos pequenos para codigo de sistemas: util como baseline interno frente a Qwen3.5-4B sin ajustar, dado que la model card publica deltas por lenguaje sobre conjuntos held-out de 200 tareas cada uno.
- Generacion de tests unitarios en Go, Rust, TypeScript y Python: el modelo ha sido entrenado con tareas que incluyen verificacion por test runners, por lo que puede proponer casos de prueba alineados con el compilador y el runner del lenguaje.

## Benchmarks y rendimiento

Resultados held-out publicados en la model card (n=800, 200 por lenguaje, mismo modelo base frente a ajustado):

| Lenguaje / oraculo | Base Pass@1 | PrismSystems-4B Pass@1 | Delta | Tokens medios (base -> ajustado) |
|---|---:|---:|---:|---:|
| Go 1.23.4 (go vet + go test -race) | 16,50% | 74,00% | +57,50 pts | 975,3 -> 701,6 |
| Rust 1.84.0 (rustc -D warnings + forbid unsafe) | 0,50% | 20,50% | +20,00 pts | 1288,8 -> 759,8 |
| TypeScript 5.7.2 (tsc --strict + Node 22 --test) | 3,50% | 51,50% | +48,00 pts | 1229,0 -> 911,5 |
| Python FastAPI (TestClient + Pydantic v2) | 18,50% | 76,00% | +57,50 pts | 995,4 -> 771,5 |
| Macro 4 lenguajes | 9,75% | 55,50% | +45,75 pts | 1122,1 -> 786,1 |

No se han publicado resultados de benchmarks generales (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 2,6-3 GB en Q4_K_M (archivo de 2,55 GB) mas el overhead de contexto y KV cache; con contextos largos el consumo puede crecer de forma significativa, aunque la longitud de contexto no esta publicada.
- GPU recomendadas: cualquier GPU consumer con 4 GB o mas de VRAM (por ejemplo RTX 3050 8 GB, RTX 3060, RTX 4060, RTX 4090) es suficiente para Q4_K_M; en entornos de servidor, A100, H100 o L40S quedan sobredimensionadas para un modelo de 4B, pero permiten mayor paralelismo y contextos mas largos.
- Cabe en GPU consumer: si, en practicamente cualquier GPU con 4 GB o mas de VRAM; tambien es viable en CPU con llama.cpp u Ollama.
- Opciones de despliegue: llama.cpp (llama-cli -hf flintglass/PrismSystems-4B-GGUF:Q4_K_M), Ollama (ollama run hf.co/flintglass/PrismSystems-4B-GGUF:Q4_K_M). El tag "endpoints_compatible" sugiere compatibilidad con endpoints tipo OpenAI, aunque no se detalla la infraestructura concreta. vLLM y TGI no se mencionan en la informacion disponible.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en codigo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| PrismSystems-4B-GGUF | 4,2B | no disponible | Macro 55,50% Pass@1 en 4 lenguajes (oraculos propios) | Apache-2.0 | GGUF Q4_K_M en Hugging Face |
| Qwen/Qwen3.5-4B (base) | 4,2B aprox. | no disponible | Macro 9,75% Pass@1 en el mismo conjunto held-out | Apache-2.0 (segun el modelo base) | Hugging Face |
| Alternativas generalistas de ~4B (no identificadas en la informacion) | no disponible | no disponible | no disponible | no disponible | no disponible |

La unica comparacion con datos verificables es frente al modelo base Qwen/Qwen3.5-4B, que pasa de 9,75% a 55,50% de Pass@1 macro en los cuatro lenguajes evaluados. No se proporcionan comparaciones con otros modelos de tamano similar ni con especialistas de codigo de la misma categoria.

## Limitaciones y advertencias

- El rendimiento absoluto en Rust es bajo (20,50% Pass@1), por lo que no es fiable para tareas Rust complejas sin revision humana.
- El benchmark cubre solo tareas autocontenidas de modulo unico; monorepos multi-crate o multi-paquete y servicios de red externos quedan fuera del alcance evaluado, segun declara el propio autor.
- Los datos de entrenamiento son sinteticos, generados por profesores (gemma-4-26b-a4b-it y gpt-oss-120b), lo que puede introducir sesgos y patrones propios de esos profesores.
- No se declara la lista de idiomas naturales soportados ni la longitud de contexto; el uso en conversaciones multilingues o con contextos extensos no esta respaldado por datos publicados.
- Riesgo de alucinacion en APIs, dependencias o funciones inexistentes: aunque el entrenamiento verifica compilacion y tests, no garantiza correccion semantica frente a requisitos no cubiertos por los tests.
- La licencia Apache-2.0 permite uso comercial sin restricciones adicionales, pero el modelo base Qwen/Qwen3.5-4B y los profesores empleados deben cumplir sus propias condiciones, que no se detallan en la informacion disponible.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no existe validacion independiente de la comunidad.
- La cuantizacion Q4_K_M introduce perdida de precision respecto al adaptador PEFT original; no se publican metricas comparativas entre el adaptador sin cuantizar y la version GGUF.

## Enlaces

- Repositorio GGUF: https://huggingface.co/flintglass/PrismSystems-4B-GGUF
- Adaptador PEFT fuente: https://huggingface.co/flintglass/PrismSystems-4B
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Corpus de entrenamiento: https://huggingface.co/datasets/flintglass/PrismGo-Hard-Corpus
- Corpus de entrenamiento: https://huggingface.co/datasets/flintglass/PrismRust-Hard-Corpus
- Corpus de entrenamiento: https://huggingface.co/datasets/flintglass/PrismTS-Hard-Corpus
- Corpus de entrenamiento: https://huggingface.co/datasets/flintglass/PrismFastAPI-Hard-Corpus
- Profesor declarado: https://huggingface.co/google/gemma-4-26b-a4b-it
- Profesor declarado: https://huggingface.co/openai/gpt-oss-120b
