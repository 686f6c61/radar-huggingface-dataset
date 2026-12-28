# mhndayesh/Qwen4-35B-A3B-OctaQuanta-GGUF

## Resumen

Qwen4-35B-A3B-OctaQuanta-GGUF es una coleccion de cuantizaciones GGUF experimentales del modelo base Qwen/Qwen4-35B-A3B, publicada por el usuario mhndayesh el 25 de diciembre de 2026. El modelo base es un transformer de tipo Mixture of Experts (MoE) de la familia Qwen4, con 56.376.690.560 parametros totales segun los metadatos del Hub y una denominacion comercial de "35B-A3B" que indica 35.000 millones de parametros totales y aproximadamente 3.000 millones activos por token.

La aportacion principal de este repositorio no es el modelo en si, sino el esquema de cuantizacion OctaQuanta (codecs ODCE8, E8P12, QTIP, S4_K y trellis-quantization a 2, 3 y 4 bits) que comprime los pesos hasta rangos de 12,21 GB a 20,26 GB por variante, permitiendo ejecutar el modelo en una unica GPU consumer de 16 GB mediante un fork especifico de llama.cpp.

El interes para desarrolladores es doble: por un lado, ofrece una via para desplegar un MoE de 35B en hardware modesto; por otro, los propios autores advierten de que el proyecto es experimental y de que los tipos de tensor GGML personalizados (47, 48, 49 y 50) no son compatibles con llama.cpp upstream.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture of Experts (MoE) segun tags del modelo base (`qwen4_moe`, `moe`); detalles internos no disponibles |
| Parametros totales | 56.376.690.560 (metadatos del Hub); la denominacion del modelo indica 35B totales, discrepancia no aclarada en la model card |
| Parametros activos | Aproximadamente 3.000 millones segun la nomenclatura "A3B"; no confirmado en la model card |
| Longitud de contexto | No disponible en la model card; se verifican pruebas de recuperacion (needles) a 3.230, 7.135 y 14.855 tokens |
| Tipos de cuantizacion | E8P12 (2,0 bpw, GGML type 47), QTIP-2.5 (2,5 bpw, type 48), QTIP-3.0 (3,0 bpw, type 49), S4_K (4 bits, type 50), combinaciones mixtas E8P12+QTIP y E8P12+S4_K, cabecera MTP `blk.40` en Q5_K o QTIP-2.5 calibrado |
| Idiomas soportados | Ingles (en) y chino (zh) segun la model card; el tag `multilingual` aparece sin listado adicional |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF en pares de dos shards (`*-00001-of-00002.gguf` y `*-00002-of-00002.gguf`); tamano total del repo 453,2 GB |

## Arquitectura y entrenamiento

El modelo base Qwen/Qwen4-35B-A3B es un Mixture of Experts de la familia Qwen4. La cuantizacion conserva la estructura en dos shards: el primer shard contiene el modelo activo junto con la cabecera MTP `blk.40` (multi-token prediction), y el segundo shard contiene una tabla PLE/Engram de 11,52 GB en `Q4_0` que se carga mediante mmap en la memoria del host. Esta separacion es la clave para que el modelo quepa en 16 GB de VRAM.

Los pesos se comprimen con tecnicas de cuantizacion vectorial y trellis-quantization propias del proyecto OctaQuanta: E8P12 a 2,0 bits por peso, QTIP a 2,5 y 3,0 bits por peso, y S4_K a 4 bits. Se ofrecen variantes con cabecera MTP en Q5_K o en QTIP-2.5 calibrado (esta ultima reduce el shard en 283 MB). No se dispone de informacion sobre el dataset de entrenamiento del modelo base (numero de tokens, composicion, uso de RLHF o DPO) ni sobre innovaciones de atencion o decodificacion especulativa mas alla del MTP. Las variantes "mix" combinan dos codecs distintos y las "ultra" usan S4_K.

## Capacidades

- Generacion de texto conversacional (pipeline `text-generation`, tag `conversational`).
- Razonamiento y generacion de codigo: no documentado explicitamente en la model card; no disponible.
- Decodificacion con multi-token prediction (MTP) mediante la cabecera `blk.40`, que da nombre a las metricas "MTP2".
- Recuperacion de informacion en contexto largo: se verifican needles enterrados a 3.230, 7.135 y 14.855 tokens con resultado 5/5 en las siete variantes.
- Idiomas: ingles y chino.
- Compatibilidad con Flash Attention KV en diez combinaciones de tipos (`f16`, `bf16`, `q8_0`, `q4_0`, `q4_1`, `q5_0`, `q5_1` y pares mixtos).
- Soporte de ejecucion en GPU AMD (CDNA, RDNA1 a RDNA4) con el fork `octaquanta-llama.cpp`; el tag `cuda` sugiere compatibilidad NVIDIA, pero no hay benchmarks publicados en ese hardware.
- No se documentan capacidades de vision, audio, tool calling ni uso de agentes.

## Casos de uso

- Despliegue local de un MoE de gran escala: con las variantes E8P12 (12,21 a 12,49 GB) se puede servir el modelo en una GPU de 16 GB, dejando la tabla PLE/Engram mmap-eada en RAM del sistema.
- Servicio interactivo de chat en ingles o chino: la variante `qwen4_v5_fast_mix` logra 109,9 t/s con MTP2 y 100,2 t/s sin MTP en una RX 9070 XT, suficiente para conversacion en tiempo real.
- Procesamiento por lotes con prefill intensivo: con `pp512` a 1.982 t/s y `pp16384` hasta 3.434 t/s (KV `q4_0` en `Ultra`), es adecuado para tareas de resumen o extraccion sobre documentos largos.
- Analisis de documentos largos de hasta 14.855 tokens verificados: las pruebas de needles 5/5 a 16K indican que puede usarse para QA sobre contratos, informes o documentacion tecnica sin degradacion apreciable.
- Experimentacion en investigacion sobre cuantizacion extrema: el repositorio incluye auditorias con metodologia, JSON y logs sanitizados (`audits/t026_logs/`), lo que lo convierte en un banco de pruebas para estudiar el impacto de 2,0 a 4,0 bpw en calidad (PPL WT2) y velocidad.
- Evaluacion comparativa de hardware AMD: al ejecutar los mismos ficheros `.gguf` en CDNA, RDNA1/2/3 y RDNA4 con el fork, sirve para caracterizar rendimiento entre generaciones de GPU AMD dentro de un proyecto de infraestructura.
- Desarrollo de pipelines de inferencia en llama.cpp: el fork `octaquanta-llama.cpp` y el toolkit `OctaQuanta` permiten integrar los nuevos tipos de tensor en herramientas propias, siempre que se controle la rama y la version.

## Benchmarks y rendimiento

Datos publicados por el autor (todos medidos en AMD RDNA4, `RX 9070 XT`, `gfx1201`; no hay mediciones en NVIDIA ni CPU):

| Variante | Tamano shard 1 | WT2 PPL | Notas |
|---|---:|---:|---|
| FP8 oficial (referencia) | no disponible | 7,206 | Base de comparacion |
| `qwen4_v5_e8p12` | 12,49 GB | 7,477 | 2,0 bpw |
| `qwen4_v5_e8p12_mtp25` | 12,21 GB | 7,477 | MTP QTIP-2.5 calibrado |
| `qwen4_v5_fast_mix` | 14,06 GB | 7,374 | 109,9 t/s MTP2; 100,2 t/s; `pp512` 1.982 t/s |
| `qwen4_v5_mix_e8p12_qtip30` | 14,34 GB | 7,330 | — |
| `qwen4_v5_qtip25` | 14,51 GB | 7,284 | Mejor PPL de una sola tarjeta |
| `qwen4_v5_qtip25_mtp25` | 14,22 GB | 7,284 | 105,5 t/s MTP2 |
| `qwen4_v5_qtip30` | 16,52 GB | 7,214 | Requiere 24 GB o 2x16 GB |
| `qwen4_v5_ultra` | 20,26 GB | 7,166 | -0,56 % frente a FP8 |
| `qwen4_v5_ultra_lite` | no disponible | 7,199 | 87,0 t/s MTP2 en 2x GPU |

Resultados adicionales de contexto largo: 21/21 prompts cortos y medios superados, 7/7 needles 5/5 exactos a 3.230 tokens (prefill 2.027 a 2.429 t/s) y 5/5 needles a 7.135 y 14.855 tokens. No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks de conocimiento en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: entre 12,21 GB (E8P12 con MTP QTIP-2.5) y 20,26 GB (Ultra) para el shard activo, mas 11,52 GB de tabla PLE/Engram en RAM del host via mmap.
- GPU recomendadas segun el autor: 1x 16 GB para E8P12, fast_mix, mix y qtip25; 24 GB o 2x 16 GB con `-sm layer` para qtip30 y Ultra.
- Cabe en GPU consumer: si, en tarjetas de 16 GB como la RX 9070 XT usada en las pruebas. No hay mediciones en RTX 4090, A100 ni H100.
- Opciones de despliegue: exclusivamente `octaquanta-llama.cpp` (rama `octaquanta`), o la alternativa nativa `.strata v1.1` del repositorio `Qwen4-35B-A3B-OctaQuanta-Strata`, que alcanza hasta 191,9 t/s en una GPU de 16 GB. No compatible con llama.cpp upstream, vLLM, Ollama ni TGI.
- Latencia y throughput: 109,9 t/s con MTP2 en `fast_mix`; `pp512` 1.982 t/s; `pp16384` hasta 3.434 t/s con KV `q4_0` en `Ultra`.
- Arquitecturas AMD soportadas: CDNA (`gfx906`, `gfx90a`, `gfx942`), RDNA1 (`gfx1010`), RDNA2 (`gfx1030`-`gfx1036`), RDNA3/3.5 (`gfx1100`-`gfx1103`, `gfx1151`).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento documentado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B (base, BF16/FP8) | 35B totales segun nombre; 56,4B en metadatos | No disponible | PPL WT2 FP8 7,206 | Apache-2.0 | Hugging Face |
| Qwen4-35B-A3B-OctaQuanta-GGUF | Mismo modelo base | No disponible; verificacion hasta 14.855 tokens | PPL 7,166-7,477; 87-110 t/s | Apache-2.0 | Hugging Face (15.770 descargas) |
| Qwen4-35B-A3B-OctaQuanta-Strata | Mismo modelo base | No disponible | Hasta 191,9 t/s en 1x 16 GB | Apache-2.0 (presumible por herencia) | Hugging Face |
| Alternativas de cuantizacion estandar (no proporcionadas) | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone en la informacion proporcionada de datos sobre otras familias comparables (Llama, Mistral, DeepSeek) del mismo tamano o tarea.

## Limitaciones y advertencias

- Proyecto experimental: la propia model card lo etiqueta como tal; no hay garantia de estabilidad ni de compatibilidad futura.
- Incompatibilidad de formato: los tipos GGML 47, 48, 49 y 50 son propietarios y requieren el fork `octaquanta-llama.cpp`; cualquier actualizacion de llama.cpp upstream no los cargara.
- Todos los benchmarks publicados se midieron en una unica GPU AMD RDNA4 (`gfx1201`); no hay datos de rendimiento en NVIDIA, otra generacion de AMD ni CPU, aunque los ficheros deberian ser identicos entre generaciones AMD.
- Discrepancia de parametros: los metadatos del Hub indican 56.376.690.560 parametros mientras el nombre del modelo indica 35B; no se aclara en la model card.
- Riesgo de alucinacion: no evaluado; no hay datos de benchmarks de conocimiento o fidelidad en la informacion disponible.
- Contexto: no hay longitud de contexto oficial publicada; las pruebas empiricas llegan a 14.855 tokens, pero no se garantiza comportamiento mas alla.
- Idiomas limitados a ingles y chino; no se evalua el castellano.
- Licencia Apache-2.0 del modelo base, pero el uso comercial del pipeline de cuantizacion y del fork no se detalla en la informacion disponible; conviene revisar la licencia de `OctaQuanta` y `octaquanta-llama.cpp`.
- Tamano del repositorio: 453,2 GB, lo que implica coste de almacenamiento elevado aunque solo se descargue una variante.
- Seguridad: la cuantizacion a 2 bits puede degradar tareas sensibles a precision; se recomienda validar en el dominio concreto antes de produccion.

## Enlaces

- Hugging Face del modelo: https://huggingface.co/mhndayesh/Qwen4-35B-A3B-OctaQuanta-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Variante nativa Strata: https://huggingface.co/mhndayesh/Qwen4-35B-A3B-OctaQuanta-Strata
- Coleccion OctaQuanta: https://huggingface.co/collections/mhndayesh/octaquanta
- Repositorio del toolkit de cuantizacion: https://github.com/mhndayesh/OctaQuanta
- Fork de llama.cpp: https://github.com/mhndayesh/octaquanta-llama.cpp
- Repositorio Strata: https://github.com/mhndayesh/octaquanta-Strata
- Guia de configuracion de agente: https://github.com/mhndayesh/octaquanta-llama.cpp/blob/octaquanta/docs/AGENT_SETUP.md
- Logs de auditoria T-026: https://github.com/mhndayesh/OctaQuanta/blob/main/audits/t026_logs/README.md
