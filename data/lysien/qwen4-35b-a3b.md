# lysien/Qwen4-35B-A3B

## Resumen

Qwen4-35B-A3B es un modelo de lenguaje causal multimodal (texto e imagen) publicado bajo el identificador `lysien/Qwen4-35B-A3B` en Hugging Face. Segun la model card, forma parte de la serie abierta Qwen4 y emplea una arquitectura MoE (Mixture of Experts) de tipo disperso, disenada para inferencia eficiente en contextos muy largos. El modelo combina atencion lineal (Gated DeltaNet) con atencion dispersa (Qwen Sparse Attention) y anade embeddings de n-gramas, lo que le permite alcanzar una ventana de contexto nativa de 1.048.576 tokens.

La relevancia del modelo radica en su enfoque hacia cargas de trabajo agenticas de largo horizonte: tareas que requieren multiples pasos, uso de herramientas y contexto extenso. Con 35B parametros totales y solo 3B activados por token (mas 20B de embeddings de n-gramas y 2B de MTP), busca un equilibrio entre calidad y coste de inferencia. La model card menciona mejoras en eficiencia de tokens, con razonamiento mas conciso y menos rondas de interaccion por tarea.

El repositorio tiene un tamano de 113,7 GB y, segun los datos de safetensors, contiene 56.823.261.843 parametros almacenados (incluyendo embeddings de n-gramas y MTP). La licencia declarada es Apache 2.0. No se han publicado resultados numericos de benchmarks en la informacion disponible, solo una imagen referenciada en la model card.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal con vision encoder; hibrido de atencion lineal (Gated DeltaNet) y atencion dispersa (Qwen Sparse Attention), MoE |
| Parametros totales | 35B (LM) + 20B n-gram embedding + 2B MTP; 56.823.261.843 parametros almacenados en safetensors |
| Parametros activos | 3B (8 expertos enrutados + 1 compartido de 256) |
| Longitud de contexto | 1.048.576 tokens (nativa) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (transformers) |

## Arquitectura y entrenamiento

La arquitectura es un transformer causal con vision encoder y un layout hibrido: 10 bloques de la forma 3 × (Gated DeltaNet → MoE) seguidos de 1 × (Qwen Sparse Attention → MoE), hasta un total de 40 capas. La Gated DeltaNet emplea 32 cabezas de atencion lineal para V y 16 para QK, con dimension de cabeza 128. La Qwen Sparse Attention usa 16 cabezas para Q y 2 para KV, dimension de cabeza 256, RoPE de dimension 64 y un indexador MQA con 4 cabezas de query y 1 cabeza de clave compartida; el presupuesto de atencion dispersa es de 512 bloques o 2048 tokens. La capa MoE contiene 256 expertos con dimension intermedia 512, activando 8 enrutados mas 1 compartido. Incluye ademas gated residual con 4 ramas y rango de cuello de botella 256, y una capa MTP entrenada con multiples pasos.

El modelo incorpora embeddings de n-gramas (10 millones de bigramas/trigramas en la capa 2), lo que segun la model card mejora la calidad sin coste adicional de computo ni memoria de acelerador. La dimension oculta es 2048 y el vocabulario de tokens es 248.320 (con padding). El entrenamiento incluye fases de pre-entrenamiento y post-entrenamiento, aunque la informacion disponible no detalla el numero de tokens, la composicion del dataset ni si se emplearon RLHF o DPO. Se desconoce igualmente el proceso de alineacion.

## Capacidades

- Generacion de texto y razonamiento de multiples pasos.
- Procesamiento de imagen y texto (pipeline image-text-to-text), con soporte para tareas visuales como generacion de frontend, modelado 3D y desarrollo de videojuegos segun la model card.
- Capacidades agenticas de largo horizonte: ejecucion sostenida de tareas y uso de herramientas en entornos profesionales.
- Soporte de tool calling y function calling (mencionado en el contexto de la API oficial de Qwen Cloud, con herramientas integradas).
- Razonamiento con niveles de esfuerzo diferenciados y pensamiento mas conciso (etiquetas think).
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Compatibilidad con Transformers, vLLM, SGLang y TokenSpeed.

## Casos de uso

- Desarrollo frontend asistido: el modelo puede generar y revisar codigo de interfaces web a partir de descripciones o capturas, aprovechando su encoder de vision y su contexto de 1M tokens para mantener el estado de un proyecto completo.
- Automatizacion de flujos agenticos de conocimiento: con 1M tokens de contexto y soporte de tool calling, puede encadenar busquedas, lecturas de documentos y edicion de artefactos en tareas de larga duracion.
- Analisis de documentos extensos con imagenes: informes, planos o capturas que combinan texto e imagen pueden procesarse en una sola ventana sin truncamiento.
- Asistencia en modelado 3D y videojuegos: la model card destaca su rendimiento en herramientas profesionales de creatividad visual, por lo que encaja en pipelines de generacion de assets y scripting.
- Atencion al cliente multi-turno: la ventana nativa de 1M tokens permite conservar historiales largos y documentacion de producto sin resumen intermedio.
- Procesamiento por lotes de alto rendimiento: al activar solo 3B parametros por token, es adecuado para despliegues con vLLM o SGLang donde el coste por token y la latencia importan.
- Evaluacion de codigo en CI/CD: puede integrarse como revisor automatico de cambios, con soporte de function calling para consultar repositorios o lanzar pruebas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card incluye una imagen con resultados (Terminal Bench 4.1, FrontierCode-AA 2.0, AA-Briefcase v1.1, AutomationBench-AA, APEX-Agents v1.1, Work360 y ChartoGraphy), pero los valores numericos no se han proporcionado en el texto.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial. Como referencia, los pesos almacenados suman 56.823.261.843 parametros (113,7 GB en safetensors), por lo que en BF16 se requeriria del orden de 114 GB de memoria; con cuantizacion a 8 bits, aproximadamente 57 GB, y a 4 bits, unos 28-30 GB, aunque estas cifras son estimaciones y no datos publicados.
- GPU recomendadas: para BF16, GPUs de 80 GB o multiples aceleradores (A100 80GB, H100 80GB); para cuantizacion 4 bits, podria caber en una RTX 4090 de 24 GB solo si la cuantizacion y el offload lo permiten, lo cual no esta confirmado.
- Cabe en consumer GPU: no confirmado; depende de la cuantizacion y del soporte del framework.
- Opciones de despliegue: Transformers, vLLM, SGLang, TokenSpeed y la API gestionada de Qwen Cloud.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye modelos comparables con datos verificables de parametros, contexto o rendimiento.

## Limitaciones y advertencias

- No se han publicado datos de benchmarks numericos, por lo que el rendimiento real no puede verificarse con la informacion disponible.
- Se desconocen los idiomas soportados y la composicion del dataset de entrenamiento, lo que impide evaluar sesgos linguisticos o culturales.
- Riesgo de alucinacion inherente a los modelos de lenguaje; no se documentan mecanismos de mitigacion en la model card.
- El contexto nativo de 1M tokens puede degradar la calidad en el extremo de la ventana si no se gestiona adecuadamente; no hay datos publicados sobre ello.
- Aunque la licencia es Apache 2.0, conviene verificar las condiciones de uso comercial y de los componentes (vision encoder, embeddings de n-gramas) antes de desplegar en produccion.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y el autor es `lysien`, no el organizador oficial de Qwen; conviene confirmar la procedencia y la integridad de los pesos antes de usarlos.
- No se dispone de informacion sobre cuantizaciones oficiales ni sobre el soporte de llama.cpp u Ollama.

## Enlaces

- Hugging Face: https://huggingface.co/lysien/Qwen4-35B-A3B
- Qwen Cloud (servicio oficial): https://www.qwencloud.com
- Qwen4-35B-A3B en Qwen Cloud: https://www.qwencloud.com/models/qwen4-35b-a3b
- Blog Qwen4-Max: https://qwen.ai/blog?id=qwen4-max
- Cookbook SGLang: https://docs.sglang.io/cookbook/autoregressive/Qwen/Qwen4-35B-A3B
- SGLang: https://www.sglang.io/
- vLLM: https://vllm.ai/
- Leaderboard APEX-Agents (Mercor): https://www.mercor.com/apex/apex-agents-leaderboard/
- Artificial Analysis: https://artificialanalysis.ai/
