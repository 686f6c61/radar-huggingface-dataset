# Ikjotsingh27/Qwen4-35B-A3B

## Resumen

Qwen4-35B-A3B es un modelo de lenguaje causal multimodal (texto e imagen) publicado bajo la serie Qwen4 de Alibaba. Se distribuye en el repositorio de Hugging Face del usuario Ikjotsingh27 con licencia Apache 2.0 y formato nativo de Transformers. El modelo combina una arquitectura híbrida de atención lineal y atención dispersa (Qwen Sparse Attention) con un Mixture of Experts de 256 expertos, del que se activan 8 enrutados más 1 compartido por token. Según la model card, el modelo declara 35B de parámetros con 3B activos, a los que se suman 20B de embeddings n-gram y 2B del módulo de predicción multi-token (MTP); el recuento real de pesos en safetensors asciende a 56.823.261.843 parámetros.

La propuesta central es la eficiencia en secuencias largas: la combinación de Gated DeltaNet (atención lineal) con Qwen Sparse Attention reduce el coste de caché y permite una ventana de contexto nativa de 1.048.576 tokens. El modelo está orientado a cargas de trabajo agénticas de horizonte largo, generación de código para entregables visuales y tareas profesionales sostenidas, y se presenta como compatible con motores de servicio como vLLM, SGLang y TokenSpeed.

El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y su tamaño total es de 113,7 GB. La model card no especifica los idiomas soportados ni publica cifras numéricas de benchmarks en texto (solo una imagen externa), por lo que varios apartados de esta ficha quedan marcados como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal híbrido: Gated DeltaNet (atención lineal) + Qwen Sparse Attention + MoE, con encoder de visión y MTP |
| Parametros totales | 56.823.261.843 (pesos reales en safetensors); la model card declara 35B del LM + 20B de embeddings n-gram + 2B de MTP |
| Parametros activos | 3B (8 expertos enrutados + 1 compartido de 256) |
| Longitud de contexto | 1.048.576 tokens (nativo) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (Transformers); compatible con vLLM, SGLang y TokenSpeed |

## Arquitectura y entrenamiento

El modelo emplea un layout de 40 capas organizado como 10 bloques de la forma 3 × (Gated DeltaNet → MoE) → 1 × (Qwen Sparse Attention → MoE). La dimensión oculta es 2048. Gated DeltaNet usa 32 cabezas de atención lineal para V y 16 para QK, con dimensión de cabeza 128. Qwen Sparse Attention usa 16 cabezas para Q y 2 para KV, dimensión de cabeza 256, RoPE de dimensión 64 y un indexador MQA con 4 cabezas de consulta y 1 cabeza de clave compartida de dimensión 128; el presupuesto de atención dispersa es de 512 bloques o 2048 tokens. El MoE cuenta con 256 expertos de dimensión intermedia 512. El bloque de residual con compuerta tiene 4 ramas y rango de cuello de botella 256. Los embeddings de token y la salida LM tienen 248.320 entradas (con padding), y los embeddings n-gram (bigramas y trigramas en la capa 2) alcanzan 10.000.000 de entradas.

El entrenamiento consta de preentrenamiento y postentrenamiento, e incluye un módulo MTP de 1 capa entrenado con múltiples pasos, actualizado el 2026/12/07 para mejorar la velocidad de generación sin cambiar los pesos principales. La model card no detalla el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron RLHF o DPO. La innovación destacada es la combinación de atención lineal con atención dispersa para reducir la huella de caché en contextos de un millón de tokens, junto con los embeddings n-gram, que según el autor mejoran la calidad sin coste adicional de cómputo ni memoria de acelerador.

## Capacidades

- Generación de texto y razonamiento de horizonte largo, con modos de esfuerzo de pensamiento más concisos y mejor separados entre niveles según la model card.
- Procesamiento de imagen y texto (pipeline image-text-to-text) mediante encoder de visión.
- Capacidades agénticas de múltiples pasos orientadas a tareas sostenidas y flujos de trabajo profesionales.
- Generación de código, incluido código para entregables visuales y creativos: desarrollo frontend, modelado 3D y desarrollo de videojuegos con herramientas profesionales.
- Soporte de contexto extremo de 1.048.576 tokens para documentos y conversaciones muy largas.
- Predicción multi-token (MTP) para acelerar la generación.
- Compatibilidad con tool calling y function calling: la model card menciona herramientas integradas oficiales en el servicio Qwen Cloud, aunque no detalla el protocolo exacto en el repositorio.
- Capacidades multilingües: no disponible (la model card no enumera idiomas).

## Casos de uso

- Análisis de repositorios completos: con 1.048.576 tokens de contexto, el modelo puede ingerir un monorepo mediano y responder preguntas de arquitectura o refactorización sin trocear el código.
- Agentes de automatización de oficina: ejecución de flujos de trabajo de varios pasos (lectura de documentos, extracción de datos, generación de informes) aprovechando el modo agéntico y el contexto largo para mantener el estado entre pasos.
- Desarrollo frontend asistido: generación de componentes y maquetación a partir de capturas o wireframes, gracias al encoder de visión y a la capacidad de código para entregables visuales.
- Atención al cliente con historial extenso: conversaciones multi-turno con contexto de cientos de miles de tokens que permiten conservar el historial completo del cliente y la documentación de producto en la misma ventana.
- Procesamiento de documentos legales o financieros: resumen y extracción de cláusulas sobre contratos de cientos de páginas en una sola pasada, con menor coste de caché por la atención híbrida.
- Modelado 3D y prototipado de videojuegos: generación de scripts y assets descriptivos integrados en herramientas profesionales, un escenario que la model card señala explícitamente.
- Despliegue autoalojado en producción: servicio mediante vLLM, SGLang o TokenSpeed con pesos safetensors, adecuado para equipos que necesitan control de datos y no quieren depender de la API de Qwen Cloud.

## Benchmarks y rendimiento

La model card incluye únicamente una imagen externa con resultados y referencias a evaluaciones de terceros (Terminal Bench 4.1, FrontierCode-AA 2.0, AA-Briefcase v1.1 y AutomationBench-AA de Artificial Analysis; APEX-Agents v1.1 de Mercor; y los benchmarks propios Work360 y ChartoGraphy). No se proporcionan cifras numéricas en texto.

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial. Como referencia de orden de magnitud, los 56.823.261.843 parámetros en safetensors ocupan unos 113,7 GB en precisión de 16 bits; en cuantización de 4 bits el peso se reduciría aproximadamente a 28-30 GB, pero el autor no publica cuantizaciones ni cifras verificadas.
- GPU recomendadas: no disponible en la model card. Por tamaño, un despliegue en BF16 requiere múltiples aceleradores de clase A100/H100; no se especifica el número.
- Cabe en GPU de consumo: no confirmado. Solo sería viable con cuantización agresiva y offloading, y el autor no ofrece esos artefactos.
- Opciones de despliegue: Transformers, vLLM, SGLang y TokenSpeed, según la model card; también se menciona el servicio gestionado Qwen Cloud con el nombre de modelo `qwen4-35b-a3b`.
- Latencia y throughput: no disponibles. La model card afirma mejoras de velocidad con la actualización del módulo MTP y una reducción drástica de la huella de caché, pero sin cifras.

## Comparativa con modelos similares

No se dispone de datos de rendimiento verificables de este modelo ni de alternativas comparables en la información proporcionada, por lo que la comparación cuantitativa queda como no disponible. A modo de referencia estructural:

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Qwen4-35B-A3B | 35B declarados / 56,8B reales, 3B activos | 1.048.576 | Apache 2.0 | Hugging Face, vLLM, SGLang, TokenSpeed |
| Alternativas de la misma categoria | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- El repositorio pertenece a un usuario individual (Ikjotsingh27) y no a la organización oficial de Qwen; conviene verificar la procedencia de los pesos antes de usarlos en producción.
- El recuento real de parámetros (56,8B) difiere del nombre comercial (35B), que excluye los embeddings n-gram y el módulo MTP; esto afecta al cálculo de memoria y al dimensionamiento de infraestructura.
- La model card no documenta sesgos conocidos, composición del dataset ni procesos de alineación (RLHF/DPO), lo que dificulta evaluar riesgos de sesgo y de alucinación.
- No se especifican los idiomas soportados; el rendimiento fuera de inglés y chino es incierto.
- Las cifras de benchmarks solo están disponibles como imagen externa y referencias a leaderboards de terceros, sin valores numéricos verificables en el repositorio.
- La licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantías ni documentación de evaluación de seguridad.
- El contexto de un millón de tokens es nativo según el autor, pero no se documentan degradaciones de calidad en longitudes extremas.
- No hay cuantizaciones publicadas (GGUF, AWQ, GPTQ), lo que limita el despliegue en hardware de consumo.
- El repositorio muestra 0 descargas y 0 likes, sin evidencia de validación por parte de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Ikjotsingh27/Qwen4-35B-A3B
- Servicio Qwen Cloud del modelo: https://www.qwencloud.com/models/qwen4-35b-a3b
- Blog de Qwen4-Max: https://qwen.ai/blog?id=qwen4-max
- SGLang: https://www.sglang.io/
- Cookbook de SGLang para Qwen4-35B-A3B: https://docs.sglang.io/cookb
- Artificial Analysis: https://artificialanalysis.ai/
- Leaderboard APEX-Agents de Mercor: https://www.mercor.com/apex/apex-agents-leaderboard/
- Imagen de benchmarks: https://qianwen-res.oss-cn-beijing.aliyuncs.com/qwen4-35ba3b/score.png
