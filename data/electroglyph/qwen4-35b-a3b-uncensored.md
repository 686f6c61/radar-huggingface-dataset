# electroglyph/Qwen4-35B-A3B-uncensored

## Resumen

Qwen4-35B-A3B-uncensored es una variante "decensored" (también etiquetada como abliterated o heretic) del modelo multimodal Qwen4-35B-A3B desarrollado por el equipo Qwen de Alibaba. La modificación la firma el usuario electroglyph mediante la herramienta Heretic v2.2.0.dev0, que aplica una intervención sobre los pesos (denominada ARA, informada por LiberShift) en las capas 20 a 31 para reducir la tasa de rechazos ante peticiones que el modelo original declinaría. El resultado es un modelo que conserva la arquitectura y capacidades del original pero con menor alineación de seguridad.

El modelo base emplea una arquitectura híbrida de atención lineal (Gated DeltaNet) y atención dispersa (Qwen Sparse Attention) combinada con un Mixture of Experts de 256 expertos (8 enrutados + 1 compartido activos). Declara 35B de parámetros activos de 3B, más 20B de embeddings n-gram y 2B de MTP, con una ventana de contexto nativa de 1.048.576 tokens y codificador de visión, por lo que es un modelo image-text-to-text.

Es relevante para quienes necesitan desplegar localmente un modelo multimodal de contexto ultralargo con inferencia eficiente (solo 3B activos) y sin las restricciones de rechazo del modelo alineado, aunque con las salvedades de seguridad y licencia que se detallan más abajo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Causal LM con codificador de visión; híbrido Gated DeltaNet (atención lineal) + Qwen Sparse Attention + MoE |
| Parametros totales | 56.823.261.843 (según safetensors); el autor declara 35B + 20B n-gram embedding + 2B MTP |
| Parametros activos | 3B (8 expertos enrutados + 1 compartido de 256) |
| Longitud de contexto | 1.048.576 tokens nativos |
| Tipos de cuantizacion | no disponible (el repo solo publica safetensors en bf16/fp; no se listan GGUF ni AWQ) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (transformers) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B se apoya en un layout de 40 capas con patrón 10 × (3 × (Gated DeltaNet → MoE) → 1 × (Qwen Sparse Attention → MoE)). La atención lineal Gated DeltaNet usa 32 cabezas para V y 16 para QK con dimensión de cabeza 128; la atención dispersa usa 16 cabezas Q y 2 KV con dimensión 256, RoPE de 64 dimensiones y un indexador MQA (4 cabezas Q, 1 KV) con presupuesto de 512 bloques o 2048 tokens. El MoE tiene 256 expertos con dimensión intermedia 512, más un residual con puerta de 4 ramas y rango de cuello de botella 256. Incluye una capa MTP entrenada con múltiples pasos, útil para decodificación especulativa. La dimensión oculta es 2048 y el vocabulario 248.320.

El entrenamiento del base combina preentrenamiento y postentrenamiento (el autor no detalla número de tokens ni composición del dataset). La variante uncensored no reentrena: aplica una intervención ARA sobre las capas 20–31 con parámetros concretos (gamma 0.5377, lambda_preserve 0.5713, top_atom_fraction 0.1377, steer_weight 0.0001, overcorrect_weight 1.0043, neighbor_count 11). El autor indica que el proceso es reproducible y publica los parámetros en el directorio `reproduce`. Según su verificación manual, el clasificador falló y el resultado es una decensura "ligera": los rechazos pasan de 11/11 a 6/11, con divergencia KL de 0,0173 respecto al original.

## Capacidades

- Generación de texto y razonamiento multi-turno con ventana de 1M tokens.
- Procesamiento de imagen y texto (pipeline image-text-to-text) mediante codificador de visión.
- Generación de código, incluido desarrollo frontend, modelado 3D y desarrollo de videojuegos según la model card del base.
- Capacidades agénticas de largo horizonte (tareas sostenidas, uso de herramientas y razonamiento multi-paso).
- Modo de pensamiento con niveles de esfuerzo separados (thinking mode), según la documentación del base.
- Menor tasa de rechazo que el modelo alineado: 6/11 frente a 11/11 en la prueba del clasificador del autor.
- Soporte de tool calling / function calling: no confirmado explícitamente en la información disponible.
- Capacidades multilingües: no disponibles.

## Casos de uso

- Asistentes de documentación técnica con contexto masivo: ingestión de repositorios completos o manuales de cientos de miles de tokens en una sola pasada gracias a la ventana de 1M, sin troceado agresivo.
- Análisis de imágenes en flujos de trabajo: extracción de información de capturas, diagramas o interfaces y generación de descripciones o código a partir de ellas, aprovechando el codificador de visión.
- Generación de código en producción: el base está orientado a frontend y herramientas de desarrollo; esta variante puede integrarse en pipelines donde se requiera menor filtrado de contenido, con validación humana obligatoria.
- Agentes autónomos de tareas largas: ejecución de flujos multi-paso con muchas interacciones, donde los 3B activos reducen coste por token frente a modelos densos equivalentes.
- Investigación sobre alineación y seguridad: estudio de cómo una intervención ARA en capas concretas afecta a la tasa de rechazos y a la calidad general (KL de 0,0173), con parámetros reproducibles.
- Procesamiento de corpus legales o científicos extensos: resumen y extracción de entidades sobre documentos de gran longitud, con la salvedad de que el modelo no está alineado y puede producir contenido sensible.
- Despliegue autoalojado con vLLM, SGLang o TokenSpeed, según indica la model card del base, para entornos que exigen control total de datos.

## Benchmarks y rendimiento

La model card del base incluye una imagen de resultados (Terminal Bench 4.1, FrontierCode-AA 2.0, AA-Briefcase v1.1, AutomationBench-AA, APEX-Agents v1.1) sin cifras textuales. No se han publicado resultados numéricos de benchmarks en la información disponible.

| Métrica | Este modelo | Modelo original |
|---|---|---|
| Rechazos (clasificador) | 6/11 | 11/11 |
| Divergencia KL | 0,0173 | 0 (por definición) |

## Requisitos de hardware

- VRAM estimada para inferencia: el repo pesa 133,2 GB en safetensors; en bf16 requiere aproximadamente 114 GB solo de pesos, más caché KV y activaciones. Con cuantización a 8 bits bajaría a unos 57 GB y a 4 bits a unos 29 GB, aunque el autor no publica versiones cuantizadas.
- GPU recomendadas: para bf16, múltiples A100 80 GB o H100 80 GB (2–4 unidades). El contexto de 1M exige planificación cuidadosa de memoria aunque la atención lineal y dispersa reducen la caché.
- Cabe en GPU de consumo: no en bf16. Con cuantización agresiva (4 bits) podría encajar en una RTX 4090 de 24 GB solo si se dispone de GGUF, que no se publica; en la práctica no es viable sin cuantizar.
- Opciones de despliegue: Transformers, vLLM, SGLang y TokenSpeed, según la model card del base.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Activos | Contexto | Licencia | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-uncensored | 56,8B (safetensors) | 3B | 1M | Apache 2.0 | Variante decensored, 902 descargas |
| Qwen/Qwen4-35B-A3B | 35B + 22B auxiliares | 3B | 1M | Apache 2.0 | Original alineado, referencia de calidad |
| Alternativas de mismo tamaño | no disponible | no disponible | no disponible | no disponible | No se dispone de datos en la información proporcionada |

## Limitaciones y advertencias

- La decensura es parcial: el autor reconoce que el clasificador falló y que sigue rechazando 6 de 11 peticiones; no es un modelo plenamente sin filtros.
- Riesgo elevado de generar contenido sensible, ofensivo o dañino, al haberse reducido la alineación de seguridad.
- Riesgo de alucinación inherente al modelo base; no hay evaluación específica publicada para la variante.
- No se documentan idiomas soportados ni cobertura multilingüe.
- Licencia Apache 2.0 permite uso comercial, pero el despliegue de contenido sin filtrar puede incumplir normativas locales o políticas de plataforma.
- El repo de 133,2 GB y la ausencia de cuantizaciones oficiales dificultan el despliegue en hardware modesto.
- No hay datos de benchmarks numéricos ni de latencia/throughput; la evaluación de calidad queda pendiente de validación propia.
- La intervención ARA sobre capas 20–31 puede degradar capacidades no medidas (KL de 0,0173 sugiere cambios moderados, pero no se detalla su impacto por tarea).

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/electroglyph/Qwen4-35B-A3B-uncensored
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Heretic: https://heretic-project.org
- Blog Qwen4-Max: https://qwen.ai/blog?id=qwen4-max
- Qwen Cloud (servicio oficial): https://www.qwencloud.com
- Ficha Qwen4-35B-A3B en Qwen Cloud: https://www.qwencloud.com/models/qwen4-35b-a3b
- Resultados de benchmarks (imagen): https://qianwen-res.oss-cn-beijing.aliyuncs.com/qwen4-35ba3b/score.png
- Artificial Analysis: https://artificialanalysis.ai/
