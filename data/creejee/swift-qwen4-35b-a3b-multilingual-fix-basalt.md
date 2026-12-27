# CreeJee/Swift-Qwen4-35B-A3B-Multilingual-Fix-Basalt

## Resumen

Swift-Qwen4-35B-A3B-Multilingual-Fix-Basalt es un paquete de pesos cuantizados en formato Basalt, publicado por el usuario CreeJee, que fusiona en una sola pasada (merge en FP32 desde BF16) el modelo base UkisAI Swift-Qwen4-35B-A3B con dos LoRA correctoras: langleak-fix de Baguvics (escala 1.0) y Multilingual-Fix v3.2 de LPFchan (rank 37, escala 0.80). El resultado es un modelo MoE de 35.000 millones de parametros totales y 3.000 millones activos, orientado a tareas de vision-lenguaje (pipeline image-text-to-text), con soporte de decodificacion especulativa mediante DFlash2 y MTP.

El repositorio distribuye cinco variantes de cuantizacion especificas para la arquitectura sm_120 de NVIDIA Blackwell (RTX 50): dos packs GSQ-RCO (IQ3_XXS e IQ3_S), dos packs NVFP4 (NVFP4 y NVFP4-Q8PLE) y un pack MXFP8 de 8 bits nativo como opcion de maxima calidad. Es relevante porque permite ejecutar un modelo MoE multimodal de 35B en GPUs de consumo de 12 a 16 GB mediante cuantizacion agresiva y offload del modulo PLE a RAM del sistema, algo poco habitual en modelos de esta categoria.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE transformer multimodal (image-text-to-text) con MTP y decodificacion especulativa DFlash2 |
| Parametros totales | 35B |
| Parametros activos | 3B (A3B) |
| Longitud de contexto | No disponible en la informacion proporcionada (el ejemplo de arranque usa `--max-context 65536`) |
| Tipos de cuantizacion | GSQ-RCO IQ3_XXS (Q2_0, 3.25 bpw), GSQ-RCO IQ3_S (3.50 bpw), NVFP4, NVFP4-Q8PLE, MXFP8 (8 bits nativo Blackwell); PLE en IQ4_NL o Q8_0 |
| Idiomas soportados | No disponibles (etiqueta `korean` y nombre `Multilingual-Fix` sugieren soporte multilingue, sin detalle oficial) |
| Licencia | Apache 2.0 |
| Formato de pesos | Basalt (5 packs `.basalt` con secciones cuantizadas, `mmproj` de vision, drafter MTP y DFlash2) |

## Arquitectura y entrenamiento

El modelo parte de Swift-Qwen4-35B-A3B, un MoE multimodal con 35B parametros totales y 3B activos por token, al que se anaden dos adaptadores LoRA: uno para corregir fugas de contexto largo (langleak-fix) y otro para corregir el comportamiento multilingue (Multilingual-Fix v3.2). La fusion se realiza en una sola pasada en FP32 desde pesos BF16 puros, lo que preserva la precision numerica durante el merge. El autor reporta una reduccion mediana del 54,2% en tokens de razonamiento (thinking tokens) atribuida a la variante Swift del modelo base.

La innovacion tecnica principal esta en el empaquetado Basalt: cada pack divide el modelo en secciones (18 a 20 segun variante) que mezclan expertos MoE cuantizados, tronco denso en BF16 o int8, cabeza de salida (`head_i8`) y el modulo PLE (per-language embeddings o capa equivalente) separado para poder residir en RAM del host. Se incluyen ademas el proyector de vision (`mmproj`), el drafter MTP (multi-token prediction, version 1207) y DFlash2 para decodificacion especulativa. La verificacion reportada por el autor indica que todas las secciones pasan control de similitud coseno: 20/20 en NVFP4 y NVFP4-Q8PLE (cos medio de fila activa en `head_i8` de 0,998548), 19/19 en MXFP8 (cos de bloques entre 0,999965 y 0,999985) y 18/18 en los packs GSQ-RCO (cos minimo 0,999943 en tronco y cabeza Q8_0).

## Capacidades

- Generacion de texto y razonamiento multimodal: acepta imagen y texto como entrada (pipeline image-text-to-text).
- Modo de razonamiento con etiquetas think y reduccion de tokens de pensamiento segun el autor (54,2% mediano).
- Soporte multilingue reforzado mediante la LoRA Multilingual-Fix; la etiqueta `korean` sugiere especial atencion al coreano.
- Capacidades de vision integradas mediante `mmproj` incluido en cada pack.
- Decodificacion especulativa con drafter MTP y DFlash2 para acelerar la generacion.
- Gestion de contexto largo con correccion de fugas (langleak-fix) y KV cache en int8.
- Offload del modulo PLE a RAM del sistema (`--ple-io ram`) para reducir huella de VRAM.
- No se documenta explicitamente soporte de tool calling ni de agentes multi-paso en la informacion proporcionada.

## Casos de uso

- Ejecucion local en GPU de consumo: con el pack GSQ-RCO-IQ3_XXS (29,08 GiB) o IQ3_S (30,01 GiB) el modelo cabe en GPUs Blackwell de 12 a 16 GB de VRAM (RTX 5070, 5070 Ti, 5080) usando KV en int8 y drafter DFlash2, lo que permite desplegar un MoE multimodal de 35B en un equipo de escritorio.
- Asistente multimodal en estacion de trabajo con RTX 5090: el pack NVFP4-Q8PLE (41,56 GiB) con PLE en RAM del host (64 GB+) ofrece cuantizacion NVFP4 calibrada por GPTQ y PLE en Q8_0, adecuado para tareas de descripcion de imagenes, OCR y preguntas sobre documentos.
- Servicio de inferencia de alta calidad en servidor Blackwell: el pack MXFP8 (57,63 GiB) con expertos en 8 bits nativo y PLE en Q8_0 esta pensado para RTX PRO 6000 o GPUs de 96 GB, apropiado para cargas donde la fidelidad numerica frente al modelo BF16 es critica.
- Razonamiento con contexto largo: el ejemplo de arranque configura `--max-context 65536` junto con la correccion langleak-fix, orientado a analisis de documentos extensos o conversaciones multi-turno largas.
- Generacion acelerada con decodificacion especulativa: el drafter MTP (1207) y DFlash2 incluidos en cada pack permiten reducir latencia por token en tareas de generacion autoregresiva, util en asistentes interactivos.
- Flujos multilingues: la combinacion de la LoRA Multilingual-Fix con el modelo base Swift apunta a aplicaciones de traduccion, atencion al cliente o generacion de contenido en varios idiomas, con enfasis declarado en coreano.
- Investigacion sobre cuantizacion MoE: los cinco niveles de cuantizacion con verificaciones de similitud coseno publicadas permiten estudiar el impacto de IQ3, NVFP4 y MXFP8 en un mismo modelo, comparando calidad frente a huella de memoria.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card incluye una imagen de graficas (`Qwen4-35B-A3B-benchmarks_bars.png`) y datos de verificacion de similitud coseno por seccion, pero no cifras numericas de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en el texto proporcionado.

## Requisitos de hardware

- VRAM estimada segun pack:
  - GSQ-RCO-IQ3_XXS: 29,08 GiB de pesos, PLE en IQ4_NL (10,73 GiB); recomendado para 12-16 GB de VRAM.
  - GSQ-RCO-IQ3_S: 30,01 GiB de pesos, PLE en IQ4_NL (10,73 GiB); recomendado para 16-24 GB de VRAM.
  - NVFP4: 32,03 GiB de pesos, PLE en IQ4_NL; recomendado para 24-32 GB de VRAM con 32 GB de RAM.
  - NVFP4-Q8PLE: 41,56 GiB de pesos, PLE en Q8_0 (20,27 GiB) en RAM del host; recomendado para 24-32 GB de VRAM con 64 GB+ de RAM.
  - MXFP8: 57,63 GiB de pesos, PLE en Q8_0; recomendado para 48 GB+ de VRAM, multi-GPU o offload al host.
- GPUs recomendadas: RTX 5070, 5070 Ti y 5080 para los packs IQ3; RTX 5090 para NVFP4 y NVFP4-Q8PLE; RTX PRO 6000 o GPUs Blackwell de 96 GB para MXFP8.
- Cabe en GPU de consumo: si, en GPUs Blackwell sm_120 de 12 GB en adelante con los packs IQ3.
- Opciones de despliegue: exclusivamente el motor Basalt (`bin/basalt serve`), con flags como `--kv int8`, `--ple-io ram`, `--drafter dflash` o `--drafter mtp`, `--spec 4` y `--checkpoint-pool-mib 512`. No se mencionan vLLM, llama.cpp, Ollama ni TGI para este formato.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / motor | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Swift-Qwen4-35B-A3B-Multilingual-Fix-Basalt (este) | 35B totales / 3B activos | No disponible (ejemplo con 65536) | Basalt, solo sm_120 Blackwell | Apache 2.0 | Hugging Face (12.880 descargas, 3 likes) |
| ukisai/Swift-Qwen4-35B-A3B | 35B / 3B activos | No disponible | Modelo base BF16 | No disponible | Hugging Face |
| ukisai/Swift-Qwen4-35B-A3B-Basalt | 35B / 3B activos | No disponible | Basalt | No disponible | Hugging Face |
| Baguvics/Qwen4-35B-A3B-langleak-fix-LoRA | LoRA sobre 35B | No disponible | LoRA | No disponible | Hugging Face |
| LPFchan/Qwen4-35B-A3B-Multilingual-Fix-LoRA | LoRA sobre 35B | No disponible | LoRA | No disponible | Hugging Face |

Los modelos comparables directos son las variantes del mismo linaje Qwen4-35B-A3B y los LoRA que se fusionan en este repositorio. No se dispone de datos de rendimiento ni de contexto para establecer una comparacion cuantitativa con alternativas de otros autores.

## Limitaciones y advertencias

- Dependencia total de hardware Blackwell sm_120: los packs Basalt estan disenados para NVIDIA RTX 50 y no se documenta compatibilidad con generaciones anteriores (Ampere, Ada) ni con otros motores de inferencia.
- El repositorio ocupa 204,4 GB en total por incluir cinco packs; descargar un solo archivo `.basalt` requiere seleccionarlo explicitamente.
- La informacion de idiomas soportados no esta disponible; aunque el nombre indica multilingue y hay etiqueta `korean`, no se detalla la cobertura real por idioma.
- Los datos de benchmarks estandar no se han publicado en la informacion disponible, por lo que no se puede verificar el rendimiento frente al modelo base BF16 mas alla de las metricas de similitud coseno del autor.
- Riesgo de alucinacion y sesgos: no documentados en la model card; al tratarse de un merge de LoRA sobre un modelo base, hereda los sesgos y limitaciones del modelo Qwen4-35B-A3B original, que no se detallan.
- El autor no documenta soporte explicito de tool calling ni de agentes, por lo que su uso en pipelines de function calling requeriria validacion propia.
- Las verificaciones de calidad son autoinformadas por el autor (similitud coseno por seccion) y no sustituyen a una evaluacion independiente en tareas reales.
- La licencia Apache 2.0 permite uso comercial, pero las licencias de los modelos base y LoRA fusionados no se detallan en la informacion proporcionada y conviene verificarlas antes de produccion.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/CreeJee/Swift-Qwen4-35B-A3B-Multilingual-Fix-Basalt
- Motor Basalt: https://github.com/jesdga95/basalt
- Modelo base Swift-Qwen4-35B-A3B: https://huggingface.co/ukisai/Swift-Qwen4-35B-A3B
- Modelo base Swift-Qwen4-35B-A3B-Basalt: https://huggingface.co/ukisai/Swift-Qwen4-35B-A3B-Basalt
- LoRA langleak-fix: https://huggingface.co/Baguvics/Qwen4-35B-A3B-langleak-fix-LoRA
- LoRA Multilingual-Fix: https://huggingface.co/LPFchan/Qwen4-35B-A3B-Multilingual-Fix-LoRA
- Variante MLX-Splash oQ3e-mtp: https://huggingface.co/CreeJee/Swift-Qwen4-35B-A3B-Multilingual-Fix-MLX-Splash-oQ3e-mtp
- Variante MLX-Splash oQ5e-mtp: https://huggingface.co/CreeJee/Swift-Qwen4-35B-A3B-Multilingual-Fix-MLX-Splash-oQ5e-mtp
- Variante MLX-Splash oQ6e-mtp: https://huggingface.co/CreeJee/Swift-Qwen4-35B-A3B-Multilingual-Fix-MLX-Splash-oQ6e-mtp
- Variante MLX-Splash oQ8e-mtp: https://huggingface.co/CreeJee/Swift-Qwen4-35B-A3B-Multilingual-Fix-MLX-Splash-oQ8e-mtp
- Variante oMLX unificada: https://huggingface.co/CreeJee/Swift-Qwen4-35B-A3B-Multilingual-Fix-oMLX
- Variante Heretic oMLX: https://huggingface.co/CreeJee/Swift-Qwen4-35B-A3B-Heretic-Multilingual-Fix-oMLX
