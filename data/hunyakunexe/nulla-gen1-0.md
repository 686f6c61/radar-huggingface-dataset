# hunyakunexe/Nulla-Gen1.0

## Resumen

Nulla-Gen1.0 es un modelo derivado de `google/gemma-4-26B-A4B-it` publicado por el usuario hunyakunexe en Hugging Face el 22 de diciembre de 2026. Se presenta como un "Chimera knowledge-grafted model" construido mediante un proceso de injerto de conocimiento a partir de modelos donantes (listados en un fichero `ingested_donors.json` no incluido en la información disponible) y empaquetado con un motor de inferencia propio en C++ (`nulla.cpp`) compilado con `g++ -O3 -march=native -std=c++17 -pthread` para Linux x86_64 con AVX2.

El modelo hereda la arquitectura del base Gemma 4 26B-A4B, es decir, un transformer con mezcla de expertos (MoE) de 26.000 millones de parametros totales y aproximadamente 4.000 millones de parametros activos por token, segun la nomenclatura del identificador. El autor indica cuantizacion Q4 aplicada de forma global y a los expertos enrutados (`--q4-all --q4-routed`), lo que eleva el tamano del repositorio a 218,8 GB, un valor desproporcionado para un modelo de 26B en Q4 y que sugiere la inclusion de multiples ficheros, pesos sin cuantizar o artefactos de entrenamiento adicionales.

Su relevancia es limitada pero ilustrativa: se trata de un experimento de la comunidad que combina injerto de conocimiento entre arquitecturas, cuantizacion agresiva y un runtime C++ propio con soporte de busqueda web (`--search`) y modo agente (`--agent --workdir`). No cuenta con pipeline declarado, no especifica idiomas soportados y registra 0 descargas y 1 like en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con mezcla de expertos (MoE), heredada de google/gemma-4-26B-A4B-it |
| Parametros totales | 26B (segun el identificador del modelo base) |
| Parametros activos | A4B, aproximadamente 4B activos por token |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4 (aplicada con `--q4-all --q4-routed`); otros formatos no disponibles |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Formato propietario `.nulla` (`nulla_flagship.nulla`) consumido por el binario `nulla`; no se confirma safetensors ni GGUF |

## Arquitectura y entrenamiento

El modelo parte de `google/gemma-4-26B-A4B-it`, un transformer con mezcla de expertos de 26.000 millones de parametros totales y unos 4.000 millones activos. Sobre esa base, el autor aplica un proceso que denomina "Chimera knowledge-grafting", consistente en injertar conocimiento de modelos donantes adicionales; la identidad, el numero y el tamano de esos donantes no se detallan en la model card, que remite a un fichero `ingested_donors.json` no disponible en la informacion proporcionada.

La cuantizacion se realiza con las opciones `--q4-all --q4-routed`, es decir, cuantizacion a 4 bits tanto de las capas densas como de los expertos enrutados. No se documenta el numero de tokens de entrenamiento, la composicion del dataset, ni si hubo fases de RLHF, DPO o ajuste por instrucciones mas alla del propio modelo base instruct. Tampoco se describe ninguna innovacion tecnica adicional como decodificacion especulativa o atencion lineal.

## Capacidades

- Generacion de texto y codigo, con ejemplos en la propia model card para C++17 (implementacion de un ring buffer thread-safe).
- Modo chat interactivo mediante el subcomando `chat`.
- Busqueda web integrada mediante la opcion `--search`.
- Modo agente con acceso a directorio de trabajo (`--agent --workdir ./your_repo`).
- Razonamiento por pasos y uso de herramientas: inferido del soporte de modo agente, aunque no se documenta soporte de function calling estructurado ni esquemas JSON.
- Capacidades multilingues: no disponible.
- Capacidades de vision, audio o modo de razonamiento explicito (etiquetas think): no disponibles.

## Casos de uso

- Generacion de codigo C++ en local: el autor propone explicitamente `./nulla run nulla_flagship.nulla "Write a thread-safe ring buffer in C++17." --max-tok 512`, lo que demuestra su uso para tareas de programacion de sistemas con un runtime minimo sin dependencias de Python.
- Asistente de desarrollo sobre un repositorio: con `--agent --workdir ./your_repo`, el modelo puede inspeccionar y modificar ficheros de un proyecto, adecuado para refactorizaciones o generacion de tests en entornos con la toolchain de C++ instalada.
- Chat con busqueda web: `--search` permite aumentar la respuesta con informacion externa, util para consultas tecnicas sobre documentacion o librerias que cambian con frecuencia.
- Inferencia aislada en maquinas Linux sin GPU: al ser un binario C++ con AVX2 y sin dependencias de Python, encaja en servidores CPU-only o entornos de investigacion con restricciones de instalacion.
- Experimentos de injerto de conocimiento: como modelo "Chimera", sirve de banco de pruebas para estudiar como el grafting de modelos donantes afecta al rendimiento frente al base Gemma 4.
- Prototipado de agentes locales: la combinacion de chat, busqueda y modo agente en un solo binario facilita construir automatizaciones locales sin infraestructura de orquestacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma fiable. Un Gemma 4 26B-A4B en Q4 requeriria del orden de 14-16 GB para pesos mas el overhead de contexto, pero el repositorio ocupa 218,8 GB, lo que impide inferir el tamano real de los ficheros de inferencia.
- GPU recomendadas: no disponible; el runtime documentado es CPU x86_64 con AVX2, no hay referencias a CUDA ni a GPU concretas (A100, H100, RTX 4090).
- Cabe en consumer GPU: no confirmado; no hay datos sobre el tamano del fichero `nulla_flagship.nulla`.
- Opciones de despliegue: exclusivamente el binario `nulla` (C++17, `-O3 -march=native -pthread`, enlazado con `libcurl`). No se menciona compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Nulla-Gen1.0 | 26B totales, ~4B activos (MoE) | no disponible | sin benchmarks | Apache 2.0 | Hugging Face (0 descargas) |
| google/gemma-4-26B-A4B-it | 26B totales, ~4B activos (MoE) | no disponible | no disponible | Apache 2.0 | Modelo base oficial |
| Alternativas comparables de la misma categoria | no disponible | no disponible | no disponible | no disponible | no disponible |

Nulla-Gen1.0 se diferencia de su base Gemma 4 26B-A4B en la cuantizacion Q4, el injerto de donantes y el runtime propio; el impacto de esos cambios sobre la calidad frente al modelo original no esta cuantificado.

## Limitaciones y advertencias

- Sesgos conocidos: no disponible; no hay evaluacion ni documentacion al respecto.
- Riesgo de alucinacion: no evaluado; el injerto de conocimiento de modelos donantes no documentados puede introducir degradacion o mezcla de comportamientos.
- Limitaciones de contexto o idioma: no disponibles; no se declara ventana de contexto ni lista de idiomas.
- Restricciones de licencia: la licencia declarada es Apache 2.0, pero los modelos donantes utilizados para el injerto podrian tener licencias distintas y no se listan en la informacion disponible.
- Tamano del repositorio anormal: 218,8 GB para un modelo de 26B en Q4 resulta inconsistente; conviene verificar que artefactos se descargan antes de clonar.
- Proyecto sin traccion: 0 descargas y 1 like, sin pipeline definido, sin ficheros de donantes accesibles y con un unico mantenedor; el mantenimiento futuro no esta garantizado.
- Runtime propietario: los pesos `.nulla` solo son consumibles por el binario `nulla`, lo que dificulta integrarlos con herramientas estandar del ecosistema (transformers, vLLM, llama.cpp).
- Entorno de ejecucion restringido: compilacion documentada para Linux x86_64 con AVX2; no se menciona soporte para ARM, macOS ni Windows.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/hunyakunexe/Nulla-Gen1.0
- Modelo base: https://huggingface.co/google/gemma-4-26B-A4B-it
