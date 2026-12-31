# csgibson/Qwen4-35B-A3B

## Resumen

Qwen4-35B-A3B es un modelo de lenguaje causal multimodal (texto e imagen) de arquitectura MoE desarrollado por el equipo Qwen (Alibaba) y distribuido en el Hub bajo la cuenta `csgibson`. Combina un transformer híbrido de atención lineal y atención dispersa con 256 expertos, de los que se activan 8 enrutados más 1 compartido, lo que da 35.000 millones de parámetros totales con solo 3.000 millones activos por token. A ello se suman 20.000 millones de parámetros de embeddings n-gram y 2.000 millones de un módulo de predicción multi-token (MTP), hasta un total de 56.823.261.843 parámetros registrados en los metadatos del Hub.

El modelo destaca por su ventana de contexto nativa de 1.048.576 tokens, habilitada por la combinación de Gated DeltaNet (atención lineal) y Qwen Sparse Attention con un presupuesto de 512 bloques o 2048 tokens, lo que reduce drásticamente la huella de caché KV y acelera la inferencia en secuencias largas. Está orientado a tareas agénticas de largo horizonte, generación de código (incluido código visual y creativo), razonamiento multi-paso y flujos de trabajo profesionales sostenidos.

Su relevancia actual radica en que traslada técnicas del modelo insignia Qwen4-Max a una familia abierta con licencia Apache 2.0, pensada para despliegue autoalojado. El repositorio, de 113,7 GB en formato safetensors y compatible con Transformers, vLLM, SGLang y TokenSpeed, se publicó el 31 de diciembre de 2026 y todavía no registra descargas ni valoraciones en el Hub.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal híbrido: Gated DeltaNet (atención lineal) + Qwen Sparse Attention, con capas MoE y embeddings n-gram |
| Parametros totales | 56,82 mil millones (35B de LM + 20B de embeddings n-gram + 2B de MTP) |
| Parametros activos | 3B (8 expertos enrutados + 1 compartido de 256) |
| Longitud de contexto | 1.048.576 tokens nativos |
| Tipos de cuantizacion | No disponible (no se especifican en la model card) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (compatible con Transformers) |

Datos arquitectónicos adicionales: dimensión oculta de 2048, 40 capas con un patrón de 10 × (3 × (Gated DeltaNet → MoE) → 1 × (Qwen Sparse Attention → MoE)), vocabulario de 248.320 tokens (con padding), 10.000.000 embeddings n-gram (bigramas y trigramas en la capa 2), 32 cabezas de atención lineal para V y 16 para QK con dimensión 128, 16 cabezas Q y 2 KV de dimensión 256 en la atención dispersa, y una dimensión intermedia de experto de 512. Incluye un módulo MTP de 1 capa entrenado con múltiples pasos y una residual con puerta de 4 ramas y rango de cuello de botella 256.

## Arquitectura y entrenamiento

Qwen4-35B-A3B emplea un diseño híbrido que alterna capas de Gated DeltaNet, una atención lineal con memoria recurrente, con capas de Qwen Sparse Attention. En estas últimas, un indexador MQA (4 cabezas de consulta y 1 cabeza clave compartida, dimensión 128) selecciona los bloques relevantes con un presupuesto fijo de 512 bloques o 2048 tokens, lo que permite atender secuencias de más de un millón de tokens manteniendo un coste de caché reducido. Cada bloque atencio-MoE va seguido de un MoE de 256 expertos, de los que se activan 9 por token (8 enrutados y 1 compartido). Los embeddings n-gram en la capa 2 aportan señal adicional sin incrementar el coste de cómputo ni de memoria del acelerador, y una residual con puerta de 4 ramas mejora el flujo de gradientes.

El modelo se ha entrenado en dos fases: preentrenamiento y postentrenamiento. La model card no especifica el número de tokens de entrenamiento, la composición del dataset ni el uso de RLHF o DPO. Sí indica que el módulo MTP se entrenó con múltiples pasos para acelerar la generación mediante decodificación especulativa, y que el 7 de diciembre de 2026 se actualizó dicho módulo para mejorar la velocidad sin modificar los pesos principales, por lo que la calidad de salida no se ve afectada. Incluye además un codificador de visión, lo que confirma su naturaleza multimodal texto-imagen.

## Capacidades

- Generación de texto y razonamiento multi-paso con niveles de esfuerzo de razonamiento más concisos y mejor diferenciados.
- Codificación, incluidos frontend, modelado 3D y desarrollo de videojuegos con herramientas y software profesionales.
- Capacidades de visión: entrada de imágenes combinada con texto (pipeline `image-text-to-text`), con soporte para tareas de gráficos y visualización.
- Capacidades agénticas de largo horizonte: ejecución de tareas sostenidas con menor número de rondas de interacción.
- Integración con herramientas y function calling mediante API gestionada con herramientas oficiales integradas.
- Despliegue en frameworks de inferencia de alto rendimiento (Transformers, vLLM, SGLang, TokenSpeed).
- Procesamiento de contextos muy largos de hasta 1.048.576 tokens nativos.
- Decodificación especulativa mediante el módulo MTP.

## Casos de uso

- Atención al cliente automatizada: la ventana de 1.048.576 tokens permite mantener conversaciones multi-turno con historial extenso y documentos de soporte anexos sin truncamiento, reduciendo la pérdida de contexto en sesiones largas.
- Generación de código en producción: el soporte de function calling y su naturaleza agéntica permiten integrarlo en pipelines de CI/CD, revisión de código y automatización de despliegues, incluyendo tareas de desarrollo de frontend y scripting.
- Agentes autónomos de largo horizonte: el modelo está optimizado para tareas sostenidas en las que debe planificar, ejecutar y corregir múltiples pasos con herramientas externas, gracias a su eficiencia de tokens y menor número de rondas.
- Análisis de documentos extensos: con un millón de tokens de contexto, resulta adecuado para revisión de contratos, jurisprudencia, informes financieros o bases de código completas sin necesidad de segmentar en chunks.
- Asistentes con entrada de imagen: la combinación de codificador visual con texto permite responder preguntas sobre capturas de pantalla, maquetas de interfaz, gráficos de dashboards o documentación técnica con figuras.
- Automatización de flujos de trabajo profesionales: su entrenamiento orientado a flujos de conocimiento industrial y administrativo lo hace apto para tareas estructuradas repetitivas como extracción de datos, resúmenes de incidencias o generación de informes.
- Modelado 3D y gamedev asistido: la model card señala mejoras específicas en desarrollo creativo con software profesional, útil en prototipado de escenas, generación de scripts de motor y herramientas internas.

## Benchmarks y rendimiento

La model card incluye una imagen con resultados de benchmarks (`score.png`) cuyos valores numéricos no aparecen en el texto disponible, por lo que no es posible transcribirlos con rigor. Los conjuntos evaluados citados son:

- Terminal Bench 4.1, FrontierCode-AA 2.0, AA-Briefcase v1.1 y AutomationBench-AA (fuente: Artificial Analysis).
- APEX-Agents v1.1 (leaderboard de Mercor).
- Work360 (benchmark interno de Qwen para flujos industriales y profesionales).
- Chartography (evaluación con `min_pixels` fijado a 4096×32×32).

No se han publicado en la información disponible resultados numéricos de MMLU, HumanEval o GSM8K para este modelo, ni una tabla comparativa con modelos similares.

## Requisitos de hardware

- El repositorio pesa 113,7 GB en safetensors; los 56,82 mil millones de parámetros totales implican que la carga completa en precisión nativa (bf16) requiere del orden de 113 GB de memoria, incluyendo el codificador de visión, no apta para GPU de consumidor.
- Con cuantización a 8 bits la huella se situaría alrededor de 57 GB, y a 4 bits en torno a 29-30 GB (estimaciones a partir del número de parámetros; la model card no publica cuantizaciones oficiales).
- Para inferencia en bf16 se recomiendan GPU de centro de datos como H100 (80 GB) o A100 80 GB, potencialmente con tensor parallelism. Para cuantizaciones de 4 bits, GPU de 24-48 GB como RTX 4090 o A6000 podrían ser suficientes junto con offloading.
- Opciones de despliegue: Transformers, vLLM, SGLang y TokenSpeed, según la model card. llama.cpp u Ollama no se mencionan explícitamente.
- Latencia y throughput: no disponibles. La model card indica únicamente que la eficiencia varía significativamente entre frameworks y recomienda usar las versiones más recientes, así como emplear SGLang, vLLM o TokenSpeed en cargas de producción.
- Existe además una API gestionada en Qwen Cloud con la denominación `qwen4-35b-a3b`, que evita la gestión de infraestructura.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Qwen4-35B-A3B | 56,8B totales / 3B activos | 1.048.576 tokens | Apache 2.0 | Hub y Qwen Cloud |
| Qwen4-Max | No disponible | No disponible | No disponible | Qwen Cloud / API |
| Alternativas de arquitectura MoE de la misma serie | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos suficientes en la información proporcionada para comparar rendimiento numérico con modelos de la misma categoría. El único modelo comparable mencionado es Qwen4-Max, del que la model card solo indica que es un modelo ultra-disperso orientado a aplicaciones agénticas de largo horizonte y que comparte arquitectura y técnicas de entrenamiento.

## Limitaciones y advertencias

- El modelo es un MoE denso en expertos (256) y su huella total de 56,82 mil millones de parámetros requiere hardware de centro de datos para ejecución en precisión completa; no cabe en GPU de consumidor sin cuantización.
- No se publican tipos de cuantización oficiales, ni resultados numéricos de benchmarks, ni datos de sesgos o alucinación en la información disponible.
- Los idiomas soportados no están documentados; no se garantiza un rendimiento multilingüe uniforme.
- La licencia Apache 2.0 permite uso comercial, pero la model card no detalla restricciones adicionales ni exenciones.
- La model card advierte de que la eficiencia y el throughput varían de forma significativa entre frameworks de inferencia y recomienda versiones recientes para asegurar compatibilidad.
- El repositorio figura bajo la cuenta de un usuario (`csgibson`), no en la cuenta oficial de Qwen; conviene verificar la procedencia de los pesos antes de usarlos en producción.
- El módulo MTP experimentó una actualización sposterior a la publicación inicial; la documentación indica que los pesos principales no cambian, pero los usuarios deben estar atentos a versiones futuras del repo.
- La cobertura real de la ventana de contexto de un millón de tokens puede degradarse en tareas que exijan recuperación precisa de extremo a extremo, al depender de la selección de bloques por el indexador.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/csgibson/Qwen4-35B-A3B
- Qwen Cloud (API gestionada): https://www.qwencloud.com
- Overview de Qwen4-35B-A3B en Qwen Cloud: https://www.qwencloud.com/models/qwen4-35b-a3b
- Blog de Qwen4-Max: https://qwen.ai/blog?id=qwen4-max
- SGLang: https://www.sglang.io/
- Cookbook de Qwen4-35B-A3B en SGLang: https://docs.sglang.io/cookb
- Artificial Analysis: https://artificialanalysis.ai/
- Leaderboard APEX-Agents (Mercor): https://www.mercor.com/apex/apex-agents-leaderboard/
