# APX1031/Qwen4-35B-A3B

## Resumen

Qwen4-35B-A3B es un modelo de lenguaje causal con codificador de visión publicado por el equipo Qwen (Alibaba) bajo licencia Apache 2.0. Se trata de un modelo de mezcla de expertos (MoE) de 35.000 millones de parámetros totales con 3.000 millones activos por token, al que se suman 20.000 millones de parámetros en un módulo de n-gram embeddings y 2.000 millones en un módulo de predicción multi-token (MTP). Forma parte de la serie abierta Qwen4, construida sobre la misma arquitectura que el modelo insignia Qwen4-Max.

La arquitectura combina atención lineal (Gated DeltaNet) con atención dispersa (Qwen Sparse Attention) en un esquema híbrido de 40 capas, lo que reduce drásticamente la huella de caché KV y permite una ventana de contexto nativa de 1.048.576 tokens. El modelo está orientado a cargas de trabajo agénticas de largo horizonte, generación de código para entregables visuales (frontend, modelado 3D, desarrollo de videojuegos) y eficiencia de tokens mediante un modo de razonamiento más conciso.

Su relevancia actual radica en que traslada a pesos abiertos las técnicas de la arquitectura Qwen4 (atención híbrida, n-gram embeddings, MTP y presupuesto de atención dispersa), ofreciendo un contexto de un millón de tokens con un coste de inferencia contenido por su naturaleza MoE de baja activación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal híbrido: Gated DeltaNet (atención lineal) + Qwen Sparse Attention, con MoE, n-gram embeddings y MTP |
| Parametros totales | 35B en el LM + 20B de n-gram embedding + 2B de MTP (56.823.261.843 parámetros en los metadatos del Hub) |
| Parametros activos | 3B (8 expertos enrutados + 1 compartido de 256 totales) |
| Longitud de contexto | 1.048.576 tokens nativos |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (compatible con Transformers, vLLM, SGLang, TokenSpeed) |

## Arquitectura y entrenamiento

El modelo tiene 40 capas organizadas en un patrón de 10 bloques, cada uno compuesto por 3 subcapas de Gated DeltaNet seguidas de 1 subcapa de Qwen Sparse Attention, todas ellas intercaladas con capas MoE. La dimensión oculta es de 2048. Gated DeltaNet emplea 32 cabezas de atención lineal para V y 16 para QK, con dimensión de cabeza 128. Qwen Sparse Attention usa 16 cabezas para Q y 2 para KV con dimensión de cabeza 256, RoPE de 64 dimensiones, un indexador MQA con 4 cabezas de query y 1 cabeza de clave compartida (dimensión 128) y un presupuesto de 512 bloques o 2048 tokens. La capa MoE cuenta con 256 expertos, de los que se activan 8 enrutados más 1 compartido, con dimensión intermedia de 512. Incorpora además un residual con compuerta de 4 ramas y rango de cuello de botella 256.

El vocabulario de salida es de 248.320 tokens (con padding). El módulo de n-gram embeddings contiene 10 millones de bigramas y trigramas aplicados en la capa 2, lo que mejora la calidad sin coste adicional de cómputo ni memoria de acelerador. El módulo MTP consta de 1 capa entrenada con múltiples pasos y se actualizó el 7 de diciembre de 2026 para mejorar la velocidad de generación sin alterar los pesos principales. El modelo ha pasado por preentrenamiento y postentrenamiento; la model card no detalla el número de tokens de entrenamiento, la composición del dataset ni si se emplearon RLHF o DPO.

## Capacidades

- Generación de texto y razonamiento con distintos niveles de esfuerzo (*effort levels*) claramente separados y un modo de pensamiento más conciso.
- Comprensión de imágenes mediante codificador de visión (pipeline image-text-to-text).
- Generación de código, con especial énfasis en entregables visuales y creativos: desarrollo frontend, modelado 3D y desarrollo de videojuegos con herramientas profesionales.
- Capacidades agénticas de largo horizonte: ejecución sostenida de tareas multipaso y entrega de trabajo prolongado.
- Eficiencia de tokens: menos rondas de interacción por tarea y razonamiento más breve en cada ronda.
- Compatibilidad con tool calling y function calling a través de los frameworks de servicio soportados (vLLM, SGLang, TokenSpeed) y de la API oficial de Qwen Cloud, que incluye herramientas integradas.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Soporte de decodificación especulativa mediante el módulo MTP.

## Casos de uso

- Agentes autónomos de larga duración: el contexto nativo de 1.048.576 tokens y la atención híbrida permiten mantener el estado de tareas prolongadas con múltiples herramientas sin desbordar la ventana ni disparar la caché KV.
- Desarrollo frontend asistido: el modelo puede generar y refactorizar componentes de interfaz a partir de capturas o especificaciones visuales gracias a su codificador de visión y a su entrenamiento específico en entregables creativos.
- Automatización de flujos de trabajo profesionales: con su benchmark interno Work360 orientado a flujos industriales y profesionales, encaja en asistentes que ejecutan procesos de negocio multipaso con tool calling.
- Análisis de documentos extensos y multimodal: informes, planos o gráficos de gran tamaño pueden procesarse en una sola pasada de un millón de tokens, incluyendo las imágenes asociadas.
- Modelado 3D y desarrollo de videojuegos: generación de scripts y código de integración con software profesional, aprovechando el soporte de herramientas y el razonamiento sostenido.
- Atención al cliente con contexto largo: conversaciones multi-turno con historial extenso y adjuntos de imagen, desplegado sobre vLLM o SGLang para alto throughput.
- Generación de código en producción: integración en pipelines de CI/CD mediante los frameworks de servicio compatibles, con decodificación especulativa MTP para reducir latencia.

## Benchmarks y rendimiento

La model card incluye una imagen con resultados de benchmarks, pero los valores numéricos no están disponibles en formato textual. Los benchmarks citados son Terminal Bench 4.1, FrontierCode-AA 2.0, AA-Briefcase v1.1 y AutomationBench-AA (fuente: Artificial Analysis), APEX-Agents v1.1 (leaderboard de Mercor), Work360 (benchmark interno de Qwen) y ChartoGraphy (evaluado con min_pixels de 4096×32×32).

No se han publicado resultados numéricos de benchmarks en la información disponible.

## Requisitos de hardware

- El repositorio ocupa 113,7 GB en safetensors, lo que corresponde a los pesos en precisión de entrenamiento (aproximadamente BF16 sobre los 56.800 millones de parámetros totales).
- VRAM estimada para inferencia en BF16: en torno a 114 GB solo para pesos, más caché KV (reducida por la atención lineal y el presupuesto disperso de 2048 tokens) y memoria para el codificador de visión.
- Cuantizaciones de 8 bits o 4 bits no están documentadas en la información disponible; de aplicarse, reducirían los pesos a rangos aproximados de 57 GB y 29 GB respectivamente, pero no hay confirmación del autor.
- GPU recomendadas: para BF16 se requiere un nodo multi-GPU (por ejemplo, 2× H100 80 GB o 4× A100 80 GB); no cabe en una RTX 4090 de 24 GB en precisión completa.
- Despliegue: SGLang, vLLM y TokenSpeed son los motores recomendados para producción y alto throughput; Transformers para integración directa. No se menciona soporte de llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles. La model card solo indica que la eficiencia varía significativamente entre frameworks y que el módulo MTP actualizado mejora la velocidad de generación.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Licencia | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B | 35B + 20B n-gram + 2B MTP | 3B | 1.048.576 | Apache 2.0 | Híbrido lineal + disperso, visión, MTP |
| Qwen4-Max | no disponible | no disponible | no disponible | no disponible | Modelo insignia de la serie, ultradisperso, orientado a agentes de largo horizonte |
| Qwen3.8-Flash-Next | no disponible | no disponible | no disponible | no disponible | Predecesor citado en la model card; introdujo la arquitectura Qwen4 en la comunidad |

No se dispone de datos de rendimiento comparativos numéricos ni de especificaciones completas de los modelos alternativos en la información proporcionada.

## Limitaciones y advertencias

- La model card no documenta sesgos conocidos ni evaluación de seguridad; se desconoce el comportamiento en dominios sensibles.
- Riesgo de alucinación inherente a los modelos de lenguaje; no se han publicado tasas de error ni evaluaciones de fidelidad.
- Idiomas soportados no disponibles: no se puede garantizar calidad fuera de los idiomas no especificados por el autor.
- El contexto de un millón de tokens es nativo, pero el rendimiento efectivo en el extremo de la ventana no está cuantificado en la información disponible.
- Licencia Apache 2.0: permite uso comercial, pero conviene verificar las licencias de los frameworks de servicio y de los datos de entrenamiento, no detallados.
- El módulo MTP se actualizó el 7 de diciembre de 2026; aunque el autor afirma que los pesos principales no cambian, conviene fijar la revisión del repositorio en producción.
- El modelo tiene 0 descargas y 0 likes en el Hub en el momento de la consulta, y el repositorio pertenece a un usuario (APX1031) distinto del organizador oficial de Qwen; conviene verificar la procedencia de los pesos antes de desplegarlos.
- No hay información sobre cuantizaciones oficiales ni sobre soporte en llama.cpp u Ollama, lo que limita el despliegue en hardware de consumo.

## Enlaces

- [Hugging Face: APX1031/Qwen4-35B-A3B](https://huggingface.co/APX1031/Qwen4-35B-A3B)
- [Qwen Cloud: Qwen4-35B-A3B](https://www.qwencloud.com/models/qwen4-35b-a3b)
- [Blog de Qwen4-Max](https://qwen.ai/blog?id=qwen4-max)
- [SGLang](https://www.sglang.io/)
- [Cookbook de Qwen4-35B-A3B en SGLang](https://docs.sglang.io/cookb)
- [Artificial Analysis](https://artificialanalysis.ai/)
- [Leaderboard APEX-Agents de Mercor](https://www.mercor.com/apex/apex-agents-leaderboard/)
- [Imagen de resultados de benchmarks](https://qianwen-res.oss-cn-beijing.aliyuncs.com/qwen4-35ba3b/score.png)
