# flintglass/Gemma-4-26B-A4B-PrismSystems-v2-GGUF

## Resumen

Gemma-4-26B-A4B-PrismSystems-v2-GGUF es la distribucion cuantizada en GGUF (Q4_K_M) del ajuste fino PrismSystems-v2 de flintglass, construido sobre el modelo instructivo google/gemma-4-26b-a4b-it. Se trata de un especialista de sistemas y backend entrenado mediante LoRA sobre 10.000 tareas verificadas por compilador en cinco lenguajes: C++20, Go 1.23.4, Rust 1.84.0, TypeScript 5.7.2 y Python FastAPI (con Pydantic v2).

El problema que aborda es la generacion de codigo compilable y libre de avisos en entornos con oraculos estrictos (warnings como errores, sanitizers activos, prohibicion de unsafe en Rust, strict mode en TypeScript), donde los modelos generalistas fallan con frecuencia. Los resultados declarados por el autor muestran una mejora de +21,40 puntos en Pass@1 macro (de 46,40% a 67,80%) sobre un conjunto de evaluacion de 1.000 tareas, con una reduccion promedio del 41,3% en tokens de salida.

Su relevancia radica en que se distribuye bajo licencia Apache-2.0 completa y en formato listo para llama.cpp y Ollama, con un unico fichero de 15,64 GB que permite ejecutar un modelo de 25.233.142.046 parametros totales en hardware de consumo mediante offloading. El nombre A4B sugiere una arquitectura MoE con aproximadamente 4.000 millones de parametros activos, aunque la model card no lo detalla explicitamente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible en la model card; derivada del modelo base google/gemma-4-26b-a4b-it (el sufijo A4B apunta a mezcla de expertos con ~4B activos, no confirmado) |
| Parametros totales | 25.233.142.046 (metadatos del Hub) |
| Parametros activos | No disponible (aproximadamente 4B segun la nomenclatura A4B del modelo base, no confirmado) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q4_K_M (unica variante publicada en este repositorio) |
| Idiomas soportados | No disponibles |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (safetensors disponible en el adaptador PEFT de origen: flintglass/Gemma-4-26B-A4B-PrismSystems-v2) |

## Arquitectura y entrenamiento

El modelo es un ajuste fino por LoRA de google/gemma-4-26b-a4b-it. El entrenamiento se realizo sobre 10.000 tareas generadas y validadas por compiladores oficiales y sanitizers en cinco ecosistemas: C++20 con g++ 11.4.0 (`-O2 -Wall -Wextra -Werror -fsanitize=undefined -fno-sanitize-recover=all -D_GLIBCXX_DEBUG`), Go 1.23.4 (`go vet` y `go test -race`), Rust 1.84.0 (`rustc --edition 2021 -D warnings --test` y `#![forbid(unsafe_code)]`), TypeScript 5.7.2 (`tsc --strict --noUncheckedIndexedAccess --noImplicitOverride` con pruebas en Node v22.12.0) y FastAPI con `TestClient(create_app())`, Pydantic v2 y pruebas HTTP visibles y ocultas.

Los corpus de entrenamiento son cinco datasets publicados por el autor bajo Apache-2.0 (PrismCpp-Hard-Corpus, PrismGo-Hard-Corpus, PrismRust-Hard-Corpus, PrismTS-Hard-Corpus y PrismFastAPI-Hard-Corpus), sintetizados con profesores Apache-2.0: google/gemma-4-26b-a4b-it y openai/gpt-oss-120b. La seleccion de checkpoint fue estricta, basada solo en validacion (`best_epoch=1`), con la afirmacion de ausencia de regresiones en los cinco compiladores. No se documenta en la informacion disponible el uso de RLHF, DPO ni innovaciones de atencion especulativa o atencion lineal.

## Capacidades

- Generacion de codigo verificado por compilador en C++20, Go, Rust, TypeScript y Python (FastAPI).
- Conformidad con modos estrictos: errores de compilacion por warnings, sanitizers de comportamiento indefinido, detector de carreras en Go y `strict` en TypeScript.
- Restriccion a codigo Rust seguro (`#![forbid(unsafe_code)]`).
- Generacion de APIs FastAPI con modelos Pydantic v2 y pruebas mediante TestClient.
- Formato conversacional, segun los metadatos del Hub.
- Compatibilidad con endpoints y despliegue en llama.cpp y Ollama.
- Capacidades generales de Gemma-4-26b-a4b-it (razonamiento, matematicas, tool calling, agentes) por herencia del modelo base, si bien no se documentan en la model card de este repositorio.
- Capacidades multilingues: no disponibles.
- No se documentan modos de pensamiento (etiquetas think), vision ni audio en la informacion disponible.

## Casos de uso

- Generacion de componentes C++20 sin avisos: el modelo puede producir cabeceras header-only (por ejemplo, una cache LRU con get/put O(1)) que compilan bajo `-Wall -Wextra -Werror` y pasan `-fsanitize=undefined`, validando la conformidad en pipelines de compilacion antes de fusionar.
- Aplicaciones concurrentes en Go: generacion de handlers y servicios con pruebas `go test -race` en verde para eliminar carreras de datos en revisión previa a produccion.
- Migracion de codigo inseguro a Rust seguro: transformacion de logica existente en modulos que cumplen `#![forbid(unsafe_code)]` y compilan con `-D warnings`, util en auditorias de seguridad de dependencias.
- APIs FastAPI en produccion: creacion de endpoints y modelos Pydantic v2 completos con pruebas automatizadas de TestClient, aprovechable para prototipado rapido de servicios internos.
- Validacion estricta de TypeScript en defensa de tipos: generacion de modulos que satisfacen `--strict --noUncheckedIndexedAccess --noImplicitOverride` y pasan las pruebas de `node --test` en Node 22.
- Asistente de correccion de codigo en fallos de compilacion: uso del modelo como reparador de errores que introducen avisos o problemas de undefined behavior, reduciendo el numero de iteraciones gracias a la reduccion de 41,3% en tokens de salida declarada.
- Revisión de codigo en CI/CD: integracion con llama.cpp o Ollama como paso previo a la compilacion, donde el modelo detecta patrones vetados en el proyecto sin necesidad de acceso a red.
- Despliegue local para equipos con requisitos de confidencialidad: con licencia Apache-2.0 y un GGUF de 15,64 GB, funciona en estaciones sin conexion a servicios en la nube.

## Benchmarks y rendimiento

Evaluacion propia del autor sobre 1.000 tareas held-out, comparando el mismo modelo base frente al modelo ajustado (n=200 por lenguaje):

| Lenguaje / Oráculo de compilacion | Corpus | Base Pass@1 | Pass@1 ajustado | Delta | Tokens promedio (base -> ajustado) |
|---|---|---:|---:|---:|---:|
| C++20 (g++ -Werror -fsanitize=undefined) | PrismCpp-Hard-Corpus | 43,00% | 64,00% | +21,00 pts | 1662,4 -> 1058,6 |
| Go 1.23.4 (go vet + go test -race) | PrismGo-Hard-Corpus | 70,50% | 73,50% | +3,00 pts | 1515,1 -> 824,6 |
| Rust 1.84.0 (rustc -D warnings + forbid unsafe) | PrismRust-Hard-Corpus | 20,50% | 59,00% | +38,50 pts | 1508,5 -> 888,4 |
| TypeScript 5.7.2 (tsc --strict + Node --test) | PrismTS-Hard-Corpus | 38,50% | 58,00% | +19,50 pts | 1629,7 -> 1024,4 |
| Python FastAPI (TestClient + Pydantic v2) | PrismFastAPI-Hard-Corpus | 59,50% | 84,50% | +25,00 pts | 1685,8 -> 903,7 |
| Macro 5 lenguajes | - | 46,40% | 67,80% | +21,40 pts | 1600,3 -> 939,9 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM para inferencia: el fichero GGUF Q4_K_M ocupa 15,64 GB; en carga completa requiere aproximadamente 16-17 GB de memoria total (pesos mas espacio de contexto) si se mantiene toda la red en GPU.
- GPU recomendadas: para ejecucion integra en GPU, modelos con 24 GB o mas (RTX 4090, RTX 3090, A5000, L4). Los 25.233.142.046 parametros totales con aproximadamente 4B activos tambien invitan a ejecucion en memoria del host con carga parcial.
- Compatibilidad con GPU de consumo: si, en RTX 4090, RTX 3090 y tarjetas de 24 GB; en GPUs de 16 GB el fichero no cabe completo y requerira offloading o contexto reducido.
- Opciones de despliegue: llama.cpp (`llama-cli -hf ...`), Ollama (`ollama run hf.co/flintglass/Gemma-4-26B-A4B-PrismSystems-v2-GGUF:Q4_K_M`). vLLM y TGI no estan documentados para este repositorio.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Resultados declarados |
|---|---|---|---|---|---|
| Gemma-4-26B-A4B-PrismSystems-v2-GGUF | 25.233.142.046 totales | No disponible | Apache-2.0 | GGUF Q4_K_M | 67,80% macro Pass@1 en 5 lenguajes (evaluacion propia) |
| google/gemma-4-26b-a4b-it (base) | No disponible | No disponible | No disponible en la informacion | No disponible | 46,40% macro Pass@1 en la misma evaluacion |
| openai/gpt-oss-120b | No disponible en la informacion | No disponible | Apache-2.0 (mencionado como profesor en la model card) | No disponible | No disponible; usado como profesor para sintesis de datos |

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la informacion disponible; al derivar de Gemma-4 y de datos sinteticos, hereda los sesgos del modelo base y de los profesores empleados.
- Riesgo de alucinacion: el ajuste esta orientado a compilacion verificada, pero no hay evaluacion de alucinacion fuera del dominio de codigo; en tareas abiertas no puede asumirse fiabilidad.
- Cobertura de la evaluacion: los resultados declaran tareas autocontenidas de un solo modulo por lenguaje; sistemas multi-crate, multi-TU y servicios con dependencias de red quedan fuera del alcance del benchmark.
- Idiomas: sin datos publicados de idiomas soportados; no hay confirmacion de capacidades multilingues especificas.
- Longitud de contexto: no disponible; requisitos de memoria con contexto largo pueden incrementar el consumo por encima de los 16 GB.
- Restricciones de licencia: Apache-2.0 permite uso comercial y modificacion, no obstante deben revisarse las condiciones de la licencia del modelo base google/gemma-4-26b-a4b-it, no disponibles en esta informacion.
- Uso en produccion: el adaptador LoRA original se encuentra en un repositorio PEFT distinto; la integracion en sistemas de compilacion requiere reproducir las banderas exactas de los oraculos para mantener la tasa de exito declarada.
- Madurez del repositorio: 0 descargas y 0 likes en el momento de la consulta; evaluacion independiente no disponible.

## Enlaces

- Repositorio GGUF: https://huggingface.co/flintglass/Gemma-4-26B-A4B-PrismSystems-v2-GGUF
- Adaptador PEFT de origen: https://huggingface.co/flintglass/Gemma-4-26B-A4B-PrismSystems-v2
- Modelo base: https://huggingface.co/google/gemma-4-26b-a4b-it
- Corpus C++: https://huggingface.co/datasets/flintglass/PrismCpp-Hard-Corpus
- Corpus Go: https://huggingface.co/datasets/flintglass/PrismGo-Hard-Corpus
- Corpus Rust: https://huggingface.co/datasets/flintglass/PrismRust-Hard-Corpus
- Corpus TypeScript: https://huggingface.co/datasets/flintglass/PrismTS-Hard-Corpus
- Corpus FastAPI: https://huggingface.co/datasets/flintglass/PrismFastAPI-Hard-Corpus
