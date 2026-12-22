# karwin7664/VX-Qwen3-32B-VTQ

## Resumen

VX-Qwen3-32B-VTQ es un repositorio de pesos cuantizados en formato GGUF del modelo Qwen3-32B (arquitectura densa de 32.000 millones de parametros, desarrollado por Alibaba Qwen), publicado por el usuario karwin7664 bajo la libreria propietaria VoltaXceed-Dense (`vxd`). A diferencia de una cuantizacion generica, los pesos se han convertido directamente desde el modelo original de Qwen y se distribuyen junto a un drafter de decodificacion especulativa (DFlash, 5 capas, block-16) y un modelo companion Qwen3-0.6B, ambos empaquetados en el mismo repositorio.

La propuesta es relevante para desarrolladores que quieren ejecutar un modelo de 32B en GPU de gama consumer o profesional antigua (por ejemplo, una V100 de 16 GB o 32 GB) manteniendo una calidad de cuantizacion superior a la de esquemas como Q4_K_M. El autor reporta benchmarks en hardware real con ganancias de throughput de entre 2x y 6,8x frente a la generacion autoregresiva pura gracias a la decodificacion especulativa sin perdida.

La licencia es Apache 2.0, heredada del modelo base Qwen3-32B, y el repositorio ocupa 31,9 GB en total, incluyendo los cuatro artefactos GGUF.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Qwen3-32B base), con drafter DFlash de 5 capas para decodificacion especulativa |
| Parametros totales | 32.000 millones (modelo base Qwen3-32B); parametros del drafter y companion no disponibles |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 32.768 tokens (valor usado en el comando de ejemplo `vxd serve --ctx 32768`) |
| Tipos de cuantizacion | VTQ_T3 (FFN) + VTQ_T3P5 (Attention) + VTQ_T4 (Head); VTQ_T4 uniforme (~4,13 bpw, SQNR 22,3 dB); VTQ_T4 para drafter y companion |
| Idiomas soportados | Ingles y coreano verificados en benchmarks; el resto de idiomas del modelo base no estan documentados en la informacion disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (cuantizado, nativo para `vxd` y compatible con endpoints) |

## Arquitectura y entrenamiento

El modelo es una cuantizacion del Qwen3-32B denso original de Qwen (Alibaba). No se ha reentrenado: el repositorio contiene pesos convertidos directamente desde `Qwen/Qwen3-32B` a un esquema de cuantizacion propio denominado VTQ (VoltaXceed Tensor Quantization), con precisiones mixtas segun la parte de la red. En la variante T3 se aplica VTQ_T3 a las capas FFN, VTQ_T3P5 a la atencion y VTQ_T4 a la cabeza de salida; en la variante T4 se aplica cuantizacion uniforme de aproximadamente 4,13 bits por peso con una relacion senal-ruido de cuantizacion (SQNR) de 22,3 dB.

La innovacion principal es el sistema de decodificacion especulativa integrado. Se incluye un drafter DFlash de 5 capas con block size 16 (`qwen3_32b_dflash_vtq_t4.gguf`, 1,23 GiB) y un modelo companion Qwen3-0.6B cuantizado (`qwen3_0.6b_vtq_t4.gguf`, 299 MiB). El autor afirma que la verificacion especulativa es sin perdida (lossless), es decir, que la distribucion de salida coincide con la de la generacion autoregresiva pura. No se dispone de informacion sobre datos de entrenamiento adicionales, RLHF, DPO ni composicion del dataset del modelo base en la informacion proporcionada.

## Capacidades

- Generacion de texto autoregresiva con el modelo Qwen3-32B denso subyacente.
- Decodificacion especulativa con DFlash (block-16) y con el companion Qwen3-0.6B, con verificacion sin perdida.
- Generacion de codigo: los benchmarks del autor cubren tareas de codigo (por ejemplo, `binary_search`) con throughput de 131,98 tok/s en V100 32 GB.
- Generacion de JSON estructurado y texto en prosa.
- Capacidades multilingues: verificadas en ingles y coreano; el resto de idiomas del modelo base no estan documentados en el repositorio.
- Compatible con endpoints (tag `endpoints_compatible`) y con CUDA.
- No se documentan en la informacion disponible capacidades de vision, audio, tool calling o modo de razonamiento extendido, aunque el modelo base Qwen3-32B las soporta en su version original.

## Casos de uso

- Inferencia de un modelo de 32B en GPU de 16 GB: la variante `qwen3_32b_vtq_t3.gguf` (12,46 GiB) cabe completa en una V100 16 GB junto con el drafter DFlash y el companion, permitiendo servir un modelo de 32B en hardware que de otro modo no lo soportaria.
- Generacion de codigo de baja latencia en produccion: con `qwen3_32b_vtq_t4.gguf` y DFlash se alcanzan 131,98 tok/s en tareas de codigo sobre V100 32 GB, adecuado para autocompletado o generacion de funciones en pipelines de CI/CD.
- Rellenado de JSON estructurado: el benchmark de JSON libre reporta 122,70 tok/s con E[tau]=6,54, util para extraccion de datos, validacion de formularios o generacion de respuestas de API.
- Servicio de chat en coreano e ingles: los benchmarks en coreano (structured 208,51 tok/s, code 146,70 tok/s, prose 45,71 tok/s) muestran que el modelo mantiene calidad y velocidad en ambos idiomas, adecuado para atencion al cliente bilingue.
- Despliegue en servidor local con `vxd serve`: el comando de ejemplo levanta un endpoint HTTP en el puerto 8080 con contexto de 32.768 tokens, apto para entornos on-premise con requisitos de privacidad.
- Investigacion sobre cuantizacion y decodificacion especulativa: el repositorio incluye checksums SHA256 y benchmarks reproducibles, util para estudiar el impacto de VTQ y DFlash en calidad y throughput.
- Evaluacion comparativa de esquemas de cuantizacion: las variantes T3 y T4 permiten comparar precision (SQNR 22,3 dB en T4) frente a huella de memoria (12,46 GiB frente a 15,74 GiB).

## Benchmarks y rendimiento

Los siguientes datos son los reportados por el autor en hardware real (V100 32 GB y V100 16 GB), con `sparkDash` EN y `sparkDash-KO`, best-of-3, temperatura 0,0 salvo donde se indica:

| Configuracion | Suite | Temp | Throughput (tok/s) | E[tau] / Notas |
|---|---|---:|---:|---|
| V100 32GB · VTQ_T4 (AR pura) | sparkDash EN Code | 0,0 | 32,48 | 1,00 (baseline) |
| V100 32GB · VTQ_T4 + DFlash | sparkDash EN Structured (1→200) | 0,0 | 221,80 | E[tau]=11,59, lossless |
| V100 32GB · VTQ_T4 + DFlash | sparkDash EN Code (binary_search) | 0,0 | 131,98 | E[tau]=7,08, lossless |
| V100 32GB · VTQ_T4 + DFlash | sparkDash EN Prose (hash-map) | 0,0 | 65,54 | E[tau]=3,49, lossless |
| V100 32GB · VTQ_T4 + DFlash | sparkDash EN Free JSON | 0,0 | 122,70 | E[tau]=6,54, lossless |
| V100 32GB · VTQ_T4 + DFlash | sparkDash-KO Structured | 0,0 | 208,51 | E[tau]=11,09, lossless |
| V100 32GB · VTQ_T4 + DFlash | sparkDash-KO Code | 0,0 | 146,70 | E[tau]=7,97, lossless |
| V100 32GB · VTQ_T4 + DFlash | sparkDash-KO Prose | 0,0 | 45,71 | E[tau]=2,45, lossless |
| V100 32GB · VTQ_T4 + DFlash | sparkDash EN Code | 0,7 | 118,12 | E[tau]=8,23, lossless |
| V100 16GB · VTQ_T3 + DFlash | sparkDash EN Code | 0,0 | 149,78 | E[tau]=7,73, lossless |

No se han publicado en la informacion disponible resultados de benchmarks academicos estandar (MMLU, HumanEval, GSM8K, etc.) para esta cuantizacion.

## Requisitos de hardware

- VRAM estimada para inferencia: 12,46 GiB para `qwen3_32b_vtq_t3.gguf`; 15,74 GiB para `qwen3_32b_vtq_t4.gguf`; 1,23 GiB adicionales para el drafter DFlash; 299 MiB para el companion Qwen3-0.6B.
- GPU recomendadas segun el autor: 1x V100 16 GB (variante T3 con DFlash), 1x V100 32 GB (variante T4 con DFlash), 1x RTX 3090 24 GB (variante T4 en VRAM completa).
- Cabe en GPU consumer: si, en RTX 3090 24 GB con la variante T4; la variante T3 podria caber en GPUs de 16 GB como RTX 4080 o RTX 5080, aunque el autor solo verifica V100 16 GB.
- Opciones de despliegue: `vxd serve` (libreria propietaria VoltaXceed-Dense), con soporte CUDA; no se documenta compatibilidad con vLLM, llama.cpp, Ollama o TGI en la informacion disponible.
- Latencia y throughput: entre 32,48 tok/s (AR pura en V100 32 GB) y 221,80 tok/s (con DFlash en tareas estructuradas); en V100 16 GB con T3 y DFlash se alcanzan 149,78 tok/s en codigo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| VX-Qwen3-32B-VTQ (este) | 32B denso | 32.768 | VTQ_T3 / VTQ_T4 (~4,13 bpw) | Apache 2.0 | GGUF en Hugging Face, runtime `vxd` |
| Qwen/Qwen3-32B (original) | 32B denso | no disponible en la informacion | BF16/FP16 | Apache 2.0 | Hugging Face, transformers |
| Qwen/Qwen3-0.6B | 0,6B denso | no disponible en la informacion | GGUF VTQ_T4 incluido | Apache 2.0 | Hugging Face, transformers |
| AICP-Labs/qwen3-32b-dflash-en-zh | drafter 5L | no disponible en la informacion | VTQ_T4 | no disponible | Hugging Face |

La comparativa se limita a los artefactos referenciados en el propio repositorio; no se dispone de datos de otros modelos cuantizados de 32B en la informacion proporcionada.

## Limitaciones y advertencias

- El repositorio depende de la libreria propietaria `voltaxceed-dense` (`vxd`); no se documenta compatibilidad con llama.cpp, Ollama, vLLM ni TGI, lo que limita su portabilidad.
- Los benchmarks reportados son del autor y se ejecutan con suites propias (`sparkDash`, `sparkDash-KO`); no hay evaluaciones independientes ni resultados en benchmarks academicos estandar.
- La verificacion de calidad se ha realizado solo en ingles y coreano; el comportamiento en castellano u otros idiomas del modelo base no esta verificado.
- La cuantizacion a ~4,13 bpw (SQNR 22,3 dB) implica una perdida de precision frente al modelo original en BF16/FP16; el autor no publica evaluaciones de degradacion en tareas de razonamiento o matematicas.
- La decodificacion especulativa sin perdida se afirma para las suites probadas; no se garantiza en todos los dominios.
- El modelo base Qwen3-32B puede presentar sesgos y alucinaciones propios de los LLM; no se documentan mitigaciones especificas en este repositorio.
- La licencia Apache 2.0 permite uso comercial, pero el runtime `vxd` tiene su propia licencia no especificada en la informacion disponible; conviene revisarla antes de produccion.
- El repositorio se creo el 21 de diciembre de 2026 y tiene 0 likes y 1.354 descargas; no hay evidencia de mantenimiento continuado.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/karwin7664/VX-Qwen3-32B-VTQ
- Modelo base Qwen3-32B: https://huggingface.co/Qwen/Qwen3-32B
- Companion Qwen3-0.6B: https://huggingface.co/Qwen/Qwen3-0.6B
- Drafter DFlash: https://huggingface.co/AICP-Labs/qwen3-32b-dflash-en-zh
- Repositorio VoltaXceed-Dense: https://github.com/wjsghk7664/VoltaXceed-Dense
