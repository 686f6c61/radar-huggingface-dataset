# kindlingai/Qwen4-35B-A3B

## Resumen

Qwen4-35B-A3B es un modelo de lenguaje causal con codificador de visión, publicado en el Hub bajo el espacio `kindlingai` y presentado por su model card como parte de la serie abierta Qwen4. La arquitectura combina atención lineal (Gated DeltaNet) con atención dispersa (Qwen Sparse Attention) y una capa de mezcla de expertos (MoE) de 256 expertos, con 35B parámetros totales y 3B activos por token, más 20B en embeddings de n-gramas y 2B en el módulo de predicción multi-token (MTP). La ventana de contexto nativa es de 1.048.576 tokens.

El modelo está orientado a cargas agénticas de largo horizonte y flujos de trabajo profesionales: la model card destaca mejoras en eficiencia de tokens, razonamiento más conciso por nivel de esfuerzo y capacidades de programación para entregables visuales y creativos (desarrollo frontend, modelado 3D, desarrollo de videojuegos). Se distribuye con licencia Apache 2.0 y pesos en formato safetensors compatibles con Transformers, vLLM, SGLang y TokenSpeed.

Es relevante ahora porque propone una arquitectura híbrida que reduce la huella de caché KV en secuencias largas y mantiene un número bajo de parámetros activos, lo que facilita el despliegue autoalojado en comparación con modelos densos de tamaño equivalente. No obstante, el repositorio presenta metadatos incompletos (sin idiomas declarados, sin descargas ni likes, y con una fecha de creación futura), por lo que conviene tratarlo con cautela hasta verificar su procedencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal híbrido: Gated DeltaNet (atención lineal) + Qwen Sparse Attention + MoE, con codificador de visión |
| Parametros totales | 35B en el LM (3B activos) + 20B de embeddings de n-gramas + 2B de MTP; 56.823.261.843 parámetros en los metadatos del Hub |
| Parametros activos | 3B (8 expertos enrutados + 1 compartido de 256) |
| Longitud de contexto | 1.048.576 tokens (nativa) |
| Tipos de cuantizacion | No disponible en la información proporcionada |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (Transformers); compatible con vLLM, SGLang y TokenSpeed |

## Arquitectura y entrenamiento

El modelo sigue un diseño híbrido de 40 capas con un patrón de repetición de 10 bloques compuestos por 3 subbloques `Gated DeltaNet → MoE` seguidos de 1 subbloque `Qwen Sparse Attention → MoE`. La dimensión oculta es 2048 y el vocabulario (embeddings y salida LM) es de 248.320 tokens con padding. Gated DeltaNet emplea 32 cabezas de atención lineal para V y 16 para QK, con dimensión de cabeza 128. Qwen Sparse Attention usa 16 cabezas de consulta y 2 de clave/valor, dimensión de cabeza 256, RoPE de 64 dimensiones y un indexador MQA con 4 cabezas de consulta y 1 cabeza de clave compartida (dimensión 128), con un presupuesto de 512 bloques o 2048 tokens.

La capa MoE cuenta con 256 expertos de dimensión intermedia 512, activando 8 enrutados más 1 compartido por token. Además, el modelo incorpora un bloque de residual con compuerta de 4 ramas y rango de cuello de botella 256, y 10 millones de embeddings de bigramas/trigramas en la capa 2, que según la model card mejoran la calidad sin coste adicional de cómputo ni memoria. El módulo MTP consta de 1 capa entrenada con múltiples pasos y se actualizó el 7 de diciembre de 2026 para mejorar la velocidad de generación sin modificar los pesos principales.

El entrenamiento se describe en dos fases (preentrenamiento y postentrenamiento), pero la model card no detalla el número de tokens, la composición del dataset ni si se emplearon RLHF o DPO. Tampoco se especifica la arquitectura del codificador de visión más allá de su presencia.

## Capacidades

- Generación de texto y razonamiento con niveles de esfuerzo configurables, según la model card con "thinking" más conciso y mejor separado entre niveles.
- Comprensión de imágenes y texto (pipeline `image-text-to-text`), con evaluación de gráficos y diagramas (benchmark ChartoGraphy con `min_pixels` de 4096×32×32).
- Programación y desarrollo de software, incluyendo frontend, modelado 3D y desarrollo de videojuegos con herramientas profesionales.
- Capacidades agénticas de largo horizonte: la model card cita benchmarks como Terminal Bench 4.1, FrontierCode-AA 2.0, AA-Briefcase v1.1, AutomationBench-AA, APEX-Agents v1.1 y Work360.
- Eficiencia de tokens: menos rondas de interacción y razonamiento más breve por ronda.
- Contexto nativo de 1.048.576 tokens con caché KV reducida gracias a la atención lineal.
- Compatibilidad con motores de servicio de producción (vLLM, SGLang, TokenSpeed) y con la API gestionada Qwen Cloud bajo el nombre `qwen4-35b-a3b`.
- Soporte de tool calling y function calling: no se detalla explícitamente en la información proporcionada, aunque la model card menciona "official built-in tools" en el servicio API.

## Casos de uso

- Agentes autónomos de largo horizonte: el contexto de 1.048.576 tokens y la caché KV reducida permiten mantener sesiones agénticas extensas con muchas herramientas y pasos intermedios sin truncar el historial.
- Automatización de flujos de trabajo profesionales: los benchmarks Work360 y AutomationBench-AA apuntan a tareas de conocimiento repetitivas (informes, extracción, clasificación documental) donde el modelo puede operar como asistente de trabajo.
- Desarrollo frontend asistido: la model card destaca capacidades de programación para entregables visuales; el modelo puede generar componentes, maquetación y código de interfaz a partir de descripciones e imágenes.
- Modelado 3D y desarrollo de videojuegos: integrado en herramientas profesionales, puede generar scripts, assets procedurales y lógica de juego con contexto largo para mantener coherencia entre archivos.
- Análisis de documentos e imágenes técnicas: el pipeline `image-text-to-text` permite interpretar diagramas, gráficos y capturas junto con texto, útil en soporte técnico y auditoría.
- Atención al cliente multi-turno: con 1M de tokens de contexto puede mantener conversaciones largas con historial completo y documentación de producto adjunta.
- Generación de código en pipelines de CI/CD: desplegado con vLLM o SGLang, puede servir como motor de revisión, generación de tests y corrección de errores en integración continua.
- Despliegue autoalojado en local: al activar solo 3B parámetros por token, es candidato para inferencia en hardware propio con motores compatibles, según la model card orientada a casos de uso locales.

## Benchmarks y rendimiento

La model card incluye una imagen con resultados de benchmarks (`score.png`) y referencias a Terminal Bench 4.1, FrontierCode-AA 2.0, AA-Briefcase v1.1, AutomationBench-AA, APEX-Agents v1.1, Work360 y ChartoGraphy, pero no se proporcionan los valores numéricos en la información disponible.

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada. Con 35B parámetros totales más 20B de embeddings de n-gramas y 2B de MTP, el peso en safetensors ocupa 113,7 GB en el repositorio; la cuantización reduciría sustancialmente este requisito, pero no se detallan formatos soportados.
- GPU recomendadas: no disponible. La model card recomienda SGLang, vLLM y TokenSpeed para producción, lo que sugiere GPUs de centro de datos (A100, H100) para servicio de alta concurrencia.
- ¿Cabe en GPU de consumo? No disponible; con 3B parámetros activos y cuantización agresiva podría ser viable en GPUs de gama alta, pero no hay datos confirmados.
- Opciones de despliegue: Transformers, vLLM, SGLang, TokenSpeed; también API gestionada Qwen Cloud.
- Latencia y throughput estimados: no disponible. La model card indica que la eficiencia varía significativamente entre frameworks y recomienda usar las versiones más recientes.

## Comparativa con modelos similares

No se dispone de datos de benchmarks numéricos ni de especificaciones de modelos comparables en la información proporcionada, por lo que no es posible construir una comparativa cuantitativa fiable.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Qwen4-35B-A3B | 35B (3B activos) + 20B n-gram + 2B MTP | 1.048.576 | Apache 2.0 | Hub (kindlingai), API Qwen Cloud |
| Alternativas comparables | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Metadatos incompletos en el Hub: no se declaran idiomas soportados, no hay descargas ni likes, y la fecha de creación (23 de diciembre de 2026) es posterior a la fecha actual, lo que plantea dudas sobre la autenticidad y procedencia del repositorio.
- El autor del repositorio es `kindlingai`, no el equipo oficial de Qwen; la model card referencia recursos oficiales de Qwen, pero no se confirma que los pesos hayan sido publicados por el desarrollador original.
- Sesgos conocidos: no disponible en la información proporcionada.
- Riesgo de alucinación: no cuantificado; como modelo generativo de gran escala, es esperable, pero no hay datos específicos.
- Limitaciones de contexto o idioma: el contexto es amplio (1M tokens), pero no se especifican idiomas ni calidad multilingüe.
- Restricciones de licencia: Apache 2.0 permite uso comercial con atribución; no obstante, conviene verificar la procedencia de los pesos antes de usarlos en producción.
- Caveats de producción: la model card advierte de que la eficiencia y el throughput varían mucho entre frameworks y recomienda versiones recientes; el módulo MTP se actualizó sin cambiar los pesos principales, por lo que hay que asegurar compatibilidad de versiones.
- No se detallan datos de entrenamiento (tokens, composición, RLHF/DPO), lo que dificulta evaluar riesgos de contaminación o sesgo.

## Enlaces

- Hugging Face: https://huggingface.co/kindlingai/Qwen4-35B-A3B
- Blog Qwen4-Max: https://qwen.ai/blog?id=qwen4-max
- Qwen Cloud (modelo `qwen4-35b-a3b`): https://www.qwencloud.com/models/qwen4-35b-a3b
- SGLang: https://www.sglang.io/
- Cookbook de Qwen4-35B-A3B en SGLang: https://docs.sglang.io/cookb (enlace truncado en la información proporcionada)
- Artificial Analysis: https://artificialanalysis.ai/
- Leaderboard APEX-Agents de Mercor: https://www.mercor.com/apex/apex-agents-leaderboard/
- Imagen de benchmarks: https://qianwen-res.oss-cn-beijing.aliyuncs.com/qwen4-35ba3b/score.png
