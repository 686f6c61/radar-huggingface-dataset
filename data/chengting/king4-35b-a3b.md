# chengting/King4-35B-A3B

## Resumen

King4-35B-A3B es un modelo multimodal de tipo image-text-to-text publicado por el usuario chengting en Hugging Face bajo licencia Apache 2.0. La model card lo presenta internamente como Qwen4-35B-A3B, es decir, un modelo de la familia Qwen4 en su variante MoE dispersa de 35B de parametros con 3B activos. Combina un encoder de vision con un modelo de lenguaje causal e incorpora una arquitectura hibrida de atencion lineal y atencion dispersa, disenada para escenarios de secuencias muy largas con una ventana de contexto nativa de 1.048.576 tokens.

El modelo destaca por su diseno de eficiencia: usa capas Gated DeltaNet (atencion lineal) combinadas con Qwen Sparse Attention, un MoE de 256 expertos con 8 enrutados mas 1 compartido, embeddings n-gram de 10 millones de entradas e una cabeza MTP (multi-token prediction) de 2B parametros. Segun los datos de safetensors, el repositorio contiene 56.823.261.843 parametros totales y ocupa 113,7 GB, lo que incluye los pesos del LM, los embeddings n-gram y la cabeza MTP.

Es relevante porque apunta a cargas de trabajo agenticas de largo horizonte y a generacion de codigo con salidas visuales (frontend, modelado 3D, desarrollo de videojuegos), con un enfasis declarado en eficiencia de tokens y reduccion del coste por tarea. No obstante, el repositorio no incluye informacion sobre idiomas soportados, datos de entrenamiento detallados ni resultados de benchmarks en formato legible (solo una imagen), por lo que muchas especificaciones quedan como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal hibrido con vision encoder: capas Gated DeltaNet (atencion lineal) y Qwen Sparse Attention, MoE, n-gram embeddings y MTP |
| Parametros totales | 56.823.261.843 (incluye 35B del LM, 20B de embeddings n-gram y 2B de MTP) |
| Parametros activos | 3B (8 expertos enrutados + 1 compartido por token) |
| Longitud de contexto | 1.048.576 tokens nativos |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (formato Transformers) |

## Arquitectura y entrenamiento

La arquitectura es un LM causal con encoder de vision. El backbone consta de 40 capas con un layout de 10 bloques, cada uno compuesto por 3 subcapas de Gated DeltaNet seguidas de 1 subcapa de Qwen Sparse Attention. Gated DeltaNet usa 32 cabezas de atencion lineal para V y 16 para QK, con dimension de cabeza 128. Qwen Sparse Attention emplea 16 cabezas para Q y 2 para KV, dimension de cabeza 256, RoPE de dimension 64 y un indexador MQA con 4 cabezas de query y 1 cabeza de clave compartida, con un presupuesto de 512 bloques o 2048 tokens. La dimension oculta es 2048, el embedding de tokens es de 248.320 (padding) y el MoE tiene 256 expertos con dimension intermedia 512. Ademas incluye Gated Residual con 4 ramas y rango de cuello de botella 256, y una capa MTP entrenada con multiples pasos.

El entrenamiento declarado es en dos fases, pre-entrenamiento y post-entrenamiento, pero la model card no detalla el numero de tokens, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO. La innovacion tecnica principal es la combinacion de atencion lineal y atencion dispersa para reducir la huella de cache y acelerar la inferencia en secuencias largas, junto con los embeddings n-gram (bigramas y trigramas en la capa 2) que mejoran la calidad sin coste adicional de computo o memoria de acelerador. La MTP permite decodificacion especulativa y mejora del throughput.

## Capacidades

- Generacion de texto y razonamiento de largo horizonte, orientada a tareas agenticas sostenidas.
- Comprension de imagenes y generacion de texto a partir de ellas (pipeline image-text-to-text).
- Generacion de codigo, con enfasis declarado en frontend, modelado 3D y desarrollo de videojuegos con herramientas profesionales.
- Razonamiento matematico y resolucion de problemas multi-paso (sin datos cuantitativos publicados).
- Soporte de tool calling y function calling (mencionado de forma implicita via herramientas oficiales en la API de Qwen Cloud).
- Capacidades agenticas multi-paso y uso de herramientas en entornos de trabajo profesional.
- Modo de pensamiento con niveles de esfuerzo configurables ("thinking mode" y niveles de esfuerzo segun la model card).
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Contexto extremo de hasta 1.048.576 tokens para documentos y trayectorias largas.

## Casos de uso

- Atencion al cliente automatizada: el modelo puede gestionar conversaciones multi-turno con contexto muy largo gracias a su ventana de 1.048.576 tokens, manteniendo el hilo de incidencias extensas sin truncar historial.
- Generacion de codigo en produccion: su soporte de tool calling y su entrenamiento orientado a codigo permiten integrarlo en pipelines de CI/CD para revision de parches, generacion de tests y refactorizacion asistida.
- Desarrollo de frontend y prototipado visual: al ser multimodal, puede recibir capturas o mockups y generar componentes de interfaz coherentes con el diseno.
- Agentes de automatizacion de flujos de trabajo: su capacidad agentica de largo horizonte encaja en tareas que requieren multiples pasos, como extraccion de datos, validacion y generacion de informes.
- Analisis de documentos extensos: con contexto de un millon de tokens puede procesar contratos, expedientes o bases de codigo completas en una sola pasada sin troceado.
- Asistencia en modelado 3D y videojuegos: la model card menciona soporte para herramientas profesionales en estos dominios, util para generar scripts, assets descriptivos y logica de juego.
- Procesamiento de imagenes en pipelines de documentacion: al ser image-text-to-text, puede describir diagramas, extraer informacion de capturas y generar documentacion tecnica a partir de ellas.

## Benchmarks y rendimiento

La model card referencia una imagen con resultados de benchmarks (Terminal Bench 4.1, FrontierCode-AA 2.0, AA-Briefcase v1.1, AutomationBench-AA, APEX-Agents v1.1, Work360 y ChartoGraphy), pero no incluye los valores numericos en texto. No se han publicado resultados de benchmarks en la informacion disponible en formato tabular.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial. Con 56.823.261.843 parametros totales en safetensors, la carga en precision completa (BF16) requeriria aproximadamente 113 GB de VRAM; en cuantizacion de 8 bits, alrededor de 57 GB; en 4 bits, alrededor de 28-30 GB, aunque estas cifras son estimaciones y no estan confirmadas por el autor.
- GPU recomendadas: para precision completa, H100 80 GB en configuracion multi-GPU o A100 80 GB; para cuantizacion agresiva, RTX 4090 24 GB o RTX 5090 podrian ser viables, aunque sin confirmacion oficial.
- Cabe en consumer GPU: previsiblemente solo con cuantizacion de 4 bits en GPUs de 24 GB o mas, sujeto a verificacion.
- Opciones de despliegue: Transformers, vLLM, SGLang y TokenSpeed, segun la model card. No se menciona soporte explicito de llama.cpp u Ollama.
- Latencia y throughput: no disponibles. La arquitectura esta disenada para reducir la huella de cache y acelerar la inferencia en secuencias largas, pero no se publican cifras.

## Comparativa con modelos similares

No se dispone de datos de rendimiento ni de especificaciones completas de modelos comparables en la informacion proporcionada. La model card menciona Qwen4-Max como modelo insignia de la misma familia y Qwen3.8-Flash-Next como predecesor, pero sin tablas comparativas de parametros, contexto o licencia.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| King4-35B-A3B (Qwen4-35B-A3B) | 35B (3B activos) + 20B n-gram + 2B MTP | 1.048.576 | Apache 2.0 | Hugging Face |
| Qwen4-Max | no disponible | no disponible | no disponible | API Qwen Cloud / blog |
| Qwen3.8-Flash-Next | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- La model card no detalla sesgos conocidos ni evaluaciones de seguridad; se desconoce el comportamiento en dominios sensibles.
- Riesgo de alucinacion inherente a los modelos generativos; no se publican tasas de error ni evaluaciones de factualidad.
- Idiomas soportados no declarados: no se puede garantizar calidad multilingue fuera del ingles y el chino.
- El repositorio tiene 0 descargas y 0 likes, y fue creado y actualizado el mismo dia (2026-12-04), lo que sugiere que es una publicacion reciente y sin validacion comunitaria.
- El autor del repositorio (chengting) no coincide con el organizador oficial de Qwen; conviene verificar la procedencia de los pesos antes de usarlos en produccion.
- La licencia Apache 2.0 permite uso comercial, pero no se incluyen terminos adicionales ni garantias.
- El contexto de un millon de tokens puede implicar costes elevados de memoria y latencia si no se usa un motor de serving optimizado (SGLang, vLLM o TokenSpeed).
- No se dispone de informacion sobre cuantizaciones oficiales ni sobre el soporte en llama.cpp u Ollama.

## Enlaces

- Hugging Face: https://huggingface.co/chengting/King4-35B-A3B
- Blog de Qwen4-Max: https://qwen.ai/blog?id=qwen4-max
- Qwen Cloud (modelo qwen4-35b-a3b): https://www.qwencloud.com/models/qwen4-35b-a3b
- Qwen Cloud: https://www.qwencloud.com
- SGLang: https://www.sglang.io/
- Cookbook de SGLang para Qwen4-35B-A3B: https://docs.sglang.io/cookbook/autoregressive/Qwen/Qwen4-35B-A3B
- vLLM: https://vllm.ai/
- Artificial Analysis: https://artificialanalysis.ai/
- Leaderboard APEX-Agents de Mercor: https://www.mercor.com/apex/apex-agents-leaderboard/
