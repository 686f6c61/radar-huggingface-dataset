# needuhnew1/Qwen4-35B-A3B

## Resumen

Qwen4-35B-A3B es un modelo de lenguaje causal con codificador de visión desarrollado por el equipo Qwen (Alibaba). Se distribuye en Hugging Face bajo el identificador `needuhnew1/Qwen4-35B-A3B`, aunque la model card corresponde a la serie oficial Qwen4. El modelo combina una arquitectura híbrida de atención lineal (Gated DeltaNet) y atención dispersa (Qwen Sparse Attention) con un Mixture of Experts de 256 expertos, de los que se activan 8 enrutados más 1 compartido por token.

La propuesta central es la eficiencia en secuencias largas: el modelo declara una ventana de contexto nativa de 1.048.576 tokens con una huella de caché reducida gracias a la atención lineal y a un presupuesto de atención dispersa de 2048 tokens. Incorpora además 20.000 millones de parámetros en embeddings n-gram y un módulo de predicción multi-token (MTP) de 2.000 millones de parámetros para acelerar la generación.

Es relevante porque apunta a cargas de trabajo agénticas de largo horizonte (desarrollo de software, tareas profesionales sostenidas, generación visual y creativa) manteniendo un coste de inferencia bajo: solo 3.000 millones de parámetros activos por token sobre un total de 35.000 millones en el modelo de lenguaje. Los pesos reales del repositorio suman 56.823.261.843 parámetros, coherente con la suma de 35B + 20B de embeddings n-gram + 2B de MTP.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer causal híbrido: Gated DeltaNet (atención lineal) + Qwen Sparse Attention + MoE, con codificador de visión y embeddings n-gram |
| Parámetros totales | 56.823.261.843 (35B LM + 20B embeddings n-gram + 2B MTP) |
| Parámetros activos | 3B (8 expertos enrutados + 1 compartido por token) |
| Longitud de contexto | 1.048.576 tokens (nativo) |
| Tipos de cuantización | No disponible en la información proporcionada |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (compatible con Transformers, vLLM, SGLang, TokenSpeed) |

## Arquitectura y entrenamiento

El modelo sigue un layout de 40 capas organizado en 10 bloques de la forma 3 × (Gated DeltaNet → MoE) → 1 × (Qwen Sparse Attention → MoE). La dimensión oculta es 2048 y el vocabulario de salida es 248.320 (con padding). Gated DeltaNet usa 32 cabezas lineales para V y 16 para QK con dimensión de cabeza 128. Qwen Sparse Attention emplea 16 cabezas de consulta y 2 de clave-valor, dimensión de cabeza 256, RoPE de 64 dimensiones y un indexador MQA con 4 cabezas de consulta y 1 cabeza de clave compartida; el presupuesto de atención es de 512 bloques o 2048 tokens.

El MoE cuenta con 256 expertos, 8 enrutados más 1 compartido activos por token, con dimensión intermedia de experto de 512. Hay además un residual con puerta de 4 ramas y rango de cuello de botella 256. Los embeddings n-gram (10 millones de bigramas y trigramas en la capa 2) mejoran la calidad sin coste adicional de cómputo ni memoria de acelerador. El módulo MTP tiene 1 capa entrenada con múltiples pasos y se ha actualizado para acelerar la generación sin alterar los pesos principales.

El entrenamiento consta de preentrenamiento y postentrenamiento, e incluye un codificador de visión (pipeline image-text-to-text). La model card no detalla el número de tokens de entrenamiento ni la composición del dataset, ni especifica si se aplicó RLHF o DPO. Sí menciona mejoras en eficiencia de tokens: menos rondas de interacción y razonamiento más conciso en todos los niveles de esfuerzo, con niveles mejor separados entre sí.

## Capacidades

- Generación de texto y razonamiento de largo horizonte con ventana nativa de 1.048.576 tokens.
- Codificación y comprensión de imágenes (pipeline image-text-to-text), con evaluación específica en el benchmark ChartoGraphy con min_pixels de 4096×32×32.
- Razonamiento agéntico sostenido: la model card cita evaluaciones en Terminal Bench 4.1, FrontierCode-AA 2.0, AA-Briefcase v1.1, AutomationBench-AA, APEX-Agents v1.1 y Work360.
- Programación para entregables visuales y creativos: desarrollo frontend, modelado 3D y desarrollo de videojuegos con herramientas profesionales.
- Modo de razonamiento con niveles de esfuerzo configurables (la model card menciona "thinking" y niveles de esfuerzo mejor separados).
- Predicción multi-token (MTP) para acelerar la decodificación.
- Compatibilidad con motores de servicio de alto rendimiento: vLLM, SGLang, TokenSpeed y Transformers.
- Soporte de tool calling y function calling: no confirmado explícitamente en la información disponible, aunque la orientación agéntica y la mención de herramientas oficiales en Qwen Cloud lo sugieren.
- Capacidades multilingües: no disponible.

## Casos de uso

- Agentes de desarrollo de software de largo horizonte: el modelo puede mantener una sesión agéntica sobre repositorios completos gracias a su contexto de 1M de tokens y a su entrenamiento orientado a Terminal Bench y FrontierCode, reduciendo la necesidad de resumir o truncar el estado del proyecto.
- Análisis de documentación técnica extensa: ingestión de manuales, especificaciones o bases de código completas en una sola ventana, con atención lineal que mantiene bajo el coste de caché frente a un transformer denso equivalente.
- Generación de frontend y prototipos visuales: combinación de entrada de imagen (mockups, capturas) con generación de código HTML/CSS/JS, aprovechando el codificador de visión y la evaluación declarada en entregables creativos.
- Asistencia profesional multi-paso: flujos de trabajo de conocimiento sostenidos (investigación, redacción de informes, análisis de datos) evaluados en Work360, con menos rondas de interacción y razonamiento más conciso por ronda.
- Automatización de procesos con herramientas: pipelines de CI/CD y automatización de tareas donde el modelo orquesta llamadas a herramientas externas, apoyado en la compatibilidad con SGLang y vLLM para servicio de alta concurrencia.
- Modelado 3D y desarrollo de videojuegos asistido: generación y edición de scripts y assets en herramientas profesionales, un dominio que la model card destaca explícitamente.
- Despliegue autoalojado eficiente: con solo 3B de parámetros activos por token, es candidato para servir en infraestructura propia con vLLM o SGLang, aunque el tamaño total de pesos (113,7 GB en safetensors) condiciona los requisitos de memoria.

## Benchmarks y rendimiento

La model card incluye una imagen de resultados (`score.png`) y cita fuentes externas (Artificial Analysis, leaderboard de Mercor para APEX-Agents v1.1, benchmark interno Work360 y ChartoGraphy), pero no proporciona cifras numéricas en el texto disponible.

No se han publicado resultados de benchmarks numéricos en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: los pesos en safetensors ocupan 113,7 GB en el repositorio, lo que implica al menos ~114 GB en precisión original (BF16/FP16) para cargar todos los tensores, incluyendo embeddings n-gram y MTP. La cuantización reduciría este requisito, pero no se detallan formatos soportados.
- GPU recomendadas: para carga completa en precisión nativa se requiere un acelerador con 140-160 GB de memoria o más (H100 80GB en configuración multi-GPU, H200, B200). No hay datos oficiales de requisitos mínimos.
- GPU de consumo: no disponible. El tamaño total de pesos hace improbable la ejecución en una única GPU de consumo sin cuantización agresiva; la model card no confirma soporte en RTX 4090 ni similares.
- Opciones de despliegue: Transformers, vLLM, SGLang y TokenSpeed, recomendados por el autor para producción y alto throughput. También existe servicio gestionado vía Qwen Cloud con el nombre `qwen4-35b-a3b`.
- Latencia y throughput: no disponibles. La arquitectura declara ventajas de eficiencia (atención lineal, atención dispersa con presupuesto de 2048 tokens, MTP), pero sin cifras publicadas en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros totales / activos | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Qwen4-35B-A3B | 56,8B totales / 3B activos | 1.048.576 | Apache 2.0 | Hugging Face, Qwen Cloud |
| Qwen4-Max | No disponible | No disponible | No disponible | Qwen Cloud / blog oficial |
| Alternativas de la misma categoría | No disponible | No disponible | No disponible | No disponible |

La información proporcionada solo menciona Qwen4-Max como modelo insignia de la misma familia, descrito como ultra-disperso y orientado a aplicaciones agénticas de largo horizonte, pero sin especificaciones numéricas. No se dispone de datos de otros modelos comparables en la información disponible.

## Limitaciones y advertencias

- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y el autor del repositorio (`needuhnew1`) no coincide con el equipo oficial Qwen; conviene verificar la procedencia de los pesos antes de usarlos en producción.
- La model card no detalla sesgos conocidos, composición del dataset ni procesos de alineación (RLHF/DPO), lo que dificulta evaluar riesgos de sesgo.
- Riesgo de alucinación: no cuantificado en la información disponible; es un riesgo inherente a modelos de lenguaje de gran escala.
- Idiomas soportados no declarados: no se puede garantizar calidad multilingüe fuera del inglés sin evaluación propia.
- El contexto de 1M de tokens es nativo, pero el rendimiento efectivo en el extremo de la ventana no está cuantificado en la información disponible.
- La licencia Apache 2.0 permite uso comercial, pero al tratarse de un repositorio de terceros conviene confirmar que los pesos cumplen realmente esa licencia.
- Los requisitos de hardware (113,7 GB de pesos) limitan el despliegue en infraestructura de consumo sin cuantización, y no se documentan formatos de cuantización soportados.
- El módulo MTP se ha actualizado respecto a versiones previas; la model card afirma que la calidad de salida no se ve afectada, pero no aporta evidencia numérica.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/needuhnew1/Qwen4-35B-A3B
- Blog de Qwen4-Max: https://qwen.ai/blog?id=qwen4-max
- Qwen Cloud, modelo qwen4-35b-a3b: https://www.qwencloud.com/models/qwen4-35b-a3b
- Qwen Cloud: https://www.qwencloud.com
- SGLang: https://www.sglang.io/
- Cookbook de SGLang para Qwen4-35B-A3B: https://docs.sglang.io/cookbook/autoregressive/Qw (enlace truncado en la información disponible)
- Artificial Analysis: https://artificialanalysis.ai/
- Leaderboard APEX-Agents de Mercor: https://www.mercor.com/apex/apex-agents-leaderboard/
- Imagen de resultados de benchmarks: https://qianwen-res.oss-cn-beijing.aliyuncs.com/qwen4-35ba3b/score.png
