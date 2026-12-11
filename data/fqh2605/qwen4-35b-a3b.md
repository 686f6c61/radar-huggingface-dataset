# fqh2605/Qwen4-35B-A3B

## Resumen

Qwen4-35B-A3B es un modelo de lenguaje causal con codificador de vision publicado por fqh2605 en Hugging Face, basado en la arquitectura Qwen4 de Alibaba. Se trata de un modelo Mixture of Experts (MoE) con 35.000 millones de parametros totales de los que solo se activan 3.000 millones por token, a los que se suman 20.000 millones de parametros en embeddings n-gram y 2.000 millones en un modulo de prediccion multi-token (MTP). El repositorio en safetensors suma 56.823.261.843 parametros reales y 113,7 GB de pesos.

El modelo resuelve el problema de la inferencia eficiente en contextos largos y flujos agenticos de horizonte extendido: combina atencion lineal (Gated DeltaNet) con atencion dispersa (Qwen Sparse Attention) para reducir el coste del cache KV y permitir una ventana nativa de 1.048.576 tokens. Esta disenado para tareas de productividad profesional sostenidas, generacion de codigo y entregables visuales (frontend, modelado 3D, desarrollo de videojuegos).

Es relevante porque traslada a pesos abiertos las tecnicas del modelo insignia Qwen4-Max, con licencia Apache 2.0 y compatibilidad con Transformers, vLLM, SGLang y TokenSpeed. El pipeline declarado es image-text-to-text, por lo que admite entradas multimodales de imagen y texto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal hibrido: Gated DeltaNet (atencion lineal) + Qwen Sparse Attention + MoE, con embeddings n-gram y MTP |
| Parametros totales | 56.823.261.843 (safetensors); 35B en el LM + 20B de embeddings n-gram + 2B de MTP |
| Parametros activos | 3B (8 expertos enrutados + 1 compartido por token) |
| Longitud de contexto | 1.048.576 tokens nativos |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (Transformers); compatible con vLLM, SGLang y TokenSpeed |

## Arquitectura y entrenamiento

El modelo sigue un layout de 40 capas organizado en 10 bloques de la forma 3 x (Gated DeltaNet -> MoE) seguido de 1 x (Qwen Sparse Attention -> MoE). La Gated DeltaNet emplea 32 cabezas de atencion lineal para V y 16 para QK con dimension de cabeza 128. La Qwen Sparse Attention usa 16 cabezas para Q y 2 para KV, dimension de cabeza 256, RoPE de 64 dimensiones y un indexador MQA con 4 cabezas de consulta y 1 cabeza de clave compartida, con un presupuesto de 512 bloques o 2048 tokens. La capa MoE contiene 256 expertos con 8 enrutados mas 1 compartido activos por token y dimension intermedia de experto de 512. La dimension oculta es 2048, el embedding de tokens es de 248.320 entradas (con padding) y el embedding n-gram alcanza 10.000.000 de bigramas y trigramas en la capa 2. Incorpora ademas residual con compuerta de 4 ramas y rango de cuello de botella 256.

El entrenamiento cubre fases de preentrenamiento y postentrenamiento, e incluye un modulo MTP de 1 capa entrenado con multiples pasos. La model card no detalla el volumen de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas concretas de RLHF o DPO. La actualizacion del 7 de diciembre de 2026 mejoro el modulo MTP para acelerar la generacion sin modificar los pesos principales. La innovacion mas destacable es la combinacion de atencion lineal y dispersa, que reduce drasticamente la huella del cache KV en secuencias largas, junto con los embeddings n-gram que mejoran la calidad sin coste adicional de computo ni memoria de acelerador.

## Capacidades

- Generacion de texto y razonamiento multi-turno con ventana nativa de 1.048.576 tokens.
- Procesamiento de imagen y texto (pipeline image-text-to-text) mediante codificador de vision.
- Codigo y desarrollo de software, con enfasis declarado en frontend, modelado 3D y desarrollo de videojuegos con herramientas profesionales.
- Capacidades agenticas de horizonte largo para tareas de productividad sostenida.
- Modo de razonamiento con niveles de esfuerzo ("effort levels") claramente separados y thinking mas conciso.
- Prediccion multi-token (MTP) para acelerar la decodificacion.
- Compatibilidad con motores de servicio de alto rendimiento (vLLM, SGLang, TokenSpeed).
- Soporte de tool calling y function calling: no confirmado explicitamente en la informacion disponible.
- Idiomas soportados: no disponible.

## Casos de uso

- Desarrollo frontend asistido: el modelo puede generar y refactorizar componentes completos manteniendo el contexto de un repositorio extenso gracias a la ventana de 1M tokens y a la atencion dispersa que abarata el cache.
- Agentes de automatizacion de flujos de trabajo: su capacidad agentica de horizonte largo permite encadenar multiples pasos con pocas rondas de interaccion, reduciendo el coste total por tarea.
- Analisis de documentos extensos con imagenes: al combinar codificador de vision y contexto de 1M tokens puede procesar informes, graficos y tablas en una sola pasada.
- Generacion de codigo en produccion: desplegado con vLLM o SGLang, el bajo numero de parametros activos (3B) permite alto throughput en GPUs de gama alta para pipelines de CI/CD.
- Asistencia en modelado 3D y desarrollo de videojuegos: la model card destaca su rendimiento en entregables creativos con software profesional, util para generar scripts de herramientas DCC o logica de juego.
- Despliegue autoalojado en local: con 3B parametros activos y soporte de cuantizacion (aunque no documentada), es candidato para inferencia en estaciones de trabajo con GPU consumer de gran VRAM.
- Atencion al cliente automatizada: conversaciones multi-turno con historial largo sin truncamiento gracias a la ventana de 1M tokens.

## Benchmarks y rendimiento

La model card incluye una imagen de resultados (`score.png`) sin valores numericos textuales. Los benchmarks citados son Terminal Bench 4.1, FrontierCode-AA 2.0, AA-Briefcase v1.1 y AutomationBench-AA (fuente Artificial Analysis), APEX-Agents v1.1 (leaderboard de Mercor), Work360 (benchmark propio) y ChartoGraphy (con min_pixels 4096x32x32). No se han publicado los valores numericos en la informacion disponible, por lo que no se presenta tabla comparativa.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial. Los pesos en safetensors ocupan 113,7 GB en precision de entrenamiento; en cuantizacion de 8 bits se estimarian en torno a 57 GB y en 4 bits en torno a 28-30 GB, aunque estos calculos son estimaciones y no datos publicados.
- GPU recomendadas: no especificadas. Por tamano, un despliegue en precision completa requiere multiples A100/H100 (80 GB) o equivalentes; con cuantizacion podria caber en una sola H100 80 GB o A100 80 GB.
- GPU consumer: con cuantizacion agresiva (4 bits) podria caber en RTX 4090 (24 GB) de forma ajustada, aunque no hay confirmacion oficial.
- Opciones de despliegue: Transformers, vLLM, SGLang y TokenSpeed, segun la model card.
- Latencia y throughput: no disponibles. La arquitectura MoE con 3B activos y el modulo MTP estan orientados a reducir latencia, pero no se publican cifras.

## Comparativa con modelos similares

| Modelo | Parametros totales / activos | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Qwen4-35B-A3B | 35B / 3B (+20B n-gram, +2B MTP) | 1.048.576 | Apache 2.0 | Hugging Face, API Qwen Cloud |
| Qwen4-Max | no disponible (ultra-disperso) | no disponible | no disponible | Blog oficial Qwen, API |
| Qwen3.8-Flash-Next | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de rendimiento comparativos en la informacion proporcionada; la comparativa se limita a parametros, contexto y licencia.

## Limitaciones y advertencias

- El repositorio pertenece al usuario fqh2605, no a una organizacion oficial de Qwen; conviene verificar la procedencia y la integridad de los pesos antes de usarlos en produccion.
- No hay datos publicados sobre sesgos, idiomas soportados ni evaluaciones de seguridad.
- Riesgo de alucinacion inherente a los modelos de lenguaje; no se documentan mitigaciones especificas.
- La ventana de 1M tokens es nativa, pero el rendimiento efectivo en el extremo de la ventana no esta cuantificado en la informacion disponible.
- Aunque la licencia es Apache 2.0 y permite uso comercial, la model card no detalla restricciones adicionales de los datos de entrenamiento.
- El modulo MTP se actualizo el 7 de diciembre de 2026; versiones antiguas del runtime pueden no ser compatibles.
- El tamano del repo (113,7 GB) exige planificacion de almacenamiento y ancho de banda considerables para su descarga y despliegue.

## Enlaces

- Hugging Face: https://huggingface.co/fqh2605/Qwen4-35B-A3B
- Blog de Qwen4-Max: https://qwen.ai/blog?id=qwen4-max
- Qwen Cloud (modelo qwen4-35b-a3b): https://www.qwencloud.com/models/qwen4-35b-a3b
- Qwen Cloud: https://www.qwencloud.com
- SGLang: https://www.sglang.io/
- Cookbook de SGLang para Qwen4-35B-A3B: https://docs.sglang.io/cookb (enlace truncado en la model card)
- Artificial Analysis: https://artificialanalysis.ai/
- Leaderboard APEX-Agents de Mercor: https://www.mercor.com/apex/apex-agents-leaderboard/
