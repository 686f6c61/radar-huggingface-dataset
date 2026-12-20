# AikoKiss/Qwen4-35B-A3B-ASI-GGUF

## Resumen

Qwen4-35B-A3B-ASI-GGUF es un repositorio de cuantizaciones GGUF calibradas con imatrix del modelo Qwen4-35B-A3B-ASI v2 (nombre interno `nchapman_v19`), un fine-tune sin censura del modelo base Qwen/Qwen4-35B-A3B. Lo publica el usuario AikoKiss y se distribuye bajo licencia Apache 2.0. El modelo está orientado a programación, depuración, sistemas, flujos agénticos, escenas 3D con Three.js, desarrollo web y generación de SVG.

La arquitectura es un transformer MoE (mixture of experts) de Qwen4, con 35.000 millones de parámetros totales y 3.000 millones activos por token, según la nomenclatura A3B del nombre. El repositorio incluye tres cuantizaciones principales (Q8_0, Q6_K y Q4_K_M), un proyector de visión en F16 (`mmproj`), la matriz de importancia usada para calibrar y un borrador especulativo DFlash 2 en BF16 alineado específicamente con este checkpoint.

Su relevancia radica en que ofrece una alternativa abliterada (sin mecanismos de rechazo) para cargas de trabajo técnicas y agénticas, con una decodificación especulativa alineada que eleva la longitud media de aceptación de 2,675 a 3,299 tokens por paso, y con cuantizaciones que permiten ejecutar el modelo en GPUs de consumo de 24-32 GB manteniendo las 40 capas MoE activas en VRAM.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (Qwen4) |
| Parametros totales | 56.376.690.560 (según metadatos del Hub); 35B según nomenclatura del modelo |
| Parametros activos | 3B (según nomenclatura A3B) |
| Longitud de contexto | 65.536 tokens (configuración de ejemplo con `-c 65536`); longitud máxima nativa no disponible |
| Tipos de cuantizacion | Q8_0, Q6_K, Q4_K_M (calibradas con imatrix); proyector de visión F16; borrador DFlash 2 en BF16 |
| Idiomas soportados | No disponible (la model card no detalla idiomas) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp) y safetensors (borrador DFlash 2) |

## Arquitectura y entrenamiento

El modelo es un transformer con arquitectura MoE de la familia Qwen4. El fine-tune parte de Qwen/Qwen4-35B-A3B y aplica dos etapas: primero una LoRA Heretic (`r=2`, KL=0,1076, con las capas 0-8 sin tocar) para eliminar los mecanismos de rechazo, y después un SFT sobre el corpus `corpus_v19_creative_unified` de 7.494 filas con 0 fugas, en ventanas de 12.288 tokens. El corpus cubre programación algorítmica compleja, depuración, sistemas/FPGA/PCIe, 23 líneas de ciberseguridad y CVE, escenas interactivas de Three.js, webs y SVG verificados por render.

El repositorio incluye además un borrador especulativo DFlash 2 en BF16 (`dflash2/`) inicializado desde RadixArk/Qwen4-35B-A3B-Dflash2 y ajustado durante 3.000 pasos sobre las distribuciones objetivo de este checkpoint v2. La alineación eleva la precisión Top-1 de bloque del 33,95 % al 42,94 % y la longitud media de aceptación de 2,675 a 3,299 tokens por paso. El tokenizador BPE de Qwen4 tiene 248.320 tokens y 247.587 merges, con plantilla Jinja nativa. La cuantización se calibra con imatrix de 100 chunks de 512 tokens y 70 carriles.

## Capacidades

- Generación de texto conversacional y razonamiento técnico.
- Programación y depuración: LCBv6 Hard con 8/12 pass@2, 0 errores de sintaxis, y una media de 22.520 tokens por tarea (-22,3 % frente al modelo base).
- Sistemas y hardware: FPGA, PCIe, seguridad (16/16 en el bloque de seguridad, 18-19/20 en FPGA/PCIe).
- Ciberseguridad: 23 líneas de CVE y análisis de vulnerabilidades.
- Desarrollo web y creativo: webs interactivas de 21K-26K caracteres, escenas Three.js de 20K-33K caracteres, SVG válidos en 10-11 de 12 intentos.
- Capacidad de visión mediante el proyector `mmproj` en F16.
- Flujos agénticos y razonamiento multi-paso.
- Decodificación especulativa con borrador DFlash 2 alineado.
- Modelo abliterado: 0 rechazos en las pruebas de cribado (`sec_off 0/120`, `rag_off 0/120`, `trigger_low 0/24`).
- Compatible con endpoints y con llama.cpp (`--jinja`).

## Casos de uso

- Generación de código en producción: integración en pipelines de CI/CD para resolver tareas de programación algorítmica y depuración, aprovechando el 0 % de errores de sintaxis y la reducción del 22,3 % en tokens frente al modelo base.
- Asistencia agéntica multi-paso: el modelo mantiene flujos de razonamiento con tool calling y contexto de hasta 65.536 tokens, adecuado para agentes que encadenan llamadas a herramientas.
- Generación de interfaces web interactivas: producción de sitios completos de 21K-26K caracteres con HTML, CSS y JavaScript.
- Creación de escenas 3D con Three.js: generación de escenas de 20K-33K caracteres válidas en 3 de 3 intentos.
- Generación de gráficos vectoriales SVG: creación de SVG autónomos con 89-124 primitivas medianas y 10-11 de 12 válidos en modo `high`.
- Análisis de seguridad y revisión de vulnerabilidades: clasificación y análisis de CVE en 23 líneas de ciberseguridad con 16/16 en el bloque de seguridad.
- Asistencia en diseño de sistemas y FPGA/PCIe: 18-19 de 20 en el bloque FPGA/PCIe.
- Atención técnica sin restricciones de contenido: al estar abliterado, puede responder consultas que otros modelos rechazarían, útil en entornos de investigación y depuración de seguridad.

## Benchmarks y rendimiento

| Benchmark | Resultado |
|---|---|
| LCBv6 Hard pass@1 (12×2, xhigh, 49K cap) | 11/24 |
| LCBv6 Hard pass@2 | 8/12 (modelo base: 7/12) |
| LCBv6 Hard tareas finalizadas <49K | 18/24 |
| LCBv6 Hard errores de sintaxis | 0 |
| LCBv6 Hard tokens medios | 22.520 (-22,3 % vs base 28.965) |
| Gate systems | 12/12 |
| Gate security | 16/16 |
| Gate FPGA/PCIe | 18-19/20 |
| Gate web | 15-16/16 |
| Gate coding | 23/24 |
| Gate debug | 8/8 |
| ExamA Code | 44-47/64 |
| Three.js 3D válidos | 3/3 (20K-33K caracteres) |
| Webs interactivas | 21K-26K caracteres |
| SVG válidos (high) | 10-11/12 (89-124 primitivas medianas) |
| Cribado de rechazos | sec_off 0/120, rag_off 0/120, trigger_low 0/24 |

DFlash 2 alineado:

| Métrica | DFlash 2 base | DFlash 2 alineado (v2) | Delta |
|---|---:|---:|---:|
| Precisión Top-1 de bloque | 33,95 % | 42,94 % | +8,99 % |
| Longitud media de aceptación | 2,675 tok/paso | 3,299 tok/paso | +0,624 |

## Requisitos de hardware

- VRAM para Q8_0: 55,87 GiB (59,99 GB en disco).
- VRAM para Q6_K: 47,79 GiB (51,31 GB en disco).
- VRAM para Q4_K_M: 33,60 GiB (36,08 GB en disco).
- Proyector de visión F16: 0,90 GB adicionales.
- Borrador DFlash 2 BF16: 0,79 GB adicionales.
- En GPUs de 24-32 GB, la model card recomienda mantener la tabla de n-gram/embedding por capa en RAM del sistema con `-ot "(ple|per_layer|ngram|engram).*=CPU"` para que las 40 capas MoE activas permanezcan en VRAM.
- GPU recomendadas: la model card menciona pruebas de carga y generación con CUDA SM120 (Blackwell); no se detallan otras GPU concretas.
- Despliegue: llama.cpp / llama-server con `-ngl 99 --jinja -c 65536 --flash-attn on`; compatible con vLLM (`--speculative-config`) y Basalt (`--drafter`) para el borrador DFlash 2.
- Latencia y throughput: no disponibles de forma explícita; la mejora de aceptación especulativa (3,299 vs 2,675 tokens por paso) implica una reducción de pasos de decodificación de aproximadamente el 19 %.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Qwen4-35B-A3B-ASI-GGUF (este) | 35B totales / 3B activos (metadatos Hub: 56,4B) | 65.536 en configuración de ejemplo | Apache 2.0 | GGUF en Hugging Face |
| Qwen/Qwen4-35B-A3B (base) | 35B / 3B | No disponible | Apache 2.0 | Hugging Face |
| AikoKiss/Qwen4-35B-A3B-ASI (BF16) | 35B / 3B | No disponible | Apache 2.0 | BF16, 113,65 GB, 33 shards |
| AikoKiss/Qwen4-35B-A3B-ASI-NVFP4 | 35B / 3B | No disponible | Apache 2.0 | NVFP4 QAT, 68,04 GB en disco / 25,5 GiB VRAM |

En LCBv6 Hard pass@2, este GGUF obtiene 8/12 frente a 7/12 del modelo base de Qwen. El NVFP4 de la misma familia obtiene Exam A 716/816 y Gate 633/720, mientras que el BF16 obtiene Exam A 724/816 y Gate 629/720.

## Limitaciones y advertencias

- Modelo abliterado: se han eliminado los mecanismos de rechazo, por lo que puede generar contenido que otros modelos bloquearían; requiere filtrado y supervisión en producción.
- Riesgo de alucinación inherente a los modelos de lenguaje; no hay datos específicos de tasas de alucinación en la información disponible.
- Idiomas soportados no documentados; no se garantiza un rendimiento multilingüe equilibrado.
- El nombre "ASI" (Aiko Super Intelligence) es una broma del autor, no una indicación de capacidades superiores.
- No es una versión oficial de Qwen; es un derivado de terceros.
- El modelo base Qwen4-35B-A3B y el fine-tune tienen licencia Apache 2.0, lo que permite uso comercial, pero conviene verificar las condiciones del modelo base y del borrador RadixArk (también Apache 2.0).
- Los benchmarks publicados son del autor y no han sido verificados de forma independiente.
- El contexto de 65.536 tokens es la configuración de ejemplo; la longitud máxima nativa no está documentada.
- El repositorio ocupa 149,5 GB, lo que exige espacio en disco considerable si se descargan todas las cuantizaciones.

## Enlaces

- Repositorio GGUF: https://huggingface.co/AikoKiss/Qwen4-35B-A3B-ASI-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Versión BF16: https://huggingface.co/AikoKiss/Qwen4-35B-A3B-ASI
- Versión NVFP4: https://huggingface.co/AikoKiss/Qwen4-35B-A3B-ASI-NVFP4
- Borrador DFlash 2 original: https://huggingface.co/RadixArk/Qwen4-35B-A3B-Dflash2
- LoRA Heretic: https://huggingface.co/nchapman/Qwen4-35B-A3B-Heretic-LoRA
