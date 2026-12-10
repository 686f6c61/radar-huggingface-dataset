# gdlyj27/Qwen3.8-27B-pi-RCO-QSA

## Resumen

Qwen3.8-27B-pi-RCO-QSA es un artefacto de inferencia publicado por el usuario gdlyj27 que empaqueta una cuantizacion agresiva del modelo Qwen3.8-27B-pi de bytkim, un ajuste fino supervisado (SFT) de Qwen/Qwen3.8-27B orientado al bucle de agente Pi (leer repositorio, editar ficheros, ejecutar tests). El objetivo declarado es ejecutar una ventana de contexto de 256K tokens en una GPU de consumo de 16 GB, algo inviable con el modelo en BF16 (53,8 GB de pesos).

Para lograrlo combina tres tecnicas: cuantizacion IQ3_S a 3,5 bits por peso con asignacion por tensor RCO (tabla de ISTA-DASLab) e imatrix especifica del fine-tune Pi, atencion dispersa QSA (Qwen Sparse Attention) injertada sobre 16 capas, y una cabeza MTP (multi-token prediction) para decodificacion especulativa. El resultado es un unico fichero de 12,2 GB en formato propietario NInfer v3 (894 objetos) que requiere el motor ninfer-all-QSA, un fork de ninfer.

Es relevante porque demuestra un patron de despliegue poco habitual: mantener la KV cache completa en RAM de host (8,25 GiB a 256K) y solo una capa de staging de 528 MiB en VRAM, de modo que la velocidad de decodificacion no degrada con la longitud del contexto. No es un modelo nuevo ni un entrenamiento original: es un artefacto de empaquetado y cuantizacion con licencia Apache-2.0 en todos sus componentes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3.8) con atencion dispersa QSA injertada en 16 capas y cabeza MTP |
| Parametros totales | 27B (modelo base); fichero cuantizado de 12,22 GB |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 262.144 tokens (256K) |
| Tipos de cuantizacion | IQ3_S con asignacion por tensor RCO, 3,546 bpw efectivos (objetivo 3,50) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | NInfer v3 (894 objetos, componentes text + mtp); no es safetensors ni GGUF estandar |

## Arquitectura y entrenamiento

La base es Qwen3.8-27B, un transformer decoder-only de 64 capas. Sobre el se aplico un SFT para el bucle de agente Pi (bytkim/Qwen3.8-27B-pi), distinto de la variante pi-adapted con RL-LoRA fusionada. El artefacto anade una cabeza MTP de 849.400.392 bytes en BF16 con 15 tensores renombrados a `blk.64.*`, lo que eleva el total a 866 tensores. Las normas MTP se almacenan como `hf_value + 1` segun la convencion del conversor del fork, que resta 1 al importar.

La innovacion principal es el injerto de QSA: un indexer entrenado por Prefrontal-AI (16k-1M de contexto, ~352M tokens) selecciona 512 bloques de 2048 tokens de historial por consulta. La KV cache completa reside en RAM de host fijada (8,25 GiB a 256K) y solo 528 MiB de staging permanecen en dispositivo, lo que permite contexto largo en 16 GB sin degradacion de decode. La cuantizacion se realizo con llama-quantize (commit d0e7194) usando imatrix especifica de Pi (496 entradas, 582 chunks) y la tabla de asignacion RCO de ISTA-DASLab (866 entradas verificadas, 0 discrepancias), en ~37 minutos. No se documenta RLHF ni DPO en este artefacto.

## Capacidades

- Generacion de texto y razonamiento con control de esfuerzo mediante `reasoning_effort` (soporta nivel xhigh).
- Codigo y tareas de agente: lectura de repositorio, edicion de ficheros y ejecucion de tests, heredado del fine-tune Pi.
- Tool calling y function calling dentro del bucle de agente Pi.
- Razonamiento multi-paso con contexto efectivo de hasta 256K tokens.
- Decodificacion especulativa con cabeza MTP (3 draft tokens) y aceptacion medida entre 63,8% y 87,7%.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Solo texto: el artefacto excluye vision y proposal (`--no-proposal`, componentes text + mtp).

## Casos de uso

- Agente de codificacion autonomo: el modelo puede leer un repositorio, editar ficheros y ejecutar tests en bucle, gracias al SFT especifico para el harness Pi y al tool calling nativo; encaja en pipelines de CI/CD con contexto de 256K para revisiones de cambios extensas.
- Analisis de repositorios grandes: con 256K tokens de contexto se puede cargar un arbol de codigo completo y razonar sobre dependencias cruzadas sin trocear, manteniendo velocidad de decode estable segun la longitud.
- Asistente de desarrollo en GPU de consumo: desplegable en una RTX 4060 Ti de 16 GB con 11,4 GiB de pesos y 2,48 GiB de runtime, util para equipos sin acceso a A100/H100.
- Tareas de agente de larga duracion: la medicion de tool-call con 36.223 tokens de salida a 44,9 tok/s muestra viabilidad para flujos multi-paso prolongados.
- Recuperacion en contexto largo (needle in a haystack): validado con needle a 133.480 tokens encontrado a 40,9 tok/s de decode y 669 tok/s de prefill.
- Continuacion de documentos extensos: la medicion a 46K de contexto con 51,3 tok/s y 87,7% de aceptacion MTP lo hace adecuado para resumir o continuar textos largos.
- Servicio local de inferencia: el motor ninfer-serve expone endpoint HTTP (host/puerto/model-id) integrable en herramientas internas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. Las unicas mediciones son de rendimiento de inferencia en RTX 4060 Ti 16GB:

| Escenario | Tokens de prompt | Decode | Prefill | Aceptacion MTP |
|---|---:|---:|---:|---:|
| QA corta | 71 | 45,4 tok/s | no disponible | 63,8% |
| Needle a 256K (encontrado) | 133.480 | 40,9 tok/s | 669 tok/s | 67,7% |
| Tool-call de tarea larga (36.223 tok salida) | 9.907 | 44,9 tok/s | 1.000 tok/s | 67,1% |
| Continuacion con 46K de contexto | 46.160 | 51,3 tok/s | 844 tok/s | 87,7% |

Uso de VRAM medido: 11,4 GiB de pesos, 2,48 GiB de runtime, 961 MiB libres.

## Requisitos de hardware

- VRAM estimada: 11,4 GiB de pesos + 2,48 GiB de runtime = ~13,9 GiB; requiere GPU de 16 GB como minimo.
- GPU validadas: RTX 4060 Ti 16GB (unica con mediciones). El motor incluye sm89; no hay datos para A100, H100 ni otras RTX.
- Cabe en GPU de consumo de 16 GB; en tarjetas de 12 GB o menos no hay margen documentado.
- La KV cache completa (8,25 GiB a 256K) va en RAM de host fijada; se necesita RAM de sistema suficiente ademas de la VRAM.
- Despliegue: exclusivamente mediante `ninfer-serve.exe` del fork 13thblade/ninfer-all-QSA (release win-cuda13.4-3c083b433239, CUDA 13.4.92). No compatible con vLLM, llama.cpp, Ollama ni TGI por el formato NInfer v3.
- Parametros de lanzamiento clave: `--max-context 262144 --kv-dtype int8 --qwen38-27b-qsa --kv-resident 8192 --qsa-top-blocks 512 --prefill-chunk 1024 --spec mtp --draft-tokens 3`.
- Throughput medido: 40,9-51,3 tok/s de decode y 669-1.000 tok/s de prefill en RTX 4060 Ti 16GB.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Despliegue |
|---|---|---|---|---|---|
| Qwen3.8-27B-pi-RCO-QSA (este) | 27B | 256K | NInfer v3, 3,55 bpw | Apache-2.0 | ninfer-all-QSA, 16 GB VRAM |
| bytkim/Qwen3.8-27B-pi (BF16) | 27B | no disponible | GGUF BF16, 53,8 GB | Apache-2.0 | llama.cpp y derivados, requiere mucha mas VRAM/RAM |
| ISTA-DASLab/Qwen3.8-27B-GSQ-RCO-GGUF | 27B | no disponible | GGUF RCO IQ3_S | Apache-2.0 | llama.cpp, sin QSA ni MTP |
| Qwen/Qwen3.8-27B (base) | 27B | no disponible | safetensors/GGUF | Apache-2.0 | ecosistema estandar |

La ventaja diferencial frente a las alternativas es el contexto efectivo de 256K en 16 GB gracias a QSA y la decodificacion especulativa MTP; la contrapartida es la dependencia de un motor no estandar.

## Limitaciones y advertencias

- Dependencia total del motor ninfer-all-QSA: el formato NInfer v3 no es portable a llama.cpp, vLLM ni Ollama, lo que limita portabilidad y soporte a largo plazo.
- Solo texto: sin vision ni componente proposal; no apto para tareas multimodales.
- El cuantizador registro dos avisos `did not find weights for output.weight / token_embd.weight`: la imatrix de Pi no cubre esos dos tensores y se usa importancia uniforme, con posible perdida de calidad en ellos.
- Desajuste de procedencia: la tabla de asignacion RCO fue ajustada para la base GSQ de ISTA mientras la imatrix es especifica de Pi; es un compromiso arquitectura-nivel + modelo-nivel declarado por el autor.
- Riesgo de alucinacion no cuantificado: no hay benchmarks de calidad publicados para esta cuantizacion a 3,5 bpw.
- Idiomas soportados no documentados; no se puede garantizar cobertura multilingue.
- Los pesos MTP llevan normas ajustadas +1 por convencion del conversor; modificaciones no validadas contra el modelo original en tareas de calidad.
- Solo hay mediciones en RTX 4060 Ti 16GB; el rendimiento en otras GPU es desconocido.
- Requiere RAM de host significativa para la KV cache (8,25 GiB a 256K) ademas de la VRAM.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/gdlyj27/Qwen3.8-27B-pi-RCO-QSA
- Modelo base (fine-tune Pi): https://huggingface.co/bytkim/Qwen3.8-27B-pi
- Modelo base original: https://huggingface.co/Qwen/Qwen3.8-27B
- GGUF e imatrix de referencia: https://huggingface.co/bartowski/bytkim_Qwen3.8-27B-pi-GGUF
- Tabla de asignacion RCO: https://huggingface.co/ISTA-DASLab/Qwen3.8-27B-GSQ-RCO-GGUF
- Motor y fork QSA: https://github.com/13thblade/ninfer-all-QSA
- Repositorio ninfer upstream: https://github.com/iamwavecut/ninfer-all
- Tensores del indexer QSA: https://huggingface.co/Prefrontal-AI/latent-sparse-attention
