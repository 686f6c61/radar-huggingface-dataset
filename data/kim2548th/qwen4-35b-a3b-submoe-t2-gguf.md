# kim2548TH/Qwen4-35B-A3B-SubMoE-T2-GGUF

## Resumen

Qwen4-35B-A3B-SubMoE-T2-GGUF es una cuantizacion GGUF de tipo "splice" de precision mixta derivada del modelo base Qwen/Qwen4-35B-A3B, un transformer de arquitectura MoE (Mixture of Experts) con 35.000 millones de parametros totales y 3.000 millones activos. El autor, kim2548TH, construye la cuantizacion sin reentrenamiento ni recuantizacion adicional, combinando tensores de dos GGUFs oficiales de ISTA-DASLab (GSQ-RCO-IQ2_S a 2,50 bpw y GSQ-RCO-Q4_K_S a 4,33 bpw) mediante su herramienta SubMoE-Splice.

El resultado es un shard de 15,12 GB (2,97 bpw en las capas MoE), un 27,7% mas pequeno que Q4_K_S (20,92 GB), que cabe integramente en una GPU de 16 GB como la Tesla T4 y mantiene compatibilidad total con llama.cpp, Ollama, LM Studio y KoboldCpp sin codigo personalizado. La propuesta resulta relevante porque demuestra que es posible reducir el peso de un MoE de 35B por debajo de los 16 GB de VRAM manteniendo una perplejidad cercana a Q4_K_S y cerrando buena parte de la brecha de calidad en tailandes que presentan las cuantizaciones de 2 bits.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (Mixture of Experts), base Qwen4-35B-A3B |
| Parametros totales | 56.376.690.560 (metadatos del Hub; el nombre del modelo indica 35B) |
| Parametros activos | 3.000 millones (A3B, segun nomenclatura del modelo base) |
| Longitud de contexto | 131.072 tokens (128K, configurado en los comandos de ejemplo) |
| Tipos de cuantizacion | GGUF mixta: IQ2_S (2,50 bpw) en 55/80 tensores Gate/Up MoE y todos los W_down; Q4_K_S (4,33 bpw) en 25/80 tensores Gate/Up seleccionados por sensibilidad; 2,97 bpw efectivos en MoE |
| Idiomas soportados | Ingles, tailandes, multilingue |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF v3 (compatible con llama.cpp, Ollama, LM Studio, KoboldCpp) |

## Arquitectura y entrenamiento

El modelo es una cuantizacion derivada del Qwen4-35B-A3B, un transformer con arquitectura MoE que activa 3.000 millones de parametros por token. La cuantizacion SubMoE-T2 no implica entrenamiento: es un splice bit-exacto de tensores completos entre dos GGUFs oficiales de ISTA-DASLab generados con GSQ-RCO (Group-wise Scalar Quantization con Rotation and Codebook Optimization). El 68,75% de los tensores Gate/Up MoE (55 de 80) y todos los W_down provienen del IQ2_S, mientras que 25 tensores Gate/Up seleccionados por sensibilidad se sustituyen por sus equivalentes Q4_K_S, elevando la precision donde mas impacta en la perplejidad.

La innovacion tecnica principal es el propio metodo SubMoE-Splice, que permite construir cuantizaciones de precision mixta sin reentrenar ni recuantizar, manteniendo el formato GGUF v3 estandar. El autor documenta dos modos de ejecucion: el modo "drop-in" con el GGUF de este repositorio sobre llama.cpp estandar, y un modo avanzado con un motor CUDA propio (v3.2 NF3-ALS con Dual-Skip) y un parche de 60 lineas para libggml-cpu.so que habilita un gate-skip dinamico SwiGLU del 22% con SUBMOE_SKIP_TAU=0.10. Ademas, el modelo base incluye MTP (Multi-Token Prediction) para decodificacion especulativa, con la recomendacion de fijar --spec-draft-n-max 1 en configuraciones con offload de CPU.

## Capacidades

- Generacion de texto conversacional en ingles y tailandes, con soporte multilingue.
- Razonamiento y generacion de codigo (el autor reporta mejoras de velocidad en tareas de codigo con MTP n_max=1).
- Capacidad de contexto largo: ventana de 128K tokens, con pruebas NIAH bilingues documentadas (94,4%-100% con el motor v3.2 NF3-ALS).
- Decodificacion especulativa integrada via MTP del modelo base.
- Gate-skip dinamico opcional (SwiGLU) para acelerar prefill con perdida estadisticamente nula de perplejidad.
- No se documenta soporte explicito de tool calling, function calling, agentes o vision en la informacion disponible.

## Casos de uso

- Despliegue en GPU de 16 GB: el shard de 15,12 GB cabe al 100% en VRAM en una Tesla T4, RTX 4060 Ti 16 GB o RTX 4080, con 53,18 tok/s en generacion y 904 tok/s en prefill, sin spill a CPU.
- Contexto largo en portatil con 4 GB de VRAM: con -cmoe y cuantizacion de KV a q4_0, el modelo opera con 128K de contexto usando 2.411 MiB de VRAM y entre 24,5 y 25,5 tok/s, adecuado para analisis de documentos extensos en equipos modestos.
- Servicio de chat multilingue ingles-tailandes: la cuantizacion cierra el 64% de la brecha de perplejidad en tailandes respecto a Q4_K_S (17,567 frente a 17,267), lo que la hace viable para atencion al cliente o generacion de contenido en tailandes sobre hardware limitado.
- Inferencia en servidor con GPU de 24 GB: en una L4 o RTX 4090 el modelo ofrece 71,52 tok/s en generacion y 2.222,6 tok/s en prefill con 128K de contexto completo en VRAM, apto para cargas de produccion con concurrencia moderada.
- Evaluacion e investigacion de tecnicas de cuantizacion: el repositorio y el proyecto SubMoE-Splice sirven como referencia reproducible para estudiar precision mixta en MoE y el impacto de la seleccion por sensibilidad de tensores.
- Despliegue en entornos con llama.cpp, Ollama o LM Studio: al ser GGUF v3 estandar, se integra sin parches en stacks existentes, lo que facilita pruebas comparativas frente a IQ2_S y Q4_K_S en el mismo hardware.
- Aceleracion de pipelines de codigo en CPU/GPU mixta: con MTP fijado a n_max=1 se obtienen mejoras de hasta el 35%-66% en velocidad de decodificacion para tareas de codigo en configuraciones con offload.

## Benchmarks y rendimiento

| Metrica | GSQ-RCO-IQ2_S (13,39 GB) | SubMoE-T2 (15,12 GB) | GSQ-RCO-Q4_K_S (20,92 GB) |
|---|---|---|---|
| Tesla T4 16 GB, tg128 (tok/s) | Cabe (11,8 GiB) | 53,18 | OOM (18.510 MiB); 41,00 con -ncmoe 14 |
| Tesla T4 16 GB, pp512 (tok/s) | no disponible | 904,0 | 390,8 con -ncmoe 14 |
| NVIDIA L4 24 GB, tg128 (tok/s) | 73,05 | 71,52 | 60,28 |
| NVIDIA L4 24 GB, pp512 (tok/s) | 1.966,7 | 2.222,6 | 2.265,1 |
| 4 GB VRAM @ 128K, VRAM usada | 2.411 MiB | 2.411 MiB | 3.053 MiB |
| 4 GB VRAM @ 128K, prefill (tok/s) | no disponible | 315,8 | 203,9 |
| llama-perplexity WikiText-2 (48 chunks) | 7,3904 | 7,3203 | 7,0955 |
| PPL 57K held-out EN / Py / Thai | 8,793 / 2,167 / 18,108 | 8,708 / 2,164 / 17,567 | 8,538 / 2,157 / 17,267 |

Datos adicionales del autor: con el motor v3.2 NF3-ALS se reporta una aceleracion de 1,26x a 1,63x frente a Q4_K_S e IQ2_S para lotes B=1 a B=32, 2,42 bpw efectivos, y una recuperacion del NIAH bilingue a 124K del 50% al 94,4%-100%. Con el parche de gate-skip (SUBMOE_SKIP_TAU=0.10) se obtiene una perplejidad de 7,0322 frente a 7,0444 sin skip.

## Requisitos de hardware

- VRAM para inferencia: 15,12 GB de pesos; cabe al 100% en GPU de 16 GB (T4, RTX 4060 Ti 16 GB, RTX 4080) con KV cache cuantizada a q4_0.
- Configuracion minima: 4 GB de VRAM con -cmoe y KV q4_0, usando 2.411 a 3.467 MiB totales, a cambio de requerir 24-32 GB de RAM de sistema para evitar swap a SSD.
- GPU recomendadas: Tesla T4 16 GB (53,18 tok/s), NVIDIA L4 24 GB (71,52 tok/s), RTX 3090/4090 para 128K completos en VRAM.
- Cabe en GPU de consumo: si, en RTX 4060 Ti 16 GB, RTX 4080 y superiores; en GPUs de 8 GB o menos requiere offload de expertos a CPU.
- Opciones de despliegue: llama.cpp (probado con b13526), llama-server, Ollama, LM Studio, KoboldCpp; motor CUDA propio v3.2 NF3-ALS para el modo avanzado.
- Latencia y throughput: 53,18 tok/s en T4 y 71,52 tok/s en L4 en generacion; prefill de 904 tok/s en T4 y 2.222,6 tok/s en L4; en modo 4 GB a 128K, 24,5-25,5 tok/s de generacion.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tamano en disco | Licencia | Notas |
|---|---|---|---|---|---|
| SubMoE-T2 (este) | 35B MoE / 3B activos | 128K | 15,12 GB | Apache 2.0 | Precision mixta IQ2_S + Q4_K_S; PPL WikiText-2 7,3203 |
| GSQ-RCO-IQ2_S | 35B MoE / 3B activos | 128K | 13,39 GB | Apache 2.0 | Mas pequeno pero peor PPL (7,3904) y brecha tailandesa mayor |
| GSQ-RCO-Q4_K_S | 35B MoE / 3B activos | 128K | 20,92 GB | Apache 2.0 | Mejor PPL (7,0955) pero no cabe en GPU de 16 GB |

No se dispone de datos comparativos frente a otros modelos de la misma categoria (por ejemplo, otros MoE de ~30-40B) en la informacion proporcionada.

## Limitaciones y advertencias

- La perplejidad en tailandes sigue siendo superior a la de Q4_K_S (17,567 frente a 17,267), aunque la brecha se reduce un 64%; el autor advierte de deriva multilingue si SUBMOE_SKIP_TAU supera 0,14 en capas de 2 bits.
- El modo de 4 GB de VRAM con 128K exige 24-32 GB de RAM de sistema; por debajo, el offload provoca swap a SSD y caidas severas de rendimiento.
- Con MTP en configuraciones de offload de CPU, el valor por defecto n_max=3 provoca OOM en GPUs de 4 GB y penalizaciones del 24,5%-36,5% en decodificacion; es obligatorio fijar --spec-draft-n-max 1.
- El gate-skip dinamico y el motor v3.2 NF3-ALS requieren aplicar parches o usar codigo propio fuera de llama.cpp estandar; el modo drop-in no los incluye.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validacion independiente de la comunidad.
- El numero de parametros reportado por el Hub (56.376.690.560) no coincide con el nombre del modelo (35B); conviene verificar el modelo base antes de planificar despliegues.
- No se documentan capacidades de tool calling, agentes o vision; no debe asumirse su disponibilidad en produccion.
- Riesgo de alucinacion inherente a modelos de este tamano y a cuantizaciones de 2-3 bits; se recomienda validacion en tareas criticas.

## Enlaces

- Hugging Face: https://huggingface.co/kim2548TH/Qwen4-35B-A3B-SubMoE-T2-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- GGUFs de origen (ISTA-DASLab): https://huggingface.co/ISTA-DASLab/Qwen4-35B-A3B-GSQ-RCO-GGUF
- Repositorio SubMoE-Splice: https://github.com/KIM2548TH/submoe-splice
- Paper (release v3.3-arxiv-ready): https://github.com/KIM2548TH/submoe-splice/releases/tag/v3.3-arxiv-ready
- Configuracion de 25 tensores: https://github.com/KIM2548TH/submoe-splice/blob/main/configs/qwen4_t2_25tensors.json
- Parche de llama.cpp para gate-skip: https://github.com/KIM2548TH/submoe-splice/blob/main/patches/llama_cpp_b13385_submoe_skip.patch
