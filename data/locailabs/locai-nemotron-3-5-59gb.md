# locailabs/Locai-Nemotron-3.5-59GB

## Resumen

Locai-Nemotron-3.5-59GB es una versión comprimida del modelo multimodal NVIDIA Nemotron 3.5 Super VL 120B-A12B, desarrollada por Locai Labs mediante su algoritmo propietario de compresión SPACE. Se trata de un modelo de arquitectura Mixture-of-Experts (MoE) que acepta texto e imagen como entrada y genera texto, con 93.000 millones de parámetros totales y 12.000 millones activos por token. La compresión elimina el 25% de los expertos y cuantiza los pesos a NVFP4 (coma flotante de 4 bits), reduciendo el checkpoint de 75,0 GB a 58,7 GB.

El modelo está optimizado para ejecutarse en una única GPU NVIDIA RTX Pro 6000 de 96 GB, que alimenta la gama de ordenadores de IA Locai 1. Su relevancia radica en que mantiene el 99% del rendimiento del modelo base en tareas agénticas, de programación, de contexto largo y de seguimiento de instrucciones, mientras reduce el tamaño un 22% y permite servir hasta 60 agentes de programación concurrentes en una sola GPU. El compromiso principal es una pérdida notable de conocimiento cerrado (sin herramientas), que el autor recomienda compensar con búsqueda web.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE) multimodal, tipo nemotron_h_omni |
| Parametros totales | 93B (120B en el modelo base, tras podar el 25% de los expertos) |
| Parametros activos | 12B por token |
| Longitud de contexto | 1M tokens |
| Tipos de cuantizacion | NVFP4 (4 bits, coma flotante); el repo se etiqueta como 8-bit y modelopt_mixed |
| Idiomas soportados | Ingles (en) |
| Licencia | OpenMDW-1.1 |
| Formato de pesos | safetensors (libreria transformers, custom_code) |

## Arquitectura y entrenamiento

El modelo parte de NVIDIA Nemotron 3.5 Super VL 120B-A12B, una arquitectura MoE multimodal con capacidad de entrada de texto e imagen. Locai Labs aplica su algoritmo SPACE, que poda el 25% de los expertos manteniendo los 12B parámetros activos por token, y cuantiza el resultado a NVFP4. El checkpoint final ocupa 58,7 GB e incluye una cabeza MTP (multi-token prediction) para decodificación especulativa.

La compresión se dirige deliberadamente al conocimiento cerrado (hechos enciclopédicos memorizados durante el preentrenamiento) en lugar de a las capacidades agénticas y de programación. No se proporcionan datos sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo fases de RLHF o DPO en la información disponible. El modelo está pensado para despliegue con vLLM y se distribuye con código personalizado para transformers.

## Capacidades

- Generación de texto e imágenes como entrada (image-text-to-text), con salida de texto.
- Razonamiento y modo de pensamiento (thinking on en las evaluaciones).
- Programación y tareas de ingeniería de software (SWE-bench, LiveCodeBench).
- Capacidades agénticas y de múltiples pasos, con soporte de herramientas.
- Búsqueda web y lectura de páginas como herramienta externa.
- Contexto largo de hasta 1M tokens, con buen rendimiento en tareas de contexto largo (AA-LCR).
- Seguimiento de instrucciones (IFBench).
- Decodificación especulativa mediante cabeza MTP incluida.
- Capacidades multilingües limitadas al inglés.

## Casos de uso

- Agentes de programación concurrentes: el modelo puede servir hasta 60 agentes de programación simultáneos en una sola RTX Pro 6000 con Locai OS, gracias a su tamaño reducido y a la cuantización NVFP4, lo que lo hace adecuado para entornos de desarrollo multiagente.
- Asistentes de ingeniería de software en producción: con 68,9% en SWE-bench Verified y soporte de tool calling, puede integrarse en pipelines de CI/CD para revisión de código, generación de parches y resolución de incidencias.
- Atención al cliente con contexto largo: su ventana de 1M tokens permite gestionar conversaciones multi-turno con historiales extensos y documentos adjuntos.
- Búsqueda y respuesta aumentada (RAG) con herramientas: aunque el conocimiento cerrado es limitado, con búsqueda web alcanza paridad con el modelo base en QA de dominio abierto (75,4%), lo que lo hace adecuado para asistentes que consultan fuentes externas.
- Análisis de documentos e imágenes: al aceptar imagen y texto, puede usarse para extracción de información de capturas, diagramas o documentos escaneados en flujos de trabajo automatizados.
- Despliegue en hardware de borde o estaciones de trabajo: su tamaño de 58,7 GB cabe en una única GPU de 96 GB, lo que permite ejecutarlo en ordenadores de IA Locai 1 sin infraestructura de servidor.
- Evaluación de instrucciones complejas: con 69,6 en IFBench, es adecuado para tareas de seguimiento de instrucciones detalladas en entornos controlados.

## Benchmarks y rendimiento

| Benchmark | Locai-Nemotron-3.5-59GB | Nemotron 3.5 Super 120B NVFP4 |
|---|---|---|
| IFBench (avg@8) | 69,6 | 71,7 |
| APEX Shortlist (avg@16) | 88,2 | 88,4 |
| AA-LCR v1.1 (avg@16) | 67,4 | 69,1 |
| LiveCodeBench v6 (avg@3) | 87,1 | 86,9 |
| SWE-bench Verified (avg@3) | 68,9 | 70,1 |
| Open-domain QA (con búsqueda) | 75,4 | 76,7 |
| HLE-Diamond (con búsqueda) | 33,2 | 33,5 |
| AA-Omniscience (con búsqueda) | 61,2 | 60,9 |
| Open-domain QA (sin búsqueda) | 40,6 | 64,5 |
| HLE-Diamond (sin búsqueda) | 10,7 | 11,4 |
| AA-Omniscience (sin búsqueda) | 16,3 | 22,4 |
| SimpleQA-Verified | 4,1 | 21,6 |
| MMLU-Pro | 82,6 | 86,3 |

La recuperación media de puntuación en el conjunto de preservación es del 99% (mediana 99%), con un aumento medio de verbosidad del 8% (mediana 10%). Las evaluaciones se realizaron con NVIDIA NeMo Gym v0.7.0 y vLLM 0.30 sobre pesos NVFP4, temperatura 1,0, top_p 0,95 y modo de pensamiento activado.

## Requisitos de hardware

- VRAM estimada para inferencia: el checkpoint ocupa 58,7 GB en NVFP4; se necesita espacio adicional para la caché de contexto, por lo que una GPU de 96 GB es el objetivo recomendado.
- GPU recomendadas: NVIDIA RTX Pro 6000 (96 GB), que es el hardware para el que está optimizado el modelo.
- Cabe en GPU de consumo: no se dispone de datos sobre ejecución en GPUs de consumo; el tamaño de 58,7 GB supera la VRAM de las RTX 4090 (24 GB) y similares.
- Opciones de despliegue: vLLM (0.30 o superior), transformers con código personalizado; el modelo está etiquetado como compatible con endpoints.
- Latencia y throughput: en cargas agénticas de programación (prompts de 70-80K tokens), con Locai OS sirve hasta 60 agentes concurrentes en una RTX Pro 6000; con vLLM estándar y la receta de NVIDIA, el modelo base colapsa a 20 agentes y Locai-Nemotron-3.5-59GB a 30. No se proporcionan cifras absolutas de latencia o throughput.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Locai-Nemotron-3.5-59GB | 93B totales, 12B activos | 1M | 99% del base en tareas agénticas; conocimiento cerrado reducido | OpenMDW-1.1 | Hugging Face |
| NVIDIA Nemotron 3.5 Super VL 120B-A12B NVFP4 | 120B totales, 12B activos | 1M | Referencia completa | OpenMDW-1.1 | Hugging Face |
| Otros modelos MoE de ~100B | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos sobre otros modelos comparables de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- Pérdida significativa de conocimiento cerrado: SimpleQA-Verified cae de 21,6% a 4,1%, y MMLU-Pro de 86,3 a 82,6; el modelo no es fiable para recuperación de hechos sin herramientas externas.
- Riesgo de alucinación elevado en preguntas factuales sin búsqueda, dado el deterioro del conocimiento memorizado.
- Soporte multilingüe limitado al inglés.
- Licencia OpenMDW-1.1: es necesario revisar sus términos para uso comercial y redistribución.
- El algoritmo de compresión SPACE es propietario de Locai Labs; la reproducibilidad de la compresión no está garantizada.
- El modelo está optimizado para hardware específico (RTX Pro 6000 y Locai OS); el rendimiento en otras configuraciones puede diferir.
- La verbosidad aumenta un 8-10% respecto al modelo base, lo que puede afectar a costes de inferencia.
- El modelo base es de NVIDIA y la versión comprimida es un derivado no oficial; posibles diferencias de soporte y mantenimiento.

## Enlaces

- Hugging Face: https://huggingface.co/locailabs/Locai-Nemotron-3.5-59GB
- Modelo base: https://huggingface.co/nvidia/NVIDIA-Nemotron-3.5-Super-VL-120B-A12B-NVFP4
- Licencia OpenMDW-1.1: https://openmdw.ai/license/1-1/
- Locai 1: https://locailabs.com/locai-1
- DeepResearcher: https://github.com/GAIR-NLP/DeepResearcher
