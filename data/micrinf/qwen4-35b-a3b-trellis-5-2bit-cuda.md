# Micrinf/Qwen4-35B-A3B-Trellis-5.2bit-Cuda

## Resumen

Micrinf/Qwen4-35B-A3B-Trellis-5.2bit-Cuda es una cuantizacion de 5,2 bits del modelo base Qwen/Qwen4-35B-A3B, una arquitectura MoE (mixture of experts) de 35.000 millones de parametros totales con unos 3.000 millones activos por token, segun la nomenclatura del propio identificador. La publica el usuario Micrinf, autor tambien del runtime homonimo Micrinf, un motor ligero para ejecutar LLM en local sobre Linux con CUDA.

El formato empleado es Trellis, un esquema de cuantizacion propio basado en trellis con codigo `mul1`, escalado alfa por tasa de bits y pasos de 7 y 8 bits. El repositorio ocupa 98,7 GB y el propio autor indica 49,7 GB en disco para el conjunto de pesos descargado. La ficha destaca por su orientacion a despliegue en NVIDIA Jetson AGX Thor en modo Resident (modelo completo en memoria) y en GPU RTX 30xx o superiores en modo Offload (almacen de expertos en RAM del sistema y expertos mas usados en VRAM).

Es relevante ahora porque el modelo base es una generacion reciente de Qwen con arquitectura MoE y porque esta cuantizacion compite directamente con las alternativas GGUF de Unsloth e ISTA-DASLab en la misma categoria de tamano, con metricas de calidad de cuantizacion publicadas (KLD-11) frente a BF16 servido con vLLM. La licencia es Apache 2.0, lo que permite uso comercial sin restricciones adicionales conocidas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mixture of experts), derivada de Qwen/Qwen4-35B-A3B |
| Parametros totales | 35.000 millones (35B), segun el identificador del modelo base |
| Parametros activos | 3.000 millones (3B), segun el identificador del modelo base |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Trellis 5,2 bits: expertos en trellis con codebook `mul1`, escalado alfa por tasa y pasos de 7 y 8 bits; densas, lm_head y MTP en trellis 8 bits; tabla n-gram en trellis 8 bits; proyecciones hyper-connection convertidas a INT8 (grupo 128) en carga |
| Idiomas soportados | coreano (ko) e ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors con estructura Trellis propietaria (dense-remote.safetensors, expertos, MTP y tabla n-gram); no es GGUF ni safetensors estandar |
| Modelo base | Qwen/Qwen4-35B-A3B |
| Runtime requerido | Micrinf v0.3.3 o superior (Linux CUDA) |
| Tamano del repositorio | 98,7 GB |
| Tamano en disco indicado por el autor | 49,7 GB |
| Desglose de pesos | Expertos: 22,17 GB; densas + lm_head + MTP: 3,63 GB; tabla n-gram: 21,1 GB (+2,2 GB de tier residente); MTP: 0,46 GB; pesos base: 25,8 GB |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer con mezcla de expertos: 35.000 millones de parametros totales y 3.000 millones activos por token. La cuantizacion de Micrinf no modifica la topologia, sino que sustituye los pesos por representaciones Trellis. Los expertos se almacenan en un formato con codebook `mul1`, escalado alfa por tasa de bits, trellis tail-biting y pasos de 7 y 8 bits, con un total de 22,17 GB. Los pesos no expertos (densas, lm_head y MTP) se guardan en trellis de 8 bits (3,63 GB) y se ejecutan directamente desde sus codigos mediante kernels dense directos, sin copia FP16 intermedia; las proyecciones hyper-connection se convierten a INT8 con grupo 128 en el momento de la carga.

La estructura de bits, escalas, signos, hashing y orden de filas coincide con las ediciones Mac C de Micrinf; solo cambia el codebook. El repositorio incorpora dos cabezas lm_head en un mismo fichero (`korean` y `global`) y una tabla n-gram de 21,1 GB en trellis de 8 bits con registros de 132 bytes y un tier residente adicional de 2,2 GB, orientada a decodificacion especulativa. El autor no publica datos sobre tokens de entrenamiento, composicion del dataset, RLHF, DPO ni otras fases de alineamiento del modelo base en la informacion disponible.

## Capacidades

- Generacion de texto en coreano e ingles, segun los idiomas declarados en la model card.
- Razonamiento y generacion de codigo heredados del modelo base Qwen4-35B-A3B, aunque la model card no detalla capacidades especificas del base.
- Decodificacion especulativa mediante MTP (multi-token prediction) y tabla n-gram incluida en el repositorio, con un modulo MTP de 0,46 GB.
- Ejecucion en modo Resident (modelo completo en memoria) y en modo Offload (expertos en RAM del sistema y expertos mas usados en VRAM).
- API local compatible con OpenAI y Anthropic a traves del runtime Micrinf, lo que permite conectar herramientas de programacion.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades de vision, audio o modo thinking: no disponibles en la informacion proporcionada.

## Casos de uso

- Asistente de programacion en local: el runtime Micrinf expone una API compatible con OpenAI y Anthropic, de modo que editores y agentes de codigo pueden conectarse sin salir del equipo. La arquitectura MoE con 3B activos reduce el coste por token frente a un modelo denso de 35B.
- Despliegue en NVIDIA Jetson AGX Thor: el modo Resident mantiene el modelo completo en memoria y permite inferencia en dispositivos embebidos con GPU, util para prototipos de robotica o estaciones de trabajo sin conexion.
- Inferencia en estaciones con RTX 30xx o superior y 48 GB de RAM: el modo Offload carga en VRAM solo los expertos mas usados y deja el resto en RAM del sistema, lo que permite ejecutar un MoE de 35B en GPU de 16-24 GB.
- Evaluacion de cuantizaciones: el repositorio publica KLD-11 y top-1 agreement frente a BF16 en vLLM, por lo que sirve como referencia para comparar esquemas de cuantizacion en el mismo modelo base.
- Generacion de texto en coreano e ingles: los dos cabezales lm_head (`korean` y `global`) permiten ajustar la salida a cada idioma en aplicaciones de traduccion o redaccion bilingue.
- Servicio de inferencia con decodificacion especulativa: el modulo MTP y la tabla n-gram incluidos en el repositorio estan pensados para acelerar la generacion de tokens en el runtime Micrinf, util en entornos interactivos con latencia sensible.
- Experimentacion con formatos de pesos no estandar: util para investigadores que quieran medir el impacto de la cuantizacion Trellis frente a GGUF en un MoE de 35B con 3B activos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. El autor si publica metricas de calidad de cuantizacion (KLD-11 y top-1 agreement frente a BF16 en vLLM, sobre 382 documentos de 11 dominios y vocabulario completo):

| Modelo | Pesos base | KLD-11 `global` (menor es mejor) | Top-1 agreement (mayor es mejor) |
|---|---:|---:|---:|
| Unsloth UD-IQ1_S | 9,8 GB | 0,4079 | 77,8 % |
| Unsloth UD-IQ1_M | 10,8 GB | 0,3543 | 79,8 % |
| Unsloth UD-IQ2_XXS | 11,9 GB | 0,2834 | 81,8 % |
| Micrinf 2.5bit-Cuda | 12,6 GB | 0,1943 | 85,1 % |
| Micrinf 2.5bit-Mac | 12,6 GB | 0,1991 | 85,1 % |
| ISTA GSQ-RCO IQ2_S | 12,90 GB | 0,2837 | 81,5 % |
| Unsloth UD-IQ2_XS | 13,0 GB | 0,2410 | 83,4 % |
| ISTA GSQ-RCO IQ3_XXS | 15,05 GB | 0,1883 | 85,6 % |
| Unsloth UD-Q2_K_XL | 16,2 GB | 0,1474 | 87,0 % |
| Micrinf 3.8bit-Cuda | 20,2 GB | 0,0875 | 91,0 % |
| Micrinf 3.8bit-Mac | 20,2 GB | 0,0915 | 90,8 % |
| Unsloth UD-IQ4_XS | no disponible | no disponible | no disponible |

La tabla de la model card se corta en la ultima fila; los datos de esta edicion 5.2bit-Cuda no aparecen en el extracto disponible. El autor la describe como la edicion CUDA con el KLD mas bajo de sus tres lanzamientos CUDA.

## Requisitos de hardware

- VRAM: el autor indica 32 GB o mas de VRAM para el modo Resident (modelo completo en memoria). Para el modo Offload recomienda al menos 48 GB de RAM del sistema, con los expertos mas usados en VRAM.
- GPU recomendadas: NVIDIA Jetson AGX Thor (modo Resident) y RTX 30xx o superiores (modo Offload). No se detallan modelos concretos como A100, H100 o RTX 4090 en la informacion disponible.
- GPU de consumo: el modo Offload esta disenado para GPU con menos de 32 GB de VRAM, siempre que el sistema tenga 48 GB de RAM. No se confirma compatibilidad con GPU de menos de 30xx.
- Despliegue: exclusivamente mediante el runtime Micrinf v0.3.3 o superior en Linux con CUDA. No se menciona soporte para vLLM, llama.cpp, Ollama ni TGI; el formato Trellis no es GGUF ni safetensors estandar.
- API: Micrinf expone una API local compatible con OpenAI y Anthropic (`micrinf serve --model ...`).
- Latencia y throughput: no disponibles en la informacion proporcionada. La decodificacion especulativa via MTP y tabla n-gram esta incluida en el repositorio, pero no se publican cifras.
- Almacenamiento: 49,7 GB en disco segun el autor; el repositorio en Hugging Face ocupa 98,7 GB.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato / runtime | Calidad KLD-11 | Disponibilidad |
|---|---|---|---|---|---|---|
| Micrinf 5.2bit-Cuda (esta ficha) | 35B totales / 3B activos | no disponible | Apache 2.0 | Trellis / Micrinf CUDA | no disponible en el extracto | Hugging Face, 92 descargas |
| Micrinf 3.8bit-Cuda | 35B / 3B | no disponible | Apache 2.0 | Trellis / Micrinf CUDA | 0,0875 (top-1 91,0 %) | Hugging Face |
| Micrinf 2.5bit-Cuda | 35B / 3B | no disponible | Apache 2.0 | Trellis / Micrinf CUDA | 0,1943 (top-1 85,1 %) | Hugging Face |
| Unsloth UD-Q2_K_XL | 35B / 3B | no disponible | Apache 2.0 (modelo base) | GGUF / llama.cpp y derivados | 0,1474 (top-1 87,0 %) | Hugging Face |
| Unsloth UD-IQ4_XS | 35B / 3B | no disponible | Apache 2.0 (modelo base) | GGUF / llama.cpp y derivados | no disponible | Hugging Face |
| ISTA GSQ-RCO IQ3_XXS | 35B / 3B | no disponible | Apache 2.0 (modelo base) | GGUF / llama.cpp y derivados | 0,1883 (top-1 85,6 %) | Hugging Face |

La comparativa se limita a cuantizaciones del mismo modelo base Qwen4-35B-A3B. La ventaja de Micrinf es el control del runtime y la decodificacion especulativa integrada; la de Unsloth e ISTA es la compatibilidad con el ecosistema GGUF (llama.cpp, Ollama y similares).

## Limitaciones y advertencias

- Dependencia total del runtime Micrinf v0.3.3 o superior: las versiones anteriores no pueden abrir este formato (`mul1`, `max_rate_code -1`, kernels dense directos).
- El formato no es estandar (no es GGUF ni safetensors convencional), por lo que no es portable a vLLM, llama.cpp, Ollama ni TGI.
- Solo se declaran coreano e ingles; el rendimiento en castellano no esta documentado.
- La model card no publica datos de sesgos, alucinacion, contexto maximo ni evaluaciones de tareas.
- El repositorio ocupa 98,7 GB y el autor indica 49,7 GB en disco para los pesos; el requisito de almacenamiento es alto.
- El modo Offload exige al menos 48 GB de RAM del sistema; en equipos con menos RAM el modelo no puede ejecutarse.
- La licencia Apache 2.0 del modelo base permite uso comercial, pero el runtime Micrinf tiene su propia licencia en GitHub que debe revisarse antes de produccion.
- La edicion se actualizo in place: la revision anterior (INT8 dense, FP8 n-gram) queda bajo el tag `legacy-pre-mul1c` para Micrinf v0.2.6 a v0.3.2.
- La model card esta en ingles y coreano; no hay documentacion en castellano.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Micrinf/Qwen4-35B-A3B-Trellis-5.2bit-Cuda
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Runtime Micrinf: https://github.com/Micrinf/micrinf
- Documentacion CUDA de Micrinf: https://github.com/Micrinf/micrinf/blob/main/docs/cuda.md
- Edicion 3.8bit-Cuda: https://huggingface.co/Micrinf/Qwen4-35B-A3B-Trellis-3.8bit-Cuda
- Edicion 2.5bit-Cuda: https://huggingface.co/Micrinf/Qwen4-35B-A3B-Trellis-2.5bit-Cuda
- Edicion 2.5bit-Mac: https://huggingface.co/Micrinf/Qwen4-35B-A3B-Trellis-2.5bit-Mac
- Edicion 3.8bit-Mac: https://huggingface.co/Micrinf/Qwen4-35B-A3B-Trellis-3.8bit-Mac
- Cuantizaciones GGUF de Unsloth: https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF
- Cuantizaciones GSQ-RCO de ISTA-DASLab: https://huggingface.co/ISTA-DASLab/Qwen4-35B-A3B-GSQ-RCO-GGUF
