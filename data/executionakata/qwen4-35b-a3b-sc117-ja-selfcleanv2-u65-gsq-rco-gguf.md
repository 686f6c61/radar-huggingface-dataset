# executionakata/Qwen4-35B-A3B-SC117-JA-SelfCleanV2-u65-GSQ-RCO-GGUF

## Resumen
`Qwen4-35B-A3B-SC117-JA-SelfCleanV2-u65-GSQ-RCO-GGUF` es una cuantificación GGUF de precisión mixta publicada por `executionakata` el 25 de diciembre de 2026, derivada de la variante «abliterated» (sin mecanismos de rechazo) realizada por `SC117` sobre el modelo MoE `Qwen/Qwen4-35B-A3B`. Incluye un LoRA japonés propio (`Self Clean v2`, rango 16, alfa 32, una época, licencia Apache-2.0) aplicado a una escala de 0,65, junto con una cabeza de salida condicionada en japonés que modifica el reparto de logits para reducir la fuga de chino en respuestas en japonés (etiqueta `no-zh-leak`).

El modelo se publica en seis configuraciones: tres cuantizaciones `GSQ-RCO` (`IQ3_S`, `IQ3_XXS` e `IQ2_S`) combinadas con dos perfiles, `Coding/` (diálogos técnicos y código en japonés) y `Novel/` (creación literaria y rol en japonés). Su relevancia práctica radica en que permite ejecutar un MoE de aproximadamente 35 000 millones de parámetros con unos 3 000 millones activos en GPU de consumo de 12-16 GB gracias a la cuantización agresiva, manteniendo las proyecciones de atención y Gated DeltaNet en `Q8Dense`.

El repositorio ocupa 94,5 GB, pero solo contiene el primer fichero de cada shard (`*-00001-of-00002.gguf`); es necesario descargar aparte la tabla N-gram del repositorio `ISTA-DASLab/Qwen4-35B-A3B-GSQ-RCO-GGUF`, en formato `BF16` (40,96 GB) como opción recomendada o `Q8_0` (21,76 GB), que consume almacenamiento o RAM pero no VRAM durante la búsqueda.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con decodificación especulativa MTP (bloque `blk.40`) y capas Gated DeltaNet (130 proyecciones) |
| Parametros totales | 35B (según el nombre del modelo; no se publica el desglose exacto) |
| Parametros activos | 3B (aproximado, según el nombre `A3B`) |
| Longitud de contexto | No disponible de forma explícita; el autor valida contextos superiores a 26K tokens |
| Tipos de cuantizacion | `IQ3_S` (3,50+ bpw), `IQ3_XXS` (3,25+ bpw), `IQ2_S` (2,75+ bpw); proyecciones de atención y GDN en `BF16`+`Q8_0` (`Q8Dense`); cabeza de salida `Q6_K`; embeddings `token_embd` en `BF16` |
| Idiomas soportados | Japonés (ja) e inglés (en); el perfil `no-zh-leak` suprime la fuga a chino |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (sharded en dos ficheros; se publica solo el shard 1 de cada configuración) más tabla N-gram externa en GGUF |

## Arquitectura y entrenamiento
El modelo base es un Transformer de mezcla de expertos (`Qwen4-35B-A3B`) con activación dispersa de aproximadamente 3 000 millones de parámetros por token. Añade mecanismos propios de generación especulativa (bloque MTP `blk.40`) y capas `Gated DeltaNet`, cuyas 130 proyecciones (100 tensores fusionados) se han promovido a `BF16` para 20 y `Q8_0` para 80, garantizando la preservación estructurada del bloque de atención. La cuantización es de precisión mixta: los 911 tensores del repositorio original `SC117` coinciden bit a bit, incluidos los expertos MoE, `token_embd` en `BF16` y el bloque MTP.

Sobre la base `abliterated`, `executionakata` ha integrado un LoRA en japonés denominado `Self Clean v2` (rango 16, alfa 32, entrenado durante una época) mediante su herramienta `Qwen4-35B-A3B-ja-kit v0.6.0`, aplicado con factor de escala 0,65. La validación se hizo con una sonda Paired Loop-Invariant (`lp1`) con AUROC 0,999991 y un valor `code_in_ja` en el p95 de 0,4194. Además, se ha modificado la matriz `output.weight` (`Q6_K`, ponderada) según el perfil elegido: en `Coding/` se anulan 53 510 filas, se atenúan condicionalmente 92 205 filas de prosa inglesa y se mantienen intactas 102 605 filas relativas a japonés, código, Rust y tokens especiales; en `Novel/` se anulan 53 510 filas, se cierran 134 316 filas mediante una lista blanca invertida y se conservan 60 494 filas de japonés, abreviaturas cotidianas y tokens especiales. No se documenta el volcado exacto de datos de entrenamiento del modelo base, ni procesos de RLHF o DPO del Qwen4 original.

## Capacidades
- Generación de texto en japonés e inglés, orientada a código, chat técnico, redacción creativa y novelas.
- Razonamiento por pasos con modo de pensamiento; recomendado desactivar bucles mediante la tabla N-gram `BF16`.
- Programación en japonés: consultas técnicas, generación y revisión de código; el perfil `Coding/` mantiene intactas las filas asociadas a japonés, código y Rust.
- Creación literaria y role-play en japonés con el perfil `Novel/`.
- Supresión de fuga al chino gracias al ajuste de la matriz `output.weight` (etiqueta `no-zh-leak`).
- Compatible con `llama.cpp` y LM Studio, así como con el formato propietario `.strata` del autor en repositorios separados.
- Base sin censura (`abliterated`) que elimina parcialmente los mecanismos de rechazo; conviene revisar las salidas antes de publicar.
- Soporte de tool calling y agentes: no se detalla en la model card, aunque heredado del Qwen4 base es esperable; no hay documentación explícita en la información disponible.
- Capacidades de visión o audio: no disponibles en el modelo.

## Casos de uso
- Atención técnica en japonés: el perfil `Coding/` responde a consultas de desarrollo en japonés sin deriva al chino y maneja conversaciones multirronda con contextos de decenas de miles de tokens, lo que reduce las peticiones a otros modelos para aclaraciones.
- Generación de código para repositorios en Rust y japonés: las filas de salida correspondientes a japonés, código y Rust se conservan íntegras, lo que mantiene la coherencia de los identificadores y anotaciones bilingües en la salida.
- Edición y escritura de novelas en japonés: el perfil `Novel/` incluye una lista blanca invertida de 134 316 filas que evita retornos a modos de preguntas y respuestas cuando se solicita prosa libre o role-play.
- Asistente de programación en LM Studio o `llama.cpp` en un equipo de desarrollo con 16 GB de VRAM: `IQ3_XXS` ocupa 16,09 GB de shard y permite cargar el modelo con la tabla N-gram `BF16` cargada desde memoria.
- Despliegue en portátiles con 12-14 GB de VRAM: `IQ2_S` con 14,06 GB de shard 1 y cabeza `Q6_K` promovida aproxima a 12-14 GB y ofrece KL de 0,1806 frente al original, suficiente para prototipos internos de asistente japonés.
- Investigación sobre desatornillado (`abliterated`) y ajuste de LoRA multilingüe: permite reproducir la evaluación de la sonda `lp1` con los scripts y tablas BAN del repositorio `Qwen4-35B-A3B-ja-kit`.
- Eliminación de fugas de chino en aplicaciones de chat japonés: el ajuste de la matriz `output.weight` sustituye la necesidad de prompts de sistema largos para mantener el idioma, útil en marcas que ofrecen servicio en japonés y exigen coherencia de idioma.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks de tarea (MMLU, HumanEval, GSM8K u otros) en la información disponible. El autor solo presenta métricas de cuantización y de la sonda de ajuste:

| Metrica | Valor |
|---|---|
| KL de `IQ3_S` frente al original | 0,0930 |
| KL de `IQ3_XXS` | 0,1121 |
| KL de `IQ2_S` | 0,1806 |
| AUROC de la sonda `lp1` | 0,999991 |
| `code_in_ja` (p95) | 0,4194 |
| Bucles de repetición en contextos >26K con tabla `BF16` | 0 de 3 semillas (0/3) |
| Bucles con tabla `Q8_0` | Presentes en la semilla 42 |

## Requisitos de hardware
- VRAM estimada: `IQ3_S` requiere unos 17 GB de VRAM; `IQ3_XXS`, unos 16 GB; `IQ2_S`, unos 14 GB. La tabla N-gram externa (`BF16` 40,96 GB o `Q8_0` 21,76 GB) se consulta desde RAM o SSD y no consume VRAM.
- GPU recomendada: RTX 4080 Super, RTX 4090, RTX 5080 o RTX 6000 Ada para las configuraciones `IQ3_S` e `IQ3_XXS`; RTX 4070 Ti/4080 o equivalente de 12-14 GB para `IQ2_S`.
- Cabe en GPU de consumo: sí, en tarjetas de 16 GB para `IQ3_XXS` e `IQ3_S` con margen ajustado y en 12-14 GB para `IQ2_S`.
- Opciones de despliegue: `llama.cpp`, LM Studio y el formato `.strata` propio del autor (repositorios `executionakata/Qwen4-35B-A3B-…-Strata`). No se documenta vLLM ni TGI para este formato.
- Latencia y throughput: no disponibles. El bloque MTP `blk.40` habilita decodificación especulativa, pero el autor no publica tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento publicado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este modelo (`SC117-JA-SelfCleanV2-u65`, `IQ3_S`) | 35B (3B activos) | >26K validado | KL 0,0930; sondas propias | Apache 2.0 | 7 176 descargas; 6 configuraciones GGUF |
| `executionakata/Qwen4-35B-A3B-JA-SelfCleanV2-u65-GSQ-RCO-GGUF` (versión estándar sin abliterar) | 35B (3B activos) | No disponible | No disponible | Apache 2.0 | 8 cuantizaciones `Q4_K_S` a `IQ2_S` |
| `ISTA-DASLab/Qwen4-35B-A3B-GSQ-RCO-GGUF` (base de cuantización) | 35B (3B activos) | No disponible | No disponible | Apache 2.0 | Tabla N-gram `BF16` y `Q8_0` |
| `SC117/Qwen4-35B-A3B-abliterated-GSQ-RCO-GGUF` (base sin LoRA japonés) | 35B (3B activos) | No disponible | No disponible | Apache 2.0 | 3 cuantizaciones (`IQ3_S`, `IQ3_XXS`, `IQ2_S`) |

## Limitaciones y advertencias
- Base sin censura (`abliterated`): pueden aparecer contenidos no deseados o inapropiados; hay que revisar las salidas antes de exponerlas a usuarios.
- Riesgo de bucles de repetición: se recomienda usar la tabla N-gram en `BF16` (40,96 GB) para evitar ciclos en contextos superiores a 26 000 tokens; la tabla `Q8_0` provocó bucles en la semilla 42.
- El anulado de filas (53 510) utiliza `logit = 0.0` en lugar de `-inf`, por lo que es obligatorio fijar `top_k=20` o `min_p >= 0.01`; con parámetros más laxos pueden reaparecer tokens bloqueados.
- Configuración oficial de muestreo del autor: `temperature=1.0`, `top_p=0.95`, `top_k=20`, `min_p=0.0`, `presence_penalty=0.0`, `repeat_penalty=1.0`.
- Solo se publica el primer shard (`*-00001-of-00002.gguf`); la ejecución requiere también la tabla N-gram del repositorio `ISTA-DASLab`, un paso adicional que no está integrado en el repo.
- El modelo está orientado a japonés e inglés; su uso en castellano no está validado y puede degradar la coherencia.
- La licencia Apache 2.0 es permisiva para uso comercial, pero el modelo hereda las limitaciones del Qwen4-35B-A3B del que deriva; conviene revisar las condiciones de uso del modelo base.
- No hay resultados de benchmarks públicos de tarea, por lo que la calidad en tareas específicas (código, matemáticas) debe validarse en pruebas propias.

## Enlaces
- Repositorio Hugging Face: https://huggingface.co/executionakata/Qwen4-35B-A3B-SC117-JA-SelfCleanV2-u65-GSQ-RCO-GGUF
- Base abliterated `SC117`: https://huggingface.co/SC117/Qwen4-35B-A3B-abliterated-GSQ-RCO-GGUF
- Base GSQ-RCO `ISTA-DASLab`: https://huggingface.co/ISTA-DASLab/Qwen4-35B-A3B-GSQ-RCO-GGUF
- Modelo Qwen4 base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Kit de ajuste japonés `Qwen4-35B-A3B-ja-kit`: https://github.com/executionakata/Qwen4-35B-A3B-ja-kit
- Herramienta ligera de cabecera y sondas `.npz`: https://huggingface.co/executionakata/Qwen4-35B-A3B-ja-kit
- Versión estándar sin abliterar: https://huggingface.co/executionakata/Qwen4-35B-A3B-JA-SelfCleanV2-u65-GSQ-RCO-GGUF
- Versión `UD-GGUF` sobre `SC117`: https://huggingface.co/executionakata/Qwen4-35B-A3B-SC117-JA-SelfCleanV2-u65-GGUF
- Versión `UD-GGUF` estándar de Unsloth: https://huggingface.co/executionakata/Qwen4-35B-A3B-JA-SelfCleanV2-u65-GGUF
- Formato `.strata` estándar: https://huggingface.co/executionakata/Qwen4-35B-A3B-JA-SelfCleanV2-u65-Strata
- Formato `.strata` sobre `SC117`: https://huggingface.co/executionakata/Qwen4-35B-A3B-SC117-JA-SelfCleanV2-u65-Strata
- Versión `CHiPS-Abliterated`: https://huggingface.co/executionakata/Qwen4-35B-A3B-CHiPS-JA-SelfCleanV2-u65-GGUF
- Tabla N-gram `BF16` (40,96 GB): https://huggingface.co/ISTA-DASLab/Qwen4-35B-A3B-GSQ-RCO-GGUF/resolve/main/ngram/Qwen4-35B-A3B-ngram-BF16.gguf
- Tabla N-gram `Q8_0` (21,76 GB): https://huggingface.co/ISTA-DASLab/Qwen4-35B-A3B-GSQ-RCO-GGUF/resolve/main/ngram/Qwen4-35B-A3B-ngram-Q8_0.gguf
