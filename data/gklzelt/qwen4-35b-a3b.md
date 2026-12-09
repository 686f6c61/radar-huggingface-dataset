# gklzelt/Qwen4-35B-A3B

## Resumen

Qwen4-35B-A3B es un modelo de lenguaje causal multimodal (texto e imagen) desarrollado por el equipo Qwen (Alibaba). Se presenta como parte de la serie abierta Qwen4, construida sobre la misma arquitectura y tecnicas de entrenamiento que el modelo insignia Qwen4-Max. El modelo combina un transformer con mezcla de expertos (MoE) de 35B parametros totales y 3B activos, al que se anaden 20B de embeddings n-gram y 2B de un modulo de prediccion multi-token (MTP), sumando 56.823.261.843 parametros reales en los pesos safetensors.

Su principal innovacion es la arquitectura hibrida de atencion lineal (Gated DeltaNet) y atencion dispersa (Qwen Sparse Attention), que reduce drasticamente la huella de cache KV y permite una ventana de contexto nativa de 1.048.576 tokens. Esta disenado para cargas de trabajo agénticas de largo horizonte, generacion de codigo visual y creativo, y despliegue autoalojado eficiente.

El modelo es relevante por su eficiencia en inferencia (solo 3B parametros activos por token) combinada con un contexto de un millon de tokens, lo que lo posiciona como una opcion atractiva para despliegues en produccion con requisitos de memoria moderados. La licencia Apache 2.0 facilita su adopcion comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal con vision encoder, MoE, atencion hibrida (Gated DeltaNet + Qwen Sparse Attention) |
| Parametros totales | 35B (modelo base) + 20B n-gram embedding + 2B MTP = 56.823.261.843 reales |
| Parametros activos | 3B (8 expertos enrutados + 1 compartido de 256) |
| Longitud de contexto | 1.048.576 tokens nativo |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (Transformers) |

## Arquitectura y entrenamiento

La arquitectura combina 40 capas organizadas en un layout de 10 bloques, cada uno con 3 subcapas de Gated DeltaNet (atencion lineal) seguidas de 1 subcapa de Qwen Sparse Attention. La Gated DeltaNet emplea 32 cabezas de atencion lineal para V y 16 para QK, con dimension de cabeza 128. La Qwen Sparse Attention usa 16 cabezas para Q y 2 para KV, dimension de cabeza 256, RoPE de 64 dimensiones y una estructura de indexador MQA con 4 cabezas de query y 1 cabeza de clave compartida, con un presupuesto de 512 bloques o 2048 tokens.

La capa MoE cuenta con 256 expertos, de los cuales se activan 8 enrutados mas 1 compartido, con dimension intermedia de experto 512. Incluye un Gated Residual con 4 ramas y rango de cuello de botella 256. La dimension oculta es 2048 y el embedding de tokens es 248320 (padded). Ademas, incorpora 10.000.000 de embeddings n-gram (bigramas/trigramas) en la capa 2, que mejoran la calidad sin coste adicional de computo ni memoria de acelerador. El modulo MTP consta de 1 capa entrenada con multiples pasos y se actualizo el 2026/12/07 para mejorar la velocidad de generacion sin alterar los pesos principales.

El entrenamiento incluye fases de pre-entrenamiento y post-entrenamiento. No se especifican en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO.

## Capacidades

- Generacion de texto y razonamiento de largo contexto gracias a la ventana nativa de 1.048.576 tokens.
- Comprension de imagen y texto (pipeline image-text-to-text) mediante vision encoder.
- Capacidades agénticas de largo horizonte: ejecucion sostenida de tareas multi-paso.
- Generacion de codigo, incluido codigo para entregables visuales y creativos (desarrollo frontend, modelado 3D, desarrollo de videojuegos con herramientas profesionales).
- Razonamiento matematico y resolucion de problemas (implicito en las capacidades de razonamiento, sin datos especificos).
- Soporte de tool calling y function calling (mencionado como capacidad de produccion en Qwen Cloud, con herramientas integradas oficiales).
- Eficiencia de tokens mejorada: menos rondas de interaccion y pensamiento mas conciso en todos los niveles de esfuerzo.
- Capacidades multilingues: no disponible en detalle.
- Modo de pensamiento (thinking) con niveles de esfuerzo claramente diferenciados.
- Compatibilidad con Transformers, vLLM, SGLang y TokenSpeed.

## Casos de uso

- Atencion al cliente automatizada: el modelo puede gestionar conversaciones multi-turno con contexto muy largo (1M tokens) sin perder el hilo, adecuado para historiales de cliente extensos y bases de conocimiento completas en el contexto.
- Generacion de codigo en produccion: soporta tool calling y puede integrarse en pipelines de CI/CD para revision de codigo, generacion de tests y refactorizacion, con solo 3B parametros activos que reducen el coste por token.
- Desarrollo frontend y creativo: genera codigo para interfaces, modelado 3D y prototipos de videojuegos, aprovechando su capacidad de razonamiento visual y de codigo.
- Agentes autonomos de largo horizonte: tareas que requieren multiples pasos e interacciones sostenidas, como automatizacion de flujos de trabajo de conocimiento, gracias a su contexto de 1M tokens y eficiencia de tokens.
- Analisis de documentos extensos con imagenes: procesa documentos de cientos de paginas con graficos e imagenes (pipeline image-text-to-text) para extraccion de informacion y resumen.
- Despliegue autoalojado en infraestructura propia: con 3B parametros activos y arquitectura de atencion eficiente, es viable en GPUs de gama alta consumer o servidores con VRAM moderada, usando vLLM, SGLang o TokenSpeed.
- Asistente de investigacion: manejo de corpus largos y razonamiento multi-paso para sintesis de literatura cientifica con soporte de imagenes.

## Benchmarks y rendimiento

La model card incluye una imagen de resultados de benchmarks (Qwen4-35B-A3B Benchmark Results) pero no proporciona los valores numericos en texto. Las fuentes citadas incluyen Terminal Bench 4.1, FrontierCode-AA 2.0, AA-Briefcase v1.1, AutomationBench-AA (Artificial Analysis), APEX-Agents v1.1 (Mercor) y Work360 (benchmark interno). No se han publicado los valores numericos en la informacion disponible, por lo que no se presenta tabla comparativa.

## Requisitos de hardware

- VRAM estimada para inferencia: con 56.8B parametros totales, en FP16 se requieren aproximadamente 114 GB; en cuantizacion de 8 bits, unos 57 GB; en 4 bits, unos 29 GB. Los 3B parametros activos reducen el coste computacional por token, pero la memoria residente depende de los pesos totales.
- GPU recomendadas: para FP16, multiples A100 80GB o H100 80GB (2-4 GPUs). Para cuantizacion 8 bits, una A100 80GB o H100. Para 4 bits, una RTX 4090 (24 GB) podria ser ajustada; se recomienda 2x RTX 4090 o una GPU con 32 GB o mas.
- Cabe en GPU consumer: si, con cuantizacion agresiva (4 bits) en RTX 4090 (24 GB) de forma ajustada; mas holgado en GPUs de 32 GB o superiores.
- Opciones de despliegue: Transformers, vLLM, SGLang, TokenSpeed. Tambien es compatible con endpoints_compatible segun los tags.
- Latencia y throughput estimados: no disponible. La model card indica que la eficiencia y el throughput varian significativamente entre frameworks y recomienda usar las versiones mas recientes.

## Comparativa con modelos similares

No se dispone de datos de benchmarks numericos ni de especificaciones de modelos comparables en la informacion proporcionada. Se indica "no disponible" para la comparativa cuantitativa. Cualitativamente, el modelo se posiciona en la categoria de MoE de ~35B totales con ~3B activos y contexto de 1M tokens, con licencia Apache 2.0.

## Limitaciones y advertencias

- Sesgos conocidos: no disponible en la informacion proporcionada.
- Riesgo de alucinacion: inherente a los modelos de lenguaje; no se documentan mitigaciones especificas.
- Limitaciones de contexto o idioma: aunque el contexto nativo es de 1M tokens, el rendimiento en contextos extremos puede degradarse; los idiomas soportados no estan documentados.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero se recomienda revisar los terminos de los componentes (vision encoder, embeddings n-gram) por si tuvieran licencias distintas.
- Caveat para produccion: el modelo tiene 0 descargas y 0 likes en Hugging Face en el momento de la consulta, lo que sugiere que es un artefacto reciente o no validado por la comunidad; se recomienda evaluacion exhaustiva antes de desplegar en produccion.
- El modulo MTP se actualizo el 2026/12/07; aunque los pesos principales no cambian, conviene verificar la version para reproducibilidad.
- No se especifican los datos de entrenamiento ni el proceso de alineacion, lo que limita la evaluacion de sesgos y robustez.

## Enlaces

- Hugging Face: https://huggingface.co/gklzelt/Qwen4-35B-A3B
- Qwen Cloud (servicio oficial): https://www.qwencloud.com
- Qwen4-35B-A3B en Qwen Cloud: https://www.qwencloud.com/models/qwen4-35b-a3b
- Blog Qwen4-Max: https://qwen.ai/blog?id=qwen4-max
- SGLang: https://www.sglang.io/
- Cookbook SGLang para Qwen4-35B-A3B: https://docs.sglang.io/cookb (enlace incompleto en la model card)
- Artificial Analysis: https://artificialanalysis.ai/
- Leaderboard APEX-Agents (Mercor): https://www.mercor.com/apex/apex-agents-leaderboard/
- Imagen de benchmarks: https://qianwen-res.oss-cn-beijing.aliyuncs.com/qwen4-35ba3b/score.png
