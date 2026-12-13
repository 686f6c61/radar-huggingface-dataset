# Alankinghidden/Qwen4-35B-A3B

## Resumen

Qwen4-35B-A3B es un modelo de lenguaje causal con codificador de visión publicado por Alankinghidden en Hugging Face bajo licencia Apache 2.0. Según la model card, forma parte de la serie abierta Qwen4 y emplea la arquitectura Qwen4, basada en una combinación híbrida de atención lineal (Gated DeltaNet) y atención dispersa (Qwen Sparse Attention), con mezcla de expertos (MoE) y embeddings de n-gramas. El modelo está diseñado para inferencia eficiente en despliegues locales y autoalojados, con una ventana de contexto nativa de 1.048.576 tokens.

La model card declara 35B de parámetros con 3B activados, más 20B de embeddings de n-gramas y 2B del módulo de predicción multi-token (MTP). Sin embargo, el recuento real de parámetros en los archivos safetensors asciende a 56.823.261.843 (aproximadamente 56,8B), lo que incluye los componentes adicionales y debe tenerse en cuenta al planificar el hardware. El repositorio ocupa 113,7 GB.

El modelo resuelve tareas de razonamiento de largo horizonte, agentes, generación de código y comprensión de imágenes, con especial énfasis en flujos de trabajo profesionales sostenidos y eficiencia de tokens. Es relevante porque combina contexto de un millón de tokens con una arquitectura de atención que reduce la huella de caché, algo poco habitual en modelos de este tamaño. No obstante, el repositorio no registra descargas ni interacciones y no se dispone de información verificable sobre su procedencia más allá de la model card.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal con codificador de visión; híbrido de Gated DeltaNet (atención lineal) y Qwen Sparse Attention, con MoE, embeddings de n-gramas, residual con compuerta y módulo MTP |
| Parametros totales | 35B declarados en la model card (3B activados) + 20B de embeddings de n-gramas + 2B de MTP; 56.823.261.843 según safetensors |
| Parametros activos | 3B (8 expertos enrutados + 1 compartido de 256) |
| Longitud de contexto | 1.048.576 tokens nativos |
| Tipos de cuantizacion | No disponible (la model card no detalla cuantizaciones publicadas) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (compatible con Transformers, vLLM, SGLang y TokenSpeed) |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura Qwen4, que intercala bloques de Gated DeltaNet y de Qwen Sparse Attention en un diseño de 40 capas con distribución 10 × (3 × (Gated DeltaNet → MoE) → 1 × (Qwen Sparse Attention → MoE)). La dimensión oculta es de 2048, con 32 cabezas de atención lineal para V y 16 para QK (dimensión 128) en Gated DeltaNet, y 16 cabezas de consulta y 2 de clave-valor (dimensión 256, RoPE de 64) en la atención dispersa. Esta última incorpora un indexador MQA con 4 cabezas de consulta y 1 cabeza de clave compartida, con un presupuesto de 512 bloques o 2048 tokens.

La capa MoE contiene 256 expertos con 8 enrutados más 1 compartido activados por token, y dimensión intermedia de 512. Se añaden embeddings de n-gramas (10 millones de bigramas y trigramas en la capa 2), un residual con compuerta de 4 ramas y rango de cuello de botella 256, y un módulo MTP de una capa entrenado con múltiples pasos. La model card indica que el módulo MTP se actualizó el 7 de diciembre de 2026 para mejorar la velocidad de generación sin alterar los pesos principales. No se especifican el volumen de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO; la model card solo menciona las etapas de preentrenamiento y postentrenamiento.

## Capacidades

- Generación de texto y razonamiento de largo horizonte, con énfasis declarado en tareas sostenidas de conocimiento profesional.
- Comprensión de imágenes mediante codificador de visión (pipeline image-text-to-text).
- Generación de código, incluidos desarrollos de frontend, modelado 3D y desarrollo de videojuegos con herramientas profesionales.
- Modo de pensamiento con niveles de esfuerzo diferenciados y thinking más conciso según la model card.
- Predicción multi-token (MTP) para acelerar la generación.
- Compatibilidad declarada con tool calling y herramientas integradas en el servicio Qwen Cloud (no detallado para los pesos abiertos).
- Capacidades agénticas de múltiples pasos y ejecución de tareas de largo plazo.
- Soporte multilingüe: no disponible en la información proporcionada.

## Casos de uso

- Agentes autónomos de largo horizonte: la ventana de 1.048.576 tokens y la atención dispersa permiten mantener el estado de tareas prolongadas con múltiples pasos e interacciones sin truncar el contexto.
- Automatización de flujos de trabajo profesionales: la model card orienta el modelo a tareas de conocimiento sostenidas; se usaría como asistente que encadena subtareas con herramientas externas.
- Generación de código en producción: integrable en pipelines de CI/CD mediante vLLM o SGLang, con soporte declarado de tool calling para consultar repositorios, ejecutar tests y aplicar parches.
- Desarrollo de frontend y prototipado visual: al combinar visión y generación de código, puede convertir capturas o maquetas en componentes de interfaz.
- Análisis de documentos extensos con imágenes: informes, planos o capturas de pantalla que superan el millón de tokens se procesan en una sola pasada gracias al contexto nativo.
- Modelado 3D y desarrollo de videojuegos: la model card menciona explícitamente estos dominios con software y herramientas profesionales, útil para generar scripts y assets descriptivos.
- Asistencia en investigación: lectura y resumen de corpus largos con referencias visuales, manteniendo coherencia entre secciones distantes del documento.

## Benchmarks y rendimiento

La model card incluye una imagen de resultados (`score.png`) y cita fuentes externas (Artificial Analysis, Mercor, Work360 y ChartoGraphy), pero no reproduce los valores numéricos en texto. No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial; como referencia, los pesos en safetensors ocupan 113,7 GB, por lo que en precisión completa se requiere al menos ese espacio más la caché.
- Cuantización: la model card no publica versiones GGUF ni cuantizadas; con cuantización de 4 bits el peso podría reducirse aproximadamente a 30-35 GB, pero es una estimación, no un dato del autor.
- GPU recomendadas: para precisión completa, múltiples A100 80 GB o H100 80 GB; para cuantización agresiva, posible en una RTX 4090 de 24 GB solo si se publican pesos adecuados, lo cual no está confirmado.
- Despliegue: Transformers, vLLM, SGLang y TokenSpeed según la model card; llama.cpp y Ollama no se mencionan.
- Latencia y throughput: no disponibles; la model card afirma mejoras de velocidad con la actualización del módulo MTP, sin cifras.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Qwen4-35B-A3B | 35B declarados (3B activos) + 20B n-gram + 2B MTP; 56,8B en safetensors | 1.048.576 | Apache 2.0 | Hugging Face, sin descargas registradas |
| Qwen4-Max | No disponible | No disponible | No disponible | Servicio Qwen (referenciado en la model card) |
| Qwen3.8-Flash-Next | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos de rendimiento comparables para establecer una comparación cuantitativa con alternativas de la misma categoría.

## Limitaciones y advertencias

- El repositorio no registra descargas ni interacciones, y el autor (Alankinghidden) no coincide con el organigrama oficial de Qwen; la procedencia de los pesos no está verificada.
- Existe una discrepancia entre los 35B declarados y los 56,8B reales en safetensors, lo que afecta a la planificación de memoria y al rendimiento esperado.
- No se detallan los datos de entrenamiento, los idiomas soportados ni los procesos de alineación, lo que impide evaluar sesgos conocidos.
- Riesgo de alucinación inherente a los modelos generativos; no hay evaluaciones publicadas en la información disponible.
- La licencia Apache 2.0 permite uso comercial, pero la ausencia de documentación sobre el origen de los datos impide confirmar el cumplimiento de derechos de terceros.
- Las capacidades de tool calling y herramientas integradas se describen para el servicio Qwen Cloud; no está claro que estén disponibles en los pesos abiertos.
- Las referencias a benchmarks remiten a imágenes y fuentes externas no verificables en el texto de la model card.

## Enlaces

- Hugging Face: https://huggingface.co/Alankinghidden/Qwen4-35B-A3B
- Qwen4-Max (blog): https://qwen.ai/blog?id=qwen4-max
- Qwen Cloud: https://www.qwencloud.com
- Qwen4-35B-A3B en Qwen Cloud: https://www.qwencloud.com/models/qwen4-35b-a3b
- SGLang: https://www.sglang.io/
- Cookbook de SGLang para Qwen4-35B-A3B: https://docs.sglang.io/cookb
- Artificial Analysis: https://artificialanalysis.ai/
- Leaderboard APEX-Agents de Mercor: https://www.mercor.com/apex/apex-agents-leaderboard/
