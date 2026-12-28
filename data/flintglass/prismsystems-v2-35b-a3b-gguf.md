# flintglass/PrismSystems-v2-35B-A3B-GGUF

## Resumen

PrismSystems-v2-35B-A3B-GGUF es la distribucion cuantizada en formato GGUF del modelo PrismSystems-v2-35B-A3B, un ajuste fino de tipo LoRA sobre Qwen/Qwen3.6-35B-A3B desarrollado por el usuario flintglass. El modelo esta especializado en generacion de codigo de sistemas y backend en cinco lenguajes (C++20, Go, Rust, TypeScript y Python con FastAPI), con enfasis en que el codigo generado supere verificacion por compilador real y sanitizadores de memoria, concurrencia o tipos.

El ajuste se ha realizado sobre 10.000 tareas verificadas en vivo por compiladores oficiales (`g++ 11.4.0`, `go 1.23.4`, `rustc 1.84.0`, `tsc 5.7.2` y `TestClient` de FastAPI con Pydantic v2). El autor reporta una mejora de la tasa de acierto macro en tareas retenidas de 38,40 % a 62,80 % (+24,40 puntos) con una reduccion media de tokens de salida del 34 %.

La distribucion publicada en el Hub es unicamente la version Q4_K_M en un archivo GGUF de 20,25 GB, orientada a inferencia con `llama.cpp` y Ollama. Por su naturaleza MoE y su tamano de pesos completos (35.505.251.456 parametros), busca ofrecer nivel de modelos de 35B en un perfil de memoria compatible con estaciones de trabajo de una o dos GPU consumer de gama alta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (derivada de Qwen/Qwen3.6-35B-A3B; detalles internos de la arquitectura base no disponibles en la informacion proporcionada) |
| Parametros totales | 35.505.251.456 (segun metadatos del Hub) |
| Parametros activos | 3B (segun el sufijo A3B del identificador; cifra exacta no disponible) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Unica cuantizacion publicada: Q4_K_M (GGUF) |
| Idiomas soportados | No disponibles (los tags y datos publicados no declaran idiomas) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (archivo `PrismSystems-v2-35B-A3B-Q4_K_M.gguf`, 20,25 GB) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.6-35B-A3B, un transformer de mezcla de expertos con aproximadamente 35,5B de parametros totales y 3B activos segun el identificador. Sobre esa base se aplica un adaptador LoRA (publicado aparte en `flintglass/PrismSystems-v2-35B-A3B`) entrenado con 10.000 tareas verificadas por compiladores reales en cinco entornos: C++20 con `g++ -std=c++20 -O2 -Wall -Wextra -Werror -fsanitize=undefined -D_GLIBCXX_DEBUG`, Go 1.23.4 con `go vet` y `go test -race`, Rust 1.84.0 con `rustc --edition 2021 -D warnings` y `#![forbid(unsafe_code)]`, TypeScript 5.7.2 con banderas estrictas (`--strict`, `--noUncheckedIndexedAccess`, `--noImplicitOverride`) y pruebas en Node 22, y FastAPI con `TestClient`, Pydantic v2 y pruebas HTTP ocultas.

Los datos de entrenamiento provienen de cinco corpus sinteticos propiedad del autor y publicados en el Hub con licencia Apache-2.0 (PrismCpp-Hard-Corpus, PrismGo-Hard-Corpus, PrismRust-Hard-Corpus, PrismTS-Hard-Corpus y PrismFastAPI-Hard-Corpus), generados con profesores Apache-2.0: `google/gemma-4-26b-a4b-it` y `openai/gpt-oss-120b`. La seleccion de checkpoint se hizo estrictamente sobre el conjunto de validacion (`best_epoch=1`), sin regresiones reportadas en ninguno de los cinco compiladores. La model card no documenta datos referentes a RLHF, DPO ni innovaciones de decodificacion especulativa.

## Capacidades

- Generacion de codigo en C++20, Go 1.23, Rust 2021, TypeScript 5.7 y Python con FastAPI, con enfasis en que compile y pase pruebas sin errores.
- Codigo orientado a sistemas: gestion de memoria con `_GLIBCXX_DEBUG` y UBSan en C++, concurrencia verificada con `go test -race` en Go, y codigo Rust sin bloques `unsafe`.
- Implementacion de APIs HTTP con FastAPI, validacion de modelos con Pydantic v2 y pruebas con `TestClient`.
- Generacion en TypeScript con tipado estricto y compatibilidad con el ejecutor de pruebas de Node 22.
- Capacidad conversacional (tag `conversational` en el Hub), con aptitud para instrucciones multiplanteamiento.
- Compatibilidad con endpoints de inferencia del Hub (`endpoints_compatible`).
- Capacidad de funcionar como asistente de refactorizacion enfocado en advertencias de compilador y deteccion de tipos.
- Soporte de tool calling y de agentes multi-paso: no disponible en la informacion proporcionada.
- Capacidades de vision o audio: no disponible en la informacion proporcionada.

## Casos de uso

- Revision de PR en C++20: el modelo genera parches que se compilan con `-Werror -fsanitize=undefined -D_GLIBCXX_DEBUG` en un pipeline de CI, filtrando propuestas antes de las revistas humanas y reduciendo el bucle de correcciones de advertencias.
- Generacion de clientes HTTP en Go con seguridad para concurrencia: el modelo produce manejadores que superan `go vet` y `go test -race`, utiles en servicios que deben convivir con goroutines y cronometros sin carreras.
- Bibliotecas Rust sin `unsafe`: el modelo escribe modulos que compilan con `-D warnings` y respetan `#![forbid(unsafe_code)]`, adecuados para equipos que aplican esa politica de forma estricta.
- Implementacion de APIs FastAPI con Pydantic v2: el modelo genera routers, modelos de entrada y salida y pruebas con `TestClient` y casos ocultos, lo que acelera la puesta en marcha de microservicios Python con tipado rigido.
- Migraciones desde JavaScript a TypeScript estricto: el modelo anade anotaciones adecuadas para `--noUncheckedIndexedAccess` y `--noImplicitOverride`, reduciendo iteraciones en el proceso de adopcion de TypeScript 5.7.
- Asistente local para desarrollo sin conexion: al estar distribuido como GGUF Q4_K_M de 20,25 GB, puede ejecutarse en Ollama o `llama.cpp` en un portatil o estacion de trabajo sin depender de APIs de terceros, cumple con la licencia Apache-2.0 y permite auditar prompts y codigo dentro de la propia red.
- Generacion de pruebas unitarias para modulos existentes: el modelo puede producir suites de pruebas al estilo de los corpus de entrenamiento (pruebas con compilador, `go test -race`, Node `--test`, `TestClient`) que sirvan como punto de partida para cubrir codigo heredado.

## Benchmarks y rendimiento

Resultados publicados por el autor sobre 1.000 tareas retenidas (200 por lenguaje), comparando la base Qwen/Qwen3.6-35B-A3B con el modelo ajustado. La metrica es Pass@1 medida por el compilador o sanitizador en vivo.

| Lenguaje / oraculo | n | Base Pass@1 | PrismSystems-v2 Pass@1 | Delta | Tokens medios (base -> ajustado) |
|---|---:|---:|---:|---:|---:|
| C++20 (`g++ -Werror -fsanitize=undefined -D_GLIBCXX_DEBUG`) | 200 | 22,50 % | 53,50 % | +31,00 pts | 1318,5 -> 916,2 |
| Go 1.23.4 (`go vet` + `go test -race`) | 200 | 67,50 % | 87,00 % | +19,50 pts | 982,8 -> 666,9 |
| Rust 1.84.0 (`rustc -D warnings`, `forbid(unsafe_code)`) | 200 | 31,00 % | 36,50 % | +5,50 pts | 1249,1 -> 776,2 |
| TypeScript 5.7.2 (`tsc --strict`, Node 22 `--test`) | 200 | 17,50 % | 58,50 % | +41,00 pts | 1465,5 -> 957,9 |
| Python FastAPI (`TestClient`, Pydantic v2) | 200 | 53,50 % | 78,50 % | +25,00 pts | 1256,3 -> 822,6 |
| **Macro de los 5 lenguajes** | 1000 | 38,40 % | 62,80 % | +24,40 pts | 1254,4 -> 828,0 |

No se han publicado resultados de MMLU, HumanEval, GSM8K ni de benchmarks generalistas en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia con Q4_K_M: aproximadamente 20,25 GB solo de pesos; sumando cache KV, el consumo realista se situa en el rango de 22 a 26 GB segun contexto y lotes.
- GPU recomendadas: una unica A100 40/80 GB, H100 80 GB, L40S 48 GB, RTX A6000 48 GB o RTX 6000 Ada 48 GB pueden ejecutar el modelo con comodidad.
- GPU consumer: en configuracion de una sola tarjeta, requiere al menos 24 GB de VRAM (RTX 3090, RTX 4090, RTX 4080 Super con offload parcial no recomendado). Con 16 GB o menos no cabe sin descarga a RAM o sin cuantizaciones mas agresivas no publicadas.
- Opciones de despliegue: `llama.cpp` (`llama-cli -hf flintglass/PrismSystems-v2-35B-A3B-GGUF:Q4_K_M`), Ollama (`ollama run hf.co/flintglass/PrismSystems-v2-35B-A3B-GGUF:Q4_K_M`) y cualquier servidor compatible con GGUF (llama-server). vLLM y TGI no aceptan GGUF Q4_K_M de forma directa en la informacion disponible.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada. Al tratarse de un MoE con ~3B activos, se espera un throughput alto en comparacion con un dense de 35B, pero el dato no esta publicado.

## Comparativa con modelos similares

| Modelo | Parametros totales / activos | Contexto | Licencia | Enfoque | Evaluacion publicada |
|---|---|---|---|---|---|
| PrismSystems-v2-35B-A3B (este) | 35,5B / ~3B | No disponible | Apache-2.0 | Codigo de sistemas C++/Go/Rust/TS/FastAPI con compilador | Pass@1 compilado por lenguaje (seccion anterior) |
| Qwen/Qwen3.6-35B-A3B (base) | 35,5B / ~3B | No disponible | Apache-2.0 | Modelo generalista | Es la referencia base de la tabla anterior |
| flintglass/PrismSystems-v2-35B-A3B (adaptador LoRA) | Adaptador sobre la base | No disponible | Apache-2.0 | Mismo especialista, sin cuantizar | Mismos resultados que la version GGUF |
| Otros modelos generalistas del rango 30-40B MoE | No disponible | No disponible | Variable | Generalista | No disponible en la informacion proporcionada |

No se dispone de otros modelos comparables publicados con resultados homogeneos en los mismos cinco lenguajes y con el mismo protocolo de verificacion en vivo.

## Limitaciones y advertencias

- La evaluacion cubre exclusivamente tareas autocontenidas de un solo modulo por lenguaje. Sistemas de construccion multi-crate o multi-TU y servicios de red externos quedan fuera del alcance del benchmark segun el propio autor.
- No hay resultados publicados de benchmarks generalistas (MMLU, HumanEval, GSM8K u otros); el rendimiento fuera del nicho de programacion verificada por compilador no esta cuantificado.
- Los datos de entrenamiento son enteramente sinteticos y generados por profesores Apache-2.0; el autor lo advierte de forma explicita, y los sesgos de los profesores pueden propagarse al modelo ajustado.
- La distribucion publicada es unicamente Q4_K_M. Usar otras cuantizaciones implicaria cuantizar uno mismo a partir del adaptador, con riesgo de degradar el comportamiento en los verificadores estrictos (por ejemplo `go test -race` o `-Werror`).
- La diferencia menor en Rust (+5,50 puntos) sugiere que el modelo no esta igual de maduro en los cinco lenguajes y su uso en Rust en produccion debe evaluarse con cuidado.
- La licencia Apache-2.0 declara permisos comerciales amplios, pero al ser un modelo derivado de Qwen/Qwen3.6-35B-A3B conviene revisar tambien las condiciones de la base y los avisos de derechos de terceros.
- El repositorio registra 0 descargas y 0 likes en el momento de redactar esta ficha, por lo que no existe todavia validacion externa de la comunidad.
- El contexto maximo no esta documentado en la informacion proporcionada; no debe asumirse un tamano superior al de la base sin verificarlo en la configuracion del modelo.
- Riesgo de alucinacion en APIs o firmas de librerias: aunque el modelo haya sido verificado por compilador en entrenamiento, las tareas de evaluacion son autocontenidas y el comportamiento con librerias reales de terceros no esta medido.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/flintglass/PrismSystems-v2-35B-A3B-GGUF
- Adaptador LoRA de origen: https://huggingface.co/flintglass/PrismSystems-v2-35B-A3B
- Modelo base: https://huggingface.co/Qwen/Qwen3.6-35B-A3B
- Corpus de entrenamiento (C++): https://huggingface.co/datasets/flintglass/PrismCpp-Hard-Corpus
- Corpus de entrenamiento (Go): https://huggingface.co/datasets/flintglass/PrismGo-Hard-Corpus
- Corpus de entrenamiento (Rust): https://huggingface.co/datasets/flintglass/PrismRust-Hard-Corpus
- Corpus de entrenamiento (TypeScript): https://huggingface.co/datasets/flintglass/PrismTS-Hard-Corpus
- Corpus de entrenamiento (FastAPI): https://huggingface.co/datasets/flintglass/PrismFastAPI-Hard-Corpus
