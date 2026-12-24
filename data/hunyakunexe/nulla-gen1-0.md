# hunyakunexe/Nulla-Gen1.0

## Resumen

Nulla-Gen1.0 es un modelo derivado de `google/gemma-4-26B-A4B-it` publicado por el usuario hunyakunexe (0 descargas y 0 likes en el momento de la consulta). Se presenta como un modelo de "conocimiento injertado" (knowledge-grafted) de arquitectura cruzada, bautizado como Chimera, y cuantizado a Q4 tanto en todas las capas como en los expertos enrutados (`--q4-all --q4-routed`).

El modelo resuelve un problema de despliegue: ofrece una inferencia propia en C++ (`nulla`) que funciona sin dependencias de Python pesadas, con soporte de chat interactivo, búsqueda y modo agente con un directorio de trabajo. Es relevante para desarrolladores que quieran ejecutar un modelo de 26B (activos A4B) en entornos Linux x86_64 con AVX2 y controlar el runtime completamente.

El repositorio ocupa 106,1 GB y la información pública es escasa: no se publican resultados de benchmarks, lista de idiomas ni detalles del pipeline. El modelo se distribuye con licencia Apache-2.0 y usa un formato propietario de pesos (`nulla_flagship.nulla`).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE derivado de google/gemma-4-26B-A4B-it (informacion adicional de arquitectura no disponible) |
| Parametros totales | 26B (segun el nombre del modelo base) |
| Parametros activos | A4B, aproximadamente 4B activos (segun el nombre del modelo base) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4 (cuantizacion Q4 en todas las capas, `--q4-all --q4-routed`) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | Formato propietario `.nulla` (`nulla_flagship.nulla`); no se indica GGUF ni safetensors |

## Arquitectura y entrenamiento

Nulla-Gen1.0 parte de `google/gemma-4-26B-A4B-it`, un modelo MoE con 26B de parámetros totales y aproximadamente 4B activos, cuyos detalles exactos de preentrenamiento (tokens totales, composición del dataset, uso de RLHF o DPO) no se publican en la información disponible. Sobre esa base se aplica un injerto de conocimiento entre arquitecturas ("Chimera"), con modelos donantes cuya lista exacta remite a un archivo `ingested_donors.json` que no se ha proporcionado en el texto.

La innovación técnica principal no es la arquitectura en sí, sino el runtime propio en C++17 compilado con `g++ -O3 -march=native -std=c++17 -pthread` y enlazado contra `libcurl`. La cuantización Q4 se aplica de forma global (`--q4-all`) y sobre los expertos enrutados (`--q4-routed`), lo que reduce el tamaño de un MoE de 26B a un orden de magnitud adecuado para equipos de consumo. No se documentan técnicas como decodificación especulativa ni atención lineal.

## Capacidades

- Generación de texto e instrucciones generales heredadas del modelo base `gemma-4-26B-A4B-it`.
- Chat interactivo multi-turno mediante el subcomando `./nulla chat`.
- Modo agente con directorio de trabajo (`--agent --workdir ./your_repo`), orientado a tareas sobre bases de código.
- Búsqueda integrada durante el chat (`--search`), con conectividad a red mediada por `libcurl`.
- Generación de código: el ejemplo de la model card trabaja sobre C++17 (ring buffer thread-safe), lo que sugiere cierta capacidad de programación de sistemas.
- Control de longitud de salida mediante `--max-tok`.
- Modo de inspección del modelo con `./nulla info`.
- Capacidades multilingües, de visión, audio o tool calling estándar: no disponibles en la documentación consultada.

## Casos de uso

- Asistente de desarrollo local sobre un repositorio: con `./nulla chat nulla_flagship.nulla --agent --workdir ./your_repo`, el modelo puede recorrer y consultar el código en un entorno sin dependencias de Python, útil en máquinas aisladas.
- Generación de fragmentos de sistemas en C++: la model card valida un caso de buffer circular thread-safe en C++17, aplicable a utilidades de red, estructuras de datos y componentes de bajo nivel.
- Investigación de campo sin internet: soporte de búsqueda opcional (`--search`) activable durante el chat, útil en escenarios con red intermitente.
- Prototipado rápido en estaciones Linux x86_64 AVX2: un binario único compilable con `g++` y libcurl elimina la pila de PyTorch/CUDA, adecuado para máquinas sin GPU dedicada.
- Educación y demostración de cuantización Q4 en MoE: permite mostrar de forma tangible cómo actúa `--q4-routed` sobre los expertos enrutados.
- Despliegue en infraestructura en contenedores: el binario único con direcciones HTTP por libcurl facilita el empaquetado en imágenes muy pequeñas frente a stacks de inferencia completos.
- Auditoría de conocimiento injertado: con `ingested_donors.json` y `./nulla info` se puede inspeccionar el origen y la composición de los donantes en un flujo reproducible.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. No hay datos de MMLU, HumanEval, GSM8K ni de latencia o throughput.

## Requisitos de hardware

- VRAM estimada: no disponible como cifra oficial. Con 26B de parámetros en Q4 el peso aproximado ronda los 13–16 GB, más overhead de contexto, aunque el autor no publica la cifra exacta.
- GPU recomendadas: no disponible, el autor no menciona requisitos de GPU.
- Cabe en consumer GPU: no confirmado. Por tamaño de pesos Q4 encaja en tarjetas de 16–24 GB (RTX 4090, RTX 4080), siempre que el runtime C++ soporte backend CUDA, condición no documentada.
- Opciones de despliegue: `./nulla` (runtime C++17 incluido; compilación con `g++ -O3 -march=native -std=c++17 -pthread`), y el propio modo `run`, `chat` y `agent`. Compatibilidad con vLLM, llama.cpp, Ollama o TGI: no disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Nulla-Gen1.0 | 26B (≈4B activos) | no disponible | sin benchmarks publicados | Apache-2.0 | Hugging Face (0 descargas) |
| google/gemma-4-26B-A4B-it (modelo base) | 26B (≈4B activos) | no disponible en esta ficha | benchmarks del original no consultados | depende del repositorio original (no confirmado) | Hugging Face |
| Alternativas cuantizadas Q4 del mismo base | 26B (≈4B activos) | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos suficientes para una comparativa cuantitativa con modelos de la misma categoría.

## Limitaciones y advertencias

- El modelo tiene 0 descargas y 0 likes en Hugging Face en el momento de la consulta; no hay evidencia comunitaria de uso ni validación externa.
- No se publican resultados de benchmarks; no es posible evaluar calidad frente a su modelo base.
- El "injerto de conocimiento" (Chimera) y la lista de donantes remiten a `ingested_donors.json`, no incluido en el texto de la model card; el contenido y la procedencia de los donantes no se pueden verificar.
- El formato de pesos `.nulla` es propietario y solo lo lee el binario `./nulla`; no es portable a vLLM, llama.cpp u otros stacks sin conversión, que no está documentada.
- No se especifican idiomas soportados; la cobertura multilingüe no se puede confirmar.
- La longitud de contexto no está documentada; aplicaciones que requieran ventanas largas no pueden dimensionarse a priori.
- Riesgo de alucinación y sesgos: no evaluados en la documentación disponible.
- La licencia Apache-2.0 permite uso comercial, pero conviene verificar los términos del modelo base (`google/gemma-4-26B-A4B-it`) antes de producción.
- El binario precompilado `./nulla` se distribuye en el repositorio; el autor indica recompilar con `g++` como opción, lo que exige revisar el código fuente antes de ejecutarlo en entornos sensibles.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/hunyakunexe/Nulla-Gen1.0
- Modelo base: https://huggingface.co/google/gemma-4-26B-A4B-it
- Fichero de donantes injertados (referenciado en la model card): `ingested_donors.json` en el repositorio del modelo.
- No se han encontrado otros enlaces (papers, blogs, demos o repositorios) en la información proporcionada.
