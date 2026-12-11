# jacksrim/Qwen4-35B-A3B

## Resumen

Qwen4-35B-A3B es un modelo de lenguaje causal con codificador de vision publicado por el usuario jacksrim en Hugging Face bajo licencia Apache 2.0. Segun la model card, se trata de un modelo de la familia Qwen4 con arquitectura Mixture of Experts (MoE) de 35.000 millones de parametros totales y 3.000 millones activos, a los que se suman 20.000 millones de parametros de embeddings n-gram y 2.000 millones del modulo de prediccion multi-token (MTP). El repositorio, sin embargo, declara 56.823.261.843 parametros reales en los ficheros safetensors y un tamano total de 113,7 GB.

El modelo combina atencion lineal (Gated DeltaNet) con atencion dispersa (Qwen Sparse Attention) en un diseno hibrido de 40 capas, lo que le permite ofrecer una ventana de contexto nativa de 1.048.576 tokens con una huella de cache reducida. Incorpora ademas capacidad multimodal image-text-to-text, tool calling y un modo de razonamiento con etiquetas think, orientado a tareas agenticas de largo horizonte como desarrollo frontend, modelado 3D o flujos de trabajo profesionales.

Es relevante ahora porque representa la apertura de la arquitectura Qwen4 a la comunidad, con pesos compatibles con transformers, vLLM, SGLang y TokenSpeed, y porque su diseno prioriza la eficiencia de inferencia en secuencias largas, un cuello de botella habitual en despliegues agenticos de produccion. No obstante, la informacion disponible sobre idiomas, datos de entrenamiento y resultados numericos de benchmarks es limitada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer hibrido con Gated DeltaNet (atencion lineal) y Qwen Sparse Attention, MoE, con codificador de vision |
| Parametros totales | 35B declarados en la model card; 56.823.261.843 reales en safetensors (incluye 20B de embeddings n-gram y 2B de MTP) |
| Parametros activos | 3B |
| Longitud de contexto | 1.048.576 tokens (nativa) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (transformers) |

## Arquitectura y entrenamiento

La arquitectura es un transformer causal hibrido de 40 capas con un layout de 10 bloques compuestos por 3 subcapas de Gated DeltaNet seguidas de 1 subcapa de Qwen Sparse Attention, cada una acompanada de una capa MoE. La Gated DeltaNet emplea 32 cabezas de atencion lineal para V y 16 para QK, con dimension de cabeza 128. La Qwen Sparse Attention usa 16 cabezas para Q y 2 para KV, dimension de cabeza 256, RoPE de dimension 64 y un indexador MQA con 4 cabezas de consulta y 1 cabeza de clave compartida, con un presupuesto de 512 bloques o 2048 tokens. La capa MoE cuenta con 256 expertos, de los que se activan 8 enrutados mas 1 compartido, con dimension intermedia de 512. El modelo incluye un residual con compuerta de 4 ramas y rango de cuello de botella 256, embeddings de 248.320 tokens (con padding) y un modulo MTP de 1 capa entrenado con multiples pasos.

Segun la model card, el entrenamiento comprende fases de pre-entrenamiento y post-entrenamiento, aunque no se detalla el numero de tokens, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO. La innovacion principal es la combinacion de atencion lineal y dispersa con embeddings n-gram (bigramas y trigramas en la capa 2) para mejorar la calidad sin coste adicional de computo o memoria, ademas del modulo MTP para acelerar la generacion. La actualizacion del 7 de diciembre de 2026 modifico unicamente el modulo MTP para mejorar la velocidad, sin alterar los pesos principales.

## Capacidades

- Generacion de texto y razonamiento con modo de pensamiento controlable mediante etiquetas think y niveles de esfuerzo diferenciados.
- Comprension de imagenes y texto (pipeline image-text-to-text) gracias al codificador de vision integrado.
- Generacion de codigo, incluido desarrollo frontend, modelado 3D y desarrollo de videojuegos con herramientas profesionales.
- Tool calling y function calling, con soporte de herramientas integradas en el servicio oficial Qwen Cloud.
- Capacidades agenticas de largo horizonte y razonamiento multi-paso, con menor numero de rondas de interaccion por tarea.
- Ventana de contexto de hasta 1.048.576 tokens para documentos y conversaciones extensas.
- Capacidades multilingues: no disponible en la informacion proporcionada.

## Casos de uso

- Atencion al cliente automatizada: el modelo puede gestionar conversaciones multi-turno con historiales muy largos gracias a su contexto nativo de 1.048.576 tokens y a la cache reducida de la atencion lineal, lo que abarata el mantenimiento de sesiones prolongadas.
- Generacion de codigo en produccion: su soporte de tool calling y su entrenamiento en desarrollo frontend permiten integrarlo en pipelines de CI/CD para generar, revisar y corregir codigo con acceso a herramientas externas.
- Agentes autonomos de larga duracion: el diseno para tareas agenticas de largo horizonte y su eficiencia en rondas de interaccion lo hacen adecuado para automatizaciones que requieren decenas de pasos con planificacion y ejecucion.
- Analisis de documentos extensos con imagenes: al combinar vision y contexto de un millon de tokens, puede procesar informes, planos o capturas junto con texto largo en una sola pasada.
- Asistencia en modelado 3D y desarrollo de videojuegos: la model card destaca su rendimiento en entregables visuales y creativos con software profesional, lo que permite usarlo como copiloto en herramientas de diseno.
- Despliegue self-hosted en infraestructura propia: al ser Apache 2.0 y compatible con vLLM, SGLang y TokenSpeed, encaja en entornos con requisitos de soberania de datos o sin acceso a APIs externas.
- Automatizacion de flujos de trabajo profesionales: los benchmarks internos Work360 y AutomationBench-AA sugieren su uso en tareas de conocimiento industrial y ofimatico repetitivas.

## Benchmarks y rendimiento

La model card incluye una imagen con resultados de benchmarks (Terminal Bench 4.1, FrontierCode-AA 2.0, AA-Briefcase v1.1, AutomationBench-AA, APEX-Agents v1.1, Work360 y ChartoGraphy), pero los valores numericos no estan disponibles en formato textual en la informacion proporcionada. No se han publicado resultados numericos verificables en el texto disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial; con 56.823 millones de parametros reales en safetensors, en FP16 requeriria del orden de 110 GB, y en cuantizaciones de 8 o 4 bits aproximadamente 57 GB o 28 GB, aunque no se confirman formatos GGUF ni cuantizaciones oficiales.
- GPU recomendadas: no disponible en la informacion proporcionada; por tamano, un despliegue en precision completa requeriria GPUs de centro de datos como A100 80 GB o H100 80 GB en configuracion multi-GPU.
- Compatibilidad con GPU de consumo: no confirmada; con cuantizacion agresiva podria intentarse en RTX 4090 (24 GB) o RTX 5090, pero no hay datos oficiales.
- Opciones de despliegue: transformers, vLLM, SGLang y TokenSpeed, segun la model card.
- Latencia y throughput estimados: no disponibles; la model card indica que la eficiencia varia significativamente entre frameworks y recomienda usar las versiones mas recientes.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Qwen4-35B-A3B | 35B totales / 3B activos (56,8B reales en safetensors) | 1.048.576 tokens | Apache 2.0 | Hugging Face (jacksrim) |
| Qwen4-Max | no disponible | no disponible | no disponible | Blog oficial de Qwen |
| Qwen3.8-Flash-Next | no disponible | no disponible | no disponible | Mencionado en la model card |

No se dispone de datos de rendimiento comparativos verificables en la informacion proporcionada.

## Limitaciones y advertencias

- La model card no detalla sesgos conocidos, composicion del dataset ni procesos de alineacion, por lo que el riesgo de sesgo y de alucinacion no puede evaluarse con rigor.
- No se especifican los idiomas soportados; el rendimiento fuera del ingles y el chino es incierto.
- El repositorio pertenece a un usuario individual (jacksrim) y no a la organizacion oficial de Qwen, lo que plantea dudas sobre la procedencia y la verificacion de los pesos.
- La discrepancia entre los 35B declarados y los 56,8B reales en safetensors debe tenerse en cuenta al planificar memoria y despliegue.
- La model card incluye un banner publicitario de un servicio de terceros (ablitmodels.com) y enlaces a Qwen Cloud; conviene tratarlos como contenido promocional y no como especificacion tecnica.
- Aunque la licencia es Apache 2.0, no se confirma si los pesos derivan de un modelo con restricciones adicionales; verificar antes de uso comercial.
- El contexto de un millon de tokens no garantiza calidad uniforme en toda la ventana; no hay evaluaciones publicadas de recuperacion en posiciones lejanas.
- No se han publicado resultados numericos de benchmarks en la informacion disponible.

## Enlaces

- Hugging Face: https://huggingface.co/jacksrim/Qwen4-35B-A3B
- Blog de Qwen4-Max: https://qwen.ai/blog?id=qwen4-max
- Qwen Cloud (modelo qwen4-35b-a3b): https://www.qwencloud.com/models/qwen4-35b-a3b
- Qwen Cloud: https://www.qwencloud.com
- Artificial Analysis: https://artificialanalysis.ai/
- Leaderboard APEX-Agents de Mercor: https://www.mercor.com/apex/apex-agents-leaderboard/
- Banner de terceros (ablitmodels): https://ablitmodels.com
