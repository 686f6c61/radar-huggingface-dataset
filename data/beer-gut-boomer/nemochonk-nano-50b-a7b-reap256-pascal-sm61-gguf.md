# Beer-Gut-Boomer/NemoChonk-Nano-50B-A7B-REAP256-Pascal-sm61-GGUF

## Resumen

NemoChonk-Nano-50B-A7B-REAP256-Pascal-sm61-GGUF es una cuantización GGUF en formato v3 del modelo multimodal mistralai/NemoChonk-Nano-95B-A7B-Preview, creada por Beer-Gut-Boomer dentro de su proyecto Pascal Factory. El modelo parte de la arquitectura MoE del modelo base (95B parámetros totales, 7B activos) y aplica una poda de expertos REAP que reduce el número de expertos por capa de 512 a 256 (50 % de retención), dejando un total de aproximadamente 50,1B parámetros en el archivo cuantizado.

El objetivo de la ficha es permitir ejecutar este MoE multimodal sobre GPUs NVIDIA de arquitectura Pascal (sm_61, como P40, P6000 o GTX 1080) utilizando instrucciones dp4a, sin depender de cuantizaciones IQ*, Q3_K, Q5_K ni tensores BF16/F16 o F64 en disco. El modelo conserva la torre de visión mediante un proyector mmproj separado en Q8_0 y trabaja con un presupuesto oficial de contexto de 65.536 tokens (32.768 en modo de razonamiento).

Es relevante porque demuestra que una familia MoE de gran tamaño puede comprimirse con técnicas de poda guiada por importancia y recuperación mediante DoRA para caber y ejecutarse en hardware Pascal sin tensor cores. La versión analizada es una publicación temprana sin suite completa de evaluación (N=200 Z420) y acumulaba 337 descargas en el momento de la consulta.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal (image-text-to-text) con poda REAP; trunk, routers y SSM en F32 |
| Parámetros totales | 51.762.156.431 (~50,1B; metadatos Hub) |
| Parámetros activos | ~7B (A7B, según el nombre del modelo) |
| Longitud de contexto | 65.536 tokens (32.768 en modo de razonamiento) |
| Tipos de cuantización | Q4_K_M (trunk) + Q8_0 (proyector de visión); requisitos de formato: sin IQ*, Q3_K, Q5_K, BF16, F16 ni F64 |
| Idiomas soportados | no disponible |
| Licencia | mistral-5-ecosystem-open-weight-license (attribution condicional AMBER); tooling GNU AGPL-3.0-or-later |
| Formato de pesos | GGUF v3 (2 archivos: shard de trunk 29,57 GiB + proyector mmproj 1,70 GiB; repo de 33,9 GB) |
| Modelo base | mistralai/NemoChonk-Nano-95B-A7B-Preview (pesos base sin modificar, sin abliteración) |
| Requisito de stack | Driver NVIDIA 580 LTS (o nvdriver P2P) y CUDA 12.6–12.9 (<13.0) |

## Arquitectura y entrenamiento

El modelo base es un MoE de tipo NemoChonk (documentado en la model card como "Mistral 5 Nano") con 95B parámetros totales y 7B activos. La variante publicada aquí aplica la técnica REAP (Retention-based Expert Pruning) para eliminar 256 de los 512 expertos por capa, conservada al 50 %, medida como un 87,28 % de energía imatrix retenida de media (75,96 % mínimo, 81,28 % hits). Según la card, la poda se realizó sobre un profesor ajustado con DoRA e imatrix acumulada en FP64, seguida de un entrenamiento de recuperación KL-DoRA posterior con merge en FP64 (mejora de KL del −28,51 %) y una única pasada de requantización para Pascal sm_61. Este es el nivel de optimización más alto de la jerarquía Tier-4 documentada por el autor.

La conversión a sm_61 mantiene las capas lineales en Q4_K/Q4_1/Q6_K/Q8_0, con normas, routers y módulos SSM en F32, y prohíbe formatos que no aprovechan los núcleos dp4a de Pascal o que el hardware no soporta. El proyector de visión se distribuye aparte en Q8_0 (1,70 GiB) para preservar la calidad multimodálida sin inflar el shard principal. La card no detalla la composición del dataset original ni la existencia de RLHF/DPO en el modelo base; esos datos son del upstream y no se mencionan en la información disponible.

## Capacidades

- Generación de texto conversacional multi-turno (pipeline_tag `image-text-to-text`, `conversational`).
- Comprensión de imágenes junto con texto mediante el proyector de visión mmproj en Q8_0.
- Razonamiento en modo extendido con un presupuesto de 32.768 tokens ("think", según la card).
- Ventana de contexto de hasta 65.536 tokens para conversaciones y documentos largos.
- Ejecución en GPUs Pascal sm_61 mediante dp4a, orientada a despliegues de bajo coste.
- No se documentan en la información disponible capacidades de tool calling, function calling, agentes, generación de código específica, audio ni idiomas soportados.

## Casos de uso

- Atención al cliente multimodal de bajo coste: desplegar el runter en Q4_K_M sobre dos GPUs P6000/P40 en serie para gestionar conversaciones con imágenes (capturas, tickets) y contexto de hasta 65.536 tokens sin renovar hardware.
- Análisis documental con imágenes en archivo histórico: aprovechar el proyector Q8_0 y el contexto largo para extraer campos de facturas o formularios escaneados en lotes nocturnos sobre GPUs Pascal ya amortizadas.
- Servicio de razonamiento con modo think en infraestructura legacy: activar el presupuesto de 32.768 tokens en aplicaciones de análisis con justificación textual cuando no hay acceso a A100/H100.
- Asistente de código con capturas de pantalla: el pipeline image-text-to-text permite adjuntar errores de consola o diagramas junto al prompt en entornos de desarrollo internos, aunque sin tool calling documentado.
- Routing de consultas en sistemas RAG: usar el modelo como generador final o reescritor de consultas con ventanas muy largas y coste por token bajo en clústeres heterogéneos.
- Portabilidad entre entornos CUDA antiguos: servir el mismo GGUF con llama.cpp en estaciones con driver 580 LTS y CUDA 12.6–12.9, evitando reintroducir cuantizaciones IQ*/Q5_K incompatibles con sm_61.
- Evaluación comparativa interna de poda de expertos: usar los 256/512 expertos para medir degradación frente a la versión de 95B antes de decidir el tamaño definitivo para producción.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card indica expresamente que no se ha ejecutado la suite N=200 Z420 (GSM8K, ARC-C, MMLU-Pro, HumanEval) sobre esta cuantización y que las puntuaciones se añadirán cuando estén los resultados. Sí se reportan métricas del proceso de poda: retención de energía imatrix media del 87,28 % (mínimo 75,96 %, hits 81,28 %) y una mejora de KL del −28,51 % tras la recuperación KL-DoRA.

## Requisitos de hardware

- VRAM estimada para inferencia: el shard de trunk en Q4_K_M ocupa 29,57 GiB y el proyector de visión 1,70 GiB; el repo completo ocupa 33,9 GB. Una ejecución integral en VRAM requiere en torno a 32 GiB, pero la card apunta a configuraciones de 24 GB con offload a RAM del host.
- GPUs recomendadas: la documentación de Pascal Factory menciona dual P6000 o dual P40 (48 GB) y, con la configuración PF-Strata, una GPU de 24 GB más RAM del host. La tarjeta de esta versión queda truncada en el texto disponible, pero encaja en la horquilla de 24 GB + offload.
- Compatibilidad con GPUs de consumo: el modelo está compilado para sm_61, por lo que debe ejecutarse en Pascal. Las tarjetas orientadas originalmente a sm_61 (P40, P6000, GTX 1080) son su objetivo; la información no certifica ejecución en RTX 4090 u otra arquitectura moderna.
- Stack obligatorio: driver NVIDIA 580 LTS (o nvdriver P2P) y CUDA 12.6–12.9; versiones CUDA 13.0 o superiores quedan explícitamente fuera de soporte.
- Opciones de despliegue: GGUF v3 estándar, compatible con llama.cpp y herramientas derivadas (Ollama, llm.c) para Pascal; no hay datos de vLLM ni TGI.
- Latencia y throughput: no disponibles. La card no publica cifras y advierte de que la versión es una publicación temprana antes de benchmarks.

## Comparativa con modelos similares

La familia Pascal Factory de Beer-Gut-Boomer publica cuatro variantes del mismo modelo base; la tabla siguiente resume las diferencias relevantes documentadas:

| Modelo | Expertos/layer | Retención imatrix | Parámetros | Tamaño GGUF | Hardware objetivo | Estado |
|---|---|---:|---:|---:|---|---|
| NemoChonk-Nano-95B-A7B-Pascal-sm61-GGUF | 512/512 (100 %) | 100 % (baseline) | 95,2B (100,2B con MTP+Vision) | 54,91 GiB + 54,88 GiB DoRA-FP64 | Dual P6000/P40 o 1×24 GB + RAM | Publicado, sin eval N=200 |
| NemoChonk-Nano-73B-A7B-REAP384-Pascal-sm61 | 384/512 (75 %) | 97,22 % media (91,91 % mín) | ~72,7B | 42,22 GiB (1 archivo) | Dual P6000/P40 48 GB 100 % en VRAM | Publicado, sin eval N=200 |
| NemoChonk-Nano-50B-A7B-REAP256-Pascal-sm61 (este) | 256/512 (50 %) | 87,28 % media (75,96 % mín) | 51,76B | 29,57 GiB + 1,70 GiB mmproj | 24 GB + host RAM (PF-Strata) | Publicado, sin eval N=200 |

No se dispone de modelos comparables de otros autores con datos verificados en la información proporcionada; los datos de la tabla proceden exclusivamente de la model card de este repositorio.

## Limitaciones y advertencias

- Publicación temprana sin benchmarks: no hay resultados de GSM8K, ARC-C, MMLU-Pro ni HumanEval en sm_61, por lo que el impacto real de la poda al 50 % de expertos no está cuantificado en tareas de extremo a extremo.
- Poda agresiva: la retención media de energía imatrix es del 87,28 % y el mínimo del 75,96 %, lo que en la práctica puede degradar tareas que dependan de los expertos eliminados.
- Riesgo de alucinación y sesgos: no disponibles; no se han publicado evaluaciones de sesgo, toxicidad o robustez para esta variante.
- Idiomas soportados no disponibles: no se puede certificar el comportamiento multilingüe con los datos del repositorio.
- Licencia condicional: la licencia mistral-5-ecosystem-open-weight-license exige atribución ("2026 - Mistral. Built with Mistral 5 Nano") y cumple la política USAGE_POLICY.md; el uso comercial está sujeto a esas condiciones. El tooling asociado es AGPL-3.0-or-later.
- Restricciones de hardware: requiere driver 580 LTS o nvdriver P2P y CUDA 12.6–12.9 (<13.0); no debe servirse en entornos CUDA 13 ni en tarjetas no sm_61 sin verificación previa.
- Formato estricto: el autor advierte de que no se deben reintroducir cuantizaciones IQ*, Q3_K, Q5_K ni tensores BF16/F16/F64 en disco, lo que limita los pipelines de requantización estándar.
- Metadatos de tamaño inconsistentes: la card cita ~50,1B parámetros y el Hub reporta 51.762.156.431, cifra que debe verificarse antes de planificar memoria.
- Estado de descargas bajo (337) y sin likes: sin evidencia comunitaria de despliegues en producción.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Beer-Gut-Boomer/NemoChonk-Nano-50B-A7B-REAP256-Pascal-sm61-GGUF
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Variante 95B Pascal: https://huggingface.co/Beer-Gut-Boomer/NemoChonk-Nano-95B-A7B-Pascal-sm61-GGUF
- Variante 73B REAP384 Pascal: https://huggingface.co/Beer-Gut-Boomer/NemoChonk-Nano-73B-A7B-REAP384-Pascal-sm61-GGUF
- Guía de arquitectura sm_61: https://beer-gut-boomer-pascal-sm61-architecture-guide.static.hf.space/index.html
- Pipeline FP64: https://beer-gut-boomer-pascal-sm61-architecture-guide.static.hf.space/training.html
- Colección Pascal Factory Giant MoE REAP and PolyStrata: https://huggingface.co/collections/Beer-Gut-Boomer/pascal-factory-giant-moe-reap-and-polystrata-39b177b-6b32251f70350b9df5679f18
- Colección completa sm_61: https://huggingface.co/collections/Beer-Gut-Boomer/pascal-factory-by-beer-gut-boomer-complete-sm-61-suite-6b201cb3437f5c528d392120
- Apoyo al autor: https://buy.stripe.com/6oU28r4U30UCfmmd4G2Nq00 y https://buy.stripe.com/fZueVd3PZavceii9Su2Nq01
