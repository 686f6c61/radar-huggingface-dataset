# janTRO/Qwen4-35B-A3B

## Resumen

Qwen4-35B-A3B es un modelo de lenguaje causal multimodal (texto e imagen) con arquitectura Mixture of Experts (MoE) de tipo híbrido, desarrollado dentro de la familia Qwen4. El repositorio `janTRO/Qwen4-35B-A3B` publica los pesos y ficheros de configuración en formato Hugging Face Transformers, compatibles con motores de inferencia como vLLM, SGLang y TokenSpeed, bajo licencia Apache 2.0.

El modelo combina una columna de 35.000 millones de parámetros totales con solo 3.000 millones activos por token, a los que se suman 20.000 millones de parámetros de n-gram embedding y 2.000 millones del módulo de Multi-Token Prediction (MTP). Su rasgo diferencial es la arquitectura híbrida de atención lineal (Gated DeltaNet) y atención dispersa (Qwen Sparse Attention), que le permite operar con una ventana de contexto nativa de 1.048.576 tokens con una huella de caché muy reducida.

Es relevante ahora porque representa la apertura de la arquitectura Qwen4 a la comunidad: un modelo pensado para despliegue local y autoalojado, orientado a tareas agénticas de largo horizonte, generación de código y flujos de trabajo profesionales, con un coste de inferencia muy contenido gracias a su alta esparsidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal híbrido: Gated DeltaNet (atención lineal) + Qwen Sparse Attention + MoE, con visión encoder y MTP |
| Parametros totales | 35B en el LM (56.823.261.843 según metadatos del Hub), más 20B de n-gram embedding y 2B de MTP |
| Parametros activos | 3B (8 expertos enrutados + 1 compartido de 256 totales) |
| Longitud de contexto | 1.048.576 tokens nativos |
| Tipos de cuantizacion | No disponible en la información proporcionada |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (Transformers) |

Otros datos técnicos relevantes: dimensión oculta 2048, 40 capas, token embedding de 248.320 (padded), n-gram embedding de 10.000.000 (bigramas/trigramas en la capa 2), layout 10 × (3 × (Gated DeltaNet → MoE) → 1 × (Qwen Sparse Attention → MoE)), 32 cabezas de atención lineal para V y 16 para QK (dimensión 128), 16 cabezas Q y 2 KV en la atención dispersa (dimensión 256, RoPE 64), indexador MQA con 4 cabezas de consulta y 1 de clave compartida (dimensión 128), presupuesto de 512 bloques o 2048 tokens, dimensión intermedia de experto 512, gated residual con 4 ramas y rango de cuello de botella 256, y MTP de 1 capa entrenado con múltiples pasos.

## Arquitectura y entrenamiento

El modelo es un LM causal con encoder de visión, entrenado en dos fases (pre-entrenamiento y post-entrenamiento). La columna vertebral alterna bloques de Gated DeltaNet —una forma de atención lineal con estado recurrente que reduce drásticamente el coste de memoria de la caché KV— con bloques de Qwen Sparse Attention, que aplican atención dispersa mediante un indexador MQA y un presupuesto fijo de 512 bloques (2048 tokens). Cada bloque va seguido de una capa MoE con 256 expertos, de los que se activan 8 enrutados más 1 compartido, con dimensión intermedia de 512.

La innovación principal es la combinación de atención lineal y dispersa para sostener secuencias de un millón de tokens con inferencia más rápida y una caché mucho menor. A ello se añaden los n-gram embeddings (bigramas y trigramas en la capa 2), que mejoran la calidad sin coste adicional de cómputo ni de memoria de acelerador, y un módulo MTP de una capa entrenado con múltiples pasos que acelera la generación mediante decodificación especulativa. El autor indica que en diciembre de 2026 se actualizó dicho módulo MTP para mejorar la velocidad de generación sin cambiar los pesos principales. No se detallan en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si se emplearon RLHF o DPO.

## Capacidades

- Generación de texto y razonamiento de largo horizonte, con niveles de esfuerzo de "thinking" claramente separados y más concisos.
- Comprensión de imagen: pipeline `image-text-to-text` con encoder de visión integrado.
- Generación de código, incluido código para entregables visuales y creativos: desarrollo frontend, modelado 3D y desarrollo de videojuegos con herramientas profesionales.
- Soporte de tool calling / function calling (la versión servida en Qwen Cloud incluye herramientas oficiales integradas).
- Capacidades agénticas multi-paso: el modelo está diseñado para tareas sostenidas de larga duración y flujos de trabajo de knowledge work.
- Eficiencia de tokens: menos rondas de interacción por tarea y razonamiento más breve en todos los niveles de esfuerzo.
- Multilingüismo: no se especifican los idiomas soportados en la información disponible.
- Decodificación especulativa mediante el módulo MTP.

## Casos de uso

- Asistente de knowledge work de largo horizonte: el modelo puede mantener tareas prolongadas con muchas rondas de interacción gracias a su contexto nativo de 1.048.576 tokens y a su diseño para entrega sostenida de trabajo, lo que lo hace adecuado para agentes que retoman tareas a lo largo de horas o días.
- Desarrollo frontend y de videojuegos asistido: genera código de interfaz y lógica de juego con herramientas profesionales; su soporte de tool calling permite integrarlo en pipelines que compilan, ejecutan y verifican el código producido.
- Atención al cliente automatizada: gestiona conversaciones multi-turno con contexto muy largo sin degradación por la ventana, y su coste por token es bajo al activar solo 3B parámetros.
- Análisis de documentos extensos y multimodal: al aceptar imagen y texto con un millón de tokens de contexto, sirve para revisar informes, contratos o documentación técnica con capturas y diagramas incluidos.
- Agentes de automatización de flujos de trabajo (RPA con LLM): encaja en escenarios de AutomationBench y APEX-Agents, donde el modelo debe encadenar herramientas y decisiones durante muchos pasos.
- Despliegue local y autoalojado en entornos con recursos limitados: su esparsidad (3B activos) y su caché reducida permiten servir el modelo en infraestructura propia con vLLM, SGLang o TokenSpeed, sin depender de API externa.
- Generación de código en producción con CI/CD: puede integrarse como paso de revisión o generación dentro de pipelines, aprovechando el tool calling y la decodificación especulativa para reducir latencia.

## Benchmarks y rendimiento

La model card incluye una imagen con resultados de benchmarks (Terminal Bench 4.1, FrontierCode-AA 2.0, AA-Briefcase v1.1, AutomationBench-AA, APEX-Agents v1.1, Work360 y ChartoGraphy), pero los valores numéricos no están disponibles en el texto proporcionado, por lo que no se pueden reproducir en tabla.

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el repositorio ocupa 113,7 GB en safetensors, y con 35B parámetros en el LM más 20B de n-gram embedding y 2B de MTP, la inferencia en precisión completa requiere varios aceleradores. La activación de solo 3B parámetros reduce el coste de cómputo, pero no el de almacenamiento de pesos.
- GPU recomendadas: no disponibles en la información proporcionada; el modelo cita SGLang, vLLM y TokenSpeed como motores de servicio para producción.
- Cabe en GPU consumer: no disponible; el tamaño del repo (113,7 GB) hace inviable cargarlo completo en una GPU de consumo sin cuantización.
- Opciones de despliegue: Hugging Face Transformers, vLLM, SGLang, TokenSpeed y la API gestionada Qwen Cloud (modelo `qwen4-35b-a3b`).
- Latencia y throughput: no disponibles; la model card indica que la eficiencia y el throughput varían significativamente entre frameworks y recomienda usar las versiones más recientes.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Qwen4-35B-A3B | 35B totales / 3B activos (+20B n-gram, +2B MTP) | 1.048.576 | Apache 2.0 | Pesos abiertos en HF y API en Qwen Cloud |
| Qwen4-Max | No disponible | No disponible | No disponible | Flagship de la serie Qwen4, orientado a agentes de largo horizonte |
| Qwen3.8-Flash-Next | No disponible | No disponible | No disponible | Modelo previo de la familia Qwen citado como referencia comunitaria |

No se dispone de datos suficientes en la información proporcionada para comparar parámetros, contexto, rendimiento y licencia de las alternativas con rigor.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan en la información disponible.
- Riesgo de alucinación: no se cuantifica; como LM generativo, es aplicable el riesgo habitual, especialmente en tareas agénticas de largo horizonte donde los errores se acumulan.
- Limitaciones de contexto o idioma: el contexto es de 1.048.576 tokens nativos, pero no se especifican los idiomas soportados ni posibles degradaciones por idioma.
- Restricciones de licencia: Apache 2.0 permite uso comercial, modificación y redistribución con atribución; conviene revisar las obligaciones de aviso de licencia en productos derivados.
- Caveats para producción: el repositorio tiene 0 descargas y 0 likes y fue creado en diciembre de 2026, por lo que no hay evidencia comunitaria de validación; el autor recomienda versiones recientes de los frameworks de inferencia porque el rendimiento varía entre ellos; la actualización del módulo MTP cambia el comportamiento de velocidad sin alterar los pesos principales, lo que exige fijar versiones en producción.

## Enlaces

- Hugging Face: https://huggingface.co/janTRO/Qwen4-35B-A3B
- Qwen Cloud (modelo `qwen4-35b-a3b`): https://www.qwencloud.com/models/qwen4-35b-a3b
- Blog de Qwen4-Max: https://qwen.ai/blog?id=qwen4-max
- SGLang: https://www.sglang.io/
- Cookbook de Qwen4-35B-A3B en SGLang: https://docs.sglang.io/cookb (enlace truncado en la model card)
- Artificial Analysis: https://artificialanalysis.ai/
- Leaderboard APEX-Agents de Mercor: https://www.mercor.com/apex/apex-agents-leaderboard/
