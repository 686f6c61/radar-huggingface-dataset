# geoffsym/DavidAU_Qwen4-35B-A3B-Heavy-Deckard-UNCENSORED-Turbo-Brilliance-2.0-200x-basalt

## Resumen

Paquete de cuantizacion en formato Basalt del modelo DavidAU/Qwen4-35B-A3B-Heavy-Deckard-UNCENSORED-Turbo-Brilliance-2.0-200x, un fine-tune sin censura del Qwen/Qwen4-35B-A3B (arquitectura MoE con 35.000 millones de parametros totales y 3.000 millones activos). Lo publica el usuario geoffsym y reproduce la disposicion de secciones del pack de referencia jesdga/Qwen4-35B-A3B-Basalt: expertos enrutados en NVFP4, proyecciones densas y cabeza de salida en int8, hiperconexiones en FP8, tabla de n-gramas IQ4_NL, torre de vision en BF16 y un drafter RadixArk/Qwen4-35B-A3B-Dflash2 para decodificacion especulativa.

El interes practico esta en que comprime el checkpoint original a 32,01 GiB (34.374.325.974 bytes) y anade decodificacion especulativa y soporte de contexto de hasta 1.048.576 tokens, con un rendimiento medido de 190 tokens/s en decodificacion sobre una RTX 5060 Ti de 16 GB. Es relevante para quien quiera servir un MoE multimodal de gran contexto en hardware Blackwell de consumo, aunque requiere una pila de software muy especifica (Basalt 0.7.0 o superior sobre sm_120) y no es compatible con vLLM, llama.cpp ni Ollama.

El modelo tiene 0 descargas y 0 likes en el momento de la consulta, se publico el 17 de diciembre de 2026 y la licencia declarada es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal (image-text-to-text), con hiperconexiones, torre de vision y capa MTP |
| Parametros totales | 35B (segun el nombre del modelo base) |
| Parametros activos | 3B (A3B, segun el nombre del modelo base) |
| Longitud de contexto | Hasta 1.048.576 tokens (configuracion de servicio `--max-context 1048576`) |
| Tipos de cuantizacion | NVFP4 (expertos enrutados), int8 (proyecciones densas y cabeza de salida), FP8 (hiperconexiones), IQ4_NL (tabla n-gramas), BF16 (torre de vision), KV cache fp16 o int8 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | `.basalt` (pack propietario de Basalt; 32,01 GiB, SHA-256 `7d557d397a947c428f243c8237dd2a89b3dc7251177cea9112b85ff9b74c787e`) |

## Arquitectura y entrenamiento

El modelo base es Qwen/Qwen4-35B-A3B, un transformer de mezcla de expertos (MoE) con 35.000 millones de parametros totales y 3.000 millones activos por token, multimodal (procesa imagen y texto) e incluye una capa MTP (multi-token prediction) heredada del checkpoint upstream, en su version previa al 7 de diciembre de 2026. Sobre el se aplica el fine-tune de DavidAU (Heavy-Deckard-UNCENSORED-Turbo-Brilliance-2.0-200x), cuyos detalles de entrenamiento (tokens, composicion del dataset, si hubo RLHF o DPO) no estan disponibles en la informacion proporcionada.

La innovacion de este pack es la conversion a Basalt: expertos enrutados en NVFP4 con escalas calculadas por minimos cuadrados en lugar de la calibracion oficial (`--expert-stats`), lo que anade unos 0,007 de KLD (0,4% de top-1) respecto al pack calibrado pero sigue por delante de la regla NVFP4 por defecto de NVIDIA Model Optimizer. Las proyecciones densas y la cabeza de salida van en int8, las hiperconexiones en FP8, la tabla de n-gramas en IQ4_NL y la torre de vision en BF16. Se incorpora el drafter RadixArk/Qwen4-35B-A3B-Dflash2 para decodificacion especulativa, que en los modos single-GPU y multi-GPU peer es el mecanismo por defecto. El proceso de construccion se documenta en tres pasos con `tools/convert/convert.py` (conversion a I8, empalme con `--hc-fp8` y fusion final con `--one-copy`).

## Capacidades

- Generacion de texto y razonamiento conversacional en el modelo base Qwen4-35B-A3B.
- Procesamiento multimodal imagen-texto (pipeline `image-text-to-text`, torre de vision en BF16, flag de servicio `--vision dynamic`).
- Contexto largo: configuracion de hasta 1.048.576 tokens con KV cache en int8.
- Decodificacion especulativa mediante drafter DFlash 2 (tasa de aceptacion del borrador del 58,0% al 61,1% en las pruebas publicadas).
- Fine-tune sin censura (UNCENSORED) del checkpoint de DavidAU, orientado a reducir rechazos en generacion.
- Soporte de tool calling, function calling y agentes: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible (el campo de idiomas no esta informado).
- Modo de razonamiento explicito (etiquetas think), vision de audio u otras capacidades especiales: no disponible.

## Casos de uso

- Servicio de chat multimodal de gran contexto en una sola GPU de consumo: con 13,99 GiB de VRAM y 22 GiB de RAM en una RTX 5060 Ti de 16 GB se pueden atender conversaciones de hasta 1.048.576 tokens con KV en int8 y vision dinamica, lo que permite cargar documentos o imagenes extensas sin trocear.
- Analisis de documentos largos con imagenes intercaladas: informes, contratos o expedientes con capturas y tablas; el modelo procesa la parte visual con la torre BF16 y mantiene el hilo completo en la ventana de 1M de tokens.
- Generacion de codigo asistida por imagen (diagramas de arquitectura, capturas de errores): el pipeline image-text-to-text admite entrada visual y el fine-tune sin censura evita rechazos en dominios tecnicos sensibles como seguridad ofensiva o reversing.
- Prototipado de agentes conversacionales con contexto persistente: la combinacion de MoE con 3B activos y decodificacion especulativa (190 tokens/s) hace viable iterar en local sobre flujos multi-turno antes de llevarlos a produccion.
- Evaluacion de fine-tunes sin censura en investigacion: util para comparar el efecto del ajuste de DavidAU frente al Qwen4-35B-A3B original bajo el mismo motor Basalt y la misma cuantizacion NVFP4.
- Inferencia en entornos con VRAM limitada y mucha RAM del sistema: el reparto de expertos NVFP4 y el drafter permiten servir un MoE de 35B con 14 GiB de VRAM efectiva, aprovechando los 64 GB de DDR4 del equipo de referencia.
- Benchmarking de precision de cuantizacion: el pack documenta su desviacion (0,007 KLD, 0,4% top-1) frente al pack calibrado, por lo que sirve como referencia reproducible para estudiar el impacto de NVFP4 sin calibracion.

## Benchmarks y rendimiento

Medidos por el autor en una RTX 5060 Ti de 16 GB (64 GB DDR4, headless) con Basalt `0.8.0.230.g8d3b9c4b4`:

| Contexto | KV | Profundidad de prompt | Prefill (t/s) | Decode (t/s) | Aceptacion del drafter | VRAM (GiB) | RAM (GiB) | Flags |
| ---: | :--- | ---: | ---: | ---: | ---: | ---: | ---: | :--- |
| 262.144 | fp16 | 2.048 | 2213,6 | 177,5 | 58,0% | 13,99 | 21,70 | `--vision dynamic` |
| 1.048.576 | int8 | 2.048 | 2259,9 | 190,0 | 61,1% | 13,99 | 22,15 | `--vision dynamic` |

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. El autor solo aporta la comparacion de precision de cuantizacion: 0,007 KLD (0,4% top-1) adicionales respecto al pack calibrado oficial.

## Requisitos de hardware

- VRAM estimada para inferencia: 13,99 GiB medidos en el pack NVFP4 con contexto de 1.048.576 tokens y KV int8; el autor recomienda `--vram-reserve-mib 1024`.
- RAM del sistema: 21,70-22,15 GiB en las pruebas publicadas (equipo con 64 GB DDR4).
- GPU recomendadas: NVIDIA Blackwell con `sm_120` (el autor uso una RTX 5060 Ti de 16 GB). No hay datos de funcionamiento en A100, H100 ni RTX 4090, y la pila Basalt exige Blackwell.
- Cabe en GPU de consumo: si, en RTX 5060 Ti de 16 GB segun la medicion del autor; no hay datos para GPUs de 12 GB o menos.
- Opciones de despliegue: exclusivamente Basalt 0.7.0+ (`basalt-inference serve`). No hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI, y el formato `.basalt` no es un GGUF ni safetensors estandar.
- Latencia y throughput: prefill de 2213,6-2259,9 tokens/s y decode de 177,5-190,0 tokens/s con profundidad de prompt de 2048 y drafter DFlash 2.
- Software requerido: Basalt `0.8.0.230.g8d3b9c4b4` para construir y `0.7.0+` para servir.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| Este pack (geoffsym, NVFP4 Basalt) | 35B totales / 3B activos | 1.048.576 tokens | Apache 2.0 | `.basalt` | 0 descargas, 0 likes |
| DavidAU/Qwen4-35B-A3B-Heavy-Deckard-UNCENSORED-Turbo-Brilliance-2.0-200x | 35B totales / 3B activos | no disponible | Apache 2.0 | no disponible | checkpoint base del pack |
| jesdga/Qwen4-35B-A3B-Basalt | 35B totales / 3B activos | no disponible | no disponible | `.basalt` | pack de referencia oficial |
| Qwen/Qwen4-35B-A3B | 35B totales / 3B activos | no disponible | Apache 2.0 | no disponible | modelo original |

El pack se diferencia de jesdga/Qwen4-35B-A3B-Basalt en que usa escalas NVFP4 por minimos cuadrados en lugar de la calibracion oficial (0,007 KLD de penalizacion) y en que parte del fine-tune sin censura de DavidAU. No hay datos de rendimiento de calidad para comparar ninguno de los cuatro.

## Limitaciones y advertencias

- La cuantizacion NVFP4 de los expertos no esta calibrada con `--expert-stats`: el autor declara 0,007 KLD (0,4% top-1) de perdida frente al pack oficial, por lo que la calidad es ligeramente inferior a la del pack calibrado.
- Requiere Basalt 0.7.0+ y GPU NVIDIA Blackwell (`sm_120`); no funciona en Ampere, Ada ni en GPUs no NVIDIA, lo que descarta A100, H100 y RTX 4090.
- El formato `.basalt` es propietario: no se puede cargar en vLLM, llama.cpp, Ollama, TGI ni transformers.
- La capa MTP es la del checkpoint upstream previa al 7 de diciembre de 2026; los modos single-GPU y multi-GPU peer usan DFlash 2 por defecto y no se ven afectados, pero otros modos podrian requerir revision.
- El fine-tune es "UNCENSORED": no tiene filtros de seguridad incorporados, lo que implica riesgo de generar contenido sensible y exige moderacion externa en produccion.
- No hay informacion sobre sesgos, idiomas soportados ni evaluaciones de alucinacion; el modelo no tiene descargas ni validacion de la comunidad.
- El repositorio ocupa 34,4 GB y el archivo pesa 32,01 GiB, con SHA-256 publicado para verificar integridad.
- La licencia Apache 2.0 del pack coincide con la del fine-tune y con la del modelo Qwen original, pero el autor no aporta el texto de licencia del fine-tune intermedio verificado en esta ficha.

## Enlaces

- Pack en Hugging Face: https://huggingface.co/geoffsym/DavidAU_Qwen4-35B-A3B-Heavy-Deckard-UNCENSORED-Turbo-Brilliance-2.0-200x-basalt
- Modelo base (fine-tune): https://huggingface.co/DavidAU/Qwen4-35B-A3B-Heavy-Deckard-UNCENSORED-Turbo-Brilliance-2.0-200x
- Modelo original Qwen: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Pack de referencia: https://huggingface.co/jesdga/Qwen4-35B-A3B-Basalt
- Drafter DFlash 2: https://huggingface.co/RadixArk/Qwen4-35B-A3B-Dflash2
- Repositorio Basalt: https://github.com/jesdga95/basalt
- Documentacion de Basalt para Qwen4 35B A3B: https://github.com/jesdga95/basalt/blob/main/docs/models/qwen4-35b-a3b.md
- Benchmarks de precision de Basalt para Qwen4: https://github.com/jesdga95/basalt/blob/main/docs/precision/qwen4-35b-a3b.md
