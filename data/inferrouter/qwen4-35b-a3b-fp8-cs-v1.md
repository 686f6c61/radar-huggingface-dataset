# inferRouter/Qwen4-35B-A3B-FP8-CS-v1

## Resumen

Qwen4-35B-A3B-FP8-CS-v1 es una cuantizacion en FP8 del modelo Qwen4-35B-A3B, publicado por el usuario inferRouter sobre los pesos post-entrenados del modelo base de Qwen. Se trata de un modelo causal con codificador de vision, disenado para tareas image-text-to-text, que combina una arquitectura hibrida de atencion lineal (Gated DeltaNet) y atencion dispersa (Qwen Sparse Attention) con un Mixture of Experts de 256 expertos. El modelo base activa 3.000 millones de parametros de los 35.000 millones del language model, a los que se suman 20.000 millones de parametros de n-gram embeddings y 2.000 millones del modulo MTP, alcanzando los 56.823 millones de parametros totales en el checkpoint safetensors.

La relevancia de esta version radica en dos factores. Por un lado, el contexto nativo de 1.048.576 tokens, habilitado por la arquitectura hibrida de atencion, lo que reduce drasticamente la huella de cache KV en escenarios de secuencias largas. Por otro, la cuantizacion FP8 reduce el peso del repositorio a 60,2 GB y permite desplegarlo en infraestructura con menos memoria que el modelo original, manteniendo compatibilidad con Transformers, vLLM, SGLang y TokenSpeed.

El modelo esta orientado a cargas de trabajo agenticas de largo horizonte: codigo, tareas multi-paso, desarrollo frontend, modelado 3D y flujos de trabajo profesionales. La licencia Apache 2.0 facilita su adopcion comercial. Esta ficha describe la informacion disponible del checkpoint cuantizado y del modelo base referenciado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Causal LM con vision encoder; hibrida Gated DeltaNet (atencion lineal) + Qwen Sparse Attention + MoE |
| Parametros totales | 56.823.261.843 (35B LM + 20B n-gram embedding + 2B MTP) |
| Parametros activos | 3B en el language model (8 expertos enrutados + 1 compartido de 256) |
| Longitud de contexto | 1.048.576 tokens nativos |
| Tipos de cuantizacion | FP8 (checkpoint publicado); el modelo base admite otras cuantizaciones no detalladas |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (Transformers) |

## Arquitectura y entrenamiento

El language model tiene 40 capas organizadas en un layout de 10 bloques, cada uno compuesto por 3 sub-bloques de Gated DeltaNet seguidos de MoE y 1 sub-bloque de Qwen Sparse Attention seguido de MoE. La Gated DeltaNet emplea 32 cabezas de atencion lineal para V y 16 para QK, con dimension de cabeza 128. La Qwen Sparse Attention usa 16 cabezas para Q y 2 para KV, dimension de cabeza 256, RoPE de 64 dimensiones y un indexer con estructura MQA de 4 cabezas de query y 1 de key compartida, con un presupuesto de 512 bloques o 2048 tokens. La dimension oculta es 2048 y el embedding de tokens es 248320 (con padding).

El MoE cuenta con 256 expertos de dimension intermedia 512, de los que se activan 8 enrutados mas 1 compartido. Incorpora n-gram embeddings de 10 millones de bigramas y trigramas en la capa 2, un gated residual con 4 ramas y rango de cuello de botella 256, y un modulo MTP de 1 capa entrenado con multiples pasos, actualizado el 7 de diciembre de 2026 para mejorar la velocidad de generacion sin alterar los pesos principales. El modelo base paso por pre-entrenamiento y post-entrenamiento; la model card no detalla el numero de tokens, la composicion del dataset ni si se aplico RLHF o DPO.

## Capacidades

- Generacion de texto y razonamiento en tareas de largo horizonte, con modos de esfuerzo de pensamiento (thinking) claramente separados y mas concisos que en generaciones anteriores.
- Comprension de imagenes y texto (pipeline image-text-to-text) mediante codificador de vision.
- Codigo y desarrollo de software, con enfasis en entregables visuales y creativos: frontend, modelado 3D y desarrollo de videojuegos con herramientas profesionales.
- Capacidades agenticas multi-paso y uso sostenido de herramientas en flujos de trabajo prolongados.
- Eficiencia de tokens mejorada: menos rondas de interaccion por tarea y razonamiento mas breve en cada ronda.
- Contexto muy largo de hasta 1.048.576 tokens para documentos extensos y sesiones agenticas prolongadas.
- Compatibilidad con motores de servicio como Transformers, vLLM, SGLang y TokenSpeed.
- Capacidades multilingues: no disponible en la informacion proporcionada.

## Casos de uso

- Desarrollo frontend asistido: el modelo puede generar y refactorizar componentes de interfaz a partir de descripciones e imagenes de referencia, aprovechando su codificador de vision y su contexto de 1M de tokens para mantener coherencia en proyectos grandes.
- Agentes de codigo de largo horizonte: con soporte para flujos multi-paso y tool calling, puede integrarse en pipelines de CI/CD para tareas de correccion, generacion de tests y revision de cambios a lo largo de sesiones extensas.
- Modelado 3D y prototipado de videojuegos: la model card destaca su rendimiento en entregables creativos con software profesional, adecuado para generar scripts y assets descritos en texto o imagen.
- Analisis de documentos extensos con imagenes: gracias al contexto nativo de 1.048.576 tokens y al encoder de vision, puede procesar manuales, informes o repositorios completos con figuras y tablas en una sola sesion.
- Automatizacion de flujos de trabajo profesionales: el modelo esta disenado para tareas de knowledge work sostenidas, como extraccion de datos, redaccion de informes y coordinacion de subtareas con herramientas.
- Asistencia en atencion al cliente tecnica: su contexto largo permite mantener conversaciones multi-turno con historial extenso y documentacion adjunta, reduciendo la perdida de contexto.
- Despliegue self-hosted con FP8: la cuantizacion FP8 y la compatibilidad con vLLM y SGLang permiten servir el modelo en infraestructura propia con menor huella de memoria que el checkpoint original.

## Benchmarks y rendimiento

La model card incluye una imagen con resultados de benchmarks (Terminal Bench 4.1, FrontierCode-AA 2.0, AA-Briefcase v1.1, AutomationBench-AA, APEX-Agents v1.1, Work360 y ChartoGraphy), pero los valores numericos no estan disponibles en formato textual en la informacion proporcionada. No se han publicado resultados numericos de benchmarks en la informacion disponible; no se reproducen cifras para no inventar datos.

## Requisitos de hardware

- VRAM estimada para inferencia: el repositorio FP8 ocupa 60,2 GB, por lo que se necesita al menos esa cantidad de memoria para cargar los pesos completos; con overhead de cache KV y activaciones, se recomienda 80 GB o mas por instancia.
- GPU recomendadas: H100 80 GB, A100 80 GB o GPUs con 96 GB o mas para el checkpoint FP8 completo. El contexto de 1M de tokens incrementa la demanda de memoria de cache, aunque la atencion lineal y dispersa reducen su huella frente a atencion densa.
- GPU de consumo: no cabe en GPUs consumer de 24 GB (RTX 4090) en FP8 sin cuantizaciones adicionales no publicadas; se requeriria una cuantizacion mas agresiva no disponible en este repositorio.
- Opciones de despliegue: Transformers, vLLM, SGLang y TokenSpeed, segun la model card; tambien se menciona la API gestionada de Qwen Cloud con el nombre `qwen4-35b-a3b`.
- Latencia y throughput: no disponibles en la informacion proporcionada; la model card indica que la eficiencia varia significativamente entre frameworks y recomienda usar las versiones mas recientes.

## Comparativa con modelos similares

| Modelo | Parametros totales / activos | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Qwen4-35B-A3B-FP8-CS-v1 | 56,8B / 3B (LM) | 1.048.576 | Apache 2.0 | Hugging Face (este repo) |
| Qwen4-35B-A3B (base) | 35B LM + 20B n-gram + 2B MTP / 3B | 1.048.576 | Apache 2.0 | Hugging Face, Qwen Cloud |
| Qwen4-Max | no disponible | no disponible | no disponible | Blog de Qwen |
| Qwen3.8-Flash-Next | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de rendimiento comparativo numerico en la informacion proporcionada para establecer una comparativa cuantitativa con alternativas.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la informacion proporcionada; al ser un modelo entrenado con datos web, es previsible que herede sesgos de esos datos, aunque no se documentan.
- Riesgo de alucinacion: no cuantificado en la model card; como todo LLM generativo, puede producir contenido facticamente incorrecto, especialmente en tareas de conocimiento especializado.
- Idiomas soportados: no disponibles; no se puede garantizar calidad fuera de los idiomas no especificados.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene revisar las condiciones del modelo base y de los componentes de terceros.
- Cuantizacion FP8: puede introducir degradacion de calidad respecto al modelo original; la model card no publica comparativas de calidad entre FP8 y los pesos completos.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: no hay evidencia de validacion comunitaria ni de pruebas independientes de esta cuantizacion concreta.
- El modulo MTP se actualizo el 7 de diciembre de 2026; aunque la model card afirma que los pesos principales no cambian, conviene verificar la version para reproducibilidad.
- Contexto de 1M de tokens: aunque es nativo, el rendimiento en el extremo de la ventana puede degradarse y el coste de cache KV sigue siendo significativo en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/inferRouter/Qwen4-35B-A3B-FP8-CS-v1
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Blog de Qwen4-Max: https://qwen.ai/blog?id=qwen4-max
- Qwen Cloud, modelo qwen4-35b-a3b: https://www.qwencloud.com/models/qwen4-35b-a3b
- Qwen Cloud: https://www.qwencloud.com
- SGLang: https://www.sglang.io/
- Artificial Analysis: https://artificialanalysis.ai/
- Leaderboard APEX-Agents de Mercor: https://www.mercor.com/apex/apex-agents-leaderboard/
