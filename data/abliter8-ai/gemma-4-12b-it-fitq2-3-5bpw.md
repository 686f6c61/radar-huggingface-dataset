# abliter8-ai/Gemma-4-12B-it-FITQ2-3.5bpw

## Resumen

Gemma-4-12B-it-FITQ2-3.5bpw es un checkpoint cuantizado a 3,5 bits por peso (bpw) del modelo multimodal google/gemma-4-12B-it, publicado por abliter8-ai el 24 de diciembre de 2026. El modelo base es un transformer de 11.960 millones de parametros desarrollado por Google que acepta texto, imagenes y audio como entrada y dispone de una ventana de contexto de 262.144 tokens. Esta version aplica la cuantizacion FITQ 2.0 (Fewest-Instruction Trellis Quantisation) a 328 matrices de texto, generando un payload de pesos safetensors de 6,61 GB (6,16 GiB) distribuido en 5 ficheros grandes.

La relevancia de esta ficha radica en el compromiso entre velocidad y fidelidad: a 3,5 bpw el modelo alcanza velocidades de decodificacion de 91,2 tok/s en una RTX 5070 Ti y 140,2 tok/s en modo batch, pero con una divergencia KL media de 0,3646 frente a la referencia BF16, cinco veces superior a la del checkpoint de 4,5 bpw (0,0703). El autor advierte explicitamente de que por debajo de 4,5 bpw el rendimiento en matematicas y codigo se degrada.

La libreria de inferencia es exllamav3 y los pesos estan pensados como checkpoint padre para generar packs especificos de motor (ExLlamaV3 CUDA, TensorFold Metal, HIP).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (familia gemma4_unified), cuantizada con FITQ 2.0 (trellis coding) |
| Parametros totales | 11.960 millones (modelo base); 3.302.972.464 parametros almacenados en metadatos del Hub |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | 262.144 tokens (modelo base) |
| Tipos de cuantizacion | FITQ 2.0 a 3,5 bpw; mezcla de codigos fitq_fq2 (121 matrices), fitq_q3k5 (72), fitq_q4k6 (69); 4,42 bpw efectivos en shard |
| Idiomas soportados | No disponible |
| Licencia | apache-2.0 (con enlace a licencia Gemma 4 de Google) |
| Formato de pesos | safetensors (ExLlamaV3 / TensorFold), 6,61 GB en 5 ficheros grandes (25 ficheros totales) |

## Arquitectura y entrenamiento

El modelo base, google/gemma-4-12B-it, es un transformer multimodal de 11.960 millones de parametros capaz de procesar texto, imagenes y audio. Esta version concreta no es un modelo entrenado desde cero, sino un checkpoint cuantizado: la informacion disponible no detalla datos de entrenamiento (tokens, composicion del dataset, RLHF/DPO) del modelo original, y las cifras de la model card proceden de una revision anterior del repositorio.

La innovacion tecnica principal es FITQ 2.0 (Fewest-Instruction Trellis Quantisation), un formato abierto de pesos y cuantizador creado por Morrowmake (especificacion del formato con licencia CC BY 4.0, cuantizador Apache-2.0). Se basa en codificacion trellis: en lugar de redondear cada peso de forma independiente, agrupa pesos en simbolos cuyo valor depende de los vecinos, preservando mas precision por bit, especialmente por debajo de 4 bpw. La decodificacion recupera 4, 8 o 16 pesos en un solo paso con aritmetica entera de 32 bits y sin tablas de busqueda, lo que reduce el coste de descompresion en GPU. El checkpoint cumple la especificacion canonica de 328 matrices de texto y se distribuye con un trace hash de measurements.json y ficheros SHA256SUMS.

## Capacidades

- Generacion de texto conversacional en modalidad instruida (it).
- Entrada multimodal: texto, imagenes y audio (pipeline image-text-to-text).
- Razonamiento, matematicas y generacion de codigo, con rendimiento degradado a esta tasa de bits (ver benchmarks).
- Ventana de contexto larga de hasta 262.144 tokens.
- Integracion en motores ExLlamaV3 CUDA, constructores nativos y runtimes Apple Metal / NAX.
- No se documenta en la informacion disponible el soporte de tool calling, function calling ni modo de razonamiento con etiquetas think.

## Casos de uso

- Asistente conversacional multimodal local: el modelo acepta texto, imagenes y audio con 262.144 tokens de contexto, lo que permite gestionar conversaciones de multiples turnos con historial extenso e imagenes adjuntas en una RTX 5070 Ti o 5060 Ti de 16 GB.
- Analisis de imagenes y audio en tiempo casi real: con 91,2 tok/s de decodificacion en RTX 5070 Ti y 140,2 tok/s en modo batch, es adecuado para descripcion de imagenes, transcripcion asistida u OCR conversacional en entornos de usuario unico.
- Prototipado rapido en memoria reducida: al ocupar 6,61 GB de pesos, cabe en GPU consumer de 8 GB o menos con VRAM libre suficiente para la cache de contexto, permitiendo experimentar con un modelo de 12.000 millones de parametros en portatiles o equipos de sobremesa modestos.
- Despliegue en Apple Silicon: los pesos son compatibles con TensorFold Metal 4 NAX (aunque la model card indica "untested" en este repositorio), lo que abre la puerta a inferencia local en macOS, iOS e iPadOS.
- Evaluaciones de cuantizacion y comparativas de trade-offs: sirve como referencia intermedia entre 3,5 bpw (KLD 0,3646) y 4,5 bpw (KLD 0,0703) para medir el impacto de la tasa de bits en tareas de matemticas y codigo.
- Ejecucion en AMD Strix Halo: la matriz de compatibilidad documenta pruebas con el formato .faf y -STRATA HIP sobre UMA de 128 GB, util para estaciones de trabajo sin GPU NVIDIA.
- Tareas de generacion asistida donde la velocidad prima sobre la precision: resumenes, redaccion, chat abierto o clasificacion con contexto largo, evitando matematicas y codigo complejo por la degradacion documentada.

## Benchmarks y rendimiento

La model card proporciona metricas de cuantizacion y una evaluacion uniforme de 4K tokens en el modelo base, pero no benchmarks estandar (MMLU, HumanEval, GSM8K) con porcentajes comparables. Se presenta lo disponible:

| Metrica | Valor | Referencia |
|---|---|---|
| Perplejidad (PPL) | 22,5146 | BF16 ref: 20,8800 |
| KLD media | 0,3646 | - |
| KLD mediana | 0,1779 | - |
| KLD p90 | 0,8523 | - |
| Uniforme 4K (base) | 55,0% (22/40) | - |
| LCB (LiveCodeBench) | 3/10 | - |
| MATH | 3/10 | - |
| MMLU | 9/10 | - |
| IFEval | 7/10 | - |
| Velocidad RTX 5070 Ti (s8) | 91,2 / 140,2 tok/s | - |
| Velocidad RTX 5060 Ti (s8) | 54,9 / 84,4 tok/s | - |
| Velocidad Spark GB10 (s8) | 51,3 / 59,9 tok/s; C12 146,6 plain; 1.615 pp/s | - |
| Ancho de banda validado DGX Spark GB10 / RTX 3090 | 495,9 / 678,1 GB/s | 18/18 paridad, 0 spills |
| Comparativa con 4,5 bpw | KLD 0,0703 (80,0%) | Heretic 4,5 bpw: 82,5% |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K con porcentajes) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el payload de pesos ocupa 6,61 GB (6,16 GiB); a ello se suman la cache de contexto (critica con 262.144 tokens) y los buffers del motor. El autor indica que si la VRAM permite ~8,6 GiB conviene usar la version de 4,5 bpw.
- GPU probadas: RTX 5070 Ti y RTX 5060 Ti de 16 GB (sm_120) con exllamav3_ext / opt2 .so; DGX Spark GB10 y RTX 3090 (sm_121a / 86) con opt2 CUDA tuneado (kernel-verified, 18/18 paridad, 0 spills).
- Cabe en GPU consumer: si, en tarjetas de 8 GB o mas con margen para cache y buffers (RTX 5060 Ti 16 GB reporta 54,9/84,4 tok/s en s8).
- Opciones de despliegue: ExLlamaV3 CUDA (libreria declarada), constructores nativos FITQ 2.0, TensorFold v1.4.10 para Apple Metal (no testado), y formato .faf / -STRATA HIP para AMD Strix Halo (128 GB UMA).
- Latencia y throughput: 91,2 / 140,2 tok/s en RTX 5070 Ti; 54,9 / 84,4 tok/s en RTX 5060 Ti; 51,3 / 59,9 tok/s en Spark GB10 s8, con 146,6 tok/s en C12 plain y 1.615 pp/s de prefill; en AMD Strix Halo, .faf 52,6/81,0 tok/s y B=16 176,3 tok/s.
- No soportados o no documentados: llama.cpp, Ollama y TGI no aparecen en la informacion disponible; la libreria es exllamav3.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Notas |
|---|---|---|---|---|---|
| Gemma-4-12B-it-FITQ2-3.5bpw (este) | 11,96B base | 262.144 | FITQ 2.0 3,5 bpw | apache-2.0 | KLD 0,3646; 6,61 GB; 91,2 tok/s RTX 5070 Ti |
| Gemma-4-12B-it-FITQ2-4.5bpw | 11,96B base | 262.144 | FITQ 2.0 4,5 bpw | apache-2.0 | KLD 0,0703 (80,0%); ~8,6 GiB |
| Gemma-4-12B-it-Heretic-FITQ2-4.5bpw | 11,96B base | 262.144 | FITQ 2.0 4,5 bpw (abliterado) | no disponible | 82,5% en la misma evaluacion |
| google/gemma-4-12B-it (BF16) | 11,96B | 262.144 | BF16 | apache-2.0 / Gemma 4 | PPL 20,8800; referencia de fidelidad |

## Limitaciones y advertencias

- Fidelidad reducida: KLD media de 0,3646 frente a 0,0703 en 4,5 bpw. El autor recomienda el checkpoint de 4,5 bpw si la VRAM permite ~8,6 GiB.
- Degradacion en matematicas y codigo por debajo de 4,5 bpw: LCB 3/10 y MATH 3/10 en la evaluacion de 4K.
- No hay ejecuciones registradas de este repositorio en el registro del autor; las cifras proceden de una revision anterior y deben tratarse como no re-medidas.
- Riesgo de alucinacion incrementado por la cuantizacion agresiva y por la ausencia de datos de verificacion en este repositorio.
- Idiomas soportados no disponibles en la informacion proporcionada; no se puede confirmar el rendimiento multilingue del modelo.
- Restricciones de licencia: el repositorio declara apache-2.0, pero el modelo base es Gemma 4 de Google y el enlace de licencia apunta a la licencia de Gemma 4; deben revisarse los terminos de uso comercial de Google antes de desplegar en produccion.
- Requerimientos de memoria: los 6,61 GB son solo los pesos; la cache de contexto y los buffers del motor se suman encima, especialmente con contexto de 262.144 tokens.
- Soporte de motores limitado: la libreria es exllamav3; no consta soporte para llama.cpp, Ollama ni TGI.
- Apple Metal marcado como "untested" en este repositorio, aunque el binario de descompresion se verifico offline.
- No se documenta soporte de tool calling, function calling ni modo de razonamiento con etiquetas think.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/abliter8-ai/Gemma-4-12B-it-FITQ2-3.5bpw
- Ficheros de la revision: https://huggingface.co/abliter8-ai/Gemma-4-12B-it-FITQ2-3.5bpw/tree/54e0469e2f92731daa35ffd08ed7c87b8c60c7b8
- Modelo base: https://huggingface.co/google/gemma-4-12B-it
- Coleccion FITQ2 Gemma 4: https://huggingface.co/collections/abliter8-ai/fitq2-gemma-4-6b2e619516faac3c93666643
- Checkpoint 4,5 bpw: https://huggingface.co/abliter8-ai/Gemma-4-12B-it-FITQ2-4.5bpw
- Checkpoint Heretic 4,5 bpw: https://huggingface.co/abliter8-ai/Gemma-4-12B-it-Heretic-FITQ2-4.5bpw
- Formato FITQ (Morrowmake): https://github.com/Morrowmake/fitq
- Licencia Gemma 4: https://ai.google.dev/gemma/docs/gemma_4_license
- Instrucciones de agentes: https://huggingface.co/abliter8-ai/Gemma-4-12B-it-FITQ2-3.5bpw/blob/main/AGENTS.md
