# Beer-Gut-Boomer/Granite-4.1-3B-Pascal-sm61-GGUF

## Resumen

Granite-4.1-3B-Pascal-sm61-GGUF es una distribucion GGUF cuantizada del modelo base ibm-granite/granite-4.1-3b, publicada por el usuario Beer-Gut-Boomer dentro del proyecto "Pascal Factory". Su objetivo no es crear un modelo nuevo, sino adaptar un modelo de 3B parametros para su ejecucion eficiente en GPUs NVIDIA Pascal (arquitectura sm_61, desde GP108 hasta GP102) y en hosts antiguos con CPU AVX1+F16C sin AVX2 ni FMA.

El autor aplica un LoRA de ajuste supervisado (SFT) centrado en generacion de codigo y tool calling sobre 3.783 ejemplos verificados por ejecucion, seguido de una calibracion imatrix con unos 630K tokens (40% Python/C++17/CUDA sm_61, 25% tool_call/JSON, 20% matematicas/razonamiento, 15% prosa) y una cuantizacion estricta a Q4_K, Q6_K y Q8_0 con normas en F32. La motivacion tecnica es que Pascal carece de Tensor Cores, tiene una tasa nativa FP16 de 1:64 y depende de INT8 dp4a; los bloques Q4_K de 144 bytes se alinean a lineas de cache GPU de 128 bytes y se desempaquetan en 2 operaciones ALU antes de dp4a.

Es relevante para quienes mantienen hardware Pascal en produccion o laboratorio (GTX 1050 Ti, P2000/P2200, GTX 1070/1080, Tesla P40, Quadro P6000) y necesitan un GGUF auditable, con checksum SHA256 y sin tensores problematicos (0 BF16, 0 F16, 0 IQ*, 0 Q3_K, 0 Q5_K, 0 MXFP4). El repo ocupa 8,4 GB e incluye varias cuantizaciones del mismo modelo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (modelo base ibm-granite/granite-4.1-3b); cuantizacion GGUF lineal K-quant |
| Parametros totales | 3B (segun nombre del modelo base; recuento no verificado en la informacion) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K, Q6_K, Q8_0 (pesos lineales); normas y routers en F32 |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (compatible con llama.cpp / ik_llama.cpp) |

## Arquitectura y entrenamiento

El modelo parte de ibm-granite/granite-4.1-3b, un transformer de 3B parametros, y lo adapta mediante un LoRA SFT de 100 pasos sobre las proyecciones de atencion (q_proj, k_proj, v_proj, o_proj) con r=16, lora_alpha=32, learning rate 2e-5 y schedule coseno. Los 3.783 ejemplos de entrenamiento son de codigo y llamadas a herramientas verificadas por ejecucion, con cero solapamiento con el conjunto de evaluacion coding_eval_v1. El adaptador se fusiona en BF16 antes de cuantizar.

La cuantizacion se calibra con llama-imatrix sobre un corpus de aproximadamente 630K tokens (40% Python/C++17/CUDA sm_61, 25% tool_call/JSON, 20% matematicas y razonamiento, 15% prosa) para proteger los pesos sensibles a sintaxis, esquemas de herramientas y salidas estructuradas. La auditoria pascal_gguf_audit.py confirma 0 tensores BF16, F16, IQ*, Q3_K, Q5_K y MXFP4, y el repo incluye SHA256SUMS. La model card menciona etiquetas think para el modo de razonamiento del modelo base.

## Capacidades

- Generacion de texto conversacional en un solo turno o multi-turno.
- Generacion de codigo, reforzada especificamente en Python, C++17 y CUDA para sm_61.
- Tool calling y function calling con formato JSON estricto (tool_call).
- Razonamiento matematico y de proposito general, con modo de razonamiento mediante etiquetas think.
- Ejecucion de codigo de un solo disparo y auto-reparacion en tareas de programacion (reforzado en los modelos flagship del pipeline; no confirmado para esta variante de 3B).
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Vision y audio: no disponibles.

## Casos de uso

- Asistente de codigo en estaciones de trabajo antiguas: el modelo puede ejecutarse en GPUs Pascal de 4-6 GB (GTX 1050 Ti, P2000/P2200) con Q4_K o Q8_0, ofreciendo autocompletado y generacion de funciones Python/C++ sin necesidad de hardware moderno.
- Automatizacion de agentes con tool calling: el ajuste LoRA sobre ejemplos tool_call/JSON y la calibracion imatrix protegen el formato de esquemas de herramientas, lo que permite integrarlo en pipelines de agentes que invocan APIs y funciones.
- Entornos de laboratorio con CPU AVX1: al evitar tensores BF16/F16 y usar solo K-quants lineales, el modelo es viable en hosts Ivy Bridge sin AVX2, ampliando el parque de maquinas capaces de servir inferencia local.
- Generacion de codigo CUDA para sm_61: el entrenamiento incluye un 40% de Python/C++17/CUDA especifico para sm_61, adecuado para proyectos que mantienen kernels para GPUs Pascal.
- Prototipado de asistentes conversacionales en local: con 2010 descargas y licencia Apache 2.0, sirve como base para demos y pruebas de concepto sin coste de API.
- Procesamiento de datos estructurados: la parte de tool_call/JSON del corpus de calibracion favorece tareas de extraccion y transformacion a JSON en pipelines internos.
- Educacion e investigacion: util para estudiar el efecto de imatrix y cuantizacion K-quant en modelos pequenos, con auditoria reproducible mediante SHA256SUMS.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el repo ocupa 8,4 GB e incluye varias cuantizaciones; la model card indica que Q4_K/Q6_K caben en GTX 1050 Ti de 4 GB y Q8_0 en Quadro P2000/P2200 de 5 GB.
- GPU recomendadas: GTX 1050 Ti, Quadro P2000/P2200 (tier 1/2, 4-6 GB); tambien citadas GT 1030, GTX 1070/1080, Quadro P5000, GTX 1080 Ti, Tesla P40 y Quadro P6000 en el pipeline general.
- Cabe en GPU consumer: si, en GTX 1050 Ti (Q4_K/Q6_K) y modelos Pascal equivalentes; para Q8_0 se recomienda P2000/P2200 o superior.
- Opciones de despliegue: llama.cpp e ik_llama.cpp con builds para sm_61, Pascal-GP102-sFNX-Port y PolyStrata (strata-poly) para escenarios con offload a RAM del host.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Granite-4.1-3B-Pascal-sm61-GGUF | 3B (base) | no disponible | Apache 2.0 | GGUF optimizado y auditado para Pascal sm_61 |
| ibm-granite/granite-4.1-3b | 3B | no disponible | Apache 2.0 | Modelo base sin adaptacion a Pascal |
| Otros GGUF comunitarios de Granite 3B | 3B | no disponible | Apache 2.0 | Orientados a Ampere/Hopper y CPU AVX2/AVX-512; sin auditoria sm_61 |

## Limitaciones y advertencias

- El LoRA SFT se centro en codigo y tool calling; el rendimiento en otras tareas puede diferir del modelo base.
- La cuantizacion a 4 bits introduce perdida de precision, aunque mitigada con imatrix.
- Riesgo de alucinacion inherente a modelos de 3B; no se han publicado evaluaciones de fidelidad.
- Idiomas soportados no documentados; no asumir multilingue sin verificacion.
- Licencia Apache 2.0 permite uso comercial, pero el modelo base y su model card deben revisarse por separado.
- La model card menciona etiquetas think; verificar el comportamiento real del modo de razonamiento en esta variante cuantizada.
- El recuento de parametros no esta verificado y no debe inferirse VRAM a partir de el.

## Enlaces

- Hugging Face: https://huggingface.co/Beer-Gut-Boomer/Granite-4.1-3B-Pascal-sm61-GGUF
- Modelo base: https://huggingface.co/ibm-granite/granite-4.1-3b
- Guia de arquitectura Pascal sm_61: https://huggingface.co/spaces/Beer-Gut-Boomer/Pascal-sm61-Architecture-Guide
- Coleccion completa Pascal Factory: https://huggingface.co/collections/Beer-Gut-Boomer/pascal-factory-by-beer-gut-boomer-complete-sm-61-suite-6b201cb3437f5c528d392120
- Coleccion Starter HomeLab: https://huggingface.co/collections/Beer-Gut-Boomer/pascal-factory-starter-homelab-tier-26-gb-6b28a1ba8bb41edf8ce0929f
- Estudio economico: https://beer-gut-boomer-pascal-sm61-architecture-guide.static.hf.space/economics.html
- Articulo de filosofia: https://beer-gut-boomer-pascal-sm61-architecture-guide.static.hf.space/philosophy.html
- Monitor cloud en vivo: https://hypo30285.github.io/pascal-factory-monitor/
- Pascal-GP102-sFNX-Port: https://github.com/Hypo30285/Pascal-GP102-sFNX-Port
- PolyStrata: https://github.com/Hypo30285/PolyStrata-on-13-year-old-Z420-with-RTX-1050Ti-4GB
