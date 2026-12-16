# gc558/Qwen4-35B-A3B-G1-OPD-QAD-W4A16-vLLM

## Resumen

Qwen4-35B-A3B-G1-OPD-QAD-W4A16-vLLM es una variante cuantizada y empaquetada para despliegue con vLLM del modelo Qwen4-35B-A3B, un modelo de lenguaje causal multimodal (texto e imagen) con arquitectura Mixture of Experts (MoE) desarrollado por el equipo Qwen. El repositorio, publicado por el usuario gc558, contiene los pesos en formato safetensors con cuantización W4A16 gestionada mediante la librería compressed-tensors, orientada a reducir el consumo de memoria en inferencia manteniendo el soporte de vLLM.

El modelo base combina un codificador de visión con un transformer híbrido que alterna capas de Gated DeltaNet (atención lineal) y Qwen Sparse Attention (atención dispersa), lo que le permite operar con una ventana de contexto nativa de 1.048.576 tokens. Cuenta con 35.000 millones de parámetros totales, de los cuales se activan 3.000 millones por token, más 20.000 millones de parámetros en un módulo de embeddings de n-gramas y 2.000 millones en un módulo MTP (multi-token prediction) de una capa.

La relevancia de esta ficha radica en que ofrece una versión lista para producción con cuantización de 4 bits en pesos y 16 bits en activaciones, lo que facilita el despliegue en entornos con recursos limitados de GPU sin renunciar al contexto extenso ni a las capacidades agénticas del modelo original. La licencia Apache 2.0 permite uso comercial sin restricciones significativas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido MoE con Gated DeltaNet (atención lineal) y Qwen Sparse Attention, más codificador de visión |
| Parametros totales | 35B (más 20B de embeddings de n-gramas y 2B de MTP) |
| Parametros activos | 3B por token (8 expertos enrutados + 1 compartido de 256 totales) |
| Longitud de contexto | 1.048.576 tokens (nativa) |
| Tipos de cuantizacion | W4A16 (4 bits en pesos, 16 bits en activaciones) mediante compressed-tensors |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (compatible con transformers, vLLM, SGLang, TokenSpeed) |

## Arquitectura y entrenamiento

El modelo emplea un diseño híbrido de 40 capas con un layout de 10 bloques, cada uno compuesto por 3 sub-bloques de (Gated DeltaNet → MoE) seguidos de 1 sub-bloque de (Qwen Sparse Attention → MoE). La Gated DeltaNet utiliza 32 cabezas de atención lineal para V y 16 para QK, con dimensión de cabeza 128. La Qwen Sparse Attention emplea 16 cabezas para Q y 2 para KV, con dimensión de cabeza 256 y dimensión de RoPE de 64; incluye un indexador MQA con 4 cabezas de consulta y 1 cabeza de clave compartida, con un presupuesto de 512 bloques o 2048 tokens. La dimensión oculta es 2048, y el vocabulario (padded) es de 248.320 tokens.

El componente MoE cuenta con 256 expertos, de los que se activan 8 enrutados más 1 compartido, con dimensión intermedia de experto de 512. Además, incorpora un módulo de embeddings de n-gramas de 10.000.000 entradas (bigramas y trigramas en la capa 2) que mejora la calidad sin coste computacional adicional, y un módulo MTP de 1 capa entrenado con múltiples pasos. El modelo incluye un Gated Residual con 4 ramas y rango de cuello de botella 256. La etapa de entrenamiento indicada es pre-entrenamiento y post-entrenamiento, aunque no se detallan el número de tokens ni la composición del dataset. No se especifica si se emplearon técnicas de RLHF o DPO.

## Capacidades

- Generación de texto y razonamiento de largo horizonte, orientado a tareas agénticas sostenidas.
- Procesamiento multimodal de imagen y texto (pipeline image-text-to-text), con codificador de visión integrado.
- Generación de código, incluyendo desarrollo frontend, modelado 3D y desarrollo de videojuegos con herramientas profesionales.
- Soporte de tool calling y function calling, con herramientas integradas en la API oficial de Qwen Cloud.
- Capacidades agénticas multi-paso y razonamiento encadenado, con niveles de esfuerzo de pensamiento diferenciados.
- Eficiencia de tokens mejorada: menos rondas de interacción y pensamiento más conciso en todos los niveles de esfuerzo.
- Capacidades multilingües: no disponibles en la información proporcionada.

## Casos de uso

- Atención al cliente automatizada: el modelo puede gestionar conversaciones multi-turno con contexto muy extenso gracias a su ventana nativa de 1.048.576 tokens, manteniendo el hilo de conversaciones largas sin truncamiento.
- Generación de código en producción: soporta tool calling y puede integrarse en pipelines de CI/CD para revisión de código, generación de tests y corrección automática de errores, con cuantización W4A16 que reduce el coste de inferencia.
- Desarrollo frontend y creativo asistido: el modelo puede generar y refactorizar código de interfaces, así como asistir en tareas de modelado 3D y desarrollo de videojuegos con herramientas profesionales.
- Análisis de documentos extensos con imágenes: al combinar contexto de 1M tokens y codificador de visión, puede procesar informes, contratos o manuales con figuras y tablas, extrayendo información estructurada.
- Agentes autónomos de larga duración: su diseño para aplicaciones agénticas de largo horizonte y su MTP permiten ejecutar tareas multi-paso con menos rondas de interacción y menor coste por tarea.
- Razonamiento sobre repositorios de código completos: la ventana de contexto permite cargar múltiples archivos y dependencias, facilitando tareas de migración, auditoría o documentación automática.
- Despliegue en entornos con GPU limitadas: la cuantización W4A16 y el formato compatible con vLLM/SGLang permiten servir el modelo en infraestructura con menos VRAM que la versión en precisión completa.

## Benchmarks y rendimiento

La model card incluye una imagen con resultados de benchmarks (Terminal Bench 4.1, FrontierCode-AA 2.0, AA-Briefcase v1.1, AutomationBench-AA, APEX-Agents v1.1, Work360 y ChartoGraphy), pero los valores numéricos no están disponibles en el texto proporcionado. No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el repositorio ocupa 66,6 GB en disco con cuantización W4A16; se estima que la inferencia requiere aproximadamente 40-50 GB de VRAM para pesos y overhead, aunque no se proporciona una cifra oficial.
- GPU recomendadas: no disponible en la información proporcionada; por el tamaño del repositorio, se requieren GPU de gama alta como A100 80GB, H100 o múltiples RTX 4090.
- Cabe en consumer GPU: no de forma individual; sería necesario repartir el modelo entre varias GPU consumer o usar cuantizaciones adicionales no documentadas.
- Opciones de despliegue: vLLM (recomendado, con receta específica), SGLang (cookbook disponible), TokenSpeed y Hugging Face Transformers.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Qwen4-35B-A3B (base) | 35B (3B activos) | 1.048.576 | Apache 2.0 | Hugging Face |
| Qwen4-35B-A3B-G1-OPD-QAD-W4A16-vLLM | 35B (3B activos) | 1.048.576 | Apache 2.0 | Hugging Face (cuantizado W4A16) |
| Qwen4-Max | No disponible | No disponible | No disponible | API Qwen Cloud |

No se dispone de datos de rendimiento comparativo entre estas variantes en la información proporcionada. La principal diferencia entre la versión base y esta variante es la cuantización W4A16 y el empaquetado para vLLM, que reduce el tamaño en disco y memoria a costa de una posible pérdida menor de precisión.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos específicos en la información proporcionada.
- Riesgo de alucinación: no se cuantifica; como todo modelo de lenguaje, existe riesgo en tareas de conocimiento factual.
- Limitaciones de contexto o idioma: los idiomas soportados no están disponibles; el contexto es amplio pero el rendimiento en ventanas muy largas puede degradarse.
- Restricciones de licencia: Apache 2.0 permite uso comercial, modificación y redistribución con atribución; no se indican restricciones adicionales.
- Caveats para producción: la cuantización W4A16 puede introducir degradación de calidad frente a la versión en precisión completa; se recomienda validar en el caso de uso concreto. El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay evidencia comunitaria de validación. El tamaño de 66,6 GB implica requisitos de almacenamiento y transferencia considerables. La model card no detalla el proceso de cuantización ni los parámetros exactos de calibración.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/gc558/Qwen4-35B-A3B-G1-OPD-QAD-W4A16-vLLM
- Blog de Qwen4-Max: https://qwen.ai/blog?id=qwen4-max
- Qwen Cloud (API oficial): https://www.qwencloud.com
- Página del modelo en Qwen Cloud: https://www.qwencloud.com/models/qwen4-35b-a3b
- Cookbook de SGLang para Qwen4-35B-A3B: https://docs.sglang.io/cookbook/autoregressive/Qwen/Qwen4-35B-A3B
- vLLM: https://vllm.ai/
- Leaderboard de Mercor APEX-Agents: https://www.mercor.com/apex/apex-agents-leaderboard/
- Artificial Analysis: https://artificialanalysis.ai/
