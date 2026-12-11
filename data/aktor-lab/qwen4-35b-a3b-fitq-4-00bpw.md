# aktor-lab/Qwen4-35B-A3B-FITQ-4.00bpw

## Resumen

Qwen4-35B-A3B-FITQ-4.00bpw es una cuantizacion de 4.00 bits por peso (bpw) del modelo Qwen4-35B-A3B de Alibaba Qwen, publicada por el colectivo aktor-lab. Utiliza FITQ (trellis), un esquema de cuantizacion propio orientado especificamente al hardware NVIDIA Blackwell (arquitecturas `sm_120` como las RTX PRO 6000 y la serie RTX 50, y `sm_121` como el DGX Spark), y se sirve mediante el motor TensorFold, tambien desarrollado por aktor-lab.

El modelo base es un transformer de tipo mezcla de expertos (MoE) con 35.000 millones de parametros totales y 3.000 millones de parametros activos por token (el sufijo A3B lo indica). La cuantizacion reduce el peso del repositorio a 40,01 GB en un unico fichero `model.fitq`, con un tronco de texto que ocupa 17,05 GiB en memoria de tarjeta cuando se admite con el limite de capacidad adecuado.

La relevancia de esta ficha reside en que demuestra un flujo de cuantizacion de muy bajo bit-width con perdida practicamente nula: el autor reporta una divergencia KL de 0,03695 frente a BF16, un 93,97 % de coincidencia en top-1 y una perplejidad de 3,807 frente a 3,813 del modelo sin cuantizar. Ademas, incluye un cabezal MTP y es compatible con decodificacion especulativa mediante el drafter DFlash2 del mismo autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mezcla de expertos), base Qwen4-35B-A3B |
| Parametros totales | 35.000 millones (aproximado, segun nombre del modelo base) |
| Parametros activos | 3.000 millones (aproximado, segun nombre del modelo base) |
| Longitud de contexto | Hasta 256K segun configuraciones de offload reportadas (128K verificado en RTX 5060 Ti 16 GB; 256K con `L=96`) |
| Tipos de cuantizacion | FITQ (trellis) 4.00 bpw; pack `r4096` (bloques Hadamard de entrada <= 4.096) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | `model.fitq` (formato propietario de TensorFold); ficheros complementarios `config.json`, `tokenizer.json`, `chat_template.jinja`, `tokenizer_config.json` |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer de mezcla de expertos con 35.000 millones de parametros totales y 3.000 millones activos. Sobre el se aplica FITQ, una cuantizacion de trellis a 4.00 bpw que agrupa las entradas en bloques Hadamard de hasta 4.096 elementos (pack `r4096`), aceptados sin modificaciones por el motor TensorFold. La cuantizacion preserva el cabezal MTP (multi-token prediction) del modelo original, aunque el autor advierte que en TensorFold este cabezal sirve de forma exacta pero es mas lento que la decodificacion plana, por lo que recomienda usar el drafter DFlash2 en su lugar.

El proceso de cuantizacion se valido con una bateria de pruebas de no regresion: divergencia KL de 0,03695 frente a BF16, 93,97 % de coincidencia top-1 y perplejidad de 3,807 frente a 3,813. El autor no detalla en la informacion disponible el numero de tokens de entrenamiento ni la composicion del dataset del modelo base, ni si hubo fases de RLHF o DPO. La innovacion tecnica destacable es el propio esquema FITQ junto con el motor TensorFold, que incluye rutas especificas para `sm_120` y `sm_121`, offload de expertos en frio (Cold-Expert Offload) para tarjetas de 16 GB y 24 GB, y soporte de decodificacion especulativa con DFlash2.

## Capacidades

- Generacion de texto y conversacion multi-turno, segun el pipeline `text-generation` y la etiqueta `conversational`.
- Razonamiento y generacion de codigo: el autor reporta velocidades de decodificacion especificas para las categorias `code`, `prose`, `conv` y `structured`.
- Soporte de decodificacion especulativa mediante el drafter DFlash2 (`aktor-lab/Qwen4-35B-A3B-DFlash2-FITQ-6.00bpw`), con arbol de verificacion podado por confianza a `c=1`.
- Cabezal MTP incluido, con servicio exacto pero mas lento que la decodificacion plana en TensorFold.
- Capacidades multilingues: no disponible en la informacion proporcionada.
- Soporte de tool calling, function calling y agentes: no disponible en la informacion proporcionada.
- Capacidades de vision o audio: no disponible en la informacion proporcionada.

## Casos de uso

- Inferencia de alta velocidad en RTX PRO 6000: el modelo alcanza 26.230,1 tok/s en prefill de 4K y 24.730,3 tok/s en prefill de 32K en una RTX PRO 6000 con 188 SMs, lo que lo hace adecuado para servir cargas interactivas con baja latencia de primer token (TTFT reducido un 12,50 % en 4K).
- Despliegue en DGX Spark: con el limite de reloj de GPU a 2.200 MHz, alcanza 121,2 tok/s en `code` a `c=1` con DFlash2 y 426,9 tok/s en `code` a `c=8`, apropiado para entornos de desarrollo e investigacion con hardware compacto.
- Servicio en tarjetas de 16 GB: con la preset `rtx-16gb-quality` y Cold-Expert Offload, logra 128K de contexto en una RTX 5060 Ti 16 GB con 126,67 tok/s en `code` y 98,96 tok/s en `prose`, util para prototipos y estaciones de trabajo modestas.
- Recuperacion de contexto largo: el autor reporta recuperacion de 128K en 5,27 s con 6/6 aciertos exactos, adecuado para tareas de question answering sobre documentos extensos.
- Generacion de codigo en produccion: las velocidades de decodificacion en la categoria `code` (544,2 tok/s a `c=1` y 1.535,8 tok/s a `c=8` en la linea base `34263ee0`) lo hacen apto para asistentes de codigo y pipelines de CI/CD con requisitos de throughput alto.
- Procesamiento por lotes de texto estructurado: la categoria `structured` alcanza 449,0 tok/s con DFlash2 a `c=1` y 468,1 tok/s en DGX Spark a `c=8`, apropiado para extraccion de datos y generacion de JSON.
- Pruebas de esfuerzo y concurrencia: el autor valida un soak de `c=64` con 1.115,3 tok/s y 512/512 peticiones sin errores, lo que respalda su uso en servicios con alta concurrencia.

## Benchmarks y rendimiento

Los datos disponibles son mediciones de rendimiento del motor TensorFold, no benchmarks de calidad estandar (MMLU, HumanEval, GSM8K). No se han publicado resultados de benchmarks de calidad en la informacion disponible.

| Metrica | Valor reportado |
|---|---|
| Divergencia KL vs BF16 | 0,03695 |
| Coincidencia top-1 | 93,97 % |
| Perplejidad (cuantizado vs BF16) | 3,807 vs 3,813 |
| Prefill 4K (RTX PRO 6000) | 26.230,1 tok/s (-12,50 % TTFT, +14,29 % throughput) |
| Prefill 32K (RTX PRO 6000) | 24.730,3 tok/s (-10,24 % TTFT, +11,41 % throughput) |
| Recuperacion 128K | 5,27 s, 6/6 exactos |
| Soak `c=64` | 1.115,3 tok/s, 512/512, 0 errores |
| Decodificacion `df2_c1` (RTX PRO 6000) | prose 307,2 / code 523,0 / conv 430,7 / structured 449,0 tok/s |
| Decodificacion linea base `34263ee0` `c=1` | code 544,2 / prose 302,4 / conv 407,0 / structured 441,0 tok/s |
| Decodificacion linea base `34263ee0` `c=8` DF2 | code 1.535,8 tok/s |
| DGX Spark `DF2 c=1` | code 121,2 / prose 95,5 / conv 110,4 / structured 136,7 tok/s |
| DGX Spark `DF2 c=8` | prose 347,5 / code 426,9 / structured 468,1 tok/s |
| RTX 5060 Ti 16 GB, 128K `L=128` | code 126,67 / prose 98,96 tok/s |
| RTX 5060 Ti 16 GB, 128K override | code 154,32 / prose 122,53 tok/s (+15,5 % vs DGX Spark) |

## Requisitos de hardware

- VRAM estimada: el tronco de texto ocupa 17,05 GiB en tarjeta cuando se admite con `--card-cap 96` (212/212 grupos). El fichero completo pesa 40,01 GB.
- GPU recomendadas: NVIDIA Blackwell `sm_120` (RTX PRO 6000, RTX PRO 4500 32 GB, serie RTX 50) y `sm_121` (DGX Spark GB10). El offload de expertos en frio esta limitado a `sm_120`.
- Cabe en GPU de consumo: si, en tarjetas Blackwell de 16 GB (RTX 5060 Ti) con la preset `rtx-16gb-quality` y al menos 32 GB de RAM del sistema; tambien en tarjetas de 24 GB y 32 GB.
- Opciones de despliegue: motor TensorFold (rama `qwen4-fitq`), con soporte de decodificacion especulativa DFlash2. No se mencionan vLLM, llama.cpp, Ollama ni TGI en la informacion disponible.
- Latencia y throughput: ver tabla de benchmarks. En RTX 5060 Ti 16 GB con 128K de contexto se requieren 3.075 MiB de VRAM libre activa, 14,50 GiB de RAM fijada y `MemAvailable >= 2,19 GiB`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-FITQ-4.00bpw | 35B totales / 3B activos | hasta 256K | FITQ 4.00 bpw | Apache-2.0 | Solo TensorFold, solo Blackwell |
| Qwen4-35B-A3B (base) | 35B totales / 3B activos | no disponible | BF16 | Apache-2.0 | Referencia de calidad; KL 0,03695 frente a este |
| Qwen4-35B-A3B-DFlash2-FITQ-6.00bpw | 35B totales / 3B activos | no disponible | FITQ 6.00 bpw | Apache-2.0 | Drafter para decodificacion especulativa, complementario |

No se dispone de datos de benchmarks de calidad que permitan comparar con alternativas de otros fabricantes en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo solo es compatible con el motor TensorFold; no se mencionan exportaciones a GGUF, safetensors ni otros formatos estandar.
- La ruta de offload de expertos en frio esta limitada a `sm_120`; en DGX Spark (`sm_121`) la variable `TF_FITQ_EXPERT_OFFLOAD=1` es rechazada con `rc=1`.
- El cabezal MTP sirve de forma exacta pero es mas lento que la decodificacion plana en TensorFold; se recomienda usar el drafter DFlash2.
- Los datos de rendimiento en DGX Spark se obtuvieron con limite de reloj de GPU a 2.200 MHz (`stock: false`), no con relojes de fabrica.
- No se dispone de informacion sobre sesgos, riesgo de alucinacion, limitaciones de idioma ni evaluaciones de seguridad en la informacion proporcionada.
- La licencia Apache-2.0 permite uso comercial, pero el formato propietario y la dependencia del motor TensorFold pueden condicionar la portabilidad en produccion.
- No se han publicado resultados de benchmarks de calidad estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Enlaces

- Hugging Face: https://huggingface.co/aktor-lab/Qwen4-35B-A3B-FITQ-4.00bpw
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Drafter DFlash2: https://huggingface.co/aktor-lab/Qwen4-35B-A3B-DFlash2-FITQ-6.00bpw
- Repositorio de recetas: https://github.com/aktor-lab/Qwen4-TensorFold-FITQ
- Motor TensorFold (rama `qwen4-fitq`): https://github.com/aktor-lab/TensorFold/tree/qwen4-fitq
- Todos los modelos del autor: https://huggingface.co/aktor-lab
- Recibo de release `c2211054`: https://github.com/aktor-lab/Qwen4-TensorFold-FITQ/blob/main/receipts/blackwell-fitq-rc-c2211054-qmmf-offload-p2-20261210/README.md
- Recibo RTX 5060 Ti 16 GB: https://github.com/aktor-lab/Qwen4-TensorFold-FITQ/blob/main/receipts/rtx5060ti-16gb-fitq-4p00-offload-vs-gb10-20261210/README.md
- Perfil X de Lasse: https://x.com/lasse_ai
- Perfil X de Niklas Lenz: https://x.com/niklaslenz_ai
