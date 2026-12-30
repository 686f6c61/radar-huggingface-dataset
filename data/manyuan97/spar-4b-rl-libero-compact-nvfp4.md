# manyuan97/SPAR-4B-RL-LIBERO-Compact-NVFP4

## Resumen

SPAR-4B-RL-LIBERO-Compact-NVFP4 es un checkpoint cuantificado en precision mixta NVFP4 + FP8 del modelo `manyuan97/SPAR-4B-RL-LIBERO-Compact`, un VLM de 4B orientado a control roboticos en tiempo real desarrollado por Meituan Robotics en el marco del trabajo *Scaling Native Robot Use in Foundation Models from Pre-Training to Real-Time Deployment*. Parte de la arquitectura Qwen/Qwen3.5-4B (24 capas Gated DeltaNet y 8 capas de atencion completa) y esta especializado en la tarea image-text-to-text para agentes de uso de robot en entornos LIBERO.

La relevancia de esta version concreta es su optimizacion para inferencia en GPU Blackwell (SM120), en particular RTX 5090/5090D. Emplea una cuantizacion mixta calibrada con `modelopt` (`MIXED_PRECISION`) que reduce el checkpoint de 9,10 GB en BF16 a 4,55 GiB en un unico shard `model.safetensors`, manteniendo capas criticas en BF16/FP32 para evitar deriva en el estado recurrente. El modelo esta pensado para despliegue de baja latencia con un protocolo de accion compacto que reduce la longitud de salida un 57,8% (de 58,7 a 24,8 tokens por turno).

El objetivo practico es permitir bucles de control a frecuencias superiores a 24-37 Hz en una sola GPU de consumo, algo inviable con el checkpoint BF16 original en vLLM. La licencia es Apache 2.0, lo que facilita su uso comercial e integracion en pipelines de investigacion en robotica.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3.5-4B: 24 capas Gated DeltaNet + 8 capas de atencion completa, con ViT de 24 capas para vision |
| Parametros totales | 4B (heredados del modelo base `Qwen/Qwen3.5-4B`; recuento no verificado en el checkpoint cuantizado) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Mixta calibrada: NVFP4 (W4A4, group_size=16) en MLP y `lm_head`; FP8 E4M3 (W8A8) en proyecciones de atencion y Gated DeltaNet; BF16 sin perdida en ViT, `embed_tokens`, `in_proj_a/b`, normas y Conv1D; FP32 en 24x `linear_attn.A_log` |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (shard unico, 4,55 GiB); tambien soportado en despliegue Megakernel SM120 |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura hibrida de Qwen3.5-4B, combinando 24 capas Gated DeltaNet (mecanismo recurrente con estado) y 8 capas de atencion completa, mas un ViT de 24 capas para procesar entradas visuales. Esta mezcla permite ventanas efectivas largas con coste subcuadratico en las capas recurrentes, adecuada para control continuo donde el estado temporal importa.

La cuantizacion se realizo con `modelopt` en modo `MIXED_PRECISION`, calibrada con 33 pasadas multimodales de control robotico en formato Plan B Compact y 249 capas lineales instrumentadas. La decision de mantener en BF16 el ViT, las normas y las proyecciones `in_proj_a/b`, y en FP32 los 24 vectores `linear_attn.A_log`, responde a la necesidad de evitar deriva en la decaida recurrente de Gated DeltaNet, que degradaria el control en bucles largos. El `lm_head` original no esta atado y se cuantiza a NVFP4.

El checkpoint se acompana de optimizaciones especificas para SM120 en `spar/edge_5090d/edge_4b`: un runner directo sin IPC con prefill en 9 segmentos y CUDA Graph por tramos (reduciendo el suelo de prefill por token de 41,7 ms a 10,74 ms), un `lm_head` podado a 256 filas para el subconjunto de acciones (de 341 MiB a 0,35 MiB, bit-exacto a T=1) y un bucle especulativo multi-paso en C++ sin host (NT=8, T=8) con esquema FSM y continuidad temporal de acciones. No se especifica en la informacion disponible el numero de tokens de entrenamiento ni si se aplico RLHF/DPO, aunque el nombre del checkpoint indica un ajuste post-entrenamiento (RL) sobre LIBERO.

## Capacidades

- Generacion de texto y razonamiento multimodal a partir de imagenes y texto (pipeline image-text-to-text).
- Control robotico en entornos LIBERO mediante un protocolo de accion compacto de una linea con anclas de letra unica: `x y z r p w g`.
- Salida de acciones validas al 100% segun la informacion proporcionada en el checkpoint base BF16, con esquema FSM integrado en el runtime.
- Capacidad de bucle multi-paso con continuidad temporal de acciones (speculative loop NT=8, T=8).
- Despliegue compatible con `transformers` y con la libreria `spar` (vLLM con megakernel SM120 o runtime directo sin IPC).
- Capacidades multilingues: no disponibles.
- Tool calling / function calling: no disponible en la informacion proporcionada.
- Modo thinking / etiquetas think: no disponible en la informacion proporcionada.

## Casos de uso

- Control de manipulacion robotica en LIBERO: el modelo recibe observaciones visuales y devuelve vectores de accion (posicion, rotacion, pinza) en una linea compacta, pensado para bucles de control a 24-37 Hz en una RTX 5090D.
- Despliegue en borde con una sola GPU de consumo: gracias a la cuantizacion NVFP4+FP8 (4,55 GiB) y al runtime `spar.edge_5090d.edge_4b`, se puede servir un VLM de control sin cluster ni GPU de datacenter, con latencias medias de 26,5 ms en LIBERO 2x256x256.
- Evaluacion comparativa de agentes de robot: permite reproducir los resultados LIBERO-2000/Plus/Pro (99,85% / 89,76% / 81,30% con el checkpoint BF16 fuente) en hardware SM120 y validar si la cuantizacion introduce regresiones.
- Servicio de inferencia via vLLM con megakernel SM120: util para integrar el control en un stack ya basado en vLLM con un endpoint OpenAI-compatible (`SERVED_NAME=spar-4b-compact`), logrando 15,71 Hz sin reescribir la capa de servicio.
- Investigacion en decodificacion especulativa aplicada a VLM de control: el bucle C++ sin host con prefijo de acciones y continuidad temporal sirve como banco de pruebas para tecnicas de ejecucion especulativa con FSM.
- Prototipos de laboratorio de bajo presupuesto: el checkpoint cabe en un shard unico de 4,55 GiB, lo que simplifica la distribucion y reduce los requisitos de almacenamiento y transferencia en repositorios de investigacion.

## Benchmarks y rendimiento

Desempeno en una RTX 5090D con el runtime `SPAREdge4B` (segun la informacion del autor):

| Configuracion | Latencia media / P50 | Frecuencia de control | Speedup vs. BF16 JSON vLLM |
|---|---|---:|---:|
| LIBERO 2x256x256, BF16 ViT, NT=8 | 26,50 ms / 26,46 ms | 37,73 Hz | 18,80x |
| LIBERO 2x512x512, FP8 ViT, NT=16 | 40,48 ms / 38,18 ms | 24,70 Hz | no disponible |
| LIBERO 2x256x256, vLLM + megakernel_4b + FSM | 63,6 ms | 15,71 Hz | 7,83x |

Precision del checkpoint BF16 fuente en LIBERO:

| Benchmark | Precision | Acciones validas |
|---|---:|---:|
| LIBERO-2000 | 99,85% | 100,0% |
| LIBERO Plus | 89,76% | 100,0% |
| LIBERO Pro | 81,30% | 100,0% |

No se han publicado en la informacion disponible resultados de benchmarks generales (MMLU, HumanEval, GSM8K) para este checkpoint cuantizado.

## Requisitos de hardware

- El checkpoint ocupa 4,55 GiB en safetensors; el modelo base BF16 ocupaba 9,10 GB.
- GPU objetivo del autor: RTX 5090/5090D (Blackwell, SM120). El megakernel y el runner directo dependen de esa arquitectura; en otras GPU el checkpoint se puede cargar con `transformers` pero sin las optimizaciones SM120.
- Cabe en GPU de consumo a partir de 16 GB de VRAM (por el peso del checkpoint mas overhead de KV cache y ViT); no se presenta estimacion oficial de VRAM para contexto largo.
- Opciones de despliegue: `transformers`, vLLM con megakernel SM120 (`PRECISION=megakernel_4b`), runtime directo `spar.edge_5090d.edge_4b`, y llama.cpp/Ollama/TGI: no disponible en la informacion proporcionada.
- Latencia y throughput: 26,5 ms (37,73 Hz) en LIBERO 2x256x256 con BF16 ViT y NT=8; 40,48 ms (24,70 Hz) en LIBERO 2x512x512 con FP8 ViT y NT=16; prefill en 9 segmentos con suelo de 10,74 ms por token (frente a 41,7 ms en eager).
- El `lm_head` podado a 256 filas para el subconjunto de acciones puede alojarse en cache (0,35 MiB) y alcanza el 87,5% del techo HBM de la RTX 5090D a 2,691 ms/forward.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SPAR-4B-RL-LIBERO-Compact-NVFP4 (este) | 4B, hibrido Gated DeltaNet + atencion | no disponible | 37,73 Hz en LIBERO 2x256x256 (RTX 5090D) | Apache 2.0 | Hugging Face y repo `spar` |
| SPAR-4B-RL-LIBERO-Compact (base BF16) | 4B | no disponible | Buena precision LIBERO, throughput menor en vLLM JSON | Apache 2.0 | Hugging Face |
| Qwen3.5-4B (modelo subyacente) | 4B | no disponible | no disponible | no disponible | Hugging Face (`Qwen/Qwen3.5-4B`) |
| Modelos VLM de control robotico abiertos comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

La informacion proporcionada no incluye comparativas con otros modelos de robotica abiertos, por lo que la comparativa se limita a las variantes SPAR y al Qwen3.5-4B subyacente.

## Limitaciones y advertencias

- Especializacion estrecha: el checkpoint esta ajustado para control en LIBERO con un protocolo de accion compacto; su uso fuera de esa tarea no esta garantizado.
- Las optimizaciones del megakernel y del runner directo estan ligadas a SM120 (Blackwell) y, segun la model card, a la RTX 5090D; en otras GPU se pierde la velocidad mostrada.
- `lm_head` podado a 256 filas: el vocabulario efectivo de acciones es reducido; no es un modelo generalista de texto libre.
- Los resultados de precision LIBERO (99,85% / 89,76% / 81,30%) son del checkpoint BF16 fuente, no del cuantizado; la model card no presenta una comparativa de precision del NVFP4 frente al BF16 en todos los benchmarks.
- Riesgo de alucinacion en acciones: aunque el runtime impone un FSM y alcanza el 100% de acciones validas segun la model card, la generalizacion a perturbaciones fuera de distribucion no esta documentada.
- Idiomas soportados y evaluaciones multilingues: no disponibles.
- Aviso de cuantizacion: el uso de FP32 para `linear_attn.A_log` es critico para la estabilidad del estado recurrente de Gated DeltaNet; recombinar o reconvertir los pesos sin respetar esa precision puede degradar el control a lo largo del episodio.
- Licencia Apache 2.0 sin restricciones conocidas de uso comercial, aunque conviene revisar los terminos del repo `spar` y del modelo base Qwen3.5-4B, cuyos terminos no aparecen en la informacion proporcionada.
- Recuento de parametros sin verificar: el tamaño del repo (4,9 GB) y la etiqueta de 4B no deben usarse para inferir VRAM exacta de despliegue.

## Enlaces

- Hugging Face: https://huggingface.co/manyuan97/SPAR-4B-RL-LIBERO-Compact-NVFP4
- Modelo base BF16: https://huggingface.co/manyuan97/SPAR-4B-RL-LIBERO-Compact
- Modelo Qwen3.5-4B: https://huggingface.co/Qwen/Qwen3.5-4B
- Pagina del proyecto: https://manyuan97.github.io/spar/
- arXiv: https://arxiv.org/abs/2612.22941
- PDF del informe tecnico: https://github.com/manyuan97/spar/blob/main/assets/paper/SPAR_Technical_Report.pdf
- Repositorio GitHub: https://github.com/manyuan97/spar
- Coleccion en Hugging Face: https://huggingface.co/collections/manyuan97/spar
- Runtime de borde RTX 5090D: https://github.com/manyuan97/spar/tree/main/spar/edge_5090d/edge_4b
- Ejemplos de despliegue: https://github.com/manyuan97/spar/tree/main/examples/serving/README.md
