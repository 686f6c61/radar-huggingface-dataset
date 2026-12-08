# jipster12134/Qwen4-35B-A3B

## Resumen

Qwen4-35B-A3B es un modelo de lenguaje causal con codificador de visión publicado por el equipo Qwen (Alibaba) bajo licencia Apache 2.0. Se trata de un modelo de mezcla de expertos (MoE) de gran eficiencia: declara 35.000 millones de parámetros en el modelo de lenguaje con solo 3.000 millones activos por token, a los que se suman 20.000 millones de parámetros de embeddings n-gram y 2.000 millones del módulo de predicción multi-token (MTP). El repositorio de Hugging Face, alojado por el usuario jipster12134, contiene los pesos reales en safetensors con 56.823.261.843 parámetros totales y un tamaño de 113,7 GB.

El modelo pertenece a la arquitectura Qwen4, que combina atención lineal (Gated DeltaNet) con atención dispersa (Qwen Sparse Attention) en un diseño híbrido, e incorpora embeddings n-gram para mejorar la calidad sin coste adicional de cómputo. Su ventana de contexto nativa es de 1.048.576 tokens, lo que lo sitúa en la categoría de modelos de contexto ultralargo orientados a tareas agénticas de largo horizonte.

Es relevante ahora porque representa la apertura de la serie Qwen4 tras el lanzamiento de Qwen4-Max, y porque su diseño prioriza la eficiencia de inferencia (menor huella de caché KV, mayor velocidad en secuencias largas) y la eficiencia de tokens (menos rondas de interacción y razonamiento más conciso), aspectos críticos para despliegues locales y autoalojados con costes controlados.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer causal híbrido: Gated DeltaNet (atención lineal) + Qwen Sparse Attention (atención dispersa) + MoE, con codificador de visión |
| Parámetros totales | 56.823.261.843 (pesos safetensors); 35B en el LM + 20B embeddings n-gram + 2B MTP |
| Parámetros activos | 3B activados por token (8 expertos enrutados + 1 compartido de 256 totales) |
| Longitud de contexto | 1.048.576 tokens (nativo) |
| Tipos de cuantización | No disponible |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (compatible con Transformers, vLLM, SGLang, TokenSpeed) |

## Arquitectura y entrenamiento

El modelo emplea un layout de 40 capas organizado en 10 bloques de la forma 3 × (Gated DeltaNet → MoE) → 1 × (Qwen Sparse Attention → MoE). La dimensión oculta es 2048, con un vocabulario de 248.320 tokens (con padding). La atención lineal Gated DeltaNet usa 32 cabezas para V y 16 para QK con dimensión de cabeza 128; la atención dispersa Qwen usa 16 cabezas para Q y 2 para KV con dimensión 256, RoPE de 64 dimensiones y un indexador MQA de 4 cabezas de consulta y 1 cabeza de clave compartida con dimensión 128, con un presupuesto de 512 bloques o 2048 tokens. La MoE cuenta con 256 expertos, de los que se activan 8 enrutados más 1 compartido, con dimensión intermedia de 512. Incorpora además un residual con compuerta de 4 ramas y rango de cuello de botella 256, y un módulo MTP de 1 capa entrenado con múltiples pasos.

El entrenamiento consta de fases de preentrenamiento y postentrenamiento, aunque la model card no detalla el número de tokens, la composición del dataset ni si se emplearon RLHF o DPO. La innovación principal es la combinación de atención lineal y dispersa para reducir drásticamente la huella de caché KV y acelerar la inferencia en secuencias largas, junto con los embeddings n-gram (10 millones de bigramas/trigramas en la capa 2) que mejoran la calidad sin coste extra de cómputo o memoria. El módulo MTP actualizado en diciembre de 2026 mejora la velocidad de generación sin alterar los pesos principales.

## Capacidades

- Generación de texto y razonamiento de largo horizonte, con niveles de esfuerzo de razonamiento claramente separados y más concisos.
- Comprensión de imágenes y texto (pipeline image-text-to-text) mediante codificador de visión.
- Capacidades de codificación, incluyendo desarrollo frontend, modelado 3D y desarrollo de videojuegos con herramientas profesionales.
- Soporte de tool calling y function calling, con herramientas integradas en la API oficial de Qwen Cloud.
- Capacidades agénticas multi-paso orientadas a flujos de trabajo profesionales y de conocimiento.
- Contexto ultralargo de hasta 1.048.576 tokens para documentos y conversaciones extensas.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Modo de razonamiento con etiquetas think y niveles de esfuerzo configurables.

## Casos de uso

- Asistencia agéntica de largo horizonte: el modelo puede mantener tareas de múltiples pasos durante sesiones prolongadas gracias a su contexto de 1M de tokens y a su entrenamiento específico en flujos de trabajo profesionales, reduciendo el número de rondas de interacción necesarias.
- Análisis de documentos extensos: con 1.048.576 tokens de contexto nativo, puede procesar informes, expedientes o bases de código completas sin fragmentación, y la atención híbrida reduce la caché KV frente a transformers densos equivalentes.
- Generación de código en producción: su soporte de tool calling y su capacidad en desarrollo frontend y 3D permiten integrarlo en pipelines de CI/CD y en asistentes de IDE que invocan herramientas externas.
- Automatización de flujos de trabajo de oficina: la evaluación Work360 de la model card apunta a tareas industriales y profesionales; el modelo puede encadenar acciones sobre correo, hojas de cálculo y sistemas internos mediante function calling.
- Procesamiento de documentos con imágenes: al ser image-text-to-text, puede extraer información de capturas, gráficos y diagramas combinados con texto largo, útil en auditoría y extracción de datos.
- Despliegue local autoalojado: con solo 3B parámetros activos y soporte en vLLM, SGLang y TokenSpeed, es adecuado para equipos que necesitan privacidad y control de costes sin renunciar a contexto largo.
- Evaluación de agentes en entornos de terminal y automatización: los benchmarks Terminal Bench y AutomationBench de la model card indican uso en entornos de línea de comandos y automatización de tareas.

## Benchmarks y rendimiento

La model card incluye una imagen con resultados de benchmarks (Terminal Bench 4.1, FrontierCode-AA 2.0, AA-Briefcase v1.1, AutomationBench-AA, APEX-Agents v1.1, Work360 y ChartoGraphy) citados de Artificial Analysis y del leaderboard de Mercor, pero no se proporcionan los valores numéricos en texto. No se han publicado resultados numéricos de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial; con 56.823 millones de parámetros totales en safetensors y 113,7 GB de repo, la inferencia en precisión completa requiere múltiples GPUs. Al activar solo 3B parámetros, el cómputo por token es bajo, pero la memoria para pesos sigue siendo elevada.
- GPU recomendadas: no especificadas en la información disponible; por tamaño, se requieren configuraciones multi-GPU de clase A100/H100 para pesos completos.
- ¿Cabe en GPU de consumo? No disponible; con cuantización agresiva podría evaluarse en GPUs de 24-48 GB, pero no hay datos oficiales.
- Opciones de despliegue: Transformers, vLLM, SGLang y TokenSpeed (recomendados para producción); también API gestionada en Qwen Cloud bajo el nombre `qwen4-35b-a3b`.
- Latencia y throughput: no disponibles; la model card indica que la eficiencia varía significativamente entre frameworks y recomienda usar las versiones más recientes.

## Comparativa con modelos similares

| Modelo | Parámetros | Activos | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B | 56,8B totales (35B LM + 20B n-gram + 2B MTP) | 3B | 1.048.576 | Apache 2.0 | Hugging Face y Qwen Cloud |
| Qwen4-Max | No disponible | No disponible (ultradisperso) | No disponible | No disponible | Blog de Qwen |
| Qwen3.8-Flash-Next | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos suficientes para comparar parámetros, contexto y rendimiento con alternativas de la misma categoría; la información proporcionada solo menciona Qwen4-Max y Qwen3.8-Flash-Next como referencias de la familia.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la información proporcionada.
- Riesgo de alucinación: inherente a los modelos generativos; no se documentan mitigaciones específicas en la model card.
- Limitaciones de contexto o idioma: aunque el contexto es de 1M de tokens, el rendimiento efectivo en los extremos no está documentado; los idiomas soportados no se detallan.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene verificar las condiciones de la API de Qwen Cloud si se usa el servicio gestionado.
- Caveat de producción: el repositorio tiene 0 descargas y 1 like, y el autor del alojamiento (jipster12134) no coincide con el equipo Qwen; conviene verificar la integridad de los pesos antes de usarlos en producción.
- La actualización del módulo MTP de diciembre de 2026 no altera los pesos principales, pero requiere frameworks actualizados para aprovechar la mejora de velocidad.
- No se especifican requisitos de hardware oficiales, lo que dificulta planificar el despliegue sin pruebas previas.

## Enlaces

- Hugging Face: https://huggingface.co/jipster12134/Qwen4-35B-A3B
- Blog de Qwen4-Max: https://qwen.ai/blog?id=qwen4-max
- Qwen Cloud (modelo qwen4-35b-a3b): https://www.qwencloud.com/models/qwen4-35b-a3b
- Qwen Cloud: https://www.qwencloud.com
- SGLang: https://www.sglang.io/
- Cookbook de SGLang para Qwen4-35B-A3B: https://docs.sglang.io/cookb
- Artificial Analysis: https://artificialanalysis.ai/
- Leaderboard APEX-Agents de Mercor: https://www.mercor.com/apex/apex-agents-leaderboard/
- Imagen de benchmarks: https://qianwen-res.oss-cn-beijing.aliyuncs.com/qwen4-35ba3b/score.png
