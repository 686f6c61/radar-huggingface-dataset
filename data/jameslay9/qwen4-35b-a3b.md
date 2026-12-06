# Jameslay9/Qwen4-35B-A3B

## Resumen

Qwen4-35B-A3B es un modelo de lenguaje causal multimodal (texto e imagen) publicado bajo el identificador `Jameslay9/Qwen4-35B-A3B` en Hugging Face. Segun la model card, pertenece a la serie Qwen4 de Qwen (Alibaba), y se distribuye como un modelo post-entrenado en formato Transformers. Combina un transformer con atencion hibrida (linear attention y sparse attention) y una capa de mezcla de expertos (MoE) de grano fino, lo que le permite activar solo una fraccion de sus parametros en cada paso de inferencia.

El modelo declara 35B parametros activos sobre un total nominal de 35B, mas 20B adicionales de embeddings n-gram y 2B de MTP (multi-token prediction). Sin embargo, el recuento real de parametros en los ficheros safetensors asciende a 56.823.261.843 (unos 56,8B), lo que incluye los embeddings n-gram y el modulo MTP. Su contexto nativo es de 1.048.576 tokens, y esta disenado explicitamente para cargas de trabajo agenticas de largo horizonte, generacion de codigo y tareas profesionales sostenidas.

La relevancia actual del modelo radica en su arquitectura eficiente para secuencias largas: la combinacion de Gated DeltaNet (atencion lineal) con Qwen Sparse Attention reduce la huella de cache KV y acelera la inferencia en contextos de hasta un millon de tokens, manteniendo un coste por token bajo gracias a la esparsidad del MoE (8 expertos enrutados + 1 compartido de 256 totales).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Causal LM con vision encoder; hibrido de Gated DeltaNet (linear attention) y Qwen Sparse Attention; MoE |
| Parametros totales | 56.823.261.843 (segun safetensors); la model card declara 35B + 20B n-gram + 2B MTP |
| Parametros activos | 3B activados (8 expertos enrutados + 1 compartido de 256) |
| Longitud de contexto | 1.048.576 tokens nativos |
| Tipos de cuantizacion | no disponible (la model card no detalla esquemas; el repo contiene safetensors en BF16/FP16 presumiblemente) |
| Idiomas soportados | no disponible (la model card no lista idiomas) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (compatible con Transformers, vLLM, SGLang, TokenSpeed) |

## Arquitectura y entrenamiento

El modelo emplea una disposicion de 40 capas organizadas como 10 bloques de la forma `3 × (Gated DeltaNet → MoE) → 1 × (Qwen Sparse Attention → MoE)`. La dimension oculta es 2048. Gated DeltaNet usa 32 cabezas de atencion lineal para V y 16 para QK, con dimension de cabeza 128. Qwen Sparse Attention usa 16 cabezas para Q y 2 para KV, dimension de cabeza 256, RoPE de dimension 64, y un indexador MQA con 4 cabezas de consulta y 1 cabeza de clave compartida (dimension 128); el presupuesto de atencion es de 512 bloques o 2048 tokens. El MoE tiene 256 expertos con dimension intermedia de 512, de los que se activan 8 enrutados mas 1 compartido por token. Incluye Gated Residual con 4 ramas y rango de cuello de botella 256, y un embedding n-gram de 10.000.000 de bigramas/trigramas en la capa 2. El modulo MTP consta de 1 capa entrenada con multiples pasos.

El vocabulario (token embedding y salida LM) es de 248.320 entradas con padding. La model card indica que el modelo ha pasado por pre-entrenamiento y post-entrenamiento, pero no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas concretas de RLHF o DPO. Tampoco se especifican los datos de entrenamiento del vision encoder. La innovacion tecnica principal es la combinacion de atencion lineal y sparse attention para reducir el coste de contexto largo, junto con los embeddings n-gram (que mejoran la calidad sin coste adicional de computo ni memoria) y el MTP para decodificacion especulativa.

## Capacidades

- Generacion de texto y razonamiento de largo horizonte, orientado a tareas agenticas sostenidas.
- Comprension de imagen y texto (pipeline `image-text-to-text`), con vision encoder integrado.
- Generacion de codigo, incluido desarrollo frontend, modelado 3D y desarrollo de videojuegos con herramientas profesionales.
- Razonamiento matematico y resolucion de problemas multi-paso.
- Soporte de tool calling y function calling (la model card menciona herramientas integradas en la API oficial).
- Capacidades agenticas multi-paso, con benchmarks especificos de agentes (Terminal Bench, APEX-Agents, AutomationBench).
- Modo de razonamiento con niveles de esfuerzo ("thinking") y etiquetas think, segun la model card.
- Contexto ultra-largo de 1M tokens para documentos extensos y conversaciones prolongadas.
- Idiomas: no disponible en la informacion proporcionada.

## Casos de uso

- Agentes autonomos de largo horizonte: el modelo puede ejecutar tareas de multiples pasos con contexto de 1M tokens, manteniendo el estado de la tarea a lo largo de sesiones extensas sin perder informacion previa.
- Automatizacion de flujos de trabajo profesionales: tareas de conocimiento sostenidas (investigacion, redaccion de informes, analisis de documentos) que requieren decenas de interacciones, beneficiandose de la eficiencia de cache del atencion hibrida.
- Desarrollo de software en produccion: generacion y refactorizacion de codigo con soporte de tool calling, integrable en pipelines de CI/CD y en editores con llamadas a funciones.
- Desarrollo frontend y creativo: generacion de interfaces, modelado 3D y logica de videojuegos con herramientas profesionales, segun las capacidades declaradas en la model card.
- Analisis de documentos largos y multimodal: procesamiento de contratos, manuales tecnicos o informes con imagenes incrustadas gracias al contexto de 1M tokens y al vision encoder.
- Atencion al cliente automatizada: conversaciones multi-turno con historial largo y acceso a herramientas internas mediante function calling.
- Evaluacion y prototipado de agentes: uso de los benchmarks de agentes (Terminal Bench, APEX-Agents) como referencia para construir y validar sistemas agenticos.
- Despliegue self-hosted de alto rendimiento: servir el modelo con vLLM, SGLang o TokenSpeed para cargas de produccion con throughput elevado.

## Benchmarks y rendimiento

La model card incluye una imagen con resultados de benchmarks (Terminal Bench 4.1, FrontierCode-AA 2.0, AA-Briefcase v1.1, AutomationBench-AA, APEX-Agents v1.1, Work360 y ChartoGraphy), pero los valores numericos no estan disponibles en el texto proporcionado. No se han publicado cifras concretas de MMLU, HumanEval o GSM8K en la informacion disponible.

No se han publicado resultados de benchmarks en la informacion disponible (los valores solo aparecen en una imagen no transcrita).

## Requisitos de hardware

- VRAM estimada para inferencia: con 56,8B parametros reales, en BF16 se requieren aproximadamente 114 GB de VRAM solo para pesos; en cuantizacion de 8 bits, unos 57 GB; en 4 bits, unos 29 GB. La model card no confirma esquemas de cuantizacion oficiales.
- GPU recomendadas: para BF16, multiples A100 80GB o H100 80GB (al menos 2 GPU); para cuantizacion 4 bits, una sola A100 80GB o H100.
- Cabe en consumer GPU: en cuantizacion 4 bits podria caber en una RTX 4090 (24 GB) de forma ajustada, aunque no hay confirmacion oficial; en 8 bits o BF16 no cabe en consumer.
- Opciones de despliegue: Transformers, vLLM, SGLang y TokenSpeed, segun la model card. No se mencionan llama.cpp ni Ollama.
- Latencia y throughput estimados: no disponibles. La model card afirma mejoras de eficiencia en secuencias largas por la atencion hibrida y el MoE, pero sin cifras.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de especificaciones completas de modelos comparables en la informacion proporcionada. La model card menciona Qwen4-Max como modelo insignia de la misma serie y Qwen3.8-Flash-Next como predecesor arquitectonico, pero sin datos comparativos numericos.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Qwen4-35B-A3B | 56,8B reales (3B activos) | 1.048.576 | apache-2.0 | Hugging Face |
| Qwen4-Max | no disponible | no disponible | no disponible | blog oficial |
| Qwen3.8-Flash-Next | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- La model card no detalla sesgos conocidos; al ser un modelo entrenado con datos web a gran escala, es probable que herede sesgos de esos datos, pero no hay documentacion oficial al respecto.
- Riesgo de alucinacion inherente a los modelos de lenguaje; no se documentan medidas especificas de mitigacion.
- Idiomas soportados no declarados: no se puede confirmar el rendimiento multilingue fuera del ingles y el chino.
- La licencia apache-2.0 permite uso comercial, pero conviene verificar las condiciones de los pesos y de la API oficial de Qwen Cloud para despliegues gestionados.
- El recuento real de parametros (56,8B) difiere del nominal de la model card (35B + 20B n-gram + 2B MTP), lo que afecta a los requisitos de memoria y debe tenerse en cuenta al planificar el despliegue.
- No se especifican los esquemas de cuantizacion oficiales ni su impacto en la calidad.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y el autor (`Jameslay9`) no coincide con el organizador oficial de Qwen; conviene verificar la procedencia de los pesos antes de usarlos en produccion.
- La fecha de creacion del repositorio (2026-12-06) es posterior a la fecha actual, lo que resulta anomalo y debe tratarse con cautela.

## Enlaces

- Hugging Face: https://huggingface.co/Jameslay9/Qwen4-35B-A3B
- Blog de Qwen4-Max: https://qwen.ai/blog?id=qwen4-max
- Qwen Cloud (modelo `qwen4-35b-a3b`): https://www.qwencloud.com/models/qwen4-35b-a3b
- Qwen Cloud: https://www.qwencloud.com
- SGLang: https://www.sglang.io/
- Cookbook de SGLang para Qwen4-35B-A3B: https://docs.sglang.io/cookbook/autoregressive/Qwen/Qwen4-35B-A3B
- vLLM: https://vllm.ai/
- Artificial Analysis: https://artificialanalysis.ai/
- Leaderboard APEX-Agents de Mercor: https://www.mercor.com/apex/apex-agents-leaderboard/
- Imagen de benchmarks: https://qianwen-res.oss-cn-beijing.aliyuncs.com/qwen4-35ba3b/score.png
