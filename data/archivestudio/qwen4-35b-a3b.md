# ArchiveStudio/Qwen4-35B-A3B

## Resumen

Qwen4-35B-A3B es un modelo de lenguaje causal multimodal (texto e imagen) publicado en Hugging Face por ArchiveStudio, con licencia Apache 2.0 y pesos en formato safetensors para la librería transformers. Pertenece a la serie abierta Qwen4 y emplea una arquitectura híbrida de atención lineal (Gated DeltaNet) y atención dispersa (Qwen Sparse Attention), combinada con una mezcla de expertos (MoE) de 256 expertos y embeddings n-gram de 10 millones de entradas.

Cuenta con 35.000 millones de parámetros totales y 3.000 millones activos por token, más 20.000 millones en el módulo de embeddings n-gram y 2.000 millones en el módulo de predicción multi-token (MTP). Su ventana de contexto nativa alcanza 1.048.576 tokens, lo que le sitúa entre las opciones abiertas con contexto más amplio. El repositorio pesa 113,7 GB y el recuento completo de pesos publicado en el Hub asciende a 56.823.261.843 parámetros.

Su relevancia actual reside en la combinación de bajo coste de inferencia (3B activos por token), contexto de un millón de tokens y capacidades de agente de largo horizonte, orientadas a flujos de trabajo profesionales y tareas de desarrollo con software. Sin embargo, el modelo ha sido publicado por un tercero (ArchiveStudio) y la model card no detalla la composición del conjunto de entrenamiento ni la licencia se acompaña de garantías del autor original, por lo que debe evaluarse con cautela antes de su uso en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Híbrida: Gated DeltaNet (atención lineal) + Qwen Sparse Attention, con MoE y embeddings n-gram; codificador de visión adicional |
| Parametros totales | 35B en el modelo lingüístico + 20B en embeddings n-gram + 2B en MTP; 56.823.261.843 contabilizados en metadatos del Hub |
| Parametros activos | 3B |
| Longitud de contexto | 1.048.576 tokens (nativo) |
| Tipos de cuantizacion | No disponible (la model card no enumera cuantizaciones publicadas) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (transformers); compatible con vLLM, SGLang y TokenSpeed |

## Arquitectura y entrenamiento

El modelo se organiza en 40 capas con un patrón de 10 bloques, cada uno compuesto por tres subbloques secuenciales (Gated DeltaNet → MoE) seguidos de un subbloque con Qwen Sparse Attention → MoE. La Gated DeltaNet usa 32 cabezas de atención lineal para V y 16 para QK, con dimensión de cabeza 128. La Qwen Sparse Attention emplea 16 cabezas de consulta y 2 de clave-valor con dimensión 256, dimensión de RoPE 64 y un indexador MQA de 4 cabezas de consulta y una cabeza de clave compartida con dimensión 128, con presupuesto de 512 bloques o 2.048 tokens. La dimensión oculta es 2048, con embedding de token de 248.320 (acolchado) y 10.000.000 entradas en el embedding n-gram (bigrams y trigrams en la capa 2).

La mezcla de expertos contabiliza 256 expertos con 8 enrutados activos más 1 compartido por token, y una dimensión intermedia de experto de 512. Existe también un gated residual con 4 ramas y rango de cuello de botella 256. El módulo MTP tiene 1 capa y se ha actualizado el 7 de diciembre de 2026 para mejorar la velocidad de generación sin cambios en los pesos del modelo principal. No se detalla en la documentación el número de tokens de entrenamiento, la composición del dataset ni la aplicación de técnicas de alineación como RLHF o DPO; la model card indica que el modelo pasó por fases de preentrenamiento y postentrenamiento, pero sin más precisiones.

## Capacidades

- Generación de texto causal con contexto de hasta 1.048.576 tokens nativos, apta para tareas largas de documento o sesión.
- Procesamiento conjunto de imagen y texto (pipeline `image-text-to-text`) mediante un codificador de visión no especificado en detalle.
- Soporte de agentes de largo horizonte y cadenas multi-paso, con énfasis de la model card en tareas sostenidas y en productividad profesional.
- Programación y desarrollo de software orientado a entregables visuales: frontend, modelado 3D y desarrollo de videojuegos con herramientas profesionales.
- Modo de razonamiento ajustable (niveles de esfuerzo de pensamiento), con reducción declarada de la verbosidad respecto a versiones anteriores.
- Predicción multi-token (MTP) integrada para acelerar la decodificación.
- Compatibilidad declarada con llamadas a herramientas y function calling en entornos de uso (funcionalidades avanzadas de herramientas oficiales se mencionan para el servicio en la nube Qwen Cloud).
- Capacidad multilingüe: no disponible.

## Casos de uso

- Asistencia sobre documentación extensa: el contexto nativo de 1.048.576 tokens permite procesar repositorios, expedientes o libros completos sin troceado agresivo, reduciendo pérdida de información entre fragmentos.
- Desarrollo frontend asistido: el modelo puede generar componentes y estilos apoyándose en su entrenamiento declarado en entregables visuales, con soporte de tool calling para invocar herramientas de construcción.
- Agentes de automatización de escritorio y flujos profesionales: la orientación a agentes de largo horizonte y los niveles de razonamiento configurable lo hacen adecuado para tareas con múltiples pasos sobre aplicaciones de software.
- Revisión automatizada de imagen y texto: el pipeline multimodal permite validar capturas, diagramas o interfaces generadas junto a un informe textual de incidencias.
- Análisis de código en CI/CD: con 3B activos por token, la inferencia es económica y puede integrarse en pipelines para revisiones o generación de parches en volúmenes elevados.
- Aceleración de decodificación en servidor: el módulo MTP reduce el coste por token en despliegues con vLLM o SGLang, útil en aplicaciones interactivas con múltiples usuarios concurrentes.
- Generación creativa con activos visuales: la combinación de imagen y texto permite iterar sobre prototipos de juegos o escenas 3D documentando los cambios por lenguaje natural.

## Benchmarks y rendimiento

La model card incluye una imagen con resultados de benchmarks, pero los valores numéricos no están disponibles en texto en la información proporcionada. Los benchmarks mencionados son Terminal Bench 4.1, FrontierCode-AA 2.0, AA-Briefcase v1.1 y AutomationBench-AA (fuente citada: Artificial Analysis), APEX-Agents v1.1 (fuente citada: Mercor leaderboard), Work360 (benchmark interno del autor) y ChartoGraphy (con `min_pixels` ajustado a 4096×32×32). No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el repositorio de pesos completos ocupa 113,7 GB, por lo que cargar el modelo a precisión completa (BF16/FP16 sobre los pesos publicados) exige al menos unos 120 GB de VRAM o memoria unificada, más la caché KV.
- Debido a que solo 3B parámetros están activos por token, la computación por token es reducida, pero el peso en memoria depende del total del modelo y de los 20B de embeddings n-gram.
- GPU recomendadas: H100 de 80 GB o superiores (A100 80 GB, B200) para carga completa; combinaciones multi-GPU con tensor parallelism si no se dispone de una sola GPU de 120 GB o más.
- Uso en GPU de consumo: no es viable a precisión completa en tarjetas como RTX 4090 (24 GB); sería necesario recurrir a cuantización, cuyos formatos publicados no están disponibles.
- Opciones de despliegue: transformers, vLLM, SGLang y TokenSpeed, recomendados por la model card para cargas de producción; llama.cpp u Ollama no se mencionan.
- Latencia y throughput: no disponibles; la model card advierte que varían notablemente según el framework y recomienda usar las últimas versiones.

## Comparativa con modelos similares

La información proporcionada no incluye datos de modelos comparables de la misma categoría, por lo que los valores de columna quedan como no disponibles. El único contexto interno es la mención de la serie Qwen4, incluido el modelo cerrado Qwen4-Max.

| Modelo | Parametros | Activos | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B | 35B + 20B n-gram + 2B MTP | 3B | 1.048.576 | Apache 2.0 | Pesos en Hugging Face (ArchiveStudio) |
| Qwen4-Max | No disponible | No disponible | No disponible | No disponible | Servicio Qwen (modelo insignia) |
| Alternativas comparables | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Sesgos: no se documentan sesgos conocidos ni medidas de mitigación en la model card.
- Riesgo de alucinación: el modo de razonamiento y el uso intensivo de conocimiento no especificado aumentan el riesgo en consultas de dominio especializado; no consta evaluación de factualidad.
- Idiomas: los idiomas soportados no están disponibles, lo que impide garantizar cobertura multilingüe.
- Licencia: Apache 2.0 permite uso comercial, pero el repositorio pertenece a ArchiveStudio y no a un repositorio oficial de Qwen; conviene verificar la trazabilidad y la autenticidad de los pesos antes de producción.
- Datos de entrenamiento: no hay información sobre composición del dataset, número de tokens, ni técnicas de alineación (RLHF/DPO); dificulta auditar riesgos legales y regulatorios.
- Requisitos de recursos: 113,7 GB de repositorio y ~120 GB de VRAM a precisión completa, lo que limita el despliegue fuera de clústeres o servidores con GPUs de gran memoria.
- Evaluación: los benchmarks publicados aparecen como imagen sin valores numéricos verificables; varias métricas provienen de terceros o de un benchmark interno del autor.
- Versión de MTP: la actualización del 7 de diciembre de 2026 puede cambiar el rendimiento sin cambios en los pesos principales, pero no se detallan diferencias medidas.

## Enlaces

- Hugging Face: https://huggingface.co/ArchiveStudio/Qwen4-35B-A3B
- Qwen Cloud (servicio gestionado de Qwen4-35B-A3B): https://www.qwencloud.com y https://www.qwencloud.com/models/qwen4-35b-a3b
- Blog Qwen4-Max: https://qwen.ai/blog?id=qwen4-max
- SGLang: https://www.sglang.io/ y cookbook referenciado: https://docs.sglang.io/cookb
- Artificial Analysis: https://artificialanalysis.ai/
- Mercor leaderboard (APEX-Agents): https://www.mercor.com/apex/apex-agents-leaderboard/
- Imagen de resultados de benchmarks: https://qianwen-res.oss-cn-beijing.aliyuncs.com/qwen4-35ba3b/score.png
