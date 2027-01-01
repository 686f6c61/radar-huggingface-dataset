# nagisanzeninz/Muse-Glimmer-1.5-30B-Nagi-GGUF

## Resumen

Muse-Glimmer-1.5-30B-Nagi-GGUF es una coleccion de cuantizaciones GGUF de tercera generacion (NAGI v3 Omega, NAGI v2 y NAGI-VCQ) del modelo multimodal Muse-Glimmer 1.5 30B, desarrollado originalmente por meta-models y cuantizado por el usuario nagisanzeninz dentro del proyecto NAGI-QUANT. El modelo base es un transformer denso de aproximadamente 27,85 mil millones de parametros con capacidad de vision (pipeline image-text-to-text), orientado a tareas de razonamiento, codigo y matematicas.

El repositorio ofrece tres niveles de compresion en formato stock-GGUF compatible con un llama.cpp sin modificar: un build "casi sin perdida" de 14,57 GiB (4,492 bpw), un build equilibrado de 2 bits de 10,03 GiB (3,095 bpw) y un build sub-8 GiB NAGI-VCQ de 7,72 GiB (2,381 bpw). La relevancia practica reside en que permite ejecutar un modelo de ~28B con vision en GPU de consumo de 12, 16 o 24 GB, manteniendo compatibilidad bit a bit con el proyector multimodal mmproj y con el borrador de decodificacion especulativa DFlash-2.

La cuantizacion emplea cuantizacion mixta guiada por matriz de importancia (imatrix) y la tecnica propietaria NAGI-VCQ (virtual constant / variable codebook quantization), sin destilacion ni kernels personalizados, con el objetivo declarado de preservar la fidelidad frente al modelo en BF16. La licencia del repositorio es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso multimodal (vision + texto); arquitectura interna del modelo base no detallada en la informacion disponible |
| Parametros totales | 27.854.794.240 (~27,85 B) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible (la model card menciona 16K de contexto en el escenario de 16 GB de MacBook con el build VCQ) |
| Tipos de cuantizacion | GGUF mixta con imatrix: 4,492 bpw (v3 Omega), 3,095 bpw (v2 IQ2_XXS), 2,381 bpw (VCQ); proyector de vision INT4 o BF16; borrador DFlash-2 INT4-Q4_K |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp) |

Artefactos principales y tamanos:

| Artefacto | Tamano | Precision efectiva | VRAM objetivo declarada |
|---|---|---|---|
| Muse-Glimmer-1.5-30B-Nagi-v3-Omega-NearLossless-4p50bpw.gguf | 14,57 GiB | 4,492 bpw | 16-24 GB VRAM / 24-32 GB memoria unificada |
| Muse-Glimmer-1.5-30B-Nagi-v2-IQ2_XXS.gguf | 10,03 GiB | 3,095 bpw | 12-16 GB VRAM / 16 GB memoria unificada |
| Muse-Glimmer-1.5-30B-Nagi-VCQ-2p38bpw.gguf | 7,72 GiB | 2,381 bpw | 10-12 GB VRAM / 16 GB memoria unificada |
| mmproj-Muse-Glimmer-1.5-30B-INT4.gguf | 1,55 GiB | INT4 (ViT-G/14) | Suma 1,55 GiB de VRAM adicional |
| dflash-Muse-Glimmer-1.5-30B-INT4-Q4_K.gguf | 1,75 GiB | Q4_K (borrador especulativo) | Suma 1,75 GiB de VRAM adicional |

El tamano total del repositorio es de 92,4 GB, ya que incluye todas las variantes.

## Arquitectura y entrenamiento

El modelo base, meta-models/Muse-Glimmer-1.5-30B, es un transformer denso de ~27,85 mil millones de parametros con capacidad de procesamiento de imagenes y texto (image-text-to-text). La informacion disponible no detalla la composicion del dataset, el numero de tokens de entrenamiento ni si se aplicaron etapas de RLHF o DPO sobre el modelo base; estos datos corresponden a la model card del modelo original, que no forma parte de la informacion proporcionada.

La innovacion tecnica del repositorio cuantizado recae en el metodo NAGI-QUANT v3. Se trata de una cuantizacion en espacio de pesos puro, guiada por una matriz de importancia (imatrix) y con precision mixta entre capas, ejecutada como post-training quantization sin pasos de destilacion (0 pasos OPKL) y sin kernels personalizados, de modo que los ficheros son GGUF estandar ejecutables por el llama.cpp sin parchear. La variante NAGI-VCQ anade cuantizacion con libros de codigo virtuales sobre la base del metodo NAGI. Segun el autor, el build v3 Omega reduce la divergencia KL frente a BF16 entre 2,8 y 5,7 veces respecto a Unsloth UD-Q4_K_XL, y todos los builds conservan compatibilidad bit a bit con el proyector multimodal mmproj y con el borrador especulativo oficial DFlash-2 de Meta.

La vision opera mediante un proyector visual ViT-G/14 en INT4 (1,55 GiB) o en BF16. La decodificacion especulativa usa el borrador DFlash-2 en INT4-Q4_K (1,75 GiB), descubierto automaticamente por llama-server con la opcion --spec-type draft-dflash2; el autor declara que la decodificacion especulativa resultante es sin perdida (P_res = I).

## Capacidades

- Generacion de texto conversacional multi-turno (etiqueta conversational en el Hub).
- Razonamiento de varios pasos y modo de razonamiento ampliado; el autor menciona "0 loops" en el build v3 Omega, es decir, ausencia de bucles repetitivos en las suites de evaluacion.
- Generacion de codigo evaluada en suites especificas: LiveCodeBench, HumanEval+, EvalPlus+, IFEval y benchmark interno "Gold".
- Resolucion de problemas matematicos.
- Entrada multimodal imagen-texto (pipeline image-text-to-text) mediante proyector ViT-G/14.
- Decodificacion especulativa sin perdida con el borrador DFlash-2.
- Ejecucion en llama.cpp sin modificaciones, con auto-descarga del modelo y del mmproj mediante llama-server -hf.
- Compatibilidad con endpoints de inferencia (etiqueta endpoints_compatible).
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Capacidades de agente autonomo: no disponible en la informacion proporcionada.
- Capacidades de audio: no disponibles.

## Casos de uso

- Despliegue local de asistente de codigo en estacion de trabajo con GPU de 16 GB: el build v3 Omega (14,57 GiB) deja espacio para el proyector de vision en un equipo con 24 GB o memoria unificada de 24-32 GB, permitiendo un asistente de programacion con razonamiento y contexto largo sin depender de la nube.
- Atencion multimodal en equipo de gama media: con una RTX 4070 o 3060 de 12 GB se puede ejecutar el build NAGI-VCQ (7,72 GiB) mas el mmproj INT4 (1,55 GiB), cubriendo tareas de descripcion de imagenes y preguntas sobre capturas de pantalla.
- Proxy de codigo en entornos de CI/CD o servidores sin acceso a internet: al ser GGUF stock ejecutable con llama.cpp, el modelo se integra como servidor compatible con la API de OpenAI en llama-server, y el build NAGI v2 (10,03 GiB) cabe en una GPU de 16 GB compartida con otras tareas.
- Analisis de documentos con imagenes y texto en portatiles Apple Silicon: el build VCQ con 16 GB de memoria unificada soporta 16K de contexto segun el autor, suficiente para procesar capturas, diagramas y textos tecnicos junto a la pregunta del usuario.
- Evaluacion comparativa de tecnicas de cuantizacion: investigadores pueden reproducir la comparacion entre NAGI v3 Omega, NAGI v2 y NAGI-VCQ frente a Unsloth y AtomicChat usando los mismos binarios y las suites de evaluacion publicadas en el repositorio de GitHub.
- Generacion de codigo acelerada en produccion con decodificacion especulativa: el borrador DFlash-2 de 1,75 GiB reduce el coste por token sin perdida de calidad, lo que resulta util en endpoints de latencia sensible con presupuesto de VRAM de 24 GB.
- Prototipado de asistentes de matematicas y razonamiento en entornos academicos con licencia permisiva: la licencia Apache 2.0 del repositorio facilita el uso en proyectos de investigacion y docencia.

## Benchmarks y rendimiento

Los datos disponibles corresponden a las cifras que el autor declara en la model card; se recogen tal cual, sin verificacion independiente.

| Metrica | v3 Omega (4,492 bpw, 14,57 GiB) | v2 (3,095 bpw, 10,03 GiB) | NAGI-VCQ (2,381 bpw, 7,72 GiB) |
|---|---|---|---|
| WT2 PPL | 6,7686 | 7,1419 | 8,5054 |
| KL frente a BF16 (val_128) | 0,0190 | 0,0686 | 0,2144 |
| LiveCodeBench | 88,56 % | No publicado en la informacion disponible | No publicado en la informacion disponible |
| EvalPlus+ pass@3 | No publicado en la informacion disponible | 88,64 % | 88,37 % |
| HumanEval+ pass@3 | No publicado en la informacion disponible | No publicado en la informacion disponible | 96,93 % |
| Gold avg@5 | No publicado en la informacion disponible | 95,42 % | No publicado en la informacion disponible |
| WT2 PPL frente a BF16 | +0,89 % | No publicado en la informacion disponible | No publicado en la informacion disponible |

Comparativas declaradas por el autor:

| Comparacion | Resultado declarado |
|---|---|
| v3 Omega frente a Unsloth UD-Q4_K_XL | 44,5 MiB mas pequeno, KL de BF16 entre 2,8 y 5,7 veces menor, +4,48 pp en LiveCodeBench, 0 bucles |
| v2 frente a Unsloth UD-IQ2_XXS | EvalPlus 88,64 % pass@3 con 8,2 % menos tokens, mejor LiveCodeBench, Gold avg@5 95,42 %, +2,34 pp en OOD, KL un 14,2 % menor |
| NAGI-VCQ frente a AtomicChat GSQ-RCO (7,40 GiB) | 15/15 en fidelidad con KL Harmony entre 1,9 y 2,0 veces menor, 7-0 en HumanEval+ pass@3 (p = 0,0156), 2,67 veces menos errores en IFEval |
| NAGI-VCQ frente a Unsloth (10,00 GiB) | Primero de los tres en EvalPlus+ pass@3 |

No se han publicado resultados de benchmarks de MMLU, GSM8K ni de tareas de razonamiento general en la informacion disponible.

## Requisitos de hardware

- VRAM estimada segun build, incluyendo el proyector de vision INT4 de 1,55 GiB:
  - v3 Omega: 16-24 GB de VRAM; 24-32 GB de memoria unificada en Apple Silicon.
  - v2: 12-16 GB de VRAM; 16 GB de memoria unificada.
  - NAGI-VCQ: 10-12 GB de VRAM (RTX 3060 o RTX 4070); 16 GB de memoria unificada en MacBook con 16K de contexto.
- Borrador especulativo DFlash-2: 1,75 GiB adicionales de VRAM si se activa.
- GPU recomendadas: no disponibles de forma explicita en la informacion, aunque los rangos de VRAM anteriores implican RTX 3060 12 GB, RTX 4070, RTX 4080/4090 y GPUs de datacenter de 24 GB o mas (A10G, L4, A100 40 GB, H100). El autor no indica modelos concretos de datacenter.
- Cabe en GPU de consumo: si, con el build VCQ en 12 GB y con el build v2 en 16 GB; con el build v3 Omega se necesita una GPU de 24 GB (por ejemplo RTX 4090 o RTX 3090).
- Opciones de despliegue: llama.cpp (llama-server y llama-cli), con auto-descarga de modelo y mmproj mediante llama-server -hf; decodificacion especulativa con --spec-type draft-dflash2; opcion --no-mmproj para modo solo texto y ahorro de 1,55 GiB. El soporte de Ollama, vLLM o TGI no se menciona en la informacion disponible; vLLM y TGI no consumen GGUF de forma nativa en configuraciones habituales.
- Latencia y throughput: no disponibles. La model card no publica tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento (segun autor) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Muse-Glimmer-1.5-30B-Nagi-GGUF (v3 Omega, 14,57 GiB) | ~27,85 B densos | No disponible (16K mencionado en escenario de 16 GB) | LiveCodeBench 88,56 %; KL 0,0190; WT2 PPL 6,7686 | Apache 2.0 | Hugging Face, 33.257 descargas, 37 likes |
| Muse-Glimmer-1.5-30B-Nagi-GGUF (v2, 10,03 GiB) | ~27,85 B densos | No disponible | EvalPlus+ pass@3 88,64 %; KL 0,0686; WT2 PPL 7,1419 | Apache 2.0 | Hugging Face |
| Unsloth UD-Q4_K_XL del mismo base | ~27,85 B densos | No disponible | Peor que v3 Omega segun el autor: KL entre 2,8 y 5,7 veces mayor, LiveCodeBench 4,48 pp menor | No disponible en la informacion | Hugging Face (referenciado) |
| Unsloth UD-IQ2_XXS del mismo base | ~27,85 B densos | No disponible | Peor que v2 segun el autor: EvalPlus menor, KL un 14,2 % mayor, OOD 2,34 pp menor | No disponible en la informacion | Hugging Face (referenciado) |
| AtomicChat GSQ-RCO (7,40 GiB) del mismo base | ~27,85 B densos | No disponible | Peor que NAGI-VCQ segun el autor: KL Harmony entre 1,9 y 2,0 veces mayor, HumanEval+ 0-7 | No disponible en la informacion | Hugging Face (referenciado) |
| Qwen4-35B-A3B-Nagi-GGUF | 35 B totales, 3 B activos (MoE) | No disponible | No disponible | No disponible | Hugging Face (coleccion NAGI-QUANT) |

Las tres competiciones son cuantizaciones del mismo modelo base, por lo que la comparativa es de fidelidad de cuantizacion, no de calidad del modelo subyacente. No se dispone de datos de modelos alternativos de distinta familia con el mismo tamano y capacidad multimodal.

## Limitaciones y advertencias

- Los benchmarks y las comparativas provienen exclusivamente del autor de la cuantizacion; no se ha identificado una evaluacion independiente en la informacion disponible.
- La cuantizacion a 2 bits en el build v2 y, especialmente, la variante VCQ a 2,381 bpw implican perdida de calidad frente al modelo en BF16: el KL val_128 sube de 0,0190 (v3 Omega) a 0,0686 (v2) y a 0,2144 (VCQ), y el WT2 PPL pasa de 6,7686 a 8,5054. Para tareas sensibles a fidelidad se recomienda el build v3 Omega.
- El modelo base tiene un tamano de ~28B denso, por lo que las tareas de razonamiento y codigo pueden incurrir en alucinaciones; el autor reporta "0 loops" en el build v3 Omega, lo que sugiere que los builds de menor precision pueden ser mas propensos a bucles repetitivos.
- No se dispone de lista de idiomas soportados; no se puede asumir un rendimiento homogeneo en castellano.
- La longitud de contexto exacta del modelo base no esta confirmada; la unica referencia es 16K de contexto en un MacBook de 16 GB con el build VCQ.
- Licencia Apache 2.0 en el repositorio de cuantizacion; no obstante, el modelo base y el proyector mmproj proceden de meta-models, y las condiciones de licencia de esos artefactos no se han detallado en la informacion disponible, por lo que conviene verificarlas antes de un uso comercial.
- El soporte de tool calling, agentes y function calling no esta confirmado; no se debe asumir en produccion sin pruebas propias.
- El despliegue depende de llama.cpp; otros servidores (vLLM, TGI) no se citan como compatibles con estos ficheros GGUF.
- Los ficheros del proyector y del borrador especulativo anaden 1,55 GiB y 1,75 GiB de VRAM, respectivamente; ignorarlos en el calculo de presupuesto puede provocar errores de memoria.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/nagisanzeninz/Muse-Glimmer-1.5-30B-Nagi-GGUF
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- GGUF del modelo base en ggml-org (proyector BF16): https://huggingface.co/ggml-org/Muse-Glimmer-1.5-30B-GGUF
- Repositorio GitHub NAGI-QUANT: https://github.com/nagisanzenin/nagi-quant
- Paper NAGI v3 (PDF): https://github.com/nagisanzenin/nagi-quant/blob/main/paper/nagi_quant_theory_v3.pdf
- Paper VCQ: https://github.com/nagisanzenin/nagi-quant/blob/main/paper/vcq_virtual_constant_paper.pdf
- DOI del paper (Zenodo): https://doi.org/10.5281/zenodo.25729028
- Indice de experimentos: https://github.com/nagisanzenin/nagi-quant/blob/main/experiments/INDEX.md
- Pruebas formales en Lean: https://github.com/nagisanzenin/nagi-quant/tree/main/formal
- Pagina de investigacion: https://nagisanzenin.github.io/research/nagi-quant/
- BibTeX de citacion: https://nagisanzenin.github.io/research/nagi-quant/citation.bib
- Coleccion NAGI-QUANT en Hugging Face: https://huggingface.co/collections/nagisanzeninz/nagi-quant-flagship-stock-gguf-releases-6b35f795faf1e40e5735d8b0
- Qwen4-35B-A3B-Nagi-GGUF: https://huggingface.co/nagisanzeninz/Qwen4-35B-A3B-Nagi-GGUF
- llama.cpp: https://github.com/ggml-org/llama.cpp
- INIT Labs: https://initlabs.si/
