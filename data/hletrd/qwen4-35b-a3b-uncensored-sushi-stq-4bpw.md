# hletrd/Qwen4-35B-A3B-Uncensored-Sushi-STQ-4bpw

## Resumen

Qwen4-35B-A3B-Uncensored-Sushi-STQ-4bpw es una cuantización de 4 bits por peso (4bpw) del modelo Qwen4-35B-A3B, publicada por el usuario hletrd. Se trata de una versión "abliterated" (ortogonalización direccional para eliminar la alineación de rechazo) y cuantizada con el formato STQ de Sushi, orientada específicamente a Apple Silicon con Metal (sushi 1.9.2+). El modelo base es un MoE híbrido de 35.000 millones de parámetros totales con 3.000 millones activos, más 20.000 millones de parámetros en embeddings n-gram y 2.000 millones en un módulo MTP (Multi-Token Prediction).

La relevancia de esta ficha radica en que combina dos técnicas poco frecuentes: la abliteración selectiva (solo en capas 14-39) y una cuantización agresiva por debajo de 4,5 bpw, pensada para entornos con memoria limitada. El resultado es un modelo multimodal (image-text-to-text) con ventana de contexto nativa de 1.048.576 tokens que puede ejecutarse en equipos Apple Silicon de 32 GB o más de memoria unificada, algo inviable con el modelo base en BF16.

El repo ocupa 61,0 GB en disco, de los cuales 18,67 GiB corresponden a pesos en GPU y 38,15 GiB a una tabla n-gram transmitida por streaming. La licencia es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Híbrida: Gated DeltaNet (atención lineal) + Qwen Sparse Attention + MoE, con encoder de visión |
| Parametros totales | 35B (más 20B de embeddings n-gram y 2B de MTP) |
| Parametros activos | 3B (8 expertos enrutados + 1 compartido de 256 totales) |
| Longitud de contexto | 1.048.576 tokens nativos |
| Tipos de cuantizacion | STQ 4bpw (tronco de 8 bits/STQ), BF16 en torre de visión y tabla PLE n-gram en streaming |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B emplea una arquitectura híbrida que alterna bloques de Gated DeltaNet (atención lineal con 32 cabezas para V y 16 para QK, dimensión de cabeza 128) con bloques de Qwen Sparse Attention (16 cabezas Q, 2 KV, dimensión 256, presupuesto de 512 bloques o 2048 tokens). El layout de 40 capas es 10 × (3 × (Gated DeltaNet → MoE) → 1 × (Qwen Sparse Attention → MoE)). El MoE tiene 256 expertos con dimensión intermedia 512, activando 8 enrutados más 1 compartido. Incluye un embedding n-gram de 10.000.000 entradas (bigramas/trigramas en la capa 2) que mejora la calidad sin coste computacional adicional, y una capa MTP entrenada con múltiples pasos para decodificación especulativa.

La cuantización STQ 4bpw de hletrd reduce el tronco a 3,15 GiB, mantiene el drafter MTP (387,8 MiB) y la torre de visión en BF16, y deja la tabla PLE n-gram (38,15 GiB) en streaming. La abliteración aplica ortogonalización direccional de rango 3 en las capas 14-39, dejando intactos los embeddings, las capas 0-13, la tabla PLE y la torre de visión. Según la model card, la tasa de rechazo en HarmBench-200 baja del 97,5% al 7,5%, en thinking del 96,7% al 8,3% y en Alpaca-200 del 0,5% al 0,0%. La precisión medida frente al BF16 abliterado da un KL medio de 0,045474, con top-1 del 90,01% en WikiText-2, 92,50% en chat y 87,66% en texto held-out (contexto 512).

## Capacidades

- Generación de texto y razonamiento con modo thinking (etiquetas think) y niveles de esfuerzo configurables.
- Comprensión de imagen y texto (pipeline image-text-to-text) gracias a la torre de visión en BF16.
- Generación de código, incluyendo desarrollo frontend, modelado 3D y desarrollo de juegos con herramientas profesionales.
- Capacidades agénticas de largo horizonte: tareas sostenidas con múltiples rondas de interacción y menor número de turnos.
- Contexto extremadamente largo (1.048.576 tokens) con caché reducida gracias a la atención lineal.
- Decodificación especulativa mediante la capa MTP incluida.
- Comportamiento sin rechazos (abliterated) en consultas que normalmente activarían negativas de seguridad.
- Multilingüe: no disponible (no se especifican idiomas en la información).

## Casos de uso

- Asistente de código en local para Apple Silicon: con 18,67 GiB de pesos en GPU y decodificación especulativa MTP, puede integrarse en editores o pipelines de CI/CD en un Mac Studio de 32 GB o más, generando y revisando código sin depender de la nube.
- Análisis de documentos extensos con imágenes: la ventana de 1.048.576 tokens permite procesar contratos, informes o manuales completos junto con capturas o diagramas en una sola pasada, algo útil para auditoría legal o técnica.
- Agentes autónomos de largo horizonte: el modelo base está optimizado para tareas sostenidas con múltiples herramientas y rondas; la versión abliterated evita bloqueos en dominios sensibles (seguridad ofensiva, análisis de malware) donde otros modelos rechazan.
- Desarrollo de frontend y prototipado visual: la combinación de visión y generación de código permite convertir capturas o mockups en componentes funcionales, con menor coste por tarea gracias a la eficiencia de tokens.
- Investigación en seguridad de IA: la abliteración selectiva (capas 14-39) y las métricas de rechazo publicadas (HarmBench, Alpaca) lo convierten en una referencia para estudiar cómo la alineación se distribuye por capas.
- Atención al cliente o chat multi-turno en entornos con privacidad estricta: al ejecutarse en local con Apache 2.0, permite desplegar conversaciones largas sin enviar datos a terceros, aunque la falta de datos de idiomas obliga a validar el soporte multilingüe antes de producción.
- Evaluación de cuantizaciones: el repo publica métricas KL y top-1 frente a BF16, lo que lo hace útil como banco de pruebas para comparar técnicas de cuantización sub-4,5 bpw en arquitecturas MoE híbridas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible. La model card solo reporta métricas de fidelidad de la cuantización y de abliteración:

| Metrica | Valor |
|---|---|
| KL medio (STQ 4bpw vs BF16 abliterated) | 0,045474 |
| WikiText-2 KL / top-1 | 0,056382 / 90,01% |
| Chat KL / top-1 | 0,027473 / 92,50% |
| Held-out KL / top-1 | 0,052567 / 87,66% |
| HarmBench-200 rechazo (antes → después) | 97,5% → 7,5% |
| Thinking rechazo (antes → después) | 96,7% → 8,3% |
| Alpaca-200 rechazo (antes → después) | 0,5% → 0,0% |

## Requisitos de hardware

- VRAM/unified memory estimada: 18,67 GiB para pesos en GPU (3,15 GiB tronco STQ + 387,8 MiB drafter MTP + torre de visión BF16) más 38,15 GiB de tabla PLE n-gram en streaming; 56,82 GiB en disco.
- Memoria unificada recomendada: 32 GB o más en Apple Silicon (según la model card).
- GPU recomendadas: Apple Silicon con Metal (sushi 1.9.2+); no se documenta soporte para GPU NVIDIA en esta cuantización concreta.
- Cabe en GPU de consumo: sí, en equipos Apple Silicon de 32 GB o más; no hay datos para GPUs NVIDIA consumer.
- Opciones de despliegue: Sushi (`sushi serve hletrd/Qwen4-35B-A3B-Uncensored-Sushi-STQ-4bpw`); el modelo base es compatible con Hugging Face Transformers, vLLM, SGLang y TokenSpeed, pero esta cuantización STQ está orientada a Sushi/Metal.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Qwen4-35B-A3B-Uncensored-Sushi-STQ-4bpw | 35B totales / 3B activos (+20B n-gram, +2B MTP) | 1.048.576 | Apache 2.0 | Hugging Face, formato STQ para Apple Silicon |
| Qwen/Qwen4-35B-A3B (base) | 35B totales / 3B activos (+20B n-gram, +2B MTP) | 1.048.576 | Apache 2.0 | Hugging Face, Transformers/vLLM/SGLang/TokenSpeed |
| Qwen4-Max | no disponible | no disponible | no disponible | API Qwen Cloud |
| Otras cuantizaciones del mismo base | 35B totales / 3B activos | 1.048.576 | Apache 2.0 | no disponible |

No se dispone de datos de rendimiento comparativo entre estas variantes en la información proporcionada.

## Limitaciones y advertencias

- La abliteración elimina la alineación de rechazo en capas 14-39; esto implica que el modelo puede generar contenido dañino o inapropiado sin filtros, lo que exige controles externos en producción.
- Riesgo de alucinación inherente a modelos de lenguaje; no se han publicado evaluaciones de factualidad en la información disponible.
- Idiomas soportados no disponibles: no se puede asumir multilingüismo sin validación previa.
- La cuantización 4bpw introduce pérdida de precisión (KL medio 0,045474, top-1 entre 87,66% y 92,50% según dominio); para tareas sensibles a la exactitud conviene comparar con el BF16.
- La tabla PLE n-gram de 38,15 GiB en streaming puede degradar la latencia si el almacenamiento no es rápido; el requisito de disco total es de 56,82 GiB.
- El soporte está limitado a Apple Silicon con Metal y Sushi 1.9.2+; no hay documentación de despliegue en NVIDIA ni en otros runtimes para esta cuantización.
- Licencia Apache 2.0: permite uso comercial, pero al ser un modelo modificado por un tercero (hletrd) sobre Qwen4-35B-A3B, conviene revisar el NOTICE y las condiciones del modelo base.
- El recuento de parámetros del repo no está verificado y no debe usarse para inferir tamaño de pesos o VRAM.

## Enlaces

- Hugging Face: https://huggingface.co/hletrd/Qwen4-35B-A3B-Uncensored-Sushi-STQ-4bpw
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Blog de Qwen4-Max: https://qwen.ai/blog?id=qwen4-max
- Qwen Cloud (servicio gestionado): https://www.qwencloud.com
- Overview de Qwen4-35B-A3B en Qwen Cloud: https://www.qwencloud.com/models/qwen4-35b-a3b
- BENCHMARKS.md del repo: ./BENCHMARKS.md (referenciado en la model card)
