# Luminous-Labs/Vexis-Sigma

## Resumen

Vexis-Sigma es un modelo multimodal de tipo image-text-to-text publicado por Luminous-Labs en Hugging Face bajo licencia Apache 2.0. El repositorio, de 123 GB, se distribuye en formato Transformers y es compatible con endpoints estándar. La model card del autor identifica el modelo internamente como Qwen4-35B-A3B, lo que sugiere que se trata de una redistribución o empaquetado de los pesos de la familia Qwen4 con arquitectura híbrida de atención lineal y atención dispersa.

El modelo emplea una arquitectura causal con codificador de visión, compuesta por 40 capas que combinan Gated DeltaNet (atención lineal) y Qwen Sparse Attention, junto con una capa MoE de 256 expertos (8 enrutados más 1 compartido por token). Los 35.000 millones de parámetros totales activan solo 3.000 millones por token, a los que se suman 20.000 millones de parámetros de embedding n-gram y 2.000 millones del módulo de predicción multi-token (MTP). El contexto nativo alcanza 1.048.576 tokens.

La relevancia del modelo radica en su eficiencia para despliegue local y autoalojado: al activar solo 3B de parámetros, el coste de inferencia es bajo pese al tamaño total, y la ventana de contexto de un millón de tokens lo sitúa en la categoría de modelos preparados para tareas agénticas de largo horizonte, generación de código visual y flujos de trabajo profesionales sostenidos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Causal LM con codificador de visión; híbrido Gated DeltaNet (atención lineal) + Qwen Sparse Attention + MoE |
| Parametros totales | 35B (más 20B de embedding n-gram y 2B de MTP) |
| Parametros activos | 3B por token (8 expertos enrutados + 1 compartido de 256) |
| Longitud de contexto | 1.048.576 tokens nativos |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (Transformers); compatible con vLLM, SGLang y TokenSpeed |

## Arquitectura y entrenamiento

El modelo sigue un diseño de 40 capas con un patrón repetido de 10 bloques, cada uno compuesto por tres subcapas de Gated DeltaNet seguidas de una subcapa de Qwen Sparse Attention, todas ellas intercaladas con capas MoE. Gated DeltaNet emplea 32 cabezas de atención lineal para V y 16 para QK, con dimensión de cabeza 128. Qwen Sparse Attention usa 16 cabezas de consulta y 2 de clave-valor, con dimensión de cabeza 256, RoPE de dimensión 64 y un indexador MQA de 4 cabezas de consulta y 1 cabeza de clave compartida con presupuesto de 512 bloques o 2048 tokens. La dimensión oculta es 2048, el embedding de tokens es de 248.320 entradas (con padding) y el embedding n-gram alcanza 10 millones de entradas bigrama/trigrama en la capa 2. El bloque MoE cuenta con 256 expertos de dimensión intermedia 512, de los que se activan 8 enrutados más 1 compartido. Incorpora además un residual con compuerta de 4 ramas y rango de cuello de botella 256, y un módulo MTP de 1 capa entrenado con múltiples pasos para acelerar la generación.

La model card indica que el modelo ha pasado por preentrenamiento y postentrenamiento, pero no detalla el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas concretas de RLHF o DPO. Tampoco se especifican los datos multimodales empleados para el codificador de visión. La innovación técnica principal es la combinación de atención lineal y atención dispersa, que reduce drásticamente la huella de caché KV y permite el contexto de un millón de tokens con mayor velocidad de inferencia, complementada por los embeddings n-gram que mejoran la calidad sin coste adicional de cómputo o memoria de acelerador.

## Capacidades

- Generación de texto y razonamiento multimodal: procesa imágenes y texto de entrada para producir respuestas de texto.
- Comprensión de imágenes: pipeline image-text-to-text con codificador de visión integrado.
- Razonamiento de largo horizonte: contexto de 1.048.576 tokens que permite mantener estado a lo largo de tareas agénticas prolongadas.
- Capacidades agénticas: la model card subraya mejoras en tareas de agente multi-paso y flujos de trabajo profesionales sostenidos.
- Generación de código: incluye desarrollo frontend, modelado 3D y desarrollo de videojuegos con herramientas profesionales.
- Eficiencia de tokens: modo de pensamiento más conciso y niveles de esfuerzo claramente separados, según el autor.
- Predicción multi-token (MTP): módulo dedicado a acelerar la generación.
- Soporte de tool calling: no confirmado explícitamente en la información disponible.
- Capacidades multilingües: no disponible.
- Modo thinking: la model card menciona niveles de esfuerzo de razonamiento, aunque no se detallan las etiquetas concretas.

## Casos de uso

- Análisis de documentos extensos con imágenes: el contexto de un millón de tokens permite procesar informes, contratos o expedientes completos junto con sus figuras y tablas en una sola pasada, sin fragmentación.
- Desarrollo frontend asistido: el modelo puede generar y revisar código de interfaces a partir de capturas de pantalla o maquetas, gracias a su codificador de visión y a su capacidad de generación de código.
- Agentes de automatización de flujos profesionales: con contexto largo y capacidades agénticas, puede encadenar pasos de investigación, extracción de datos y redacción de entregables en tareas de conocimiento sostenidas.
- Modelado 3D y desarrollo de videojuegos: la model card cita soporte para herramientas profesionales de creación visual, lo que permite asistir en la generación de assets y lógica de juego.
- Asistencia sobre documentación técnica multimodal: interpretación de diagramas de arquitectura, manuales con capturas y código fuente en un mismo contexto para responder consultas de soporte.
- Autoalojamiento en infraestructura propia: al activar solo 3B de parámetros, es viable desplegarlo con vLLM, SGLang o TokenSpeed en entornos con recursos moderados, manteniendo la ventana de contexto completa.
- Procesamiento de historiales largos de conversación: atención al cliente o soporte técnico con conversaciones multi-turno muy extensas que requieren recordar detalles de interacciones previas.

## Benchmarks y rendimiento

La model card incluye una imagen con resultados de benchmarks, pero no proporciona los valores numéricos en texto. Las referencias citadas incluyen Terminal Bench 4.1, FrontierCode-AA 2.0, AA-Briefcase v1.1, AutomationBench-AA, APEX-Agents v1.1, Work360 y ChartoGraphy, con fuentes en Artificial Analysis y el leaderboard de Mercor. No se han publicado los valores concretos en la información disponible, por lo que no se presentan cifras.

## Requisitos de hardware

- VRAM estimada: no disponible de forma oficial. Con 35B parámetros totales, en precisión completa (BF16) los pesos ocuparían aproximadamente 70 GB, a los que se suman los 20B del embedding n-gram y 2B del MTP; el repositorio completo pesa 123 GB.
- Cuantización: no se documentan formatos GGUF ni cuantizaciones oficiales; el despliegue recomendado es con los pesos originales en motores de serving.
- GPU recomendadas: no especificadas por el autor. Por tamaño, un despliegue en BF16 requeriría GPUs de 80 GB (A100, H100) o múltiples aceleradores; la activación de solo 3B por token reduce el cómputo pero no la memoria de pesos.
- GPU de consumo: no confirmado; probablemente inviable en RTX 4090 (24 GB) sin cuantización, que no está documentada.
- Opciones de despliegue: SGLang, vLLM y TokenSpeed son los motores recomendados por el autor; también es compatible con Transformers. No se menciona soporte de llama.cpp u Ollama.
- Latencia y throughput: no disponibles; el autor afirma mejoras de velocidad gracias a la atención híbrida y al módulo MTP actualizado, pero sin cifras.

## Comparativa con modelos similares

| Modelo | Parámetros | Activos | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Vexis-Sigma (Qwen4-35B-A3B) | 35B (+20B n-gram, +2B MTP) | 3B | 1.048.576 | Apache 2.0 | Hugging Face |
| Qwen4-Max | no disponible | no disponible | no disponible | no disponible | Blog de Qwen |
| Qwen3.8-Flash-Next | no disponible | no disponible | no disponible | no disponible | no disponible |

La información disponible solo permite comparar con los modelos de la propia familia Qwen4 citados en la model card. No se dispone de datos de rendimiento ni de especificaciones completas de alternativas externas en la información proporcionada.

## Limitaciones y advertencias

- La model card no documenta sesgos conocidos, por lo que se desconoce su comportamiento en dominios sensibles.
- Riesgo de alucinación inherente a los modelos generativos; no se han publicado evaluaciones de fidelidad factual.
- Idiomas soportados no especificados; no se garantiza un rendimiento uniforme fuera del inglés y el chino.
- La licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantías ni indemnización por el uso del modelo.
- El repositorio se presenta bajo la identidad "Luminous-Labs/Vexis-Sigma" mientras la model card describe "Qwen4-35B-A3B"; conviene verificar la procedencia y la integridad de los pesos antes de usarlos en producción.
- No se documentan cuantizaciones oficiales, lo que limita el despliegue en hardware de consumo.
- El tamaño del repositorio (123 GB) y la ausencia de datos de benchmarks numéricos dificultan una evaluación previa rigurosa.
- El contexto de un millón de tokens puede degradar la calidad en el extremo superior de la ventana; no se han publicado evaluaciones de aguja en pajar.

## Enlaces

- Hugging Face: https://huggingface.co/Luminous-Labs/Vexis-Sigma
- Blog de Qwen4-Max: https://qwen.ai/blog?id=qwen4-max
- Qwen Cloud (modelo qwen4-35b-a3b): https://www.qwencloud.com/models/qwen4-35b-a3b
- Qwen Cloud: https://www.qwencloud.com
- SGLang: https://www.sglang.io/
- Cookbook de SGLang para Qwen4-35B-A3B: https://docs.sglang.io/cookb
- Artificial Analysis: https://artificialanalysis.ai/
- Leaderboard APEX-Agents de Mercor: https://www.mercor.com/apex/apex-agents-leaderboard/
- Imagen de benchmarks: https://qianwen-res.oss-cn-beijing.aliyuncs.com/qwen4-35ba3b/score.png
