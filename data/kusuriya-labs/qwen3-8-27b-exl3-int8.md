# kusuriya-labs/Qwen3.8-27B-EXL3-INT8

## Resumen

Qwen3.8-27B-EXL3-INT8 es un repositorio unificado publicado por kusuriya-labs que contiene pesos cuantizados en formato EXL3-INT8 del modelo Qwen/Qwen3.8-27B, junto con drafters DFlash2 para decodificacion especulativa. No se trata de un modelo nuevo, sino de una distribucion de cuantizaciones optimizadas para el motor de inferencia shelf (desarrollado por el mismo autor) sobre hardware ROCm. El repositorio organiza los artefactos en ramas Git separadas seleccionables mediante `--revision`, dejando la rama `main` unicamente con documentacion y metadatos.

El modelo base es multimodal (pipeline image-text-to-text) con 27.000 millones de parametros, licencia Apache 2.0 e idiomas declarados ingles y japones. La cuantizacion EXL3-INT8 reduce el cuerpo del modelo a 14,29 GiB en la variante de 4,0 bits por peso y a 11,60 GiB en la de 3,05 bits por peso, lo que permite desplegarlo en GPUs de gama alta de consumo con 16 GiB o mas de VRAM.

La relevancia de esta publicacion radica en la combinacion de cuantizacion agresiva con decodificacion especulativa mediante DFlash2, que multiplica el throughput. Segun los datos del autor, la variante 3.05bpw con el drafter `dflash2-fp8` alcanza 114,10 tok/s de media en una Radeon R9700, frente a los 31,78 tok/s del modelo sin decodificacion especulativa. Los pesos no son cargables por Transformers, vLLM ni ExLlamaV3 estandar: requieren exclusivamente el motor shelf.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text); detalles de la arquitectura interna del modelo base no disponibles |
| Parametros totales | 27.000 millones (modelo base Qwen3.8-27B) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible en la informacion proporcionada (los ejemplos de arranque usan `--max-seq-len 8192`) |
| Tipos de cuantizacion | EXL3-INT8 (`mul1 = 0x00DCD12D`): 4,0 bpw y 3,05 bpw para el cuerpo; LM head 6-bit/5-bit; vision 6-bit/5-bit; MTP 4-bit; `embed_tokens` Int8W32; drafters en EXL3-INT8 4,0 bpw o FP8 E4M3 |
| Idiomas soportados | Ingles (en), japones (ja) |
| Licencia | Apache 2.0 |
| Formato de pesos | EXL3-INT8 propietario del motor shelf (no compatible con safetensors estandar, GGUF ni ExLlamaV3 upstream); drafter FP8 E4M3 con escalas BF16 por bloque 128x128 |

## Arquitectura y entrenamiento

El repositorio no entrena ningun modelo: distribuye cuantizaciones del modelo base Qwen/Qwen3.8-27B, cuya arquitectura interna (numero de capas, atencion, composicion del dataset de entrenamiento, uso de RLHF o DPO) no se detalla en la informacion proporcionada. Lo que si se documenta es el esquema de cuantizacion: el cuerpo se cuantiza a 4,0 o 3,05 bits por peso en formato EXL3-INT8 con identificador `mul1 = 0x00DCD12D`, mientras que componentes sensibles reciben mayor precision (LM head y vision a 6 o 5 bits, MTP a 4 bits, `embed_tokens` en Int8W32).

La innovacion tecnica principal es la integracion de DFlash2, un drafter de decodificacion especulativa derivado de z-lab/Qwen3.8-27B-DFlash2, disponible en dos variantes: EXL3-INT8 4,0 bpw (1,06 GiB, 36 lineales con codebooks `candidate_selector` Int8W32 y normas/convs en BF16) y FP8 E4M3 (1,97 GiB, escalas BF16 por bloque de 128x128). Segun el autor, en la R9700 con el cuerpo `4bpw` el drafter `dflash2-4bpw` logra una aceptacion media de 2,884 tokens (98,3% del BF16 de referencia) y coincidencia exacta 16/16 en generacion greedy; el drafter `dflash2-fp8` alcanza 2,939 de aceptacion (100,2% del BF16) con la misma coincidencia 16/16.

## Capacidades

- Generacion de texto y comprension de imagenes: el pipeline declarado es image-text-to-text, por lo que acepta entradas multimodales imagen y texto.
- Razonamiento y generacion de codigo: heredados del modelo base Qwen3.8-27B (capacidades especificas no detalladas en la model card del repositorio).
- Decodificacion especulativa integrada: soporte nativo de DFlash2 con `--dflash2-drafts` configurable (7 en el ejemplo de arranque) para acelerar la generacion.
- Multilingue limitado: ingles y japones declarados explicitamente.
- Inferencia en ROCm: el repositorio esta orientado a GPUs AMD via el motor shelf; no se documenta soporte CUDA.
- Preservacion de calidad bajo cuantizacion: metricas KL y coincidencia top-1 reportadas frente al modelo de referencia (0,0212 de KL media y 94,76% top-1 en 4bpw; 0,0595 y 91,15% en 3.05bpw, sobre casos R9700 cases-v1).

## Casos de uso

- Despliegue de un modelo multimodal de 27B en GPU de consumo: la variante `3.05bpw` ocupa 11,60 GiB y esta pensada para equipos con 16 GiB de VRAM, permitiendo ejecutar tareas de imagen-texto en hardware asequible.
- Servicio de inferencia de alta concurrencia en AMD: con el drafter `dflash2-fp8` y el cuerpo `3.05bpw` se alcanzan 114,10 tok/s medios en una Radeon R9700, adecuado para APIs internas con muchos usuarios simultaneos.
- Procesamiento de documentos con imagenes en japones e ingles: el pipeline image-text-to-text y el soporte de ambos idiomas lo hacen util para digitalizacion y extraccion de informacion de facturas, formularios o capturas.
- Generacion de codigo asistida en local: el modelo base Qwen3.8-27B puede emplearse para autocompletado y explicacion de codigo en un servidor shelf, sin depender de APIs externas.
- Prototipado de agentes con contexto moderado: el ejemplo de arranque usa `--max-seq-len 8192`, suficiente para conversaciones multi-turno y tareas de varios pasos con herramientas.
- Evaluacion de tecnicas de cuantizacion y decodificacion especulativa: las metricas KL, top-1 y aceptacion de drafters publicadas sirven como referencia reproducible para investigadores que comparan esquemas EXL3-INT8, FP8 y BF16.
- Investigacion sobre ROCm: el repositorio y el motor shelf documentan un stack completo de cuantizacion y serving para GPUs AMD, un nicho con menos herramientas maduras que CUDA.

## Benchmarks y rendimiento

Los unicos datos publicados en la informacion disponible son metricas internas del autor sobre una Radeon R9700 (casos R9700 cases-v1), no benchmarks academicos estandar:

| Configuracion | KL media | Top-1 coincidencia | Throughput (tok/s) |
|---|---|---|---|
| `4bpw` sin especulacion | 0,0212 | 94,76% | 31,78 |
| `4bpw` + `dflash2-4bpw` | no disponible | no disponible | 93,98 (media) |
| `3.05bpw` sin especulacion | 0,0595 | 91,15% | no disponible |
| `3.05bpw` + `dflash2-4bpw` | no disponible | no disponible | 104,66 (media) |
| `3.05bpw` + `dflash2-fp8` | no disponible | no disponible | 114,10 (media) |

No se han publicado resultados de benchmarks academicos (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM para el cuerpo: 14,29 GiB (`4bpw`) o 11,60 GiB (`3.05bpw`), a los que hay que sumar el drafter (1,06 GiB en `dflash2-4bpw` o 1,97 GiB en `dflash2-fp8`), la cache KV (BF16 en el ejemplo) y el margen del runtime.
- GPU objetivo documentada: AMD Radeon R9700 con ROCm. No se documenta soporte para NVIDIA ni CUDA.
- Cabe en GPU de consumo de 16 GiB o mas con la variante `3.05bpw`; la variante `4bpw` requiere previsiblemente 24 GiB o mas para dejar espacio a cache KV y drafter.
- Despliegue: exclusivamente mediante `shelf-server` del proyecto kusuriya-labs/shelf. No es compatible con vLLM, llama.cpp, Ollama, TGI, Transformers ni ExLlamaV3 upstream.
- Parametros de arranque relevantes: `--dflash2-drafts 7`, `--max-seq-len 8192`, `--kv-cache-dtype bf16`.
- Throughput medido: 31,78 tok/s sin especulacion y hasta 114,10 tok/s con `dflash2-fp8` en la R9700. Latencia por peticion no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.8-27B-EXL3-INT8 (este) | 27B | no disponible | EXL3-INT8 4,0/3,05 bpw | Apache 2.0 | Solo motor shelf, ROCm |
| Qwen/Qwen3.8-27B (base) | 27B | no disponible | BF16 original | Apache 2.0 | Transformers, vLLM y otros motores estandar |
| z-lab/Qwen3.8-27B-DFlash2 | drafter (tamano no disponible) | no disponible | BF16 | no disponible | Motor compatible con DFlash2 |

No se dispone de datos de benchmarks comparativos frente a otros modelos de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- Compatibilidad restringida: los pesos EXL3-INT8 (`mul1 = 0x00DCD12D`) no se pueden cargar con Transformers, vLLM ni ExLlamaV3 upstream; solo funcionan con el motor shelf, lo que limita la portabilidad y crea dependencia de un unico proyecto.
- Plataforma: orientado a ROCm y GPUs AMD; no hay soporte documentado para CUDA ni NVIDIA.
- Cobertura idiomatica limitada: solo ingles y japones declarados; el rendimiento en castellano no esta garantizado ni evaluado.
- Riesgo de alucinacion: inherente al modelo base; la cuantizacion a 3,05 bpw degrada la fidelidad (KL media 0,0595 y top-1 91,15% frente a 0,0212 y 94,76% en 4bpw), lo que puede aumentar errores en tareas sensibles.
- Sesgos: no se documenta ninguna evaluacion de sesgos en la informacion disponible.
- Madurez: el repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y fue creado el 2026-12-09; no hay evidencia de uso en produccion ni validacion independiente de las metricas del autor.
- Licencia: Apache 2.0 permite uso comercial, pero las condiciones del modelo base y del drafter derivado deben verificarse en sus respectivas model cards.
- Documentacion mayoritariamente en japones: la model card esta redactada en japones con un resumen en ingles, lo que puede dificultar la adopcion fuera de esa comunidad.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/kusuriya-labs/Qwen3.8-27B-EXL3-INT8
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Drafter DFlash2 de origen: https://huggingface.co/z-lab/Qwen3.8-27B-DFlash2
- Motor de inferencia shelf: https://github.com/kusuriya-labs/shelf
