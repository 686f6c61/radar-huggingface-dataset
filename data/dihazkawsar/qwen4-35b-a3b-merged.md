# dihazkawsar/Qwen4-35B-A3B-Merged

## Resumen

Qwen4-35B-A3B-Merged es una publicación de la comunidad (usuario dihazkawsar en Hugging Face) que empaqueta los pesos y archivos de configuración de Qwen4-35B-A3B, un modelo de lenguaje causal multimodal de la familia Qwen4, orientado a despliegues locales y autoalojados. El modelo combina un codificador de visión con un decodificador MoE híbrido de atención lineal y atención dispersa, con 35.000 millones de parámetros totales y 3.000 millones activos por token, además de 20.000 millones de parámetros en embeddings de n-gramas y 2.000 millones en un módulo de predicción multi-token (MTP).

Su relevancia radica en el contexto nativo de 1.048.576 tokens y en la eficiencia de caché que permite la arquitectura híbrida: cada capa alterna Gated DeltaNet (atención lineal) con Qwen Sparse Attention, de modo que el modelo pueda sostener tareas agénticas de horizonte largo y flujos de trabajo profesionales con menor coste por tarea. Es un caso claro de subida comunitaria que replica artefactos de la serie Qwen4 con licencia Apache-2.0, lo que permite evaluar el modelo sin depender de una API gestionada, pero sin garantías de mantenimiento por parte del autor original.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer causal con codificador de visión; híbrido Gated DeltaNet (atención lineal) + Qwen Sparse Attention; Mixture of Experts con 256 expertos; MTP de 1 capa |
| Parámetros totales | 35.000 millones en el LM (3.000 millones activados), más 20.000 millones de embedding de n-gramas y 2.000 millones de MTP; 56.823.261.843 según metadatos del Hub |
| Parámetros activos | 3.000 millones (8 expertos enrutados + 1 compartido) |
| Longitud de contexto | 1.048.576 tokens nativo |
| Tipos de cuantización | No disponible (solo pesos safetensors en el repo) |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (tamaño del repo: 113,7 GB) |

Detalles arquitectónicos adicionales: dimensión oculta 2048, 40 capas con diseño 10 × (3 × (Gated DeltaNet → MoE) → 1 × (Qwen Sparse Attention → MoE)), vocabulario de 248.320 tokens (padded), 10.000.000 de n-gramas (bigramas/trigramas en la capa 2), Gated DeltaNet con 32 cabezas lineales para V y 16 para QK (dimensión 128), Qwen Sparse Attention con 16 cabezas Q y 2 KV (dimensión 256, RoPE 64), presupuesto de 512 bloques o 2048 tokens, dimensión intermedia de experto 512 y Gated Residual con 4 ramas y rango de cuello de botella 256.

## Arquitectura y entrenamiento

El modelo es un LM causal con codificador de visión entrenado en dos fases (preentrenamiento y postentrenamiento). La innovación central es el híbrido de atención lineal (Gated DeltaNet) y atención dispersa (Qwen Sparse Attention) con un presupuesto explícito de 512 bloques / 2048 tokens por consulta, lo que reduce drásticamente la huella de caché KV en secuencias muy largas y sostiene el contexto nativo de 1.048.576 tokens. A ello se suma un mecanismo de embedding de n-gramas (10 millones de bigramas y trigramas inyectados en la capa 2) que mejora la calidad sin aumentar el cómputo ni la memoria del acelerador.

El bloque MoE usa 256 expertos, 8 enrutados más 1 compartido por token, y un módulo MTP de 1 capa entrenado con múltiples pasos que acelera la generación (una actualización de 2026/12/07 mejoró el módulo MTP sin tocar los pesos principales). No se detallan en la información disponible el volumen de tokens de entrenamiento, la composición del dataset, el uso de RLHF/DPO ni las recetas de alineación aplicadas.

## Capacidades

- Generación de texto y razonamiento multimodal: la etiqueta de pipeline es image-text-to-text, con codificador de visión para entrada de imágenes y texto.
- Razonamiento agéntico de horizonte largo: la documentación destaca tareas sostenidas de trabajo profesional, con niveles de esfuerzo de pensamiento diferenciados y modo de razonamiento más conciso.
- Programación: código para entregables visuales y creativos, incluido desarrollo frontend, modelado 3D y desarrollo de videojuegos con herramientas profesionales.
- Eficiencia de tokens: menos rondas de interacción y menos tokens de «thinking» por ronda.
- Predicción multi-token (MTP) para acelerar la decodificación.
- Soporte de despliegue en Transformers, vLLM, SGLang y TokenSpeed.
- Idiomas soportados: no disponible (la etiqueta de idiomas del Hub está vacía).
- Tool calling y function calling: no disponible en la información proporcionada.

## Casos de uso

- Asistentes de conocimiento en documentos extensos: con 1.048.576 tokens de contexto nativo y caché KV reducida por la atención lineal, el modelo puede mantener en memoria manuales, expedientes o bases de código completas y responder preguntas cruzadas sin trocear el material.
- Generación y revisión de código frontend: la combinación de razonamiento y visión permite iterar sobre capturas de interfaz, diagramas de diseño y código en un mismo flujo de conversación, útil en revisiones de UI y en pipelines de integración continua.
- Agentes multi-paso sobre herramientas externas: la arquitectura está orientada a flujos agénticos prolongados, por lo que encaja en automatizaciones de backoffice que encadenan muchas llamadas y requieren mantener el plan de tarea durante miles de tokens.
- Modelado 3D y desarrollo de videojuegos asistido: el modelo maneja entregables creativos con software profesional, lo que permite generar scripts, configuraciones y código de escena a partir de especificaciones textuales o de capturas.
- Análisis de imagen y texto combinados: al ser un modelo image-text-to-text, puede transcribir, describir y razonar sobre diagramas técnicos, facturas o informes escaneados junto al texto asociado.
- Despliegue local autoalojado: con licencia Apache-2.0 y pesos safetensors compatibles con vLLM, SGLang y TokenSpeed, es adecuado para organizaciones que necesitan inferencia en propia infraestructura por motivos de confidencialidad.
- Procesamiento de series documentales largas: la eficiencia en secuencias extensas lo hace apto para resumir y comparar contratos, normativas o registros de auditoría de cientos de miles de tokens en una sola pasada.

## Benchmarks y rendimiento

La model card incluye una figura con resultados de benchmarks (Terminal Bench 4.1, FrontierCode-AA 2.0, AA-Briefcase v1.1, AutomationBench-AA, APEX-Agents v1.1, Work360 y ChartoGraphy), pero los valores numéricos no aparecen como texto en la información proporcionada.

| Benchmark | Resultado |
|---|---|
| Terminal Bench 4.1 | No disponible en texto (solo figura) |
| FrontierCode-AA 2.0 | No disponible en texto (solo figura) |
| AA-Briefcase v1.1 | No disponible en texto (solo figura) |
| AutomationBench-AA | No disponible en texto (solo figura) |
| APEX-Agents v1.1 | No disponible en texto (solo figura) |
| Work360 | No disponible en texto (solo figura) |
| ChartoGraphy | No disponible en texto (solo figura) |

No se han publicado resultados numéricos de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: con 56.823.261.843 parámetros en los metadatos del Hub y pesos safetensors de 113,7 GB, la inferencia en bf16 requiere aproximadamente 114 GB de VRAM; en fp8 bajaría a unos 57 GB; en cuantizaciones de 4 bits, alrededor de 28-32 GB más la caché KV.
- GPU recomendadas: para bf16, nodos con múltiples A100/H100 de 80 GB o GPU de 141 GB tipo H200; para fp8, una H100 80 GB o un par de A100 40 GB.
- GPU de consumo: en cuantización de 4 bits puede caber en una RTX 4090 (24 GB) solo de forma muy ajustada y con contexto reducido; en 24 GB la opción práctica exige cuantizaciones más agresivas o descarga parcial.
- Despliegue: los frameworks recomendados son SGLang, vLLM y TokenSpeed; también es compatible con Hugging Face Transformers. La disponibilidad de GGUF/llama.cpp y Ollama no está confirmada en la información proporcionada.
- Latencia y throughput: no disponibles. La model card indica que la eficiencia varía significativamente entre frameworks y recomienda usar las versiones más recientes.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Qwen4-35B-A3B (esta publicación) | 35B totales / 3B activos (+20B n-gram +2B MTP) | 1.048.576 tokens | Apache-2.0 | Pesos en HF, API gestionada en Qwen Cloud |
| Qwen4-Max | No disponible | No disponible | No disponible | Blog oficial del fabricante |
| Qwen3.8-Flash-Next | No disponible | No disponible | No disponible | No disponible |
| Alternativas de misma categoría | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos comparativos de rendimiento con modelos de la competencia en la información proporcionada; la model card solo enlaza la comparativa gráfica interna de Qwen.

## Limitaciones y advertencias

- La publicación es un repositorio comunitario (usuario dihazkawsar, 0 descargas y 0 likes en el momento de la consulta) que replica artefactos de la serie Qwen4; no hay garantía de trazabilidad ni de mantenimiento por parte del fabricante original.
- No se especifican los idiomas soportados, por lo que el comportamiento multilingüe es desconocido.
- Riesgo de alucinación: no se documentan estudios de fiabilidad ni tasas de error; en un modelo con embedding de 10 millones de n-gramas conviene validar hechos antes de uso productivo.
- El contexto de 1.048.576 tokens depende de la atención dispersa con presupuesto de 512 bloques / 2048 tokens; en tareas que requieran recuperar información fuera del presupuesto de atención, el rendimiento puede degradarse.
- La licencia Apache-2.0 permite uso comercial, pero el tamaño de pesos (113,7 GB) hace inviable el despliegue en una sola GPU de consumo.
- No hay cerr/archivos de cuantización publicados en el repositorio, por lo que el despliegue en hardware modesto exige cuantizar por cuenta propia y validar la pérdida de calidad.
- El módulo MTP se actualizó el 2026/12/07 para acelerar la generación; conviene verificar la compatibilidad de versiones de framework antes de fijar una versión en producción.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/dihazkawsar/Qwen4-35B-A3B-Merged
- Qwen Cloud, modelo gestionado: https://www.qwencloud.com/models/qwen4-35b-a3b
- Qwen Cloud, servicio general: https://www.qwencloud.com
- Blog de Qwen4-Max: https://qwen.ai/blog?id=qwen4-max
- SGLang: https://www.sglang.io/
- Cookbook de SGLang para Qwen4-35B-A3B: https://docs.sglang.io/cookb (enlace truncado en la información disponible)
- Artificial Analysis: https://artificialanalysis.ai/
- Leaderboard de Mercor APEX Agents: https://www.mercor.com/apex/apex-agents-leaderboard/
- Imagen de resultados de benchmarks: https://qianwen-res.oss-cn-beijing.aliyuncs.com/qwen4-35ba3b/score.png
