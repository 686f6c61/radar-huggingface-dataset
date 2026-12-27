# arbicity/Qwen4-35B-A3B-ARBI-4.15bpw

## Resumen

`Qwen4-35B-A3B-ARBI-4.15bpw` es una cuantizacion de alta fidelidad del modelo Qwen4-35B-A3B, publicada por el usuario arbicity bajo el formato propietario ARBI v1 (trellis 2D L=16 con codebook `w20lloyd-tb`). Se trata de un modelo de generacion de texto con arquitectura MoE (35B parametros totales, 3B activos) y capacidades declaradas de contexto largo (hasta 128k tokens en las evaluaciones reportadas), pensado para servir en una unica GPU NVIDIA de gama workstation.

Su relevancia practica reside en el presupuesto de VRAM: el checkpoint cuantizado ocupa 20,96 GiB, lo que le permite arrancar en una GPU de 24 GB (RTX 4090, RTX 5090, A5000) donde un GGUF de 4 bits del mismo modelo (`UD-Q4_K_XL`, 28,64 GiB) no cabe. El autor reporta mejor fidelidad que EXL3 4,17 bpw y que GGUF `UD-Q3_K_XL` en todas las metricas evaluadas, y un rendimiento 2x superior frente a `llama.cpp` en prefill y throughput agregado multiusuario.

El modelo requiere el runtime propietario `arbi-serve`; no es un GGUF ni un safetensors estandar, por lo que no es directamente desplegable en vLLM, TGI, llama.cpp u Ollama.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con atencion lineal GDN y Per-Layer Embedding (PLE); base Qwen4-35B-A3B |
| Parametros totales | 35B (34,13B parametros cuantizados) |
| Parametros activos | 3B (según nomenclatura A3B del modelo base) |
| Longitud de contexto | Hasta 128k tokens evaluados; longitud maxima oficial no disponible |
| Tipos de cuantizacion | ARBI v1 `trellis_2d_l16_r8`, 4,1656 bpw efectivos, codebook `w20lloyd-tb`, rotacion Walsh-Hadamard de bloque 128, asignacion de tasa por capa guiada por Hessiano |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | ARBI v1 (no safetensors ni GGUF); checkpoint completo en disco con tablas PLE en RAM de host |
| Libreria / runtime | `arbi-serve` (requerido) |
| Descargas | 0 |
| Fecha de publicacion | 2026-12-27 |

## Arquitectura y entrenamiento

El modelo es una cuantizacion, no un entrenamiento nuevo. La arquitectura subyacente es Qwen4-35B-A3B, un transformer de mezcla de expertos con atencion lineal GDN (Gated Delta Network) y tablas Per-Layer Embedding (PLE) que, según la model card, se transmiten de forma nativa desde la RAM del host en lugar de residir integramente en VRAM. El checkpoint incluye ademas cabezas MTP (multi-token prediction) para decodificacion especulativa y torres de vision y audio del modelo base.

El proceso de cuantizacion es una busqueda trellis 2D de longitud L=16 con codebook de ventana tail-biting de 20 bits entrenado con Lloyd, busqueda Viterbi exacta en CUDA y salida prefill INT8 de un solo MMA. Se aplica una rotacion Walsh-Hadamard por bloques de 128 y una asignacion de bits por capa guiada por la matriz Hessiana. Las capas protegidas se mantienen en precision densa: `in_proj_a` e `in_proj_b` de la atencion lineal GDN, normalizaciones, gates de router y la cabeza MTP. La precision efectiva resultante es de 4,1656 bits por peso, equivalente a 17,77 GB de pesos cuantizados.

No hay informacion sobre el corpus de entrenamiento original de Qwen4-35B-A3B, el numero de tokens, la composicion del dataset ni si se aplico RLHF o DPO; esos datos corresponden al modelo base y no se detallan en esta ficha.

## Capacidades

- Generacion de texto con contexto largo: evaluado de forma determinista hasta 128k tokens, con deriva de perplejidad de +0,00038 respecto al profesor BF16.
- Decodificacion especulativa: incluye cabeza MTP empaquetada, aunque los benchmarks de throughput se reportan sin drafter.
- Soporte multimodal heredado: el checkpoint completo incluye torres de vision y audio del modelo base; el grado de soporte efectivo tras la cuantizacion no se detalla.
- Servicio multiusuario: el rendimiento reportado incluye 8 flujos concurrentes de 128k tokens (1.036,4 tok/s agregados en una RTX 5090).
- Compresion KV calibrada: el runtime `arbi-serve` activa por defecto compresion `tkv k4v4`, que reduce el consumo de memoria de la cache KV.
- API compatible: expone endpoints formato OpenAI (`/v1/chat/completions`, `/v1/responses`) y Anthropic (`/v1/messages`).
- Tool calling, function calling, modo thinking y razonamiento multi-paso: no disponible en la informacion proporcionada.

## Casos de uso

- Atencion al cliente automatizada con historial extenso: el modelo sostiene conversaciones multi-turno de hasta 128k tokens con 276,8 tok/s por flujo en una sola RTX 5090, lo que permite ventanas de contexto muy largas sin degradar la latencia percibida.
- Analisis de documentos largos en un solo pase: informes, expedientes o contratos de decenas de miles de tokens caben en una unica ventana de 128k, evitando pipelines de chunking y retrieval sobre documentos completos.
- Servicio multiusuario en una workstation: 1.036,4 tok/s agregados con 8 flujos concurrentes de 128k tokens permite atender a un equipo pequeno de analistas o desarrolladores con una sola GPU de 24-32 GB.
- Despliegue en hardware de gama prosumer: al ocupar 20,96 GiB, es viable en RTX 4090, RTX 5090 o A5000, escenario donde los GGUF de 4 bits del mismo modelo (28,64 GiB) no arrancan.
- Sustitucion directa de APIs de chat: los endpoints compatibles con OpenAI y Anthropic permiten migrar clientes existentes sin reescribir integraciones, cambiando solo la URL base.
- Experimentacion con cuantizacion trellis: util para investigadores que quieran medir el impacto de la cuantizacion ARBI frente a EXL3 o GGUF con metricas de fidelidad deterministas (KL, TVD, Top-1, delta de perplejidad) ya publicadas.
- Procesamiento por lotes de resumenes y extraccion: el prefill de 22.192 tok/s a 16k y 18.929 tok/s a 128k permite procesar conciencia de prompt larga con coste de prefill reducido frente a `llama.cpp` (9.990 tok/s a 16k).

## Benchmarks y rendimiento

Fidelidad frente al profesor BF16 (evaluacion greedily determinista, segun el autor):

| Cuantizacion / motor | VRAM | KL Eval v2 ↓ | TVD Eval v2 ↓ | Top-1 Eval v2 ↑ | KL 128k ↓ | ΔPPL 128k ↓ |
|---|---:|---:|---:|---:|---:|---:|
| ARBI 4,15 bpw (`arbi-serve`) — este repo | 20,96 GiB | 0,02294 | 0,04397 | 95,15% | 0,01866 | +0,00038 |
| EXL3 4,17 bpw (`arbi-serve`) | 21,93 GiB | 0,02482 | 0,04724 | 94,76% | 0,01976 | +0,010 |
| Unsloth `UD-Q3_K_XL` (`llama.cpp`) | 22,97 GiB | 0,03180 | 0,05406 | 93,95% | 0,02558 | no disponible |
| Unsloth `UD-Q4_K_XL` (`llama.cpp`) | 28,64 GiB | 0,02232 | 0,04397 | 95,00% | 0,01806 | no disponible |

Throughput en 1x RTX 5090 con `tkv k4v4` y sin drafter:

| Motor / cuantizacion | Dec. corto c1 | Prefill 16k c1 | Dec. 16k c1 | Dec. 16k c8 | Prefill 128k c1 | Dec. 128k c1 | Dec. 128k c8 |
|---|---:|---:|---:|---:|---:|---:|---:|
| `arbi-serve` ARBI 4,15 bpw | 295,5 tok/s | 22.192 tok/s | 280,9 tok/s | 1.209,2 tok/s | 18.929 tok/s | 276,8 tok/s | 1.036,4 tok/s |
| `arbi-serve` nvfp4 Blackwell | 275,0 tok/s | 27.481 tok/s | 261,3 tok/s | 1.114,4 tok/s | 22.823 tok/s | 256,2 tok/s | 1.086,3 tok/s |
| `llama.cpp` `UD-Q4_K_XL` | 204,5 tok/s | 9.990 tok/s | 195,2 tok/s | 609,7 tok/s | no disponible | no disponible | no disponible |

No se han publicado resultados de benchmarks academicos estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: 20,96 GiB con compresion KV `tkv k4v4` activada. Requiere ademas RAM de host suficiente para las tablas PLE del modelo, cuyo tamano no se detalla.
- GPU recomendadas: RTX 5090 (usada en los benchmarks), RTX 4090, A5000 y cualquier GPU NVIDIA con 24 GB o mas. La variante `arbi/nvfp4` esta pensada para Blackwell.
- Cabe en GPU de consumo: si, en modelos de 24 GB como RTX 4090 y RTX 5090. No cabe en GPUs de 16 GB ni inferiores.
- Opciones de despliegue: exclusivamente `arbi-serve` (Docker `registry.arbicity.com/arbi-serve` o CLI con `uvx arbi-serve`). No hay soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 295,5 tok/s en decodificacion de un solo flujo con prompt corto; 22.192 tok/s de prefill a 16k; 1.036,4 tok/s agregados con 8 flujos de 128k en una RTX 5090. No se reportan valores de latencia TTFT absoluta.

## Comparativa con modelos similares

| Modelo / cuantizacion | Parametros | Contexto | VRAM | Fidelidad (KL Eval v2) | Licencia | Runtime |
|---|---|---|---|---|---|---|
| Qwen4-35B-A3B ARBI 4,15 bpw (este repo) | 35B MoE / 3B activos | 128k evaluados | 20,96 GiB | 0,02294 | Apache 2.0 | `arbi-serve` |
| Qwen4-35B-A3B EXL3 4,17 bpw | 35B MoE / 3B activos | 128k evaluados | 21,93 GiB | 0,02482 | Apache 2.0 (heredada) | `arbi-serve` |
| Qwen4-35B-A3B Unsloth `UD-Q3_K_XL` | 35B MoE / 3B activos | no disponible | 22,97 GiB | 0,03180 | Apache 2.0 (heredada) | `llama.cpp` |
| Qwen4-35B-A3B Unsloth `UD-Q4_K_XL` | 35B MoE / 3B activos | no disponible | 28,64 GiB | 0,02232 | Apache 2.0 (heredada) | `llama.cpp` |

Los cuatro son cuantizaciones del mismo modelo base; la diferencia esta en el formato, la VRAM requerida y el runtime. Frente a `UD-Q4_K_XL`, este repositorio iguala la fidelidad (95,15% vs 95,00% Top-1, mismo TVD de 0,04397) usando 7,68 GiB menos de GPU.

## Limitaciones y advertencias

- Dependencia total de `arbi-serve`: el formato ARBI v1 no es estandar y no puede cargarse en vLLM, llama.cpp, TGI, Ollama ni transformers. Si el proyecto `arbi-serve` se abandona o cambia de licencia, la portabilidad del checkpoint es nula.
- Modelo sin traccion en la comunidad: 0 descargas y 0 me gusta en el momento de la consulta, publicado el mismo dia de la ficha. No hay validacion independiente de los numeros reportados, que proceden unicamente del autor.
- Fidelidad autoinformada: todas las metricas de KL, TVD, Top-1 y delta de perplejidad las publica el propio autor; no hay replicacion externa disponible.
- Idiomas no declarados: la model card no especifica cobertura linguistica ni rendimiento por idioma; cualquier uso en produccion multilingue requiere evaluacion previa.
- Riesgo de alucinacion: no se han publicado evaluaciones de veracidad ni de tasa de alucinacion; el modelo base Qwen4-35B-A3B tampoco tiene aqui datos de sesgo o toxicidad.
- Contexto maximo oficial no confirmado: las evaluaciones llegan a 128k, pero no se indica si esa es la ventana maxima soportada o solo el punto de evaluacion.
- Consumo de RAM de host: las tablas PLE se transmiten desde RAM, por lo que el nodo necesita memoria de sistema adicional cuyo requisito no se documenta.
- Requirement de KV compression: el presupuesto de 20,96 GiB asume `tkv k4v4`; desactivar la compresion aumentaria la VRAM por encima de los 24 GB.
- Licencia Apache 2.0: permite uso comercial, pero la licencia del modelo base no queda explicitamente confirmada en la informacion disponible mas alla de la declaracion del checkpoint.

## Enlaces

- [Hugging Face: arbicity/Qwen4-35B-A3B-ARBI-4.15bpw](https://huggingface.co/arbicity/Qwen4-35B-A3B-ARBI-4.15bpw)
- [Repositorio arbi-serve](https://github.com/arbicity/arbi-serve)
- [Repositorio turbo-attn (compresion KV calibrada)](https://github.com/arbicity/turbo-attn)
