# Gavin-chen/gemma-4-12B-it-qat-Q3_8-Q2_8-GGUF

## Resumen
`Gavin-chen/gemma-4-12B-it-qat-Q3_8-Q2_8-GGUF` es una coleccion de checkpoints GGUF pre-cuantizados de Gemma 4 12B Instruct, derivados de `unsloth/gemma-4-12B-it-qat-GGUF` (licencia Apache 2.0). El autor emplea una familia de micro-bloques con codificador asimetrico ("mirror-codebook", QK = 256, doble SoA) y una matriz de importancia (`imatrix_unsloth.gguf_file`) para generar cuatro formatos: `Q3_8`, `Q3_16`, `Q2_8` y `Q2_16`. El repositorio pesa 19,8 GB y acumula 2154 descargas.

La motivacion principal es practica: segun el autor, los formatos `IQ3_S`, `IQ2_M` e `IQ2_S` de llama.cpp colapsan con perplexidad de 10^10-10^11 y 0,00 % de Top-1 sobre este checkpoint QAT, mientras que los cuatro formatos propuestos se mantienen estables con y sin imatrix. Esto permite ejecutar un modelo de 11.907.350.576 parametros en GPUs consumer de 8 GB con velocidades de decodificacion de 32-39 t/s.

El modelo base es Gemma 4 12B en variante instruct y cuantizacion QAT (Q4_0), por lo que el material resulta relevante para desarrolladores que necesitan desplegar modelo de texto conversacional en equipos modestos sin perder coherencia por culpa del esquema de cuantizacion. Los datos de arquitectura, contexto y benchmarks de capacidades del modelo base no se incluyen en la informacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base Gemma 4 12B; familia transformer de Google, dato no confirmado en la ficha) |
| Parametros totales | 11.907.350.576 (según metadatos del Hub) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | `Q3_8` 3,5625 bpw (5,42 GiB), `Q3_16` 3,3125 bpw (5,02 GiB), `Q2_8` 2,5625 bpw (4,14 GiB), `Q2_16` 2,3125 bpw (3,87 GiB); base QAT `Q4_0` |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (requiere fork `Gavin0725/llama.cpp-q3_8`) |

## Arquitectura y entrenamiento
El modelo base es Gemma 4 12B Instruct, publicado por Google y reconvertido a GGUF por Unsloth con pesos QAT `Q4_0`. Esta ficha no aporta detalles sobre el numero de tokens de entrenamiento, composicion del dataset, uso de RLHF/DPO ni innovaciones de atencion; toda esa informacion queda como "no disponible". Lo relevante en terminos de reproducibilidad es que el modelo parte de pesos Q4_0 ya entrenados con QAT, lo que explica la inestabilidad de los esquemas `IQ3_S/IQ2_M/IQ2_S` documentada por el autor.

La contribucion tecnica concreta de este repositorio es la familia de cuantizacion micro-bloque con codificador asimetrico "mirror-codebook" (`QK = 256`, doble estructura SoA, alineacion a 2 bytes) y el uso de la matriz de importancia `imatrix_unsloth.gguf_file` durante la cuantizacion. Los formatos generados emplean 3,5625, 3,3125, 2,5625 y 2,3125 bits por peso, reduciendo el espacio en disco entre 5,42 GiB y 3,87 GiB frente a los 6,26 GiB del base `UD-Q4_K_XL`.

## Capacidades
- Generacion de texto conversacional multi-turno (el checkpoint esta marcado como "conversational" y esta disenado para el modo `-cnv` de llama-cli).
- Capacidad de codigo, matematicas, razonamiento o vision no confirmada en la informacion disponible; hereda lo que ofrezca el modelo base Gemma 4 12B Instruct, que no se detalla en la ficha.
- Soporte de `tool calling` / `function calling`: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponibles (el campo de idiomas del Hub no esta relleno).
- Compatibilidad con endpoints (tag `endpoints_compatible`).
- No se documenta modo de razonamiento, vision, audio ni etiquetas think.

## Casos de uso
- **Asistente conversacional local en portatil con GPU de 8 GB**: usar `Q2_16` (3,87 GiB) o `Q3_16` (5,02 GiB) con `llama-cli -ngl 99 -cnv` permite mantener conversacion en una RTX 4060 Laptop de 8 GB a 39,37 t/s (`Q2_16`) o 34,66 t/s (`Q3_16`) de generacion, ideal para prototipos de chat local.
- **Despliegue en un portatil sin GPU dedicada**: los cuatro GGUF caben en RAM del sistema por debajo de 6 GiB, por lo que sirven para entornos de desarrollo con CPU (prefill 1185-1307 t/s y decodificacion 32-39 t/s en el benchmark del autor con CUDA, valores de referencia).
- **Testing de cuantizaciones para pipelines internos**: el repositorio incluye información cuantitativa (Perplejidad WikiText-2, KLD medio y 99 %, Top-1) para que un equipo elija el compromiso calidad/tamano antes de fijar un formato en produccion.
- **Generacion de texto offline en entornos con requisitos de privacidad**: al ejecutarse con llama.cpp local, la inferencia no requiere conexion de red, lo que encaja en flujos que no pueden enviar prompts a servicios externos.
- **Investigacion sobre KAT/QAT y cuantizacion**: el codificador mirror-codebook a 2,3-3,6 bpw es un objeto de estudio concreto para grupos que trabajan en esquemas sub-4 bits y su estabilidad con imatrix.
- **Prototipado en `endpoints_compatible`**: el tag sugiere compatibilidad con despliegues tipo endpoint; util para montar un servicio de chat sobre un fork concreto antes de validar con el modelo completo en un proveedor gestionado.
- **Evaluacion y comparativa de formatos GGUF**: el repositorio enlaza `BENCHMARK_REPORT.md`, con lo que se puede usar como caso de estudio para comparar `Q3_8` frente a `Q3_K_M` (5,67 GiB, PPL 22,21, 1109,5/29,88 t/s en la misma referencia).

## Benchmarks y rendimiento

Los valores siguientes son los reportados por el autor sobre WikiText-2 con alineacion de plantilla de chat de 30 cambios y una RTX 4060 de 8 GB. Se reproducen tal cual, sin modificaciones.

| Archivo | Formato | Tamano | PPL 30c chat | KLD medio vs base | KLD 99 % | Same Top-1 | RTX 4060 CUDA pp512 / tg128 (t/s) |
|---|---|---:|---:|---:|---:|---:|---:|
| `gemma-4-12B-it-qat-Q3_8.gguf` | Q3_8 (3,5625 bpw) | 5,42 GiB | 22,69 | 0,2617 | 2,402 | 80,28 % | 1185,8 / 32,48 |
| `gemma-4-12B-it-qat-Q3_16.gguf` | Q3_16 (3,3125 bpw) | 5,02 GiB | 25,31 | 0,3640 | 3,086 | 77,03 % | 1191,8 / 34,66 |
| `gemma-4-12B-it-qat-Q2_8.gguf` | Q2_8 (2,5625 bpw) | 4,14 GiB | 45,95 | 1,0913 | 7,399 | 59,62 % | 1260,3 / 37,02 |
| `gemma-4-12B-it-qat-Q2_16.gguf` | Q2_16 (2,3125 bpw) | 3,87 GiB | 52,87 | 1,2453 | 7,271 | 57,20 % | 1307,2 / 39,37 |
| *(referencia)* `Q3_K_M` | Q3_K_M | 5,67 GiB | 22,21 | 0,2365 | 2,209 | 82,05 % | 1109,5 / 29,88 |
| *(referencia)* `IQ3_S / IQ2_M / IQ2_S` | IQ upstream | 3,80-5,15 GiB | colapso 10^9-10^11 | 20,4-25,3 | — | 0,00 % | 1155-1169 / 28,0-32,8 |

Base de referencia: `gemma-4-12B-it-qat-UD-Q4_K_XL.gguf` (6,26 GiB, 329/329 Q4_0, PPL 30c chat = 20,53 ± 0,94). Comparacion adicional del autor: `Q2_16` frente a Gemma 4 12B no QAT mejora la PPL en -22,07 y el KLD medio en -32,7 % (74,94 a 52,87 y 1,8517 a 1,2453). No se han publicado en la informacion disponible resultados de benchmarks estandar tipo MMLU, HumanEval o GSM8K.

## Requisitos de hardware
- VRAM estimada: entre 3,87 GiB (`Q2_16`) y 5,42 GiB (`Q3_8`) solo para los pesos; el benchmark del autor los ejecuta en una RTX 4060 de 8 GB con `-ngl 99` (todos los capas en GPU), dejando margen para contexto y cache KV.
- GPU recomendadas: RTX 4060 (8 GB) como minimo validado; cualquier GPU NVIDIA con >= 6 GB, AMD ROCm o Apple Silicon con Metal son compatibles a nivel de llama.cpp, pero no hay metricas proporcionadas para esos entornos.
- Cabe en GPU consumer de 8 GB; `Q2_8` y `Q2_16` caben incluso en GPUs de 6 GB.
- Opciones de despliegue: solo el fork `Gavin0725/llama.cpp-q3_8` implementa los tipos `Q3_8 / Q3_16 / Q2_8 / Q2_16`; esta pendiente la inclusion en `ggml-org/llama.cpp` (RFC Discussion #35883 y PR #35964). vLLM, Ollama o TGI no cargan estos formatos hasta que el fork se integre.
- Latencia y throughput reportados en RTX 4060 8 GB: 1185,8-1307,2 t/s de prefill (pp512) y 32,48-39,37 t/s de generacion (tg128), mayores cuanto menor es el bit por peso.
- Compilacion sugerida por el autor: `cmake -B build -G Ninja -DGGML_CUDA=ON -DCMAKE_CUDA_ARCHITECTURES=native -DGGML_NATIVE=ON`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento de referencia | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `gemma-4-12B-it-qat-Q3_8` (este repo) | 11,907 B | no disponible | PPL 22,69; KLD 0,2617; 32,48 t/s en RTX 4060 | Apache 2.0 | Hugging Face, requiere fork llama.cpp |
| `gemma-4-12B-it-qat` `Q3_K_M` | 11,907 B | no disponible | PPL 22,21; KLD 0,2365; 29,88 t/s en RTX 4060 | Apache 2.0 (base) | llama.cpp estándar |
| `gemma-4-12B-it-qat` `IQ3_S/IQ2_M/IQ2_S` | 11,907 B | no disponible | colapso de PPL en este checkpoint QAT | Apache 2.0 (base) | llama.cpp estándar |
| `gemma-4-12B-it-qat-UD-Q4_K_XL` | 11,907 B | no disponible | PPL 20,53; 6,26 GiB | Apache 2.0 (base) | Hugging Face / Unsloth |

Otras comparativas con modelos de la misma categoria (por ejemplo Qwen o Llama 3 de ~12B) no aparecen en la informacion disponible.

## Limitaciones y advertencias
- **Dependencia de un fork**: los GGUF no se cargan en `llama.cpp` upstream a dia de hoy; el PR #35964 sigue en discusion. Usar solo en entornos controlados o en investigacion.
- **Calidad degradada en cuantizaciones bajas**: `Q2_8` (PPL 45,95, 59,62 % Top-1) y `Q2_16` (PPL 52,87, 57,20 % Top-1) se alejan sustancialmente del base (20,53). Para produccion revisar el impacto en tareas reales.
- **Riesgo de alucinacion**: no se han evaluado benchmarks de tareas (MMLU, HumanEval, GSM8K) en los datos; el comportamiento en razonamiento y codigo puede degradarse de forma no trivial respecto a los pesos completos.
- **Idiomas y contexto**: no se documentan idiomas soportados ni longitud de contexto; cualquier afirmacion al respecto seria especulativa.
- **Sesgos**: no se documentan sesgos conocidos ni evaluaciones de seguridad del modelo base.
- **Naturaleza del repositorio**: se trata de un "showcase" de un esquema de cuantizacion en desarrollo; no hay garantia de compatibilidad futura con versiones estandar de llama.cpp y los consumidores pueden no poder importarlo.
- **Licencia**: Apache 2.0 permite uso comercial, pero el modelo base (Gemma 4 12B) puede tener terminos adicionales de Google no detallados aqui; verificar antes de comercializar.
- **Riesgo de integracion**: el tag `endpoints_compatible` no garantiza que los proveedores gestionados acepten estos formatos.

## Enlaces
- Repositorio en Hugging Face: https://huggingface.co/Gavin-chen/gemma-4-12B-it-qat-Q3_8-Q2_8-GGUF
- Modelo base QAT en GGUF: https://huggingface.co/unsloth/gemma-4-12B-it-qat-GGUF
- Fork de llama.cpp: https://github.com/Gavin0725/llama.cpp-q3_8
- Discusion RFC en llama.cpp: https://github.com/ggml-org/llama.cpp/discussions/35883
- Pull request CPU-first: https://github.com/ggml-org/llama.cpp/pull/35964
- Informe de benchmarks: https://github.com/Gavin0725/llama.cpp-q3_8/blob/master/BENCHMARK_REPORT.md
- Showcase LFM2.5-230M: https://huggingface.co/Gavin-chen/LFM2.5-230M-Q3_8-Q2_8-GGUF
- Showcase Qwen3.5-9B: https://huggingface.co/Gavin-chen/Qwen3.5-9B-Q3_8-Q2_8-GGUF
