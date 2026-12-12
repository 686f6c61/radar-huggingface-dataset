# Ericko83/Qwen4-35B-A3B

## Resumen

Qwen4-35B-A3B es un modelo de lenguaje causal multimodal (texto e imagen) publicado por el equipo Qwen y redistribuido en Hugging Face por el usuario Ericko83. Forma parte de la serie abierta Qwen4, construida sobre la arquitectura homónima que combina atención lineal (Gated DeltaNet) con atención dispersa (Qwen Sparse Attention) y mezcla de expertos (MoE). El modelo declara 35.000 millones de parámetros totales con 3.000 millones activos por token, a los que se suman 20.000 millones de parámetros de embeddings n-gram y 2.000 millones del módulo de predicción multi-token (MTP), lo que explica que el recuento real en safetensors ascienda a 56.823.261.843 parámetros.

La propuesta central del modelo es la eficiencia en contextos largos y en tareas agénticas de horizonte prolongado: anuncia una ventana de contexto nativa de 1.048.576 tokens, un presupuesto de atención dispersa de 2048 tokens por bloque y una huella de caché reducida gracias a la atención lineal. Está orientado a flujos de trabajo profesionales (desarrollo frontend, modelado 3D, desarrollo de videojuegos), código y razonamiento multi-paso, con soporte declarado para motores de servicio como vLLM, SGLang y TokenSpeed.

Es relevante ahora porque representa la apertura de la arquitectura Qwen4 (previamente vista en Qwen3.8-Flash-Next y en el modelo insignia Qwen4-Max) a la comunidad, con licencia Apache 2.0. No obstante, la información publicada es escasa: el repositorio no incluye resultados numéricos de benchmarks en texto, no detalla los idiomas soportados y no ofrece la model card completa (el README aparece truncado).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal híbrido: Gated DeltaNet (atención lineal) + Qwen Sparse Attention + MoE, con encoder de visión y embeddings n-gram |
| Parametros totales | 35B (LM) + 20B (embeddings n-gram) + 2B (MTP); 56.823.261.843 en safetensors |
| Parametros activos | 3B (8 expertos enrutados + 1 compartido de 256) |
| Longitud de contexto | 1.048.576 tokens (nativo) |
| Tipos de cuantizacion | no disponible (no se detallan en la información proporcionada) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (compatible con Transformers, vLLM, SGLang, TokenSpeed) |

## Arquitectura y entrenamiento

El modelo emplea un diseño híbrido de 40 capas con un patrón repetido 10 veces: tres bloques compuestos por Gated DeltaNet seguido de MoE y un bloque de Qwen Sparse Attention seguido de MoE. La dimensión oculta es 2048, con 32 cabezas de atención lineal para V y 16 para QK (dimensión de cabeza 128). La atención dispersa usa 16 cabezas de consulta y 2 de clave-valor con dimensión 256, RoPE de 64 dimensiones y un indexador MQA de 4 cabezas de consulta y 1 compartida, con un presupuesto de 512 bloques o 2048 tokens. La MoE cuenta con 256 expertos, de los que se activan 8 enrutados más 1 compartido, con dimensión intermedia de 512. Incorpora además un residual con compuertas de 4 ramas y rango de cuello de botella 256.

El vocabulario (embedding y salida LM) es de 248.320 tokens con padding. Los embeddings n-gram (bigramas y trigramas en la capa 2) suman 10 millones de entradas y, según la model card, mejoran la calidad sin coste adicional de cómputo ni memoria de acelerador. El módulo MTP consta de una capa entrenada con múltiples pasos y se actualizó el 7 de diciembre de 2026 para mejorar la velocidad de generación sin alterar los pesos principales. El modelo ha pasado por preentrenamiento y postentrenamiento, pero no se especifican el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron RLHF o DPO.

## Capacidades

- Generación de texto y razonamiento multi-paso, con modos de esfuerzo de pensamiento ("thinking") claramente separados según la model card.
- Comprensión de imágenes (pipeline image-text-to-text) mediante encoder de visión.
- Generación de código, incluido desarrollo frontend, modelado 3D y desarrollo de videojuegos con herramientas profesionales.
- Capacidades agénticas de horizonte largo: ejecución sostenida de tareas y menor número de rondas de interacción.
- Predicción multi-token (MTP) para acelerar la decodificación.
- Compatibilidad declarada con tool calling y function calling a través de la API oficial de Qwen Cloud (herramientas integradas), aunque la model card no detalla el formato exacto.
- Capacidades multilingües: no disponibles en la información proporcionada.

## Casos de uso

- Asistentes de código en producción: el modelo puede integrarse en pipelines de CI/CD para revisión de parches, generación de tests y refactorización, apoyándose en su ventana de 1M de tokens para analizar repositorios completos.
- Desarrollo frontend asistido: generación de componentes y maquetación a partir de descripciones o capturas de pantalla, aprovechando la entrada de imagen.
- Análisis de documentación extensa: resumen y extracción de información de manuales, contratos o bases de código de cientos de miles de tokens sin truncado, gracias al contexto nativo de 1.048.576 tokens.
- Agentes autónomos de tareas prolongadas: ejecución de flujos multi-paso con tool calling en entornos de automatización, donde la eficiencia de caché reduce el coste por sesión.
- Modelado 3D y prototipado de videojuegos: asistencia en la generación de scripts y activos descritos en texto o imagen dentro de herramientas profesionales.
- Atención al cliente automatizada: conversaciones multi-turno con historial largo y contexto de producto, beneficiándose de la atención lineal para mantener latencia baja.
- Procesamiento de documentos con imagen: extracción de datos de formularios, gráficos o diagramas combinando el encoder de visión con el razonamiento del LM.

## Benchmarks y rendimiento

La model card incluye una imagen con resultados de benchmarks (Terminal Bench 4.1, FrontierCode-AA 2.0, AA-Briefcase v1.1, AutomationBench-AA, APEX-Agents v1.1, Work360 y ChartoGraphy), pero los valores numéricos no están disponibles en el texto proporcionado. No se han publicado resultados numéricos de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial. Como referencia orientativa, los 56.823 millones de parámetros en safetensors ocupan aproximadamente 113,7 GB en precisión de 16 bits; con cuantización a 8 bits rondaría los 57 GB y a 4 bits unos 28 GB, aunque estas cifras son estimaciones y no datos del autor.
- GPU recomendadas: no especificadas. Por tamaño, un despliegue en FP16 requeriría múltiples GPU de数据中心 (A100 80 GB, H100 80 GB) o configuraciones multi-GPU; no se confirma compatibilidad con RTX 4090 en precisión completa.
- ¿Cabe en GPU de consumo? No disponible de forma confirmada; solo sería viable con cuantización agresiva y no hay datos oficiales al respecto.
- Opciones de despliegue: Transformers, vLLM, SGLang y TokenSpeed, según la model card. No se mencionan llama.cpp ni Ollama.
- Latencia y throughput: no disponibles; la model card afirma mejoras de velocidad por la arquitectura híbrida y el MTP, pero sin cifras.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Qwen4-35B-A3B | 35B totales / 3B activos (+20B n-gram, +2B MTP) | 1.048.576 | Apache 2.0 | Hugging Face, API Qwen Cloud |
| Qwen4-Max | no disponible | no disponible | no disponible | Blog oficial de Qwen |
| Qwen3.8-Flash-Next | no disponible | no disponible | no disponible | Citado en la model card |

No se dispone de datos de rendimiento comparativos entre estos modelos en la información proporcionada, por lo que la comparación se limita a parámetros, contexto y licencia.

## Limitaciones y advertencias

- La model card está truncada en el repositorio: faltan secciones de quickstart, plantilla de chat y detalles de tool calling.
- No se especifican los idiomas soportados ni la composición del dataset de entrenamiento, lo que impide evaluar sesgos lingüísticos.
- Riesgo de alucinación inherente a los modelos de lenguaje; no hay evaluación publicada al respecto.
- El recuento real de parámetros (56,8B) triplica los 35B nominales por los embeddings n-gram y el MTP, lo que afecta a los requisitos de memoria y puede sorprender a quien planifique el despliegue.
- No hay datos de benchmarks numéricos en texto, solo una imagen externa, lo que dificulta la verificación independiente.
- Licencia Apache 2.0 permite uso comercial, pero conviene revisar los términos de la API Qwen Cloud si se usa el servicio gestionado.
- El repositorio lo redistribuye un tercero (Ericko83) con 0 descargas y 0 likes; no es el repositorio oficial de Qwen, por lo que se recomienda verificar la procedencia de los pesos antes de usarlos en producción.

## Enlaces

- Hugging Face: https://huggingface.co/Ericko83/Qwen4-35B-A3B
- Blog Qwen4-Max: https://qwen.ai/blog?id=qwen4-max
- Qwen Cloud (modelo qwen4-35b-a3b): https://www.qwencloud.com/models/qwen4-35b-a3b
- Qwen Cloud: https://www.qwencloud.com
- SGLang: https://www.sglang.io/
- Cookbook SGLang para Qwen4-35B-A3B: https://docs.sglang.io/cookb (enlace truncado en la model card)
- Artificial Analysis: https://artificialanalysis.ai/
- Leaderboard APEX-Agents de Mercor: https://www.mercor.com/apex/apex-agents-leaderboard/
