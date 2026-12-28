# flintglass/PrismSystems-v2-35B-A3B

## Resumen

PrismSystems-v2-35B-A3B (Wave 52) es un adaptador LoRA de PEFT publicado por flintglass sobre el modelo base Qwen/Qwen3.6-35B-A3B. Su proposito es especializar al modelo base en generacion de codigo de sistemas y backend verificado por compiladores reales en cinco lenguajes: C++20, Go, Rust, TypeScript y Python con FastAPI. El entrenamiento se realizo sobre 10.000 tareas generadas a partir de cinco corpus propios del autor (PrismCpp-Hard-Corpus, PrismGo-Hard-Corpus, PrismRust-Hard-Corpus, PrismTS-Hard-Corpus y PrismFastAPI-Hard-Corpus), todas ellas sinteticas y con licencia Apache-2.0.

La relevancia del proyecto reside en la metodologia de evaluacion: cada solucion candidata se valida ejecutando el compilador o framework de pruebas oficial del lenguaje correspondiente, lo que permite medir Pass@1 sobre codigo que realmente compila y supera las pruebas. En la evaluacion held-out de n=1000 tareas, el adaptador eleva el macro Pass@1 de 38,40% a 62,80% (+24,40 puntos) y reduce la longitud media de salida un 34%, pasando de 1254,4 a 828,0 tokens.

Al tratarse de un adaptador LoRA sobre un modelo MoE de 35B con 3B activos, su despliegue requiere aplicar los deltas sobre el modelo base. El autor publica ademas un GGUF cuantizado Q4_K_M de 20,25 GB para llama.cpp y Ollama.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo base Qwen/Qwen3.6-35B-A3B (arquitectura Mixture of Experts) con adaptador LoRA PEFT |
| Parametros totales | 35B en el modelo base (no disponible el detalle del adaptador) |
| Parametros activos | 3B (segun la nomenclatura A3B del modelo base) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M (GGUF standalone del autor); el repositorio LoRA se distribuye en safetensors |
| Idiomas soportados | no disponibles |
| Licencia | Apache-2.0 |
| Formato de pesos | PEFT LoRA (adapter_model.safetensors); GGUF Q4_K_M en repositorio separado |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen/Qwen3.6-35B-A3B, un modelo MoE con 35B parametros totales y 3B activos. El repositorio distribuye unicamente los pesos del LoRA en formato PEFT, por lo que la arquitectura efectiva es la del modelo base con los deltas aprendidos en las capas adaptadas. El autor no detalla en la informacion disponible la configuracion del LoRA (rango, modulos objetivo, alpha) ni el hiperparametro de tasa de aprendizaje.

El entrenamiento combino cinco corpus sinteticos verificados con compiladores: C++20 con g++ 11.4.0 bajo -std=c++20 -O2 -Wall -Wextra -Werror -fsanitize=undefined -fno-sanitize-recover=all -D_GLIBCXX_DEBUG; Go 1.23.4 con go vet y go test -race; Rust 1.84.0 con rustc --edition 2021 -D warnings --test y #![forbid(unsafe_code)]; TypeScript 5.7.2 con tsc --strict --noUncheckedIndexedAccess --noImplicitOverride y Node.js v22.12.0 --test; y Python FastAPI con TestClient(create_app()) y Pydantic v2 con pruebas HTTP visibles y ocultas. Los datos se sintetizaron mediante profesores Apache-2.0 (google/gemma-4-26b-a4b-it y openai/gpt-oss-120b). La seleccion de checkpoint se hizo estrictamente sobre validacion (best_epoch=1), sin regresiones reportadas en ninguno de los cinco oraculos.

## Capacidades

- Generacion de codigo en C++20, Go, Rust, TypeScript y Python FastAPI orientada a codigo que compila bajo flags estrictos y sanitizadores.
- Generacion de pruebas y validacion concurrente (race detector de Go, test runner de Node.js).
- Implementacion de APIs HTTP con FastAPI y modelos Pydantic v2.
- Codigo Rust sin bloques unsafe, alineado con la restriccion forbid(unsafe_code) del entrenamiento.
- Etica de salida concisa: el adaptador reduce la longitud media de respuesta alrededor de un 34% respecto al modelo base en las tareas evaluadas.
- Capacidades heredadas del modelo base (Qwen3.6-35B-A3B): no se documentan en la informacion disponible.
- Soporte de tool calling, agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.

## Casos de uso

- Generacion de modulos C++20 en pipelines de integracion: el adaptador se entreno con g++ -Werror y sanitizadores activos, por lo que produce codigo que compila sin warnings y sin errores de comportamiento indefinido en tareas autocontenidas, adecuado para revision previa a PR.
- Migracion de utilidades a Rust seguro: con la restriccion forbid(unsafe_code) y rustc -D warnings presente en el entrenamiento, el modelo puede generar funciones y modulos sin unsafe y que pasan el compilador en modo estricto.
- Implementacion de servicios Go concurrentes: el entrenamiento incluye go test -race, de modo que el modelo es util para generar handlers y goroutines que pasan el detector de carreras en pruebas unitarias.
- Desarrollo de APIs REST con FastAPI: el corpus incluye pruebas HTTP visibles y ocultas con TestClient y Pydantic v2, lo que permite generar endpoints con validacion de esquemas y tests asociados.
- Generacion de codigo TypeScript estricto para backend Node.js: el modelo se entreno bajo tsc --strict con noUncheckedIndexedAccess, lo que ayuda a eliminar errores de tipado en proyectos con configuracion estricta.
- Creacion de suites de pruebas unitarias en los cinco lenguajes: el modelo puede proponer tests que se ejecutan contra el runner oficial de cada ecosistema, facilitando la cobertura de codigo legado.
- Asistencia en entornos de revision de codigo: gracias a la reduccion de tokens de salida, es viable usar el adaptador en flujos donde el coste por peticion y la latencia importan, como revisiones automaticas en CI.

## Benchmarks y rendimiento

Evaluacion held-out de n=1000 tareas (200 por lenguaje), comparando el modelo base frente al modelo entrenado con el mismo protocolo de compilacion en vivo:

| Lenguaje / oraculo | Corpus fuente | n | Base Pass@1 | PrismSystems-v2 Pass@1 | Delta | Tokens medios |
|---|---|---:|---:|---:|---:|---:|
| C++20 (g++ -Werror -fsanitize=undefined -D_GLIBCXX_DEBUG) | flintglass/PrismCpp-Hard-Corpus | 200 | 22,50% | 53,50% | +31,00 pts | 1318,5 -> 916,2 |
| Go 1.23.4 (go vet + go test -race) | flintglass/PrismGo-Hard-Corpus | 200 | 67,50% | 87,00% | +19,50 pts | 982,8 -> 666,9 |
| Rust 1.84.0 (rustc -D warnings + forbid(unsafe_code)) | flintglass/PrismRust-Hard-Corpus | 200 | 31,00% | 36,50% | +5,50 pts | 1249,1 -> 776,2 |
| TypeScript 5.7.2 (tsc --strict + Node 22 --test) | flintglass/PrismTS-Hard-Corpus | 200 | 17,50% | 58,50% | +41,00 pts | 1465,5 -> 957,9 |
| Python FastAPI (TestClient + Pydantic v2) | flintglass/PrismFastAPI-Hard-Corpus | 200 | 53,50% | 78,50% | +25,00 pts | 1256,3 -> 822,6 |
| Macro 5 lenguajes | combinado | 1000 | 38,40% | 62,80% | +24,40 pts | 1254,4 -> 828,0 |

No se han publicado resultados de benchmarks academicos (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el adaptador LoRA es ligero (el repositorio completo ocupa 2,2 GB), pero la inferencia requiere cargar el modelo base de 35B con 3B activos. En precision de 16 bits, el modelo base necesita del orden de 70 GB de memoria, cifra no confirmada en la documentacion del autor.
- GGUF Q4_K_M: el autor publica un archivo de 20,25 GB, que cabe en GPUs consumer de alta gama con 24 GB (RTX 3090, RTX 4090) siempre que se deje margen para contexto y overhead.
- GPUs recomendadas: no disponibles en la informacion proporcionada; por tamano del modelo base, A100 80 GB, H100 o dos GPU de 48 GB serian los entornos tipicos, aunque el autor no los documenta.
- Opciones de despliegue: llama.cpp y Ollama mediante el GGUF del repositorio PrismSystems-v2-35B-A3B-GGUF. Para el adaptador PEFT, el autor muestra carga con transformers y peft; vLLM o TGI no se mencionan en la informacion disponible.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| PrismSystems-v2-35B-A3B (este) | 35B MoE, 3B activos | no disponible | Macro Pass@1 62,80% en 5 lenguajes | Apache-2.0 | LoRA PEFT y GGUF Q4_K_M |
| Qwen/Qwen3.6-35B-A3B (base) | 35B MoE, 3B activos | no disponible | Macro Pass@1 38,40% con el mismo oraculo | no disponible en la informacion | Hugging Face |
| flintglass/PrismSystems-v2-35B-A3B-GGUF | 35B MoE cuantizado Q4_K_M | no disponible | Mismo adaptador en formato GGUF | Apache-2.0 | Hugging Face, 20,25 GB |

No se dispone de comparativas con otros modelos especializados en codigo de sistemas en la informacion proporcionada.

## Limitaciones y advertencias

- El alcance de la evaluacion se limita a tareas de un solo modulo por lenguaje. Sistemas de build multi-crate o multi-TU y servicios externos de red quedan fuera del benchmark, segun declara el autor.
- Los datos de entrenamiento son 100% sinteticos, generados por profesores (gemma-4-26b-a4b-it y gpt-oss-120b), lo que puede introducir sesgos y patrones de estilo atribuibles a esos generadores.
- La ganancia en Rust es modesta (+5,50 puntos), con Pass@1 final del 36,50%, muy por debajo de Go (87%) y FastAPI (78,50%); conviene evitar confiar en el modelo para Rust en produccion sin revision humana.
- Al ser un adaptador LoRA, el despliegue requiere fusionar con el modelo base o cargarlo mediante peft/transformers, lo que anade complejidad frente a un checkpoint empaquetado.
- No se especifica la configuracion del LoRA ni los hiperparametros de entrenamiento, lo que dificulta reproducir o auditar el proceso.
- El uso de flags como -D_GLIBCXX_DEBUG en C++ o forbid(unsafe_code) en Rust sesga las respuestas hacia ese estilo; no se garantiza la misma calidad con configuraciones de compilacion menos estrictas o sin sanitizadores.
- Riesgo de alucinacion de APIs o funciones poco comunes: al tratarse de codigo valido verificado, las alucinaciones mas probables son referencias a librerias de terceros que no aparecen en los corpus.
- Licencia Apache-2.0 en el adaptador y en los corpus, lo que permite uso comercial; no obstante, la licencia del modelo base Qwen/Qwen3.6-35B-A3B no se detalla en la informacion disponible y debe consultarse antes de uso comercial.
- Repositorio recien creado (0 descargas, 0 likes en el momento de la consulta) y sin resultados de benchmarks academicos independientes.

## Enlaces

- Repositorio del adaptador: https://huggingface.co/flintglass/PrismSystems-v2-35B-A3B
- Repositorio GGUF Q4_K_M: https://huggingface.co/flintglass/PrismSystems-v2-35B-A3B-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.6-35B-A3B
- Corpus C++: https://huggingface.co/datasets/flintglass/PrismCpp-Hard-Corpus
- Corpus Go: https://huggingface.co/datasets/flintglass/PrismGo-Hard-Corpus
- Corpus Rust: https://huggingface.co/datasets/flintglass/PrismRust-Hard-Corpus
- Corpus TypeScript: https://huggingface.co/datasets/flintglass/PrismTS-Hard-Corpus
- Corpus FastAPI: https://huggingface.co/datasets/flintglass/PrismFastAPI-Hard-Corpus
