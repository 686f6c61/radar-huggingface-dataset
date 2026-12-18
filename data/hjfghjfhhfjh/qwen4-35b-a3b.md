# hjfghjfhhfjh/Qwen4-35B-A3B

## Resumen

Qwen4-35B-A3B es un modelo de lenguaje causal multimodal (texto e imagen) de tipo Mixture of Experts (MoE) desarrollado dentro de la familia Qwen4. El repositorio publicado bajo el identificador `hjfghjfhhfjh/Qwen4-35B-A3B` distribuye los pesos y ficheros de configuración en formato Hugging Face Transformers, listos para su uso con transformers, vLLM, SGLang y TokenSpeed. El modelo combina un codificador de visión con un backbone de lenguaje de 35.000 millones de parámetros totales y 3.000 millones activos por token, más 20.000 millones adicionales en embeddings n-gram y 2.000 millones en un módulo de predicción multi-token (MTP).

La relevancia del modelo radica en su arquitectura híbrida: alterna capas de atención lineal (Gated DeltaNet) con capas de atención dispersa (Qwen Sparse Attention), lo que reduce drásticamente la huella de caché KV y permite una ventana de contexto nativa de 1.048.576 tokens. Está orientado a cargas de trabajo agénticas de largo horizonte, programación, flujos de trabajo profesionales y tareas que requieren razonamiento sostenido sobre contextos extensos. La licencia es Apache 2.0, lo que facilita su uso comercial y su integración en productos propietarios.

El repositorio ocupa 113,7 GB y los metadatos del Hub indican 56.823.261.843 parámetros totales en los ficheros de pesos, cifra consistente con la suma de 35B del modelo de lenguaje, 20B de embeddings n-gram y 2B del módulo MTP. No se han publicado descargas ni valoraciones en el momento de redactar esta ficha.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal híbrido: Gated DeltaNet (atención lineal) + Qwen Sparse Attention + MoE, con codificador de visión y módulo MTP |
| Parametros totales | 35B en el modelo de lenguaje (más 20B de embeddings n-gram y 2B de MTP); 56.823.261.843 según metadatos del Hub |
| Parametros activos | 3B por token (8 expertos enrutados + 1 compartido de 256) |
| Longitud de contexto | 1.048.576 tokens nativos |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (formato Hugging Face Transformers) |

## Arquitectura y entrenamiento

El modelo se construye sobre un layout de 40 capas organizado como 10 bloques de la forma `3 × (Gated DeltaNet → MoE) → 1 × (Qwen Sparse Attention → MoE)`. La dimensión oculta es 2048. Gated DeltaNet emplea 32 cabezas de atención lineal para V y 16 para QK, con dimensión de cabeza 128. Qwen Sparse Attention utiliza 16 cabezas de consulta y 2 de clave-valor, dimensión de cabeza 256, RoPE de dimensión 64 y un indexador MQA con 4 cabezas de consulta y 1 cabeza de clave compartida (dimensión 128), con un presupuesto de 512 bloques o 2048 tokens. La capa MoE cuenta con 256 expertos, de los que se activan 8 enrutados más 1 compartido, con dimensión intermedia de 512. El vocabulario de salida y de tokens está acolchado a 248.320 entradas.

Como innovaciones destacables, el modelo incorpora 10 millones de embeddings n-gram (bigramas y trigramas en la capa 2) que mejoran la calidad sin coste adicional de cómputo ni memoria de acelerador, un residual con compuerta de 4 ramas y rango de cuello de botella 256, y un módulo MTP de una capa entrenado con múltiples pasos que acelera la generación mediante decodificación especulativa. El modelo se ha sometido a preentrenamiento y postentrenamiento, aunque la model card no detalla el número de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas concretas de RLHF o DPO. La actualización del 7 de diciembre de 2026 modificó únicamente el módulo MTP para mejorar la velocidad de generación, sin alterar los pesos principales.

## Capacidades

- Generación de texto y razonamiento de largo horizonte, con modos de esfuerzo de pensamiento separados y más concisos que en generaciones anteriores.
- Comprensión de imagen y texto (pipeline `image-text-to-text`) mediante codificador de visión integrado.
- Programación y desarrollo de software, incluidos entregables visuales y creativos como desarrollo frontend, modelado 3D y desarrollo de videojuegos con herramientas profesionales.
- Capacidades agénticas multi-paso y uso de herramientas, con soporte para flujos de trabajo profesionales sostenidos.
- Ventana de contexto nativa de 1.048.576 tokens, adecuada para documentos extensos, repositorios completos y sesiones agénticas largas.
- Decodificación especulativa mediante módulo MTP para reducir la latencia de generación.
- Idiomas soportados: no disponible en la información proporcionada.
- Compatibilidad con tool calling y function calling: la model card menciona herramientas integradas en el servicio Qwen Cloud, pero no detalla el formato exacto en el modelo abierto.

## Casos de uso

- Asistentes de programación en producción: el modelo puede integrarse en pipelines de CI/CD y entornos de desarrollo para generar, revisar y refactorizar código, aprovechando su ventana de 1M tokens para cargar repositorios completos y su soporte de herramientas para ejecutar comandos y tests.
- Agentes autónomos de largo horizonte: tareas que requieren múltiples rondas de interacción, como investigación web, gestión de incidencias o automatización de flujos ofimáticos, se benefician del bajo coste de caché KV de la atención lineal y de la decodificación especulativa del módulo MTP.
- Análisis de documentos extensos con imagen: informes, contratos o expedientes que combinan texto e imágenes pueden procesarse en una sola pasada gracias al codificador de visión y al contexto de 1M tokens.
- Desarrollo frontend y creativo asistido: generación de interfaces, componentes y prototipos visuales, con capacidad de iterar sobre capturas de pantalla o maquetas aportadas como imagen.
- Atención al cliente automatizada: conversaciones multi-turno con historial largo y acceso a herramientas internas (consultas a bases de datos, gestión de pedidos) mediante function calling.
- Generación de código para videojuegos y modelado 3D: el modelo declara mejoras específicas en estos dominios, por lo que puede asistir en scripting de motores, generación de assets descriptivos y automatización de herramientas de DCC.
- Procesamiento de conocimiento profesional (Work360): flujos de trabajo industriales y profesionales evaluados por el propio benchmark del modelo, como extracción estructurada, resúmenes ejecutivos y cumplimiento normativo.

## Benchmarks y rendimiento

La model card incluye una imagen con resultados de benchmarks (`score.png`) y referencias a Terminal Bench 4.1, FrontierCode-AA 2.0, AA-Briefcase v1.1, AutomationBench-AA, APEX-Agents v1.1, Work360 y ChartoGraphy. Sin embargo, los valores numéricos no están disponibles en formato texto en la información proporcionada, por lo que no se pueden reproducir en una tabla sin inventar datos.

No se han publicado resultados numéricos de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita. Con 35B parámetros totales y 3B activos, en cuantización de 16 bits los pesos del modelo de lenguaje rondarían los 70 GB, a los que se suman los embeddings n-gram y el módulo MTP; el repositorio completo ocupa 113,7 GB.
- GPU recomendadas: no disponibles en la información proporcionada. Por el tamaño del repositorio, el despliegue en precisión completa requiere aceleradores de clase A100/H100 con 80 GB o configuraciones multi-GPU.
- Cabe en GPU de consumo: no disponible. Con cuantizaciones agresivas podría ser viable en GPUs de 24 GB o superiores, pero no hay datos oficiales que lo confirmen.
- Opciones de despliegue: Hugging Face Transformers, vLLM, SGLang y TokenSpeed, según la model card. También existe servicio gestionado en Qwen Cloud bajo el nombre `qwen4-35b-a3b`.
- Latencia y throughput estimados: no disponibles. La model card indica que la eficiencia varía significativamente entre frameworks y recomienda SGLang, vLLM y TokenSpeed para cargas de producción.

## Comparativa con modelos similares

| Modelo | Parametros totales / activos | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Qwen4-35B-A3B | 35B / 3B (más 20B n-gram y 2B MTP) | 1.048.576 | Apache 2.0 | Pesos en Hugging Face y API en Qwen Cloud |
| Qwen4-Max | no disponible | no disponible | no disponible | Blog oficial de Qwen |
| Qwen3.8-Flash-Next | no disponible | no disponible | no disponible | Mencionado en la model card |

No se dispone de datos suficientes en la información proporcionada para comparar parámetros, contexto, rendimiento y licencia de alternativas concretas de la misma categoría.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la información proporcionada. Como modelo entrenado con datos web y profesionales, es previsible que herede sesgos de sus fuentes, pero no hay documentación al respecto.
- Riesgo de alucinación: no cuantificado. El modelo está orientado a tareas agénticas y de razonamiento, contextos en los que la verificación de hechos sigue siendo necesaria.
- Limitaciones de contexto o idioma: el contexto es de 1.048.576 tokens, pero no se especifican los idiomas soportados ni su calidad relativa.
- Restricciones de licencia: Apache 2.0 permite uso comercial, modificación y redistribución con atribución y aviso de cambios; no impone restricciones de uso adicionales conocidas.
- Caveats para producción: la model card advierte de que la eficiencia varía mucho entre frameworks y recomienda versiones recientes de SGLang, vLLM o TokenSpeed. El módulo MTP se actualizó el 7 de diciembre de 2026 sin cambiar los pesos principales, por lo que conviene fijar versiones concretas en despliegues reproducibles.
- El repositorio pertenece a un autor de usuario (`hjfghjfhhfjh`) sin descargas ni valoraciones, lo que no permite verificar la procedencia oficial de los pesos frente a la publicación original de Qwen.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/hjfghjfhhfjh/Qwen4-35B-A3B
- Blog de Qwen4-Max: https://qwen.ai/blog?id=qwen4-max
- Servicio Qwen Cloud: https://www.qwencloud.com
- Página del modelo en Qwen Cloud: https://www.qwencloud.com/models/qwen4-35b-a3b
- Documentación de SGLang: https://www.sglang.io/
- Cookbook de Qwen4-35B-A3B en SGLang: https://docs.sglang.io/cookb (enlace incompleto en la información proporcionada)
- Artificial Analysis: https://artificialanalysis.ai/
- Leaderboard APEX-Agents de Mercor: https://www.mercor.com/apex/apex-agents-leaderboard/
- Imagen de benchmarks: https://qianwen-res.oss-cn-beijing.aliyuncs.com/qwen4-35ba3b/score.png
