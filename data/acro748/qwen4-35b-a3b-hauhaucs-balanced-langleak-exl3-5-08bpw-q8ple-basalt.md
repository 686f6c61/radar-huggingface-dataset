# Acro748/Qwen4-35B-A3B-HauhauCS-Balanced-Langleak-EXL3-5.08bpw-Q8PLE-Basalt

## Resumen

Qwen4-35B-A3B-HauhauCS-Balanced-Langleak-EXL3-5.08bpw-Q8PLE-Basalt es un empaquetado de pesos cuantizados del modelo Qwen4-35B-A3B, una arquitectura de mezcla de expertos (MoE) de 35.000 millones de parametros totales y 3.000 millones de parametros activos, deriveada de la serie Qwen4 de Alibaba. El paquete ha sido producido por el usuario Acro748 mediante el conversor basalt para el runtime de inferencia basalt.

El modelo parte de un fine-tune sin censura de HauhauCS (Balanced), sobre el que se ha aplicado un merge con un LoRA de correccion denominado langleak-fix, se han restaurado los 333 tensores de vision del repositorio oficial de Qwen y se ha cuantizado con ExLlamaV3 a 5,08 bits por peso (bpw). El resultado es un unico archivo `.basalt` de 43,45 GiB que incorpora un drafter DFlash2 para decodificacion especulativa.

Su relevancia radica en tres aspectos: la incorporacion de una torre de vision funcional corregida, la decodificacion especulativa integrada en el propio paquete y una cuantizacion de alta densidad (Q8 denso mas PLE) que permite ejecutar un modelo MoE de 35B con requisitos de VRAM reducidos. La licencia es Apache-2.0, heredada del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de mezcla de expertos (MoE) |
| Parametros totales | 35.000 millones (35B) |
| Parametros activos | 3.000 millones (3B) |
| Longitud de contexto | No disponible (la suite de calidad se evaluo con KV a 256k, pero no se especifica el contexto maximo oficial) |
| Tipos de cuantizacion | ExLlamaV3 a 5,08 bpw con Q8 denso y PLE; codebook mul1; empaquetado basalt con dense-i8, head-i8 y hc-fp8 |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | Basalt (un unico archivo `.basalt` de 43,45 GiB) |

## Arquitectura y entrenamiento

El modelo base emplea una arquitectura de mezcla de expertos (MoE) con 35.000 millones de parametros totales y 3.000 millones activos por token, lo que permite un coste computacional por token comparable al de un modelo denso de 3B. La cadena de construccion del paquete es la siguiente: se parte del checkpoint sin cuantizar de HauhauCS (Balanced, sin censura), se restauran de forma integral los 333 tensores oficiales de la torre de vision desde el repositorio Qwen/Qwen4-35B-A3B para corregir dicha torre, y se fusiona en un unico merge simultaneo el adaptador LoRA langleak-fix (190 modulos) junto con `lm_head`.

La cuantizacion se realiza con ExLlamaV3 a un objetivo de 5,0 bpw con la opcion `--hq`, resultando en 5,08 bpw, con codebook `mul1`, `-mae 0.01`, `-cr 250` y `-cc 2048`. El empaquetado basalt se ejecuta por fases (`--ngram-from-base --dense-q8-0`, `--dense-i8 only`, `--head-i8 --hc-fp8 --drafter Dflash2` y `--one-copy`), e integra en el propio archivo la seccion drafter DFlash2 procedente de RadixArk/Qwen4-35B-A3B-Dflash2 para decodificacion especulativa. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo fases de RLHF o DPO en el modelo base original.

## Capacidades

- Generacion de texto en un modelo MoE de 35B con 3B activos por token.
- Capacidades de vision: la torre de vision se ha restaurado con los 333 tensores oficiales del repositorio Qwen, por lo que el modelo soporta entrada de imagenes (segun la arquitectura Qwen4 multimodal).
- Decodificacion especulativa integrada mediante el drafter DFlash2 empaquetado en el mismo archivo, orientada a acelerar la generacion autoregresiva.
- Fine-tune sin censura (HauhauCS Balanced) y merge con el LoRA langleak-fix para corregir el comportamiento de la torre de vision.
- Longitud de contexto amplia: la suite de calidad se ha evaluado con KV a 256k, lo que indica soporte de contextos prolongados.
- Capacidades de agente y multi-step reasoning: no disponible de forma explicita en la informacion proporcionada.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponibles (el campo de idiomas no figura en la model card).

## Casos de uso

- Inferencia de vision-lenguaje de alto rendimiento: el modelo permite procesar imagenes y texto en un unico pase gracias a la torre de vision restaurada con los 333 tensores oficiales, adecuado para tareas de descripcion de imagenes, VQA y extraccion de informacion de documentos.
- Despliegue en un unico archivo basalt con decodificacion especulativa: el drafter DFlash2 integrado acelera la generacion autoregresiva al tiempo que reduce el conjunto de archivos a gestionar en produccion (un unico `.basalt` de 43,45 GiB).
- Generacion de texto y razonamiento con coste computacional reducido: al activar solo 3B de parametros por token, el modelo se comporta como un denso de 3B en computo por token pero con la calidad de un MoE de 35B, viable para servidores con VRAM limitada.
- Procesamiento de contextos largos: la evaluacion con KV a 256k sugiere uso en tareas de resumen de documentos extensos, analisis de repositorios o conversaciones multi-turno de larga duracion.
- Aplicaciones en dominios donde se requiere baja censura: el fine-tune HauhauCS Balanced esta orientado a casos de uso que demandan menos restricciones en la salida del modelo, dentro de los limites legales y eticos aplicables.
- Evaluacion comparativa de cuantizacion: el paquete incluye metricas de calidad (KLD medio de 0,122980, PPL de 1,3138 frente a 1,1749 del base), lo que permite medir la degradacion introducida por la cuantizacion a 5,08 bpw en una suite de 417 conversaciones.

## Benchmarks y rendimiento

La model card incluye resultados de la suite de calidad de basalt. Protocolo: `--kv nvfp4 256k`, 417/417 conversaciones (conv 416, 600 filas), 717 s de ejecucion.

| Metrica | Valor |
|---|---|
| KLD media | 0,122980 ± 0,005872 (naive ± 0,000826) |
| KLD mediana / p90 / p95 | 0,001807 / 0,337659 / 0,659548 |
| KLD p99 / p99.9 / max | 1,764348 / 4,287659 / 11,875838 |
| same top-1 | 91,01 ± 0,33% |
| mean dp / RMS dp | −4,86 ± 0,20% / 15,82 ± 0,34% |
| PPL | 1,3138 ± 0,0132 |
| PPL del base | 1,1749 ± 0,0061 |
| ln(PPL/base) | 0,111773 ± 0,005316 |
| Ratio de PPL | 1,118259 ± 0,005946 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. Las metricas anteriores miden la fidelidad de la cuantizacion frente al checkpoint sin cuantizar, no el rendimiento de tareas.

## Requisitos de hardware

- VRAM estimada para inferencia: el archivo pesa 43,45 GiB, por lo que se requiere al menos ~44-48 GB de VRAM para cargar el modelo completo en precision de almacenamiento, sumando el coste del cache KV (escala con el contexto; la suite se evaluo a 256k, lo que implica un requisito adicional significativo).
- GPU recomendadas: NVIDIA A100 (80 GB), H100 (80 GB) o GPU con 48 GB o mas (A6000, RTX A6000, L40S, RTX 6000 Ada). Con 80 GB hay margen para contextos largos y el drafter.
- GPU de consumo general: no cabe en GPUs de consumo de 24 GB (RTX 4090, 3090) en su configuracion completa. Requiere al menos 48 GB; una RTX 4090 sola no es suficiente.
- Opciones de despliegue: runtime basalt (formato nativo `.basalt`); la decodificacion especulativa se activa con el drafter DFlash2 integrado. No se mencionan otros runtimes (vLLM, llama.cpp, Ollama, TGI) compatibles con el formato basalt.
- Latencia y throughput: no disponibles de forma directa; la suite de calidad se ejecuto en 717 s sobre 600 filas con KV a 256k, dato no equivalente a un benchmark de throughput de produccion.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion / formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este modelo (Acro748 basalt 5,08 bpw) | 35B totales / 3B activos (MoE) | No disponible (evaluado a 256k) | ExLlamaV3 5,08 bpw, formato basalt | Apache-2.0 | Hugging Face (0 descargas, 0 likes) |
| Base original Qwen/Qwen4-35B-A3B | 35B / 3B activos | No disponible | Original | No disponible | Hugging Face (repositorio oficial) |
| HauhauCS/Qwen4-35B-A3B-Uncensored-HauhauCS-Balanced | 35B / 3B activos | No disponible | Original del fine-tune | No disponible | Hugging Face |
| RadixArk/Qwen4-35B-A3B-Dflash2 | Drafter especulativo asociado | No disponible | DFlash2 | No disponible | Hugging Face |

La comparativa de rendimiento con modelos rivales de la misma categoria no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- Alucinacion: como todo modelo de lenguaje, puede generar contenido falso; el fine-tune sin censura puede reducir las salvaguardas y aumentar la probabilidad de respuestas no veraces o inapropiadas si no se aplican filtros externos.
- Sesgos conocidos: no disponibles en la informacion proporcionada, aunque un fine-tune sin censura tiende a reflejar sesgos de la fuente; debe evaluarse antes de uso en produccion.
- Idiomas: no se declara ningun conjunto de idiomas soportados en la model card; el comportamiento multilingue no esta verificado.
- Restricciones de licencia: Apache-2.0, heredada del modelo base y del repositorio fuente del LoRA fusionado. Se permite uso comercial, pero conviene verificar las condiciones de los repositorios intermedios (HauhauCS, DavCd, Baguvics, RadixArk) y del modelo Qwen original.
- Formato: el paquete solo funciona con el runtime basalt; no es directamente convertible a GGUF ni compatible con llama.cpp, vLLM u Ollama sin proceso adicional no documentado.
- Restauracion de la torre de vision: se sustituyeron los 333 tensores de vision con los originales, pero no se documenta evaluacion de calidad de vision posterior al merge; debe validarse en la tarea objetivo.
- Estadisticas de uso: 0 descargas y 0 likes en el momento de la consulta; paquete de creacion reciente (2026-12-26) sin validacion comunitaria.
- Riesgo en produccion: la decodificacion especulativa con DFlash2 puede introducir diferencias en la distribucion de salida respecto a la inferencia sin drafter; conviene validar en el caso de uso concreto.

## Enlaces

- Hugging Face del modelo: https://huggingface.co/Acro748/Qwen4-35B-A3B-HauhauCS-Balanced-Langleak-EXL3-5.08bpw-Q8PLE-Basalt
- Modelo base (fine-tune HauhauCS): https://huggingface.co/HauhauCS/Qwen4-35B-A3B-Uncensored-HauhauCS-Balanced
- Checkpoint dequantizado: https://huggingface.co/DavCd/Qwen4-35B-A3B-Uncensored-HauhauCS-Balanced-Dequantized-Safetensors
- LoRA langleak-fix: https://huggingface.co/Baguvics/Qwen4-35B-A3B-langleak-fix-LoRA
- Repositorio oficial Qwen4-35B-A3B: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Drafter DFlash2: https://huggingface.co/RadixArk/Qwen4-35B-A3B-Dflash2
