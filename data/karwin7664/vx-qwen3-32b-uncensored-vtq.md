# karwin7664/VX-Qwen3-32B-Uncensored-VTQ

## Resumen

VX-Qwen3-32B-Uncensored-VTQ es un conjunto de pesos GGUF cuantizados de forma nativa para el runtime VoltaXceed-Dense (`vxd`), derivado directamente del modelo base roslein/Qwen3-32B-abliterated, una version "abliterated" (sin las capas de rechazo habituales) del Qwen3-32B denso de Alibaba. Lo publica el usuario karwin7664 y su interes principal no reside en el modelo en si, sino en el formato de cuantizacion propietario VTQ (VoltaXceed) y en el ecosistema de decodificacion especulativa que lo acompania: un drafter DFlash de 5 capas (AICP-Labs/qwen3-32b-dflash-en-zh) y un modelo complementario Qwen3-0.6B, ambos incluidos en el repositorio.

El modelo conserva la arquitectura densa de Qwen3-32B (transformer decoder-only con ~32.000 millones de parametros) y se distribuye en dos variantes de cuantizacion: una T3 mixta de 12,46 GiB pensada para caber completo en una V100 de 16 GB y una T4 uniforme de 15,74 GiB (~4,13 bpw) para GPUs de 24 GB o mas. El repositorio ocupa 31,9 GB e incluye los cuatro ficheros GGUF junto con sumas de verificacion SHA256.

Su relevancia actual es doble: por un lado, demuestra que un modelo de 32B puede ejecutarse integramente en VRAM en una GPU de 16 GB con cuantizacion agresiva; por otro, los datos publicados por el autor muestran aceleraciones de decodificacion especulativa de hasta 5,4x sobre la generacion autorregresiva pura (de 33,88 a 184,41 tok/s en codigo). La licencia declarada es Apache 2.0, heredada del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (decoder-only), base Qwen3-32B; runtime VoltaXceed-Dense (`vxd`) |
| Parametros totales | 32B (segun nombre del modelo y modelo base; recuento no verificado en la ficha) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 32.768 tokens (valor usado en el ejemplo de arranque de la model card) |
| Tipos de cuantizacion | VTQ_T3 (FFN T3 + Attention T3P5 + Head T4, 12,46 GiB) y VTQ_T4 uniforme (~4,13 bpw, SQNR 22,3 dB, 15,74 GiB) |
| Idiomas soportados | No disponible (la model card menciona generacion coherente en ingles y coreano; no se declara lista oficial de idiomas) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF cuantizado (VTQ) |

Ficheros incluidos en el repositorio:

| Fichero | Formato / precision | Tamano | GPU recomendada |
|---|---|---|---|
| `qwen3_32b_uncensored_vtq_t3.gguf` | VTQ_T3 FFN + VTQ_T3P5 Attn + VTQ_T4 Head | 12,46 GiB | 1x V100 16 GB en VRAM completa + DFlash / Companion |
| `qwen3_32b_uncensored_vtq_t4.gguf` | VTQ_T4 uniforme (~4,13 bpw, SQNR 22,3 dB) | 15,74 GiB | 1x V100 32 GB / RTX 3090 24 GB en VRAM completa + DFlash |
| `qwen3_32b_dflash_vtq_t4.gguf` | DFlash 5L B=16, VTQ_T4 | 1,23 GiB | Drafter especulativo incluido |
| `qwen3_0.6b_vtq_t4.gguf` | Qwen3-0.6B Companion AR, VTQ_T4 | 299 MiB | Drafter complementario ultraligero |

## Arquitectura y entrenamiento

El modelo subyacente es Qwen3-32B en su variante densa, un transformer decoder-only con atencion completa. Sobre esa base, roslein/Qwen3-32B-abliterated aplica la tecnica de "abliteration", que elimina o atenua las direcciones de activacion asociadas al rechazo de contenido, de modo que el modelo deja de negarse a responder sobre temas sensibles. La model card no documenta el dataset, el numero de tokens de entrenamiento ni si hubo fases de RLHF o DPO; esos datos corresponden al Qwen3-32B original y no se reproducen aqui.

La innovacion tecnica del repositorio es el ecosistema VoltaXceed-Dense: un formato de cuantizacion propietario VTQ con niveles por bloque (T3, T3P5, T4), verificado con una metrica de SQNR de 22,3 dB para T4, y un esquema de decodificacion especulativa con drafter DFlash de 5 capas y bloque 16. El autor afirma que la verificacion especulativa es "lossless" (sin perdida de calidad respecto a la generacion autorregresiva) y que todos los artefactos se validaron en GPU fisica con generacion coherente en ingles y coreano. El repositorio incluye el fichero `SHA256SUMS.txt` para verificar la integridad de los pesos.

## Capacidades

- Generacion de texto en ingles y coreano verificado en hardware real; cobertura de otros idiomas no documentada.
- Generacion de codigo, con rendimiento medido en pruebas de `binary_search` y estructuras tipo hash-map.
- Salida estructurada: la model card reporta pruebas con JSON libre y prompts estructurados, lo que indica capacidad para formatos estrictos.
- Decodificacion especulativa integrada mediante drafter DFlash (5 capas, bloque 16) y companion Qwen3-0.6B, ambos empaquetados.
- Modo "uncensored": el abliteration elimina las capas de rechazo, lo que permite respuestas sobre contenido que el Qwen3 original rechazaria.
- Compatible con endpoints HTTP mediante `vxd serve` (flag `endpoints_compatible` en los tags).
- No se documentan capacidades de tool calling, function calling, agentes, vision ni audio en la informacion disponible.

## Casos de uso

- Inferencia de un modelo de 32B en una unica V100 de 16 GB: la variante VTQ_T3 (12,46 GiB) entra completa en VRAM, lo que permite servir un modelo de esta escala en infraestructura antigua sin offloading a CPU ni penalizacion de latencia por transferencia.
- Servicio de codigo con baja latencia: con el drafter DFlash, el autor mide 184,41 tok/s en tareas de codigo (binary_search) sobre V100 16 GB, frente a 33,88 tok/s en generacion autorregresiva pura; util en asistentes de autocompletado o generacion de funciones en IDE.
- Generacion de JSON estructurado en pipelines: los 106,74 tok/s medidos en "Free JSON" con DFlash lo hacen adecuado para extraccion de campos, clasificacion con salida JSON o generacion de configuraciones en procesos batch.
- Procesamiento de texto en coreano: los benchmarks `sparkDash-KO` (147,08 tok/s en codigo, 160,98 tok/s en estructurado) confirman soporte practico de coreano, util para atencion al cliente o analisis documental en ese idioma.
- Despliegue en RTX 3090 de 24 GB: la variante VTQ_T4 (15,74 GiB) deja margen para el drafter (1,23 GiB) y el companion (299 MiB) dentro de los 24 GB, con contexto de 32.768 tokens.
- Investigacion sobre cuantizacion extrema: el repositorio sirve como referencia reproducible para evaluar el impacto de VTQ_T3/T4 (SQNR 22,3 dB) en calidad de generacion y para comparar decodificacion especulativa con drafter de 5 capas frente a generacion autorregresiva.
- Evaluacion de modelos sin filtros de contenido: el abliteration sobre Qwen3-32B permite estudiar comportamientos de modelos sin capas de rechazo en entornos controlados de investigacion sobre seguridad y alineamiento.

## Benchmarks y rendimiento

Datos publicados por el autor en la model card (GPU V100 16 GB, suite `sparkDash` EN y `sparkDash-KO`, best-of-3):

| Configuracion | Suite | Temp | Throughput (tok/s) | E[tau] / Notas |
|---|---|---:|---:|---|
| VTQ_T3 (AR puro) | sparkDash EN Code | 0,0 | 33,88 | 1,00 (baseline) |
| VTQ_T3 + DFlash | sparkDash EN Structured (1 a 200) | 0,0 | 172,92 | E[tau]=8,79, lossless |
| VTQ_T3 + DFlash | sparkDash EN Code (binary_search) | 0,0 | 184,41 | E[tau]=9,44, lossless |
| VTQ_T3 + DFlash | sparkDash EN Prose (hash-map) | 0,0 | 65,89 | E[tau]=3,36, lossless |
| VTQ_T3 + DFlash | sparkDash EN Free JSON | 0,0 | 106,74 | E[tau]=5,43, lossless |
| VTQ_T3 + DFlash | sparkDash-KO Structured | 0,0 | 160,98 | E[tau]=8,23, lossless |
| VTQ_T3 + DFlash | sparkDash-KO Code | 0,0 | 147,08 | E[tau]=7,73, lossless |
| VTQ_T3 + DFlash | sparkDash-KO Prose | 0,0 | 44,82 | E[tau]=2,32, lossless |
| VTQ_T3 + DFlash | sparkDash-KO Free JSON | 0,0 | 117,37 | E[tau]=6,07, lossless |
| VTQ_T3 + DFlash | sparkDash EN Code | 0,7 | 118,44 | E[tau]=8,45, lossless |
| VTQ_T3 + Qwen3-0.6B Companion | sparkDash EN Code | 0,0 | 84,31 | E[tau]=5,10, lossless |

No se han publicado resultados de benchmarks academicos estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM para inferencia: 12,46 GiB con VTQ_T3 y 15,74 GiB con VTQ_T4, mas 1,23 GiB del drafter DFlash y 299 MiB del companion Qwen3-0.6B si se usan.
- GPU recomendadas por el autor: 1x V100 16 GB para VTQ_T3 con DFlash; 1x V100 32 GB o RTX 3090 24 GB para VTQ_T4 con DFlash.
- Cabe en GPU consumer: si, en RTX 3090 24 GB con la variante T4; la variante T3 cabe en GPUs de 16 GB como V100 16 GB (no se mencionan RTX 4080/4090 en la informacion disponible, aunque por VRAM serian compatibles con T4).
- Despliegue: runtime VoltaXceed-Dense (`vxd`), con el comando `vxd serve --model qwen3_32b_uncensored_vtq_t3.gguf --drafter qwen3_32b_dflash_vtq_t4.gguf --ctx 32768 --port 8080`. No se documenta soporte en vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 33,88 tok/s en AR puro y hasta 184,41 tok/s con DFlash en codigo EN sobre V100 16 GB; en prosa EN baja a 65,89 tok/s y en prosa KO a 44,82 tok/s.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| VX-Qwen3-32B-Uncensored-VTQ | 32B denso | 32.768 | 33,88 tok/s AR; 184,41 tok/s con DFlash (V100 16 GB) | Apache 2.0 | GGUF VTQ, runtime `vxd` |
| roslein/Qwen3-32B-abliterated | 32B denso | No disponible en la informacion | No disponible | No disponible | Modelo base en HF |
| Qwen/Qwen3-0.6B | 0,6B denso | No disponible en la informacion | No disponible | Apache 2.0 | Incluido como companion drafter |
| AICP-Labs/qwen3-32b-dflash-en-zh | Drafter 5L B=16 | No aplica | E[tau] hasta 9,44 en codigo EN | No disponible | Incluido como drafter |

La comparativa se limita a los modelos citados en la model card; no hay datos de benchmarks ni de contexto para los modelos base y drafter, por lo que la comparacion cuantitativa solo es posible en throughput del conjunto VTQ frente a AR puro.

## Limitaciones y advertencias

- El "abliteration" elimina las capas de rechazo del Qwen3 original: el modelo puede generar contenido sensible, ofensivo o inseguro sin filtros, lo que exige moderacion externa en cualquier despliegue de produccion.
- Riesgo de alucinacion inherente a un modelo de 32B sin datos de evaluacion publicados (no hay MMLU, HumanEval ni GSM8K en la informacion disponible).
- La cuantizacion VTQ_T3 es agresiva (12,46 GiB para 32B); el autor solo reporta SQNR para T4 (22,3 dB), no para T3, por lo que la perdida de calidad de T3 no esta cuantificada.
- Los benchmarks publicados son del autor, sobre su propia suite `sparkDash` y en una unica GPU (V100 16 GB); no hay evaluacion independiente.
- El runtime `vxd` es propietario del ecosistema VoltaXceed-Dense; no se documenta compatibilidad con llama.cpp, vLLM u Ollama, lo que limita la portabilidad.
- Cobertura de idiomas no declarada oficialmente; solo se verifica ingles y coreano, y no hay datos sobre espanol.
- El repositorio no tiene likes y el pipeline no esta disponible; el recuento de parametros no esta verificado en la ficha.
- Licencia Apache 2.0 heredada del base, pero el modelo base abliterated puede arrastrar obligaciones o restricciones no documentadas en la informacion disponible.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/karwin7664/VX-Qwen3-32B-Uncensored-VTQ
- Modelo base: https://huggingface.co/roslein/Qwen3-32B-abliterated
- Runtime VoltaXceed-Dense: https://github.com/wjsghk7664/VoltaXceed-Dense
- Drafter DFlash: https://huggingface.co/AICP-Labs/qwen3-32b-dflash-en-zh
- Companion Qwen3-0.6B: https://huggingface.co/Qwen/Qwen3-0.6B
