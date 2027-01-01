# metalteca-tech/Qwen4-35B-A3B

## Resumen
Qwen4-35B-A3B es un modelo multimodal de lenguaje causal con codificador de visión, desarrollado por el equipo Qwen (Alibaba). Forma parte de la serie abierta Qwen4 y emplea una arquitectura híbrida de atención linear (Gated DeltaNet) y atención dispersa (Qwen Sparse Attention), combinada con una mezcla de expertos (MoE) de 256 expertos. El modelo activa 3.000 millones de parámetros sobre un total de 35.000 millones, a los que se suman 20.000 millones en embeddings n-gram y 2.000 millones en un módulo MTP.

Su principal relevancia radica en la ventana de contexto nativa de 1.048.576 tokens, habilitada por la arquitectura híbrida que reduce drásticamente la huella de caché y acelera la inferencia en secuencias largas. Está orientado a cargas de trabajo agénticas de largo horizonte, como la automatización de flujos de trabajo profesionales, el desarrollo de frontend, el modelado 3D o el desarrollo de videojuegos con herramientas profesionales.

La licencia Apache 2.0 y la compatibilidad con Transformers, vLLM, SGLang y TokenSpeed lo hacen apto para despliegues autoalojados y producción. El repositorio de pesos ocupa 113,7 GB y el modelo se publica en formato safetensors.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer híbrido MoE con Gated DeltaNet (atención linear) y Qwen Sparse Attention (atención dispersa) |
| Parámetros totales | 35B (más 20B en embeddings n-gram y 2B en MTP; 56.823.261.843 en metadatos del Hub) |
| Parámetros activos | 3B |
| Longitud de contexto | 1.048.576 tokens nativos |
| Tipos de cuantización | No disponible (el repositorio distribuye safetensors en precisión completa) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |
| Pipeline | image-text-to-text |
| Librería | transformers |
| Dimensión oculta | 2048 |
| Token embedding | 248.320 (padded) |
| Embedding n-gram | 10.000.000 (bigramas/trigramas en la capa 2) |
| Capas | 40 |
| Layout | 10 × (3 × (Gated DeltaNet → MoE) → 1 × (Qwen Sparse Attention → MoE)) |
| Cabezas Gated DeltaNet | 32 para V y 16 para QK; dimensión 128 |
| Cabezas Qwen Sparse Attention | 16 para Q y 2 para KV; dimensión 256; RoPE dim 64 |
| Presupuesto de atención dispersa | 512 bloques o 2048 tokens |
| Índice de atención dispersa | MQA con 4 cabezas Query y 1 cabeza Key compartida; dimensión 128 |
| Expertos MoE | 256, con 8 enrutados + 1 compartido activos; dimensión intermedia 512 |
| Gated Residual | 4 ramas, rango de cuello de botella 256 |
| Módulo MTP | 1 capa, entrenado con múltiples pasos |

## Arquitectura y entrenamiento
La arquitectura se apoya en un layout repetido diez veces: tres bloques de Gated DeltaNet seguidos de un bloque de Qwen Sparse Attention, cada uno con su correspondiente capa MoE. La Gated DeltaNet actúa como atención linear con 32 cabezas V y 16 QK de dimensión 128, mientras que la Qwen Sparse Attention emplea 16 cabezas Q y 2 KV de dimensión 256, con RoPE de dimensión 64 y un índice MQA de 4 cabezas Query y una cabeza Key compartida (dimensión 128). El presupuesto de atención dispersa se fija en 512 bloques o 2048 tokens.

El bloque MoE cuenta con 256 expertos, de los que se activan 8 enrutados y 1 compartido, con dimensión intermedia 512. Se añade un Gated Residual de 4 ramas y rango 256, además de 10 millones de embeddings n-gram (bigramas y trigramas) en la capa 2 que mejoran la calidad del modelo sin incrementar el coste de cómputo ni la memoria del acelerador. El módulo MTP (1 capa, entrenado en múltiples pasos) se actualizó el 7 de diciembre de 2026 para mejorar la velocidad de generación sin alterar los pesos principales. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni detalles de RLHF o DPO.

## Capacidades
- Generación de texto y razonamiento en tareas de conocimiento y flujos profesionales de largo horizonte.
- Capacidades multimodales de entrada imagen-texto mediante el codificador de visión (pipeline image-text-to-text).
- Codificación y desarrollo de software creativo: frontend, modelado 3D y desarrollo de videojuegos con herramientas profesionales.
- Razonamiento agéntico de múltiples pasos y ejecución sostenida de tareas, con niveles de esfuerzo de razonamiento separados.
- Eficiencia de tokens: menos rondas de interacción y razonamiento más conciso por ronda.
- Contexto muy largo (1.048.576 tokens) con menor huella de caché.
- Inferencia acelerada mediante el módulo MTP de predicción multi-token.
- No se ha especificado de forma explícita el soporte de tool calling ni el multilingüismo en la información disponible.

## Casos de uso
- Automatización de flujos de conocimiento profesional: el modelo puede mantener conversaciones y tareas multi-turno de largo horizonte gracias a su ventana de 1.048.576 tokens y a la reducción de caché de la arquitectura híbrida, lo que permite procesar documentos extensos sin particionado.
- Desarrollo de frontend asistido: el modelo genera componentes de interfaz y código asociado, aprovechando su entrenamiento específico en entregables visuales y creativos con herramientas profesionales.
- Modelado 3D y desarrollo de videojuegos: integración en pipelines de generación de activos y scripts de herramienta, donde su capacidad multimodal permite trabajar a partir de referencias de imagen.
- Agentes de automatización de largo horizonte: ejecución de tareas encadenadas y sostenidas en el tiempo, con menor número de rondas de interacción y un razonamiento más conciso por ronda.
- Análisis de imágenes industriales y profesionales: al ser un modelo image-text-to-text, sirve para flujos de inspección o interpretación de documentos visuales con contexto extenso.
- Servicio de inferencia en producción: despliegue mediante SGLang, vLLM o TokenSpeed para cargas de alta concurrencia, con el módulo MTP optimizando la velocidad de generación.
- Procesamiento de código en repositorios grandes: la ventana de contexto nativa permite incluir ficheros múltiples y dependencias completas sin truncamiento.

## Benchmarks y rendimiento
La model card incluye una imagen con resultados de benchmarks, pero no proporciona cifras numéricas en texto. Los benchmarks evaluados comprenden Terminal Bench 4.1, FrontierCode-AA 2.0, AA-Briefcase v1.1, AutomationBench-AA, APEX-Agents v1.1, Work360 y ChartoGraphy. No se dispone de los valores numéricos para reproducción en tabla, por lo que:

No se han publicado resultados cuantitativos de benchmarks en la información disponible.

## Requisitos de hardware
- El repositorio de pesos ocupa 113,7 GB en safetensors (precisión completa), de modo que la inferencia sin cuantizar requiere una GPU con memoria suficiente para los pesos más la caché KV.
- Los 20B de embeddings n-gram y los 2B del módulo MTP añaden requisitos de memoria más allá de los 35B del modelo base.
- El modelo activa solo 3B parámetros, por lo que el cálculo por token es reducido, pero el almacenamiento de los 56,8B de pesos condiciona la VRAM mínima.
- No se dispone de datos específicos de VRAM estimada por cuantización ni de GPU recomendadas (A100, H100, RTX 4090).
- Opciones de despliegue compatibles: Hugging Face Transformers, vLLM, SGLang y TokenSpeed (recomendados para producción y alta concurrencia).
- No hay datos publicados de latencia ni throughput.

## Comparativa con modelos similares
No disponible. La información proporcionada no incluye modelos comparables de la misma categoría ni datos numéricos para elaborar una tabla comparativa fiable.

## Limitaciones y advertencias
- No se han publicado detalles sobre sesgos conocidos del modelo.
- No hay información sobre tasas de alucinación ni evaluación de robustez factual.
- Los idiomas soportados no están especificados, por lo que el rendimiento multilingüe es desconocido.
- No se detallan restricciones adicionales de la licencia Apache 2.0 para uso comercial.
- El modelo está optimizado para tareas agénticas de largo horizonte; su comportamiento en conversaciones cortas o de dominio general no está cuantificado.
- La inferencia en precisión completa exige hardware de gran memoria (repositorio de 113,7 GB); las opciones de cuantización no están documentadas en la model card.
- El módulo MTP se actualizó el 7 de diciembre de 2026; se indica que los pesos principales no cambian, pero los benchmarks publicados pueden corresponder a una revisión anterior.
- No se dispone de información sobre el número de tokens de entrenamiento ni sobre el proceso de post-entrenamiento (RLHF/DPO).

## Enlaces
- Repositorio en Hugging Face: https://huggingface.co/metalteca-tech/Qwen4-35B-A3B
- Blog Qwen4-Max: https://qwen.ai/blog?id=qwen4-max
- Qwen Cloud (servicio gestionado): https://www.qwencloud.com
- Overview del modelo en Qwen Cloud: https://www.qwencloud.com/models/qwen4-35b-a3b
- SGLang: https://www.sglang.io/
- Cookbook Qwen4-35B-A3B en SGLang: https://docs.sglang.io/cookb
- Artificial Analysis: https://artificialanalysis.ai/
- Leaderboard APEX-Agents: https://www.mercor.com/apex/apex-agents-leaderboard/
- Imagen de benchmarks: https://qianwen-res.oss-cn-beijing.aliyuncs.com/qwen4-35ba3b/score.png
