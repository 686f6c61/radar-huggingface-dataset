# DMoreQ/engram-judge-rust

## Resumen

engram/rust-6l es un bi-encoder especializado en la deteccion de duplicados y clones de codigo Rust, desarrollado por DMoreQ dentro del proyecto engram-judge. Se trata de un modelo derivado por destilacion de un teacher mayor (engram/rust-10l) sobre una arquitectura ModernBERT de 6 capas, con 384 dimensiones ocultas y 6 cabezas de atencion, que produce embeddings de codigo comparables mediante similitud coseno. Su proposito es identificar pares de fragmentos Rust que son semanticamente equivalentes aunque difieran en forma, algo util para auditoria de repositorios, deteccion de plagio y control de calidad de codigo generado.

El modelo se distribuye cuantizado a INT8 por filas, con un peso en disco de 29,3 MB, y esta disenado para ejecutarse de forma totalmente local a traves del binario Rust `eg-judge`, sin Python en tiempo de ejecucion ni acceso a red. Con 26.935.360 parametros y una ventana de entrenamiento de 1024 tokens (ampliable a 2048 en servicio), es un modelo pequeno y rapido: en un Apple M3 Metal con batch 1 y `--max-len 2048` reporta una latencia p50 de 41,4 ms por par y un pico de RSS de 124,6 MB.

Es relevante ahora porque demuestra un patron de despliegue de modelos de codigo ligeros, offline-first y con cuantizacion agresiva, orientado a integrarse en pipelines de CI/CD y herramientas de desarrollo sin dependencias de infraestructura de inferencia pesada. Su licencia Apache 2.0 facilita la adopcion comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ModernBERT bi-encoder, 6 capas (patron full/sliding alternado), 384 dimensiones ocultas, 6 cabezas, mean pooling |
| Parametros totales | 26.935.360 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 1024 tokens en entrenamiento; 2048 en servicio (`max_len` en `index.json`) |
| Tipos de cuantizacion | INT8 por filas (`.q8`, desquantizacion lazy en dispositivo) |
| Idiomas soportados | codigo (Rust); el campo `language` de la model card indica `code` |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (repositorio Hub) y `.q8` INT8 para el runtime `eg-judge` |
| Vocabulario | 50.368 |
| Tamano en disco | 29,3 MB |
| Teacher | engram/rust-10l (10 capas, MIT, dataset `data-v3` con 18.272 triples) |

## Arquitectura y entrenamiento

El modelo es un bi-encoder basado en ModernBERT con 6 capas y un cuerpo seleccionado mediante Block-Influence sobre las capas `[0, 1, 6, 7, 8, 9]` del teacher. El patron de atencion alterna capas full y sliding (`[full, sliding, full, sliding, sliding, full]`), con 384 dimensiones ocultas y 6 cabezas. La agregacion de la representacion se realiza por mean pooling, produciendo un unico vector por fragmento de codigo que se compara con similitud coseno frente a un umbral calibrado.

El entrenamiento consistio en destilacion por autodistillacion de rango desde `engram/rust-10l` (10 capas, inicializado a partir de `jhu-clsp/ettin-encoder-32m` con licencia MIT), sobre el dataset `data-v3` de 18.272 triples, durante 1.200 pasos con `max_len` 1024. Posteriormente se aplico cuantizacion INT8 por filas mediante el script `scripts/quantize_owl.py`. No se documenta en la informacion disponible el uso de RLHF o DPO, ni la composicion detallada del dataset mas alla del numero de triples.

## Capacidades

- Deteccion de duplicados y clones de codigo Rust mediante embeddings y similitud coseno.
- Clasificacion de pares de fragmentos como duplicados o no duplicados a partir de un umbral de similitud (0,53 en la evaluacion reportada).
- Identificacion de equivalencia semantica entre fragmentos con diferencias de forma (mutantes y variantes estructurales).
- Discriminacion de pares de control (fragmentos no relacionados) con alta precision segun el slice `s4_rust_control`.
- Inferencia totalmente local y offline, sin acceso a red ni daemons en segundo plano.
- Ejecucion sin Python en tiempo de ejecucion a traves del binario Rust `eg-judge`.
- Soporte de desquantizacion lazy en dispositivo para el formato INT8.
- No se documentan capacidades de generacion de texto, razonamiento general, tool calling, agentes, vision ni audio.

## Casos de uso

- Auditoria de repositorios Rust: indexar los fragmentos de un repositorio y comparar pares para detectar codigo duplicado o copiado entre modulos, usando el umbral de 0,53 calibrado en la model card.
- Control de calidad de codigo generado por LLM: comparar el codigo producido por un asistente contra una base de fragmentos existente para detectar reproducciones literales o casi literales antes de aceptar un pull request.
- Deteccion de plagio en entornos academicos o corporativos: emparejar entregas o modulos Rust entre si y contra un corpus de referencia, con inferencia local que evita enviar codigo propietario a servicios externos.
- Integracion en CI/CD: ejecutar `eg-judge` como paso de validacion en pipelines que corren en hardware modesto, dado el peso de 29,3 MB y el pico de memoria de 124,6 MB.
- Deduplicacion de corpus de entrenamiento: limpiar datasets de codigo Rust eliminando fragmentos redundantes antes de usarlos para entrenar o ajustar otros modelos.
- Herramientas de desarrollo en el editor: ofrecer deteccion de duplicados en tiempo real o bajo demanda dentro de un IDE, aprovechando la latencia p50 de 41,4 ms por par en hardware Apple M3.
- Analisis de variantes y mutantes: apoyar estudios de robustez comparando mutantes de Rust contra el original, aunque con la cautela de que el slice `s2_rust_mutants` muestra un AUC de 0,6573.

## Benchmarks y rendimiento

Resultados declarados por el autor del modelo (no verificados) sobre el conjunto de test `s1_balanced` con 252 pares, umbral 0,53, `P1` y `--max-len 2048`:

| Slice | AUC | F1 | Umbral |
|---|---:|---:|---:|
| `s1_balanced` (test, 252 pares) | 0,9414 | 0,8841 | 0,53 |
| `s2_rust_mutants` (test, 195 pares) | 0,6573 | no disponible | no disponible |
| `s4_rust_control` (test, 120 pares) | 0,9985 | no disponible | no disponible |

Rendimiento medido en `target/release/eg-judge` sobre Apple M3 Metal, batch 1, `--max-len 2048`:

| Metrica | Valor |
|---|---|
| Latencia p50 | 41,4 ms por par |
| Latencia p95 | 59,4 ms por par |
| Pico de RSS | 124,6 MB |
| Disco | 29,3 MB |

No se han publicado en la informacion disponible resultados de benchmarks estandar como MMLU, HumanEval o GSM8K, ya que el modelo no esta orientado a generacion.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el peso INT8 en disco es de 29,3 MB y el pico de RSS medido es de 124,6 MB, por lo que el modelo cabe holgadamente en cualquier GPU de consumo.
- GPU recomendadas: no se especifican en la model card; el rendimiento reportado corresponde a Apple M3 Metal. Por tamano, es viable en GPUs de consumo como RTX 3060, RTX 4060 o superiores, asi como en CPU.
- Cabe en GPU de consumo: si, dado el tamano de 29,3 MB y el consumo de memoria medido.
- Opciones de despliegue: runtime propio `eg-judge` (binario Rust, `target/release/eg-judge`), con carga via `hf download DMoreQ/engram-judge-rust --local-dir ~/.engram/judge/models/rust-6l`. No se documenta soporte para vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: p50 de 41,4 ms y p95 de 59,4 ms por par en Apple M3 Metal con batch 1; no se reporta throughput agregado.

## Comparativa con modelos similares

No se dispone en la informacion proporcionada de comparaciones directas con otros modelos de deteccion de clones de codigo. Como referencias de la misma familia, la model card menciona:

| Modelo | Parametros | Capas | Licencia | Relacion |
|---|---|---|---|---|
| engram/rust-6l (este modelo) | 26.935.360 | 6 | Apache 2.0 | Destilado del teacher |
| engram/rust-10l | no disponible | 10 | MIT | Teacher, dataset `data-v3` con 18.272 triples |
| jhu-clsp/ettin-encoder-32m | no disponible | no disponible | MIT | Inicializacion del teacher |

No se dispone de datos de rendimiento de `engram/rust-10l` ni de `jhu-clsp/ettin-encoder-32m` en la informacion disponible para establecer una comparativa cuantitativa.

## Limitaciones y advertencias

- El modelo esta especializado exclusivamente en codigo Rust; no se documenta soporte para otros lenguajes de programacion.
- El rendimiento cae notablemente en el slice de mutantes (`s2_rust_mutants`, AUC 0,6573), lo que indica dificultad para detectar equivalencias tras mutaciones estructurales.
- Los resultados de benchmarks estan declarados por el autor y marcados como no verificados (`verified: false`); conviene validarlos en el dominio de uso concreto.
- El umbral de similitud (0,53) esta calibrado sobre `s1_balanced`; otros dominios pueden requerir recalibracion.
- La ventana de entrenamiento es de 1024 tokens, aunque el servicio usa 2048; fragmentos mas largos pueden truncarse o degradar la representacion.
- No se documentan sesgos especificos, pero al operar sobre codigo puede heredar sesgos del corpus de entrenamiento `data-v3`.
- Riesgo de falsos positivos y negativos en pares con similitud superficial alta pero semantica distinta, o viceversa.
- El despliegue depende del runtime propietario `eg-judge`; no se documenta compatibilidad con ecosistemas de inferencia estandar.
- La licencia Apache 2.0 permite uso comercial, pero debe verificarse la procedencia del teacher y del dataset `data-v3` para cumplimiento completo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/DMoreQ/engram-judge-rust
- Repositorio del runtime: https://github.com/dmoreq/engram-judge
- Teacher engram/rust-10l: no disponible como enlace directo en la informacion proporcionada
- Inicializacion jhu-clsp/ettin-encoder-32m: no disponible como enlace directo en la informacion proporcionada
