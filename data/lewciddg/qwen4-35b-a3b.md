# LewcidDG/Qwen4-35B-A3B

## Resumen

Qwen4-35B-A3B es un modelo de lenguaje causal con codificador de visión publicado por el equipo Qwen (Alibaba) bajo licencia Apache 2.0. Se trata de un modelo Mixture-of-Experts (MoE) de 35.000 millones de parámetros totales con 3.000 millones activos por token, a los que se suman 20.000 millones de parámetros en un módulo de n-gram embeddings y 2.000 millones en un módulo de Multi-Token Prediction (MTP). El repositorio de Hugging Face, alojado por el usuario LewcidDG, contiene los pesos en formato safetensors con un tamano total de 113,7 GB y un recuento real de 56.823.261.843 parámetros.

El modelo forma parte de la familia Qwen4 y está disenado para inferencia eficiente en despliegues locales y autoalojados. Su arquitectura híbrida combina capas de atención lineal (Gated DeltaNet) con capas de atención dispersa (Qwen Sparse Attention), lo que reduce drásticamente la huella de caché y acelera la inferencia en secuencias largas. Incorpora una ventana de contexto nativa de 1.048.576 tokens, lo que lo sitúa en la categoría de modelos de contexto ultralargo.

La relevancia de este modelo radica en su orientación a tareas agénticas de largo horizonte y a la eficiencia de tokens: según la model card, reduce el número de rondas de interacción necesarias y hace el razonamiento más conciso en todos los niveles de esfuerzo. Además, incluye capacidades multimodales (image-text-to-text) gracias a su codificador de visión, lo que lo hace adecuado tanto para generación de texto y código como para tareas que requieren comprensión de imágenes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal híbrido: Gated DeltaNet (atención lineal) + Qwen Sparse Attention (atención dispersa), con MoE y n-gram embeddings |
| Parametros totales | 35B en el LM + 20B en n-gram embedding + 2B en MTP (56,8B reales en safetensors) |
| Parametros activos | 3B (8 expertos enrutados + 1 compartido de 256 totales) |
| Longitud de contexto | 1.048.576 tokens (nativo) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (compatible con Transformers, vLLM, SGLang, TokenSpeed) |

## Arquitectura y entrenamiento

El modelo emplea una arquitectura híbrida de 40 capas organizadas en un patrón de 10 bloques, cada uno compuesto por 3 subcapas de Gated DeltaNet seguidas de 1 subcapa de Qwen Sparse Attention, todas ellas intercaladas con capas MoE. La dimensión oculta es de 2048. Gated DeltaNet utiliza 32 cabezas de atención lineal para V y 16 para QK, con dimensión de cabeza 128. Qwen Sparse Attention emplea 16 cabezas para Q y 2 para KV, con dimensión de cabeza 256, dimensión de RoPE de 64 y una estructura de indexador MQA con 4 cabezas de consulta y 1 cabeza de clave compartida; el presupuesto de atención dispersa es de 512 bloques o 2048 tokens.

La capa MoE contiene 256 expertos con 8 expertos enrutados activados más 1 compartido, y dimensión intermedia de experto de 512. El modelo incorpora además un mecanismo de Gated Residual con 4 ramas y rango de cuello de botella 256, así como un módulo MTP de 1 capa entrenado con múltiples pasos para acelerar la generación. Los n-gram embeddings (bigramas y trigramas en la capa 2) anaden 10 millones de entradas que mejoran la calidad sin coste adicional de cómputo ni memoria de acelerador. El vocabulario de entrada y salida es de 248.320 tokens (con padding). No se dispone de información detallada sobre el número de tokens de entrenamiento, la composición del dataset ni las etapas de RLHF/DPO en la información proporcionada.

## Capacidades

- Generación de texto y razonamiento multi-paso con modo de pensamiento (etiquetas think) y niveles de esfuerzo diferenciados.
- Generación y comprensión de código, incluido desarrollo frontend, modelado 3D y desarrollo de videojuegos con herramientas profesionales.
- Comprensión de imágenes y texto (pipeline image-text-to-text) gracias al codificador de visión integrado.
- Capacidades agénticas de largo horizonte: ejecución sostenida de tareas y entrega de resultados a lo largo de múltiples rondas.
- Soporte de tool calling y function calling, con herramientas integradas en el servicio oficial Qwen Cloud.
- Razonamiento matemático y tareas de conocimiento profesional e industrial (evaluado en el benchmark interno Work360).
- Capacidades multilingües: no se especifican los idiomas concretos en la información disponible.
- Eficiencia de tokens mejorada: menos rondas de interacción y razonamiento más conciso por ronda.

## Casos de uso

- Atención al cliente automatizada: el modelo puede gestionar conversaciones multi-turno con contexto muy largo gracias a su ventana de 1.048.576 tokens, manteniendo el hilo de la conversación y el historial de casos sin truncamiento.
- Generación de código en producción: soporta tool calling y puede integrarse en pipelines de CI/CD para generar, revisar y corregir código, así como para tareas de desarrollo frontend y scripting.
- Agentes autónomos de largo horizonte: adecuado para flujos de trabajo que requieren planificación sostenida y ejecución de múltiples pasos, como automatización de procesos de conocimiento o investigación.
- Análisis de documentos extensos con imágenes: al combinar contexto ultralargo y codificador de visión, puede procesar informes, contratos o expedientes que incluyan gráficos y tablas.
- Asistente de desarrollo de videojuegos y 3D: la model card destaca su rendimiento en modelado 3D y desarrollo de juegos con software profesional, lo que lo hace útil para generar scripts y assets en esos entornos.
- Despliegue local autoalojado: su arquitectura eficiente en caché y su licencia Apache 2.0 permiten ejecutarlo en infraestructura propia con vLLM, SGLang o TokenSpeed para cargas de producción.
- Automatización de flujos industriales y profesionales: el benchmark Work360 sugiere su uso en tareas de conocimiento especializado dentro de sectores industriales.

## Benchmarks y rendimiento

La model card incluye una imagen con resultados de benchmarks, pero no proporciona los valores numéricos en texto. Los benchmarks mencionados son Terminal Bench 4.1, FrontierCode-AA 2.0, AA-Briefcase v1.1, AutomationBench-AA (citados de Artificial Analysis), APEX-Agents v1.1 (leaderboard de Mercor), Work360 (benchmark interno) y ChartoGraphy. No se han publicado los valores numéricos de estos resultados en la información disponible, por lo que no se presenta tabla comparativa.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial. Con 56,8B parámetros reales en safetensors y un repo de 113,7 GB, la inferencia en precisión completa requiere múltiples GPUs de alta gama; las cuantizaciones reducidas no están documentadas en la información proporcionada.
- GPU recomendadas: no especificadas en la model card. Por el tamano del repo y el número de parámetros, se requiere hardware de centro de datos (A100, H100 o similar) para pesos sin cuantizar.
- Cabe en GPU de consumo: no disponible; no se confirma que quepa en RTX 4090 u otras GPU de consumo sin cuantización agresiva no documentada.
- Opciones de despliegue: Transformers, vLLM, SGLang y TokenSpeed (recomendados para producción y alto throughput). También es compatible con endpoints de Hugging Face.
- Latencia y throughput: no disponibles. La model card indica que la eficiencia y el throughput varían significativamente entre frameworks y recomienda usar las versiones más recientes.

## Comparativa con modelos similares

No se dispone de datos de benchmarks numéricos ni de especificaciones de modelos comparables en la información proporcionada, por lo que la comparativa cuantitativa no está disponible. Cualitativamente, la model card menciona Qwen4-Max como el modelo insignia de la misma familia (ultra-sparse, orientado a aplicaciones agénticas de largo horizonte) y Qwen3.8-Flash-Next como predecesor de la arquitectura Qwen4, pero no se ofrecen parámetros, contexto ni resultados comparativos de estos modelos.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la información proporcionada.
- Riesgo de alucinación: no cuantificado; como modelo generativo, es susceptible de producir información incorrecta, especialmente en tareas de conocimiento especializado.
- Limitaciones de contexto o idioma: la lista de idiomas soportados no está disponible, por lo que no se puede garantizar cobertura multilingüe más allá de lo que indique la práctica.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero se debe conservar el aviso de licencia y atribución correspondiente.
- Caveat de producción: el repositorio tiene 0 descargas y 0 likes, y fue creado y actualizado el mismo día (2026-12-11), lo que sugiere que es un espejo o reupload reciente de los pesos oficiales; conviene verificar la integridad y procedencia antes de usarlo en producción.
- El módulo MTP se actualizó el 2026-12-07 para mejorar la velocidad de generación; según la model card, los pesos principales no cambian y la calidad de salida no debería verse afectada, pero es un cambio reciente que conviene validar.
- No se dispone de información sobre cuantizaciones oficiales ni sobre el rendimiento en GPU de consumo, lo que limita la planificación de despliegues en hardware modesto.

## Enlaces

- Hugging Face: https://huggingface.co/LewcidDG/Qwen4-35B-A3B
- Qwen Cloud (servicio oficial): https://www.qwencloud.com
- Overview del modelo en Qwen Cloud: https://www.qwencloud.com/models/qwen4-35b-a3b
- Blog de Qwen4-Max: https://qwen.ai/blog?id=qwen4-max
- SGLang: https://www.sglang.io/
- Cookbook de SGLang para Qwen4-35B-A3B: https://docs.sglang.io/cookb
- Artificial Analysis (fuente de benchmarks): https://artificialanalysis.ai/
- Leaderboard APEX-Agents de Mercor: https://www.mercor.com/apex/apex-agents-leaderboard/
